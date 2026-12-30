---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:50:32.249784'
end_time: '2026-12-30T17:59:05.348191'
duration_seconds: 513.1
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: POU1F1-Related Combined Pituitary Hormone Deficiency
  mondo_id: MONDO:0024464
  category: Mendelian
  causal_genes: POU1F1
  omim_id: OMIM:613038
  synonyms: CPHD1; POU1F1 combined pituitary hormone deficiencies, genetic form; combined
    pituitary hormone deficiencies, genetic form caused by mutation in POU1F1; pituitary
    hormone deficiency, combined or isolated, 1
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
  web_search_requests: 4
  num_turns: 28
  total_cost_usd: 1.9489530250000002
  session_id: 7d98ae19-b1c0-464e-a4a3-d858cb18b2bf
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 162
  retrieval_calls: 161
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 81
reference_validation:
  total_references: 72
  verified: 71
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.014
  quotes_checked: 14
  quotes_valid: 13
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:34270938
  relevance_assessed: 71
  on_topic: 59
  unresolved_references:
  - PMID:1509263
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 43
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 3
  not_configured_terms:
  - OMIM:613038
  - MGI:97588
  - RGD:3367
  service_unreachable: 42
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** POU1F1-Related Combined Pituitary Hormone Deficiency
- **MONDO ID:** MONDO:0024464 (if available)
- **Causal gene(s):** POU1F1
- **OMIM:** OMIM:613038
- **Synonyms:** CPHD1; POU1F1 combined pituitary hormone deficiencies, genetic form; combined pituitary hormone deficiencies, genetic form caused by mutation in POU1F1; pituitary hormone deficiency, combined or isolated, 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **POU1F1-Related Combined Pituitary Hormone Deficiency** covering all of the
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

Core papers are in hand. I'm doing one last round of lookups to fill gaps (maternal/fetal cases, guideline details, animal models, remaining term IDs), then I'll write the report.

# POU1F1-Related Combined Pituitary Hormone Deficiency (CPHD1): Research Report

**Scope and identity.** This report covers MONDO:0024464 (pituitary hormone deficiency, combined, 1), OMIM 613038. The causal gene is **POU1F1**, HGNC:9210 (POU1F1), formerly *PIT1*. It encodes the pituitary transcription factor PIT-1. It is distinct from the PROP1-related form, MONDO:0009878 (pituitary hormone deficiency, combined, 2).

**How to read the evidence**
- Most clinical papers were read as PubMed or Europe PMC abstracts. Full or partial text was read for PMID 34270938, 40141050 and 31316460.
- Quotes are short verbatim extracts. Check them against the source record before loading them as exact-match evidence.
- OMIM, Orphanet, NCBI Gene and the full texts of PMID 34815942, 28356564 and 37165954 could not be opened. OMIM-derived features come from the HPO annotation file.
- Evidence types are tagged [human], [model organism], [in vitro], [computational] or [guideline].

## Key points

- CPHD1 is a congenital deficiency of growth hormone (GH), prolactin (PRL) and thyroid-stimulating hormone (TSH). ACTH and gonadotropins are usually preserved.
- In the largest synthesis (114 patients, 58 studies), GH deficiency was universal. TSH was spared in 12.5% and prolactin in 4.4% (PMID 33742319).
- Inheritance is autosomal recessive or autosomal dominant. R271W is the recurrent hotspot.
- Since 2021, variants that shift splicing toward the repressive beta isoform have emerged as a distinct dominant mechanism (PMID 34270938, 33886498).
- Treatment is levothyroxine plus recombinant GH. Delay can cause irreversible neurological damage and extreme short stature (PMID 31316460).
- Apparent ACTH deficiency should be re-tested, because several patients have safely stopped hydrocortisone (PMID 15928241, 22010633, 35456463).

---

## 1. Disease information

**Overview.** PIT-1 specifies the somatotrope, lactotrope and thyrotrope lineages, so its loss removes three hormones together. UniProt describes GH, prolactin and TSH deficiency with preserved ACTH, LH and FSH ([P28069](https://rest.uniprot.org/uniprotkb/P28069.txt)).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0024464 (pituitary hormone deficiency, combined, 1) |
| Parent-level Mondo concept | MONDO:0013099 (combined pituitary hormone deficiencies, genetic form) |
| OMIM phenotype / gene | 613038 / 173110 |
| Orphanet | 95494, the genetic CPHD group (not gene-specific) |
| MeSH | C567803 (supplementary concept) |
| DOID / GARD / MedGen / UMLS | 0061019 / 0010601 / 414421 / C2751608 |
| ICD-10 / ICD-11 | No code retrieved |

Sources: [Mondo via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0024464), [HGNC](https://rest.genenames.org/fetch/symbol/POU1F1), UniProt.

**Synonyms (Mondo):** CPHD1; pituitary hormone deficiency, combined or isolated, 1; POU1F1 combined pituitary hormone deficiencies, genetic form; combined pituitary hormone deficiencies, genetic form caused by mutation in POU1F1.

**Source type.** The evidence is aggregated from case reports, family studies, gene-screening cohorts and one systematic review. It is not EHR-derived.

---

## 2. Etiology

**Cause.** The cause is germline pathogenic variation in *POU1F1*. The first human reports in 1992 described:
- a homozygous nonsense variant causing cretinism with combined TSH, GH and PRL deficiency (PMID 1302000) [human];
- a point mutation on one allele in a patient with CPHD (PMID 1509262) [human, in vitro];
- an alanine-to-proline change in two Dutch families (PMID 1509263) [human, in vitro].

**Genetic risk factors**
- Parental consanguinity is recurrent in recessive families (PMID 19498317, 21521297, 35456463, 12932747).
- A heterozygous parent with a dominant variant is a risk factor. One mother transmitted a dominant-negative variant to her son (PMID 23397938) [human].

**Possible modifiers**
- Two children with neonatal hypopituitarism and a thin stalk carried rare variants in both *SIX3* and *POU1F1* (PMID 35951005) [human].
- In mice, "Pou1f1 loss-of-function heterozygotes are unaffected", but *Six3*/*Pou1f1* double heterozygotes had a marked phenotype (PMID 35951005) [model organism]. This supports digenic modification but does not establish it in general.

**Environmental risk.** No environmental cause was found. One relevant exposure is under-treated maternal central hypothyroidism in pregnancy. It can worsen fetal thyroid hormone deficiency when the fetus is also affected (PMID 23397938).

**Protective factors.** No protective variants or exposures were found.

**Gene–environment interaction.** The only documented example is the maternal–fetal thyroxine interaction above: "Both mother and fetus were unable to synthesize sufficient thyroid hormone" (PMID 23397938).

---

## 3. Phenotypes

### 3.1 Core endocrine phenotypes

| Phenotype | HPO term | Frequency and course | Evidence |
|---|---|---|---|
| GH deficiency | HP:0034323 (Reduced circulating growth hormone concentration) | 100% of 114 reviewed patients; severe; median diagnosis 3 years in the Indian cohort | PMID 33742319 |
| Low IGF-1 | HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) | Below 15 ng/mL at diagnosis in the Vietnamese series | PMID 40141050 |
| Central hypothyroidism | HP:0011787 (Central hypothyroidism) | About 87.5% (spared in 12.5%); median diagnosis 6 months; may appear later | PMID 33742319 |
| Low prolactin | HP:0008202 (Reduced circulating prolactin concentration) | About 95.6% (spared in 4.4%) | PMID 33742319 |
| Anterior pituitary hypoplasia | HP:0010627 (Anterior pituitary hypoplasia) | 86.3% with biallelic and 63.6% with heterozygous variants (p = 0.03) | PMID 33742319 |

### 3.2 Growth, facial and neurological features

| Phenotype | HPO term | Frequency or detail | Evidence |
|---|---|---|---|
| Severe postnatal growth failure | HP:0008850 (Severe postnatal growth retardation) | Baseline height about −3.6 to −9.2 SDS in six patients; −9.3 SD in an untreated 17-year-old | PMID 40141050, 31316460 |
| Short stature | HP:0004322 (Short stature) | Near-universal without GH (inferred from universal GH deficiency) | PMID 33742319 |
| Failure to thrive | HP:0001508 (Failure to thrive) | Individual cases | PMID 31022740, 34815942 |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | Two siblings with a codon 230 variant; not typical | PMID 11924936 |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | 6/6 | PMID 40141050 |
| Midface hypoplasia | HP:0011800 (Midface retrusion) | 6/6 | PMID 40141050 |
| Prominent forehead | HP:0011220 (Prominent forehead) | 6/6 | PMID 40141050 |
| Depressed nasal bridge | HP:0005280 (Depressed nasal bridge) | 6/6 | PMID 40141050 |
| Deep-set eyes | HP:0000490 (Deeply set eye) | 6/6 | PMID 40141050 |
| Anteverted nostrils | HP:0000463 (Anteverted nares) | 6/6 | PMID 40141050 |
| Intellectual disability | HP:0001249 (Intellectual disability) | 3/6 in one series; linked to delayed thyroxine | PMID 40141050, 31316460 |
| Motor or developmental delay | HP:0001263 (Global developmental delay) | Case-level | PMID 34815942, 23397938 |
| Hypotonia | HP:0001252 (Hypotonia) | Severe in untreated disease | PMID 31316460 |
| Neonatal hypoglycemia | HP:0001998 (Neonatal hypoglycemia) | Variable: 0/6 in one series, but life-threatening episodes reported from infancy elsewhere | PMID 40141050, 21521297, 34815942 |
| Prolonged jaundice | HP:0006579 (Prolonged neonatal jaundice) | Reported; frequency unknown | HPO/OMIM annotation; PMID 40141050 |

Hearing loss was reported in one untreated patient (sensorineural) and in one child exposed to combined maternal–fetal hypothyroxinemia (PMID 31316460, 23397938). Whether it is a direct feature is unproven.

The [HPO annotation set](https://ontology.jax.org/api/network/annotation/OMIM:613038) also lists HP:0000158 (Macroglossia), HP:0002007 (Frontal bossing), HP:0000270 (Delayed cranial suture closure), HP:0011968 (Feeding difficulties), HP:0001609 (Hoarse voice) and HP:0200028 (Pretibial myxedema). These have no frequency or rest on a single patient.

### 3.3 Puberty and adrenarche

- **Absent or delayed adrenarche:** HP:0025453 (Delayed adrenarche). In eight patients, cortisol and ACTH were normal but median DHEA-S was −6.2 SD (PMID 16210857) [human].
- **Deficient pubic hair:** HP:0002225 (Sparse pubic hair) or HP:0002555 (Absent pubic hair). It affected all four postmenarcheal females in that study. It also affected all post-pubertal patients in the Indian cohort (PMID 16210857, 33742319).
- **Precocious puberty:** HP:0000826 (Precocious puberty). Reported in two sisters at age 7 (PMID 33742319), one Sudanese female (PMID 35456463) and a boy who needed a GnRH analogue. A second boy had early puberty (PMID 30460459).
- **Delayed but spontaneous puberty:** HP:0000823 (Delayed puberty). Seen in most of ten Sudanese patients (PMID 35456463).

### 3.4 Atypical presentations

- **Isolated GH deficiency.** p.Pro76Leu segregated as dominant isolated GH deficiency in a large family (PMID 26612202).
- **Evolving deficits.** The Vietnamese paper cites 13.5% presenting with isolated GH deficiency, with TSH deficiency developing 1–16 years later in others (PMID 40141050, secondary citation).
- **Prolactinoma** occurred unexpectedly in one beta-domain family (PMID 33886498).
- **Lipoedema** was reported in one P24L family. This is a single-family association (PMID 19609847).

### 3.5 Quality of life

No POU1F1-specific EQ-5D, SF-36 or PROMIS data were found. Impact must be inferred from height and cognitive outcomes. The untreated 17-year-old was non-verbal and could not walk before therapy. He later stood and walked but remained non-verbal (PMID 31316460).

---

## 4. Genetic and molecular information

**Gene.** *POU1F1* lies at 3p11.2 (Entrez 5449; UniProt P28069; MANE transcript NM_000306.4). The canonical protein has 291 amino acids, with a POU-specific domain (residues 124–198) and a homeodomain (214–273).

**Isoforms**
- Alpha is the main isoform (NM_000306, 291 aa). Beta (NM_001122757) contains an insertion in the transactivation domain.
- Beta is normally about 1–3% of human pituitary *POU1F1* transcripts (PMID 34270938).
- UniProt labels the 291-aa form "Isoform B" and the longer form "Isoform A". This is the reverse of the alpha/beta names in the disease literature, so curate by RefSeq accession.

### 4.1 Variant spectrum

Missense and nonsense variants made up 75% of the published spectrum. In the Western-Indian cohort they made up only 33%, where splice, intronic and frameshift variants predominated (PMID 33742319).

| Variant | Class and zygosity | Functional effect | Evidence |
|---|---|---|---|
| c.811C>T, p.Arg271Trp | Missense, heterozygous, often de novo | Dominant-negative in most studies; see the conflict below | PMID 1509262, 25119036, 40141050 |
| p.Glu230Lys | Missense | Reduced transactivation, near-normal DNA binding | PMID 15928241 |
| p.Ala158Pro | Missense, recessive | Binds DNA, poor GH/PRL activation; poor CBP/p300 binding | PMID 1509263, 16263824 |
| p.Phe135Cys | Missense, recessive | Binds DNA; reduced PRL, GH and Pit-1 activation | PMID 8768831, 11222742 |
| p.Arg143Gln | Missense | Cannot bind GH or PRL elements | PMID 1472057, 16263824 |
| p.Ser179Arg | Missense, homozygous | Markedly reduced DNA binding; loss of CBP functional interaction | PMID 16968807 |
| p.Trp193Arg | Missense, compound heterozygous | About 500-fold loss of binding and activation | PMID 11297581 |
| p.Arg265Trp | Missense, compound heterozygous | Severely reduced protein stability | PMID 22010633 |
| p.Pro76Leu | Missense, dominant | Altered binding at the GH locus; enhanced PITX1, LHX3a and ELK1 interaction | PMID 26612202 |
| p.Leu186Arg | Missense, homozygous | Likely pathogenic; novel in 2025 | PMID 40141050 |
| p.Gln4Ter; p.Arg172Ter; p.Glu250Ter | Nonsense, homozygous | Truncation | PMID 12932747, 10792348, 7670563 |
| c.502insT, p.Thr168IlefsX7 | Frameshift, homozygous | Removes the homeodomain; abolishes activation | PMID 21521297 |
| c.580_581insT, p.Thr194Ilefs*7 | Frameshift, homozygous | Truncation | PMID 31316460 |
| c.214+1G>T | Splice donor, heterozygous | In-frame exon 2 skipping; dominant-negative | PMID 21722153 |
| IVS2-3insA | Splice acceptor, homozygous | Exon 3 partial deletion or skipping | PMID 19498317 |
| c.744-5_749del | Splice-site deletion, homozygous | Found in all 10 tested affected Sudanese relatives | PMID 35456463 |
| c.143-69T>G (beta p.Ile51Ser) | Heterozygous | Forces beta-isoform expression | PMID 33886498 |
| c.148T>G, c.152T>G, c.155T>G, c.157T>G | Beta-isoform numbering, heterozygous | Shift splicing toward the beta repressor | PMID 34270938 |
| 4.96 kb deletion of exons 1–2 | Structural | Copy-number loss | PMID 28356564 |

**Curation warning.** The abstract of PMID 11924936 describes the codon 230 change as lysine to glutamate. UniProt and PMID 15928241 record glutamate to lysine (E230K). Use E230K.

### 4.2 Functional classes

- **Loss of function** through impaired DNA binding, transactivation, stability or splicing.
- **Dominant-negative** effects, reported for R271W, the exon 2 splice-donor variant and the beta-shifting variants.
- **Selective effects.** In a 2025 study of 15 mutants, K216E activated the TSHβ promoter like wild type but activated PRL poorly, and R271W showed the opposite pattern. Protein stability was reduced for P14L, P24L, F135C, K145X, F233S and E250X (PMID 41516000) [in vitro].

**Conflicting evidence on R271W.** One study reported, "We could not confirm the dominant negative effect of R271W on wild type Pit-1" (PMID 12773133) [in vitro]. Other work supports pathogenicity:
- monomer-only DNA binding (PMID 16263824);
- loss of β-catenin and SATB1 association (PMID 25119036);
- recurrent de novo occurrence in affected patients (PMID 40141050).

The weight of evidence favours pathogenicity. Healthy carriers have been reported, so penetrance may be incomplete.

### 4.3 Classification and population data

- **ClinVar.** A gene query returned 280 records. A "pathogenic, single gene" filter returned 33; the "likely pathogenic" part of that query failed, so 33 is an undercount for P/LP combined (queried December 2026). The 2025 Vietnamese paper counted at least 41 P/LP variants (PMID 40141050).
- **Example classifications.** p.Arg143Gln is Pathogenic (single submitter, 2025). p.Phe135Cys, p.Glu250Ter and p.Pro239Ser are Pathogenic without assertion criteria.
- **ClinGen.** No published gene–disease validity curation was found. The [ClinGen page](https://search.clinicalgenome.org/kb/genes/HGNC:9210) shows GenCC submissions of Definitive (2), Strong (4), Moderate (1) and Supportive (3).
- **gnomAD constraint.** pLI is 0 and LOEUF 0.93, per the ClinGen page. This suggests heterozygous loss of function is generally tolerated.
- **E230K (rs104893764).** gnomAD exome frequency is 9.6 × 10⁻⁶ (14 alleles, 13 of them non-Finnish European), via [Ensembl](https://rest.ensembl.org/variation/human/rs104893764?content-type=application/json&pops=1).
- **R271W (rs104893755).** No gnomAD entry was returned.
- **Beta-shifting missense variants** are reported absent from gnomAD (PMID 34270938).
- **Origin.** All reported variants are germline. No somatic form was found.

### 4.4 Epigenetic and chromosomal information

- Mouse *Pou1f1* is regulated by five upstream enhancers between two CTCF sites. Elements B, C and E are conserved across jawed vertebrates (PMID 38590853) [computational, model organism].
- One study reported that a Pit-1 mutation can impair retinoic acid induction of the *Pit-1* gene through its own enhancer (PMID 10077004).
- No disease-specific DNA methylation data and no recurrent chromosomal rearrangement were found.

---

## 5. Environmental information

No toxin, lifestyle, occupational or infectious cause was identified. Two points matter for differential diagnosis and care:
- **Anti-PIT-1 antibody syndrome** is an acquired, autoimmune phenocopy with GH, PRL and TSH deficiency (PMID 25962206). It is not CPHD1.
- **Post-meningitis** neurological impairment occurred in three Sudanese patients. The authors attributed brain abnormalities to separate causes (PMID 35456463).

---

## 6. Mechanism and pathophysiology

### 6.1 Ordered causal chain

1. A germline *POU1F1* variant **alters** PIT-1 amount, structure or isoform ratio (demonstrated).
   - **Branch A, loss of function:** impaired DNA binding, stability or coactivator recruitment **leads to** weak target activation.
   - **Branch B, dominant-negative:** a mutant such as R271W **interferes with** normal PIT-1 function (supported, but contested).
   - **Branch C, beta-isoform shift:** disrupted exonic splice silencing **causes** excess beta isoform, which **represses** alpha-driven transcription (demonstrated in vitro).
2. Reduced PIT-1 activity **results in** failed autoactivation of *POU1F1* itself. The mutants S179R and p.Thr168IlefsX7 both lost activity on the *POU1F1* promoter (demonstrated in vitro).
3. Failed PIT-1 maintenance **leads to** defective specification and expansion of somatotropes, lactotropes and thyrotropes (demonstrated in mice; inferred in humans).
4. Loss of PIT-1 also **causes** absent GHRH receptor expression, which **contributes to** pituitary hypoplasia (demonstrated in dw mice).
5. Lineage failure and direct promoter failure **result in** GH, PRL and TSH deficiency (demonstrated in humans).
6. The branches then diverge.
   - **GH deficiency leads to** low IGF-1, growth failure and a tendency to hypoglycemia.
   - **TSH deficiency leads to** low thyroid hormone. This **results in** delayed bone age, hypotonia and, if untreated early, neurodevelopmental injury.
   - **PRL deficiency** is mainly a laboratory finding in children. Impaired lactation is plausible but was not documented in the sources retrieved.
7. Partial-function variants **may lead to** late-onset TSH deficiency. In four patients with partial-activity mutations, it appeared after GH therapy began (PMID 41516000; the mechanism is inferred).

### 6.2 Supporting detail

**Transcriptional control**
- PIT-1 activates *GH1*, *PRL*, *TSHB* and *POU1F1*. For S179R, "The transactivation capacity of this mutant was markedly decreased on the GH1, PRL, TSHbeta, and POU1F1 genes" (PMID 16968807) [in vitro].
- "CBP/p300 recruitment and Pit-1 dimerization are necessary for Pit-1 target gene activation" (PMID 16263824) [in vitro].
- PIT-1-bound enhancers must attach to a matrin-3-rich nuclear network. R271W loses this association, and activation "can be rescued by artificial tethering of the mutant R271W Pit1 protein to the matrin-3 network" (PMID 25119036) [in vitro].

**Splicing**
- A saturation screen tested 1,070 single-nucleotide variants and "identified 96 splice-disruptive variants, including 14 synonymous variants" (PMID 34270938) [in vitro].
- "the POU1F1 alpha isoform activates its own expression, but the beta isoform does not" (PMID 34270938).
- In an affected family, lymphocyte beta-isoform mRNA was higher than in a control (PMID 33886498) [human].

**Cell survival**
- Dominant-negative mutants reduced somatolactotrope viability "by decreasing the growth rate and inducing apoptosis via a caspase-independent pathway" (PMID 16901973) [in vitro]. A later study found the same pattern (PMID 25822178) [in vitro].
- Clinically, one report stated that "Pituitary atrophy appears to be an age-dependent phenomenon in this condition" (PMID 9627600) [human].

**Hypoplasia is not obligatory.** A158P caused hormone deficiency without pituitary hypoplasia. This suggests some variants spare proliferation programs (PMID 1509263).

**Protein handling.** The c.605delC truncated protein was rescued by blocking the lysosomal pathway (PMID 31022740) [in vitro].

**Immune involvement and tissue injury.** No inflammatory, fibrotic or ischemic mechanism was identified.

**Molecular profiling**
- RNA-seq in c.143-83A>G mice showed fewer somatotrophs (PMID 36427334) [model organism].
- Metabolomics in K216E mice showed disrupted purine metabolism, amino acid metabolism and protein synthesis. Some changes were modified by GH, and some were sex-specific (PMID 40370773) [model organism].
- Single-cell RNA-seq of normal mouse pituitary found a *Pou1f1*-expressing multi-hormone population (PMID 32193873). In neonatal mouse pituitary, some *Nr5a1*-lineage progenitors gave rise to thyrotropes (PMID 37183548).
- Musashi represses a *Pou1f1* translation reporter through its 3′ UTR (PMID 33373440) [model organism, in vitro].
- No human patient pituitary transcriptomic, proteomic, lipidomic or spatial dataset was found.

### 6.3 Suggested GO terms

- GO:0060126 (somatotropin secreting cell differentiation)
- GO:0060127 (prolactin secreting cell differentiation)
- GO:0060129 (thyroid-stimulating hormone-secreting cell differentiation)
- GO:0021984 (adenohypophysis development)
- GO:0045944 (positive regulation of transcription by RNA polymerase II)
- GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
- GO:0000381 (regulation of alternative mRNA splicing, via spliceosome), for the beta-shift branch

---

## 7. Anatomical structures affected

| Level | Structure | Term |
|---|---|---|
| Primary organ | Pituitary | UBERON:0000007 (pituitary gland) |
| Primary site | Anterior lobe | UBERON:0002196 (adenohypophysis) |
| Usually spared | Stalk | UBERON:0002434 (pituitary stalk) |
| Secondary organ | Thyroid (understimulated) | UBERON:0002046 (thyroid gland) |
| Affected cells | Somatotropes | CL:0000295 (somatotropin secreting cell) |
| Affected cells | Lactotropes | CL:0000439 (prolactin secreting cell) |
| Affected cells | Thyrotropes | CL:0000476 (thyrotroph) |
| Spared cells | Corticotropes | CL:0002309 (corticotroph) |
| Spared cells | Gonadotropes | CL:0000437 (gonadtroph); the ontology label is spelled this way |
| Subcellular | Nucleus | GO:0005634 (nucleus) |

- **MRI pattern.** The stalk and posterior pituitary are typically normal. In the Vietnamese series all six had anterior hypoplasia with a normal stalk and posterior lobe (PMID 40141050).
- **Exceptions.** An abnormal stalk was seen in one compound heterozygote (PMID 34815942). Stalk interruption occurred in one beta-variant family (PMID 34270938).
- **Secondary involvement.** Skeleton and brain are affected through GH and thyroid hormone deficiency.
- **Lateralization.** Not applicable, as the pituitary is a midline organ.

---

## 8. Temporal development

- **Onset.** The defect is congenital. TSH deficiency was diagnosed first (median 6 months) and GH deficiency later (median 3 years) (PMID 33742319).
- **Evolution.** Deficits can accrue. "Children with Pit 1 mutations and delayed onset of hypothyroidism may be initially diagnosed as isolated GH deficiency" (PMID 9588494).
- **Course.** Chronic and lifelong. No spontaneous remission was found.
- **Staging.** No formal staging system exists.
- **Critical windows**
  - Fetal life and early infancy, for thyroid hormone-dependent brain development.
  - Childhood before growth plate closure, for GH.
  - GH initiation, when thyroid function should be rechecked.

---

## 9. Inheritance and population

**Epidemiology**
- No POU1F1-specific prevalence or incidence was found.
- For context, pituitary hormone deficiency overall occurs in about 1 in 4,000 live births (PMID 34270938). Congenital hypopituitarism is cited at 1:4,000–10,000 (PMID 39417960).

| Cohort | POU1F1 yield | Source |
|---|---|---|
| International referral cohort | 15 of 139 screened | PMID 37165954 |
| CPHD or isolated GH deficiency | 10 of 129 (7.8%) | PMID 15928241 |
| Dutch CPHD with typical POU1F1 phenotype | 1 of 12 (8.3%) | PMID 20389107 |
| GENHYPOPIT isolated GH deficiency | 9% of the P/LP variants found (23 of 205 patients solved) | PMID 42054264 |

Across five CPHD genes, worldwide mutation frequency was 12.4%: 11.2% in sporadic and 63% in familial cases. *PROP1* was the most frequently mutated (PMID 26147833).

**Inheritance.** HP:0000007 (Autosomal recessive inheritance) and HP:0000006 (Autosomal dominant inheritance). De novo dominant cases occur (PMID 12904605, 40141050).

**Penetrance**
- P76L is described as completely penetrant for isolated GH deficiency (PMID 34270938).
- c.148T>G was inherited from an apparently unaffected parent, so penetrance may be incomplete (PMID 34270938).
- The mother of the Japanese twins carried the splice variant and was undiagnosed (PMID 21722153).

**Expressivity.** Variable, even within families (PMID 12932747, 11924936). Heterozygous patients had higher peak GH than biallelic patients (1.1 vs 0.2 ng/mL, p = 0.008; PMID 33742319).

**Carrier phenotype.** Heterozygous relatives of one recessive proband had low prolactin without clinical disease (PMID 19498317).

**Recurrent variants and populations**
- E230K "appears to be common in Maltese patients" (PMID 15928241). A founder effect is plausible, but no haplotype evidence was retrieved.
- c.744-5_749del recurred in four consanguineous Sudanese families (PMID 35456463).
- R271W is cited in about 30% of patients (PMID 40141050, secondary citation).

**Not found:** human carrier frequency, sex ratio, genetic anticipation or germline mosaicism data for *POU1F1*. As an autosomal condition, no sex bias is expected.

---

## 10. Diagnostics

**Laboratory tests**
- Free T4 with TSH. TSH may be low, or inappropriately normal for a low free T4.
- IGF-1 and GH stimulation testing. Peak GH was at or below 0.3 ng/mL in the Vietnamese series (PMID 40141050).
- Prolactin. A low value is a useful clue, particularly when pituitary anatomy looks normal (PMID 9627600).
- Morning cortisol and ACTH. These are usually normal.

**Imaging.** NCIT:C16809 (Magnetic Resonance Imaging) of the pituitary typically shows anterior hypoplasia with a normal stalk and posterior lobe. A normal MRI does not exclude the diagnosis. Normal anatomy was seen in 24 of 121 patients in a large cohort, mostly those with *GH1*, *GHRHR*, *POU1F1* or *SOX2* variants (PMID 37165954).

**Genetic testing.** NCIT:C15709 (Genetic Testing)
1. **Panel or exome first.** *POU1F1* is Green on the Genomics England pituitary hormone deficiency and congenital hypothyroidism [panels](https://panelapp.genomicsengland.co.uk/api/v1/genes/POU1F1/).
2. **Copy-number analysis.** The exon 1–2 deletion shows that sequencing alone can miss cases. The authors support MLPA (PMID 28356564).
3. **Review of intron 1 and exon 2, including synonymous variants.** Pathogenic changes there may be filtered out when only NM_000306 is annotated. Annotate against NM_001122757 as well (PMID 34270938, 33886498).
4. **Genome sequencing** is reasonable after a negative exome because it covers deep intronic and structural variants. This is an inference; no POU1F1-specific yield data were found.
5. **RNA studies** can support splice variants. Patient lymphocyte mRNA was informative (PMID 19498317, 33886498).

Single-gene testing suits known familial variants. No role was found for mitochondrial, repeat-expansion or liquid biopsy testing. Karyotype and FISH are not first-line.

**Formal criteria.** No POU1F1-specific diagnostic criteria were found.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| *PROP1* CPHD (CPHD2) | Most common genetic CPHD; ACTH axis impairment is documented (PMID 10634415, title-level evidence) |
| *HESX1*, *LHX3*, *LHX4*, *GLI2*, *OTX2*, *SOX3* disorders | MRI abnormalities were present in all patients with these variants (PMID 37165954) |
| *GH1* / *GHRHR* isolated GH deficiency | GH only; follow for later TSH deficiency before excluding *POU1F1* |
| Ectopic posterior pituitary | *POU1F1* unlikely; HP:0011755 (Ectopic posterior pituitary). No pituitary transcription factor mutations were found in 14 such patients, though *PIT1* itself was not sequenced in them (PMID 18157385) |
| Anti-PIT-1 antibody syndrome | Acquired and autoimmune (PMID 25962206) |
| Primary congenital hypothyroidism | TSH is elevated |

**Newborn screening.** TSH-based screening misses central hypothyroidism. One child was recognised clinically at 6 weeks despite such a screen (PMID 9485179). Another was detected through low TSH on neonatal screening (PMID 12904605).

---

## 11. Outcome and prognosis

**Survival.** No POU1F1-specific survival or life-expectancy data were found. Two meta-analyses of adult hypopituitarism from all causes give context, but they are dominated by acquired disease and should not be applied directly:
- standardised mortality ratio 1.99 (95% CI 1.21–2.76); 1.15 with GH replacement and 2.40 without (PMID 25658016);
- standardised mortality ratio 1.55 (95% CI 1.14–2.11) (PMID 27817141).

**Growth**
- First-year gain was 11–24 cm on levothyroxine plus GH, and two of six patients reached normal height after three years (PMID 40141050).
- One child reached the 70th height percentile with normal intelligence after thyroxine and GH (PMID 9485179).
- GH started late still added about 42 cm, but final height was only 124 cm (PMID 31316460).

**Cognition.** Outcome tracks early thyroid hormone replacement. Untreated disease led to severe impairment (PMID 31316460).

**Complications.** Hypoglycemia, extreme short stature and intellectual disability. HP:0002650 (Scoliosis) occurred in one patient on GH; it resolved after a one-year pause and did not recur (PMID 40141050).

**Prognostic factors.** Favourable factors are early diagnosis, treatment adherence and early GH. Heterozygous genotype is associated with milder disease (PMID 33742319). No validated prognostic biomarker was found.

---

## 12. Treatment

NCIT:C15599 (Hormone Replacement Therapy) is the standard of care. No curative therapy was found.

| Treatment | NCIT / CHEBI term | Role |
|---|---|---|
| Levothyroxine | NCIT:C62080 (Levothyroxine); CHEBI:18332 (L-thyroxine) | Replaces thyroid hormone; urgent in infancy |
| Recombinant human GH | NCIT:C837 (Somatropin) | Restores growth and helps correct GH-related hypoglycemia |
| Hydrocortisone | NCIT:C555 (Therapeutic Hydrocortisone); CHEBI:17650 (cortisol) | Only for proven or suspected ACTH deficiency |
| GnRH analogue | No term looked up | Selected patients with precocious or early puberty (PMID 30460459) |

**Guideline points.** The 2016 Endocrine Society guideline covers **adults only** (PMID 27736313; [recommendations](https://www.endocrine.org/clinical-practice-guidelines/hormone-replacement-in-hypopituitarism)) [guideline]:
- Aim for free T4 in the mid to upper half of the reference range. The average adult dose is 1.6 μg/kg/day.
- "We recommend against using serum TSH levels to adjust thyroid replacement dosing in patients with CH."
- "We suggest evaluating patients with CH for AI before starting L-T4 therapy."
- Monitor for new central hypothyroidism after starting GH, and expect possible levothyroxine dose increases.
- Test the adrenal axis before and after GH initiation.

The 2018 European Thyroid Association guideline (PMID 30374425) agreed "on the need to recognize and treat overt CeH at all ages". Pediatric GH guidance is in PMID 27884013. Their detailed pediatric dosing text could not be retrieved, so no pediatric doses are recommended here. For reference only, the Vietnamese series used about 25 μg/kg/day of GH initially (PMID 40141050).

**Suggested pathway** (synthesised from the sources above)
1. Test free T4, TSH, cortisol, glucose, IGF-1 and prolactin.
2. Exclude or cover adrenal insufficiency.
3. Start levothyroxine promptly.
4. Start GH once deficiency is confirmed.
5. Recheck free T4 and cortisol after starting GH.
6. Monitor growth, spine, puberty and pubic hair development.

**Genotype-guided care.** This is the main precision-medicine application.
- Confirming *POU1F1* can prompt reassessment of presumed ACTH deficiency. Three patients in one study had unnecessary cortisol replacement stopped (PMID 15928241). Similar decisions were made in PMID 22010633 and 35456463.
- Caution: cortisol deficiency developed in one beta-variant family (PMID 34270938). Genotype should not replace adrenal testing.

**Advanced and experimental therapy**
- No gene, RNA, targeted or immune therapy trial for CPHD1 was found.
- A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=POU1F1&fields=NCTId,BriefTitle,OverallStatus) search for POU1F1 returned one study: NCT01088412, an observational somatropin study (completed).
- Human stem cell-derived hypothalamus–pituitary organoids secrete ACTH and have been tested by transplantation in hypopituitary mice (PMID 36743928). This is preclinical and not POU1F1-specific.

**Pharmacogenomics and surgery.** No POU1F1-specific pharmacogenomic guidance was found. Surgery has no role in the core disease.

---

## 13. Prevention

- **Primary prevention.** The variant cannot be prevented. NCIT:C15240 (Genetic Counseling) covers a 25% recurrence risk for recessive and up to 50% for dominant variants, by standard Mendelian expectation. Prenatal or preimplantation testing is feasible in principle when the familial variant is known. No POU1F1-specific outcome data were found.
- **Secondary prevention**
  - Newborn screening that includes T4 can detect central hypothyroidism that TSH-only screening misses.
  - Cascade testing helps relatives, because deficits may be mild or evolve.
- **Tertiary prevention**
  - Early, sustained levothyroxine and GH.
  - Hypoglycemia vigilance.
  - Surveillance for new deficits: "children with any isolated and/or combined PHD need to be closely followed" (PMID 12932747).
- **Pregnancy.** Affected women need free T4-guided levothyroxine. In one case the dose was reduced because of a low TSH, and the affected child later had hearing loss and motor and speech delay (PMID 23397938).
- **Not applicable:** immunization, vector control, and lifestyle or environmental interventions as disease prevention.

---

## 14. Other species and natural disease

**Dog, NCBITaxon:9615 (Canis lupus familiaris)**
- Karelian Bear Dogs have a recessive dwarfism with abnormal coat associated with *POU1F1* c.605-3C>A. Carrier frequency was 8% in the breed. Low-frequency carriers were otherwise found only in Lapponian Herders, after screening about 8,000 dogs from 207 breeds (PMID 33550451).
- German Shepherd pituitary dwarfism is **not** caused by *POU1F1*; the gene was excluded as a candidate (PMID 10602989).
- An OMIA symbol search for *POU1F1* in dogs returned no record. No VBO identifiers were looked up.

**Mouse, NCBITaxon:10090 (Mus musculus).** Spontaneous Snell (dw) and Jackson (dwJ) dwarf alleles disrupt *Pou1f1* (MGI:97588, NCBI Gene 18736).

**Rat.** The ortholog is RGD:3367. The rdw dwarf rat showed no difference in Pit-1 mRNA from controls and is probably not a genetic equivalent (PMID 8228739).

**Conservation.** PIT-1 function in the same three lineages is conserved from zebrafish to human (PMID 14988429, 1977085).

**Transmission.** Not infectious, so there is no zoonotic potential.

---

## 15. Model organisms

| Model | Genotype | Recapitulation | Limits |
|---|---|---|---|
| Snell and Jackson dwarf mice | Spontaneous *Pou1f1* loss | GH, PRL and TSH loss with hypoplasia (PMID 1977085) | Recessive only; sterile and long-lived |
| K216E knock-in mouse | Human missense variant | GH deficiency, altered body composition, GH-responsive metabolites (PMID 40370773) | Focused on GH deficiency |
| P76L knock-in mouse | Human dominant variant | Homozygotes are dwarf, with loss of protein despite normal mRNA | Heterozygotes are normal, unlike dominant human disease (PMID 26612202) |
| c.143-83A>G mouse | Intronic branch-site variant | Homozygotes weigh 35% of wild type at 12 weeks; hypoplasia, low IGF-1 and thyroxine; more beta isoform (PMID 36427334) | Studied in the homozygous state |
| *Six3*/*Pou1f1* double heterozygote | Digenic | Marked pituitary dysmorphology (PMID 35951005) | Models modification, not classic CPHD1 |
| Zebrafish *pit1* null, NCBITaxon:7955 (Danio rerio) | ENU-induced | Lacks the three cell types; severe dwarfism | Most die as larvae, and "the adenohypophysis is of normal size" (PMID 14988429) |
| GH3, GH4C1, COS-7, HeLa, HEK293T cells | Transfected or transduced | Promoter, splicing and survival assays | No developmental context |

**Key species difference.** Snell dwarf mice show a more than 40% increase in lifespan (PMID 11371619). This should not be extrapolated to human patients.

**Applications.** Lineage specification, splicing mechanisms, GH biomarker discovery and aging biology.

**Resources.** MGI lists 12 *Pou1f1* alleles and 51 phenotypes ([MGI:97588](https://www.informatics.jax.org/marker/MGI:97588)). Other entry points are the Alliance of Genome Resources and RGD.

---

## 16. Expert interpretation and evidence gaps

**What is well established**
- *POU1F1* causes CPHD1 by both recessive and dominant mechanisms.
- The GH, PRL and TSH triad with preserved ACTH is the core pattern.
- Early hormone replacement improves growth and probably cognition.

**What remains uncertain**
- Whether R271W is truly dominant-negative in all contexts, and its penetrance.
- How often beta-shifting and synonymous splice variants are missed in routine testing.
- The mechanism of precocious puberty. The authors note the genotype link "has not as yet been firmly established in humans" (PMID 30460459).
- The basis of absent adrenarche.
- True prevalence, mortality, quality of life and adult outcomes, for which no disease-specific data were found.

**Knowledge base cautions**
- Current HPO frequencies such as 1/1 and 2/2 come from only two papers. The 114-patient review is a better source for hormone and MRI frequencies.
- GARD describes CPHD1 as "urogenital". This conflicts with all other sources and should not be propagated.

---

## References

**Human clinical and genetic**
- Jadhav 2021, systematic review: [33742319](https://pubmed.ncbi.nlm.nih.gov/33742319/)
- Gergics 2021, splicing screen: [34270938](https://pubmed.ncbi.nlm.nih.gov/34270938/), [PMC8387473](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387473)
- Suzuki 2021: [33886498](https://pubmed.ncbi.nlm.nih.gov/33886498/)
- Nguyen 2025: [40141050](https://www.mdpi.com/1422-0067/26/6/2406)
- Kawauchi 2025: [41516000](https://pubmed.ncbi.nlm.nih.gov/41516000/)
- GENHYPOPIT cohort 2026: [42054264](https://pubmed.ncbi.nlm.nih.gov/42054264/)
- Large congenital hypopituitarism cohort 2023: [37165954](https://pubmed.ncbi.nlm.nih.gov/37165954/)
- Finn & Dattani 2024: [39417960](https://pubmed.ncbi.nlm.nih.gov/39417960/)
- Sudanese pedigrees 2022: [35456463](https://pubmed.ncbi.nlm.nih.gov/35456463/)
- Bando 2023: [35951005](https://pubmed.ncbi.nlm.nih.gov/35951005/)
- Chen 2021: [34815942](https://pubmed.ncbi.nlm.nih.gov/34815942/)
- Majdoub 2019: [31316460](https://www.frontiersin.org/articles/10.3389/fendo.2019.00381/full)
- Birla 2019: [31022740](https://pubmed.ncbi.nlm.nih.gov/31022740/)
- Precocious puberty 2018: [30460459](https://pubmed.ncbi.nlm.nih.gov/30460459/)
- Bertko 2017: [28356564](https://pubmed.ncbi.nlm.nih.gov/28356564/)
- Sobrier 2016: [26612202](https://pubmed.ncbi.nlm.nih.gov/26612202/)
- De Rienzo 2015: [26147833](https://pubmed.ncbi.nlm.nih.gov/26147833/)
- Anti-PIT-1 syndrome 2015: [25962206](https://pubmed.ncbi.nlm.nih.gov/25962206/)
- Vertical transmission 2013: [23397938](https://pubmed.ncbi.nlm.nih.gov/23397938/)
- 2010–2012: [22010633](https://pubmed.ncbi.nlm.nih.gov/22010633/), [21722153](https://pubmed.ncbi.nlm.nih.gov/21722153/), [21521297](https://pubmed.ncbi.nlm.nih.gov/21521297/), [20389107](https://pubmed.ncbi.nlm.nih.gov/20389107/), [19609847](https://pubmed.ncbi.nlm.nih.gov/19609847/)
- 2005–2009: [19498317](https://pubmed.ncbi.nlm.nih.gov/19498317/), [18157385](https://pubmed.ncbi.nlm.nih.gov/18157385/), [16968807](https://pubmed.ncbi.nlm.nih.gov/16968807/), [16210857](https://pubmed.ncbi.nlm.nih.gov/16210857/), [15928241](https://pubmed.ncbi.nlm.nih.gov/15928241/)
- 2000–2003: [12932747](https://pubmed.ncbi.nlm.nih.gov/12932747/), [12904605](https://pubmed.ncbi.nlm.nih.gov/12904605/), [11924936](https://pubmed.ncbi.nlm.nih.gov/11924936/), [11297581](https://pubmed.ncbi.nlm.nih.gov/11297581/), [10792348](https://pubmed.ncbi.nlm.nih.gov/10792348/), [10634415](https://pubmed.ncbi.nlm.nih.gov/10634415/)
- 1992–1998: [9627600](https://pubmed.ncbi.nlm.nih.gov/9627600/), [9588494](https://pubmed.ncbi.nlm.nih.gov/9588494/), [9485179](https://pubmed.ncbi.nlm.nih.gov/9485179/), [8768831](https://pubmed.ncbi.nlm.nih.gov/8768831/), [7670563](https://pubmed.ncbi.nlm.nih.gov/7670563/), [1509262](https://pubmed.ncbi.nlm.nih.gov/1509262/), [1509263](https://pubmed.ncbi.nlm.nih.gov/1509263/), [1472057](https://pubmed.ncbi.nlm.nih.gov/1472057/), [1302000](https://pubmed.ncbi.nlm.nih.gov/1302000/)

**In vitro mechanism**
- [25822178](https://pubmed.ncbi.nlm.nih.gov/25822178/), [25119036](https://pubmed.ncbi.nlm.nih.gov/25119036/), [16901973](https://pubmed.ncbi.nlm.nih.gov/16901973/), [16263824](https://pubmed.ncbi.nlm.nih.gov/16263824/), [12773133](https://pubmed.ncbi.nlm.nih.gov/12773133/), [11222742](https://pubmed.ncbi.nlm.nih.gov/11222742/), [10077004](https://pubmed.ncbi.nlm.nih.gov/10077004/)

**Model organism, comparative and organoid**
- [40370773](https://pubmed.ncbi.nlm.nih.gov/40370773/), [38590853](https://pubmed.ncbi.nlm.nih.gov/38590853/), [37183548](https://pubmed.ncbi.nlm.nih.gov/37183548/), [36743928](https://pubmed.ncbi.nlm.nih.gov/36743928/), [36427334](https://pubmed.ncbi.nlm.nih.gov/36427334/), [33550451](https://pubmed.ncbi.nlm.nih.gov/33550451/), [33373440](https://pubmed.ncbi.nlm.nih.gov/33373440/), [32193873](https://pubmed.ncbi.nlm.nih.gov/32193873/), [14988429](https://pubmed.ncbi.nlm.nih.gov/14988429/), [11371619](https://pubmed.ncbi.nlm.nih.gov/11371619/), [10602989](https://pubmed.ncbi.nlm.nih.gov/10602989/), [8228739](https://pubmed.ncbi.nlm.nih.gov/8228739/), [1977085](https://pubmed.ncbi.nlm.nih.gov/1977085/)
- The GHRH receptor finding in step 4 of the causal chain is from [1334535](https://pubmed.ncbi.nlm.nih.gov/1334535/)

**Guidelines and outcome meta-analyses**
- [30374425](https://pubmed.ncbi.nlm.nih.gov/30374425/), [27884013](https://pubmed.ncbi.nlm.nih.gov/27884013/), [27817141](https://pubmed.ncbi.nlm.nih.gov/27817141/), [27736313](https://pubmed.ncbi.nlm.nih.gov/27736313/), [25658016](https://pubmed.ncbi.nlm.nih.gov/25658016/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 72 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 71 |
| On topic | 59 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:1509263` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34270938` *(abstract only)*: "the POU1F1 alpha isoform activates its own expression, but the beta isoform does not"
  - closest text in source: "These variants retain repressor activity, but they shift splicing to favor the expression of the beta isoform, resulting in dominant-negative loss of function"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 43 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613038` (2 mentions)
- `MGI:97588` (4 mentions)
- `RGD:3367` (1 mention)

### Terms the ontology service could not be reached for

42 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001263` (1 mention)
- `HP:0006579` (1 mention)
- `HP:0002007` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0001609` (1 mention)
- `HP:0025453` (1 mention)
- `HP:0002225` (1 mention)
- `HP:0002555` (1 mention)
- `HP:0000826` (1 mention)
- `HP:0000823` (1 mention)
- `GO:0060126` (1 mention)
- `GO:0060127` (1 mention)
- `GO:0060129` (1 mention)
- `GO:0021984` (1 mention)
- `GO:0045944` (1 mention)
- `GO:0000981` (1 mention)
- `GO:0000381` (1 mention)
- `UBERON:0000007` (1 mention)
- `UBERON:0002196` (1 mention)
- `UBERON:0002434` (1 mention)
- `UBERON:0002046` (1 mention)
- `CL:0000295` (1 mention)
- `CL:0000439` (1 mention)
- `CL:0000476` (1 mention)
- `CL:0002309` (1 mention)
- `CL:0000437` (1 mention)
- `GO:0005634` (1 mention)
- `HP:0000007` (1 mention)
- `HP:0000006` (1 mention)
- `NCIT:C16809` (1 mention)
- `NCIT:C15709` (1 mention)
- `HP:0002650` (1 mention)
- `NCIT:C15599` (1 mention)
- `NCIT:C62080` (1 mention)
- `CHEBI:18332` (1 mention)
- `NCIT:C837` (1 mention)
- `NCIT:C555` (1 mention)
- `CHEBI:17650` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9615` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000490` (1 mention)
- `HP:0000463` (1 mention)
- `HP:0001252` (1 mention)
- `HP:0001998` (1 mention)
- `HP:0000270` (1 mention)
- `HP:0200028` (1 mention)

25 of 71 terms resolved to a current term; the rest could not be looked up either way.