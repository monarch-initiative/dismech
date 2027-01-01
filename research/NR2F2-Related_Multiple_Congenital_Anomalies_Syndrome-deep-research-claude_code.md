---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:04.023992'
end_time: '2026-12-22T04:27:20.805684'
duration_seconds: 496.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NR2F2-Related Multiple Congenital Anomalies Syndrome
  mondo_id: MONDO:0800458
  category: Mendelian
  causal_genes: NR2F2
  omim_id: not recorded
  synonyms: ARP1-related multiple congenital anomalies/dysmorphic syndrome; COUPTFII-related
    multiple congenital anomalies/dysmorphic syndrome; TCOUP2-related multiple congenital
    anomalies/dysmorphic syndrome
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
  web_search_requests: 3
  num_turns: 21
  total_cost_usd: 1.6332519400000005
  session_id: 99b26eca-fa08-4ef4-a577-a593091848b0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 216
  retrieval_calls: 213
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
citation_count: 30
reference_validation:
  total_references: 39
  verified: 39
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 6
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:24702954
  - PMID:37500725
  relevance_assessed: 39
  on_topic: 23
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 117
  verified: 112
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 91
  labels_matching: 91
  not_configured: 4
  not_configured_terms:
  - GARD:0026561
  - ORPHA:99067
  - ORPHA:99068
  - MGI:1352452
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NR2F2-Related Multiple Congenital Anomalies Syndrome
- **MONDO ID:** MONDO:0800458 (if available)
- **Causal gene(s):** NR2F2
- **OMIM:** not recorded
- **Synonyms:** ARP1-related multiple congenital anomalies/dysmorphic syndrome; COUPTFII-related multiple congenital anomalies/dysmorphic syndrome; TCOUP2-related multiple congenital anomalies/dysmorphic syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NR2F2-Related Multiple Congenital Anomalies Syndrome** covering all of the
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

The main sources on NR2F2 patients, variants and animal models are in hand. I'm running one last retrieval on endocardial, kidney, spleen, eye and neural-crest mechanisms, then I'll write the report.

# NR2F2-Related Multiple Congenital Anomalies Syndrome: Disease Characteristics Report

**Scope.** This report covers MONDO:0800458 (NR2F2 related multiple congenital anomalies/dysmorphic syndrome). The causal gene is **NR2F2**, HGNC:7976 (NR2F2), at 15q26.2, which encodes the nuclear receptor COUP-TFII. Two narrower OMIM entries share the gene: congenital heart defects, multiple types, 4 (OMIM 615779) and 46,XX sex reversal 5 (OMIM 618901). ClinGen treats them as separate entities. I use their data as supporting evidence and say so where I do.

**How sources were read**
- **Main text read:** the 17-person cohort of Ganapathi et al. 2023 (PMID 37500725), without its supplementary tables, and part of Al Turki et al. 2014 (PMID 24702954).
- **Abstract only:** most other papers.
- **Not retrievable:** OMIM pages, the NCBI Gene record, gnomAD gene page and the full text of Bashamboo et al. 2018.
- **Sparse sections:** epidemiology, long-term prognosis and treatment outcomes, because I found almost no published data.

## Key findings

- **Cause:** heterozygous, mostly de novo, NR2F2 variants. ClinGen rates the gene–disease relationship Definitive with autosomal dominant inheritance ([GenCC record](https://thegencc.org/submissions/GENCC_000102-HGNC_7976-MONDO_0800458-HP_0000006-GENCC_100001), evaluated 2023-08-01).
- **Rarity:** "Currently, less than 40 individuals with heterozygous pathogenic variants in NR2F2 have been reported" (PMID 37500725, 2023).
- **Core picture in the largest cohort (n=17):** congenital heart disease 100%, developmental delay/intellectual disability 100% of those assessed (14/14), dysmorphic features 94%, feeding difficulty 82%, hypotonia 59% (PMID 37500725).
- **Most serious feature:** congenital diaphragmatic hernia, in 2/17. Both infants died within days of birth (PMID 37500725).
- **Treatment:** supportive and surgical only. ClinicalTrials.gov returned no studies for "[NR2F2](https://clinicaltrials.gov/api/v2/studies?query.term=NR2F2&pageSize=20)" or "COUP-TFII".

---

## 1. Disease Information

**Overview.** This is a congenital malformation and neurodevelopmental disorder with highly variable expression. The abstract of the main cohort lists growth restriction, heart disease, diaphragmatic hernia, genital anomalies, differences of sex development (DSD), developmental delay, hypotonia, feeding difficulty, renal failure, hearing loss, strabismus, asplenia and vascular malformations (PMID 37500725).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0800458 (NR2F2 related multiple congenital anomalies/dysmorphic syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0800458) |
| GARD | GARD:0026561 | Same record |
| OMIM (this entity) | No cross-reference in Mondo | Same record |
| OMIM (gene) | 107773 | [HGNC](https://rest.genenames.org/fetch/symbol/NR2F2) |
| Related OMIM phenotypes | 615779 and 618901 | [UniProt P24468](https://rest.uniprot.org/uniprotkb/P24468.txt) |
| Related Mondo terms | MONDO:0014344 (congenital heart defects, multiple types, 4); MONDO:0030049 (46,xx sex reversal 5) | OLS |
| Orphanet | No entry for this syndrome. NR2F2 is listed as a major susceptibility factor for ORPHA:99067 and ORPHA:99068 (complete atrioventricular septal defect subtypes) | [Orphadata](https://api.orphadata.com/rd-associated-genes/genes/symbols/NR2F2) |
| ICD-10/ICD-11, MeSH | None retrieved | — |

**Caution for curators.** The Mondo text definition describes only a heart disease present at birth. It does not reflect the multisystem syndrome in its label.

**Synonyms (Mondo exact synonyms).** ARP1-, COUPTFII- and TCOUP2-related multiple congenital anomalies/dysmorphic syndrome.

**Evidence base.** Aggregated from case reports, small series and gene-discovery cohorts, not from electronic health records or a registry.

---

## 2. Etiology

**Causal factor.** Germline heterozygous sequence variants in NR2F2, or deletions containing it (PMID 37500725).

**Genetic risk factors**
- Rare missense variants were enriched in atrioventricular septal defect (AVSD) cases versus 5,194 controls (p = 7.7 × 10⁻⁷; PMID 24702954).
- Truncating variants in 46,XX children were associated with syndromic DSD (p = 2.44 × 10⁻⁸; PMID 29478779).
- Promoter variants have been proposed for isolated heart disease. One, g.96330128C>T, "abrogated ETS1 binding" (PMID 43064345, 2026). This is not evidence for the multisystem syndrome.

**Modifiers.** None is established. The cohort authors note that other genetic and environmental modifiers may affect expression (PMID 37500725).

**Environmental risk factors, protective factors and gene–environment interactions.** I found no human data. Two experimental links are biologically suggestive only:
- Retinoic acid activates COUP-TFII in vitro, at high concentrations ([UniProt P24468](https://rest.uniprot.org/uniprotkb/P24468.txt)).
- In the rat nitrofen model of diaphragmatic hernia, prenatal retinoic acid raised lung COUP-TFII, FOG2 and GATA4 mRNA (PMID 19853750).

---

## 3. Phenotypes

Frequencies are from Ganapathi et al. 2023 (PMID 37500725). The denominator of 17 includes 16 unrelated affected individuals plus one mildly affected mosaic mother. Percentages will overestimate heart disease in all carriers, because ascertainment was partly through disease-specific cohorts.

### Cardiovascular

| Phenotype | HPO term | Frequency |
|---|---|---|
| Any congenital heart defect | HP:0001627 (Abnormal heart morphology) | 17/17 (100%) |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 8/17 (47%) |
| Coarctation | HP:0001680 (Coarctation of aorta) | 8/17 (47%) |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 5/17 (29%) |
| Arrhythmia | HP:0011675 (Arrhythmia) | 4/17 (24%) |
| Aortic arch anomaly | HP:0012303 (Abnormal aortic arch morphology) | 3/17 (18%) |
| Atrioventricular septal defect | HP:0006695 (Atrioventricular canal defect) | 2/17 (12%) |
| Pulmonary hypertension | HP:0002092 (Pulmonary arterial hypertension); closest term, subtype not specified in the paper | 2/17 (12%) |

Other lesions reported with NR2F2 variants, mostly in heart-focused studies:
- HP:0001719 (Double outlet right ventricle) with a ventricular septal defect (PMID 29222010).
- HP:0001647 (Bicuspid aortic valve) (PMID 30720060).
- HP:0001636 (Tetralogy of Fallot) in one family (PMID 24702954).

### Neurodevelopmental, growth and feeding

| Phenotype | HPO term | Frequency |
|---|---|---|
| Developmental delay/intellectual disability | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | 14/14 (100%) |
| Motor delay | HP:0001270 (Motor delay) | 14/14 (100%) |
| Speech delay | HP:0000750 (Delayed speech and language development) | 13/14 (93%) |
| Feeding difficulty | HP:0011968 (Feeding difficulties) | 14/17 (82%); 13 of the 14 needed nasogastric feeding |
| Hypotonia | HP:0001252 (Hypotonia) | 10/17 (59%) |
| Microcephaly, last examination | HP:0000252 (Microcephaly) | 6/14 (43%) |
| Growth restriction/low birth weight | HP:0001511 (Fetal growth restriction) | 4/17 (24%) |
| Seizures, staring spells or EEG abnormality | HP:0001250 (Seizure) | 3/17 (18%) |
| Periventricular white matter abnormality | HP:0002500 (Abnormal cerebral white matter morphology) | 2/13 imaged (15%) |

### Craniofacial and skeletal

- **Dysmorphic features:** HP:0001999 (Abnormal facial shape), 16/17 (94%). The mosaic mother was the exception.
- **Common features (≥3 individuals each):**
  - HP:0000582 (Upslanted palpebral fissure) or HP:0012745 (Short palpebral fissure)
  - HP:0000316 (Hypertelorism)
  - HP:0000369 (Low-set ears)
  - HP:0000293 (Full cheeks)
  - HP:0000347 (Micrognathia) or HP:0000278 (Retrognathia)
- **Overlap with BPES:** the authors say features "overlap with the findings seen in the BPES". Two of three 46,XX children in another study had BPES (PMID 29478779). Suggested terms are HP:0000581 (Blepharophimosis), HP:0000508 (Ptosis) and HP:0000537 (Epicanthus inversus).
- **Clinodactyly:** HP:0030084 (Clinodactyly), 5/17 (29%).

### Diaphragm, urogenital, sensory and other

| Phenotype | HPO term | Frequency |
|---|---|---|
| Diaphragmatic hernia | HP:0000776 (Congenital diaphragmatic hernia) | 2/17 (12%) |
| Any genital anomaly | HP:0000078 (Abnormality of the genital system) | 8/17 (47%) |
| Undescended testes | HP:0000028 (Cryptorchidism) | 6/7 46,XY individuals (86%) |
| Ovotesticular DSD | HP:0012861 (Ovotestis) | 1/10 46,XX individuals |
| Any renal finding | HP:0000077 (Abnormality of the kidney) | 6/17 (35%) |
| Renal failure | HP:0000083 (Renal insufficiency) | 2/17 (12%) |
| Strabismus | HP:0000486 (Strabismus) | 6/15 (40%) |
| Hearing loss, unilateral in four | HP:0000365 (Hearing impairment) | 5/14 (36%) in the table; 5/15 (33%) in the text |
| Sleep apnea or breath holding | HP:0010535 (Sleep apnea) | 3/17 (18%) |
| Laryngomalacia | HP:0001601 (Laryngomalacia) | 2/17 (12%) |
| Asplenia (discussion says "asplenia or polysplenia") | HP:0001746 (Asplenia) | 2/17 (12%), a mother and child |
| Accessory spleen | HP:0001747 (Accessory spleen) | 2 individuals; overlap with the asplenia pair is unclear |
| Vascular anomaly (one hepatic, one skin) | HP:0002597 (Abnormality of the vasculature) | 2/17 (12%) |

### Prenatal findings

- Heart defect: 5/17 in the table, 4/17 in the text
- HP:0010880 (Increased nuchal translucency): 3/17
- HP:0001195 (Single umbilical artery): 3/17
- HP:0001562 (Oligohydramnios): 2/17

### Onset, severity, progression and quality of life

- **Onset:** structural anomalies are congenital and some are visible prenatally. Developmental features emerge in infancy.
- **Severity:** ranges from a mildly affected mosaic adult to neonatal death (PMID 37500725).
- **Progression:** malformations are static. Microcephaly may be congenital or acquired, and renal disease can progress to failure (PMID 37500725).
- **Quality of life:** no formal data found. Tube feeding, developmental disability and repeated surgery are the likely main burdens (my inference).

---

## 4. Genetic/Molecular Information

**Gene.** NR2F2; HGNC:7976; OMIM 107773; NCBI Gene 7026; Ensembl ENSG00000185551; MANE transcript NM_021005.4 ([HGNC](https://rest.genenames.org/fetch/symbol/NR2F2)).

**Protein.** COUP-TFII has 414 amino acids, a DNA-binding region (residues 76–151) with two zinc fingers, and a ligand-binding domain (177–403). It binds DNA as a homodimer or as a heterodimer with NR2F6 ([UniProt P24468](https://rest.uniprot.org/uniprotkb/P24468.txt)).

**Constraint.** pLI is 0.99 and missense Z is 3.6 in gnomAD v2.1.1, as reported in PMID 37500725.

### Variants in the main cohort (NM_021005.4; PMID 37500725)

Domain assignment uses the paper's boundaries.

| Class | Variants |
|---|---|
| Missense, DNA-binding domain | c.257C>G p.Ser86Trp; c.269A>G p.His90Arg; c.275G>T p.Gly92Val; c.287G>T p.Cys96Phe; c.287G>A p.Cys96Tyr; c.313C>A p.Arg105Ser; c.382C>T p.Arg128Cys |
| Missense, ligand-binding domain | c.933G>C p.Glu311Asp; c.1022C>A p.Ser341Tyr; c.1097G>C p.Arg366Pro |
| Nonsense/frameshift | c.23G>A p.Trp8Ter; c.558dup p.Arg187AlafsTer122; c.746G>A p.Trp249Ter; c.1019del p.Lys340SerfsTer39; c.1133_1134dup p.Glu379Ter |
| Deletion | ~1.87 Mb at 15q26.2q26.3, removing all of NR2F2 |

- **Population frequency:** all the cohort's single-nucleotide and small variants were absent from gnomAD v2.1.1, gnomAD v3 and TOPMed.
- **Clustering:** missense variants cluster in "a narrow region in the DNA binding domain (aa 86–105)". No genotype–phenotype correlation was found between the DNA-binding and ligand-binding groups.
- **Possible signal:** both infants with diaphragmatic hernia had de novo DNA-binding domain missense variants. Two cases are too few to conclude anything.
- **Recurrent variants:** p.(Pro33AlafsTer77) and p.(Ser341Tyr) have each been seen in three individuals.

### Variants from other reports

| Variant | Presentation | PMID |
|---|---|---|
| p.Pro33AlafsTer77, de novo | Diaphragmatic hernia and atrial septal defect | 27363585 |
| c.97_103del p.Pro33Alafs*77 (two children); c.103_109del p.Gly35Argfs*75 (one) | 46,XX testicular/ovotesticular DSD with heart disease | 29478779 |
| c.737G>A p.Arg246His, de novo | 46,XY under-masculinization, primary hypogonadism | 39090159 |
| c.247G>T p.Gly83* | Familial double outlet right ventricle/VSD | 29222010 |
| c.288C>A p.Cys96* | Familial bicuspid aortic valve | 30720060 |
| De novo 3-Mb 15q26.2 deletion | 46,XX ovotesticular DSD, coarctation, blepharophimosis-ptosis | 31687637 |

**ClinVar.** A search on 2026-12-22 returned 45 single-gene pathogenic or likely pathogenic records: 24 pathogenic, 18 likely pathogenic and 3 combined ([query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NR2F2[gene]+AND+(clinsig_pathogenic[Properties]+OR+clinsig_likely_pathogenic[Properties])+AND+single_gene[prop]&retmax=100&retmode=json)). They include truncating, splice and missense variants and one deletion. Few are labelled with this syndrome's name; many use the heart defect label.

**Variant interpretation cautions**
- Two missense variants in the 2014 heart study, p.Glu251Asp and p.Ala412Ser, came from apparently healthy parents. The authors wrote that this suggests "incomplete penetrance or that these are rare and benign variants" (PMID 24702954).
- Five newer variants from an isolated heart disease series rest on in silico evidence only (PMID 40015456).

**Functional consequence.** Mostly loss of function, with nuance:
- p.Gly83* and p.Cys96* had no transcriptional activity and lost synergy with GATA4 (PMIDs 29222010, 30720060; in vitro).
- All six coding variants tested in 2014 "significantly alter the activity of NR2F2 on target promoters" (PMID 24702954; in vitro). The direction depended on the promoter (discussed in PMID 37500725).
- p.Arg246His kept normal stability and localization, but lost its inhibitory effect on NR5A1-driven LHB and INSL3 promoters (PMID 39090159; in vitro).
- The cohort authors propose "haploinsufficiency or LoF or possibly gain-of-function variants" (PMID 37500725). Dominant-negative action has not been demonstrated.
- Two last-exon truncations may escape nonsense-mediated decay, with unknown effect (PMID 37500725).

**Origin.** Germline. Parental mosaicism is documented (section 9).

**Epigenetics.** In tetralogy of Fallot heart tissue, NR2F2 CpG island shore methylation was lower and NR2F2 protein was higher (PMID 32819587). This concerns a different patient group and the opposite dosage direction.

**Chromosomal abnormalities.** Larger deletions map to MONDO:0012964 (chromosome 15q26-qter deletion syndrome).
- A ~5 Mb minimal region at 15q26.1-26.2 was defined for diaphragmatic hernia, with NR2F2 and CHD2 as candidates (PMID 15750894).
- A 5.78 Mb terminal deletion pointed to NR2F2 as a heart defect candidate (PMID 21172461).
- A 9.15 Mb deletion also removed IGF1R, CHD2 and MEF2A (PMID 34530895). Growth failure in such patients cannot be assigned to NR2F2 alone.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none established. This is a monogenic disorder.
- **Infectious agents:** not applicable as a cause. Infection risk arises secondarily when the spleen is absent. The first asplenia case had immune deficiency (PMID 34619368).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A heterozygous NR2F2 variant or deletion **leads to** reduced or altered COUP-TFII activity in the nucleus (demonstrated in vitro for several variants).
2. Altered COUP-TFII activity **results in** misregulated target genes in embryonic mesenchyme, endothelium, atrial myocardium and gonadal stroma (demonstrated in animal and cell models; inferred in patients).
3. The mechanism then **branches by tissue**:
   - **3a. Endocardium.** Loss of COUP-TFII **leads to** lower Snai1 and higher VE-cadherin, which **causes** defective endocardial epithelial–mesenchymal transition and cushion hypoplasia (mouse; PMID 22962329). This **results in** septal defects (inferred in humans).
   - **3b. Atria and sinus venosus.** Complete loss **leads to** arrest at the primitive tube stage (mouse; PMID 10215630). Myocardial loss **causes** atria to become ventricle-like (PMID 23725765). A link to patient arrhythmia is inferred.
   - **3c. Foregut mesenchyme.** Loss **causes** failure of the posthepatic mesenchymal plate to attach to the body wall. This **results in** Bochdalek hernia, lung hypoplasia and neonatal death (mouse; PMID 16251273).
   - **3d. Gonad, 46,XX.** Reduced COUP-TFII **leads to** loss of a "pro-ovary"/"anti-testis" signal, which **results in** testicular tissue, androgen production and virilization (human genetics, PMID 29478779; mechanism proposed).
   - **3e. Gonad, 46,XY.** Disrupted interstitial progenitor fate **leads to** Leydig cell hypoplasia, which **results in** cryptorchidism and hypospadias (mouse; PMID 40295478).
   - **3f. Kidney.** Loss **leads to** absent Eya1, Six2, Pax2 and Gdnf expression, which **causes** failure of nephron precursor formation (mouse; PMID 22669823). This **results in** renal hypoplasia or dysplasia (inferred in humans).
   - **3g. Veins and lymphatics.** Loss **leads to** failed Prox1 activation, which **causes** defective lymphatic specification (mouse; PMID 20360386). Its contribution to human vascular lesions or increased nuchal translucency is inferred.
   - **3h. Brain, eye, face.** Loss **leads to** abnormal hypothalamic, optic and neural crest development (mouse; see below). Its link to patient delay, strabismus and dysmorphism is inferred.
4. Combined organ malformations **lead to** the clinical syndrome. Diaphragmatic hernia with lung hypoplasia, complex heart disease and renal failure are the likely main drivers of severe outcomes.

The mouse experiments mostly remove both copies of the gene, while patients keep one. The dosage step from patient genotype to tissue defect is therefore largely inferred.

### Supporting detail

**Heart**
- Homozygous null mice show "embryonic lethality with defects in angiogenesis and heart development", with reduced Angiopoietin-1 (PMID 10215630).
- "Cardiomyocyte-specific COUP-TFII ablation produces ventricularized atria". Expression of 2,584 genes changed. Direct targets include Tbx5, Hey2 and Irx4 (PMID 23725765).
- A 2026 preprint, not peer reviewed, suggests NR2F2 drives human atrial genes indirectly through SP1 (PMID 42996041).

**Vessels**
- COUP-TFII directly binds a Prox1 regulatory region in embryonic veins (PMID 20360386).
- It directly stimulates neuropilin-2, a VEGF-C coreceptor (PMID 20364082).
- Tie2 signalling stabilizes COUP-TFII through Akt and supports vein identity (PMID 28005008).
- NR2F2 silencing in human endothelial cells causes inflammation and endothelial-to-mesenchymal transition through DKK1, STAT and AKT (PMID 37039367). This may be relevant to pulmonary hypertension, but that has not been tested in patients.

**Gonad**
- NR2F2 "promotes the progenitor fate while suppresses Leydig cell differentiation" (PMID 40295478).
- A second 2025 mouse study found it is "required for testis morphogenesis and FLC development" (PMID 40637239).
- In human bipotential gonad-like cells, isoform A, which the known frameshifts disrupt, is nearly 1,000-fold more expressed than other isoforms (PMID 38178246).

**Nervous system, eye and face**
- Ventral forebrain deletion in mice causes growth retardation and abnormal paraventricular nucleus. Bdnf is a direct target (PMID 28706241).
- Loss of both COUP-TFI and COUP-TFII in the eye causes coloboma and microphthalmia (PMID 20147377).
- Loss of both genes in neural crest causes midfacial clefting (PMID 41276060).
- The last two are double knockouts, so they do not isolate the effect of NR2F2.

**Hearing and spleen.** I found no NR2F2-specific mechanism for either. A PubMed search combining COUP-TFII, spleen and mouse development returned no results.

**Metabolic, immune and tissue damage mechanisms.** No primary metabolic, autoimmune or degenerative mechanism is established. This is a developmental patterning disorder.

**Molecular profiling.** I found no patient-derived transcriptomic, proteomic, metabolomic or spatial data.

### Suggested ontology terms

- **GO biological process:**
  - GO:0045944 (positive regulation of transcription by RNA polymerase II)
  - GO:0007507 (heart development)
  - GO:0003197 (endocardial cushion development)
  - GO:0003283 (atrial septum development)
  - GO:0055011 (atrial cardiac muscle cell differentiation)
  - GO:0001837 (epithelial to mesenchymal transition)
  - GO:0060539 (diaphragm development)
  - GO:0001525 (angiogenesis)
  - GO:0048845 (venous blood vessel morphogenesis)
  - GO:0001945 (lymph vessel development)
  - GO:0008585 (female gonad development)
  - GO:0008584 (male gonad development)
  - GO:0033327 (Leydig cell differentiation)
  - GO:0048384 (retinoic acid receptor signaling pathway)
- **GO molecular function:** GO:0003700 (DNA-binding transcription factor activity); GO:0004879 (nuclear receptor activity)
- **CL:**
  - CL:0002350 (endocardial cell)
  - CL:0002129 (regular atrial cardiac myocyte)
  - CL:0002543 (vein endothelial cell)
  - CL:0002138 (endothelial cell of lymphatic vessel)
  - CL:0008019 (mesenchymal cell)
  - CL:0000178 (Leydig cell)
- **CHEBI:** CHEBI:15367 (all-trans-retinoic acid); CHEBI:50648 (9-cis-retinoic acid)

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0000948 (heart); UBERON:0000947 (aorta); UBERON:0000955 (brain); UBERON:0001103 (diaphragm); UBERON:0000991 (gonad); UBERON:0002113 (kidney) |
| Less often affected | UBERON:0002106 (spleen); UBERON:0000970 (eye); the ear |
| Embryonic sites (animal evidence) | UBERON:0002062 (endocardial cushion); UBERON:0002063 (sinus venosus); UBERON:0004344 (cardinal vein) |
| Secondary involvement | Lung hypoplasia following diaphragmatic hernia (mouse, PMID 16251273) |
| Subcellular | GO:0005634 (nucleus); GO:0005654 (nucleoplasm) |

**Lateralization.** Hearing loss was unilateral in four of five affected individuals (PMID 37500725). One reported diaphragmatic hernia was left-sided (search summary of the report by High et al., [PMID 27363585](https://pubmed.ncbi.nlm.nih.gov/27363585/)).

---

## 8. Temporal Development

- **Onset:** congenital; HP-coded prenatal findings are listed in section 3.
- **Course:** chronic and lifelong. No formal staging exists.
- **Milestones:** first words ranged from 11 months to not yet achieved at 8 years. Some children walked at 2–3 years, while others were not walking at 8 years (PMID 37500725).
- **Longest follow-up found:** a 46,XX man with an NR2F2-containing deletion followed for 20 years, who entered male puberty spontaneously (PMID 31687637).
- **Critical period:** embryonic organogenesis, inferred from mouse timing. In mice, COUP-TFII is needed for Leydig cell differentiation but not for maintenance (PMID 18818749).
- **Remission:** not applicable.

---

## 9. Inheritance and Population

- **Prevalence and incidence:** not established. Fewer than 40 individuals had been reported by 2023 (PMID 37500725). ClinVar submissions suggest under-reporting in the literature (my inference).
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance).
- **De novo rate:** the cohort paper states 15 individuals had de novo variants, one inherited from a mosaic mother, and two of unknown origin. These total 18, not 17, so the exact figure is unreliable.
- **Penetrance:**
  - Two heart-focused families were described as having "complete penetrance" (PMIDs 29222010, 30720060).
  - Two missense variants came from healthy parents (PMID 24702954).
  - No penetrance estimate exists for the multisystem syndrome.
- **Penetrance of 46,XX DSD:** incomplete. In the cohort, one of ten 46,XX individuals had ovotesticular DSD. A 46,XX individual with a whole-gene deletion had no genital anomaly (PMID 37500725).
- **Expressivity:** highly variable, including between a child and the mosaic mother.
- **Mosaicism:** a mother with a 34% variant allele fraction was mildly affected and transmitted the variant (PMID 37500725).
- **Anticipation, founder effects, carrier frequency, ethnic predilection:** no evidence found. Consanguinity is not expected to matter for a mostly de novo dominant disorder.
- **Sex ratio:** the cohort had 10 individuals with 46,XX and 7 with 46,XY, too few to infer a bias.

---

## 10. Diagnostics

**Diagnostic criteria.** No formal criteria exist. Diagnosis rests on finding a pathogenic or likely pathogenic NR2F2 variant in a compatible patient.

**When to suspect.** "Testing for NR2F2 should be considered in any syndromic CHD patient, especially with BPES facial features" (PMID 37500725). NR2F2 should also be in the differential for diaphragmatic hernia, especially with heart disease (PMID 27363585).

**Genetic testing**

| Test | Utility |
|---|---|
| Exome sequencing, ideally trio; NCIT:C101295 (Whole Exome Sequencing) | Best-supported first-line test. Most of the cohort was diagnosed this way (PMID 37500725) |
| Chromosomal microarray | Detects 15q26 deletions. It identified the whole-gene deletion case (PMID 37500725) |
| Genome sequencing | Reasonable when exome and array are negative; can detect balanced events. One patient had a de novo translocation (PMID 24702954) |
| Gene panels | Useful if NR2F2 is included; I did not verify specific panels |
| Karyotype | Confirms sex chromosome complement and detects translocations |
| Mitochondrial or repeat expansion testing | Not indicated for this gene |

**Prenatal yield.** In 22 fetal diaphragmatic hernia trios, exome sequencing found likely damaging variants in five families (23%), including one in NR2F2 (PMID 34315577).

**Evaluation after diagnosis (PMID 37500725)**
1. Echocardiogram and ECG: NCIT:C16525 (Echocardiography Test)
2. Renal and bladder ultrasound: NCIT:C159885 (Renal Ultrasound)
3. External genital examination, with imaging if ambiguous
4. Audiology
5. Ophthalmology
6. Neuropsychological and developmental assessment
7. Confirmation of sex chromosome complement
8. Feeding and growth assessment

Checking for a spleen by abdominal ultrasound is a sensible addition, given the asplenia cases. This is my suggestion, not one of the paper's listed recommendations.

**Biomarkers, biopsy and omics tests.** No diagnostic biomarker or validated omics signature was found. In one ovotesticular case, biopsy showed Sertoli cells without spermatogonia (PMID 37500725).

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0007201 (blepharophimosis, ptosis, and epicanthus inversus syndrome) | Caused by FOXL2 loss of function (PMID 37500725). Major heart or diaphragm defects favour NR2F2 |
| MONDO:0012964 (chromosome 15q26-qter deletion syndrome) | Larger deletion, often with growth failure; detected by microarray |
| MONDO:0014320 (Bosch-Boonstra-Schaaf optic atrophy syndrome) | Caused by the paralog NR2F1 (COUP-TFI); hearing defects are described (PMID 28527575) |
| MONDO:0008965 (CHARGE syndrome) | Overlap in heart, ear, genital and growth features is clinical judgment; no comparative study found |
| Diaphragmatic hernia from GATA4, ZFPM2 or WT1 variants | Separated by sequencing (genes reviewed in PMID 28768736) |

**Screening.** I found no newborn or population screening program for this disorder. Testing parents, with attention to low-level mosaicism, is appropriate.

---

## 11. Outcome/Prognosis

- **Survival:** no survival curves or life expectancy data exist.
- **Known mortality:** 2/17 in the cohort. "CDH was observed in two of seventeen (12%) individuals, and both died within a few days after birth" (PMID 37500725). In an unselected fetal series, two of five fetuses with a genetic diagnosis had perinatal demise and two survived to repair. These were not all NR2F2 cases (PMID 34315577).
- **Morbidity:** developmental disability in all 14 assessed, nasogastric dependence in 13/17, and chronic renal failure in two, with one kidney transplant (PMID 37500725).
- **Adverse prognostic factors:** diaphragmatic hernia is the only one supported by data. Complex heart disease and renal failure are likely contributors (inferred).
- **Possibly milder outcome:** mosaicism, based on one individual.
- **Prognostic biomarkers and quality-of-life scores:** none found.

---

## 12. Treatment

There is no disease-modifying therapy. The recommendations below come from expert opinion in PMID 37500725 or from standard organ-based care, not trials.

| Problem | Intervention | NCIT term | Basis |
|---|---|---|---|
| Heart defects | Surgical or catheter repair, cardiology follow-up | NCIT:C157806 (Cardiac Surgery) | Standard care |
| Diaphragmatic hernia | Neonatal stabilization and surgical repair | None found | Standard care |
| Feeding difficulty | Nasogastric feeding; early consideration of gastric tube | NCIT:C52006 (Gastrostomy) | PMID 37500725 |
| Developmental delay | Early intervention | NCIT:C159524 (Early Intervention) | PMID 37500725 |
| Motor delay, hypotonia | Physical and occupational therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) | PMID 37500725 |
| Speech delay | Speech therapy | NCIT:C159273 (Speech Language Therapy) | PMID 37500725 |
| Hearing loss | Amplification | NCIT:C183182 (Hearing Aid) | Standard care |
| Undescended testes | Surgical correction | NCIT:C111066 (Orchiopexy) | Performed in one DSD case, PMID 37500725 |
| Asplenia | Vaccination and antibiotic prophylaxis | NCIT:C15346 (Vaccination); NCIT:C51993 (Antibiotic Prophylaxis) | Standard care; no NR2F2-specific source |
| Renal failure | Nephrology care; transplant in one patient | — | PMID 37500725 |

- **DSD care:** a multidisciplinary team is appropriate. Decisions on surgery and sex of rearing should be individualized.
- **Pharmacogenomics, gene, cell and RNA therapy:** no data found for this disorder.
- **Research compound to avoid misreading:** a small-molecule COUP-TFII inhibitor exists for prostate cancer models (PMID 32494682). It reduces COUP-TFII function, so it has no rationale in a loss-of-function disorder.
- **Clinical trials:** none found in ClinicalTrials.gov.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo variants.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
  - An affected, non-mosaic individual has a 50% transmission risk, by dominant inheritance.
  - Recurrence risk for parents of an apparently de novo case is low but not zero. Transmission from a mosaic mother is documented (PMID 37500725).
- **Reproductive options:** prenatal or preimplantation testing is feasible once the familial variant is known. Severity cannot be predicted from genotype.
- **Secondary prevention:** early organ surveillance as listed in section 10. Fetal echocardiography and detailed ultrasound are reasonable in at-risk pregnancies (my inference).
- **Tertiary prevention:** infection precautions in asplenia, renal monitoring, nutrition support and early therapy.
- **Public health, behavioural and environmental measures:** none specific to this disorder.

---

## 14. Other Species / Natural Disease

**Orthologs ([NCBI Gene query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&retmode=json&term=NR2F2[sym]+AND+(10090[taxid]+OR+7955[taxid]+OR+10116[taxid]+OR+8355[taxid]+OR+9615[taxid])))**

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | Nr2f2 | 11819 |
| NCBITaxon:10116 (Rattus norvegicus) | Nr2f2 | 113984 |
| NCBITaxon:7955 (Danio rerio) | nr2f2 | 30424 |
| NCBITaxon:8355 (Xenopus laevis) | nr2f2.L | 380180 |
| Dog | NR2F2 | 479026 |

- **Natural disease:** I found no report of naturally occurring NR2F2 disease in animals. I could not query OMIA, so this is unverified.
- **Conservation:** work in zebrafish and Xenopus concluded that the role of NR2F2 in endothelial fate "is evolutionary conserved" (PMID 21641336).
- **Transmission:** not applicable.

---

## 15. Model Organisms

| Model | Main findings | Human feature modelled | PMID |
|---|---|---|---|
| Mouse, homozygous null | Embryonic death (~E10), failed angiogenesis, atria and sinus venosus arrest | Heart and vascular defects | 10215630 |
| Mouse, heterozygous | Smaller, poor postnatal viability (as summarized in the cohort paper) | Growth restriction; closest to patient genotype | 37500725 |
| Mouse, foregut mesenchyme knockout | "Bochdalek-type CDH" | Diaphragmatic hernia | 16251273 |
| Mouse, endothelial knockout | Cushion hypoplasia, low Snai1 | Septal defects | 22962329 |
| Mouse, cardiomyocyte knockout | Ventricularized atria | Atrial/conduction phenotype (inferred) | 23725765 |
| Mouse, early inducible knockout | Loss of metanephric mesenchyme program | Renal hypoplasia/dysplasia | 22669823 |
| Mouse, embryonic testis knockout | Dysgenic testes, cryptorchidism, hypospadias | 46,XY genital anomalies | 40295478 |
| Mouse, ventral forebrain knockout | Growth retardation, abnormal hypothalamus and pituitary | Growth, possibly neurodevelopment | 28706241 |
| Zebrafish nr2f1a/nr2f2 mutants | The two genes redundantly limit ventricular cardiomyocyte number | Heart patterning | 30721228 |
| Zebrafish/Xenopus knockdown | Lost venous markers, impaired lymphatics | Vascular anomalies | 21641336 |
| Human iPSC, heterozygous and homozygous knockout | Normal karyotype, retained pluripotency | Platform for dosage studies | 38458031 |
| COV434 granulosa-like knockout | Loss of pre-granulosa markers, gain of interstitial-like signature | 46,XX DSD mechanism | 38178246 |

**Limitations**
- Most mouse models remove both alleles in one tissue, whereas patients are heterozygous throughout the body.
- I found no knock-in model of a patient missense variant.
- Developmental delay, hearing loss and asplenia are poorly modelled.
- I found no mouse model reproducing 46,XX sex reversal in the abstracts I read.

**Resource.** [MGI:1352452](https://www.informatics.jax.org/marker/MGI:1352452) lists 16 Nr2f2 alleles and annotates models for congenital diaphragmatic hernia and dilated cardiomyopathy.

---

## Evidence gaps and conflicts to flag in the knowledge base

1. **Entity boundaries.** ClinGen splits three NR2F2 conditions, but the same variant can cross them. For example, p.Pro33AlafsTer77 has been reported both with diaphragmatic hernia and with 46,XX DSD.
2. **Internal inconsistencies in the main cohort paper.** These affect the de novo count, the hearing loss denominator, the prenatal heart defect count, and the wording on spleen anomalies.
3. **Heart disease is not universal.** The cohort shows 100%, but the 2021 asplenia case and its "likely pathogenic de novo variant in NR2F2" had no heart defect or diaphragmatic hernia (PMID 34619368).
4. **Missense mechanism is unsettled.** Most missense variants lack functional testing (PMID 37500725).
5. **No natural history study** was found.

---

## Main references

| PMID | Citation | Evidence type |
|---|---|---|
| [37500725](https://pubmed.ncbi.nlm.nih.gov/37500725/) | Ganapathi et al., Eur J Hum Genet, 2023 | Human clinical |
| [24702954](https://pubmed.ncbi.nlm.nih.gov/24702954/) | Al Turki et al., Am J Hum Genet, 2014 | Human genetics, in vitro |
| [29478779](https://pubmed.ncbi.nlm.nih.gov/29478779/) | Bashamboo et al., Am J Hum Genet, 2018 | Human genetics |
| [27363585](https://pubmed.ncbi.nlm.nih.gov/27363585/) | High et al., Am J Med Genet A, 2016 | Human case |
| [29663647](https://pubmed.ncbi.nlm.nih.gov/29663647/) | Upadia et al., Am J Med Genet A, 2018 (boy with delay, coarctation and VSD) | Human case |
| [34619368](https://pubmed.ncbi.nlm.nih.gov/34619368/) | Arsov et al., Eur J Med Genet, 2021 | Human case |
| [31687637](https://pubmed.ncbi.nlm.nih.gov/31687637/) | Carvalheira et al., J Endocr Soc, 2019 | Human case |
| [39090159](https://pubmed.ncbi.nlm.nih.gov/39090159/) | Wankanit et al., Sci Rep, 2024 | Human case, in vitro |
| [34315577](https://pubmed.ncbi.nlm.nih.gov/34315577/) | Schwab et al., Am J Surg, 2022 | Human genetics |
| [29222010](https://pubmed.ncbi.nlm.nih.gov/29222010/) | Qiao et al., Eur J Med Genet, 2018 | Human family, in vitro |
| [30720060](https://pubmed.ncbi.nlm.nih.gov/30720060/) | Wang et al., Int J Mol Med, 2019 | Human family, in vitro |
| [15750894](https://pubmed.ncbi.nlm.nih.gov/15750894/) | Klaassens et al., Am J Hum Genet, 2005 | Human cytogenetics |
| [10215630](https://pubmed.ncbi.nlm.nih.gov/10215630/) | Pereira et al., Genes Dev, 1999 | Mouse |
| [16251273](https://pubmed.ncbi.nlm.nih.gov/16251273/) | You et al., PNAS, 2005 | Mouse |
| [22962329](https://pubmed.ncbi.nlm.nih.gov/22962329/) | Lin et al., Arterioscler Thromb Vasc Biol, 2012 | Mouse |
| [22669823](https://pubmed.ncbi.nlm.nih.gov/22669823/) | Yu et al., Development, 2012 | Mouse |
| [23725765](https://pubmed.ncbi.nlm.nih.gov/23725765/) | Wu et al., Dev Cell, 2013 | Mouse |
| [40295478](https://pubmed.ncbi.nlm.nih.gov/40295478/) | Estermann et al., Nat Commun, 2025 | Mouse, multiomics |
| [40637239](https://pubmed.ncbi.nlm.nih.gov/40637239/) | Perea-Gomez et al., eLife, 2025 | Mouse |
| [38178246](https://pubmed.ncbi.nlm.nih.gov/38178246/) | Ferreira et al., Cell Biosci, 2024 | Human cell models |

Other PMIDs cited inline resolve at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 39 |
| On topic | 23 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:24702954` *(abstract only)*: "incomplete penetrance or that these are rare and benign variants"
  - closest text in source: "We performed exome sequencing in 13 parent-offspring trios and 112 unrelated individuals with nonsyndromic AVSDs and identified five rare missense variants (two of which arose de novo) in the highly conserved gene NR2F2, a very significant enrichment (p = 7.7 × 10(-7)) compared to 5,194 control subjects"
- `PMID:37500725` *(abstract only)*: "haploinsufficiency or LoF or possibly gain-of-function variants"
  - closest text in source: "The variants seen were predicted loss of function, including a nonsense variant inherited from a mildly affected mosaic mother, missense and a large deletion including the NR2F2 gene"
- `PMID:37500725` *(abstract only)*: "Testing for NR2F2 should be considered in any syndromic CHD patient, especially with BPES facial features"
  - closest text in source: "Clinical features were variable, including intrauterine growth restriction (IUGR), CHD, CDH, genital anomalies, DSD, developmental delays, hypotonia, feeding difficulties, failure to thrive, congenital and acquired microcephaly, dysmorphic facial features, renal failure, hearing loss, strabismus, asplenia, and vascular malformations, thus expanding the phenotypic spectrum associated with NR2F2 variants"
- `PMID:37500725` *(abstract only)*: "CDH was observed in two of seventeen (12%) individuals, and both died within a few days after birth"
  - closest text in source: "Rare heterozygous Mendelian variants in NR2F2 were initially identified in individuals with congenital heart disease (CHD), then subsequently in cohorts of congenital diaphragmatic hernia (CDH) and 46,XX ovotesticular disorders/differences of sexual development (DSD); however, the phenotypic spectrum associated with pathogenic variants in NR2F2 remains poorly characterized"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 117 |
| Resolved | 112 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 91 |
| Terms named correctly | 91 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0026561` (1 mention), reported as "GARD"
- `ORPHA:99067` (1 mention)
- `ORPHA:99068` (1 mention)
- `MGI:1352452` (3 mentions), reported as "Resource"

112 of 117 terms resolved to a current term; the rest could not be looked up either way.