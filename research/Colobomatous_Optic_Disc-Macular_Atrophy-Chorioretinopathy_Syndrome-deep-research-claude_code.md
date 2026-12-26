---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:02.638486'
end_time: '2026-12-22T04:29:36.943265'
duration_seconds: 634.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Colobomatous Optic Disc-Macular Atrophy-Chorioretinopathy Syndrome
  mondo_id: MONDO:0008927
  category: Mendelian
  causal_genes: SIX6
  omim_id: OMIM:212550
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
  web_search_requests: 9
  num_turns: 28
  total_cost_usd: 1.8466929600000004
  session_id: c61c4902-650f-4975-be72-464cd58d9b33
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 232
  retrieval_calls: 228
  assistant_text_blocks: 4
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
citation_count: 28
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 35
  on_topic: 18
  off_topic: 1
  off_topic_references:
  - PMID:42702338
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 80
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 47
  labels_matching: 46
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0008927
    reported_labels:
    - colobomatous optic disc-macular atrophy-chorioretinopathy syndrome
    - MONDO
    ontology_label: colobomatous optic disc-macular atrophy-chorioretinopathy syndrome
  not_configured: 11
  not_configured_terms:
  - Chr8:35
  - Chr14:60976393
  - Chr14:60976501
  - Chr14:60976537
  - Chr14:60977843
  - Chr14:60977864
  - Chr14:60977954
  - DOID:0080635
  - OMIA:002208
  - MGI:1341840
  - OMIM:212550
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Colobomatous Optic Disc-Macular Atrophy-Chorioretinopathy Syndrome
- **MONDO ID:** MONDO:0008927 (if available)
- **Causal gene(s):** SIX6
- **OMIM:** OMIM:212550
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Colobomatous Optic Disc-Macular Atrophy-Chorioretinopathy Syndrome** covering all of the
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

The ESearch call returned 200 of 254 matching PMIDs, the maximum for one request. The PubMed page was only partly readable, so the title/year list below is incomplete.

**1. ESearch PMIDs (retmax=200, Count=254)**

https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=200&term=SIX6[tiab]

43078461, 43057805, 42936879, 42775869, 42713962, 42670983, 42650112, 42472310, 42305012, 42263061,
41937268, 41894275, 41892811, 41619599, 41533905, 41482736, 41230783, 41211298, 41019293, 40773282,
40650499, 40576883, 40508395, 40408779, 40083070, 39940984, 39867730, 39779741, 39728383, 39482785,
39452667, 39446806, 39208423, 38994907, 38890595, 38815792, 38767679, 38736399, 38674425, 38648478,
38564016, 38552146, 38411527, 38384840, 38382466, 38343780, 38283605, 38241218, 38186275, 38146910,
38063470, 38038692, 38020694, 37993605, 37530275, 37221451, 37205402, 37108898, 36942798, 36596020,
36558871, 36553630, 36494376, 36478624, 36438701, 36370483, 36359808, 36351932, 36341038, 36279467,
36208020, 36137074, 36096985, 35968143, 35817658, 35790732, 35702176, 35693420, 35658088, 35397550,
35263762, 35078367, 35022715, 35017159, 35008655, 34980803, 34869356, 34455959, 34408948, 33897626,
33728958, 33553411, 33527498, 33460064, 33396423, 33297606, 33294026, 33258105, 33148175, 33108933,
33007443, 32973719, 32933932, 32835548, 32821913, 32719476, 32595699, 32591430, 32557945, 32366993,
32246740, 32050893, 31844685, 31740454, 31705443, 31526458, 31375626, 31284308, 31214206, 31211355,
31207931, 31023827, 30765521, 30586556, 30506831, 30485816, 30405695, 30353515, 30005032, 29907630,
29746601, 29692399, 29691916, 29552749, 29461140, 29452408, 29405792, 29276656, 29261660, 29190129,
28924151, 28831051, 28792678, 28717659, 28663559, 28501477, 28472212, 28438336, 27821176, 31149124,
27399099, 27349740, 27320044, 27260188, 27226320, 27146104, 27013679, 26690118, 26583031, 26497896,
26383992, 26365380, 26305337, 26283078, 25941476, 25915183, 25883592, 25849520, 25798827, 25711633,
25669751, 25537207, 25461262, 25414181, 25242315, 25224223, 25089541, 25074684, 25048735, 25025965,
24875647, 24702266, 24502207, 24357464, 24313955, 24258795, 24150847, 24148613, 24029076, 24002674,
23978614, 23963167, 23599765, 23396134, 23382588, 23167593, 22848398, 22792072, 22581619, 22570617

The remaining 54 of the 254 hits are not in this list. Page 2 of the PubMed results would have them; I did not fetch it.

**2. PubMed results page (title and year)**

https://pubmed.ncbi.nlm.nih.gov/?term=SIX6[tiab]&size=200

The page reports 254 results. The entries below were read verbatim from the page text. Entries 39 to 161 could not be read verbatim: the fetch tool returned only a model-generated summary for that span, and I have not used it. That summary also listed some PMIDs that are not in the ESearch list, and some titles that look unrelated to SIX6, so it is unreliable. Entry 38 was cut off before its PMID and year appeared.

| # | PMID | Year | Title |
|---|---|---|---|
| 1 | 31284308 | 2019 | Association of Polymorphisms at the SIX1-SIX6 Locus With Primary Open-Angle Glaucoma. |
| 2 | 35658088 | 2022 | Association of Polymorphisms at the SIX1/SIX6 Locus With Normal Tension Glaucoma in a Korean Population. |
| 3 | 25915183 | 2015 | Homeodomain Proteins SIX3 and SIX6 Regulate Gonadotrope-specific Genes During Pituitary Development. |
| 4 | 31844685 | 2019 | SIX3 and SIX6 interact with GEMININ via C-terminal regions. |
| 5 | 24875647 | 2014 | Discovery and functional annotation of SIX6 variants in primary open-angle glaucoma. |
| 6 | 32719476 | 2020 | Age-dependent regional retinal nerve fibre changes in SIX1/SIX6 polymorphism. |
| 7 | 32835548 | 2020 | SIX6 is a TAL1-regulated transcription factor in T-ALL and associated with inferior outcome. |
| 8 | 36596020 | 2022 | Lack of association between SIX1/SIX6 locus polymorphisms and pseudoexfoliation syndrome in a population from the Republic of Korea. |
| 9 | 28501477 | 2017 | Co-accumulation of cis-regulatory and coding mutations during the pseudogenization of the Xenopus laevis homoeologs six6.L and six6.S. |
| 10 | 35017159 | 2023 | Association of SIX1-SIX6 polymorphisms with peripapillary retinal nerve fibre layer thickness in children. |
| 11 | 12441302 | 2003 | Six3 and Six6 activity is modulated by members of the groucho family. |
| 12 | 23396134 | 2013 | Genome-wide meta-analyses of multiancestry cohorts identify multiple new susceptibility loci for refractive error and myopia. |
| 13 | 35790732 | 2022 | Mutually exclusive epigenetic modification on SIX6 with hypermethylation for precancerous stage and metastasis emergence tracing. |
| 14 | 31705443 | 2020 | The Homeodomain Transcription Factors Vax1 and Six6 Are Required for SCN Development and Function. |
| 15 | 38552146 | 2024 | Secreted in Xylem 6 (SIX6) Mediates Fusarium oxysporum f. sp. fragariae Race 1 Avirulence on FW1-Resistant Strawberry Cultivars. |
| 16 | 30485816 | 2018 | Six3 and Six6 Are Jointly Required for the Maintenance of Multipotent Retinal Progenitors through Both Positive and Negative Regulation. |
| 17 | 33007443 | 2020 | Developmental expression patterns of six6: A gene linked with spawning ecotypes in Atlantic salmon. |
| 18 | 35693420 | 2022 | Novel SIX6 mutations cause recessively inherited congenital cataract, microcornea, and corneal opacification with or without coloboma and microphthalmia. |
| 19 | 34869356 | 2021 | CRISPR Generated SIX6 and POU4F2 Reporters Allow Identification of Brain and Optic Transcriptional Differences in Human PSC-Derived Organoids. |
| 20 | 40576883 | 2025 | The role of SIX6 gene in juvenile open-angle glaucoma: a subtle contributor to the mutational landscape. |
| 21 | 31211355 | 2019 | Deletion of the Homeodomain Protein Six6 From GnRH Neurons Decreases GnRH Gene Expression, Resulting in Infertility. |
| 22 | 28438336 | 2017 | Distinct cis-acting regions control six6 expression during eye field and optic cup stages of eye formation. |
| 23 | 30765521 | 2019 | Six6 and Six7 coordinately regulate expression of middle-wavelength opsins in zebrafish. |
| 24 | 27349740 | 2016 | Association of Effector Six6 with Vascular Wilt Symptoms Caused by Fusarium oxysporum on Soybean. |
| 25 | 37205402 | 2023 | Six3 and Six6 jointly regulate the identities and developmental trajectories of multipotent retinal progenitor cells in the mouse retina. |
| 26 | 26365380 | 2015 | P16INK4a Upregulation Mediated by SIX6 Defines Retinal Ganglion Cell Pathogenesis in Glaucoma. |
| 27 | 41937268 | 2026 | The Transcription Factors Six3 and Six6 in Neuromedin-S Neurons Differentially Affect Circadian Rhythms. |
| 28 | 30586556 | 2019 | Association of the SIX6 locus with primary open angle glaucoma in southern Chinese and Japanese. |
| 29 | 23382588 | 2013 | Aberrant development of the suprachiasmatic nucleus and circadian rhythms in mice lacking the homeodomain protein Six6. |
| 30 | 31207931 | 2019 | A SIX6 Nonsense Variant in Golden Retrievers with Congenital Eye Malformations. |
| 31 | 41533905 | 2026 | Genetic Link Across Species: SIX6, a Major Human Glaucoma Gene, Confers Susceptibility to Glaucoma in Shiba-Inu Dogs. |
| 32 | 22005280 | 2011 | Eye development genes and known syndromes. |
| 33 | 29405792 | 2018 | Identification and genotype phenotype correlation of novel mutations in SIX6 gene in primary open angle glaucoma. |
| 34 | 39446806 | 2024 | Six3 and Six6 jointly control diverse target genes in multiple cell populations over developmental trajectories of mouse embryonic retinal progenitor cells. |
| 35 | 39482785 | 2024 | Amlodipine increases risk of primary open-angle glaucoma. |
| 36 | 24150847 | 2014 | Exome sequencing and functional analyses suggest that SIX6 is a gene involved in an altered proliferation-differentiation balance early in life and optic nerve degeneration at old age. |
| 37 | 21228153 | 2011 | Hypothalamic dysregulation and infertility in mice lacking the homeodomain protein Six6. |
| 38 | not visible | not visible | Entry cut off at "Molecular Genetics of Glaucoma:" |
| 162 | 39779741 | 2025 | SIX1 aggravates the progression of spinal cord injury in mice by promoting M1 polarization of microglia. |
| 163 | 27320044 | 2016 | The FonSIX6 gene acts as an avirulence effector in the Fusarium oxysporum f. sp. niveum - watermelon pathosystem. |
| 164 | 33897626 | 2021 | Identification and Expression of Secreted In Xylem Pathogenicity Genes in Fusarium oxysporum f. sp. pisi. |
| 165 | 31214206 | 2019 | Molecular Diagnostics of Banana Fusarium Wilt Targeting Secreted-in-Xylem Genes. |
| 166 | 23167593 | 2013 | Homozygous truncation of SIX6 causes complex microphthalmia in humans. |
| 167 | 31740454 | 2020 | Transcription Profiles of Age-at-Maturity-Associated Genes Suggest Cell Fate Commitment Regulation as a Key Factor in the Atlantic Salmon Maturation Process. |
| 168 | 22318629 | 2012 | Dual transcriptional activities of SIX proteins define their roles in normal and ectopic eye development. |
| 169 | 30353515 | 2019 | Generation of Conditional Knockout Mice by Sequential Insertion of Two loxP Sites In Cis Using CRISPR/Cas9 and Single-Stranded DNA Oligonucleotides. |
| 170 | 18666230 | 2008 | Branchiootorenal syndrome and oculoauriculovertebral spectrum features associated with duplication of SIX1, SIX6, and OTX2 resulting from a complex chromosomal rearrangement. |
| 171 | 15704100 | 2005 | Novel dominant-negative mutation within the six domain of the conserved eye specification gene sine oculis inhibits eye development in Drosophila. |
| 172 | 31526458 | 2019 | Application of GLAD-PCR Assay for Study on DNA Methylation in Regulatory Regions of Some Tumor-Suppressor Genes in Lung Cancer. |
| 173 | 17919533 | 2007 | TCF4 deficiency expands ventral diencephalon signaling and increases induction of pituitary progenitors. |
| 174 | 34980803 | 2022 | Differentiation of the Pea Wilt Pathogen Fusarium oxysporum f. sp. pisi from Other Isolates of Fusarium Species by PCR. |
| 175 | 18293925 | 2008 | DNA-binding and regulation mechanisms of the SIX family of retinal determination proteins. |
| 176 | 37993605 | 2023 | Changes in discourse on unmet need for family planning among married women in India: evidence from NFHS-5 (2019-2021). |
| 177 | 38038692 | 2024 | Combined Use of Phenotype-Based and Genome-Informed Approaches Identified a Unique Fusarium oxysporum f. sp. cubense Isolate in Hawaii. |
| 178 | 25089541 | 2014 | Whole genome DNA methylation signature of HER2-positive breast cancer. |
| 179 | 25242315 | 2015 | Association of open-angle glaucoma loci with incident glaucoma in the Blue Mountains Eye Study. |
| 180 | 29461140 | 2018 | Genetic investigation of ocular developmental genes in 52 patients with anophthalmia/microphthalmia. |
| 181 | 39728383 | 2024 | Geographical Distribution, Host Range and Genetic Diversity of Fusarium oxysporum f. sp. cubense Causing Fusarium Wilt of Banana in India. |
| 182 | 38890595 | 2024 | A consensus genome of sika deer (Cervus nippon) and transcriptome analysis provided novel insights on the regulation mechanism of transcript factor in antler development. |
| 183 | 23978614 | 2013 | Identification and characterization of novel alternative splice variants of human SAMD11. |
| 184 | 35702176 | 2022 | Evaluating the impact of feeding dried distillers grains with solubles on Boer goat growth performance, meat color stability, and antioxidant capacity. |
| 185 | 33460064 | 2020 | Life-history genomic regions explain differences in Atlantic salmon marine diet specialization. |
| 186 | 19799634 | 2009 | Effector gene screening allows unambiguous identification of Fusarium oxysporum f. sp. lycopersici races and discrimination from other formae speciales. |
| 187 | 36558871 | 2022 | Surveillance, Diversity and Vegetative Compatibility Groups of Fusarium oxysporum f. sp. vasinfectum Collected in Cotton Fields in Australia (2017 to 2022). |
| 188 | 15141091 | 2004 | SIX1 mutations cause branchio-oto-renal syndrome by disruption of EYA1-SIX1-DNA complexes. |
| 189 | 22581619 | 2012 | Variability in expression of a familial 2.79 Mb microdeletion in chromosome 14q22.1-22.2. |
| 190 | 36438701 | 2022 | Comprehensive analysis of the potential role and prognostic value of sine oculis homeobox homolog family in colorectal cancer. |
| 191 | 43057805 | 2026 | Effects of clinostat-based microgravity simulation on the growth and differentiation of cerebral organoids using a 3D-clinostat. |
| 192 | 18728160 | 2008 | A novel dominant negative mutation of OTX2 associated with combined pituitary hormone deficiency. |
| 193 | 12050133 | 2002 | Six3-mediated auto repression and eye development requires its interaction with members of the Groucho-related family of co-repressors. |
| 194 | 34408948 | 2021 | Anophthalmia, Global Developmental Delay, and Severe Dysphagia in a Young Girl With 14q22q23 Microdeletion Syndrome. |
| 195 | 9545529 | 1998 | Expression of two zebrafish homologues of the murine Six3 gene demarcates the initial eye primordia. |
| 196 | 25224223 | 2014 | Xenopus mutant reveals necessity of rax for specifying the eye field which otherwise forms tissue with telencephalic and diencephalic character. |
| 197 | 35968143 | 2022 | The primary function of Six5 of Fusarium oxysporum is to facilitate Avr2 activity by together manipulating the size exclusion limit of plasmodesmata. |
| 198 | 23963167 | 2013 | Investigation of known genetic risk factors for primary open angle glaucoma in two populations of African ancestry. |
| 199 | 33294026 | 2020 | Steelhead (Oncorhynchus mykiss) lineages and sexes show variable patterns of association of adult migration timing and age-at-maturity traits with two genomic regions. |
| 200 | 36351932 | 2022 | In silico comparative genomic analysis unravels a new candidate protein arsenal specifically associated with Fusarium oxysporum f. sp. albedinis pathogenesis. |

Entries 39 to 161 (about 123 hits) are not listed because I could not read them verbatim. To get them, the page 2 results and the rest of the page would need a different fetch, such as the PubMed ESearch or ESummary API with retstart, which returns the same PMIDs in a machine-readable form.

Both URLs were read. Pages fetched: the ESearch URL and the PubMed results URL (two reads of the second, at the default offset and at offset 139934).

I've gathered most of the SIX6 evidence. I'm now checking the remaining case reports and the detailed findings from the original Turkish family before I write the report.

## Report

Every URL returned HTTP 200. Quotes are kept under 125 characters. Where a statement comes from the fetch tool's model-written summary rather than verbatim page text, I say so. Where that summary conflicts with verbatim text, I follow the verbatim text.

### 1. PubMed efetch, 7 PMIDs

None of the abstracts gives HGVS c./p. notation except where noted.

- **40083070**: Arcot Sadagopan K. Ophthalmic Genet 2025 Jun;46(3):301-304. "Novel compound heterozygous variants in SIX6 cause a PAX2 like Dysplastic Optic Disc..." Findings: a 4-year-8-month-old girl with poor vision, photophobia and nystagmus noticed 4 months after birth. Exome sequencing found compound heterozygous SIX6 and TULP1 variants; both parents were heterozygous for both. No HGVS in the abstract. Quote: "Homozygous or compound heterozygous pathogenic variants in SIX6 can cause a dysplastic optic disc."
- **33108933**: Deepthi A et al. Ophthalmic Genet 2021 Feb;42(1):88-91. "SIX6-related anophthalmia/microphthalmia: second report on a deletion in a consanguineous family." The efetch output contains no abstract text, so no findings or variant can be reported from it. Panagiotou's intro (verbatim) cites this family for c.532_536del.
- **31681265**: Rudilla F et al. Front Immunol 2019;10:2325. Clinical exome sequencing of 61 unrelated patients with primary immunodeficiency. Molecular diagnosis in 19 (31%): 12 (20%) in the virtual PID panel and 7 (11%) in other genes. 5 (8%) had incomplete genotypes or variants of uncertain significance. 7 (11%) were negative on CES. The overall rate was 42% with later testing, and 12 novel mutations were described. SIX6 is not mentioned in this abstract. Quote: "A molecular diagnosis was achieved in 19 (31%) patients."
- **36341038**: Javidi E et al. Case Rep Ophthalmol 2022;13(3):793. A 3-week-old boy with bilateral microphthalmia and iris, optic nerve and chorioretinal colobomas. A 78-gene panel found a homozygous likely pathogenic SIX6 variant "resulting in the loss of the initiator methionine." No HGVS in the abstract. Quote: "a homozygous likely pathogenic variant was identified in the SIX6 gene."
- **42650885**: Rabinovich Y et al. Biomolecules 2026;16(8):1219. Microphthalmia, anophthalmia and coloboma in the Israeli population: 47 individuals from 43 families. Microphthalmia in 64%. Molecular diagnosis in 13/43 probands (30%) across 10 genes (MFRP, SMO, GJA8, SOX2, RARB, TSPAN12, SHH, PTPN11, BEST1, TP63). SIX6 is not among these, and no SIX6 variant is reported. Quote: "Definite or possible molecular diagnoses were achieved in 13/43 probands (30%)."
- **16575889**: Galera C et al. Am J Med Genet A 2006;140(9):968-74. This is a Costello syndrome (HRAS) study of behaviour and temperament, not SIX6. It compares 11 children with CS (2 y 5 m to 9 y) with 33 matched controls using CBCL and EAS. It is likely a mis-retrieved PMID. Quote: "We describe a comparative survey to evaluate the behavioral and temperamental features of children with CS."
- **21474777**: Khan K et al. Invest Ophthalmol Vis Sci 2011;52(7):4294-9. Three consanguineous Pakistani families with recessive congenital cataract-microcornea with corneal opacity. Linkage mapped to chr10cen (family MEP57, 36.8 Mb interval) and to 2ptel or 20p (MEP60). Maximum LODs were 3.09, 1.94 and 3.09. Linkage was excluded for MEP68, and SLC4A11 was excluded in MEP60. SIX6 is not named. Quote: "Autosomal recessive congenital cataract-microcornea with corneal opacity mapped to chromosome 10cen for family MEP57." Panagiotou says its family MEP68 was "partly described by Khan et al."

### 2. Panagiotou 2022, PMC9122475

Source: Mol Vis 2022;28:57-69 (PMID 35693420). "Novel SIX6 mutations cause recessively inherited congenital cataract, microcornea, and corneal opacification with or without coloboma and microphthalmia." The fetch was truncated. The final 9,037 characters were not read, and the middle portion is a model summary.

**Table 1 (partial).** The verbatim text includes the header row, which contradicts the summary's claim that headers were absent. Columns: Family, n, Ethnicity, Function, Globe, Cornea, Iris, Lens, Fundus, Mutation, Ref. Rows I could read verbatim:

| Family | n | Ethnicity | Function | Globe | Cornea | Iris | Lens | Fundus | Mutation | Ref |
|---|---|---|---|---|---|---|---|---|---|---|
| MEP68 | 3 | Pakistani | CF | - | Microcornea; vascularization; opacity/sclerocornea | Coloboma | Cataract | Normal | c.547G>C, p.(Asp183His) | This paper |
| F1332 | 1 | Turkish | LP | Microphthalmia | Sclerocornea totalis; cornea plana; vascularization | - | Cataract | [Normal ultrasound] | c.-227_572+235del1034 | This paper |
| (Syrian) | 2 | Syrian | No LP | Microphthalmia; buphthalmos | Opacity | - | nd | Retinal dystrophy; optic disc dysplasia | c.532_536del, p.(Asn178fs) | [4] |
| (Syrian) | 2 | Syrian | nd | Anophthalmia, microphthalmia | Sclerocornea | - | Cataract | nd | c.532_536del, p.(Asn178fs) | [5] |
| (Turkish) | 3 | Turkish | Low vision, nystagmus | - | nd | Coloboma | - | Pigmented macular atrophy; optic disc coloboma; chorioretinal coloboma | c.110T>C, p.(Leu37Pro) | [6] |

The reference 7 row (Rudilla; c.86G>C, p.(Arg29Pro)) appears only in the summary, with unlabelled cells: "Colour blindness, strabismus", "Cataract", "Severe coloboma". The table's end is unread, so it may be incomplete.

**Yariz et al. 2015 (ref 6).** All of these are verbatim from the intro unless marked:
- "In another report, Yariz et al. [6] described a homozygous nucleotide substitution in SIX6, c.110T>C" (p.(Leu37Pro)).
- It was found in "three affected children, aged 14, 5, and 2" of a consanguineous family. The phenotype was "iris and chorioretinal colobomas with macular atrophy and optic disc anomalies."
- Visual acuity: not stated anywhere I read. The only visual-function entry is the Table 1 row "Low vision, nystagmus."
- Functional work on retinal ganglion cells: none in the text I read. The only mention is the reference-list title, reported by the summary: "...reduces retinal ganglion cell differentiation."
- Count of prior recessive studies: the verbatim intro says "only four studies have reported SIX6 mutations associated with recessively inherited eye disease in humans [4-7]." The summary's discussion quote says "three", which conflicts with this.

**Genotype-phenotype discussion.** This text is not verbatim. The verbatim conclusion says the findings "confirm that homozygous human SIX6 mutations cause a developmental spectrum of ocular phenotypes." The summary's specific statements are unreliable. It attributes the null and missense categories to F1332 and MEP68 with citations [4,5] and [6], which mixes this paper's families with the cited ones. Treat it as unverified until the discussion is read directly.

### 3. Golden retriever, PMC6628151

Hug P et al. Genes (Basel) 2019;10(6):454. "A SIX6 Nonsense Variant in Golden Retrievers with Congenital Eye Malformations." PMID 31207931. The verbatim text covers the methods, results and discussion.

- **Dogs:** Four litters with the same father or grandfather. Seven puppies were affected out of 28 recorded. Affected males and females were in equal proportions. Malformations were unilateral or bilateral.
- **Cases (verbatim):**
  - Case 1: congenital nystagmus; congenital cataract with posterior lenticonus; retinal dysplasia with detachment; optic nerve hypoplasia; MRI showed a malformation at the cingulate gyrus.
  - Case 2: one-sided opacity from a persistent pupillary membrane; later blindness in that eye.
  - Cases 3 and 4: clouding of both eyes; post-mortem in case 4 showed "bilateral complete absence of retina, papilla and optic nerve."
  - Case 5: retinal detachment or dysplasia in one eye.
  - Case 6: laminar synechia; missing optic nerve and retinal dysplasia in the other eye.
  - Case 7: nystagmus since birth; progressive ataxia; fatal accident before examination.
- **Variant:** heterozygous c.487C>T, p.(Gln163*), Chr8:35,566,504C>T (CanFam 3.1). It truncates 84 of 246 codons. The discussion contains a typo, "c.476C>T".
- **Genotypes:** All three available cases were heterozygous. Five unaffected relatives, including the sire, were also heterozygous. The variant was absent from 464 unrelated Golden Retrievers and 17 unaffected siblings. The summary gives Table 3 counts of 3 T/C in cases and 17 C/C plus 5 T/C in unaffected relatives.
- **Inheritance:** The authors hypothesised autosomal dominant inheritance with incomplete penetrance. Verbatim: "The mutant allele most likely acts in a dominant mode of inheritance with incomplete penetrance."
- **Human SIX6 disease (verbatim):** "In humans, a complete loss of SIX6 function has been reported to cause optic disc anomalies, microphthalmia or anophthalmia." Also: "A heterozygous SIX6:p.Thr165Ala substitution was found in a human patient with congenital bilateral asymmetric microphthalmia, cataract and nystagmus." The paper also notes ODRMD (OMIM #212550).
- **Mouse Six6 (verbatim):** "Six6 knockout mice are characterized by retinal and pituitary hypoplasia." The summary said no mouse phenotype was given, which is wrong.

### 4. Carnes 2014, PMC4038608

Ulmer Carnes M et al. PLoS Genet 2014;10(5):e1004372 (PMID 24875647). "Discovery and Functional Annotation of SIX6 Variants in Primary Open-Angle Glaucoma."

- **Homozygous SIX6 mutations in humans:** the paper does not report any. Its homozygous analysis concerns the common SNP rs33912345 (Asn141His). Verbatim: patients "homozygous for the SIX6 risk allele (His141) have a statistically thinner retinal nerve fiber layer than patients homozygous for the SIX6 non-risk allele."
- **Numbers:** 262 cases and 256 controls sequenced. Duke dataset: 482 cases and 433 controls, OR 1.40, p=0.0005. Meta-analysis: OR 1.27, p=4.2×10−10. Intro GWAS SNP rs10483727: OR 1.32, p=3.87×10−11. OCT in 30 cases (12 C/C, 18 A/A): global RNFL 58.3 (8.2) µm vs 67.9 (12.4) µm, p=0.03. Inferior p=0.03 and superior p=0.04 (post hoc). Table 2 gives age-at-OCT p=0.13, but the text says 0.14.
- **Zebrafish six6b (verbatim):** "Masked scoring of both six6a and six6b morphants revealed ocular phenotypes consistent with loss of function, including a reduction in eye size in more than 80% of embryos (p<0.001)." The splice-blocking morpholino was dropped for toxicity. The summary's rescue figures (six6a 90% vs six6b 10%) are not verbatim.

**Variants (Table 1, verbatim).** The paper gives hg19 coordinates, base changes and three-letter protein changes, not c./p. HGVS strings.

| Change | Coordinate (hg19) | rs ID | MAF cases / controls | Base change |
|---|---|---|---|---|
| Glu93Gln | Chr14:60976393 | rs78954112 | 0 / 0.002 | G>C |
| Glu129Lys | Chr14:60976501 | rs146737847 | 0.008 / 0.002 | G>A |
| Asn141His | Chr14:60976537 | rs33912345 | 0.47 / 0.37 | A>C |
| Leu205Arg | Chr14:60977843 | rs45549246 | 0.002 / 0.002 | T>G |
| Thr212Met | Chr14:60977864 | rs202029915 | 0.002 / 0 | C>T |
| Ser242Ile | Chr14:60977954 | rs139302405 | 0.002 / 0 | G>T |

Five enhancer variants are also listed. The abstract (verbatim) says five SIX6 variants were hypomorphic or null, and "the sixth variant, found only in controls, was benign." That sixth variant matches Glu93Gln.

The per-variant classes come from the summary. Leu205Arg is null. Glu129Lys, Asn141His, Thr212Met and Ser242Ile are hypomorphic. Glu93Gln is benign. The source spells Ser242Ile as "Ser242IIe." The abstract also says one enhancer variant "increased expression of SIX6 and disrupted its regulation."

### 5. Expression sites, PMIDs 10381575 and 10512683

- **10381575**: López-Ríos J et al. Mech Dev 1999;83(1-2):155-9. Title: "Six9 (Optx2), a new member of the six gene family..." This is chick and mouse expression. Expression starts at presomitic stages in the head-fold, neural plate and axial mesoderm. It is strong in the presumptive and differentiating neural retina and ventral optic stalk, olfactory placodes, hypothalamus and pituitary. It is never in the lens placode. Quote: "strongly expressed in the presumptive and differentiating neural retina and ventral optic stalk."
- **10512683**: Gallardo ME et al. Genomics 1999;61(1):82-91. SIX6 is cloned and characterised; it spans 2,567 bp with two exons. It is expressed in developing and adult human retina. Chick and mouse data suggest hypothalamic and pituitary expression. SIX6 lies at 14q22.3-q23 near SIX1 and SIX4. Quote: "SIX6 is closely related to SIX3 and is expressed in the developing and adult human retina."

Carnes (verbatim intro) states that "expression of SIX6 is restricted to regions of the retina and the pituitary."

### 6. Low vision and children, review search

esearch reports 30 hits; the fetch returned 20 IDs. I read only three abstracts, and the other 17 IDs were not read.

**Recommended review: PMID 42702338.** Suppiej A et al. "Guidance (challenges and priorities) in the assessment of children with low vision: ERN-EYE clinical consensus statement." Surv Ophthalmol 2027 Mar-Apr;72(2):395-406. DOI 10.1016/j.survophthal.2026.08.014. Epub 2026 Sep 6.

- It is a modified-Delphi consensus from experts in 8 European countries.
- It gives guidance on assessing visual function in children with low vision, regardless of cause.
- Assessment "cannot be limited to testing visual acuity." It covers acuity, contrast sensitivity, visual field and colour vision.
- Tools should be age-appropriate, and caregivers have a critical role.
- Quote: "the importance of early assessment to support timely habilitation."
- This is about assessment, not rehabilitation interventions.

The other two abstracts read were GeneReviews entries on SCA34 (PMID 43186082) and CLN2 disease (PMID 42976253). Both are disease reviews that mention low vision services only briefly.

### URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=40083070,33108933,31681265,36341038,42650885,16575889,21474777
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9122475
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6628151
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4038608
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=10381575,10512683
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%22low+vision%22[tiab]+AND+child*[tiab]+AND+rehabilitation[tiab]+AND+review[pt]&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=43186082,42976253,42702338

# Colobomatous Optic Disc-Macular Atrophy-Chorioretinopathy Syndrome (SIX6): Research Report

**Scope.** This report covers MONDO:0008927 (colobomatous optic disc-macular atrophy-chorioretinopathy syndrome), OMIM 212550. It is caused by biallelic variants in **SIX6** (HGNC:10892, SIX homeobox 6). OMIM calls it "optic disc anomalies with retinal and/or macular dystrophy" (ODRMD). The SIX6 literature describes a wider spectrum than the disease name suggests. I separate the "name-defining" phenotype (one Turkish family) from other biallelic SIX6 eye disease.

**Access limits**
- The defining papers, Yariz 2015 (PMID 24702266) and Aldahmesh 2013 (PMID 23167593), have no PubMed abstract. I could not open their full text.
- Their findings are cited through OMIM search extracts and later open-access papers, marked "via".
- The OMIM and Orphanet pages blocked direct retrieval. Statements from them come from search-result extracts.
- Quotes are short, exact fragments. Where no abstract exists, no abstract quote is given.

**Key points**
- About 12 well-described patients with biallelic SIX6 variants were found, plus 2 with less certain attribution.
- Macular atrophy, the name-defining sign, is documented in only one family (3 siblings).
- Mouse data support a progenitor-proliferation and patterning mechanism. The step from there to human macular atrophy is inferred.
- I found no disease-specific therapy. Care is supportive.

---

## 1. Disease Information

**Overview.** This is a rare autosomal recessive developmental eye disease. The MONDO/MedGen definition describes bilateral colobomatous optic discs, retinal vessels arising from the peripheral disc, and macular atrophy. Peripapillary chorioretinal atrophy and chorioretinal and iris coloboma may also occur. Patients present with horizontal nystagmus and poor visual acuity ([MONDO via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008927); [MedGen 894574](https://www.ncbi.nlm.nih.gov/medgen/894574)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0008927 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0008927) |
| OMIM (disease / gene) | 212550 / 606326 | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/SIX6) |
| Orphanet | 435930 | OLS, MedGen |
| Disease Ontology | DOID:0080635 | OLS |
| GARD / UMLS | 0017719 / C4225424 | OLS |
| SNOMED CT | 1197357008 | MedGen |
| ICD-11 | LA13.8 | [KEGG H02231](https://www.kegg.jp/entry/H02231) |
| MeSH | C565876 (MONDO) or C567024 (KEGG) | **Sources conflict; verify before use** |
| ICD-10 | Not found | – |

**Synonyms**
- Optic disc anomalies with retinal and/or macular dystrophy; ODRMD (MONDO, MedGen).
- NCBI Gene also lists MCOPCT2 as a SIX6 alias ([Gene 4990](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=4990&retmode=text)).
- PanelApp still lists "Microphthalmia with cataract 2" under the same OMIM number ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/509/gene/SIX6)).

**Evidence base.** Information comes from single-family and single-patient reports plus aggregated resources. I found no registry, cohort or EHR-derived study.

---

## 2. Etiology

**Causal factor.** The cause is germline biallelic SIX6 variation. A 2022 two-family study concluded that homozygous SIX6 mutations "cause a developmental spectrum of ocular phenotypes" ([Panagiotou 2022, PMID 35693420](http://www.molvis.org/molvis/v28/57/)).

**Genetic risk factors**
- Parental consanguinity is the main recognised risk factor. It was present in the Turkish L37P family, both Panagiotou families and the Javidi case (PMIDs 24702266 via OMIM, 35693420, 36341038).
- No modifier genes or susceptibility loci have been established for this disease.

**Heterozygous variants**
- Heterozygous p.Thr165Ala was reported in one patient with bilateral microphthalmia, cataract and nystagmus (PMID 15266624, via [UniProt O95475](https://rest.uniprot.org/uniprotkb/O95475.txt)). ClinVar now lists it as of uncertain significance (VCV000004436).
- A screen of 173 patients with microphthalmia, anophthalmia or coloboma was negative: "No evidence was found that SIX6 mutations underlie human congenital structural eye malformations" (Aijaz 2004, PMID 15505031). This predates the recessive reports.

**Environmental, protective and gene-environment factors.** I found no data specific to this disease for any of these.

---

## 3. Phenotypes

### 3.1 Published patients with biallelic SIX6 variants

| Report | Patients | Variant | Findings |
|---|---|---|---|
| Yariz 2015, PMID 24702266 (via [OMIM extract](https://omim.org/entry/212550) and PMID 35693420) | 3 Turkish siblings, aged 14, 5 and 2 | c.110T>C, p.Leu37Pro | Bilateral colobomatous discs, peripheral origin of retinal vessels, macular atrophy, iris and chorioretinal coloboma. Poor acuity and horizontal nystagmus from birth. No microphthalmia or cataract |
| Aldahmesh 2013, PMID 23167593 (via PMID 35693420) | 2 Syrian brothers | c.532_536del, p.Asn178fs | 16-month-old: right buphthalmos, corneal scarring, disc cupping, retinal detachment; very small left globe. 5-year-old: bilateral retinal dystrophy and optic nerve dysplasia. No coloboma |
| Deepthi 2021, PMID 33108933 (via PMID 35693420) | 2 brothers | c.532_536del | 10-year-old: right anophthalmia; left microphthalmia, sclerocornea, cataract. 11.5-year-old: bilateral anophthalmia, severe psychomotor delay, intellectual disability |
| Panagiotou 2022, PMID 35693420, family MEP68 | 3 Pakistani adults in their 40s | c.547G>C, p.Asp183His | Microcornea, corneal vascularisation or opacity, cataract. Nystagmus and counting-fingers vision in two. Iris coloboma in one. Sclerocornea totalis in one |
| Panagiotou 2022, family F1332 | 1 Turkish child | c.-227_572+235del | Bilateral microphthalmia, sclerocornea totalis, cornea plana, congenital cataract. No posterior anomaly on ultrasound |
| [Javidi 2022, PMID 36341038](https://karger.com/Article/FullText/526545) | 1 boy, seen at 3 weeks | c.1A>G (start-loss) | Bilateral microphthalmia; inferior iris, optic nerve and chorioretinal colobomas; horizontal nystagmus; esotropia; high myopia |

**Less certain cases**
- **Arcot Sadagopan 2025 (PMID 40083070).** A girl aged 4 years 8 months had a PAX2-like dysplastic disc, poor vision, photophobia and nystagmus. She carried compound heterozygous variants in both SIX6 and TULP1. The second gene could confound attribution of the retinal findings (my inference).
- **Rudilla 2019 (PMID 31681265).** Panagiotou credits this paper with a 38-year-old man homozygous for p.Arg29Pro who had cataract, colour blindness and severe coloboma. The abstract concerns immunodeficiency exomes and does not mention SIX6, so check the full text.

### 3.2 Phenotype terms and frequencies

Counts are **my own tally** across the 12 patients in the table above. They reflect ascertainment and incomplete examination, not true frequencies.

| Phenotype | HPO term | Approximate count | Notes |
|---|---|---|---|
| Optic disc coloboma | HP:0000588 (Optic disc coloboma) | 4/12 | All 3 Yariz siblings and the Javidi case |
| Dysplastic or cupped disc without coloboma | – | 2/12 | Aldahmesh siblings |
| Macular atrophy | HP:0007401 (Macular atrophy) | 3/12 | Yariz family only |
| Chorioretinal coloboma | HP:0000567 (Chorioretinal coloboma) | At least 2/12 | Listed as "rare" in the OMIM extract |
| Iris coloboma | HP:0000612 (Iris coloboma) | At least 3/12 | Yariz family, MEP68, Javidi |
| Peripapillary atrophy | HP:0007950 (Peripapillary chorioretinal atrophy) | Not countable | Database definition |
| Nystagmus | HP:0000666 (Horizontal nystagmus); HP:0000639 (Nystagmus) | 6/12 | Congenital or early infancy |
| Poor vision | HP:0007663 (Reduced visual acuity); HP:0000505 (Visual impairment) | Probably all | Range: counting fingers to no light perception |
| Small or absent globe | HP:0000568 (Microphthalmia) | About 6/12 | Not seen in the L37P or D183H families |
| Corneal opacity or sclerocornea | HP:0007957 (Corneal opacity); HP:0000647 (Sclerocornea) | About 6/12 | – |
| Microcornea | HP:0000482 (Microcornea) | At least 3/12 | MEP68; corneal diameters were also small in Javidi |
| Congenital cataract | HP:0000519 (Developmental cataract) | About 5/12 | – |
| Retinal dystrophy | HP:0000556 (Retinal dystrophy) | 1–2/12 | Aldahmesh siblings |
| Retinal detachment | HP:0000541 (Retinal detachment) | 1/12 | – |
| Buphthalmos | HP:0000557 (Buphthalmos) | 1/12 | – |

- **Onset:** HP:0003577 (Congenital onset).
- **Severity:** variable between families, generally severe for vision.
- **Progression:** not documented longitudinally.
- **Extraocular features:** the Panagiotou families had no systemic abnormality. Endocrine work-up and intracranial MRI were normal in the Javidi case. One Deepthi sibling had intellectual disability, and causality is unproven.
- **Quality of life:** no EQ-5D, SF-36 or similar data were found. Early severe visual loss is the expected main driver.

---

## 4. Genetic and Molecular Information

**Gene.** SIX6 (HGNC:10892; OMIM 606326; NCBI Gene 4990; ENSG00000184302) lies at 14q23.1. The MANE transcript is NM_007374.3 ([HGNC](https://rest.genenames.org/fetch/symbol/SIX6)). It has two exons (PMID 10512683) and encodes a 246-residue nuclear protein with a homeodomain at residues 128–187 (UniProt O95475).

| Variant | Type | ClinVar status | Population frequency |
|---|---|---|---|
| c.110T>C, p.Leu37Pro (rs786204851) | Missense, SIX domain | Pathogenic, no assertion criteria (VCV000189378) | gnomAD exomes 6.9 × 10⁻⁷ |
| c.532_536del, p.Asn178fs (rs786205142) | Frameshift | Likely pathogenic, multiple submitters (VCV000189377) | None returned |
| c.547G>C, p.Asp183His (rs1594631582) | Missense, homeodomain | Pathogenic, single submitter (VCV000637058) | Absent from gnomAD per authors |
| c.-227_572+235del (1,034 bp) | Exon 1 deletion | Pathogenic, single submitter (VCV000637953) | Absent from public databases per authors |
| c.1A>G, p.? | Start-loss | "Likely pathogenic" per authors | Not retrieved |
| c.549C>G, p.Asp183Glu | Missense | Likely pathogenic, single submitter (VCV000870595) | Not retrieved |
| c.433G>T, p.Glu145Ter | Nonsense | Likely pathogenic, single submitter (VCV003776768) | Not retrieved |

Frequencies are from the [Ensembl VEP API](https://rest.ensembl.org/vep/human/hgvs/ENST00000327720.6:c.110T%3EC?content-type=application/json). Classifications are from [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=SIX6%5Bgene%5D).

**Variants that need care**
- **p.Glu129Lys (rs146737847)** has conflicting ClinVar classifications. Its gnomAD genome frequency is 0.41% overall and 0.70% in non-Finnish Europeans.
- **p.His141Asn (rs33912345)** is a common polymorphism linked to glaucoma, not to this syndrome.

**Functional consequence.** The pattern fits loss of function. Null alleles (exon 1 deletion, start-loss) cause disease, and heterozygous parents of the deletion case were asymptomatic (PMID 35693420). Per the OMIM extract, L37P reduced the number of differentiated retinal ganglion cells in mouse retinal progenitors ([OMIM 606326](https://omim.org/entry/606326), reporting PMID 24702266). All reported disease variants are germline.

**Genotype-phenotype.** Panagiotou placed null variants at "the more severe end". The Yariz missense cases had no microphthalmia. The start-loss case had both microphthalmia and coloboma. Numbers are too small to be predictive.

**Chromosomal abnormalities.** One of three reported 14q22.3-q23 deletion cases was shown to be SIX6-hemizygous. The authors argued this was "strongly suggesting that SIX6 haploinsufficiency is responsible" for bilateral anophthalmia and pituitary anomalies (Gallardo 1999, PMID 10512683). Healthy heterozygous carriers of a SIX6 null allele weaken that view. Other deleted genes may contribute (my inference).

**Modifier genes and epigenetics.** No disease-specific data were found.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none are reported for this Mendelian disease.
- **Infectious agents:** not applicable.
- A completed study of possible environmental causes of uveal coloboma (NCT04833361) addresses coloboma in general, not SIX6 disease ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04833361)).

---

## 6. Mechanism / Pathophysiology

### 6.1 Causal chain

1. **Biallelic SIX6 variants** lead to absent or impaired SIX6 protein. *Predicted for null alleles; L37P impairment was shown in mouse progenitors (via OMIM).*
2. **Loss of SIX6** results in reduced transcriptional repression with Dach and Groucho/TLE co-repressors. *Partner interactions shown in mouse, medaka and cell systems.*
3. **Loss of repression** leads to de-repression of cell-cycle inhibitors such as p27Kip1. *Demonstrated in mouse.*
4. The mechanism then branches:
   - **4a. Reduced proliferation** of retinal progenitors results in a small, hypoplastic retina. *Demonstrated in mouse.* This leads to microphthalmia in humans. *Inferred.*
   - **4b. Impaired ganglion cell differentiation** leads to a deficient optic nerve and dysplastic disc. *Cell assay for L37P; the clinical link is inferred.*
   - **4c. Disturbed Wnt/FGF patterning** results in loss of neuroretinal identity. *Shown only when Six3 and Six6 are both lost in mouse; relevance to human SIX6 disease is inferred.*
5. **Abnormal optic cup and ventral stalk development** leads to failed optic fissure closure, and hence iris, chorioretinal and disc coloboma. *Inferred. Six6 is expressed in the ventral optic stalk.*
6. **Abnormal central retina and choroid** results in macular and peripapillary atrophy. *Inferred. Whether this is developmental or degenerative is unknown.*
7. **Disc and macular maldevelopment** lead to low vision, nystagmus and strabismus from infancy.

Corneal opacity and cataract are not explained by this chain. Six6 is reported as never expressed in the lens placode (PMID 10381575). Anterior segment disease may therefore be secondary to abnormal optic cup signalling (my inference).

### 6.2 Supporting evidence

| Finding | System | Evidence |
|---|---|---|
| Six6 represses cell-cycle inhibitors | Mouse | Six6 "acting as a strong tissue-specific repressor, regulates early progenitor cell proliferation" (Li 2002, PMID 12130660) |
| Groucho/TLE co-repressors | Yeast two-hybrid, medaka | TLE1 and AES are SIX6 cofactors; TLE1 synergy expands the eye field (PMID 12441302) |
| Joint action with Six3 | Double-knockout mouse | They "suppress Wnt/β-catenin signaling but promote retinogenic factors" (Diacou 2018, PMID 30485816) |
| Transcriptome | Mouse single-cell RNA-seq | "Wnt signaling was upregulated, whereas FGF signaling was downregulated." (Ferrena 2024, PMID 39446806) |
| Early expression | Chick, mouse | "strongly expressed in the presumptive and differentiating neural retina and ventral optic stalk" (PMID 10381575) |
| Knockdown | Zebrafish | six6b loss gave small eyes and thinner optic nerves; cdkn2b rose 5.5-fold (PMID 24150847) |

### 6.3 Related but distinct: glaucoma

- Common SIX6 variation is a risk factor for primary open-angle glaucoma, MONDO:0005338 (open-angle glaucoma). The Asn141His meta-analysis gave an odds ratio of 1.27 (p = 4.2 × 10⁻¹⁰; Carnes 2014, PMID 24875647).
- Risk-allele homozygotes had a thinner nerve fibre layer: 58.3 vs 67.9 µm in 30 cases (p = 0.03; same paper).
- One study links the risk allele to p16INK4a-driven ganglion cell senescence (PMID 26365380).
- This supports a lasting role for SIX6 in ganglion cells. It is not evidence that ODRMD itself progresses.

### 6.4 Ontology terms

- **Biological process:** GO:0001654 (eye development); GO:0048593 (camera-type eye morphogenesis); GO:0060041 (retina development in camera-type eye); GO:0021554 (optic nerve development); GO:0000122 (negative regulation of transcription by RNA polymerase II); GO:0060070 (canonical Wnt signaling pathway); GO:0007405 (neuroblast proliferation).
- **Cell types:** CL:0002672 (retinal progenitor cell); CL:0000740 (retinal ganglion cell). Secondary involvement of CL:0002586 (retinal pigment epithelial cell) and CL:0000210 (photoreceptor cell) is inferred from the atrophy.

**No data found:** metabolic, immune, proteomic, metabolomic, lipidomic, spatial or patient-tissue studies. A human stem-cell SIX6-GFP reporter line marks early eye-field cells (PMID 34869356). It is a marker line, not a disease model.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0001783 (optic disc); UBERON:0000966 (retina); UBERON:0000053 (macula lutea); UBERON:0001776 (optic choroid) |
| Other ocular | UBERON:0001769 (iris); UBERON:0000964 (cornea); UBERON:0000965 (lens of camera-type eye); UBERON:0000941 (cranial nerve II) |
| Developmental | UBERON:0003072 (optic cup); UBERON:0005412 (optic fissure) |
| Possible extraocular, from mouse data | UBERON:0000007 (pituitary gland); UBERON:0002034 (suprachiasmatic nucleus); UBERON:0000959 (optic chiasma) |
| Subcellular | GO:0005634 (nucleus); GO:0000785 (chromatin) |

- **Laterality:** usually bilateral, sometimes asymmetric (PMIDs 36341038 and 23167593 via 35693420).
- **MRI in the one imaged case:** bilateral optic nerve coloboma, a cyst continuous with the right coloboma, ectatic nerve sheaths and slightly small optic nerves. The chiasm was at the lower limit of normal (PMID 36341038).

---

## 8. Temporal Development

- **Onset:** congenital. Orphanet lists neonatal onset (via search extract). In the Yariz family, poor acuity and nystagmus were present "since birth" (OMIM extract).
- **Course:** a lifelong structural defect. No natural-history study exists, so stability versus slow progression of macular atrophy is unknown.
- **Stages and remission:** no staging system exists, and remission is not expected.
- **Critical periods:** embryonic eye formation for the primary defect. Infancy and early childhood matter for treating refractive error and amblyopia (general principle).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** below 1 in 1,000,000 (Orphanet, via search extract). Incidence is unknown.
- **Penetrance:** appears complete in reported homozygotes, but numbers are small and cases were ascertained through disease.
- **Expressivity:** variable, even within a sibship.
- **Founder effect:** c.532_536del recurs in two families, and a founder effect has been suggested (PMID 33108933, via PMID 35693420).
- **Reported origins:** Turkish, Syrian and Pakistani families, plus one Chinese child with the less certain diagnosis. This probably reflects consanguinity and ascertainment.
- **Yield in cohorts:** no further SIX6 variants in 196 patients with microphthalmia-spectrum disease (PMID 35693420). SIX6 was also not among the diagnoses in 43 Israeli families (PMID 42650885).
- **Sex ratio:** no bias is evident, but numbers are too few to assess.
- **Not available:** carrier frequency and germline mosaicism data. Anticipation is not expected.

---

## 10. Diagnostics

**Clinical evaluation.** No formal diagnostic criteria exist. [Gene Vision](https://gene.vision/knowledge-base/six6/) (updated November 2020) lists these investigations:
- B-scan ultrasound for axial length
- Electrophysiology
- NCIT:C20828 (Optical Coherence Tomography) and fundus autofluorescence
- NCIT:C16809 (Magnetic Resonance Imaging) of brain and orbits
- Paediatric systemic assessment

NCIT:C120698 (Ophthalmoscopy) is the key first step. Dense corneal or lens opacity can hide the fundus. I found no published ERG or OCT values for confirmed cases. There are no laboratory biomarkers or characteristic biopsy findings.

**Genetic testing**
- **First line:** a microphthalmia/anophthalmia/coloboma gene panel. A 78-gene panel identified the Javidi case.
- **Exome:** NCIT:C101295 (Whole Exome Sequencing) identified the compound heterozygous case (PMID 40083070).
- **Copy-number analysis is important.** One causal allele is a 1,034 bp deletion of exon 1 that sequencing alone could miss.
- **Chromosomal microarray:** consider when pituitary, brain or developmental features suggest a 14q22-q23 deletion.
- **Segregation testing:** confirms that variants are in trans.
- **Mitochondrial and repeat-expansion testing:** no indication for this disease.

**Differential diagnosis.** The gene associations below are general background. I did not retrieve distinguishing-feature sources for each.

| Condition | Useful distinction |
|---|---|
| MONDO:0007352 (renal coloboma syndrome), PAX2 | Renal disease; SIX6 discs can look "PAX2 like" (PMID 40083070) |
| MONDO:0018169 (morning glory syndrome) | Funnel-shaped disc anomaly |
| MONDO:0007354 (coloboma of optic nerve) | No SIX6 variants or macular atrophy |
| MONDO:0007630 (North Carolina macular dystrophy) | Macular lesion without disc coloboma |
| MONDO:0008965 (CHARGE syndrome) | Heart, choanal, ear and growth features (PMID 20301296) |
| MONDO:0018998 (Leber congenital amaurosis) | Severely reduced ERG without coloboma |
| MONDO:0008428 (septooptic dysplasia) | Pituitary and midline brain anomalies |

**Screening.** No newborn screening programme was found. Cascade testing is appropriate once family variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** no disease-related deaths were found, and there are no life-expectancy data. Survival is probably unaffected in isolated ocular disease (inference).
- **Vision:** generally poor. Reported levels are counting fingers (family MEP68), light perception (F1332) and no light perception (Aldahmesh family) (Table 1, PMID 35693420).
- **Complications:** retinal detachment, glaucoma or buphthalmos, cataract, amblyopia and strabismus.
- **General coloboma risk:** in 335 paediatric eyes with chorioretinal coloboma, retinal detachment prevalence was 17.6% (Uhumwangho 2014, PMID 24675580). This is not SIX6-specific.
- **Recovery:** the structural defect is irreversible.
- **Prognostic factors:** no validated markers. Microphthalmia, dense anterior opacity, and macular or disc involvement plausibly predict worse vision.

---

## 12. Treatment

**No disease-modifying treatment was found.** Gene Vision describes "Supportive management" and lists therapies under research as "None at present" (2020).

| Intervention | Role | Evidence |
|---|---|---|
| Refractive correction | Treat high ametropia | Javidi case: −19.00 and −13.00 D spheres, given glasses |
| Amblyopia patching | Attempted in early childhood | "unsuccessful" in the Javidi case |
| Strabismus surgery | Ocular alignment | Performed in the Javidi case |
| NCIT:C157809 (Cataract Surgery) | Selected eyes | "can pose a challenge" in microphthalmic coloboma eyes (Lingam 2021, PMID 33746210) |
| NCIT:C217424 (Laser Photocoagulation) along the coloboma margin | May prevent detachment | Detachment in 2.9% of lasered vs 24.1% of untreated eyes (PMID 24675580) |
| NCIT:C50837 (Vitrectomy) | Repair of detachment | General practice; no SIX6 outcomes found |
| NCIT:C15315 (Rehabilitation), low vision support | Function, education, mobility | European consensus stresses "early assessment to support timely habilitation" (PMID 42702338) |

**Caution on laser.** The comparison was non-randomised, and the groups had different follow-up (1.59 vs 0.79 years). Laser is also hard to complete when the disc lies inside the coloboma (PMID 33746210).

**Advanced therapy.** I found no gene, cell or RNA therapy trial for SIX6 disease. NCIT:C15238 (Gene Therapy) faces a basic obstacle because the defect arises during embryonic eye formation (inference). My registry search was partial.

**Relevant observational studies** ([ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.cond=coloboma&pageSize=20))
- NCT01778543: genetics of microphthalmia, anophthalmia and coloboma (recruiting).
- NCT06293560: genetic epidemiology in children (recruiting).
- NCT06408701: optic vesicle organoids for ocular malformations (recruiting).

**Pharmacotherapy and pharmacogenomics.** None are specific to this disease.

---

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling). Carrier parents have a 25% recurrence risk per pregnancy under recessive inheritance.
- **Reproductive options:** prenatal or preimplantation testing is possible in principle once both variants are known. No SIX6-specific reports were found.
- **Carrier testing:** NCIT:C62694 (Mutation Carrier Screening) for relatives, especially in consanguineous families.
- **Secondary prevention:** early eye examination of siblings and prompt refractive correction.
- **Tertiary prevention:** monitoring for retinal detachment and raised eye pressure, with individual discussion of prophylactic laser.
- **Glaucoma risk in heterozygous carriers of null alleles:** unknown. The common-variant association does not answer this.
- **Immunisation, lifestyle and public health measures:** not applicable.

---

## 14. Other Species / Natural Disease

**Dog, NCBITaxon:9615 (Canis lupus familiaris).** OMIA lists "Eye malformation, SIX6-related" (OMIA:002208-9615).
- **Golden Retriever:** 7 of 28 recorded puppies from four litters were affected. Findings included retinal dysplasia, optic nerve hypoplasia or absence, cataract and nystagmus (Hug 2019, PMID 31207931).
- **Variant:** "A heterozygous private nonsense variant, c.487C>T, was found in the SIX6 gene." It encodes p.(Gln163*).
- **Inheritance:** dominant with incomplete penetrance was suggested, as five carriers looked unaffected. This **differs from the recessive human disease**.
- **Shiba Inu:** a SIX6 3′UTR variant is associated with glaucoma (odds ratio 3.56). Canine and human proteins share 98.4% identity (Baba 2026, PMID 41533905).

**Orthologues (NCBI Gene IDs)**

| Species | Gene | ID |
|---|---|---|
| Mouse | Six6 | 20476 |
| Dog | SIX6 | 490718 |
| Cattle | SIX6 | 539749 |
| Chicken | SIX6 | 395843 |
| *Xenopus laevis* | six6.L | 398128 |
| Zebrafish | six6a / six6b | 394080 / 553611 |

The disease is not transmissible and has no zoonotic potential.

---

## 15. Model Organisms

| Model | Phenotype | Match to human disease |
|---|---|---|
| Mouse Six6 knockout, NCBITaxon:10090 (Mus musculus) | "retinal and pituitary gland hypoplasia, hypothalamic dysregulation, and reduced male and female fertility" ([MGI:1341840](https://www.informatics.jax.org/marker/MGI:1341840)); optic nerve and chiasm sometimes absent ([press report on PMID 12130660](https://www.eurekalert.org/news-releases/496783)) | Partial: retina and optic nerve |
| Mouse, circadian studies | Irregular rhythms in all nulls; suprachiasmatic markers absent (PMID 23382588) | Not reported in patients |
| Mouse, GnRH studies | "90% loss of GnRH neurons by postnatal day 1" (PMID 31211355) | Not reported in patients |
| Mouse Six3/Six6 double knockout | Loss of multipotent neuroretinal progenitors (PMID 30485816) | Mechanistic; more severe than single loss |
| Zebrafish knockdown, NCBITaxon:7955 (Danio rerio) | Reduced eye size in more than 80% of embryos (PMID 24875647) | Small eye; useful for variant testing |
| *Xenopus laevis* six6.L/six6.S disruption | Reduced eye size, greater with six6.L (PMID 28501477) | Small eye |

**Limitations**
- MGI lists **no mouse model** formally annotated to this disease ([MGI disease page](https://www.informatics.jax.org/disease/OMIM:212550)).
- Mice lack a macula, so macular atrophy cannot be modelled directly.
- I found no report of coloboma as a consistent feature of Six6-null mice.
- Zebrafish knockdowns used morpholinos, which can have off-target effects.

**Applications.** Models suit studies of progenitor proliferation, variant function and hypothalamic roles. The mouse findings give a reason to ask patients about puberty, fertility and sleep, although no human deficit has been shown.

---

## Evidence Gaps and Curation Notes

1. **The name-defining phenotype rests on one family.** Annotate macular atrophy with that limitation.
2. **Read Yariz 2015 and Aldahmesh 2013 in full** before entering patient-level acuity, ERG or functional data.
3. **Resolve the MeSH conflict** (C565876 vs C567024).
4. **Do not merge** the glaucoma association or heterozygous T165A report with the recessive disease.
5. **Verify the Rudilla attribution** (p.Arg29Pro) and the TULP1 confounder in the 2025 case.
6. **Recent literature is sparse.** The main additions since 2020 are PMIDs 33108933, 35693420, 36341038, 39446806 and 40083070.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 35 |
| On topic | 18 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42702338` (2 mentions) - Guidance (challenges and priorities) in the assessment of children with low vision: ERN-EYE clinical consensus statement.
  - shared terms: human

Weighed against this report's own most characteristic terms: `six6`, `optic`, `disease`, `coloboma`, `retinal`, `eye`, `found`, `variant`, `microphthalmia`, `nerve`, `family`, `gene`, `disc`, `cataract`, `human`, `macular`, `atrophy`, `patient`, `mouse`, `nystagmus`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 80 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 11 |
| Terms whose name was checked | 47 |
| Terms named correctly | 46 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008927` (5 mentions) - the report calls it "colobomatous optic disc-macular atrophy-chorioretinopathy syndrome", "MONDO"; MONDO calls it **colobomatous optic disc-macular atrophy-chorioretinopathy syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0008927` - called "colobomatous optic disc-macular atrophy-chorioretinopathy syndrome", "MONDO"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Chr8:35` (1 mention)
- `Chr14:60976393` (1 mention), reported as "Glu93Gln"
- `Chr14:60976501` (1 mention), reported as "Glu129Lys"
- `Chr14:60976537` (1 mention), reported as "Asn141His"
- `Chr14:60977843` (1 mention), reported as "Leu205Arg"
- `Chr14:60977864` (1 mention), reported as "Thr212Met"
- `Chr14:60977954` (1 mention), reported as "Ser242Ile"
- `DOID:0080635` (1 mention), reported as "Disease Ontology"
- `OMIA:002208` (1 mention)
- `MGI:1341840` (3 mentions)
- `OMIM:212550` (2 mentions)