---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T12:43:37.003190'
end_time: '2026-12-03T13:00:55.578177'
duration_seconds: 1038.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fetal Parvovirus Syndrome
  mondo_id: MONDO:0017453
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Human parvovirus B19 caused infectious embryofetopathy; Human parvovirus
    B19 infectious embryofetopathy; Parvovirus antenatal infection; mother-to-child
    transmission of parvovirus syndrome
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 12
  num_turns: 26
  total_cost_usd: 3.12098726
  session_id: c3d1224d-a066-475f-a12b-654a3a6047d3
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 80
  retrieval_calls: 76
  assistant_text_blocks: 3
citation_count: 43
reference_validation:
  total_references: 107
  verified: 107
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 41
  quotes_valid: 8
  quotes_unsupported: 33
  unsupported_quote_references:
  - PMID:39768374
  - PMID:39334570
  - PMID:17197586
  - PMID:29785793
  - PMID:40719608
  - PMID:41679128
  - PMC:PMC11430279
  - PMC:PMC8402426
  - PMC:PMC9695803
  quotes_not_checkable: 2
  relevance_assessed: 107
  on_topic: 83
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0017453
    reported_labels:
    - Mondo
    - this disease
    - EBI OLS4 API
    ontology_label: fetal parvovirus syndrome
  - term_id: UBERON:0002097
    reported_labels:
    - skin/subcutaneous tissue
    ontology_label: skin of body
  - term_id: CHEBI:5932
    reported_labels:
    - "globoside is a glycosphingolipid \u2014 exact CHEBI ID **not retrieved; do\
      \ not assert"
    ontology_label: insulin dithiol
  labels_variant: 4
  unresolvable_prefixes:
  - Orphanet
  - ORPHA
  - GARD
  service_unreachable: 2
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fetal Parvovirus Syndrome
- **MONDO ID:** MONDO:0017453 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Human parvovirus B19 caused infectious embryofetopathy; Human parvovirus B19 infectious embryofetopathy; Parvovirus antenatal infection; mother-to-child transmission of parvovirus syndrome
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fetal Parvovirus Syndrome** covering all of the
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

Still gathering sources — I have the 2024–25 epidemiology, the entry-receptor biology, the pregnancy meta-analyses and the IUT outcome literature. Next: HPO/MONDO/ICD identifiers, diagnostics and management guidelines, then I'll write the report.

Fetching abstracts via Europe PMC (PubMed blocks fetches) and the ontology records.

**Interpretation note.** This report covers MONDO:0017453 *fetal parvovirus syndrome* — the fetopathy caused by vertical transmission of human parvovirus B19 (now *Erythroparvovirus primate1*, NCBI Taxonomy ID 10798). **This is an infectious, not a Mendelian, disease: there is no human causal gene.** The template's "causal gene(s): not recorded" is correct and is not a gap to be filled. Where the template asks for causal genes, pathogenic variants, inheritance patterns, penetrance, or genetic anticipation, I state explicitly that the category does not apply, and redirect to the genes that *are* mechanistically relevant: the viral genes (*NS1*, *VP1*/*VP2*, 11-kDa, 7.5-kDa) and the host entry factors *AXL* and the globoside biosynthesis pathway. PubMed's own web pages could not be fetched in this session (cookie interstitial); abstracts were retrieved through the Europe PMC REST API instead, and PMIDs/DOIs below come from those records.

---

# Fetal Parvovirus Syndrome (MONDO:0017453) — Disease Characteristics Report

---

## 1. Disease Information

### Overview

Fetal parvovirus syndrome is the fetal disease that results when a pregnant person acquires primary human parvovirus B19 (B19V) infection and the virus crosses the placenta. The Mondo record defines it as a fetopathy that can occur when a pregnant woman is infected with parvovirus B19, noting that in adults the virus causes erythema infectiosum (fifth disease) and flu-like illness that usually do not warrant prenatal diagnosis ([MONDO:0017453 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017453), definition cites Orphanet:295). The core fetal manifestation is severe aplastic anemia from destruction of erythroid progenitors, which — depending on severity, gestational age and co-mechanisms such as viral myocarditis — can progress to non-immune hydrops fetalis, intrauterine demise, or (with timely intrauterine transfusion) survival with or without neurological sequelae.

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0017453 | [OLS4 record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017453) |
| Orphanet | ORPHA:295 (`http://www.orpha.net/ORDO/Orphanet_295`, exact match) | same |
| MeSH | C536301 | same |
| SNOMED CT | 715197005 | same; also [SNOMED concept browser](https://art-decor.org/terminology/snomed/viewConcept/715197005) |
| GARD | GARD:0004236 | same |
| MedGen | 443992 | same |
| UMLS | C2931167 | same |
| ICD-11 Foundation | 648536096 (`http://id.who.int/icd/entity/648536096`, exact match) | same |
| OMIM | **None.** Not a Mendelian disorder; no OMIM entry exists or should be expected | — |
| NCBI Taxonomy (agent) | 10798, *Human parvovirus B19* | [ENA taxonomy REST mirror](https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/10798) |

**ICD-10 caveat:** the Mondo record contains **no ICD-10 cross-reference**. Web search surfaced P35.8 (other congenital viral diseases) and B97.6 (parvovirus as the cause of disease classified elsewhere) in a SNOMED-CT→ICD-10 map and in a PhenoDis record adopting Orphanet data ([PhenoDis 4093](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4093)); I could not verify an Orphanet-authored ICD-10 code directly, because orpha.net returned only a bot-check interstitial. Treat P35.8 as probable but unconfirmed.

### Synonyms (verbatim from the Mondo record)

- Exact: "Human parvovirus B19 caused infectious embryofetopathy"; "Parvovirus antenatal infection"; "mother-to-child transmission of parvovirus syndrome"; "Human parvovirus B19 infectious embryofetopathy"
- Related: "Maternofetal infection by parvovirus"; "Parvovirus B19 antenatal infection"; "fifth disease" (this last term properly denotes the childhood exanthem, not the fetopathy, and should not be used as a label for this entity)

Mondo parent classes: MONDO:0016511 *infectious embryofetopathy* and MONDO:0025371 *Parvoviridae infectious disease*. Mondo subsets: gard_rare, nord_rare, ordo_disorder, ordo_malformation_syndrome, orphanet_rare, rare. `has_children` is false.

### Provenance of information

Evidence is a mixture: (a) **aggregated disease-level resources** (Mondo, Orphanet, SNOMED, HPO); (b) **population-level surveillance** (Danish national laboratory surveillance, PMID 38873795; CDC National Syndromic Surveillance Program / commercial-lab IgM data, MMWR 2025;74:404–406); (c) **individual-patient clinical cohorts and registries**, which supply nearly all fetal outcome data — single- and multi-centre fetal-therapy series (PMIDs 17197586, 28633140, 30032153, 37231949, 41630156) aggregated in systematic reviews (PMIDs 29785793, 30897374, 41819197). There is no dedicated EHR-derived cohort of this Mondo term that I retrieved.

---

## 2. Etiology

### Disease causal factors

**Infectious, single necessary cause: human parvovirus B19.** Taxonomy: Viruses; *Cossaviricota*; *Quintoviricetes*; *Piccovirales*; *Parvoviridae*; *Parvovirinae*; *Erythroparvovirus*; *Erythroparvovirus primate1*; NCBI taxId 10798, equivalent names "Erythrovirus B19", "B19 virus", "Parvovirus B19", "Human erythrovirus B19" ([ENA/NCBI taxonomy](https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/10798)).

The required causal sequence is: susceptible (seronegative) pregnant host → primary maternal infection → transplacental transmission → fetal erythroid infection. Vertical transmission is **not** universal. Retrieved estimates conflict and should be recorded as a range with their sources:

- "Vertical transmission occurs in 33% to 51% of cases of maternal infection" — abstract of Malutan et al., *Life* 2024;14(12):1667 (PMID 39768374, PMCID PMC11678740)
- "Parvovirus B19 vertical transmission rate ranges from 17% to 30%, most seen between 9- and 20-weeks' gestation" — body of the *same* paper, section 6 (internal inconsistency; flag in the knowledge base)
- "Transplacental transmission of parvovirus B19 occurs in approximately 17–33% of cases, regardless of whether the maternal infection is symptomatic" — Olejniczak et al., *Children* 2024;11(9):1037 (PMID 39334570, PMCID PMC11430279)

Timing of maternal infection is the dominant determinant of fetal consequence. Malutan et al. state that "parvovirus-infected fetuses' spontaneous loss rate before 20 weeks of gestation is 13%, and after this gestational age, the rate drops to 0.5%," and that if infection arises in the first 12 weeks "the risk of hydrops ranges from less than 5% to approximately 10%," falling to "5% or lower" at 13–20 weeks and "1% or less" after 20 weeks (PMID 39768374). The same review gives peak anemia/hydrops incidence "between 20 and 24 weeks of gestation" at "3.9% to 11.9%" — i.e. peak *presentation* in the early third trimester follows peak *acquisition* risk in mid-gestation, with a lag.

### Risk factors — environmental and behavioural

The strongest quantitative evidence is a Danish population-based cohort of 30,946 pregnant women (Valeur-Jensen AK, Pedersen CB, Westergaard T, et al. *JAMA* 1999;281(12):1099–1105; **PMID 10188660**; DOI 10.1001/jama.281.12.1099):

| Risk factor | Odds ratio (95% CI) |
|---|---|
| 1 child in household (vs 0) | 3.17 (2.24–4.49) |
| 2 children | 5.47 (3.55–8.45) |
| ≥3 children | 7.54 (3.80–14.94) |
| Having a child aged 6–7 years (seroconversion 6.8%) | 4.07 (1.89–8.73) |
| Nursery school teacher (vs other pregnant women) | 3.09 (1.62–5.89) |

Population-attributable risk: 55.4% for number of own children, 6.0% for occupational exposure. The authors conclude that "most infections seem to be the result of exposure to the woman's own children" (PMID 10188660). Practical reading: **household exposure to school-age children dominates; occupational childcare exposure is real but contributes an order of magnitude less at the population level.**

Epidemic period is itself a risk factor: in the same cohort, annual seroconversion among susceptible women was 1.5% (95% CI 0.2–1.9) in endemic periods versus 13.0% (8.7–23.1) in epidemic periods (PMID 10188660).

A second, immunological risk factor emerged recently: therapeutic B-cell depletion. Karnbrock et al. (*J Neurol Sci* 2026;482:125796; **PMID 41679128**) describe three B-cell-depleted women, one of whom acquired B19V in early pregnancy and whose fetus developed signs of fetal anemia; all three had persistent B19V DNAemia despite IVIG, and the authors conclude that exposure to childhood communicable diseases may be a relevant risk factor for severe complications, including adverse pregnancy outcomes, during B-cell depletion.

### Protective factors

**Genetic protection is established and mechanistically clean — the only genuinely "genetic" entry in this report.** Individuals with the rare **p red-cell phenotype**, who lack globoside (P antigen), are naturally resistant. Brown KE, Hibbs JR, Gallinella G, et al., *N Engl J Med* 1994;330(17):1192–1196 (**PMID 8139629**; DOI 10.1056/NEJM199404283301704): none of 17 p-phenotype subjects had serological evidence of prior B19 infection (0/11 and 0/6), versus control seropositivity of 71% (53/75, P<0.001) and 47% (32/68, P=0.03); in vitro, p-donor marrow "maintained normal erythropoiesis despite very high concentrations of virus," and the authors conclude such individuals "are naturally resistant to infection with this pathogen." Globoside synthesis depends on B3GALNT1 (globoside synthase); I did not retrieve a source in this session directly linking specific B3GALNT1 variants to the p phenotype, so that genotype-level link is flagged as unverified here.

**Acquired immunity is the principal protective factor at population scale.** Pre-existing anti-B19 IgG is protective; past infection was present in 65.0% of the Danish cohort (PMID 10188660). Malutan et al. report global seroprevalence reaching "approximately 85%" by older adulthood, "approximately 15% of preschool children," "around 50% in young adults," and that "approximately 50% to 75% of women of reproductive age have detectable antibodies" (PMID 39768374).

**Behavioural protection:** CDC advises that "Pregnant women and persons at increased risk for complications from B19 infection might consider using additional prevention strategies, such as wearing a mask around other persons" (Hernandez-Romieu AC, Carey K, Dietz S, Kite-Powell A, Almendares O, Kirking HL. *MMWR Morb Mortal Wkly Rep* 2025;74:404–406; DOI 10.15585/mmwr.mm7423a3). I retrieved no trial evidence that work exclusion or masking reduces fetal outcomes.

No dietary, nutritional or lifestyle protective factor was retrieved; none is biologically expected.

### Gene–environment interactions

The one well-supported interaction is **host receptor genotype × viral exposure**: the p phenotype abolishes susceptibility regardless of exposure intensity (PMID 8139629). A second, pharmacologically induced interaction is **iatrogenic B-cell depletion × childhood exposure**, producing persistent DNAemia and fetal anemia (PMID 41679128). I found no CTD/PheGenI/GWAS-Catalog entries for this Mondo term; GWAS of fetal parvovirus outcome does not appear to exist.

---

## 3. Phenotypes

All HPO IDs below were retrieved from the Jackson Laboratory HPO API (`https://ontology.jax.org/api/hp/search`) and/or EBI OLS4 in this session.

### Core fetal phenotypes with frequencies

Frequencies are best taken from Sorrenti S, Deuster E, D'Antonio F, Di Mascio D, Khalil A. "Parvovirus B19 infection in pregnancy: perinatal outcomes derived from a systematic review and meta-analysis." *Am J Obstet Gynecol* 2026;235(3):506–521 (**PMID 41819197**; DOI 10.1016/j.ajog.2026.03.002) — 44 studies, 3,221 women and 748 fetuses, searched to April 2025 — and from Bascietto F, Liberati M, Murgano D, et al. *Ultrasound Obstet Gynecol* 2018;52(5):569–576 (**PMID 29785793**; DOI 10.1002/uog.19092) — 35 observational studies, 611 fetuses.

| Phenotype | HPO term | Frequency (source) | Type |
|---|---|---|---|
| Hydrops fetalis / non-immune hydrops | **HP:0001789** Hydrops fetalis; **HP:0001790** Nonimmune hydrops fetalis | 58.7% (95% CI 38.8–76.2) of confirmed fetal infections (PMID 41819197); 9.3% (5.6–13.0) of maternally infected pregnancies (PMID 30897374); 2.9% cited by PMID 39334570 | Clinical sign / imaging |
| Fetal anemia | **HP:0025716** Fetal anemia (generic **HP:0001903** Anemia) | The defining lesion; median pre-transfusion fetal Hb 4.5 g/dL (range 2.4–11.4) in hydropic fetuses (PMID 17197586) | Laboratory abnormality |
| Reticulocytopenia | **HP:0001896** Reticulocytopenia | Characteristic (reticulocytopenic anemia, PMID 39334570) | Laboratory abnormality |
| Cardiomegaly | **HP:0001640** Cardiomegaly | 39.0% (26.3–53.4) of fetal infections (PMID 41819197) | Clinical sign / imaging |
| Hepatic involvement | **HP:0002240** Hepatomegaly; **HP:0002910** Elevated circulating hepatic transaminase concentration | 10.8% (6.1–18.4) (PMID 41819197) | Clinical sign / laboratory |
| Fetal growth restriction | **HP:0001511** Intrauterine growth retardation | 9.5% (5.0–17.2) (PMID 41819197) | Physical manifestation |
| Thrombocytopenia | **HP:0001873** Thrombocytopenia | Median pre-transfusion platelets 79 ×10⁹/L (range 37–238) in hydropic fetuses (PMID 17197586); a tertiary-centre series reported severe fetal thrombocytopenia in 38% of infected fetuses undergoing fetal blood sampling, 86% of whom also had hydrops ([review, PMC11430279 context](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430279)) | Laboratory abnormality |
| Abnormal fetal neuroimaging | no single HPO term; see note | 28.6% (17.0–43.9) on prenatal fetal MRI (PMID 41819197); 9.8% (2.5–21.0) with hydrops vs 0.0% (0.0–7.0) without (PMID 29785793); 7/27 (26%) by MRI in transfused fetuses (PMID 30032153) | Imaging |
| Intrauterine demise / stillbirth | **HP:0003826** Stillbirth | 38.7% (27.3–51.6) of confirmed fetal infections; 7.3% (4.6–11.3) of maternal infections (PMID 41819197) | Outcome |
| Miscarriage / spontaneous abortion | **HP:0005268** Miscarriage ("spontaneous abortion" is a synonym) | Fetal loss 7.6% (5.5–9.5) of infected pregnancies (PMID 30897374) | Outcome |
| Ascites, pleural and pericardial effusion (components of hydrops) | **HP:0001541** Ascites / **HP:0001791** Fetal ascites; **HP:0002202** Pleural effusion / **HP:0025676** Fetal pleural effusion; **HP:0001698** Pericardial effusion / **HP:0025671** Fetal pericardial effusion | Constituents of hydrops; ascites documented in individual cases (PMID 42730057) | Imaging |
| Polyhydramnios | **HP:0001561** Polyhydramnios | Documented in twin case (PMID 42730057) | Imaging |
| Placental thickening/hydropic placenta | no exact "placentomegaly" HPO term exists (search returned 0 hits); nearest is **HP:0011414** Hydropic placenta | "thickening of placenta" on ultrasound, Case 5 (PMID 39334570) | Imaging |
| Myocarditis | **HP:0012819** Myocarditis | Mechanistically invoked for hydrops; "Another possible mechanism for hydrops is viral myocarditis, which impairs myocardial contractility and results in heart failure" (PMID 39334570) | Clinical sign / histopathology |
| Hyperbilirubinemia (neonatal) | **HP:0002904** Hyperbilirubinemia | Not quantified in retrieved sources — **flagged as unverified** | Laboratory abnormality |
| Neurodevelopmental delay (postnatal) | see §11 | 5/16 (32%) IUT survivors (PMID 17197586); pooled 9.5% (2.6–20.2) with hydrops vs 0.0% (0.0–7.5) without (PMID 29785793) | Behavioural / developmental |

**Note on neuroimaging HPO coding:** the retrieved literature describes "cerebral anomalies," intracranial hemorrhage and lesions of cortex, basal ganglia, thalamus and germinal layer, but I did not retrieve a source attributing polymicrogyria or another named cortical malformation to congenital B19, and I therefore do not assert one. Code against the specific lesion reported in each case rather than a single syndromic term.

### Phenotype characteristics

- **Age of onset:** fetal/prenatal exclusively for the defining phenotypes (congenital onset). The interval from maternal seroconversion to fetal hydrops was not stated in weeks in the sources retrieved; serial ultrasound "every 1–2 weeks for up to 12 weeks post-infection" is the surveillance window given by Malutan et al. (PMID 39768374), which implies a practical risk window of roughly 2–12 weeks after maternal infection. Maternal incubation is "typically around 14 days post-exposure but may extend to 3 weeks," with viremia at 5–10 days (PMID 39768374).
- **Severity:** highly variable and essentially bimodal. Most infected fetuses are asymptomatic and recover — "In most cases, fetuses affected by parvovirus B19 are asymptomatic and recover spontaneously" (PMID 39334570); "Most fetuses infected with parvovirus B19 experience spontaneous remission of infection without adverse outcomes" (PMID 39768374). A minority develop severe anemia and hydrops, where mortality is high.
- **Progression:** acute and self-limited at the level of the infection, but potentially rapidly progressive at the level of anemia. Hydrops is the pivot: spontaneous resolution occurred in 5.2% (2.5–8.8) of hydropic versus 49.6% (20.7–78.6) of non-hydropic fetuses (PMID 29785793).
- **Quality-of-life impact:** no EQ-5D, SF-36 or PROMIS data for this condition were retrieved. Impact is inferable from outcome categories: for survivors without brain injury, growth and general health were normal in all 16 followed children (PMID 17197586); for the 32% with delayed psychomotor development (mild in 3, severe in 2), lifelong functional impact is implied but not formally measured. **This is a genuine evidence gap — no disease-specific QoL instrument data exist in the retrieved literature.**

---

## 4. Genetic / Molecular Information

**This section largely does not apply in the Mendelian sense, and the knowledge base should encode that explicitly rather than leaving fields blank.**

- **Causal human genes:** none. There is no causal gene, no pathogenic human variant, no ACMG/AMP variant classification, no gnomAD allele frequency, no somatic/germline distinction, no chromosomal abnormality, and no inheritance pattern for fetal parvovirus syndrome. Chromosomal microarray is performed in some cases (e.g. "amniocentesis was conducted, collecting 30 mL of amniotic fluid for Parvovirus B19 DNA PCR testing and microarray analysis," PMID 39334570) **to exclude aneuploidy as an alternative cause of hydrops**, not to diagnose this disease.
- **Host susceptibility genes (the meaningful substitute):**
  - **AXL** (HGNC-approved symbol AXL; TAM-family receptor tyrosine kinase) — identified as a B19V co-receptor on erythroid progenitors by a genome-wide CRISPR-Cas9 guide RNA screen. Ning K, Zou W, Xu P, et al. "Identification of AXL as a co-receptor for human parvovirus B19 infection of human erythroid progenitors." *Sci Adv* 2023;9(2):eade0869 (**PMID 36630517**; DOI 10.1126/sciadv.ade0869; PMCID PMC9833669, open access). Amino acids 5–68 of VP1 constitute the minimal receptor-binding domain; VP1u bound the recombinant AXL extracellular domain with **K_D = 103 nM**; AXL silencing markedly reduced internalisation and replication; soluble AXL ectodomain or anti-AXL antibody inhibited infection. Verbatim: "we provide evidence that AXL is a co-receptor for B19V infection of EPCs." Evidence type: in vitro, human primary cells + functional genomics screen.
  - **Globoside (P antigen) biosynthesis** — loss of globoside (p phenotype) confers complete natural resistance (PMID 8139629). The relevant biosynthetic enzyme is globoside synthase (B3GALNT1); the specific variant-level link was not retrieved here.
  - **Ku80 (XRCC5) and α5β1 integrin** have been proposed as attachment/internalisation factors, but the evidence is weaker and reviews note they have not been shown to interact with VP1u ([review, PMC6798098](https://pmc.ncbi.nlm.nih.gov/articles/PMC6798098)).
- **Viral genome and genes:** single-stranded DNA, ~5.6 kb (family *Parvoviridae*). Non-structural proteins NS1, 11-kDa and 7.5-kDa; capsid proteins VP1 (with the unique N-terminal VP1u region, 273 aa) and VP2. NS1 and the 11-kDa protein in the cytoplasm induce apoptosis (Ganaie SS, Qiu J. "Recent Advances in Replication and Infection of Human Parvovirus B19." *Front Cell Infect Microbiol* 2018;8:166; DOI [10.3389/fcimb.2018.00166](https://dx.doi.org/10.3389/fcimb.2018.00166)).
- **Viral genotypes:** three genotypes (1, 2, 3) are recognised in the field, but I retrieved direct evidence only for genotype 1 lineages, and **genotype 2 and 3 distribution data were not retrieved in this session** — flagged as a gap. Genotype 1 subtype **1a2** is implicated in the current European wave: Tóth F et al. "Seroepidemiology (2018-2024) and epidemic spread of an emerging human parvovirus B19 genotype 1 (subtype 1a2) variant in Hungary, 2023/2024." *Arch Virol* 2025;170(2):45 (**PMID 39893614**; PMCID PMC11788230; DOI 10.1007/s00705-025-06228-2); the prototype is 1338/HUN/2024 (GenBank PQ155933), proposed as possibly "responsible to the ongoing B19V epidemic in Europe"; Hungary recorded 59 confirmed infections in 2024 versus 8 in 2023. Genotype 1 has also been identified in Brazilian neonatal CNS disease (Ferreira NE et al. *Curr Issues Mol Biol* 2023;45(9):6958–6966; **PMID 37754223**; PMCID PMC10529629) and in Amazonian suspected-dengue patients (Figueiredo RMP et al. *Rev Soc Bras Med Trop* 2019;52:e20190304; **PMID 31508787**).
- **Modifier genes:** none identified for fetal outcome in the retrieved literature.
- **Epigenetics:** no DNA-methylation, histone-modification or chromatin data specific to fetal parvovirus syndrome were retrieved. **Not available.**

---

## 5. Environmental Information

- **Infectious agent:** *Human parvovirus B19* / *Erythroparvovirus primate1*, NCBI taxId 10798 ([ENA/NCBI taxonomy](https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/10798)). Transmission to the mother is respiratory/droplet (implied by CDC's masking advice, MMWR 2025;74:404–406); transmission to the fetus is transplacental (PMID 39334570). B19 also transmits parenterally via blood products, though I retrieved no fetal case attributed to that route in this session.
- **Epidemic ecology as environmental exposure:** B19 "typically peaks in the second quarter of the year (April–June)" (MMWR 2025;74:404–406). A German laboratory series described an epidemic cycle "around 4 years with 1 or 2 epidemic years followed by 2 or 3 years where infection was less frequent." A German study attributes the recent rise to "pandemic-related shifts in immunity and exposure" ([*Infection* 2025, DOI 10.1007/s15010-025-02598-6](https://link.springer.com/article/10.1007/s15010-025-02598-6)).
- **Occupational exposure:** nursery school teaching, OR 3.09 (1.62–5.89) (PMID 10188660).
- **Toxins, radiation, pollution, smoking, alcohol, diet:** no contributory role retrieved; none biologically expected. **Not applicable.**
- **Iatrogenic/pharmacological environment:** anti-CD20 B-cell depletion permits persistent DNAemia and fetal anemia (PMID 41679128).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Maternal respiratory acquisition of B19V in a seronegative host** leads to viremia at 5–10 days post-exposure, peaking before the IgM response (PMID 39768374). *Demonstrated.*
2. **Maternal viremia** leads to **transplacental transfer of virions**. The placenta is not merely a conduit: B19V infects trophoblast. Suter C, Küffer M, Bieri J, Fahmi A, Baud D, Alves MP, Ros C. "Cellular determinants of parvovirus B19 susceptibility in the human placenta." *PLoS Pathog* 2026;22(2):e1013984 (**PMID 41706746**; PMCID PMC12928586) show the VP1u receptor (VP1uR) is expressed in cytotrophoblasts and syncytiotrophoblasts but **not** extravillous trophoblasts, that globoside is also expressed, that EpoR signalling is dispensable for trophoblast infection, and that highly proliferative first-trimester cytotrophoblasts are more susceptible than term cells — verbatim: "These findings demonstrate that B19V targets specific trophoblast cells." Malutan et al. add that "The presence of the P antigen in trophoblastic tissue, along with other potential co-receptors, facilitates the transmission of infection to the embryo or fetus" (PMID 39768374). *Demonstrated in vitro; the quantitative contribution of trophoblast replication to vertical transmission efficiency in vivo is inferred.*
3. **Fetal viremia** leads to **binding of the capsid to globoside/P antigen**, which **triggers a conformational change exposing VP1u** ([globoside-triggered structural change, PMID 20826697](https://pubmed.ncbi.nlm.nih.gov/20826697/)); exposed **VP1u (aa 5–68) binds AXL** on erythroid progenitors (K_D = 103 nM), leading to **internalisation and replication** (PMID 36630517). Note the field's unresolved branch: more recent work argues Gb4/globoside "is not involved in binding or internalization into permissive erythroid cells" and is instead required post-entry under endosomal acidic conditions ([PLOS Pathogens 2021, PMC8087101](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087101); [J Virol 2019, PMC6798098](https://pmc.ncbi.nlm.nih.gov/articles/PMC6798098)). *Entry model partly contested; AXL co-receptor role demonstrated by CRISPR screen and biochemistry.*
4. **Intracellular replication in erythroid progenitors** leads to **DNA damage response and cell-cycle arrest at late S phase and G2** — a true arrest, since "NS1-induced G2 arrest of cells containing 4N DNA does not result in BrdU incorporation," with a C-terminal transactivation domain (TAD2) of NS1 responsible for G2 arrest via an ATR–CDC25C–CDK1 route, and with the DDR facilitating viral DNA replication but "dispensable for cell cycle arrest at G2-phase" ([PLOS Pathogens 2017, PMC5354443](https://pmc.ncbi.nlm.nih.gov/articles/PMC5354443); review DOI 10.3389/fcimb.2018.00166). **Candidate GO terms:** GO:0007095 (mitotic G2 DNA damage checkpoint signaling), GO:0006974 (DNA damage response), GO:0019046 (release from viral latency — not applicable) — use GO:0006974 and GO:0007095. *Demonstrated in primary human erythroid progenitor cells in vitro.*
5. **Arrest plus NS1- and 11-kDa-mediated apoptosis** leads to **death of infected erythroid progenitors**, morphologically evident as **giant proerythroblasts** with characteristic intranuclear inclusions: "Infection and subsequent replication within these cells lead to the formation of giant proerythroblasts" (PMID 39768374); "Parvovirus B19 infection induces apoptosis in these infected cells" (PMID 39334570). Fas–FasL is *not* the route, and infected cells are sensitised to TNF-α–induced apoptosis ([PMC112897](https://pmc.ncbi.nlm.nih.gov/articles/PMC112897)). **GO:0006915** apoptotic process; **GO:0030218** erythrocyte differentiation (disrupted). *Demonstrated.*
6. **Progenitor destruction** leads to **arrest of fetal erythropoiesis** — "Viral-induced cytotoxicity and apoptosis lead to a halt in fetal erythropoiesis" — which, compounded by the **short lifespan of fetal red cells (50–75 days)** and the high erythropoietic demand of the growing fetus, leads to **rapidly developing reticulocytopenic aplastic anemia**; infection "particularly during the liver stage of hematopoiesis, exacerbates anemia" (PMID 39768374); "Combined with the short half-life of fetal erythrocytes, this leads to reticulocytopenic fetal anemia" (PMID 39334570). *Demonstrated/strongly inferred.*
7. **Branch A — haemodynamic:** severe anemia leads to **high-output cardiac failure**, increased MCA peak systolic velocity from reduced blood viscosity, hepatic congestion with impaired albumin synthesis, and **non-immune hydrops fetalis** (ascites, pleural and pericardial effusion, skin oedema, placental oedema). Cardiomegaly is seen in 39.0% of fetal infections (PMID 41819197). *Demonstrated.*
8. **Branch B — direct myocardial:** B19V infection of **cardiomyocytes** leads to **viral myocarditis**, which "impairs myocardial contractility and results in heart failure" independently of anemia severity (PMID 39334570); "Additional factors include fetal viral myocarditis, which can lead to cardiac failure" (PMID 39768374). This branch explains hydrops that is disproportionate to the haemoglobin deficit and the imperfect response of some fetuses to transfusion. Postnatal/paediatric B19 myocarditis is well characterised and severe: Veronese G, Colombo G, Garascia A, Adorisio R, Bonanomi E, Ammirati E. *Eur J Clin Invest* 2025;55(11):e70102 (**PMID 40719608**; PMCID PMC12517251) report up to 47% requiring mechanical circulatory support, mortality 10–30%, transplantation 5–42%, median onset 16–24 months. Khatami A et al. *Microb Pathog* 2022;162:105207 (**PMID 34563612**) found pooled B19 prevalence 23.7% (18.7–29.5) in myocarditis with OR 4.317 (1.831–10.180), but no significant association with dilated cardiomyopathy (OR 1.163, 0.706–1.916). *Demonstrated for paediatric/adult myocarditis; the fetal contribution is mechanistically inferred.*
9. **Branch C — placental/endothelial:** placental infection and oedema lead to **placental thickening and ischemia** and release of anti-angiogenic factors; one case showed "a significantly elevated sFlt-1/PlGF ratio (264)" alongside placental thickening, with the authors invoking "endothelial damage caused by toxic placental factors released by the thickened, ischemic placenta" (PMID 39334570). This branch may explain the maternal mirror syndrome/preeclampsia seen in some cases (preeclampsia followed IUT in the twin case, PMID 42730057). *Inferred, single-case-level evidence.*
10. **Branch D — neural:** fetal CNS injury arises, and the retrieved evidence points to **viral load rather than anemia severity** as the driver. Maisonneuve E, Garel C, Friszer S, et al. *Fetal Diagn Ther* 2019;46(1):1–11 (**PMID 30032153**): cerebral anomalies on MRI in 7/27 fetuses, and "Only fetal-blood viral load was associated with brain lesions" — 11.5 log₁₀ copies/mL [10.5–12.5] with abnormal MRI versus 9.5 log₁₀ [7.8–10.0] with normal MRI, P = 0.05. Independently, Nagel et al. found neurodevelopmental status "did not correlate with pre-transfusion haemoglobin, platelet count or pH" and hypothesised "that fetal parvovirus B19 infection may cause central nervous system damage" (PMID 17197586). B19 neurotropism is supported outside pregnancy: Khawaja AA et al. *Cureus* 2025;17(8):e89551 (**PMID 40918858**; PMCID PMC12413856) found CSF PCR positive in 36.89% (45) of encephalitis cases reviewed; Sharma K et al. *Virol J* 2025;22(1):42 (**PMID 39972487**; PMCID PMC11837615) pooled B19V prevalence of 3% (2–4%) across 3,135 encephalitis patients. *Association demonstrated; direct neuronal/germinal-matrix infection in the fetus is inferred, and an iatrogenic contribution from IUT itself cannot be excluded (see §11).*
11. **Branch E — thrombopoietic:** megakaryocyte suppression leads to **fetal thrombocytopenia**, which is both a marker of severity and a procedural hazard (platelet nadir 37 ×10⁹/L, PMID 17197586; 38% severe thrombocytopenia in one series).
12. **Terminal outcomes:** untreated severe anemia with hydrops leads to **intrauterine demise** (38.7% of confirmed fetal infections, PMID 41819197); successful intrauterine transfusion restores oxygen-carrying capacity and leads to **resolution of hydrops** in a majority, while fetal erythropoiesis recovers as the infection is cleared by maternal and fetal antibody.

### Checklist categories, mapped

- **Molecular pathways:** ATR–CDC25C–CDK1 (G2 checkpoint); DNA damage response; AXL receptor tyrosine kinase signalling (AXL is a TAM-family RTK, though its catalytic signalling role in B19V entry versus purely as a binding partner was not resolved in the retrieved abstract); EPO/EpoR-dependent erythroid differentiation defines tropism in erythroid cells but is dispensable in trophoblast (PMID 41706746). No Reactome or KEGG pathway record specific to B19V fetal infection was retrieved.
- **Cellular processes:** apoptosis (GO:0006915); cell-cycle arrest (GO:0007095, GO:0006974); erythrocyte differentiation (GO:0030218); viral entry into host cell (GO:0046718); receptor-mediated endocytosis (GO:0006898); inflammation of myocardium.
- **Protein dysfunction:** this is gain-of-function viral protein activity (NS1 transactivation/cytotoxicity; 11-kDa pro-apoptotic activity; VP1u receptor engagement), **not** host protein misfolding or loss of function. No PDB/AlphaFold-specific host structural lesion applies.
- **Metabolic changes:** none specific retrieved. The relevant derangement is oxygen delivery, not intermediary metabolism. Pre-transfusion fetal blood pH was median 7.36 (range 7.31–7.51) — i.e. **acidemia was not a prominent or outcome-determining feature** in that series (PMID 17197586).
- **Immune system involvement:** maternal IgM appears ~10–12 days post-infection and persists up to ~3 months; IgG follows and persists for life (PMID 39768374). Antibody-mediated clearance terminates the infection; failure of clearance (B-cell depletion) produces persistent DNAemia (PMID 41679128). Fetal immune immaturity contributes to susceptibility. This is **not** an autoimmune disease, though B19 can trigger secondary immune phenomena — macrophage activation syndrome in a pregnant SLE patient (Plavsic A et al. *Int J Mol Sci* 2025;26(11):5406; **PMID 40508215**; PMCID PMC12155505) and Evans syndrome (Li W et al. *Cureus* 2025;17(7):e88845; **PMID 40873821**).
- **Tissue damage mechanisms:** apoptotic/necrotic loss of erythroid progenitors; hypoxic-ischemic injury from anemia; cardiac failure; placental oedema and ischemia; in neonates, germinal-matrix/white-matter injury and intracranial hemorrhage (Hong J et al. *Ultrasound Obstet Gynecol* 2025;66(3):372–374, **PMID 40509927**, on hemorrhagic intracranial complications following IUT).
- **Biochemical abnormalities:** no enzyme deficiency, receptor mutation or channelopathy. The "receptor dysfunction" here is receptor *exploitation*.
- **Epigenetic changes:** none retrieved.
- **Molecular profiling:** the principal functional-genomics result is the **genome-wide CRISPR-Cas9 screen that identified AXL** (PMID 36630517) — evidence type: in vitro functional genomics in human erythroid progenitors. No transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset specific to *fetal* parvovirus syndrome was retrieved; the placental work (PMID 41706746) is cell-type-resolved immunophenotyping rather than single-cell omics. **These are genuine gaps, not omissions.**

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary:** fetal **bone marrow** (UBERON:0002371) and **fetal liver** (UBERON:0002107) as the sites of erythropoiesis — the latter especially relevant because infection "particularly during the liver stage of hematopoiesis, exacerbates anemia" (PMID 39768374). **Blood** (UBERON:0000178) / haematopoietic system (UBERON:0002390).
- **Primary (transmission interface):** **placenta** (UBERON:0001987), specifically chorionic villi — cytotrophoblast and syncytiotrophoblast infected, extravillous trophoblast spared (PMID 41706746).
- **Secondary:** **heart** (UBERON:0000948) — myocarditis, cardiomegaly, high-output failure; **liver** (UBERON:0002107) — hepatomegaly, transaminase elevation, hypoalbuminaemia; **serous cavities** — peritoneal cavity (UBERON:0002358, ascites), pleural cavity (UBERON:0002402, effusion), pericardial cavity (UBERON:0002409, effusion); **skin/subcutaneous tissue** (UBERON:0002097) — oedema; **brain** (UBERON:0000955) — cerebral lesions in 26–29% of transfused/imaged fetuses (PMIDs 30032153, 41819197), with reported involvement of cortex, basal ganglia, thalamus and germinal layer (post-mortem series, retrieved as abstract-level description only).
- **Body systems:** haematopoietic/immune, cardiovascular, hepatobiliary, central nervous, and the maternal–fetal (placental) unit. Maternal cardiovascular involvement occurs secondarily in mirror syndrome/preeclampsia (PMID 42730057).

### Tissue and cell level

| Target | Cell Ontology term | Evidence |
|---|---|---|
| Erythroid progenitor cells (the canonical target; EPO-dependent differentiation stages) | **CL:0000038** erythroid progenitor cell; **CL:0000547** proerythroblast | PMID 36630517; PMID 8139629 |
| Giant proerythroblasts (pathognomonic morphology) | **CL:0000547** proerythroblast | PMID 39768374 |
| Megakaryocytes (implied by thrombocytopenia) | **CL:0000556** megakaryocyte | inferred from PMID 17197586 |
| Cytotrophoblast | **CL:0000351** trophoblast cell; cytotrophoblast | PMID 41706746 |
| Syncytiotrophoblast | **CL:0000525** syncytiotrophoblast | PMID 41706746 |
| Extravillous trophoblast — **spared** (VP1uR-negative) | — | PMID 41706746 |
| Cardiomyocyte | **CL:0000746** cardiac muscle cell | PMID 39334570 (mechanistic); PMID 40719608 (paediatric myocarditis) |
| Endothelium (placental, in the sFlt-1 branch) | **CL:0000115** endothelial cell | PMID 39334570, single case |

Tissue types: haematopoietic tissue, trophoblastic epithelium, cardiac muscle, vascular endothelium, CNS tissue.

### Subcellular level

- **Nucleus (GO:0005634)** — site of ssDNA replication and of the characteristic **intranuclear inclusions** used diagnostically on histology: "Typical intranuclear inclusions in 2 of 34 (5.9%)" of non-immune hydrops placentas (Quemelo PR, Lima DM, da Fonseca BA, Peres LC. *Rev Inst Med Trop Sao Paulo* 2007;49(2):103–107; **PMID 17505669**).
- **Plasma membrane (GO:0005886)** — globoside and AXL localisation.
- **Endosome / early endosome (GO:0005768, GO:0005769)** — the compartment where acidic conditions are proposed to be required for globoside-dependent post-entry steps ([PMC8087101](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087101)).
- **Cytoplasm (GO:0005737)** — where NS1 and the 11-kDa protein induce apoptosis (DOI 10.3389/fcimb.2018.00166).

### Localization and lateralization

Involvement is **systemic and bilateral/symmetric**: hydrops is by definition generalised, and effusions are typically bilateral. Cerebral lesions may be focal and asymmetric (individual case descriptions), but no consistent lateralisation was reported in the retrieved series.

---

## 8. Temporal Development

- **Onset:** congenital/prenatal, by definition. Onset is **acute to subacute** — days to a few weeks from fetal infection to severe anemia. The clinically assumed window is ~2–12 weeks after maternal infection, which is why surveillance is advised "every 1–2 weeks for up to 12 weeks post-infection" (PMID 39768374).
- **Critical period of vulnerability:** maternal infection **before 20 weeks' gestation**, and most sharply between ~9 and 20 weeks. Loss rate before 20 weeks is 13% versus 0.5% after (PMID 39768374); "The risk of fetal death is highest if the infection occurs before the 20th week of pregnancy" (PMID 39334570). Hydrops risk declines monotonically with advancing gestation at infection (PMID 39768374). Mechanistically consistent with the hepatic stage of erythropoiesis and the proliferative first-trimester cytotrophoblast phenotype (PMID 41706746).
- **Critical period of intervention opportunity:** from detection of elevated MCA-PSV to the onset of decompensated hydrops. Early IUT is feasible: in a two-centre series of 55 fetuses transfused before 20 weeks, mean gestational age at first IUT was 16+6 weeks (range 13+0–19+6) (Hellmund A, Geipel A, Berg C, Bald R, Gembruch U. *Fetal Diagn Ther* 2018;43(2):129–137; **PMID 28633140**).
- **Stages:** no formal staging system exists. A pragmatic staging is (i) fetal infection without anemia; (ii) anemia without hydrops; (iii) hydrops; (iv) decompensation/demise; (v) resolution (spontaneous or post-IUT) with or without sequelae. Hydrops is the validated pivot point: "hydrops is the main determinant of mortality and adverse perinatal outcome, and outcome in non-hydropic fetuses is generally favourable" (PMID 29785793).
- **Progression rate:** variable; can be rapid once anemia is severe. In a monochorionic twin case, MCA-PSV was elevated from 16 weeks and reached 2.32 and 2.30 MoM by 21+6 weeks, with both fetuses at Hb 3 g/dL at IUT (Dupuis N et al. *Pregnancy (Hoboken)* 2026;2(5):e70460; **PMID 42730057**; PMCID PMC13565334).
- **Course pattern and duration:** **self-limited, not chronic**, in the fetus — the infection is cleared and erythropoiesis recovers. Spontaneous resolution occurred in 49.6% (20.7–78.6) of non-hydropic and 5.2% (2.5–8.8) of hydropic fetuses; after IUT, resolution was 55.1% (34.0–75.3) in hydropic and 100% (57.3–100) in non-hydropic fetuses (PMID 29785793). Sequelae (neurodevelopmental impairment, rare postnatal transfusion-dependent anemia) may be permanent. Chronicity is the exception and is immunologically determined: persistent postnatal viremia with chronic anemia responding to IVIG has been described, with viral load detectable for over a year ([case report, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539735)).
- **Remission:** spontaneous (common in non-hydropic fetuses) or treatment-induced (IUT). Maternal immunity after the index infection is lifelong, so recurrence in a subsequent pregnancy is not expected (IgG "persist for life", PMID 39768374).

---

## 9. Inheritance and Population

### Epidemiology

- **Incidence of the fetal syndrome:** no registry-based rate per 100,000 was retrieved. A derived frequency for the key manifestation is given by an ECDC-era review: fetal hydrops from B19V occurs in roughly **1 in 1,500 to 1 in 4,000 pregnancies**, and "Foetal hydrops is a life-threatening manifestation of foetal infection with B19V" ([ECDC threat assessment brief, 5 June 2024](https://www.ecdc.europa.eu/sites/default/files/documents/Risks%20posed%20by%20reported%20increased%20circulation%20of%20human%20parvovirus%20B19%20FINAL.pdf)). Mondo classifies the condition in the `rare` / `orphanet_rare` / `gard_rare` subsets.
- **Maternal infection incidence:** annual seroconversion among susceptible pregnant women 1.5% (0.2–1.9) endemic, 13.0% (8.7–23.1) epidemic (PMID 10188660). An unselected Norwegian cohort reported substantially higher rates — average annual seroconversion 15.5%, highest annual estimate 31.6% ([PMID 28759773](https://pubmed.ncbi.nlm.nih.gov/28759773/)) — an outlier worth flagging.
- **Susceptibility (seronegativity) of women of childbearing age:** "26% in Belgium, 38% in England and Wales, 43.5% in Finland, 39.9% in Italy, and 36.8% in Poland" (PMID 39768374).
- **2024–2025 epidemic context.** Denmark: an epidemic in Q1 2024 with peak incidence 3.5× the 2017 epidemic; of 648 laboratory-confirmed cases, 20.1% (130/648) were pregnant; severe adverse outcomes in **12.3% (16/130)** of pregnant people, including fetal anaemia, fetal hydrops and miscarriage (Nordholm AC, Trier Møller F, Fischer Ravn S, et al. "Epidemic of parvovirus B19 and disease severity in pregnant people, Denmark, January to March 2024." *Euro Surveill* 2024;29(24):2400299; **PMID 38873795**; DOI 10.2807/1560-7917.ES.2024.29.24.2400299; PMCID PMC11177569). ECDC followed reports from several EU/EEA countries of substantial increases in B19V detection, with 14 further member states subsequently reporting increases (ECDC brief, 5 June 2024). Hungary: 59 confirmed infections in 2024 versus 8 in 2023, associated with genotype 1a2 (PMID 39893614). United States: IgM positivity rose "from 3.3% during mid-February (week 7) to a peak of 9.6% in late June (week 27)" in 2024, fell to 2.0% by week 44, then rose again "from 2.8% in mid-November 2024 (week 46) to 7.3% in early May 2025 (week 19)"; first-quarter 2025-versus-2024 positivity ratio 1.8 (1.6–2.0), highest in children aged 10–14 years at 2.2 (1.5–3.0); CDC issued a Health Advisory in August 2024 (MMWR 2025;74:404–406; DOI 10.15585/mmwr.mm7423a3). An Italian referral-centre study found the 2024 outbreak's "fetal threats being similar to the pre‐2024 period," and the newest meta-analysis agrees quantitatively: intrauterine demise did not differ between the 2023–2024 wave and prior waves (OR 0.84, 0.46–1.54; P=.58), nor did fetal anemia signs (OR 1.13, 0.82–1.56; P=.46), with IUT non-significantly higher in the recent wave (OR 1.74, 0.90–3.34; P=.09) (PMID 41819197). **Interpretation: the 2024 surge increased the number of affected pregnancies, not the per-case severity.**

### Inheritance — **not applicable**

There is **no inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effect, consanguinity role, or carrier frequency** for fetal parvovirus syndrome; it is acquired by infection. For knowledge-base purposes the appropriate encoding is "not inherited / infectious etiology." The only heritable element with disease relevance is **protective**: the p blood-group phenotype, which abolishes susceptibility (PMID 8139629). The p phenotype is itself rare and its population frequency was not retrieved here.

### Population demographics

- **Affected populations:** anyone pregnant and seronegative. Seroprevalence rises with age — ~15% of preschool children, ~50% of young adults, ~85% in older adulthood (PMID 39768374) — so **younger pregnant people and those in their first pregnancies with few older children are more likely to be susceptible, while those with multiple school-age children are more likely to be exposed**; the Danish data show the exposure gradient dominates (OR up to 7.54 for ≥3 children, PMID 10188660).
- **Geographic distribution:** worldwide. Regional seroprevalence varies: ~69.2% (4,097/5,924) IgG in a German subgroup of asymptomatic pregnant women, versus 35–50% in a tropical-region estimate. Epidemics are temperate-seasonal (Q2 peak, MMWR 2025;74:404–406).
- **Variant geography:** genotype 1a2 in Hungary/Europe 2023–2024 (PMID 39893614); genotype 1 in Brazil (PMIDs 37754223, 31508787). Genotype 2/3 geography not retrieved.
- **Sex ratio:** no sex predilection for the fetal syndrome was reported in any retrieved source. (For context, in B19 encephalitis across all ages the split was 59.7% men / 40.24% women, PMID 40918858 — not transferable to the fetopathy.) **Record as: not established / presumed 1:1.**
- **Immunocompromised subpopulation:** pooled anti-B19 IgG 43.6% (23.5–66.1), IgM 5.10% (2.10–12.10) and B19 DNA 6.40% (4.10–9.90) among 2,122 HIV patients across 16 studies (Mohamed SOO et al. *Avicenna J Med* 2024;14(4):185–193; **PMID 40084227**; PMCID PMC11896723) — relevant to co-infected pregnancies, though no fetal outcome data were given.

---

## 10. Diagnostics

### Maternal diagnosis

Serology first. "Maternal infection is diagnosed primarily through antibody detection, though PCR (Polymerase Chain Reaction) for viremia is also available," and "Testing is typically conducted when exposure is confirmed or when ultrasound findings indicate hydrops fetalis or unexplained fetal anemia" (PMID 39768374). Kinetics: IgM aligns with symptom onset at 10–12 days post-infection and "remains positive for up to 3 months, while IgG antibodies persist for life" (PMID 39768374). Interpretation: IgM+/IgG− indicates very recent infection or a false positive; IgM+/IgG+ indicates recent infection; IgM−/IgG+ indicates immunity. CDC's commercial-lab surveillance used an FDA-approved enzyme immunoassay with detection at "an index value >1.1" (MMWR 2025;74:404–406). **LOINC codes for B19 IgM/IgG assays were not retrieved in this session** and should be looked up before encoding.

### Fetal diagnosis and surveillance

1. **Serial ultrasound** every 1–2 weeks for up to 12 weeks post-maternal-infection (PMID 39768374), looking for hydrops, cardiomegaly, effusions, ascites, placental thickening, and growth restriction.
2. **Middle cerebral artery peak systolic velocity (MCA-PSV) Doppler** is the pivotal non-invasive test for fetal anemia. Threshold: >1.5 multiples of the median (MoM). Malutan et al. describe it as "accurate in identifying anemia using a PSV threshold of >1.5 MoM from 18 weeks of amenorrhea"; Olejniczak et al. state "A value over 1.5 multiples of the median (MoM) supports the diagnosis of severe fetal anemia" and in their series an IUT was planned when MCA-PSV exceeded 1.5 MoM, with admission values as high as 89.00 cm/s (3.02 MoM) in Case 6 (PMID 39334570). A review cites sensitivity of 100% with a 12% false-positive rate for moderate-to-severe anemia. Using MCA-PSV reduces invasive procedures.
3. **Amniotic fluid PCR** for B19V DNA: "Detection of B19V DNA in amniotic fluid obtained through amniocentesis is the most common method" (PMID 39768374); in practice performed with simultaneous microarray to exclude aneuploidy (PMID 39334570). Reported accuracy: "IgM serology correctly diagnosed 94.1% of cases, while PCR accurately diagnosed 96.3%" (PMID 39768374).
4. **Fetal blood sampling (cordocentesis)** confirms the degree of anemia and thrombocytopenia and permits immediate transfusion in the same procedure. **Fetal blood viral load is prognostically informative** for brain injury (11.5 vs 9.5 log₁₀ copies/mL, P=0.05; PMID 30032153).
5. **Fetal MRI** detects cerebral lesions in a substantial minority — 28.6% (17.0–43.9) pooled on prenatal MRI, and the newest meta-analysis suggests this "may support adding MRI" to the workup of transfused cases (PMID 41819197); 7/27 (26%) in the Paris series (PMID 30032153).
6. **Post-mortem / placental histopathology:** characteristic intranuclear inclusions, confirmed by immunohistochemistry and PCR. Method performance differs between studies: Quemelo et al. found inclusions in 2/34 (5.9%) non-immune hydrops cases and judged IHC the best method (PMID 17505669), whereas Landolsi H et al. (*Pathol Biol (Paris)* 2009;57(3):e1–7; **PMID 18243574**) found IHC negative in all 29 samples with nested PCR positive in five, concluding nested PCR was the most sensitive method on FFPE tissue and that more than one method is needed to confirm B19 involvement in hydrops. **Encode both; they disagree.**

### Genetic testing

**Not applicable for diagnosis of this disease.** No WGS, WES, gene panel, single-gene test, karyotype, FISH, mtDNA or repeat-expansion test diagnoses fetal parvovirus syndrome. **Chromosomal microarray and karyotype have a defined role only as differential-diagnostic tests** to exclude aneuploidy and CNVs as alternative causes of non-immune hydrops (PMID 39334570). Metagenomic sequencing has an emerging diagnostic role in atypical presentations: a full B19 genome was identified in neonatal CSF by metagenomic sequencing — "The complete B19 complete genome was subsequently identified in her CSF" (PMID 37754223).

### Omics-based diagnostics

No validated transcriptomic, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for this condition in the retrieved literature. Quantitative B19V DNA PCR on fetal blood functions as the closest thing to a molecular prognostic assay (PMID 30032153). One candidate placental biomarker appears at case-report level: an sFlt-1/PlGF ratio of 264 accompanying placental thickening (PMID 39334570).

### Clinical criteria and differential diagnosis

No formal society diagnostic criteria were retrieved. The working definition is: maternal serological evidence of recent B19 infection plus fetal B19 DNA (amniotic fluid or fetal blood) and/or compatible fetal findings (anemia by MCA-PSV or fetal blood sampling, hydrops).

**Differential diagnosis of non-immune hydrops fetalis** — the clinical context in which this disease is usually found — includes: red-cell alloimmunisation (the comparator in PMID 37231949, distinguished by maternal antibody screen and typically later gestational presentation: 27.37 ± 4.67 vs 22.91 ± 3.36 weeks, P=0.002); aneuploidy and CNVs (excluded by microarray/karyotype); structural cardiac disease and arrhythmia; other congenital infections (CMV, toxoplasmosis, syphilis — the TORCH panel, cf. PMID from the TORCH seroprevalence study, DOI 10.1016/j.jiph.2024.102537); alpha-thalassaemia major; twin-twin transfusion and other monochorionic complications (note that intertwin anastomoses can confound anemia assessment — transfusing one twin raised the co-twin's haemoglobin, PMID 42730057); lysosomal storage disorders; and chylothorax/lymphatic malformation. A practical rule from the retrieved literature: "each case of fetal hydrops should be screened for parvovirus B19 infection" (PMID 39334570, from the summarised portion of the text — treat as the authors' recommendation).

### Screening

**Routine antenatal screening is not standard.** "Currently, routine antenatal serologic screening for parvovirus B19 immunity is not formally recommended," and the cited guideline grade is "Routine testing for parvovirus immunity in low-risk pregnancies is not recommended (II-2E)" (PMID 39768374). The same paper's abstract nonetheless opens the door: "Routine screening for parvovirus B19 infection can be considered in communities where infection is common" (PMID 39768374). Current CDC practice is targeted: providers should consider testing "pregnant women who might have been exposed to B19" (MMWR 2025;74:404–406). Newborn screening, carrier screening and cascade screening are **not applicable**.

---

## 11. Outcome / Prognosis

### Mortality

The prognostic denominator matters enormously, and the newest meta-analysis separates the two cleanly (Sorrenti et al., PMID 41819197):

| Outcome | Confirmed **fetal** infection | **Maternal** infection |
|---|---|---|
| Intrauterine demise | **38.7%** (95% CI 27.3–51.6) | **7.3%** (4.6–11.3) |
| Intrauterine transfusion required | 34.9% (21.9–50.7) | 15.3% (7.9–27.6) |

From the maternal-infection perspective, Xiong YQ, Tan J, Liu YM, et al. "The risk of maternal parvovirus B19 infection during pregnancy on fetal loss and fetal hydrops: A systematic review and meta-analysis." *J Clin Virol* 2019;114:12–20 (**PMID 30897374**; DOI 10.1016/j.jcv.2019.03.004; 36 studies) found maternal B19 infection associated with fetal loss (OR 2.68, 95% CI 2.02–3.55), spontaneous abortion (OR 2.42, 1.76–3.33) and stillbirth (OR 3.53, 1.91–6.54), with incidence among infected women of 7.6% (5.5–9.5) for fetal loss and 9.3% (5.6–13.0) for fetal hydrops.

Hydrops is the dominant prognostic factor (Bascietto et al., PMID 29785793): miscarriage OR 11.5 (2.7–49.7) and perinatal death OR 4.2 (1.6–11.0) with hydrops versus without; fetal loss after IUT OR 9.8 (2.8–34.6) with hydrops.

Survival with intrauterine transfusion:

- Early IUT (<20 weeks), 93 IUTs in 55 fetuses: fetal death in 11/55 (20.0%), **survival 80.0% (44/55)**; hydrops present in 38.2% (21/55) and strongly associated with fetal death (P=0.001) (PMID 28633140).
- Hydropic fetuses, multicentre (9 centres, France/Belgium/Czech Republic, 2014–2024), 78 analysed: **perinatal survival without severe brain injury 59.0% (46/78)**; unfavourable outcome 41.0% (32/78) comprising stillbirth 20 (25.6%), termination 9 (11.5%), continuation despite severe neurological findings 1 (1.3%), neonatal death 2 (2.6%) (Parent M, Maurice P, Van den Eede E, et al. *Ultrasound Obstet Gynecol* 2026;67(3):312–319; **PMID 41630156**).
- Single-centre B19 IUT cohort: 3/18 (16.67%) died in utero after IUT (Berezowsky A, Hochberg A, Regev N, Weisz B, Lipitz S, Yinon Y. *Fetal Diagn Ther* 2023;50(3):206–214; **PMID 37231949**; DOI 10.1159/000530993).
- Review-level comparison: "IUT has reduced mortality rates from approximately 50% to 18%," with "a survival rate of 82% for transfused fetuses compared to 55% for those who did not receive transfusions" (PMID 39768374, cited-literature figures).

**No 5-year or 10-year survival framework applies**; the condition is resolved or lethal in utero or in the neonatal period, and survivors have normal general health (see below).

### Morbidity, function and long-term outcome

- **Neurodevelopment after IUT for hydrops (the landmark study):** Nagel HT, de Haan TR, Vandenbussche FP, Oepkes D, Walther FJ. "Long-term outcome after fetal transfusion for hydrops associated with parvovirus B19 infection." *Obstet Gynecol* 2007;109(1):42–47 (**PMID 17197586**; DOI 10.1097/01.aog.0000249611.67873.94; level of evidence III). 25 IUTs in 24 hydropic fetuses, 1997–2005. Of 16 survivors followed from 6 months to 8 years: **11 (68%) normal, 5 (32%) with delayed psychomotor development (mild in 3, severe in 2)**. Growth and general health were normal in all; 2 children had minor congenital defects. Crucially, neurodevelopmental status did not correlate with pre-transfusion haemoglobin, platelet count or pH, and the authors hypothesise that fetal B19 infection may cause central nervous system damage directly.
- **Pooled estimates:** abnormal neurodevelopmental outcome 9.5% (2.6–20.2) with hydrops versus 0.0% (0.0–7.5) without, and abnormal brain imaging 9.8% (2.5–21.0) versus 0.0% (0.0–7.0) — with the explicit caveat that statistical power was inadequate (PMID 29785793).
- **Neuroimaging versus function:** Berezowsky et al. compared 18 B19 fetuses with 53 red-cell-alloimmunised fetuses receiving IUT (2006–2019). B19 fetuses presented earlier (22.91 ± 3.36 vs 27.37 ± 4.67 weeks, P=0.002) and were far more often hydropic (93.33% vs 16.98%, P<0.001). **Abnormal neuroimaging: 4/15 (26.7%) of B19 survivors versus 2/53 (3.8%) of alloimmunised (P=0.005)** — yet neurodevelopmental delay rates did not differ between groups at mean ages 3.65 and 6.53 years. The authors conclude the link between imaging findings and long-term outcome "needs further study" (PMID 37231949). **This is the central unresolved prognostic question: imaging abnormalities are substantially more common after B19 than after alloimmunisation, but a corresponding functional excess has not been demonstrated.**
- **Reassuring population-level data:** Miller et al., as summarised by Malutan et al., found "no increased risk of adverse outcomes was observed in children of mothers with parvovirus infection during pregnancy, assessed at 1 year (182 children) and 7–10 years (129 children)," and "most newborns do not experience lasting adverse effects, though further research is warranted" (PMID 39768374). Reconciliation: cohorts defined by *maternal* infection look benign; cohorts defined by *hydrops requiring IUT* do not.
- **Complications:**
  - Procedure-related: cordocentesis-associated hemorrhage with acute hypovolemia, requiring emergent intracardiac transfusion (Sarno AP Jr et al. *Fetal Diagn Ther* 2007;22(2):124–127; **PMID 17139168**); fetal intracranial hemorrhagic complications following IUT (Hong J et al. *Ultrasound Obstet Gynecol* 2025;66(3):372–374; **PMID 40509927**). Severe thrombocytopenia (38% in one series) compounds this risk.
  - Neonatal death in preterm survivors: in an eight-case Polish series, "intrauterine fetal death occurred in four out of the eight fetuses"; one neonate delivered at 26 weeks at 910 g died on day 5, another died 1 hour after delivery at 26 weeks (PMID 39334570).
  - Persistent postnatal anemia requiring transfusion, sometimes IVIG-responsive; a 2023 case report describes a newborn with severe congenital anemia who became transfusion-independent after IVIG ([DOI 10.1186/s40748-023-00164-2](https://dx.doi.org/10.1186/s40748-023-00164-2)), and a 2015 report describes persistent viremia with chronic anemia responding to IVIG, viral load detectable for over a year ([PMC4539735](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539735)).
  - Cardiac: "Parvovirus-related myocarditis can lead to severe dilated cardiomyopathy, sometimes requiring heart transplant surgery" (PMID 39768374); in paediatric B19 myocarditis more broadly, up to 47% required mechanical circulatory support and 5–42% transplantation (PMID 40719608).
  - Maternal: preeclampsia/mirror syndrome (PMID 42730057).
- **Recovery potential:** high in non-hydropic fetuses with or without treatment (spontaneous resolution 49.6%; post-IUT resolution 100%, 57.3–100, albeit on small numbers) and moderate in hydropic fetuses with IUT (55.1%, 34.0–75.3) (PMID 29785793).
- **Quality of life:** no EQ-5D/SF-36/PROMIS data retrieved. **Gap.**

### Prognostic factors

| Factor | Direction and effect | Source |
|---|---|---|
| **Hydrops** | The dominant adverse factor: miscarriage OR 11.5, perinatal death OR 4.2, post-IUT loss OR 9.8 | PMID 29785793 |
| **Post-transfusion haemoglobin >9.3 g/dL** (after 1st or 2nd IUT) | **Protective:** aOR 0.6 (0.4–0.8) for unfavourable outcome. "achieving higher post-transfusion Hb levels appears to be an important factor in improving survival outcomes" | PMID 41630156 |
| **Femur length Z-score < −2** | Adverse: aOR 5.4 (1.3–27.0) | PMID 41630156 |
| **Fetal blood viral load** | Adverse, and the *only* factor associated with brain lesions: 11.5 vs 9.5 log₁₀ copies/mL, P=0.05 | PMID 30032153 |
| **Gestational age at maternal infection <20 weeks** | Adverse (loss 13% vs 0.5%) | PMID 39768374 |
| Transplacental vs transamniotic puncture route | **Not** significant | PMID 41630156 |
| Pre-transfusion Hb, platelet count, pH | **Not** correlated with neurodevelopmental outcome | PMID 17197586 |
| Severity of fetal anemia/acidemia | Not predictive of neurodevelopment | PMID 17197586 |

**Candidate prognostic biomarker:** quantitative fetal-blood B19V DNA load (PMID 30032153). No FDA-qualified biomarker exists for this indication.

---

## 12. Treatment

### Pharmacotherapy

**There is no antiviral therapy.** "No antiviral medication exists to treat B19 infection" (MMWR 2025;74:404–406). In paediatric B19 myocarditis, "no antivirals have been evaluated" (PMID 40719608). NCIT concept: antiviral agent (no specific agent applies).

**Intravenous immunoglobulin (IVIG)** is the only systemic pharmacotherapy with retrieved evidence in this setting, and the evidence is weak.
- Pregnancy-specific: Lee R, Garry D, Herrera K, et al. "Intravenous immunoglobulin (IVIG) therapy in pregnancies complicated by acute Parvovirus B19 infection in the second trimester: a case series." *Case Rep Perinat Med* 2025;14(1):20250010 (**PMID 40969285**; PMCID PMC12443160). Two pregnancies treated with IVIG as an alternative to percutaneous umbilical blood sampling (PUBS) and IUT. The authors propose roles in erythropoietic suppression with low reticulocytes, in patients with elevated MCA-PSV who decline PUBS/IUT, and where cord-insertion access is difficult or PUBS failed or is relatively contraindicated (significant abdominal surgery, high BMI). **Two cases — hypothesis-generating only.**
- In B-cell-depleted women, IVIG "gave rapid clinical and laboratory improvement, but all three had persistent B19V DNAemia" (PMID 41679128) — i.e. IVIG modulates disease without clearing virus in the absence of B-cell function.
- Neonatal/postnatal: IVIG achieved transfusion independence in congenital anemia from gestational B19 ([DOI 10.1186/s40748-023-00164-2](https://dx.doi.org/10.1186/s40748-023-00164-2)) and resolved chronic postnatal anemia in persistent viremia ([PMC4539735](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539735)).
- NCIT concept: intravenous immunoglobulin therapy. **No hyperimmune B19 globulin product or trial was retrieved.**

Immunomodulatory therapy (corticosteroids, IVIG) is used in up to 58% of paediatric B19 myocarditis cases (PMID 40719608), and IFN-β for six months normalised NT-proBNP and improved LVEF and NYHA class in B19-associated inflammatory cardiomyopathy, though the authors judge the evidence insufficient to settle causation (Krych S et al. *Int J Mol Sci* 2024;25(15):8127; **PMID 39125696**). Neither is established fetal therapy.

**Pharmacogenomics:** not applicable; no genotype-guided therapy exists.

### The definitive intervention: intrauterine transfusion (IUT)

"If fetal anemia is suspected, intrauterine transfusion is indicated to increase fetal survival" (PMID 39334570, abstract). NCIT concept: intrauterine transfusion / fetal blood transfusion.

- **Indication:** MCA-PSV >1.5 MoM, and/or hydrops with confirmed or suspected fetal anemia. In one centre "an IUT was planned when MCA-PSV exceeded 1.5 MoM" ([PMC11430279](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430279)).
- **Technique:** cordocentesis with transfusion of packed red cells, with platelets co-transfused in some protocols (PMID 17197586). Route (transplacental vs transamniotic) did not affect outcome (PMID 41630156). Technical variants reported: a **double-needle technique** for early severe anemia (Jouannic JM, Franchinard L, Guilbaud L, Dugas A, Dhombres F, Maurice P. *Ultrasound Obstet Gynecol* 2025;66(2):250–251; **PMID 40525387**); **intraperitoneal transfusion** for very early hydrops (Castellani R, Fratelli N, Sartori E, Prefumo F. *Fetal Diagn Ther* 2020;47(5):448; **PMID 31185478**); **intracardiac transfusion** as a salvage procedure (Allaf MB, Matha S, Chavez MR, Vintzileos AM. *J Ultrasound Med* 2015;34(11):2107–2109; **PMID 26446819**; and PMID 17139168).
- **Target:** post-transfusion Hb >9.3 g/dL after the first or second IUT is associated with lower risk of unfavourable outcome (aOR 0.6, 0.4–0.8) (PMID 41630156) — an actionable procedural target.
- **Repeat transfusions** are often needed (93 IUTs for 55 fetuses, PMID 28633140; four transfusions in one case, PMID 39334570).
- **Monochorionic twins require individual assessment of each fetus**, because a single large arterio-arterial anastomosis can produce major intertwin blood exchange — "Transfusion of one twin was followed by an immediate rise in hemoglobin in the co-twin" (PMID 42730057).
- **Outcomes:** see §11. Response is good: resolution after IUT 55.1% (hydropic) and 100% (non-hydropic) (PMID 29785793); survival 80% with early IUT (PMID 28633140); but 41% unfavourable outcome in established hydrops (PMID 41630156).
- **Adverse events:** fetal bradycardia, cordocentesis-site hemorrhage, acute hypovolemia (PMID 17139168), fetal intracranial hemorrhage (PMID 40509927), and procedure-related fetal loss. FAERS/MedWatch are not applicable to a procedure.

### Other modalities

- **Surgical/interventional beyond IUT:** none for the fetus. Postnatally, heart transplantation for B19-associated dilated cardiomyopathy (5–42% in paediatric myocarditis series, PMID 40719608) and mechanical circulatory support (up to 47%).
- **Supportive care:** neonatal transfusion, phototherapy/exchange for hyperbilirubinemia (not specifically documented in retrieved sources), ventilatory support for hydropic preterm neonates (implied by the 26-week deliveries in PMID 39334570), and planned delivery at a tertiary centre. Malutan et al. recommend that "Newborns with fetal anemia requiring IUT, myocarditis, or hydrops should undergo regular pediatric examination" (PMID 39768374).
- **Rehabilitation:** developmental follow-up and early intervention for the ~1/3 of hydropic IUT survivors with psychomotor delay (PMID 17197586). No disease-specific rehabilitation protocol retrieved.
- **Gene therapy, cell therapy, RNA-based therapy, targeted therapy, checkpoint immunotherapy, CAR-T:** **none applicable or in development** for this condition in the retrieved literature.
- **Experimental treatments / NCT identifiers:** I retrieved no active clinical trial of fetal therapy for B19 infection. The only trial identifier retrieved in this session is a **vaccine** trial, NCT00379938 (VAI-VP705, recombinant B19 capsids ± MF59 adjuvant), listed as **Terminated**, with no results found.

### Treatment algorithm (synthesised from the above)

1. Exposure or compatible maternal illness → B19 IgM and IgG.
2. IgM−/IgG+ → immune; reassure. IgM−/IgG− → susceptible; counsel on exposure reduction; consider repeat serology.
3. IgM+ (± IgG+) → refer to fetal medicine. "There is now a consensus that once maternal infection is diagnosed, the woman should be referred to a clinician who can screen for fetal anaemia with MCA Dopplers and who can perform or arrange treatment" ([PMC11430279 context](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430279)).
4. Serial ultrasound + MCA-PSV every 1–2 weeks for up to 12 weeks (PMID 39768374).
5. MCA-PSV >1.5 MoM or hydrops → fetal blood sampling + IUT, targeting post-IUT Hb >9.3 g/dL (PMID 41630156); consider amniotic fluid PCR + microarray to confirm etiology and exclude aneuploidy; consider fetal MRI (PMID 41819197).
6. Non-hydropic, normal MCA-PSV → expectant management; spontaneous resolution is likely (PMID 29785793).
7. Postnatal: haematological surveillance, cardiac assessment, neuroimaging and structured developmental follow-up; IVIG for persistent transfusion-dependent anemia.

**Personalised medicine:** there is no genotype-guided therapy. The nearest analogue to precision management is risk stratification by hydrops status, fetal viral load and post-IUT haemoglobin.

---

## 13. Prevention

### Primary prevention

- **No vaccine is licensed.** A 2021 review states there is no licensed vaccine for parvovirus B19 "although there are promising new candidates" ([PMC8402426](https://pmc.ncbi.nlm.nih.gov/articles/PMC8402426)). The most advanced trial retrieved, NCT00379938 (recombinant B19 capsids ± MF59), is listed as Terminated with no published results. Preclinical work continues on empty virus-like particles, including VLPs produced in *Hansenula polymorpha* yeast described as "a promising candidate immunogen for HPV B19 vaccine development"; VP1/VP2 VLPs "better represent the parvovirus B19 virion compared to VP2 VLPs and elicit neutralizing antibodies, often directed against VP1u"; and an identified bottleneck is that "an outstanding barrier to the advancement of parvovirus B19 vaccine candidates has concerned the neutralization assay" ([NIH tech transfer TAB-2560](https://www.techtransfer.nih.gov/tech/TAB-2560); [PMC9695803](https://pmc.ncbi.nlm.nih.gov/articles/PMC9695803)). **A vaccine would be the single highest-impact preventive intervention for this disease and does not exist.** I retrieved no 2024–2026 clinical trial activity.
- **Exposure reduction:** CDC suggests pregnant women and others at increased risk "might consider using additional prevention strategies, such as wearing a mask around other persons" (MMWR 2025;74:404–406). Given that household exposure to one's own school-age children carries 55.4% of the population-attributable risk and occupational exposure only 6.0% (PMID 10188660), work exclusion of childcare staff is a low-yield strategy at population level — a point the knowledge base should record, since it is counter-intuitive and policy-relevant. **No trial evidence that any behavioural intervention reduces fetal outcomes was retrieved.**
- **Hand hygiene / respiratory etiquette** are implied but were not supported by retrieved effectiveness data for B19.

### Secondary prevention (early detection)

This is where the real preventive leverage lies: targeted serological testing after exposure, followed by MCA-PSV surveillance to detect anemia before decompensation, then IUT. Using MCA-PSV in at-risk pregnancies reduces the number of invasive procedures ([PMC11430279](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430279)). CDC: "Health care providers caring for pregnant patients should remain vigilant for signs of reduced fetal movement or evidence of hydrops, which could be associated with B19 infection," and "Among pregnant women, health care providers should remain vigilant for fetal complications related to B19 infection" (MMWR 2025;74:404–406).

**Universal antenatal screening is not recommended** (II-2E), though consideration "in communities where infection is common" has been floated (PMID 39768374). This question is formally open; the 2024 review's title — "Do We Screen for Fifth Disease or Not?" — reflects that.

### Tertiary prevention

Prevention of complications in affected pregnancies = timely IUT with adequate post-transfusion haemoglobin (PMID 41630156), delivery at a centre with neonatal intensive care, structured neonatal haematological and cardiac surveillance, and developmental follow-up (PMID 39768374).

### Genetic counselling, carrier screening, PGD, prenatal genetic testing

**Not applicable.** This is an infectious fetopathy with no heritable risk and no recurrence risk after maternal seroconversion (lifelong IgG, PMID 39768374). Prenatal *infectious* testing (amniotic fluid PCR) applies; prenatal *genetic* testing does not, except to exclude differentials.

### Public health

- **Surveillance.** B19 "is not systematically monitored" in many countries; Denmark is establishing national laboratory-based surveillance in response to the 2024 epidemic (PMID 38873795). CDC relies on commercial-laboratory IgM data and notes these estimates "might be an undercount because they relied on clinician testing" (MMWR 2025;74:404–406). ECDC has issued a formal threat assessment (5 June 2024). A German group concludes the resurgence "underscores the need for heightened clinical awareness, early testing in high-risk populations, and sustained surveillance to anticipate future outbreaks" ([DOI 10.1007/s15010-025-02598-6](https://link.springer.com/article/10.1007/s15010-025-02598-6)).
- **Blood safety:** B19 is a known blood-product contaminant; no retrieved source addressed donor screening in this session.
- **Prophylaxis:** no licensed post-exposure prophylaxis. IVIG has not been evaluated as post-exposure prophylaxis in pregnancy in the retrieved literature.

---

## 14. Other Species / Natural Disease

**Important taxonomic caveat for the knowledge base:** human parvovirus B19 (taxId 10798) is host-restricted to humans, and the animal "parvovirus" fetal syndromes below are caused by **different viruses in different genera**. They are comparative-pathology analogues, not the same disease, and should not be conflated. I retrieved no report of natural B19 fetopathy in any non-human species.

### Comparative fetal/neonatal parvovirus disease in animals

- **Porcine parvovirus (PPV) — SMEDI syndrome.** SMEDI = stillbirth, mummification, embryonic death, and infertility in swine; PPV is its more important cause (the term can also encompass porcine enterovirus). WOAH material notes reproductive failure is more likely in gilts than sows, and that "both live and mummified foetuses may be born into litters" ([WOAH, infection with parvoviruses](https://www.woah.org/app/uploads/2022/02/parvoviruses-infection-with.pdf)). Timing governs outcome, as in humans: infection in the first 30 days of fetal life may cause death and resorption of all or some fetuses, with immunotolerant healthy piglets possible in the same litter ([SMEDI overview](https://wikipedia.com/wiki/SMEDI)). PPV NS1 has been studied in relation to placental apoptosis in pigs (Zhang J, Fan J, Li Y, et al. *Viruses* 2019;11(4):E389; **PMID 31027293**) — a direct mechanistic parallel to B19 NS1-induced apoptosis. **High veterinary and economic importance** (herd productivity loss).
- **Canine parvovirus (CPV-2) — neonatal/in-utero myocarditis.** Puppies of naive dams infected within 2 weeks postpartum, or less commonly late in utero, are susceptible to cardiomyocyte infection and necrotising myocarditis with high mortality; death is often sudden at 3–4 weeks of age. A 2017 study reported that perinatal parvoviral infection causes necrotising myocarditis resulting in acute high mortality or progressive cardiac injury ([Penn State, parvovirus myocarditis and myocardial fibrosis in young dogs](https://pure.psu.edu/en/publications/parvovirus-infection-is-associated-with-myocarditis-and-myocardia/)). In utero infection can rarely lead to abortion or generalised viral replication in numerous fetal organs where maternal immunity is absent. Widespread vaccination has greatly diminished the incidence of puppy myocarditis — **a natural experiment showing what a B19 vaccine could achieve.** Note the explicit caution in that literature that direct extrapolation from canine to human infection is not appropriate.

### Comparative biology

Shared pattern across *Parvovirinae*: tropism for rapidly dividing cells; NS1 as the cytotoxic/apoptotic effector; fetal and neonatal vulnerability determined by gestational timing; and maternal antibody as the decisive protective factor. Divergence: B19 targets erythroid progenitors and causes anemia-driven hydrops, CPV-2 targets cardiomyocytes and intestinal crypts, PPV causes generalised fetal death and mummification. **Evolutionary conservation of the NS1 apoptotic mechanism is supported by the porcine NS1/placental apoptosis work (PMID 31027293) alongside the human NS1 data (DOI 10.3389/fcimb.2018.00166).**

### Orthologous host genes

The relevant orthology is of **host entry factors**, not of a disease gene: *AXL* and globoside-synthase orthologues exist across mammals. **I did not retrieve NCBI Gene IDs for these orthologues in this session and do not assert them.** VBO breed identifiers: not applicable to a human infectious fetopathy; for the animal analogues, breed is not the relevant stratifier (parity and vaccination status are).

### Transmission and zoonotic potential

**No zoonotic potential.** B19 is a human virus; PPV and CPV-2 do not infect humans. I retrieved no evidence of cross-species susceptibility in either direction. OMIA entries were not retrieved in this session.

---

## 15. Model Organisms

**This is the weakest-evidence section of the report, and the weakness is intrinsic to the disease rather than to the search.** B19V is strictly host-restricted and erythroid-tropic, and I retrieved **no animal model of fetal parvovirus syndrome** — no mouse, rat, zebrafish, *Drosophila* or *C. elegans* model, no knockout/knock-in/transgenic/conditional/humanised line, and no MGI/RGD/ZFIN/IMPC/KOMP/IMSR record for this condition. The knowledge base should record "no established in vivo model" rather than leave the field empty, because the absence is itself a substantive research finding.

What does exist, from the retrieved literature, is a set of **human primary-cell and tissue systems** that function as the field's models:

| System | Type | What it recapitulates | Evidence |
|---|---|---|---|
| **Ex vivo expanded human erythroid progenitor cells (EPCs)** from CD34+ precursors | In vitro, human primary cells | The core lesion: permissive infection, replication, cell-cycle arrest, apoptosis. The substrate for the genome-wide CRISPR-Cas9 screen that identified AXL; AXL silencing markedly reduced internalisation and replication | PMID 36630517 |
| **Primary human trophoblast (first-trimester vs term cytotrophoblast, syncytiotrophoblast, extravillous trophoblast)** | In vitro, human primary cells | The transmission interface: VP1uR and globoside expression pattern, EpoR-independence, greater susceptibility of proliferative first-trimester cytotrophoblasts | PMID 41706746 |
| **Choriocarcinoma-derived cytotrophoblast lines** | Immortalised cell line | Partial model; notably these lack globoside expression, a documented limitation | PMID 41706746 |
| **Bone marrow cultures from p-phenotype donors** | Ex vivo human | Receptor dependence: marrow "maintained normal erythropoiesis despite very high concentrations of virus" | PMID 8139629 |
| **Primary erythroid cells with NS1 expression constructs** | In vitro | NS1-specific G2 arrest (TAD2 domain, ATR–CDC25C–CDK1) and NS1-induced apoptosis independent of Fas–FasL | [PMC5354443](https://pmc.ncbi.nlm.nih.gov/articles/PMC5354443); [PMC112897](https://pmc.ncbi.nlm.nih.gov/articles/PMC112897) |
| **Porcine and canine parvovirus natural infection** | In vivo, other species, **different virus** | Fetal/neonatal parvovirus pathogenesis in general — NS1-mediated placental apoptosis (PPV, PMID 31027293), necrotising myocarditis (CPV-2) | see §14 |

**Phenotype recapitulation.** The EPC system reproduces the molecular and cellular lesion well (tropism, receptor usage, arrest, apoptosis) and is where essentially all mechanistic progress has been made. The trophoblast system reproduces the transmission step. **Neither reproduces the integrated organismal phenotype** — anemia-driven high-output failure, hydrops, myocarditis, cerebral injury, or the gestational-age dependence of outcome. Nothing retrieved models the fetal CNS injury that is the main outstanding clinical question.

**Limitations.** No in vivo model means: no preclinical platform for antiviral or vaccine efficacy against fetal disease; no way to test the direct-CNS-injury hypothesis (PMID 17197586) experimentally; and no way to separate virus-attributable from IUT-attributable brain injury (PMIDs 37231949, 40509927). Combined with the neutralisation-assay bottleneck in vaccine development, this is the principal structural obstacle in the field.

**Promising but unretrieved directions.** Trophoblast organoids and iPSC-derived erythroid systems would be the obvious next step, and placental explant/organoid work may well exist; I did not retrieve it in this session and therefore make no claim about it.

---

## Appendix A — Consolidated ontology term suggestions

**MONDO:** MONDO:0017453 (this disease); parents MONDO:0016511, MONDO:0025371.

**HPO:** HP:0001789 Hydrops fetalis · HP:0001790 Nonimmune hydrops fetalis · HP:0025716 Fetal anemia · HP:0001903 Anemia · HP:0001896 Reticulocytopenia · HP:0001873 Thrombocytopenia · HP:0001640 Cardiomegaly · HP:0012819 Myocarditis · HP:0001541 Ascites · HP:0001791 Fetal ascites · HP:0002202 Pleural effusion · HP:0025676 Fetal pleural effusion · HP:0001698 Pericardial effusion · HP:0025671 Fetal pericardial effusion · HP:0002240 Hepatomegaly · HP:0002910 Elevated circulating hepatic transaminase concentration · HP:0002904 Hyperbilirubinemia · HP:0001511 Intrauterine growth retardation · HP:0001561 Polyhydramnios · HP:0011414 Hydropic placenta · HP:0003826 Stillbirth · HP:0005268 Miscarriage. *No HPO term exists for "placentomegaly" (search returned 0 hits).*

**GO (BP):** GO:0006915 apoptotic process · GO:0006974 DNA damage response · GO:0007095 mitotic G2 DNA damage checkpoint signaling · GO:0030218 erythrocyte differentiation · GO:0046718 viral entry into host cell · GO:0006898 receptor-mediated endocytosis.
**GO (CC):** GO:0005634 nucleus · GO:0005886 plasma membrane · GO:0005768 endosome · GO:0005769 early endosome · GO:0005737 cytoplasm.

**CL:** CL:0000038 erythroid progenitor cell · CL:0000547 proerythroblast · CL:0000556 megakaryocyte · CL:0000351 trophoblast cell · CL:0000525 syncytiotrophoblast · CL:0000746 cardiac muscle cell · CL:0000115 endothelial cell.

**UBERON:** UBERON:0002371 bone marrow · UBERON:0002107 liver · UBERON:0000178 blood · UBERON:0002390 hematopoietic system · UBERON:0001987 placenta · UBERON:0000948 heart · UBERON:0000955 brain · UBERON:0002358 peritoneal cavity · UBERON:0002402 pleural cavity · UBERON:0002409 pericardial cavity · UBERON:0002097 skin of body.

**NCIT (clinical interventions):** intrauterine transfusion / fetal blood transfusion · cordocentesis (percutaneous umbilical blood sampling) · amniocentesis · intravenous immunoglobulin therapy · Doppler ultrasonography · fetal magnetic resonance imaging · chromosomal microarray analysis · polymerase chain reaction · supportive care · heart transplantation.

**CHEBI:** no disease-defining chemical entity. Candidates if the schema requires them: CHEBI:5932 (globoside is a glycosphingolipid — exact CHEBI ID **not retrieved; do not assert**). I deliberately omit CHEBI IDs I did not retrieve in this session.

**NCBI Taxonomy:** 10798 *Human parvovirus B19* / *Erythroparvovirus primate1*.

**Genes (host, susceptibility — not causal):** AXL; B3GALNT1 (globoside synthase; variant-level link to the p phenotype unverified here). HGNC IDs were not retrieved in this session and are not asserted.

---

## Appendix B — Explicit evidence gaps

These should be recorded as absences, not left blank:

1. **No OMIM entry, causal gene, pathogenic variant, inheritance pattern, penetrance, expressivity, anticipation, mosaicism, founder effect, consanguinity role, or carrier frequency** — infectious etiology.
2. **ICD-10 code unverified** (P35.8 probable; Mondo carries no ICD-10 xref; orpha.net inaccessible).
3. **Orphanet ORPHA:295 narrative content (prevalence, clinical description, management) not retrieved** — orpha.net served only a bot-check page.
4. **Prevalence/incidence per 100,000 for the fetal syndrome** — not available in any retrieved registry; only the derived 1/1,500–1/4,000 hydrops figure (ECDC).
5. **Sex ratio** — not established.
6. **Seroconversion-to-hydrops interval in weeks** — not stated in retrieved sources; inferred from the 1–2-weekly/12-week surveillance window.
7. **Quality-of-life instrument data (EQ-5D, SF-36, PROMIS)** — none exist for this condition.
8. **LOINC codes** for B19 IgM/IgG and B19 DNA PCR — not retrieved.
9. **B19 genotypes 2 and 3 geographic distribution** — not retrieved.
10. **No in vivo animal model of fetal B19 infection; no MGI/RGD/ZFIN/IMPC record.**
11. **No active clinical trial of fetal therapy; no licensed vaccine; the one vaccine trial retrieved (NCT00379938) is terminated with no results.**
12. **No epigenetic, transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset specific to this disease.**
13. **Causation of fetal CNS injury (direct neurotropism vs anemia/hypoxia vs iatrogenic IUT injury) is unresolved** — the single most important open mechanistic question, and the one most consequential for counselling.
14. **Whether universal antenatal B19 screening is net-beneficial is formally unsettled** (currently graded II-2E against in low-risk pregnancies).
15. Two retrieved mechanistic sources (the 2017 PLOS Pathogens NS1/G2-arrest paper and the 2018 Frontiers review) are cited by DOI/PMCID because I did not retrieve their PMIDs; the PPV placental-apoptosis and canine myocarditis veterinary sources are cited as retrieved, with the canine 2017 study's PMID not retrieved.

---

## Sources

- [MONDO:0017453 — EBI OLS4 API](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017453)
- [NCBI/ENA Taxonomy 10798 — Human parvovirus B19](https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/10798)
- [HPO term search API (ontology.jax.org)](https://ontology.jax.org/api/hp/search?q=hydrops%20fetalis&limit=5)
- [SNOMED CT 715197005 — Fetal parvovirus syndrome](https://art-decor.org/terminology/snomed/viewConcept/715197005)
- [PhenoDis 4093 — Fetal parvovirus syndrome (ICD-10 P35.8)](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4093)
- [MalaCards — Fetal Parvovirus Syndrome](https://www.malacards.org/card/fetal_parvovirus_syndrome)
- [GARD 4236 record](https://rarediseases.info.nih.gov/assets/singles/4236.json)
- Sorrenti S et al., *Am J Obstet Gynecol* 2026;235(3):506–521 — PMID 41819197, DOI 10.1016/j.ajog.2026.03.002
- Bascietto F et al., *Ultrasound Obstet Gynecol* 2018;52(5):569–576 — [PMID 29785793](https://www.pubmed.gov/29785793/), DOI 10.1002/uog.19092
- Xiong YQ et al., *J Clin Virol* 2019;114:12–20 — [PMID 30897374](https://www.pubmed.gov/30897374/), DOI 10.1016/j.jcv.2019.03.004
- Nagel HT et al., *Obstet Gynecol* 2007;109(1):42–47 — PMID 17197586, DOI 10.1097/01.aog.0000249611.67873.94
- Berezowsky A et al., *Fetal Diagn Ther* 2023;50(3):206–214 — [PMID 37231949](https://www.pubmed.gov/37231949/), DOI 10.1159/000530993
- Maisonneuve E et al., *Fetal Diagn Ther* 2019;46(1):1–11 — PMID 30032153, DOI 10.1159/000489881
- Hellmund A et al., *Fetal Diagn Ther* 2018;43(2):129–137 — PMID 28633140, DOI 10.1159/000477208
- Parent M et al., *Ultrasound Obstet Gynecol* 2026;67(3):312–319 — PMID 41630156, DOI 10.1002/uog.70174
- Hong J et al., *Ultrasound Obstet Gynecol* 2025;66(3):372–374 — PMID 40509927, DOI 10.1002/uog.29274
- Jouannic JM et al., *Ultrasound Obstet Gynecol* 2025;66(2):250–251 — PMID 40525387, DOI 10.1002/uog.29276
- Dupuis N et al., *Pregnancy (Hoboken)* 2026;2(5):e70460 — PMID 42730057, DOI 10.1002/pmf2.70460
- Castellani R et al., *Fetal Diagn Ther* 2020;47(5):448 — PMID 31185478, DOI 10.1159/000500117
- Allaf MB et al., *J Ultrasound Med* 2015;34(11):2107–2109 — PMID 26446819, DOI 10.7863/ultra.14.12011
- Sarno AP Jr et al., *Fetal Diagn Ther* 2007;22(2):124–127 — PMID 17139168, DOI 10.1159/000097110
- Nordholm AC et al., *Euro Surveill* 2024;29(24):2400299 — [PMID 38873795](https://pubmed.ncbi.nlm.nih.gov/38873795/), DOI 10.2807/1560-7917.ES.2024.29.24.2400299, [PMC11177569](https://pmc.ncbi.nlm.nih.gov/articles/PMC11177569/)
- [CDC MMWR 2025;74:404–406 — Parvovirus B19 Activity, United States, January 2024–May 2025](https://www.cdc.gov/mmwr/volumes/74/wr/mm7423a3.htm)
- [ECDC Threat Assessment Brief, 5 June 2024 — increased circulation of human parvovirus B19](https://www.ecdc.europa.eu/sites/default/files/documents/Risks%20posed%20by%20reported%20increased%20circulation%20of%20human%20parvovirus%20B19%20FINAL.pdf)
- [Resurgence of symptomatic PB19V infection in Germany, *Infection* 2025, DOI 10.1007/s15010-025-02598-6](https://link.springer.com/article/10.1007/s15010-025-02598-6)
- Malutan AM et al., *Life (Basel)* 2024;14(12):1667 — PMID 39768374, [PMC11678740](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11678740/), DOI 10.3390/life14121667
- Olejniczak O et al., *Children (Basel)* 2024;11(9):1037 — PMID 39334570, [PMC11430279](https://pmc.ncbi.nlm.nih.gov/articles/PMC11430279), DOI 10.3390/children11091037
- Valeur-Jensen AK et al., *JAMA* 1999;281(12):1099–1105 — [PMID 10188660](https://pubmed.ncbi.nlm.nih.gov/10188660/), DOI 10.1001/jama.281.12.1099
- Brown KE et al., *N Engl J Med* 1994;330(17):1192–1196 — PMID 8139629, DOI 10.1056/NEJM199404283301704
- Ning K et al., *Sci Adv* 2023;9(2):eade0869 — PMID 36630517, DOI 10.1126/sciadv.ade0869, [PMC9833669](https://pmc.ncbi.nlm.nih.gov/articles/PMC9833669)
- Suter C et al., *PLoS Pathog* 2026;22(2):e1013984 — PMID 41706746, DOI 10.1371/journal.ppat.1013984
- Quemelo PR et al., *Rev Inst Med Trop Sao Paulo* 2007;49(2):103–107 — PMID 17505669, DOI 10.1590/s0036-46652007000200007
- Landolsi H et al., *Pathol Biol (Paris)* 2009;57(3):e1–7 — PMID 18243574, DOI 10.1016/j.patbio.2007.11.001
- [Globoside receptor triggers structural changes in the B19 capsid — PMID 20826697](https://pubmed.ncbi.nlm.nih.gov/20826697/)
- [Globoside required post-entry, not for binding/internalisation — PMC8087101](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087101) and [PMC6798098](https://pmc.ncbi.nlm.nih.gov/articles/PMC6798098)
- Ganaie SS, Qiu J. *Front Cell Infect Microbiol* 2018;8:166 — [DOI 10.3389/fcimb.2018.00166](https://dx.doi.org/10.3389/fcimb.2018.00166)
- [NS1-induced G2 arrest via ATR–CDC25C–CDK1 — PMC5354443](https://pmc.ncbi.nlm.nih.gov/articles/PMC5354443) and [NS1-induced erythroid apoptosis — PMC112897](https://pmc.ncbi.nlm.nih.gov/articles/PMC112897)
- Veronese G et al., *Eur J Clin Invest* 2025;55(11):e70102 — PMID 40719608, DOI 10.1111/eci.70102
- Khatami A et al., *Microb Pathog* 2022;162:105207 — PMID 34563612, DOI 10.1016/j.micpath.2021.105207
- Krych S et al., *Int J Mol Sci* 2024;25(15):8127 — PMID 39125696, DOI 10.3390/ijms25158127
- Khawaja AA et al., *Cureus* 2025;17(8):e89551 — PMID 40918858, DOI 10.7759/cureus.89551
- Sharma K et al., *Virol J* 2025;22(1):42 — PMID 39972487, DOI 10.1186/s12985-025-02630-z
- Lee R et al., *Case Rep Perinat Med* 2025;14(1):20250010 — PMID 40969285, DOI 10.1515/crpm-2025-0010
- Karnbrock L et al., *J Neurol Sci* 2026;482:125796 — PMID 41679128, DOI 10.1016/j.jns.2026.125796
- Plavsic A et al., *Int J Mol Sci* 2025;26(11):5406 — PMID 40508215, DOI 10.3390/ijms26115406
- Li W et al., *Cureus* 2025;17(7):e88845 — PMID 40873821, DOI 10.7759/cureus.88845
- Mohamed SOO et al., *Avicenna J Med* 2024;14(4):185–193 — PMID 40084227, DOI 10.1055/s-0045-1801865
- Hunter LA, Ayala NK. *J Midwifery Womens Health* 2021;66(3):385–390 — PMID 34101977, DOI 10.1111/jmwh.13254
- Tóth F et al., *Arch Virol* 2025;170(2):45 — PMID 39893614, DOI 10.1007/s00705-025-06228-2
- Ferreira NE et al., *Curr Issues Mol Biol* 2023;45(9):6958–6966 — PMID 37754223, DOI 10.3390/cimb45090439
- Figueiredo RMP et al., *Rev Soc Bras Med Trop* 2019;52:e20190304 — PMID 31508787, DOI 10.1590/0037-8682-0304-2019
- Zhang J et al., *Viruses* 2019;11(4):E389 — PMID 31027293, DOI 10.3390/v11040389
- [WOAH — Infection with parvoviruses (porcine parvovirus / SMEDI)](https://www.woah.org/app/uploads/2022/02/parvoviruses-infection-with.pdf) and [SMEDI overview](https://wikipedia.com/wiki/SMEDI)
- [Parvovirus myocarditis and myocardial fibrosis in young dogs — Penn State](https://pure.psu.edu/en/publications/parvovirus-infection-is-associated-with-myocarditis-and-myocardia/)
- [Neonatal congenital anemia from gestational B19, IVIG-responsive — DOI 10.1186/s40748-023-00164-2](https://dx.doi.org/10.1186/s40748-023-00164-2) and [persistent viremia with chronic anemia — PMC4539735](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539735)
- [B19 vaccine status review — PMC8402426](https://pmc.ncbi.nlm.nih.gov/articles/PMC8402426), [VLP immunogen — PMC9695803](https://pmc.ncbi.nlm.nih.gov/articles/PMC9695803), [NIH tech transfer TAB-2560](https://www.techtransfer.nih.gov/tech/TAB-2560), [NCT00379938 archived record](https://webarchive.library.unt.edu/eot2008/20080916014222/http://clinicaltrials.gov/ct2/show/NCT00379938)
- [High incidence of maternal parvovirus B19 infection, Norwegian cohort — PMID 28759773](https://pubmed.ncbi.nlm.nih.gov/28759773/)
- [Parvovirus B19 seroepidemiology in childbearing-aged women, Croatia 2015–2024 — PMC12656865](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12656865/)
- [Neonatal management of parvovirus B19-induced hydrops fetalis — PMC12644045](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12644045/)
- [Fetal brain injury / neuropathology after congenital B19 — PMC10405454](https://pmc.ncbi.nlm.nih.gov/articles/PMC10405454)
- [Long-term outcome after fetal transfusion — Amsterdam UMC record](https://pure.amsterdamumc.nl/en/publications/long-term-outcome-after-fetal-transfusion-for-hydrops-associated-/)
- [Resistance to parvovirus B19 due to lack of virus receptor — JCI reference index](https://mobile.jci.org/references/scholar/27233/B55)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 107 |
| Resolved | 107 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 41 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 33 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 107 |
| On topic | 83 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39768374` *(abstract only)*: "approximately 50% to 75% of women of reproductive age have detectable antibodies"
  - closest text in source: "Women at increased risk include mothers of preschool and school-age children, and those working in nurseries, kindergartens, and schools"
- `PMID:39334570` *(abstract only)*: "Another possible mechanism for hydrops is viral myocarditis, which impairs myocardial contractility and results in heart failure"
  - Text part not found as substring: 'Another possible mechanism for hydrops is viral myocarditis, which impairs myocardial contractility and results in heart failure' (note: only abstract available for PMID:39334570, full text may contain this excerpt)
- `PMID:39334570` *(abstract only)*: "In most cases, fetuses affected by parvovirus B19 are asymptomatic and recover spontaneously"
  - closest text in source: "A common ultrasound finding in fetuses affected by parvovirus B19 is fetal edema, which is associated with a poor prognosis"
- `PMID:39768374` *(abstract only)*: "Most fetuses infected with parvovirus B19 experience spontaneous remission of infection without adverse outcomes"
  - closest text in source: "Routine screening for parvovirus B19 infection can be considered in communities where infection is common, there is occupational exposure, or during endemic periods, with the reason being that accurate identification and treatment of fetuses affected by congenital B19V infection have been shown to improve perinatal outcomes."
- `PMID:39768374` *(abstract only)*: "The presence of the P antigen in trophoblastic tissue, along with other potential co-receptors, facilitates the transmission of infection to the embryo or fetus"
  - closest text in source: "Parvovirus B19 (B19V) infection is the cause of erythema infectiosum, or the "fifth disease", a widespread infection, potentially affecting 1-5% of pregnant women, in most cases without significant damage to the pregnancy or fetus"
- `PMID:39768374` *(abstract only)*: "Infection and subsequent replication within these cells lead to the formation of giant proerythroblasts"
  - closest text in source: "We summarized the existing data in the literature on the effects of parvovirus B19 infection during pregnancy and weighed if there is a need for screening in pregnant patients"
- `PMID:39334570` *(abstract only)*: "Parvovirus B19 infection induces apoptosis in these infected cells"
  - closest text in source: "Additionally, a rare but serious complication in pregnant women with parvovirus B19 infection is mirror syndrome"
- `PMID:39768374` *(abstract only)*: "particularly during the liver stage of hematopoiesis, exacerbates anemia"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMID:39334570` *(abstract only)*: "Combined with the short half-life of fetal erythrocytes, this leads to reticulocytopenic fetal anemia"
  - closest text in source: "Potential complications include severe fetal anemia, which can lead to intrauterine fetal death"
- `PMID:39768374` *(abstract only)*: "Additional factors include fetal viral myocarditis, which can lead to cardiac failure"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMID:39334570` *(abstract only)*: "endothelial damage caused by toxic placental factors released by the thickened, ischemic placenta"
  - Text part not found as substring: 'endothelial damage caused by toxic placental factors released by the thickened, ischemic placenta' (note: only abstract available for PMID:39334570, full text may contain this excerpt)
- `PMID:17197586` *(abstract only)*: "that fetal parvovirus B19 infection may cause central nervous system damage"
  - closest text in source: "We hypothesize that fetal parvovirus B19 infection may induce central nervous system damage"
- `PMID:39768374` *(abstract only)*: "particularly during the liver stage of hematopoiesis, exacerbates anemia"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMID:39768374` *(abstract only)*: "every 1–2 weeks for up to 12 weeks post-infection"
  - closest text in source: "Vertical transmission occurs in 33% to 51% of cases of maternal infection"
- `PMID:39334570` *(abstract only)*: "The risk of fetal death is highest if the infection occurs before the 20th week of pregnancy"
  - closest text in source: "The diagnosis of parvovirus B19 infection during pregnancy necessitates close monitoring of the fetal condition"
- `PMID:29785793` *(abstract only)*: "hydrops is the main determinant of mortality and adverse perinatal outcome, and outcome in non-hydropic fetuses is generally favourable"
  - closest text in source: "CONCLUSIONS: Hydrops is the main determinant of mortality and adverse perinatal outcome in fetuses with PB19 infection"
- `PMID:39768374` *(abstract only)*: "26% in Belgium, 38% in England and Wales, 43.5% in Finland, 39.9% in Italy, and 36.8% in Poland"
  - Text part not found as substring: '26% in Belgium, 38% in England and Wales, 43.5% in Finland, 39.9% in Italy, and 36.8% in Poland' (note: only abstract available for PMID:39768374, full text may contain this excerpt)
- `PMID:39768374` *(abstract only)*: "Testing is typically conducted when exposure is confirmed or when ultrasound findings indicate hydrops fetalis or unexplained fetal anemia"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMID:39768374` *(abstract only)*: "remains positive for up to 3 months, while IgG antibodies persist for life"
  - Text part not found as substring: 'remains positive for up to 3 months, while IgG antibodies persist for life' (note: only abstract available for PMID:39768374, full text may contain this excerpt)
- `PMID:39768374` *(abstract only)*: "Detection of B19V DNA in amniotic fluid obtained through amniocentesis is the most common method"
  - closest text in source: "Routine screening for parvovirus B19 infection can be considered in communities where infection is common, there is occupational exposure, or during endemic periods, with the reason being that accurate identification and treatment of fetuses affected by congenital B19V infection have been shown to improve perinatal outcomes."
- `PMID:39768374` *(abstract only)*: "IgM serology correctly diagnosed 94.1% of cases, while PCR accurately diagnosed 96.3%"
  - closest text in source: "Parvovirus B19 (B19V) infection is the cause of erythema infectiosum, or the "fifth disease", a widespread infection, potentially affecting 1-5% of pregnant women, in most cases without significant damage to the pregnancy or fetus"
- `PMID:39334570` *(abstract only)*: "each case of fetal hydrops should be screened for parvovirus B19 infection"
  - closest text in source: "This study presents eight cases of parvovirus B19 infection in pregnant women, highlighting the various maternal-fetal complications encountered, along with diagnostic and treatment strategies."
- `PMID:39768374` *(abstract only)*: "Routine testing for parvovirus immunity in low-risk pregnancies is not recommended (II-2E)"
  - closest text in source: "Routine screening for parvovirus B19 infection can be considered in communities where infection is common, there is occupational exposure, or during endemic periods, with the reason being that accurate identification and treatment of fetuses affected by congenital B19V infection have been shown to improve perinatal outcomes."
- `PMID:39768374` *(abstract only)*: "a survival rate of 82% for transfused fetuses compared to 55% for those who did not receive transfusions"
  - closest text in source: "Routine screening for parvovirus B19 infection can be considered in communities where infection is common, there is occupational exposure, or during endemic periods, with the reason being that accurate identification and treatment of fetuses affected by congenital B19V infection have been shown to improve perinatal outcomes."
- `PMID:39768374` *(abstract only)*: "most newborns do not experience lasting adverse effects, though further research is warranted"
  - closest text in source: "We summarized the existing data in the literature on the effects of parvovirus B19 infection during pregnancy and weighed if there is a need for screening in pregnant patients"
- `PMID:39768374` *(abstract only)*: "Parvovirus-related myocarditis can lead to severe dilated cardiomyopathy, sometimes requiring heart transplant surgery"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMID:40719608` *(abstract only)*: "no antivirals have been evaluated"
  - closest text in source: "No antiviral treatments have been evaluated to date"
- `PMID:41679128` *(abstract only)*: "gave rapid clinical and laboratory improvement, but all three had persistent B19V DNAemia"
  - closest text in source: "Intravenous immunoglobulin treatment led to rapid clinical and laboratory improvement, yet all patients showed persistent B19V DNAemia"
- `PMC:PMC11430279` *(abstract only)*: "an IUT was planned when MCA-PSV exceeded 1.5 MoM"
  - Text part not found as substring: 'an IUT was planned when MCA-PSV exceeded 1.5 MoM' (note: only abstract available for PMID:39334570, full text may contain this excerpt)
- `PMID:39768374` *(abstract only)*: "Newborns with fetal anemia requiring IUT, myocarditis, or hydrops should undergo regular pediatric examination"
  - closest text in source: "Parvovirus infection is an important cause of fetal perinatal infection resulting in increased morbidity through the development of fetal anemia, heart failure, and non-immune hydrops"
- `PMC:PMC11430279` *(abstract only)*: "There is now a consensus that once maternal infection is diagnosed, the woman should be referred to a clinician who can screen for fetal anaemia with MCA Dopplers and who can perform or arrange treatment"
  - closest text in source: "This study presents eight cases of parvovirus B19 infection in pregnant women, highlighting the various maternal-fetal complications encountered, along with diagnostic and treatment strategies."
- `PMC:PMC8402426` *(abstract only)*: "although there are promising new candidates"
  - closest text in source: "Unfortunately, although promising vaccine candidates exist, no product has yet been licensed"
- `PMC:PMC9695803` *(abstract only)*: "an outstanding barrier to the advancement of parvovirus B19 vaccine candidates has concerned the neutralization assay"
  - closest text in source: "Our experimental results show that the VP1h/VP2 VLP elicits a stronger neutralization against the HPV B19 than VP2 and VP1/VP2 VLPs, which implies that the increase of VP1 content significantly improves the level of neutralizing antibodies"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.15585/mmwr.mm7423a3`: "Pregnant women and persons at increased risk for complications from B19 infection might consider using additional prevention strategies, such as wearing a mask around other persons"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.3389/fcimb.2018.00166`: "dispensable for cell cycle arrest at G2-phase"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 15 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0017453` (6 mentions) - the report calls it "Mondo", "this disease", "EBI OLS4 API"; MONDO calls it **fetal parvovirus syndrome**
- `UBERON:0002097` (2 mentions) - the report calls it "skin/subcutaneous tissue"; UBERON calls it **skin of body**
- `CHEBI:5932` (1 mention) - the report calls it "globoside is a glycosphingolipid — exact CHEBI ID **not retrieved; do not assert"; CHEBI calls it **insulin dithiol**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0019046` (1 mention) - the report calls it "release from viral latency — not applicable"; GO calls it **release from viral latency**
- `GO:0006915` (3 mentions) - the report calls it "Cellular processes:** apoptosis"; GO calls it **apoptotic process**, and lists "activation of apoptosis" among its other names
- `UBERON:0002107` (3 mentions) - the report calls it "fetal liver", "liver"; UBERON calls it **liver**
- `UBERON:0000948` (2 mentions) - the report calls it "heart", "Secondary:** **heart"; UBERON calls it **heart**, and lists "chambered heart" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0017453` - called "Mondo", "this disease", "EBI OLS4 API"
- `UBERON:0002371` - called "bone marrow", "Primary:** fetal **bone marrow"
- `UBERON:0002107` - called "fetal liver", "liver"
- `UBERON:0000948` - called "heart", "Secondary:** **heart"

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0005268` (2 mentions)
- `UBERON:0002371` (2 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0003826` (2 mentions)
- `GO:0006898` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Orphanet`, `ORPHA`, `GARD`.