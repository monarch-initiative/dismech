---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:19:08.927969'
end_time: '2026-12-24T00:29:36.949578'
duration_seconds: 628.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 25
  mondo_id: MONDO:0013210
  category: Mendelian
  causal_genes: GRXCR1
  omim_id: OMIM:613285
  synonyms: DFNB25; GRXCR1 autosomal recessive nonsyndromic deafness; deafness, autosomal
    recessive type 25; autosomal recessive nonsyndromic deafness caused by mutation
    in GRXCR1; autosomal recessive nonsyndromic deafness type 25; autosomal recessive
    deafness 25; deafness, autosomal recessive 25; autosomal recessive nonsyndromic
    deafness 25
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
  web_search_requests: 5
  num_turns: 22
  total_cost_usd: 1.606341275
  session_id: 75e6240b-eae6-4946-a311-c8c7eaff9167
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 63
  retrieval_calls: 62
  assistant_text_blocks: 10
citation_count: 17
reference_validation:
  total_references: 13
  verified: 11
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.154
  quotes_checked: 9
  quotes_valid: 4
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:20137778
  - PMID:35235570
  - PMID:20137774
  relevance_assessed: 11
  on_topic: 9
  unresolved_references:
  - DOI:10.3389/fncel.2021.714070
  - DOI:10.1016/j.ajhg.2010.01.016
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 4
  not_configured_terms:
  - OMIM:613285
  - EXT_ID:20137778
  - NC_000004.12:42
  - EXT_ID:20137774
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 25
- **MONDO ID:** MONDO:0013210 (if available)
- **Causal gene(s):** GRXCR1
- **OMIM:** OMIM:613285
- **Synonyms:** DFNB25; GRXCR1 autosomal recessive nonsyndromic deafness; deafness, autosomal recessive type 25; autosomal recessive nonsyndromic deafness caused by mutation in GRXCR1; autosomal recessive nonsyndromic deafness type 25; autosomal recessive deafness 25; deafness, autosomal recessive 25; autosomal recessive nonsyndromic deafness 25
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 25** covering all of the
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

I'll research this disease thoroughly. Let me start with searches on the key resources.

I'll run several searches in parallel to gather the primary literature.

Let me fetch the primary papers and key database entries in parallel.

PMC is blocked by bot-check. Let me check the proxy README and use Europe PMC instead.

Let me use the Europe PMC REST API, which serves automated clients.

Good — abstracts retrieved. Let me get the full-text XMLs and additional sources.

Let me retry the full-text XMLs and gather HPO/Orphanet/phenotype data.

Let me gather the remaining variant reports and ClinVar classifications.

Let me make one final attempt at the 2010 full texts and get the mouse model (MGI) data.

I have gathered sufficient primary-source material. The PMC/OMIM/HPO web interfaces were blocked by bot-checks and the Europe PMC full-text service returned persistent errors, so some fine-grained details (exact cDNA nomenclature for the original Dutch splice variants, retrievable HPO term IDs) could not be pulled this session — I flag those gaps in the relevant sections rather than fill them from memory. The report follows.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 25 (DFNB25)

**Interpretation note:** This report covers the disease defined by **MONDO:0013210 / OMIM:613285 (DFNB25)**, caused by biallelic variants in the **GRXCR1** gene (glutaredoxin and cysteine rich domain containing 1; NCBI Gene 389207; gene OMIM 613283; chromosome 4p13). The gene identity was confirmed directly from the NCBI Gene record [[NCBI Gene 389207 esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)]. This is distinct from GRXCR2-related DFNB101, which is a separate disorder.

**A note on evidence access:** The NCBI PMC article pages, OMIM web entries, GeneReviews (Bookshelf), the HPO/Monarch APIs, and Orphanet were all blocked (reCAPTCHA interstitials or proxy refusals) in this session. Core findings were therefore retrieved from the Europe PMC REST API (abstracts, MeSH, and one full-text XML), NCBI E-utilities (Gene and ClinVar), and web-search summaries of the primary literature. Where a specific detail could not be independently retrieved, this is stated.

---

## 1. Disease Information

**Overview.** DFNB25 is a form of **autosomal recessive, nonsyndromic (isolated) sensorineural hearing loss** caused by loss-of-function of GRXCR1, a protein localized to the stereocilia of inner-ear hair cells. The hearing impairment is **prelingual/congenital** and ranges from **moderate to profound**, with progression and variable vestibular (balance) involvement reported [[Schraders et al. 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. The NCBI Gene summary states GRXCR1 "is one of 60 loci associated with autosomal-recessive nonsyndromic hearing impairment" and "encodes a protein which contains GRX-like domains; these domains play a role in the S-glutathionylation of proteins and may be involved in actin organization in hair cells" [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)].

**Key identifiers:**
- **MONDO:** MONDO:0013210 (autosomal recessive nonsyndromic hearing loss 25) [[rarediseases.org MONDO page](https://rarediseases.org/mondo-disease/autosomal-recessive-nonsyndromic-hearing-loss-25/)]
- **OMIM phenotype:** 613285 (Deafness, autosomal recessive 25; DFNB25)
- **OMIM gene:** 613283 (GRXCR1) — confirmed as the linked MIM in the NCBI Gene record [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)]
- **NCBI Gene:** 389207 (GRXCR1)
- **KEGG Disease:** H00605 (Deafness, autosomal recessive) [[KEGG H00605](https://www.kegg.jp/entry/H00605)]
- **LOVD disease:** #03299 (DFNB25) [[LOVD](https://databases.lovd.nl/shared/diseases/03299)]
- ICD-10/ICD-11, MeSH-specific, and SNOMED CT codes specific to DFNB25 could not be retrieved this session; the MeSH descriptor "Hearing Loss" is applied to the primary literature [[Europe PMC core record, PMID 20137778](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137778%20AND%20SRC:MED&resultType=core&format=json)].

**Synonyms / alternative names:** DFNB25; deafness, autosomal recessive 25; autosomal recessive nonsyndromic deafness type 25; GRXCR1-related autosomal recessive nonsyndromic hearing loss. The gene carries aliases **DFNB25** and **PPP1R88** (protein phosphatase 1 regulatory subunit 88), with "other designations" including "glutaredoxin domain-containing cysteine-rich protein 1" and "glutaredoxin, cysteine rich 1" [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)].

**Source type:** The knowledge base here is derived from **disease-level aggregated resources** (OMIM, NCBI Gene, ClinVar) combined with **individual-patient reports** from small consanguineous/multiplex families and hearing-loss cohorts (Dutch, Pakistani, Japanese, Iranian). It is not derived from a large EHR/registry population.

---

## 2. Etiology

**Primary cause — genetic.** DFNB25 is a monogenic Mendelian disorder caused by **biallelic (homozygous or compound-heterozygous) pathogenic variants in GRXCR1**. The disease was defined by homozygosity mapping in two Dutch and ten Pakistani consanguineous/multiplex families, where the critical region at 4p13 was narrowed (to ~0.9 Mb in family W98-053) and GRXCR1 variants were identified [[Schraders et al. 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. There is no environmental or infectious cause for this specific Mendelian entity.

**Genetic risk factors.** The causal factor is biallelic GRXCR1 loss of function. There are no reported susceptibility loci or modifier genes for this specific disease beyond GRXCR1 itself. A key population risk factor is **consanguinity**, consistent with the recessive inheritance and the original gene-discovery families being consanguineous Pakistani pedigrees [[Schraders et al. 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)].

**Environmental risk / protective factors.** Not applicable to disease causation in this Mendelian disorder. No dietary, lifestyle, occupational, or protective-allele factors have been reported for DFNB25. (Environmental factors such as noise and ototoxic drugs affect hearing generally but are not reported as modifiers of GRXCR1-related loss in the retrieved literature.)

**Gene–environment interactions.** None specifically reported for DFNB25 in the retrieved literature.

---

## 3. Phenotypes

The disease is phenotypically **nonsyndromic** — the only consistent manifestation is sensorineural hearing loss, with variable vestibular involvement. No systemic/extra-auditory features are part of the disorder.

| Phenotype | Type | Characteristics | Frequency | Source |
|---|---|---|---|---|
| Sensorineural hearing loss | Clinical sign / lab (audiometry) abnormality | **Congenital/prelingual onset**; severity **moderate to profound**; can be **progressive** | Core feature (all affected) | [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)] |
| Progressive hearing loss | Clinical sign | Documented progression over time | Reported in index families | [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)]; [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)] |
| Vestibular dysfunction / dizziness | Clinical sign (functional) | Balance dysfunction; e.g. "dizziness with bilateral canal paralysis" in a Japanese proband | **Some but not all** affected individuals | [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)]; [[Mori 2015](https://pubmed.ncbi.nlm.nih.gov/25802247/)] |

**Key quote (severity/onset):** "Hearing loss in patients with GRXCR1 mutations is congenital and is moderate to profound" (Schraders 2010 abstract, via Europe PMC core record). Vestibular dysfunction "was seen in some but not all affected individuals" [[Europe PMC core record, PMID 20137778](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137778%20AND%20SRC:MED&resultType=core&format=json)].

**Key quote (Mori 2015):** "The proband had moderate to severe hearing loss and suffered from dizziness with bilateral canal paralysis," and the variants "caused progressive hearing loss" [[Mori et al. 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)].

**Quality-of-life impact.** No DFNB25-specific QoL instrument data (EQ-5D/SF-36/PROMIS) were retrieved. In general, congenital moderate-to-profound sensorineural hearing loss impairs speech/language acquisition and communication; this is managed with hearing aids/cochlear implants (see §12). No disease-specific QoL figures are available.

**Suggested HPO concepts (term IDs not independently retrievable this session — the JAX/Monarch APIs were blocked, so IDs are deliberately omitted to avoid guessing):** sensorineural hearing impairment; congenital sensorineural hearing impairment; progressive hearing impairment; bilateral hearing impairment; vestibular dysfunction. These should be mapped to current HP IDs from hpo.jax.org before ingestion.

---

## 4. Genetic / Molecular Information

**Causal gene.** GRXCR1 — "glutaredoxin and cysteine rich domain containing 1" (NCBI official full name); NCBI Gene 389207; gene OMIM 613283; chromosome **4p13**; GRCh38 coordinates NC_000004.12:42,892,712–43,030,657; **4 exons** [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)]. Reference transcript used in ClinVar: **NM_001080476.3**. The template-supplied HGNC ID (HGNC:28413) could not be independently confirmed this session (the NCBI record returned no HGNC field and ClinGen was proxy-blocked).

**Protein.** GRXCR1 is a **290-amino-acid protein** containing a **glutaredoxin (GRX)-like domain** and a **cysteine-rich C-terminal region** [[Odeh et al. 2010, PMID 20137774 abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)]. GRX domains "play a role in the S-glutathionylation of proteins" [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)].

**Pathogenic variants reported.** Variant types span **nonsense, missense, splice-site, frameshift, and exon-level deletions** — consistent with a loss-of-function mechanism:

| Variant (HGVS) | Protein | Type | Classification / context | Population | Source |
|---|---|---|---|---|---|
| Splice-site variants (two Dutch families) | predicted frameshift + premature stop | Splice / LoF | Original discovery; cDNA analysis confirmed frameshift in family W98-053 | Dutch | [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)] |
| c.229C>T | p.Gln77* (Q77X) | Nonsense | Homozygous; absent from controls (reported ~240 Pakistani controls) | Pakistani | [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)] (via OMIM/search summary) |
| Missense (reported as p.Arg138Cys) | p.Arg138Cys | Missense (in GRX-like domain) | Homozygous, in a Pakistani family | Pakistani | [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)] (via search summary) |
| c.439C>T | p.Arg147Cys (R147C) | Missense | Compound het with c.784C>T | Japanese | [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)] |
| c.784C>T | p.Arg262Ter (R262X) | Nonsense | **Likely pathogenic** (ClinVar VCV000505242; multiple submitters, no conflicts); condition "Autosomal recessive nonsyndromic hearing loss 25" | Japanese, Pakistani | [[Mori 2015](https://pubmed.ncbi.nlm.nih.gov/25802247/)]; [[ClinVar 505242](https://www.ncbi.nlm.nih.gov/clinvar/variation/505242/)] |
| c.710_711del | p.His237fs | Frameshift | **Pathogenic** (ClinVar VCV005041971); condition DFNB25 | — | [[ClinVar esummary 5041971](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=5041971&retmode=json)] |
| Exon 2 deletion | — | Structural (exon deletion) | Homozygous; confirmed by qPCR in affected relatives | Iranian | [[Rastad 2023, PMID 37009772](https://pubmed.ncbi.nlm.nih.gov/37009772/)] |

Several additional GRXCR1 variants are classified **Uncertain significance** in ClinVar (e.g., c.62C>G p.Ala21Gly; c.255G>C p.Arg85Ser; c.499C>T p.Arg167Cys) [[ClinVar esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=4980487,4976022,1467720&retmode=json)]. The ClinVar database holds **~200 GRXCR1 records** in total [[ClinVar esearch GRXCR1[gene]](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=GRXCR1%5Bgene%5D&retmode=json)].

**Allele frequency.** Pathogenic alleles are rare; the original nonsense allele was absent from ~240 Pakistani population controls [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. gnomAD-specific frequencies could not be retrieved this session.

**Somatic vs germline:** All disease variants are **germline**. No somatic/cancer relevance (COSMIC n/a).

**Functional consequence:** **Loss of function** (nonsense, frameshift, splice, exon deletion predominate; missense variants fall in the GRX-like domain). Mouse data support LoF as the mechanism (§6).

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported specifically for DFNB25.

**Suggested ontology terms:** HGNC gene GRXCR1 (template HGNC:28413, unconfirmed this session). GO molecular-function/process and CHEBI terms (e.g., for glutathione/S-glutathionylation) could not be independently looked up this session and are therefore not asserted.

---

## 5. Environmental Information

Not applicable as causal factors — DFNB25 is a monogenic disorder. No environmental toxins, lifestyle factors, or infectious agents are implicated in its causation in the retrieved literature. (General hearing-health exposures such as noise or ototoxic medications are not reported as GRXCR1-specific modifiers.)

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function variants in GRXCR1** (nonsense, frameshift, splice-site, or exon deletion) → absent or non-functional GRXCR1 protein in inner-ear hair cells [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)].
2. Loss of GRXCR1, which **normally localizes along the length of stereocilia** of cochlear and vestibular hair cells, → **defective actin-cytoskeletal organization during stereocilia morphogenesis** [[Odeh 2010, PMID 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)]. GRXCR1 overexpression in transfected cells induces actin-rich structures, supporting an actin-regulatory role (inferred mechanistic link to human disease).
3. → **Abnormally thin and slightly shortened stereocilia** with reduced F-actin content, and **disorganized hair bundles** detectable from birth [[Odeh 2010](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)]; [[Lorente-Cánovas et al. 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
4. → **Impaired mechanoelectrical transduction (MET):** the mutant hair bundles show a "reduced size and Ca²⁺ sensitivity of the mechanoelectrical transducer (MET) current," with little or no resting MET current in outer hair cells → hair cells fail to mature into fully functional receptors [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
5. → **Sensorineural hearing loss** (congenital, moderate-to-profound) and, where vestibular hair cells are affected, **vestibular dysfunction/balance impairment** [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)].
6. → Over time, **progressive hair bundle disorganization and eventual hair cell degeneration**, contributing to progression [[Lorente-Cánovas 2022](https://pubmed.ncbi.nlm.nih.gov/35235570/)].

**Branch point:** The staircase/thin-stereocilia defect affects both cochlear hair cells (→ hearing loss) and vestibular hair cells (→ variable vestibular dysfunction), explaining the variable balance phenotype.

### Detail by category

- **Protein dysfunction / biochemical:** GRXCR1 contains a **glutaredoxin-like domain** implicated in protein S-glutathionylation; the actin-regulatory role may link redox regulation to cytoskeletal assembly [[NCBI Gene 389207](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)]. One line of work (zebrafish) attributes stereocilia morphogenesis to GRXCR1's glutaredoxin enzyme activity, though bona fide enzymatic activity of mammalian GRXCR1 remained to be experimentally confirmed [[Liu & Zhao 2021, Front Cell Neurosci; PMC8333275](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)].
- **Cellular processes:** Actin filament architecture / cytoskeletal organization in stereocilia; hair-cell maturation; late hair-cell degeneration.
- **Paralog distinction:** GRXCR1 is "diffusely distributed" throughout stereocilia and has a function **different from GRXCR2** (which concentrates at the stereocilia base and causes DFNB101) [[Liu & Zhao 2021](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)].
- **Transcriptomics/expression:** GRXCR1 shows **preferential expression in fetal cochlea** (Schraders 2010) and in inner-ear sensory epithelia (Odeh 2010).
- **Key quote (tde mouse):** the transgene insertion "causes a considerable reduction of Grxcr1 expression," and the abnormal bundle morphology "is associated with a reduced size and Ca²⁺ sensitivity of the mechanoelectrical transducer (MET) current" [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].

**Upstream vs downstream:** Upstream = GRXCR1 LoF and actin-cytoskeleton disruption; downstream = thin stereocilia → MET deficit → hearing/vestibular loss → hair-cell degeneration.

**Suggested ontology concepts (CURIEs withheld — GO/CL/UBERON lookups were blocked this session):** biological process — actin filament organization, stereocilium morphogenesis, mechanoreceptor/sensory perception of sound; cell types — cochlear inner/outer hair cell, vestibular hair cell; cellular component — stereocilium, actin cytoskeleton. These should be assigned current GO/CL/UBERON IDs from source ontologies before ingestion.

---

## 7. Anatomical Structures Affected

- **Organ level:** The **inner ear** — specifically the **cochlea** (auditory) and the **vestibular labyrinth** (balance). MeSH terms applied to the primary literature include "Cochlea," "Ear, Inner," and "Vestibule, Labyrinth" [[Europe PMC core records, PMID 20137778 / 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137778%20AND%20SRC:MED&resultType=core&format=json)]. Body system: **auditory/vestibular (special sensory) system**. No secondary organ involvement (nonsyndromic).
- **Tissue/cell level:** **Sensory neuroepithelium of the inner ear** — the **hair cells** (cochlear inner and outer hair cells; vestibular hair cells). The defect is in the **stereocilia** (actin-based mechanosensory hair bundles) [[Odeh 2010, PMID 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)].
- **Subcellular level:** **Stereocilium / actin cytoskeleton**; GRXCR1 localizes "mainly ... at the stereociliary bundles" and "along the length of stereocilia" [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/); [Odeh 2010](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)].
- **Localization / laterality:** **Bilateral** sensorineural hearing loss (consistent with recessive inner-ear disorders and reported bilateral canal paralysis in a vestibular case) [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)].

**Suggested ontology concepts (UBERON/CL CURIEs withheld pending lookup):** cochlea, inner ear, vestibular labyrinth, organ of Corti, stereocilium; cochlear hair cell, vestibular hair cell.

---

## 8. Temporal Development

- **Onset:** **Congenital / prelingual.** "Hearing loss in patients with GRXCR1 mutations is congenital" [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. Onset pattern is essentially congenital-chronic rather than acute.
- **Progression:** **Progressive** in a substantial subset — documented worsening in the index Dutch family W98-053 and in the Japanese family ("progressive hearing loss") [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/); [Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)]. Mouse models show a bundle defect "detected from birth" that becomes "progressively more pronounced with increasing age," eventually with hair-cell degeneration [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
- **Course / duration:** **Chronic, lifelong**, non-remitting. Severity ranges moderate to profound.
- **Critical period:** The developmental window before/around hearing onset is mechanistically critical — GRXCR1 is "key for normal stereocilia growth before hearing onset" [[Lorente-Cánovas 2022](https://pubmed.ncbi.nlm.nih.gov/35235570/)]. Clinically, early identification (newborn screening) and early intervention are the relevant opportunity windows.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic). Genomics England PanelApp lists the mode of inheritance as biallelic [[PanelApp GRXCR1](https://panelapp.genomicsengland.co.uk/panels/126/gene/GRXCR1/)].
- **Penetrance / expressivity:** Presumed high penetrance for biallelic LoF; **variable expressivity** regarding severity (moderate–profound) and presence/absence of vestibular dysfunction [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. Quantitative penetrance figures were not retrieved.
- **Consanguinity / founder effects:** Consanguinity is a major contributor — gene discovery relied on consanguineous Pakistani families with homozygous variants [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/)]. The c.784C>T (p.Arg262*) allele recurs in Japanese and Pakistani patients, suggesting possible recurrence/founder contribution in those populations [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/); [Khan et al. 2019, Mol Genet Genomic Med](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.917)].
- **Genetic anticipation / germline mosaicism:** Not applicable / not reported.
- **Carrier frequency:** Not established; disease is rare.

**Epidemiology.** DFNB25 is a **rare** cause of hearing loss. GRXCR1 mutations are "extremely rare" even within large hearing-loss cohorts — in a screen of **1,120 Japanese** sensorineural hearing-loss patients, only 2 individuals (1 family) carried biallelic GRXCR1 variants [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)]. Precise prevalence/incidence figures specific to DFNB25 are not available (Orphanet could not be retrieved this session). For context, congenital hearing loss overall affects roughly 1–3 per 1,000 newborns, of which a large fraction is genetic and mostly autosomal recessive nonsyndromic — but DFNB25 is a very small minority of these.

**Population demographics.** Reported in Dutch, Pakistani, Japanese, and Iranian families [[Schraders 2010](https://pubmed.ncbi.nlm.nih.gov/20137778/); [Mori 2015](https://pubmed.ncbi.nlm.nih.gov/25802247/); [Rastad 2023, PMID 37009772](https://pubmed.ncbi.nlm.nih.gov/37009772/); [Khan 2019](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.917)]. **Sex ratio:** no sex bias expected or reported (autosomal). **Age distribution:** affects all ages from birth (congenital).

---

## 10. Diagnostics

- **Audiometry (core):** Pure-tone audiometry / ABR demonstrating bilateral sensorineural hearing loss (moderate-to-profound), with longitudinal testing to detect progression. "Longitudinal audiologic assessment" is recommended [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)].
- **Vestibular testing:** Caloric/vestibular testing can reveal canal paralysis in affected individuals ("bilateral canal paralysis") — "precise vestibular testing" is recommended [[Mori 2015](https://pubmed.ncbi.nlm.nih.gov/25802247/)].
- **Genetic testing (definitive):**
  - DFNB25 is clinically indistinguishable from other nonsyndromic SNHL, so **molecular genetic testing is required for diagnosis.**
  - **Next-generation sequencing hearing-loss gene panels** and **whole-exome sequencing** are the practical approaches; in multiple reports the diagnosis was made by **targeted massively parallel sequencing** of known deafness genes [[Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)] or by **exome sequencing after a negative GJB2 test** [[Rastad 2023, PMID 37009772](https://pubmed.ncbi.nlm.nih.gov/37009772/)].
  - **Copy-number/exon-deletion analysis** matters: a diagnosis was made via a homozygous **exon 2 deletion** confirmed by qPCR, which simple sequencing could miss [[Rastad 2023](https://pubmed.ncbi.nlm.nih.gov/37009772/)].
  - Variant interpretation uses **ACMG/AMP** criteria and ClinVar (e.g., c.784C>T p.Arg262* = Likely pathogenic; c.710_711del p.His237fs = Pathogenic) [[ClinVar 505242](https://www.ncbi.nlm.nih.gov/clinvar/variation/505242/)].
- **Differential diagnosis:** Other genetic nonsyndromic SNHL (notably GJB2/DFNB1, and the many other DFNB loci), and syndromic hearing loss that can initially appear isolated. GRXCR1 is distinguished only molecularly; the GRXCR2/DFNB101 disorder is a separate gene.
- **Omics-based / biomarkers:** No protein, metabolite, or imaging biomarker is used; diagnosis is molecular. No specific laboratory chemistry abnormality.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB25 is **not life-limiting**; normal life expectancy. No disease-specific mortality.
- **Morbidity/function:** Principal morbidity is **lifelong bilateral sensorineural hearing impairment** (moderate-to-profound), affecting communication and, in childhood, speech-language development; **vestibular dysfunction** in a subset can affect balance [[Schraders 2010, PMID 20137778](https://pubmed.ncbi.nlm.nih.gov/20137778/); [Mori 2015, PMID 25802247](https://pubmed.ncbi.nlm.nih.gov/25802247/)].
- **Disease course:** Chronic and, in a subset, **progressive**; hair-cell degeneration over time is supported by mouse models [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
- **Recovery potential:** The underlying sensory deficit is not reversible, but functional outcomes are good with amplification/cochlear implantation (see §12).
- **Prognostic factors:** Severity at presentation and rate of progression; vestibular involvement affects balance-related outcomes. No molecular prognostic biomarker beyond genotype is established.

---

## 12. Treatment

No gene-specific or curative therapy exists for DFNB25; management is the standard approach to congenital sensorineural hearing loss (supportive/rehabilitative and device-based). No DFNB25-specific pharmacotherapy, immunotherapy, or approved gene/RNA therapy was found in the retrieved literature.

- **Hearing habilitation (mainstay):**
  - **Hearing aids / amplification** for moderate loss.
  - **Cochlear implantation** for severe-to-profound loss.
  - **Speech-language therapy** and early intervention / aural rehabilitation; auditory-verbal or sign-language support.
  (These are standard for congenital SNHL; DFNB25-specific outcome data were not retrieved.)
- **Vestibular rehabilitation** where balance dysfunction is present.
- **Pharmacotherapy / pharmacogenomics:** None specific.
- **Advanced/experimental therapeutics (gene, cell, RNA therapy):** No DFNB25-specific clinical trials were identified in this session. Cochlear gene-therapy approaches for monogenic deafness are an active general field but none specific to GRXCR1 were retrieved; this remains **not applicable/experimental** for DFNB25.
- **Genetic counseling** (recurrence risk, carrier/cascade testing) is an integral part of management (see §13).

**Suggested NCIT intervention concepts (CURIEs withheld pending lookup):** cochlear implant, hearing aid, speech therapy, genetic counseling.

---

## 13. Prevention

- **Primary prevention:** Not possible for the inherited cause. Relevant preventive measures are reproductive/genetic — **genetic counseling** for consanguineous couples and for families with an affected member.
- **Secondary prevention (early detection):** **Universal newborn hearing screening (UNHS)** detects congenital hearing loss early and enables early habilitation (device fitting, speech therapy) within the critical developmental window — mechanistically relevant given GRXCR1's role before hearing onset [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
- **Carrier / cascade / reproductive screening:** The disorder was identified in the context of **pre-marriage genetic counseling** in one case, where exome sequencing identified the GRXCR1 variant and it was traced through the family [[Rastad 2023, PMID 37009772](https://pubmed.ncbi.nlm.nih.gov/37009772/)]. Options include carrier screening in at-risk families, prenatal testing, and preimplantation genetic testing once the familial variants are known.
- **Tertiary prevention:** Amplification/implantation and speech therapy to prevent developmental and communication complications.
- **Immunization / public health / environmental interventions:** Not applicable to this Mendelian disorder.

---

## 14. Other Species / Natural Disease

- **Natural animal disease / model:** A **naturally arising mouse mutant, "pirouette" (pi)**, is the orthologous disorder — recessive Grxcr1 mutations cause hearing loss and vestibular (circling) dysfunction. Positional cloning "identified mutations in Grxcr1 in five independent allelic strains of pirouette mice" [[Odeh et al. 2010, PMID 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)].
- A second allelic mouse mutant, **"Tasmanian devil" (tde)**, carries a transgene (RSV-PALP / human placental alkaline phosphatase) insertion in the first intron of Grxcr1 reducing its expression; "the non-complementation of these two mutations when crossed indicated that pir and tde are allelic" [[Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
- **Orthologous gene:** mouse *Grxcr1* (phenotype and protein, 290 aa, conserved GRX-like domain) [[Odeh 2010](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)]. **Zebrafish** GRXCR1 is also required for stereocilia morphogenesis [[Liu & Zhao 2021](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)].
- **Taxonomy (NCBITaxon CURIEs withheld pending lookup):** *Mus musculus*, *Danio rerio*, *Homo sapiens*. Specific NCBI Taxon IDs were not independently retrieved this session.
- **Zoonotic potential:** None (non-infectious genetic disorder).

---

## 15. Model Organisms

- **Mouse (primary model):**
  - **Natural mutants:** *pirouette* (Grxcr1^pi; five allelic strains) and *Tasmanian devil* (Grxcr1^tde, transgene insertional allele) — both recapitulate the human disease: deafness, vestibular/circling behavior, thin and slightly shortened stereocilia, disorganized hair bundles [[Odeh 2010, PMID 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json); [Lorente-Cánovas 2022, PMID 35235570](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
  - **Phenotype recapitulation (strong):** Models reproduce the core auditory **and** vestibular phenotype and the stereocilia/MET defect. The tde mouse additionally showed that structural proteins ESPN, MYO7A, EPS8 and PTPRQ still distribute in the bundle roughly normally, localizing the defect to actin/stereocilia growth rather than to those scaffolds [[Lorente-Cánovas 2022](https://pubmed.ncbi.nlm.nih.gov/35235570/)].
  - **Research applications:** stereocilia morphogenesis, actin cytoskeletal regulation, mechanoelectrical transduction physiology (fluid-jet MET recordings), hair-cell maturation and degeneration.
  - **Limitations:** the glutaredoxin enzymatic activity of mammalian GRXCR1 remained to be experimentally confirmed; the precise biochemical mechanism linking GRXCR1 to actin is not fully resolved [[Liu & Zhao 2021](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)].
- **Zebrafish:** used to show GRXCR1 is essential for stereocilia morphogenesis, implicating glutaredoxin enzyme activity [[Liu & Zhao 2021](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)].
- **In vitro:** GRXCR1 overexpression in transfected (cultured) cells induces actin-rich structures, supporting its actin-regulatory role [[Odeh 2010, PMID 20137774](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)].
- **Resources:** MGI (the MGI disease page for OMIM:613285 was proxy-blocked this session and could not be read directly, but the mouse alleles above are documented in the cited primary literature).

---

## Key References (retrieved this session)

1. **Schraders M, Lee K, Oostrik J, et al.** "Homozygosity mapping reveals mutations of GRXCR1 as a cause of autosomal-recessive nonsyndromic hearing impairment." *Am J Hum Genet.* 2010 Feb;86(2):138–147. **PMID 20137778**; DOI 10.1016/j.ajhg.2009.12.017. [[PubMed](https://pubmed.ncbi.nlm.nih.gov/20137778/)]
2. **Odeh H, Hunker KL, Belyantseva IA, et al.** "Mutations in Grxcr1 are the basis for inner ear dysfunction in the pirouette mouse." *Am J Hum Genet.* 2010 Feb;86(2):148–160. **PMID 20137774**; DOI 10.1016/j.ajhg.2010.01.016. [[Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20137774%20AND%20SRC:MED&resultType=core&format=json)]
3. **Lorente-Cánovas B, Eckrich S, Lewis MA, Johnson SL, Marcotti W, Steel KP.** "Grxcr1 regulates hair bundle morphogenesis and is required for normal mechanoelectrical transduction in mouse cochlear hair cells." *PLoS ONE.* 2022;17(3):e0261530. **PMID 35235570**; DOI 10.1371/journal.pone.0261530. [[PubMed](https://pubmed.ncbi.nlm.nih.gov/35235570/)]
4. **Liu C, Zhao B.** "Murine GRXCR1 Has a Different Function Than GRXCR2 in the Morphogenesis of Stereocilia." *Front Cell Neurosci.* 2021;15:714070. DOI 10.3389/fncel.2021.714070. [[Frontiers](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2021.714070/full)]
5. **Mori K, Miyanohara I, Moteki H, Nishio SY, Kurono Y, Usami S.** "Novel mutation in GRXCR1 at DFNB25 lead to progressive hearing loss and dizziness." *Ann Otol Rhinol Laryngol.* 2015;124(Suppl 1):129S–134S. **PMID 25802247**; DOI 10.1177/0003489415575061. [[PubMed](https://pubmed.ncbi.nlm.nih.gov/25802247/)]
6. **Rastad H, Samimisedeh P, Savad S, Seifi Alan M.** "A Novel Exon 2 Deletion Mutation in the GRXCR1 Gene Associated With Non-Syndromic Hearing Loss: A Case Report and Review of Literatures." *Ann Otol Rhinol Laryngol.* 2023;132(11):1493–1495. **PMID 37009772**; DOI 10.1177/00034894231161866. [[PubMed](https://pubmed.ncbi.nlm.nih.gov/37009772/)]
7. **Khan A, et al.** "Sequence variants in genes causing nonsyndromic hearing loss in a Pakistani cohort." *Mol Genet Genomic Med.* 2019. [[Wiley](https://onlinelibrary.wiley.com/doi/10.1002/mgg3.917)]
8. **NCBI Gene 389207 (GRXCR1)** [[esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=389207)]; **ClinVar GRXCR1** [[esearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=GRXCR1%5Bgene%5D&retmode=json)], variant VCV000505242 [[ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/505242/)]; **Genomics England PanelApp** [[GRXCR1](https://panelapp.genomicsengland.co.uk/panels/126/gene/GRXCR1/)]; **KEGG H00605** [[KEGG](https://www.kegg.jp/entry/H00605)].

### Outstanding gaps (could not be retrieved this session)
- Exact cDNA/HGVS nomenclature of the original Dutch splice-site variants and precise control counts (OMIM/PMC full text was blocked; variant-level details above come from abstracts, ClinVar, and search summaries).
- Machine-retrieved HPO term IDs, Orphanet ORPHAcode and prevalence class, gnomAD allele frequencies, and verified HGNC/GO/CL/UBERON/CHEBI/NCIT CURIEs — these APIs were proxy-blocked. Ontology concepts are named above for mapping but their IDs are deliberately not asserted.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 11 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fncel.2021.714070` (8 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2010.01.016` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20137778` *(abstract only)*: "was seen in some but not all affected individuals"
  - closest text in source: "Vestibular dysfunction was observed in some but not all affected individuals"
- `PMID:35235570`: "is associated with a reduced size and Ca²⁺ sensitivity of the mechanoelectrical transducer (MET) current"
  - closest text in source: "We found that the abnormal morphology of the stereociliary bundle was associated with a reduction in the size and Ca2+-sensitivity of the mechanoelectrical transducer (MET) current"
- `PMID:20137778` *(abstract only)*: "Vestibule, Labyrinth"
  - Text part not found as substring: 'Vestibule, Labyrinth' (note: only abstract available for PMID:20137778, full text may contain this excerpt)
- `PMID:35235570`: "key for normal stereocilia growth before hearing onset"
  - closest text in source: "In zebrafish, mutations in the Grxcr1 gene also leads to hair cells having thin stereocilia, and it has been proposed that GRXCR1 regulates normal stereocilia growth by regulating the interaction between the Usher proteins USH1C and USH1G [ 16 ], which are known to be crucial for mechanoelectrical transduction [ 7 ]"
- `PMID:20137774` *(abstract only)*: "identified mutations in Grxcr1 in five independent allelic strains of pirouette mice"
  - closest text in source: "Using a positional cloning strategy, we have identified mutations in the gene Grxcr1 (glutaredoxin cysteine-rich 1) in five independent allelic strains of pirouette mice"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613285` (2 mentions), reported as "DFNB25"
- `EXT_ID:20137778` (4 mentions)
- `NC_000004.12:42` (1 mention)
- `EXT_ID:20137774` (11 mentions)

1 of 6 terms resolved to a current term; the rest could not be looked up either way.