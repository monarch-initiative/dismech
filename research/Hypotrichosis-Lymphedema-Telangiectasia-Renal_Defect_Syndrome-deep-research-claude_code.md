---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:25:54.719061'
end_time: '2026-12-23T16:34:52.875092'
duration_seconds: 538.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotrichosis-Lymphedema-Telangiectasia-Renal Defect Syndrome
  mondo_id: MONDO:0019073
  category: Mendelian
  causal_genes: SOX18
  omim_id: OMIM:137940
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
  - claude-haiku-5-5
  - claude-opus-5-6
  web_search_requests: 13
  num_turns: 33
  total_cost_usd: 2.1719774500000004
  session_id: 7c37cad8-6a19-43d6-9910-410393be6fe6
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 186
  retrieval_calls: 185
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 53
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 35
  on_topic: 14
  off_topic: 2
  off_topic_references:
  - PMID:11701398
  - PMID:42597343
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 90
  verified: 85
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 68
  labels_matching: 67
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0019073
    reported_labels:
    - hypotrichosis-lymphedema-telangiectasia-renal defect syndrome
    - Mondo
    ontology_label: hypotrichosis-lymphedema-telangiectasia-renal defect syndrome
  not_configured: 4
  not_configured_terms:
  - OMIM:137940
  - OMIM:607823
  - DOID:0111360
  - ORPHA:69735
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis-Lymphedema-Telangiectasia-Renal Defect Syndrome
- **MONDO ID:** MONDO:0019073 (if available)
- **Causal gene(s):** SOX18
- **OMIM:** OMIM:137940
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis-Lymphedema-Telangiectasia-Renal Defect Syndrome** covering all of the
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

I've read most of the patient reports and mechanism papers. I'm now getting the last mouse and zebrafish abstracts and a few clinical details, then I'll write the report.

# Hypotrichosis-Lymphedema-Telangiectasia-Renal Defect Syndrome (HLTRS): Disease Characteristics Report

**Scope.** This report covers MONDO:0019073 (hypotrichosis-lymphedema-telangiectasia-renal defect syndrome), OMIM:137940. It is the autosomal dominant disorder caused by heterozygous variants in **SOX18** (HGNC:11194), usually truncating ones. A sibling entry, MONDO:0011914 (hypotrichosis-lymphedema-telangiectasia syndrome; HLTS, OMIM:607823), covers the recessive form of the same gene. Many papers use "HLTS" for both, so I state inheritance and variant for each finding.

**Evidence limits**
- Only about a dozen SOX18 patients are published, so most frequencies are counts from case reports.
- I read one patient paper in full: Bastaki 2016. For Overman 2019 I read most of the full text through an automated reader.
- I read all other patient papers as PubMed abstracts only.
- OMIM and Orphanet pages blocked retrieval. Statements credited to them come from search extracts.
- Most abstract quotes are short excerpts obtained through an automated reader. Check them against PubMed before curating them as exact text.

---

## 1. Disease Information

**Overview.** HLTRS is an ultra-rare developmental disorder of hair follicles, lymphatic vessels and blood vessels, with childhood kidney disease in some patients. Moalem et al. defined it in two families sharing one SOX18 truncating variant: "Both living patients developed renal failure with severe hypertension in childhood" ([PMID 24697860](https://pubmed.ncbi.nlm.nih.gov/24697860/), Clin Genet 2015). They concluded that "this specific mutation results in a new, autosomal dominant condition."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| Mondo | MONDO:0019073 | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0019073) |
| OMIM | 137940 | OLS4 cross-reference |
| Disease Ontology | DOID:0111360 | [MGI](https://www.informatics.jax.org/disease/DOID:0111360) |
| MeSH | C536825 | OLS4 cross-reference |
| UMLS / MedGen / GARD | C4317151 / 1373459 / 0002492 | OLS4 cross-references |
| Orphanet | ORPHA:69735 | [Orphanet](https://www.orpha.net/en/disease/detail/69735) (search extract) |
| ICD-10 | Q82.0 | Orphanet (search extract) |
| ICD-11 | Not retrieved | – |

**Mapping caution.** ORPHA:69735 covers both dominant and recessive forms. The HPO annotation service maps it to MONDO:0007670, the "(grouping)" term for hypotrichosis-lymphedema-telangiectasia syndrome ([JAX](https://ontology.jax.org/api/network/annotation/ORPHA:69735)). Mondo links the Orphanet ID to OMIM:137940 under MONDO:0019073. Orphanet phenotype frequencies therefore should not be read as specific to HLTRS.

**Synonyms** ([MGI](https://www.informatics.jax.org/disease/DOID:0111360))
- HLTRS
- HLT-renal defect syndrome
- Glomerulonephritis with sparse hair and telangiectases
- Hypotrichosis-lymphedema-telangiectasia-membranoproliferative glomerulonephritis syndrome
- Telangiectatic membranoproliferative glomerulonephritis

**Source type.** The information combines individual published case reports with aggregated disease-level resources. No registry or EHR-derived cohort was found.

---

## 2. Etiology

- **Cause.** Heterozygous germline SOX18 variants, usually truncating and usually de novo ([PMID 12740761](https://pubmed.ncbi.nlm.nih.gov/12740761/); [PMID 26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/)).
- **Genetic risk factors.** The SOX18 variant itself is the only established risk factor. No human modifier gene or GWAS locus was found.
- **Family history.** Usually negative. However, an affected child and a brother who died in utero with hydrops shared a variant absent from both parents' DNA ([PMID 12740761](https://pubmed.ncbi.nlm.nih.gov/12740761/)). This pattern implies parental germline mosaicism (my inference).
- **Environmental risk, protective factors and gene-environment interaction.** I found no human data on any of these. Mouse strain background does modify severity (Sections 4 and 15).

---

## 3. Phenotypes

### 3.1 Published patients (as retrieved)

| Report | Patient | SOX18 variant | Key findings |
|---|---|---|---|
| Irrthum 2003 / Moalem 2015, Canadian family | Boy; brother stillborn | c.720C>A, p.Cys240Ter, het | Hypotrichosis, generalized lymphedema, telangiectasia, mild eczema, renal failure, hypertension, transplant; brother had hydrops |
| Proesmans 1989 / Moalem 2015, Belgian | Boy | c.720C>A, p.Cys240Ter, het, de novo | Sparse red hair, telangiectasia, membranoproliferative glomerulonephritis (MPGN), renal failure, transplant |
| Wünnemann 2016 | Girl, 13 y | c.481C>T, p.Gln161Ter, het, de novo | Hypotrichosis, telangiectasia, severe progressive ascending aortic dilatation; normal renal function |
| Bastaki 2016 | Boy, 11 mo | c.492_505dup, p.Glu169Glyfs*14, het, de novo | Alopecia totalis, periorbital edema, hemangiomas; normal creatinine in infancy |
| Wangberg 2018 | Neonate | c.541C>T, p.Gln181Ter, het | Chylothorax, pulmonary hypertension, death |
| Valenzuela 2018 | One patient | "Novel mutation" (not stated in abstract) | HLTS |
| Coulie 2021 | One patient | 14-nt duplication, de novo | Ileal atresia |
| Dailey 2022 | Girl, 15 y | Likely de novo (details not in abstract) | Chronic ulcers, poor wound healing, musculoskeletal anomalies |
| Kanno 2026 | Boy, 10 y at presentation | c.481C>T, p.Gln161Ter, het | Low von Willebrand factor, mucosal bleeding, aortic regurgitation |

Sources:
- [12740761](https://pubmed.ncbi.nlm.nih.gov/12740761/), [24697860](https://pubmed.ncbi.nlm.nih.gov/24697860/), [2484451](https://pubmed.ncbi.nlm.nih.gov/2484451/), [26148450](https://pubmed.ncbi.nlm.nih.gov/26148450/), [26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/), [30549413](https://pubmed.ncbi.nlm.nih.gov/30549413/), [29307792](https://pubmed.ncbi.nlm.nih.gov/29307792/), [33851505](https://pubmed.ncbi.nlm.nih.gov/33851505/), [36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/), [41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/)
- Family-level variant details for the first four rows come from Table 1 of [Bastaki 2016](https://www.centogene.com/wp-content/uploads/2025/03/Publication_Bastaki_novel_SOX18_mutation_Jordanian_hypo_lymph_tela_syndrome_WES.pdf).
- The Proesmans-to-Moalem link is from an [OMIM](https://omim.org/entry/137940) search extract.

A 15-year-old girl with hair-shaft fragility is also published as HLTS, but her abstract gives no SOX18 result ([PMID 36407647](https://pubmed.ncbi.nlm.nih.gov/36407647/)).

### 3.2 Core phenotypes

Frequencies are from the HPO annotations for [OMIM:137940](https://ontology.jax.org/api/network/annotation/OMIM:137940) and [ORPHA:69735](https://ontology.jax.org/api/network/annotation/ORPHA:69735) (mixed dominant and recessive).

| Phenotype | HPO term | Frequency | Onset and course |
|---|---|---|---|
| Sparse scalp hair | HP:0002209 (Sparse scalp hair) | 4/4 | Birth or early childhood; progressive |
| Total scalp hair loss | HP:0007418 (Alopecia totalis) | Reported | Present by 11 months in Bastaki's patient |
| Absent eyebrows | HP:0002223 (Absent eyebrow) | 14/14 | Congenital |
| Absent eyelashes | HP:0000561 (Absent eyelashes) | 14/14 | Congenital |
| Sparse body hair | HP:0002231 (Sparse body hair) | Very frequent (Orphanet) | Congenital |
| Lymphedema | HP:0001004 (Lymphedema) | 5/5 | Prenatal to late adolescence |
| Leg-predominant lymphedema | HP:0003550 (Predominantly lower limb lymphedema) | Very frequent (Orphanet) | Often first or second decade |
| Eyelid swelling | HP:0100540 (Palpebral edema) | Frequent (Orphanet) | Infancy |
| Palmar telangiectasia | HP:0100869 (Palmar telangiectasia) | Very frequent (Orphanet) | Childhood |
| Plantar telangiectasia | HP:0100870 (Plantar telangiectasia) | Very frequent (Orphanet) | Childhood |
| Marbled skin | HP:0000965 (Cutis marmorata) | Frequent (Orphanet) | Neonatal |
| Hydrocele | HP:0000034 (Hydrocele testis) | 2/2 males | Infancy |
| Translucent skin | HP:0010648 (Dermal translucency) | 2/4 | Not stated |
| Fetal hydrops | HP:0001790 (Nonimmune hydrops fetalis) | 1/5 | Fetal |

These denominators do not all fit the small number of dominant cases (14/14, for example), so they probably include recessive patients.

**Lymphedema is not universal in dominant disease.** One p.Gln161Ter patient had none until late adolescence ([PMID 31358114](https://pubmed.ncbi.nlm.nih.gov/31358114/)). In Wünnemann's patient, skin biopsy showed blood-vessel defects "in the presence of intact lymphatic vessels" ([PMID 26148450](https://pubmed.ncbi.nlm.nih.gov/26148450/)).

### 3.3 Renal phenotype

- **Glomerular disease:** HP:0000793 (Membranoproliferative glomerulonephritis). Proesmans' patient had "normocomplementaemic membranoproliferative glomerulonephritis" plus renal arteriolosclerosis ([PMID 2484451](https://pubmed.ncbi.nlm.nih.gov/2484451/)).
- **Kidney failure:** HP:0003774 (Stage 5 chronic kidney disease). It occurred in both living p.Cys240Ter patients, in childhood ([PMID 24697860](https://pubmed.ncbi.nlm.nih.gov/24697860/)).
- **Hypertension:** HP:0000822 (Hypertension), severe, in the same two patients.
- **Penetrance:** Incomplete or age-dependent. Renal function was normal in a 13-year-old with p.Gln161Ter and in an infant with p.Glu169Glyfs*14. Bastaki et al. caution that in the earlier cases the renal phenotype "developed only later in childhood."

### 3.4 Cardiovascular, effusion and other findings

| Finding | HPO term | Source |
|---|---|---|
| Ascending aortic dilatation, early and progressive | HP:0004970 (Ascending tubular aorta aneurysm) is the nearest term | [26148450](https://pubmed.ncbi.nlm.nih.gov/26148450/) |
| Aortic valve regurgitation | HP:0001659 (Aortic regurgitation) | [41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/) |
| Pulmonary hypertension | HP:0002092 (Pulmonary arterial hypertension) | [30549413](https://pubmed.ncbi.nlm.nih.gov/30549413/) |
| Chylothorax | HP:0010310 (Chylothorax) | [30549413](https://pubmed.ncbi.nlm.nih.gov/30549413/), [26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/) |
| Pericardial effusion | HP:0001698 (Pericardial effusion) | [31358114](https://pubmed.ncbi.nlm.nih.gov/31358114/) |
| Low von Willebrand factor | HP:0008330 (Reduced von Willebrand factor activity) | [41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/) |
| Iron-deficiency anemia from bleeding | HP:0001891 (Iron deficiency anemia) | [41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/) |
| Chronic skin ulcers | HP:0200042 (Skin ulcer) | [36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/) |
| Poor healing | HP:0001058 (Poor wound healing) | [36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/) |
| Ileal atresia | HP:0011102 (Ileal atresia) | [33851505](https://pubmed.ncbi.nlm.nih.gov/33851505/) |
| Hemangiomas | HP:0001028 (Hemangioma) | [26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/) |
| Small toenails | HP:0001800 (Hypoplastic toenails) | [26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/) |
| Small head | HP:0000252 (Microcephaly) | [26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/) |
| Reduced subcutaneous fat | HP:0003758 (Reduced subcutaneous adipose tissue) | [2484451](https://pubmed.ncbi.nlm.nih.gov/2484451/) |
| Mild developmental delay | HP:0001263 (Global developmental delay) | [2484451](https://pubmed.ncbi.nlm.nih.gov/2484451/) |

Proesmans' patient also had a calcified choroid plexus. Bastaki's patient had normal development at 11 months.

### 3.5 Quality of life

No EQ-5D, SF-36 or PROMIS data were found. The clearest functional evidence is Dailey's patient: "Chronic skin ulcers have been a major cause of morbidity for the patient," with functional limitation ([PMID 36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/)).

---

## 4. Genetic and Molecular Information

**Gene.** SOX18 encodes SRY-box transcription factor 18.
- HGNC:11194, NCBI Gene 54345, OMIM 601618, at 20q13.33 ([HGNC](https://rest.genenames.org/fetch/symbol/SOX18))
- GRCh38 chr20:64,047,582–64,050,629, minus strand ([Ensembl](https://rest.ensembl.org/lookup/symbol/homo_sapiens/SOX18?content-type=application/json))
- MANE transcript NM_018419.3
- 384 amino acids, with a DNA-binding HMG box at residues 85–153 ([UniProt P35713](https://rest.uniprot.org/uniprotkb/P35713.txt))

**Selected variants (NM_018419.3)**

| Variant | Type | ClinVar record | Classification |
|---|---|---|---|
| c.720C>A (p.Cys240Ter) | Nonsense | VCV000008002 | Likely pathogenic |
| c.712G>T (p.Glu238Ter) | Nonsense | VCV000433539 | Pathogenic (HLTRS) |
| c.481C>T (p.Gln161Ter) | Nonsense | VCV000162093 | Pathogenic/Likely pathogenic |
| c.492_505dup (p.Glu169fs) | Frameshift | VCV003342127 | Pathogenic/Likely pathogenic |
| c.483_490del (p.Ala162fs) | Frameshift | VCV001184912 | Likely pathogenic |
| c.917_947del (p.Leu306fs) | Frameshift | VCV003587628 | Likely pathogenic (HLTS; HLTRS) |
| c.505G>T (p.Glu169Ter) | Nonsense | VCV000842597 | Conflicting |
| c.541C>T (p.Gln181Ter) | Nonsense | Not seen | Published as causal |
| c.283T>A (p.Trp95Arg) | Missense, homozygous | VCV000008001 | Pathogenic (recessive HLTS) |
| c.310G>C (p.Ala104Pro) | Missense, homozygous | VCV000008000 | Pathogenic (recessive HLTS) |

Source: [ClinVar via NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=8000,8001,8002,433539,162093). I read only part of the SOX18 record set, so the list is not exhaustive. The p.Glu169Ter, p.Ala162fs and p.Leu306fs rows came through a partly summarized reading.

**Possible further allele.** A fetus with recurrent-family non-immune hydrops carried heterozygous SOX18 c.976G>T (p.Glu326*). It also carried RYR1 variants, so causality is uncertain ([PMID 34625927](https://pubmed.ncbi.nlm.nih.gov/34625927/)).

**Origin and population frequency**
- All published disease variants are germline.
- c.492_505dup was absent from ExAC, ESP and 1000 Genomes ([PMID 26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/)).
- I did not retrieve gnomAD frequencies.

**Functional consequence: dominant negative**
- Truncated proteins keep the DNA-binding domain but lose transactivation. The frameshift is predicted to escape nonsense-mediated decay ([PMID 26631803](https://pubmed.ncbi.nlm.nih.gov/26631803/)).
- Simple haploinsufficiency appears insufficient. In 20q13.33 deletion patients, "haploinsufficiency for SOX18 may not cause the hypotrichosis-lymphedema-telangiectasia syndrome," or may cause a milder form ([PMID 17290276](https://pubmed.ncbi.nlm.nih.gov/17290276/)).

**Genotype-phenotype correlation (tentative)**
- Truncating heterozygous variants associate with extra features: renal, aortic and pulmonary disease.
- Kidney failure is documented here only with p.Cys240Ter (2 of 2 living patients). The numbers are too small to call this allele-specific.

**Modifiers, epigenetics and chromosomal abnormalities**
- No human modifiers are known. In mice, Sox7 and Sox17 are strain-specific modifiers ([PMID 19515696](https://pubmed.ncbi.nlm.nih.gov/19515696/)).
- I found no disease-specific epigenetic data.
- No recurrent chromosomal rearrangement causes HLTRS.

---

## 5. Environmental Information

HLTRS is Mendelian. I found no toxic, lifestyle or infectious cause or trigger. General lymphedema guidance on skin hygiene and activity applies (Section 12).

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **A heterozygous truncating SOX18 variant** leads to a shortened protein that keeps the HMG box but lacks transactivation capacity. *(Demonstrated for the variant sequence; protein stability in patients is inferred.)*
2. **The truncated protein** binds DNA without activating transcription, which results in dominant-negative blockade of wild-type SOX18. *(Demonstrated in vitro and in cells for the mouse mutant.)*
3. **Interference extends to partner proteins** (SOX7, SOX17, MEF2C, RBPJ), which removes the redundancy that protects Sox18-null animals. *(Supported by proteomic and imaging data; inferred in patients.)*
4. **Loss of SOX-F target-gene activity in endothelium and hair follicle** leads to four branches:
   - **4a. Lymphatic.** Reduced *PROX1* activation leads to defective lymphatic endothelial specification, which results in lymphedema, effusions and hydrops. *(Demonstrated in mouse; inferred in humans.)*
   - **4b. Blood vessel.** Reduced VCAM-1, MMP7 and N-cadherin, with poor pericyte recruitment, leads to dilated, leaky vessels, which results in telangiectasia and possibly aortic dilatation. *(Capillary part demonstrated in mouse; aortic link inferred.)*
   - **4c. Hair follicle.** Defective SOX18 function in the follicle leads to abnormal hair formation, which results in hypotrichosis. *(Demonstrated in ragged mice.)*
   - **4d. Kidney.** Abnormal renal microvasculature is proposed to lead to glomerular injury, which results in MPGN, hypertension and kidney failure. *(Inferred; no direct human or mouse demonstration of the full step was found.)*

### 6.2 Supporting evidence

**Transcriptional interference (in vitro / cell).** McCann et al. studied SOX18^RaOp, the mouse equivalent of the human dominant mutants.
- "SOX18RaOp disrupts the system through an accumulation of molecular interferences."
- "Such a truncated protein is still able to bind to DNA but fails to activate gene transcription."
- Even at a 30:1 excess of wild-type protein, reporter activity was not restored ([PMID 34570228](https://pubmed.ncbi.nlm.nih.gov/34570228/), Nucleic Acids Res 2021).

**Dimerization and cofactors**
- Among SOX-F proteins, "only SOX18 has the ability to switch between a monomeric and a dimeric form" ([PMID 30335167](https://pubmed.ncbi.nlm.nih.gov/30335167/)).
- MEF2C potentiates SOX18 but fails to interact with ragged mutant proteins ([PMID 11554755](https://pubmed.ncbi.nlm.nih.gov/11554755/)).

**Lymphatic branch (mouse, zebrafish)**
- Sox18 directly activates the *Prox1* promoter. "Sox18 acts as a molecular switch to induce differentiation of lymphatic endothelial cells" ([PMID 18931657](https://pubmed.ncbi.nlm.nih.gov/18931657/)).
- *Arap3* is downregulated in lymphatic vessels of the HLT mouse model and mediates VEGFC responses ([PMID 24163130](https://pubmed.ncbi.nlm.nih.gov/24163130/)).
- sox18 and vegfc interact synergistically in zebrafish ([PMID 23520166](https://pubmed.ncbi.nlm.nih.gov/23520166/)).

**Blood-vessel branch**
- Ragged-opossum embryos showed enlarged capillaries from 12.5 dpc and hemorrhage by 14.5 dpc. "Large focal breaches in the endothelial barrier were observed" ([PMID 19429912](https://pubmed.ncbi.nlm.nih.gov/19429912/)).
- "Sox18 directly targeted and trans-activated VCAM-1 expression" ([PMID 14634005](https://pubmed.ncbi.nlm.nih.gov/14634005/)).
- Zebrafish studies suggest that "a defect in arteriovenous identity could be responsible for the formation of telangiectases in patients with HLT" ([PMID 18094332](https://pubmed.ncbi.nlm.nih.gov/18094332/)).

**Kidney branch**
- Sox17/Sox18 compound mutant mice have irregular vasa recta and variable outer medullary hypoplasia ([PMID 16895970](https://pubmed.ncbi.nlm.nih.gov/16895970/); kidney details from a search extract of the full text).
- This shows that SOX-F factors matter for kidney vessels. It does not reproduce MPGN.

**Hemostasis.** Kanno et al. relate low von Willebrand factor to a SOX18 role in its expression ([PMID 41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/)). This rests on one patient.

**Immune and metabolic involvement**
- No primary immune defect is described. The one reported MPGN case was normocomplementaemic.
- R(+)-propranolol suppresses the mevalonate pathway through endothelial SOX18 in infantile hemangioma ([PMID 39998898](https://pubmed.ncbi.nlm.nih.gov/39998898/)). Relevance to HLTRS is untested.

**Molecular profiling.** I found no patient transcriptomic, proteomic, metabolomic, single-cell or spatial dataset.

### 6.3 Suggested ontology terms

- **Processes:** GO:0060836 (lymphatic endothelial cell differentiation); GO:0060838 (lymphatic endothelial cell fate commitment); GO:0001946 (lymphangiogenesis); GO:0001525 (angiogenesis); GO:0001955 (blood vessel maturation); GO:0061028 (establishment of endothelial barrier); GO:0060842 (arterial endothelial cell differentiation); GO:0001942 (hair follicle development); GO:0022405 (hair cycle process); GO:0045944 (positive regulation of transcription by RNA polymerase II)
- **Function:** GO:0003700 (DNA-binding transcription factor activity)
- **Cells:** CL:0002138 (endothelial cell of lymphatic vessel); CL:0000071 (blood vessel endothelial cell); CL:0002543 (vein endothelial cell); CL:0000669 (pericyte). CL:0002188 (glomerular endothelial cell) and CL:0000346 (hair follicle dermal papilla cell) are inferred.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0002073 (hair follicle); UBERON:0001473 (lymphatic vessel); UBERON:0001981 (blood vessel); UBERON:0002097 (skin of body) |
| Kidney | UBERON:0002113 (kidney); UBERON:0000074 (renal glomerulus) |
| Cardiovascular | UBERON:0001496 (ascending aorta) |
| Serous cavities | UBERON:0001074 (pericardial cavity); UBERON:0002402 (pleural cavity) |
| Hair and lymphedema sites | UBERON:0010163 (eyebrow); UBERON:0001702 (eyelash); UBERON:0001711 (eyelid); UBERON:0000978 (leg) |
| Rare | UBERON:0002116 (ileum) |
| Subcellular | GO:0005634 (nucleus); GO:0000785 (chromatin) |

**Lateralization.** Leg lymphedema was bilateral in the original description of the syndrome ([PMID 11701398](https://pubmed.ncbi.nlm.nih.gov/11701398/)). Telangiectasias there were limited to acral regions.

---

## 8. Temporal Development

| Stage | Typical findings |
|---|---|
| Fetal | Ascites, pericardial effusion, chylothorax or hydrops in some |
| Neonatal | Absent brows and lashes, sparse hair, marbled skin; rarely fatal pulmonary hypertension |
| Infancy and early childhood | Progressive hair loss, telangiectasia, eyelid edema, effusions |
| Childhood | Hypertension, glomerular disease and kidney failure; aortic dilatation |
| First to second decade | Leg lymphedema; chronic ulcers in one patient |

- **Course.** Chronic, lifelong and generally progressive. A 2023 review chapter calls HLTS progressive, with lymphedema appearing in the first or second decade ([Ghane et al. 2023](https://www.researchgate.net/publication/375138262_Hypotrichosis-Lymphedema-Telangiectasia_Syndrome_HLTS)).
- **Remission.** Some features can resolve. Bastaki's patient had prenatal effusions that cleared after intervention, and acrocyanosis that resolved untreated.
- **Critical period.** In mice, postnatal propranolol did not rescue skin lymphatics. The authors attribute this to the defects arising during embryonic development ([PMID 31358114](https://pubmed.ncbi.nlm.nih.gov/31358114/)).

---

## 9. Inheritance and Population

- **Prevalence.** Below 1 in 1,000,000 ([Orphanet](https://www.orpha.net/en/disease/detail/69735), search extract). No incidence figure was found.
- **Case count.** "Eleven patients with SOX18 related HLTRS/HLTS have been previously described" as of 2022 ([PMID 36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/)). Dailey's and Kanno's patients bring this to at least 13. Counts vary between papers.
- **Inheritance.** HP:0000006 (Autosomal dominant inheritance) for HLTRS. The recessive form is OMIM:607823.
- **Penetrance.** Hair features appear near-complete. Renal, aortic and lymphatic features are variable. PanelApp lists penetrance as "Complete" on two panels ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/SOX18/?format=json)).
- **Expressivity.** Variable, even for the same allele. Of the two reported p.Gln161Ter patients, one had aortic dilatation and the other had aortic regurgitation with low von Willebrand factor.
- **Germline mosaicism.** Strongly suggested by the sibling pair in Section 2.
- **Anticipation.** Not reported.
- **Consanguinity.** Relevant only to the recessive form; both recessive families were consanguineous ([PMID 12740761](https://pubmed.ncbi.nlm.nih.gov/12740761/)).
- **Founder effects and carrier frequency.** No founder allele is reported, and no carrier frequency was retrieved.
- **Populations.** Reported patients include Belgian, Canadian, Turkish and Jordanian individuals. There is no evidence of ethnic enrichment.
- **Sex ratio.** Both sexes are affected; numbers are too small for a ratio.

In a 2025 study of 408 Italian patients with primary lymphedema, SOX18 was among five genes carrying 18 likely pathogenic variants. The abstract gives no SOX18-specific count ([PMID 41406421](https://pubmed.ncbi.nlm.nih.gov/41406421/)).

---

## 10. Diagnostics

**Clinical suspicion.** No formal diagnostic criteria were found. The combination of congenital absence of brows and lashes, sparse hair, and telangiectasia should prompt SOX18 testing, **even without lymphedema**.

**Suggested assessments (my synthesis from reported complications, not a guideline)**

| Test | Reason |
|---|---|
| Creatinine, urinalysis, urine protein | Childhood-onset kidney disease |
| NCIT:C167233 (Blood Pressure Measurement) | Severe hypertension |
| NCIT:C16525 (Echocardiography Test) | Aorta, valves, effusion, pulmonary pressure |
| von Willebrand factor antigen and activity, ferritin | Bleeding tendency (one patient) |
| Lymphoscintigraphy | Shows lymphatic aplasia or hypoplasia |
| Hair light microscopy | Trichoptilosis-type splitting and shaft weathering |

- The 2023 International Society of Lymphology (ISL) consensus says lymphoscintigraphy "has proved extremely useful for depicting the specific lymphatic abnormalities" ([ISL 2023](https://www.isl.arizona.edu/sites/default/files/2024-11/THE-DIAGNOSIS-AND-TREATMENT-OF-PERIPHERAL-LYMPHEDEMA-2023-CONSENSUS-DOCUMENT-OF-THE-INTERNATIONAL-SOCIETY-OF-LYMPHOLOGY.pdf)).
- The hair microscopy findings (split hair) come from [PMID 36407647](https://pubmed.ncbi.nlm.nih.gov/36407647/), whose abstract gives no molecular confirmation.

**Histopathology.** Kidney biopsy showed MPGN and arteriolosclerosis ([PMID 2484451](https://pubmed.ncbi.nlm.nih.gov/2484451/)). Skin biopsy showed blood-vessel defects ([PMID 26148450](https://pubmed.ncbi.nlm.nih.gov/26148450/)).

**Genetic testing**
- **Panels.** SOX18 is rated green on PanelApp's Primary lymphoedema, Fetal anomalies, Vascular skin disorders and Pigmentary skin disorders panels. It is red on Hereditary haemorrhagic telangiectasia ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/SOX18/?format=json)).
- **Exome or genome.** NCIT:C101295 (Whole Exome Sequencing) found the variant in several patients, and genome sequencing found it in Kanno's. Trio analysis is useful because most variants are de novo.
- **Single-gene and prenatal testing.** Listed in the [NIH Genetic Testing Registry](https://www.ncbi.nlm.nih.gov/gtr/tests/583885/) (listing title only; page not readable).
- **Microarray and karyotype.** Would not detect the reported point variants. Bastaki's patient had a normal karyotype.
- **Mitochondrial and repeat-expansion testing.** Not indicated.

**Differential diagnosis**

| Condition | Gene | Distinguishing feature |
|---|---|---|
| Recessive HLTS | SOX18 (biallelic) | No renal defect reported; often consanguineous |
| Lymphedema-distichiasis | FOXC2 | Extra eyelash row rather than absent lashes |
| Emberger syndrome | GATA2 | Myelodysplasia, deafness |
| Milroy disease | FLT4 (VEGFR3) | Congenital leg lymphedema; listed separately by ISL |
| Noonan / cardio-facio-cutaneous spectrum | RAS-pathway genes | Considered in the original HLTS patient ([11701398](https://pubmed.ncbi.nlm.nih.gov/11701398/)) |

Sources: [NHS Genomics Education](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/primary-lymphoedema/) (search extract) and ISL 2023.

**Screening.** I found no evidence of inclusion in newborn screening. Parental testing is appropriate after a proband is identified.

---

## 11. Outcome and Prognosis

- **Survival.** No survival rates or life-expectancy data exist.
- **Mortality.** Two early deaths appear in the reports I read: a stillborn sibling with hydrops, and a neonate with "severe chylothorax and relentless pulmonary hypertension that culminated in death" ([PMID 30549413](https://pubmed.ncbi.nlm.nih.gov/30549413/)). Overman et al. noted "less than 10 documented survivors" in 2019.
- **Major morbidity.** Kidney failure requiring transplant, severe hypertension, progressive aortic dilatation, recurrent effusions, chronic ulcers and bleeding.
- **Function.** Chronic ulcers caused significant limitation in one adolescent.
- **Prognostic factors.** None is validated. Fetal or neonatal chylothorax and pulmonary hypertension appear to be adverse signs, although prenatal effusions resolved in Bastaki's patient.
- **Recovery.** Not expected for the underlying disorder. Individual complications can be treated.

---

## 12. Treatment

No approved or curative therapy exists. Management is organ-directed, and the HLTRS-specific evidence is limited to case reports.

### 12.1 Pharmacotherapy: propranolol (investigational, n-of-1 evidence)

NCIT:C62073 (Propranolol); CHEBI:8499 (propranolol); CHEBI:8736 ((R)-(+)-propranolol).

- **Treated patient.** A boy with SOX18 c.492_505dup had recurrent pericardial effusion from 17 months. It returned despite ibuprofen, prednisone and two pericardiocenteses.
- **Dose and response.** Oral propranolol started at 0.8 mg/kg/day and rose to 4.1 mg/kg/day. The effusion resolved after 3 mg/kg/day and "did not recur as of June 2018."
- **Adverse effects.** Wheezing limited the dose ([PMID 31358114](https://pubmed.ncbi.nlm.nih.gov/31358114/), eLife 2019).
- **Earlier patient.** A girl with p.Gln161Ter took high-dose propranolol from a young age for a dilated thoracic artery and had a mild course. The authors suggest a link, which is unproven.
- **Mechanism.** The R(+) enantiomer inhibits SOX18 "independent of any anti-adrenergic effect." It disrupts SOX18 dimer and SOX18–RBPJ assembly.
- **Mouse result.** Propranolol rescued abnormal corneal vessels in ragged mice but not skin lymphatics.
- **Limitation.** The authors state: "we cannot conclude that in HLTRS the effects are mediated via a partial restoration of SOX18 function only."

Bastaki's and Overman's patients share the same variant and the same city (Dubai), so they are probably the same child. **Avoid counting them twice.**

### 12.2 Organ-directed care

| Intervention | NCIT term | Evidence |
|---|---|---|
| Kidney transplant | NCIT:C15265 (Kidney Transplantation) | Both living p.Cys240Ter patients ([24697860](https://pubmed.ncbi.nlm.nih.gov/24697860/)); long-term outcomes not in abstract |
| Dialysis | NCIT:C15248 (Hemodialysis) | Standard for kidney failure; no HLTRS-specific report |
| Blood pressure control | NCIT:C270 (Antihypertensive Agent) | Inferred from reported hypertension |
| Effusion drainage | NCIT:C52010 (Pericardiocentesis) | One patient, with recurrence ([31358114](https://pubmed.ncbi.nlm.nih.gov/31358114/)) |
| von Willebrand factor replacement | NCIT:C16572 (von Willebrand Factor) | "facilitated safe tooth extraction and stabilized hemoglobin levels" ([41589511](https://pubmed.ncbi.nlm.nih.gov/41589511/)) |
| Lymphedema compression | NCIT:C157735 (Compression Therapy) | General consensus, not HLTRS-specific |
| Ulcer care | NCIT:C116681 (Wound Care Management) | One patient ([36096470](https://pubmed.ncbi.nlm.nih.gov/36096470/)) |

**Lymphedema care.** The ISL 2023 consensus describes complex decongestive therapy as a two-stage program for children and adults. It combines skin care, manual lymphatic drainage, exercise and compression. It warns that garments may be inappropriate in arterial disease, acute infection and some skin disorders. That caution seems relevant to a patient with fragile, ulcerating skin (my inference).

### 12.3 Advanced and experimental therapy

- **Trials.** A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.cond=hypotrichosis-lymphedema-telangiectasia&pageSize=20) search found no trials for this condition. One SOX18-related study, NCT06273111, tests topical simvastatin for infantile hemangioma, not HLTRS.
- **R(+)-propranolol.** Reviews report "zero clinical trials" of the enantiomer, even in hemangioma ([PMID 42597343](https://pubmed.ncbi.nlm.nih.gov/42597343/), 2026).
- **Gene, cell, RNA and immune therapies.** None found.
- **Pharmacogenomics.** No HLTRS-specific data.

---

## 13. Prevention

- **Primary prevention.** Not possible for de novo variants. Once the familial variant is known, prenatal or preimplantation testing is technically feasible.
- **Genetic counseling.** NCIT:C15240 (Genetic Counseling).
  - An affected person has a 50% transmission risk for a dominant variant.
  - Unaffected parents of a child with a de novo variant still face a residual recurrence risk. The affected sibling pair with parent-negative DNA shows this is real ([PMID 12740761](https://pubmed.ncbi.nlm.nih.gov/12740761/)).
- **Secondary prevention.** Regular kidney, blood pressure and echocardiographic surveillance from diagnosis is reasonable (my recommendation; no guideline found). Normal infant renal function does not exclude later disease.
- **Tertiary prevention.** Skin care to limit infection and ulcers, early lymphedema treatment, and hemostatic assessment before surgery.
- **Immunization, public health and environmental measures.** No disease-specific measures exist.

---

## 14. Other Species / Natural Disease

**Orthologs** ([NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&retmode=json&id=20672,797246,311723,485984))

| Species | Gene ID |
|---|---|
| NCBITaxon:10090 (Mus musculus) | 20672 |
| NCBITaxon:7955 (Danio rerio) | 797246 |
| Rat (*Rattus norvegicus*) | 311723 |
| Dog (*Canis lupus familiaris*) | 485984 |

- **Naturally occurring disease.** The ragged mouse alleles are the known animal counterpart ([PMID 10742113](https://pubmed.ncbi.nlm.nih.gov/10742113/)). I did not retrieve any companion-animal or wildlife SOX18 disease, and OMIA was not searched.
- **Conservation.** The SOX18–PROX1 lymphatic role and SOX-F redundancy are supported in mouse, and lymphatic and arteriovenous roles in zebrafish.
- **Transmission.** Not applicable; this is a genetic disorder.

---

## 15. Model Organisms

| Model | Phenotype | Relevance and limits |
|---|---|---|
| Ragged mouse, four alleles (Ra, RaJ, Ragl, RaOp) | Hair and cardiovascular defects; dominant negative | Best mechanistic match ([10742113](https://pubmed.ncbi.nlm.nih.gov/10742113/), [12748961](https://pubmed.ncbi.nlm.nih.gov/12748961/)) |
| RaOp heterozygote | "a thin, ragged coat and vascular leakage" | Resembles human heterozygotes ([34570228](https://pubmed.ncbi.nlm.nih.gov/34570228/)) |
| RaOp homozygote | Death in utero | Models severe fetal vascular disease |
| Sox18-null mouse | Viable with mild coat defect, or lethal lymphatic failure depending on strain | Shows that loss of function is not equivalent to dominant negative ([11094083](https://pubmed.ncbi.nlm.nih.gov/11094083/), [19515696](https://pubmed.ncbi.nlm.nih.gov/19515696/)) |
| Sox17+/−;Sox18−/− mouse | Reduced postnatal vessel growth; about half die before P21 | Only model found with a kidney vascular defect ([16895970](https://pubmed.ncbi.nlm.nih.gov/16895970/)) |
| Zebrafish sox7/sox18 double knockdown | Arteriovenous shunts, loss of circulation | Models vessel identity defects ([18377889](https://pubmed.ncbi.nlm.nih.gov/18377889/), [18032732](https://pubmed.ncbi.nlm.nih.gov/18032732/)) |
| Zebrafish sox18 sa12315 mutant | Mild thoracic duct defects, masked by sox7 | Tests VEGFC interaction ([37759531](https://pubmed.ncbi.nlm.nih.gov/37759531/)) |

**Main limitation.** No retrieved model reproduces MPGN or childhood kidney failure, the defining feature of HLTRS. MGI lists no models under this specific disease term ([MGI](https://www.informatics.jax.org/disease/DOID:0111360)). No patient-derived iPSC or organoid model was found.

**Applications.** Dominant-negative transcription factor biology, lymphatic specification, vascular barrier function and SOX18 inhibitor testing.

---

## Key Uncertainties for Curators

1. **HLTS versus HLTRS.** Heterozygous truncating variants without kidney disease are labelled inconsistently. Whether these are separate diseases or one variable SOX18 disorder is unresolved.
2. **Renal frequency.** Kidney failure in 2 of 2 living p.Cys240Ter patients should not be generalized to all heterozygotes.
3. **Kidney mechanism.** The step from SOX18 dysfunction to MPGN is inferred.
4. **Propranolol.** Evidence is one treated patient plus one retrospective observation.
5. **Duplicate patients.** The Bastaki/Overman boy is probably one child, as is the Wünnemann/Overman girl with p.Gln161Ter.
6. **Gaps in retrieval.** gnomAD, OMIA, ICD-11 and the full texts of Moalem, Dailey, Coulie and Valenzuela were not accessed. The Dailey and Coulie reviews tabulate all patients and are the best next sources for exact frequencies.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 35 |
| On topic | 14 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11701398` (4 mentions) - Hypotrichosis, lymphedema of the legs and acral telangiectasias--new syndrome?
  - shared terms: lymphedema
- `PMID:42597343` (3 mentions) - R-(+)-propranolol for infantile hemangioma: β-adrenoceptor-independent mechanisms and clinical translation prospects.
  - shared terms: sox18

Weighed against this report's own most characteristic terms: `patient`, `sox18`, `kidney`, `lymphatic`, `disease`, `found`, `variant`, `hair`, `lymphedema`, `skin`, `hltr`, `renal`, `failure`, `bastaki`, `hypertension`, `vessel`, `dominant`, `gene`, `function`, `mouse`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 90 |
| Resolved | 85 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 68 |
| Terms named correctly | 67 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019073` (5 mentions) - the report calls it "hypotrichosis-lymphedema-telangiectasia-renal defect syndrome", "Mondo"; MONDO calls it **hypotrichosis-lymphedema-telangiectasia-renal defect syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0019073` - called "hypotrichosis-lymphedema-telangiectasia-renal defect syndrome", "Mondo"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:137940` (5 mentions)
- `OMIM:607823` (2 mentions)
- `DOID:0111360` (5 mentions), reported as "Disease Ontology"
- `ORPHA:69735` (6 mentions), reported as "Orphanet"