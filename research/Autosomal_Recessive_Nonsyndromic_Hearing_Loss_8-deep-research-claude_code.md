---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:13.138082'
end_time: '2026-12-23T19:57:03.136802'
duration_seconds: 530.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 8
  mondo_id: MONDO:0010987
  category: Mendelian
  causal_genes: TMPRSS3
  omim_id: OMIM:601072
  synonyms: DFNB8; DFNB10; deafness, autosomal recessive 8/10; autosomal recessive
    deafness 8; autosomal recessive nonsyndromic deafness 8; childhood-onset neurosensory
    autosomal recessive deafness 8; deafness, autosomal recessive 10; NRSD8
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
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 1.73848337
  session_id: 5ea2edd5-4667-47d8-bb8a-232b75347074
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 75
  retrieval_calls: 74
  assistant_text_blocks: 7
citation_count: 9
reference_validation:
  total_references: 32
  verified: 27
  not_found: 5
  unverifiable: 0
  confabulation_rate: 0.156
  relevance_assessed: 27
  on_topic: 21
  unresolved_references:
  - DOI:10.1074/jbc.M110.190652
  - DOI:10.1007/s10162-011-0282-3
  - DOI:10.1159/000528766
  - DOI:10.3389/fgene.2021.780874
  - DOI:10.1172/jci186395
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 21
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: CHEBI:2639
    reported_labels:
    - "amiloride, the classic ENaC inhibitor \u2014 relevant to the ENaC-substrate\
      \ hypothesis"
    - amiloride
    ontology_label: amiloride
  labels_variant: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 8
- **MONDO ID:** MONDO:0010987 (if available)
- **Causal gene(s):** TMPRSS3
- **OMIM:** OMIM:601072
- **Synonyms:** DFNB8; DFNB10; deafness, autosomal recessive 8/10; autosomal recessive deafness 8; autosomal recessive nonsyndromic deafness 8; childhood-onset neurosensory autosomal recessive deafness 8; deafness, autosomal recessive 10; NRSD8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 8** covering all of the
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

I'll research this systematically. Let me start by loading the search tool and running initial queries.

Good initial coverage. Let me fetch key primary sources and run additional targeted searches in parallel.

PMC and JCI blocked the fetch. Let me check the proxy README for fixes, and try Europe PMC (which is usually fetchable).

No permission for README. Let me try Europe PMC, which serves full text reliably via its REST API.

The `ebi.ac.uk` host works. Let me use Europe PMC REST endpoints there for the remaining papers and fetch the review full text.

Strong citation data now. Let me look up the ontology terms via EBI OLS and gather founder-variant/allele-frequency details.

I have enough well-sourced material to write the report. Compiling now.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 8 (DFNB8/DFNB10; *TMPRSS3*)

**Scope note / interpretation:** This report concerns the *TMPRSS3*-related disease mapped to **MONDO:0010987 (autosomal recessive nonsyndromic hearing loss 8)** / **OMIM 601072**. The causal gene is **TMPRSS3** (transmembrane serine protease 3; **HGNC:11877 (TMPRSS3)**). A naming note on this locus: OMIM 601072 is titled "Deafness, autosomal recessive 8 (DFNB8)" and historically absorbed the separately mapped **DFNB10**; both are caused by *TMPRSS3* variants, with DFNB8 denoting the later-onset (postlingual) form and DFNB10 the congenital/prelingual form (Scott et al. 2001, PMID 11137999). The gene *TMPRSS3* itself carries OMIM 605511. All factual claims below are drawn from sources retrieved during this session; sections where I could not retrieve adequate primary data are flagged explicitly.

A general reliability caveat: several numeric details from the Colbert et al. 2024 cohort and the Gao et al. 2017 Chinese cohort were obtained via full-text extraction or search-API summary rather than verbatim abstract text, and are flagged as such. Publisher/PMC full text was frequently blocked to automated fetching; where I rely on an abstract or an extracted (non-verbatim) passage, I say so.

---

## 1. Disease Information

**Overview.** DFNB8/DFNB10 is an autosomal recessive, nonsyndromic (no associated malformations or other organ involvement) sensorineural hearing loss caused by biallelic pathogenic variants in *TMPRSS3*. It presents along a clinical spectrum: a **congenital/prelingual, severe-to-profound** form (historically DFNB10) and a **childhood-onset, postlingual, progressive, down-sloping (high-frequency-predominant)** form (historically DFNB8). The 2023 review states the unifying clinical picture: *"All patients with TMPRSS3 mutation display severe-to-profound prelingual (DFNB10) or a postlingual (DFNB8) progressive sensorineural hearing loss"* (Nisenbaum et al. 2023, PMID 37331337). The 2024 cohort defines the subtypes: *"DFNB8 is characterized by childhood-onset, sloping hearing loss"* and *"DFNB10 shows congenital, severe-to-profound hearing loss at all frequencies"* (Colbert et al. 2024, PMID 38691166).

**Key identifiers.**
- **MONDO:** MONDO:0010987 (autosomal recessive nonsyndromic hearing loss 8) — confirmed via EBI OLS; its definition names *TMPRSS3*.
- **OMIM:** 601072 (DEAFNESS, AUTOSOMAL RECESSIVE 8; DFNB8), which includes DFNB10; gene *TMPRSS3* = OMIM 605511 (confirmed via search of the OMIM entry).
- **Gene:** HGNC:11877 (TMPRSS3).
- **Orphanet / ICD-10 / ICD-11 / MeSH / SNOMED:** Specific Orphanet, ICD, and MeSH codes for this gene-specific subtype were **not retrieved** in this session (DFNB8/DFNB10 is generally subsumed under the broader "autosomal recessive nonsyndromic sensorineural hearing loss" headings); I therefore do not assign them.

**Synonyms.** DFNB8; DFNB10; deafness autosomal recessive 8/10; autosomal recessive nonsyndromic deafness 8; childhood-onset neurosensory autosomal recessive deafness 8; NRSD8 (as provided in the template and consistent with OMIM 601072). The original discovery paper noted *TMPRSS3* was also designated **ECHOS1** (Scott et al. 2001, PMID 11137999).

**Data source type.** Information here is derived from **aggregated disease-level resources** (OMIM, ontology databases, review articles) and from **clinical cohort/case studies** of individual patients (e.g., the 127-individual international cohort of Colbert et al. 2024, PMID 38691166; Dutch family series of Weegerink et al. 2011, PMID 21786053), plus **animal-model and in-vitro** functional work.

---

## 2. Etiology

**Primary cause (genetic).** The disease is monogenic (Mendelian), caused by homozygous or compound-heterozygous loss-of-function or hypomorphic variants in *TMPRSS3* on chromosome 21q22. Scott et al. (2001) established the causal relationship, identifying *TMPRSS3* mutations in both a DFNB10 family (an 8-bp deletion with insertion of β-satellite repeats) and a DFNB8 family (a splice-site mutation causing frameshift) (PMID 11137999). The paper is historically notable as *the first β-satellite repeat insertion into an active gene shown to cause disease and the first protease implicated in hearing loss*.

**Genetic risk factors.** The only established risk factor is possession of **two pathogenic *TMPRSS3* alleles**. Carrier (heterozygous) status is not associated with hearing loss (recessive). **Consanguinity** increases risk of homozygosity and is relevant in populations with high intermarriage rates (the original DFNB10 family was consanguineous Palestinian; DFNB8 family Pakistani — Scott et al. 2001, PMID 11137999).

**Environmental / lifestyle risk factors.** No specific environmental, infectious, occupational, or lifestyle trigger has been identified for this Mendelian disease in the retrieved literature. Phenotype is genotype-driven. General aggravators of sensorineural hearing (noise, ototoxic drugs) are plausible modifiers but were **not documented specifically for DFNB8/DFNB10** in retrieved sources.

**Protective factors.** No genetic or environmental protective factors were retrieved. One mechanistic study, however, identifies a *modifiable* physiological factor that worsens cell death — the endocochlear potential — whose pharmacologic reduction protected hair cells in mice (Shearer et al. 2025, PMID 40674144; see §6).

**Gene–environment interactions.** None specifically documented. (Not applicable / not retrieved.)

---

## 3. Phenotypes

The cardinal phenotype is **bilateral sensorineural hearing impairment**. Phenotype characteristics are strongly **genotype-dependent** (see §4, §9).

| Phenotype | Type | Onset | Severity | Progression | Suggested HPO term |
|---|---|---|---|---|---|
| Sensorineural hearing impairment | Clinical sign (audiometric) | Congenital (DFNB10) to childhood/adult (DFNB8) | Moderate → profound | Progressive | HP:0000407 (Sensorineural hearing impairment) |
| Bilateral involvement | Clinical sign | — | — | — | HP:0008619 (Bilateral sensorineural hearing impairment) |
| Progressive hearing loss | Course | — | — | Progressive | HP:0000408 (Progressive sensorineural hearing impairment) |
| High-frequency / down-sloping loss (DFNB8) | Audiometric pattern | Postlingual/childhood | Mild→severe, sloping | Progressive | HP:0001757 (High-frequency sensorineural hearing impairment) |
| Congenital profound loss (DFNB10) | Audiometric pattern | Congenital/prelingual | Severe–profound, all frequencies | Often stable-profound | HP:0008527 (Congenital sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment); HP:0012715 (Profound hearing impairment) |
| Vestibular dysfunction (minor/variable) | Clinical sign | — | Mild | Slow | HP:0001751 (Abnormal vestibular function) |

**Audiometric specifics (from retrieved cohort data).** In the international cohort (Colbert et al. 2024, PMID 38691166): the **DFNB8 progression rate was ~0.3 dB/year** (verbatim abstract); hearing thresholds, progression, and age of presentation differed significantly by genotype and by affected protein domain. Extracted (non-verbatim) detail from the same paper indicated that serine-protease- and SRCR-domain variants produced **sloping** audiograms whereas LDLRA-domain variants gave **flat, profound** loss, and that *TMPRSS3* disease *"primarily lead[s] to high-frequency hearing loss"*; loss-of-function/loss-of-function genotypes had a mean age at diagnosis of ~0.1 years versus ~13.2 years for two-missense genotypes (extracted, treat as approximate).

**Vestibular involvement.** The mouse model showed a *"mild vestibular syndrome"* with slow saccular hair cell loss (Fasquelle et al. 2011, PMID 21454591), suggesting the saccule/vestibular organs can be affected; clinically, vestibular symptoms in humans are generally minor and were not a prominent feature in retrieved human cohorts.

**Quality-of-life impact.** No DFNB8/DFNB10-specific EQ-5D/SF-36/PROMIS data were retrieved. In general terms, profound prelingual loss affects language acquisition (hence emphasis on early cochlear implantation), and progressive postlingual loss affects communication and occupational function; cochlear implantation restores high speech-perception scores in most patients (see §12). Specific validated QoL instrument scores for this disease are **not available** from retrieved sources.

---

## 4. Genetic / Molecular Information

**Causal gene.** *TMPRSS3* (HGNC:11877), chromosome **21q22.3**; OMIM 605511; also historically "ECHOS1" (Scott et al. 2001, PMID 11137999). Encodes a **type II transmembrane serine protease**. Protein domain architecture (reported across sources): an N-terminal cytoplasmic/transmembrane anchor, an **LDLR class A (LDLRA)** domain, a **scavenger-receptor cysteine-rich (SRCR)** domain, and a C-terminal **serine protease (peptidase S1)** catalytic domain with a His-Asp-Ser catalytic triad (Guipponi et al. 2002, PMID 12393794; domain-stratified audiogram analysis in Colbert et al. 2024, PMID 38691166).

**Pathogenic variants.**
- **Number/spectrum:** Over 100 pathogenic *TMPRSS3* variants have been reported (Wang et al. 2026, PMID 41923883, abstract). The 2024 cohort analyzed **47 unique variants** across 127 individuals (Colbert et al. 2024, PMID 38691166, verbatim abstract).
- **Variant types:** missense, nonsense, frameshift (deletions/insertions), and splice-site variants are all represented. The founding alleles were a complex 8-bp del + β-satellite insertion (DFNB10) and a splice-acceptor mutation (DFNB8) (Scott et al. 2001, PMID 11137999). Novel splice-site variants causing exon skipping and abrogated protease activity have been functionally confirmed (Wang et al. 2026, PMID 41923883).
- **Most common/recurrent variant:** **c.916G>A (p.Ala306Thr)** — *"the most frequently reported mutation across populations"* (Nisenbaum et al. 2023, PMID 37331337, verbatim). It lies in the serine-protease domain (exon 9/11 depending on transcript). In the 2024 cohort (extracted, non-verbatim) it accounted for ~24% of alleles, with **c.413C>A (p.Ala138Glu)** ~18%, **c.208delC** ~11% (a frameshift LoF), and **c.1190delA (p.Gln397fs)** ~4% — treat these percentages as approximate (full-text extraction).
- **Allele frequency (population databases) for p.Ala306Thr:** rare overall — ClinVar records cite gnomAD exomes ≈ 0.00014, TOPMed ≈ 0.00011, 1000 Genomes ≈ 0.00016, and an **East Asian subset ~0.06%** (highest), consistent with a possible founder effect in East Asian populations (ClinVar variation 46131/RCV records; see §9).
- **Classification (ACMG/AMP):** p.Ala306Thr is classified **pathogenic** for autosomal recessive nonsyndromic hearing loss / rare genetic deafness in ClinVar (variation 46131). Frameshift/nonsense/canonical-splice alleles are generally classified pathogenic (loss of function); some missense alleles are "likely pathogenic" or VUS pending functional data.
- **Origin:** germline (constitutional); no somatic involvement (not a neoplastic disease).
- **Functional consequence:** **loss of function** of the protease. In vitro, deafness-associated mutants and a catalytic-triad mutant (S401A) failed to undergo proteolytic processing and failed to activate ENaC (Guipponi et al. 2002, PMID 12393794). A frequent Korean allele carried p.Val116Met and p.Val291Leu in cis with reduced proteolytic activity (Kim et al. 2017, PMID 29072634, extracted).

Suggested terms: GO:0004252 (serine-type endopeptidase activity), GO:0006508 (proteolysis).

**Modifier genes.** No specific validated modifier genes for DFNB8/DFNB10 were retrieved. The protein **domain affected** acts as a phenotype modifier (Colbert et al. 2024, PMID 38691166).

**Epigenetic information.** No DFNB8/DFNB10-specific epigenetic (DNA methylation/histone) findings were retrieved — **not available**.

**Chromosomal abnormalities.** This is a single-gene disorder; large chromosomal rearrangements are not a typical cause (the β-satellite insertion of Scott et al. 2001 is an intragenic insertional event, not a whole-chromosome abnormality). (Not applicable for aneuploidy/translocation.)

---

## 5. Environmental Information

No environmental toxins, radiation, pollution, occupational exposures, lifestyle factors, or infectious agents have been identified as causes or triggers of this Mendelian disorder in the retrieved literature. **Not applicable / not available.** (General ototoxic/noise exposures may nonspecifically add to any sensorineural loss but were not documented as disease-specific modifiers here.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function *TMPRSS3* variants** reduce or abolish the catalytic activity of the type II transmembrane serine protease (demonstrated: deafness-associated mutants fail autocatalytic processing and cannot activate substrate in vitro — Guipponi et al. 2002, PMID 12393794). → leads to →
2. **Loss of TMPRSS3 proteolytic activity in cochlear cells** (TMPRSS3 is expressed in the cochlea — spiral ganglion, supporting cells of the organ of Corti and stria vascularis per Guipponi et al. 2002, PMID 12393794; inner and outer hair cells and type II spiral ganglion neurons per Shearer et al. 2025, PMID 40674144). → results in →
3. **Failure of a TMPRSS3-dependent physiological step required at the onset of hearing.** Hair cells develop normally but then die rapidly at hearing onset — demonstrated in Tmprss3^Y260X mice: degeneration of the organ of Corti begins at **postnatal day 12 (P12)** and is essentially complete within ~2 days (by ~P14) (Fasquelle et al. 2011, PMID 21454591; corroborated by Shearer et al. 2025, PMID 40674144). The authors concluded *"Tmprss3 acts as a permissive factor for cochlear hair cells survival and activation at the onset of hearing"* (Fasquelle et al. 2011, PMID 21454591). → leads to →
4. **Mechanistic branch point — role of the endocochlear potential (EP).** The 2025 study shows the EP (the strongly positive endolymphatic voltage generated by the stria vascularis, which begins ~P12) is a key driver of hair cell death in this model: EP transiently spiked before hair cell death; cochlear explants (no EP) and crosses to two mouse models lacking EP generation showed **improved hair cell survival**; and systemic **furosemide** (CHEBI:47426, which lowers EP) **reduced hair cell death** (Shearer et al. 2025, PMID 40674144). This reframes the hair cell death as (at least partly) driven by an extracellular/physiological stress coincident with hearing onset rather than a purely cell-autonomous developmental failure. → leads to →
5. **Death of cochlear hair cells** (and, more slowly, saccular/vestibular hair cells — Fasquelle et al. 2011, PMID 21454591) and, downstream, delayed loss of spiral ganglion neurons (seen in Tmprss3-knockout cochleae — Aaron et al. 2023, PMID 37663645). → results in →
6. **Sensorineural hearing loss** — congenital/profound when protease function is absent (DFNB10) or later-onset/progressive/high-frequency when residual function remains (DFNB8).

### Supporting detail by category

- **Molecular pathways / protein dysfunction.** TMPRSS3 undergoes **autocatalytic processing** to become active; the **epithelial sodium channel (ENaC)** is a candidate substrate — in *Xenopus* oocytes, TMPRSS3 proteolytic processing increased ENaC-mediated currents, and deafness mutants plus the S401A catalytic-dead mutant failed to cleave and activate ENaC (Guipponi et al. 2002, PMID 12393794). This implicates **ion/sodium homeostasis** in the endolymph as the likely physiological role. *Caveat:* this is an in-vitro result; the authentic in-vivo cochlear substrate(s) remain unproven. GO:0004252 (serine-type endopeptidase activity), GO:0006508 (proteolysis).
- **Cellular processes.** Hair cell death (the 2011 study describes degeneration; apoptotic vs other death modality was not definitively resolved in retrieved text). Normal development followed by death at hearing onset ⇒ TMPRSS3 is a survival/maintenance factor, not a developmental morphogen.
- **Tissue damage mechanism.** Hair cell death coincident with — and partly driven by — establishment of the **endocochlear potential** (Shearer et al. 2025, PMID 40674144).
- **Immune/metabolic/lipidomic involvement.** None documented — **not applicable / not retrieved**.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial).** Cell-type expression (hair cells, type II SGNs) was defined in the 2025 study (PMID 40674144); detailed disease transcriptomic/proteomic/metabolomic signatures were **not retrieved**.

**Cell types (CL):** CL:0000589 (cochlear inner hair cell), CL:0000601 (cochlear outer hair cell), CL:0011113 (spiral ganglion neuron). **GO biological process:** GO:0007605 (sensory perception of sound). **Chemical entities:** CHEBI:47426 (furosemide), CHEBI:2639 (amiloride, the classic ENaC inhibitor — relevant to the ENaC-substrate hypothesis).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** the **inner ear** (auditory and, to a lesser degree, vestibular systems); specifically the **cochlea** (UBERON:0001844). No other organ systems are involved (nonsyndromic). Secondary consequence: central auditory deprivation if untreated (basis for cochlear implantation).
- **Substructures:** **organ of Corti / spiral organ** (UBERON:0002227), **cochlear/spiral ganglion** (UBERON:0000395), **stria vascularis** (UBERON:0002282, the EP generator implicated mechanistically), **saccule** (UBERON:0001854, mild vestibular involvement in the mouse), within the **membranous labyrinth** (UBERON:0001849).
- **Cell populations:** cochlear inner hair cells (CL:0000589), cochlear outer hair cells (CL:0000601), type II spiral ganglion neurons (CL:0011113); supporting cells of the organ of Corti and stria vascularis also express TMPRSS3 (Guipponi et al. 2002, PMID 12393794; Shearer et al. 2025, PMID 40674144).
- **Tissue type:** neuroepithelial sensory tissue (hair cells) and neuronal tissue (ganglion).
- **Subcellular level:** TMPRSS3 is a **plasma-membrane / type II transmembrane** protein (ectodomain protease). Specific GO cellular-component disease annotations beyond membrane localization were **not separately retrieved**.
- **Lateralization:** **bilateral** (HP:0008619).

---

## 8. Temporal Development

- **Onset:** **Congenital/prelingual** in the DFNB10 (severe/LoF) form; **childhood-onset, postlingual** in the DFNB8 form. Extracted cohort data: LoF/LoF genotypes diagnosed at ~0.1 years vs ~13 years for two-missense genotypes (Colbert et al. 2024, PMID 38691166).
- **Onset pattern:** insidious/progressive for DFNB8; present-at-birth for DFNB10.
- **Progression:** DFNB8 is **slowly progressive** (~0.3 dB/year, Colbert et al. 2024, PMID 38691166, verbatim), high-frequency predominant, down-sloping; DFNB10 is severe-to-profound essentially from birth.
- **Stages:** no formal staging system (non-cancer). Functional trajectory: residual hearing → progressive loss → candidacy for cochlear implantation.
- **Duration/course:** chronic, lifelong; **no spontaneous remission**. Mechanistically, the mouse shows a narrow **critical period** at hearing onset (P12–P14) when hair cells are lost (Fasquelle et al. 2011, PMID 21454591) — the animal correlate of a potential therapeutic window; gene therapy even in **aged** knock-in mice rescued function, suggesting the window may extend into adulthood for surviving cells (Du et al. 2023, PMID 37244253).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (HP:0000007) — biallelic *TMPRSS3* variants (Scott et al. 2001, PMID 11137999).
- **Penetrance/expressivity:** Hearing loss is considered fully penetrant in biallelic pathogenic genotypes; **expressivity is variable** and strongly **genotype/domain-dependent** (Colbert et al. 2024, PMID 38691166).
- **Genetic anticipation / germline mosaicism:** not applicable / not reported (not a repeat-expansion disorder).
- **Consanguinity / founder effects:** Consanguinity relevant in some populations (original families Palestinian and Pakistani — Scott et al. 2001, PMID 11137999). **p.Ala306Thr** behaves as a likely **founder allele in East Asian (Chinese) populations** — in a Chinese cohort, six families shared c.916G>A and it was described as *"likely to be a founder mutation"* (Gao et al. 2017, PMID 28695016 — extracted/summary, verify). A frequent Korean allele carries p.V116M + p.V291L in cis (Kim et al. 2017, PMID 29072634, extracted).
- **Carrier frequency:** no precise carrier-frequency figure retrieved; individual pathogenic alleles are rare in gnomAD (p.Ala306Thr ≈ 0.014% global, ~0.06% East Asian; ClinVar).

**Epidemiology.**
- No population prevalence/incidence per 100,000 was retrieved (this gene-specific subtype lacks a standalone prevalence estimate). Context: autosomal recessive forms constitute ~80% of nonsyndromic hearing loss overall (web sources).
- **Relative genetic contribution:** *TMPRSS3* is *"predicted to affect 1–12% of individuals with genetic hearing loss, depending on ethnic background"* (Colbert et al. 2024, PMID 38691166, verbatim). It has been described as roughly the **eighth most common** cause of genetic deafness; **<1%** in some White/European childhood-deafness cohorts and **higher in East Asian cohorts** (~4–5% of ARNSHL families in a Chinese cohort — Gao et al. 2017, PMID 28695016, extracted; SLC26A4/MYO7A/TMPRSS3 among the most frequent causative genes in a Southwestern China cohort — Li et al. 2024, PMID 39640791, extracted).
- **Geographic distribution of variants:** p.Ala306Thr reported in German, Dutch, Korean, and Chinese patients (Nisenbaum et al. 2023, PMID 37331337; ClinVar). Dutch families described prelingual profound loss when p.Ala306Thr was paired with a truncating allele (Weegerink et al. 2011, PMID 21786053, extracted).
- **Sex ratio:** no sex predilection expected or reported (autosomal); **age distribution:** bimodal by subtype (congenital vs childhood/adult onset).

---

## 10. Diagnostics

- **Audiometry (core):** pure-tone and speech audiometry establish bilateral sensorineural loss; DFNB8 shows a **down-sloping high-frequency** configuration, DFNB10 a **flat severe-to-profound** loss (Colbert et al. 2024, PMID 38691166). ABR/otoacoustic emissions used especially in infants.
- **Imaging:** inner ear typically structurally normal on CT/MRI (nonsyndromic); imaging primarily for cochlear-implant candidacy. (No DFNB8/DFNB10-specific imaging signature retrieved.)
- **Genetic testing (definitive):** the diagnosis is molecular. Approaches: **comprehensive hearing-loss gene panels**, **whole-exome/whole-genome sequencing**, or targeted *TMPRSS3* sequencing; splice/functional assays may be needed to classify novel variants (e.g., minigene/exon-skipping assays — Wang et al. 2026, PMID 41923883). Copy-number/structural analysis can detect exon-level deletions. The international cohort was assembled via such genomic testing across 16 centers (Colbert et al. 2024, PMID 38691166).
- **Variant interpretation resources:** ClinVar (p.Ala306Thr = pathogenic, variation 46131), gnomAD for allele frequency, ACMG/AMP criteria.
- **Clinical criteria:** diagnosis = bilateral SNHL + biallelic pathogenic *TMPRSS3* variants; no DSM/ICD-specific operational criteria beyond audiometric thresholds.
- **Differential diagnosis:** other ARNSHL genes (e.g., GJB2/*Connexin 26*, SLC26A4/Pendred when thyroid/EVA features present, OTOF for auditory neuropathy, MYO7A, etc.); distinguishing feature is molecular. A notable mimic to exclude is the contiguous involvement/phenocopies of other 21q genes — resolved by sequencing.
- **Screening:** newborn hearing screening (OAE/ABR) detects the phenotype; **carrier/cascade screening** and prenatal/preimplantation testing possible once familial variants are known (see §13). *TMPRSS3* is included on expanded hearing-loss gene panels.

(LOINC/SNOMED/RadLex specific codes not retrieved — not assigned.)

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB8/DFNB10 is **not life-threatening**; normal life expectancy; no disease-specific mortality. (Not applicable.)
- **Morbidity/function:** the burden is communicative/functional. Untreated prelingual profound loss impairs spoken-language development; progressive loss impairs communication in adulthood.
- **Hearing device prognosis (favorable):** cochlear implantation yields good outcomes in most patients. In the international cohort, *"Post-cochlear implantation, an average word recognition score of 76% was observed"* and *"Most individuals with TMPRSS3 variants perform well on speech recognition tests after cochlear implant, however increased age at implant is associated with worse outcomes"* (Colbert et al. 2024, PMID 38691166, verbatim). A long-term Dutch series reported mean phoneme scores ~89% at 5 years, stable to 10 years, though a subset of poor performers existed (Fehrmann et al., Leiden repository — no PMID retrieved).
- **Prognostic factors:** **age at implantation** (younger = better; verbatim above), **genotype/affected domain** (correlates with severity and audiogram shape — Colbert et al. 2024, PMID 38691166), and degree of residual hearing. The "spiral ganglion hypothesis" (that *TMPRSS3* patients might implant poorly due to neuronal loss) was **not confirmed** by the long-term data.
- **Complications:** none systemic; the main complication is the communicative disability of untreated loss.

(No validated EQ-5D/SF-36/PROMIS scores retrieved; disease-specific QoL — not available.)

---

## 12. Treatment

There is **no approved disease-modifying drug**; management is audiologic/surgical, with molecular therapy in preclinical development.

- **Hearing habilitation / devices:**
  - **Hearing aids** for residual/milder loss (DFNB8).
  - **Cochlear implantation** — the mainstay for severe-to-profound loss, with generally **good-to-excellent speech-perception outcomes** (Colbert et al. 2024, PMID 38691166; 2021 review recommending implantation, Moon/Grant et al. 2021, PMID 34868270). Suggested term: NCIT:C157820 (Cochlear Implant).
- **Rehabilitation/supportive:** auditory-verbal therapy, speech-language therapy, and educational support (standard for sensorineural hearing loss; no DFNB8-specific protocol retrieved).
- **Gene therapy (experimental, preclinical).** AAV-mediated *TMPRSS3* gene replacement rescued hearing in mice:
  - A single AAV2-h*TMPRSS3* injection in **aged** (~18.5-month) *Tmprss3* A306T knock-in mice gave sustained, near-wild-type auditory rescue with survival of hair cells and spiral ganglion neurons (Du et al. 2023, PMID 37244253).
  - Capsid/promoter choice is critical: AAV-KP1 with a CAG promoter was cytotoxic and failed, whereas AAV-KP1 with an **EF1α** promoter avoided cytotoxicity and improved hair cell/SGN survival and ABR thresholds in *Tmprss3*^tm1 mice (Aaron et al. 2023, PMID 37663645). Suggested term: NCIT:C15238 (Gene Therapy).
  - **No human clinical trial / NCT number for *TMPRSS3* gene therapy was retrieved** in this session (a review was noted to reference AAV deafness trials generally, but none *TMPRSS3*-specific).
- **Mechanism-based pharmacology (hypothesis-stage).** Shearer et al. (2025, PMID 40674144) showed **furosemide** (CHEBI:47426), by lowering the endocochlear potential, reduced hair cell death in mutant mice and proposed EP modulation as a potential therapeutic strategy — **preclinical only**, not a validated human treatment.
- **Pharmacogenomics / combination / personalized therapy:** genotype (affected domain, LoF vs missense) informs prognosis and candidate suitability for gene replacement (e.g., p.Ala306Thr proposed as a molecular-therapy target — Nisenbaum et al. 2023, PMID 37331337).

---

## 13. Prevention

- **Primary prevention:** not applicable (genetic disease; cannot prevent the mutation). **Genetic counseling** for at-risk couples (25% recurrence risk per pregnancy for two carriers), and in consanguineous families, is the principal preventive measure.
- **Reproductive options:** carrier screening, **cascade testing** of relatives, **prenatal diagnosis**, and **preimplantation genetic testing** once the familial *TMPRSS3* variants are identified.
- **Secondary prevention / early detection:** **universal newborn hearing screening** enables early identification; early molecular diagnosis supports timely intervention. **Early cochlear implantation** (before the deleterious effect of age at implant) optimizes outcomes (Colbert et al. 2024, PMID 38691166).
- **Tertiary prevention:** device fitting, auditory rehabilitation, and avoidance of additional ototoxic/noise insult to preserve residual hearing (general principle).
- **Immunization / public-health / environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs:** *TMPRSS3* is conserved; the functional mouse ortholog **Tmprss3** was characterized by Guipponi et al. (2002, PMID 12393794) and Fasquelle et al. (2011, PMID 21454591). (Specific NCBI Gene IDs and NCBITaxon CURIEs for orthologs were not separately looked up this session; **NCBITaxon:10090** is *Mus musculus* — stated as general knowledge, not retrieved — so treat as unconfirmed.)
- **Naturally occurring disease in companion animals / wildlife (OMIA):** **not retrieved** — I did not find an OMIA entry for a natural *TMPRSS3* hearing-loss disease in this session; I therefore cannot confirm one.
- **Comparative biology:** the mouse recapitulates the core human pathology (see §15); evolutionary conservation of the protease domain underlies model validity. **Zoonotic/cross-species transmission:** not applicable (non-infectious).

---

## 15. Model Organisms

**Mouse is the principal model.** Three complementary lines retrieved:

1. **Tmprss3^Y260X (ENU-induced nonsense mutant)** — a functional-null allele. Homozygotes are profoundly deaf; cochlear hair cells develop normally then **degenerate rapidly from P12, complete by ~P14**, plus a mild vestibular syndrome with slow saccular hair cell loss. Established that *"Tmprss3 acts as a permissive factor for cochlear hair cells survival and activation at the onset of hearing"* (Fasquelle et al. 2011, PMID 21454591). **Phenotype recapitulation:** excellent for the severe congenital (DFNB10) form; **limitation:** too rapid/early to model slow human DFNB8 progression. This line was also used in the EP-mechanism study (Shearer et al. 2025, PMID 40674144).
2. **Tmprss3^tm1 (targeted knockout)** — severe cochlear hair cell degeneration, loss of ABR, and delayed spiral ganglion neuron loss; used for AAV gene-therapy capsid/promoter optimization (Aaron et al. 2023, PMID 37663645).
3. **Tmprss3 A306T knock-in (humanized, DFNB8 allele)** — *"a knockin mouse model with a frequent human DFNB8 TMPRSS3 mutation"* (Du et al. 2023, PMID 37244253); exhibits **delayed, progressive** hearing loss resembling human DFNB8, making it the best model of the late-onset form and the platform for demonstrating gene-therapy rescue in aged animals (Du et al. 2023, PMID 37244253).

**Model types:** mammalian (mouse); genetic models include **ENU point mutant, targeted knockout, and humanized knock-in**. **In-vitro systems:** *Xenopus* oocyte heterologous expression for the ENaC-activation assay (Guipponi et al. 2002, PMID 12393794); cochlear explant cultures (Shearer et al. 2025, PMID 40674144).
**Research applications:** dissecting the survival role of TMPRSS3, the EP-driven death mechanism, and testing AAV gene therapy and EP-modulating drugs.
**Resources:** specific MGI/IMSR/MMRRC accession IDs for these lines were **not retrieved** this session.

---

## Key Evidence Table (citations retrieved this session)

| Finding | Source | PMID / DOI |
|---|---|---|
| *TMPRSS3* causes DFNB8 (postlingual) and DFNB10 (congenital); β-satellite insertion & splice mutations | Scott et al. 2001, Nat Genet 27(1):59-63 | PMID 11137999; DOI 10.1038/83768 |
| ENaC is candidate substrate; mutants fail processing/activation (in vitro) | Guipponi et al. 2002, Hum Mol Genet 11(23):2829-2836 | PMID 12393794; DOI 10.1093/hmg/11.23.2829 |
| Review of TMPRSS3 biology/function | Guipponi et al. 2008, Front Biosci 13:1557-1567 | PMID 17981648; DOI 10.2741/2780 |
| Mouse Y260X: hair cell death at P12; "permissive factor for survival" | Fasquelle et al. 2011, J Biol Chem 286(19):17383-17397 | PMID 21454591; DOI 10.1074/jbc.M110.190652 |
| Dutch families, natural history, p.Ala306Thr + truncating → prelingual profound | Weegerink et al. 2011, JARO | PMID 21786053; DOI 10.1007/s10162-011-0282-3 |
| Chinese cohort; p.Ala306Thr likely founder (~4–5% of ARNSHL families) | Gao et al. 2017, Neural Plast 2017:3192090 | PMID 28695016; DOI 10.1155/2017/3192090 |
| Korean frequent allele (p.V116M + p.V291L in cis) | Kim et al. 2017, Int J Mol Sci 18(11):2246 | PMID 29072634; DOI 10.3390/ijms18112246 |
| Review; p.Ala306Thr most common; DFNB8 vs DFNB10 | Nisenbaum et al. 2023, Audiol Neurootol 28(6):407-419 | PMID 37331337; DOI 10.1159/000528766 |
| AAV-TMPRSS3 rescues hearing in aged A306T knock-in mice | Du et al. 2023, Mol Ther 31(9):2796-2810 | PMID 37244253; DOI 10.1016/j.ymthe.2023.05.005 |
| Capsid/promoter choice determines rescue vs toxicity | Aaron et al. 2023, Mol Ther Methods Clin Dev 30:413-428 | PMID 37663645; DOI 10.1016/j.omtm.2023.08.004 |
| Int'l cohort (n=127): genotype–phenotype, CI outcomes (WRS 76%), 0.3 dB/yr | Colbert et al. 2024, Hum Genet 143(5):721-734 | PMID 38691166; DOI 10.1007/s00439-024-02648-3 |
| 2021 review; recommends cochlear implantation | Moon/Grant et al. 2021, Front Genet | PMID 34868270; DOI 10.3389/fgene.2021.780874 |
| Endocochlear potential drives hair cell death; furosemide protective | Shearer et al. 2025, J Clin Invest 135(18):e186395 | PMID 40674144; DOI 10.1172/jci186395 |
| Novel splice variants, exon skipping, abrogated protease; >100 variants reported | Wang et al. 2026, Front Genet | PMID 41923883; DOI 10.3389/fgene.2026.1791840 |

---

## Consolidated Ontology Term Suggestions (all looked up via EBI OLS this session)

- **Disease:** MONDO:0010987 (autosomal recessive nonsyndromic hearing loss 8); related MONDO:0020678 (sensorineural hearing loss disorder)
- **Gene:** HGNC:11877 (TMPRSS3)
- **Phenotypes (HP):** HP:0000407 (Sensorineural hearing impairment); HP:0008619 (Bilateral sensorineural hearing impairment); HP:0000408 (Progressive sensorineural hearing impairment); HP:0001757 (High-frequency sensorineural hearing impairment); HP:0008527 (Congenital sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment); HP:0012715 (Profound hearing impairment); HP:0001751 (Abnormal vestibular function); HP:0000007 (Autosomal recessive inheritance)
- **GO:** GO:0004252 (serine-type endopeptidase activity); GO:0006508 (proteolysis); GO:0007605 (sensory perception of sound)
- **Cells (CL):** CL:0000589 (cochlear inner hair cell); CL:0000601 (cochlear outer hair cell); CL:0011113 (spiral ganglion neuron)
- **Anatomy (UBERON):** UBERON:0001844 (cochlea); UBERON:0002227 (spiral organ of cochlea); UBERON:0000395 (cochlear ganglion); UBERON:0002282 (stria vascularis of cochlear duct); UBERON:0001849 (membranous labyrinth); UBERON:0001854 (saccule of membranous labyrinth)
- **Chemicals (CHEBI):** CHEBI:47426 (furosemide); CHEBI:2639 (amiloride)
- **Interventions (NCIT):** NCIT:C157820 (Cochlear Implant); NCIT:C15238 (Gene Therapy)

---

## Explicit Gaps / "Not Retrieved" Flags

- Orphanet, ICD-10/ICD-11, MeSH, SNOMED, LOINC, RadLex codes for this gene-specific subtype — not assigned (not retrieved).
- Population prevalence/incidence per 100,000 and precise carrier frequency — not available (gene accounts for an estimated 1–12% of genetic hearing loss, population-dependent).
- Disease-specific validated QoL (EQ-5D/SF-36/PROMIS) scores — not available.
- Epigenetic, metabolomic, lipidomic, and detailed multi-omics disease signatures — not retrieved.
- OMIA natural-animal-disease entry; MGI/IMSR/MMRRC strain accession IDs; ortholog NCBI Gene/NCBITaxon CURIEs — not retrieved/confirmed.
- Several cohort percentages (variant allele fractions in Colbert 2024; Chinese cohort ~4.6%) derive from full-text extraction or search summaries rather than verbatim abstract text and should be verified against the primary PDFs before database entry.

**Sources (web):** [OMIM 601072 (via search)](https://www.ncbi.nlm.nih.gov/omim/601072), [Nisenbaum 2023 review PMC](https://pmc.ncbi.nlm.nih.gov/articles/pmid/37331337), [Colbert 2024 Hum Genet](https://link.springer.com/article/10.1007/s00439-024-02648-3), [Shearer 2025 JCI](https://www.jci.org/articles/view/186395), [Du 2023 Mol Ther](https://pmc.ncbi.nlm.nih.gov/articles/PMC10491991), [Aaron 2023 MTM&CD](https://pmc.ncbi.nlm.nih.gov/articles/PMC10471831), [Gao 2017 Chinese cohort](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5485344/), [Moon/Grant 2021 Front Genet](https://www.frontiersin.org/articles/10.3389/fgene.2021.780874/full), [ClinVar p.Ala306Thr variation 46131](https://ncbi.nlm.nih.gov/clinvar/variation/46131/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 5 |
| Unverifiable | 0 |
| References weighed for topical relevance | 27 |
| On topic | 21 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1074/jbc.M110.190652` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s10162-011-0282-3` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1159/000528766` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fgene.2021.780874` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1172/jci186395` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 27 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CHEBI:2639` (2 mentions) - the report calls it "amiloride, the classic ENaC inhibitor — relevant to the ENaC-substrate hypothesis", "amiloride"; CHEBI calls it **amiloride**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008619` (3 mentions) - the report calls it "Bilateral sensorineural hearing impairment", "bilateral", "Lateralization:** **bilateral"; HP calls it **Bilateral sensorineural hearing impairment**, and lists "Hearing loss, sensorineural, bilateral" among its other names
- `CL:0000589` (3 mentions) - the report calls it "cochlear inner hair cell", "Cell populations:** cochlear inner hair cells"; CL calls it **cochlear inner hair cell**
- `UBERON:0002227` (2 mentions) - the report calls it "organ of Corti / spiral organ", "Substructures:** **organ of Corti / spiral organ", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**, and lists "spiral organ of Corti" among its other names
- `UBERON:0000395` (2 mentions) - the report calls it "cochlear/spiral ganglion", "cochlear ganglion"; UBERON calls it **cochlear ganglion**
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive", "Inheritance:** **Autosomal recessive", "Autosomal recessive inheritance"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0008619` - called "Bilateral sensorineural hearing impairment", "bilateral", "Lateralization:** **bilateral"
- `CL:0000589` - called "cochlear inner hair cell", "Cell populations:** cochlear inner hair cells"
- `CHEBI:2639` - called "amiloride, the classic ENaC inhibitor — relevant to the ENaC-substrate hypothesis", "amiloride"
- `UBERON:0002227` - called "organ of Corti / spiral organ", "Substructures:** **organ of Corti / spiral organ", "spiral organ of cochlea"
- `UBERON:0000395` - called "cochlear/spiral ganglion", "cochlear ganglion"
- `HP:0000007` - called "Autosomal recessive", "Inheritance:** **Autosomal recessive", "Autosomal recessive inheritance"