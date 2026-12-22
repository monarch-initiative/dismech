---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T20:37:40.964908'
end_time: '2026-12-04T20:41:11.621860'
duration_seconds: 210.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DYNC1H1-related Complex Cortical Dysplasia
  mondo_id: MONDO:0013805
  category: Mendelian
  causal_genes: DYNC1H1
  omim_id: OMIM:614563
  synonyms: intellectual disability, autosomal dominant 13, with neuronal migration
    defects; intellectual disability, autosomal dominant type 13; DYNC1H1 autosomal
    dominant non-syndromic intellectual disability; DYNC1H1-NDD; DYNC1H1-related neurodevelopmental
    disorder; MRD13; autosomal dominant non-syndromic intellectual disability caused
    by mutation in DYNC1H1; intellectual disability, autosomal dominant 13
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
  - claude-opus-5-5
  web_search_requests: 22
  num_turns: 30
  total_cost_usd: 1.08187145
  session_id: 9b35514f-d67e-4b6d-a3fe-5b4e8b7e8f6e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 44
  retrieval_calls: 42
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 15
  verified: 13
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.133
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 13
  on_topic: 12
  unresolved_references:
  - DOI:10.1136/jmedgenet-2011-100542
  - DOI:10.3389/fneur.2021.733178
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013805
    reported_labels:
    - MONDO
    ontology_label: cortical dysplasia, complex, with other brain malformations 13
  unresolvable_prefixes:
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DYNC1H1-related Complex Cortical Dysplasia
- **MONDO ID:** MONDO:0013805 (if available)
- **Causal gene(s):** DYNC1H1
- **OMIM:** OMIM:614563
- **Synonyms:** intellectual disability, autosomal dominant 13, with neuronal migration defects; intellectual disability, autosomal dominant type 13; DYNC1H1 autosomal dominant non-syndromic intellectual disability; DYNC1H1-NDD; DYNC1H1-related neurodevelopmental disorder; MRD13; autosomal dominant non-syndromic intellectual disability caused by mutation in DYNC1H1; intellectual disability, autosomal dominant 13
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DYNC1H1-related Complex Cortical Dysplasia** covering all of the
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

Fetching full texts is blocked by the proxy, so I'm building the report from targeted web searches. A few more searches on cohorts, identifiers, and models are next.

**Scope:** This report covers the disorder with MONDO:0013805 / OMIM #614563. Its causal gene is **DYNC1H1**, the cytoplasmic dynein 1 heavy chain 1 gene (OMIM gene *600112, chromosome 14q32.31). OMIM now calls this entry "Cortical dysplasia, complex, with other brain malformations 13" (CDCBM13). The older name was "intellectual disability, autosomal dominant 13 (MRD13)". GeneReviews places it within "DYNC1H1-related neurodevelopmental disorder (DYNC1H1-NDD)".

**How the report was built:** Direct fetches of PubMed, PMC, NCBI Bookshelf, OMIM mirrors and E-utilities were all blocked during this session ("proxy refused the connection"). Everything below comes from web-search abstracts and snippets, not full texts. Some things are therefore missing:
- **Quotes** are taken from search snippets of abstracts or summaries. Check them against the original before using them as "exact abstract quotes".
- **PMIDs** are given only where a search returned them. Otherwise the DOI or PMCID is given.
- **Ontology IDs** (HPO, GO, CL, UBERON, NCIT) were not retrieved. Only the term labels are suggested, and each needs an ID lookup before entry.

---

## 1. Disease information

**Overview.** CDCBM13 is an autosomal dominant neurodevelopmental disorder caused by heterozygous, mostly de novo, missense variants in DYNC1H1.
- Typical features are moderate-to-severe intellectual disability (ID) or global developmental delay (DD) and malformations of cortical development (MCD), mainly pachygyria, polymicrogyria (PMG) and nodular heterotopia. Early-onset epilepsy is common.
- MedGen states: "Brain imaging shows variable neuronal migration defects resulting in cortical malformations, including pachygyria. More variable features include early-onset seizures and dysmorphic features." ([MedGen 482832](https://ncbi.nlm.nih.gov/medgen/482832))
- It sits within a continuum with the neuromuscular DYNC1H1 disorders: SMA-LED (spinal muscular atrophy, lower-extremity predominant) and CMT2O (axonal Charcot-Marie-Tooth disease).
- GeneReviews (PMID 38513047) states: "DYNC1H1-NDD manifestations include motor axonal neuropathy and often global developmental delay / intellectual disability, epilepsy, neurobehavioral/psychiatric manifestations, and movement disorders with or without malformations of cortical development and/or microcephaly." ([GeneReviews NBK601997](https://ncbi.nlm.nih.gov/books/NBK601997))

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0013805 | Confirmed via MedGen |
| OMIM (phenotype) | #614563 (CDCBM13) | Confirmed |
| OMIM (gene) | *600112 DYNC1H1 | Confirmed |
| MedGen | 482832 (CUI C3281202) | Confirmed |
| GeneReviews | NBK601997, "DYNC1H1-Related Disorders", PMID 38513047 | Confirmed |
| Orphanet, ICD-10/ICD-11, MeSH | — | Not retrieved; no Orphanet page came up |

**Synonyms:** CDCBM13; MRD13; intellectual disability, autosomal dominant 13, with neuronal migration defects; DYNC1H1-NDD; DYNC1H1-related neurodevelopmental disorder. GeneReviews notes that the older "autosomal dominant intellectual developmental disorder 13" label has been replaced by the DYNC1H1-NDD framework.

**Evidence source:** All of it is aggregated, disease-level literature (case series, cohorts, literature reviews). No EHR-derived data were found.

## 2. Etiology

**Causal factors**
- The cause is genetic: heterozygous germline DYNC1H1 pathogenic variants, almost always missense, mostly de novo.
- **First report:** Willemsen et al. 2012 (J Med Genet 49(3):179–183; doi:10.1136/jmedgenet-2011-100542; PMID not retrieved). They "identified two de novo missense mutations in DYNC1H1 (p.Glu1518Lys and p.His3822Pro) in two patients with severe intellectual disability and variable neuronal migration defects." ([JMG](https://jmg.bmj.com/content/jmedgenet/49/3/179.full.pdf))
- **Poirier et al. 2013** (Nat Genet 45:639–647; **PMID 23603762**) reported eight de novo heterozygous DYNC1H1 mutations in patients with MCD. Its title is "Mutations in TUBG1, DYNC1H1, KIF5C and KIF2A cause malformations of cortical development and microcephaly." ([PubMed](https://pubmed.ncbi.nlm.nih.gov/23603762/))

**Risk factors**
- **Genetic:** The only established risk factor is carrying a DYNC1H1 pathogenic variant. Variants in the stalk and microtubule-binding domain (MTBD) carry the highest MCD risk. Ge et al. 2023 found that "most (95%) patients who carried mutations in the protein stalk or microtubule binding domains exhibited DYNC1H1-related MCD" ([PMC10167015](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10167015/)).
- **Environmental:** None reported.
- **Family history:** Most cases are de novo. Rare families show parent-to-child transmission, including one family with K3241T and a mild phenotype (Poirier 2013, per OMIM summary).

**Protective factors and gene–environment interactions:** None identified in the literature retrieved.

## 3. Phenotypes

Frequencies come from cohort and review abstracts. Exact HPO IDs were not retrieved.

| Phenotype (suggested HPO label) | Type | Onset | Severity / course | Frequency / evidence |
|---|---|---|---|---|
| Intellectual disability; Global developmental delay | Sign/behavioral | Infancy | Moderate–severe; static | Near-universal in CDCBM13. Ge 2023 meta-analysis (129 pts): OR 52.64 for ID/DD with MCD-type variants. Original cases were "moderate to severe" (Poirier 2013) |
| Pachygyria; Lissencephaly | Imaging | Congenital | Variable, often posterior-predominant | Pachygyria is the most common MCD (Ge 2023). 79% of epilepsy patients had MCD, mostly lissencephaly–pachygyria spectrum (Cuccurullo 2024, PMID 38953796) |
| Polymicrogyria; Perisylvian polymicrogyria | Imaging | Congenital | — | Reported (OMIM; Fiorillo 2014 perisylvian/insular PMG-like malformation) |
| Periventricular nodular heterotopia | Imaging | Congenital | — | Reported (OMIM synopsis) |
| Seizure; Infantile spasms; Lennox-Gastaut syndrome; Focal-onset seizure | Sign | Infancy, usually early | Often drug-resistant (~60%) | ~40% of all DYNC1H1 patients have epilepsy. In Cuccurullo 2024 (n=34): IESS 50%; 25% of those evolved to LGS; focal epilepsy 35% |
| Microcephaly | Physical | Congenital/postnatal | Variable | Reported (Poirier 2013 title; GeneReviews). Frequency not retrieved |
| Lower-limb muscle weakness; Spinal muscular atrophy; axonal motor neuropathy | Sign | Congenital/childhood | Slowly progressive or static | GeneReviews: motor axonal neuropathy is part of DYNC1H1-NDD. Combined SMA plus cortical malformation (Fiorillo 2014; Scoto 2015) |
| Movement disorder | Sign | Childhood | Variable | Listed in GeneReviews; frequency not retrieved |
| Behavioral abnormality / Autism | Behavioral | Childhood | Variable | "neurobehavioral/psychiatric manifestations" (GeneReviews) |
| Dysmorphic features | Physical | Congenital | Mild | "more variable" (MedGen) |
| Cardiovascular anomalies | Physical | — | — | <5%, possibly incidental (GeneReviews) |

**Quality of life:** No disease-specific QoL data (EQ-5D, SF-36, PedsQL) were found. The main burden comes from severe ID, drug-resistant epilepsy and impaired mobility (inferred).

## 4. Genetic and molecular information

**Gene**
- DYNC1H1 (OMIM 600112; 14q32.31). This is the motor subunit of cytoplasmic dynein-1, the main minus-end-directed microtubule motor.
- The HGNC ID is commonly given as HGNC:2961. This was not confirmed from an authoritative page in this session.

**Constraint**
- gnomAD pLI 1.00, LOEUF 0.12, DECIPHER HI score 28.69 ([Geisinger DBD](https://dbd.geisingeradmi.org/site/missense-DYNC1H1)).
- Missense Z = 11.0, observed/expected 0.394; loss-of-function o/e 0.05 ([GeneBe](https://genebe.net/gene/hg38/DYNC1H1)).
- Becker et al. 2020 reported domain-specific tolerance, including tolerance of missense variants in the linker domain.

**Variant spectrum**
- Germline heterozygous missense variants predominate.
- Ge 2023 restricted its review to missense variants (129 patients, 43 studies).

**Example variants:** All are de novo unless noted. ClinVar classifications were not retrieved, so classify each case-by-case under ACMG/AMP.

| Variant | Phenotype | Source |
|---|---|---|
| p.Glu1518Lys | Severe ID with migration defect | Willemsen 2012 |
| p.His3822Pro | Severe ID with migration defect | Willemsen 2012 |
| p.Gln1194Arg | Distal SMA plus cortical malformation | Fiorillo 2014, Hum Mutat 35:298–302 |
| p.Glu3048Lys | Distal SMA plus cortical malformation | Fiorillo 2014 |
| p.Lys3336Asn | MCD | Modeled as mouse p.Lys3334Asn (Romero 2023) |
| p.Arg3384Gln | MCD with ID | Modeled in fly as R3370Q ([FlyBase](https://flybase.org/reports/FBal0404605)) |
| p.Arg309His, p.Arg1962His | Recurrent; severe "Class 1" IESS/LGS epilepsy | Cuccurullo 2024 |
| p.Arg292Trp | Refractory epileptic spasms | [PMC8922968](https://pmc.ncbi.nlm.nih.gov/articles/PMC8922968) |
| K3241T (inherited) | Mild ID in one child; mother and other child cognitively normal | Poirier 2013 |

**Genotype–phenotype correlation**
- Tail and dimerization-domain variants lean toward neuromuscular disease (SMA-LED, CMT2).
- Motor, stalk and MTBD variants lean toward MCD with epilepsy (Becker 2020, [PMC7719554](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7719554/); Ge 2023).
- About a third of epilepsy-associated variants are in the stalk.
- Becker 2020 proposed "a novel clinical classification… encompassing a spectrum from DYNC1H1–NMD with an exclusive PNS phenotype to DYNC1H1–NDD with concomitant CNS involvement."

**Functional consequence**
- The pattern is dominant missense with impaired motility, consistent with a dominant-negative or partial loss-of-function effect within the dimeric motor. This is inferred; heterozygous loss of function has not been established as the cause.
- **In vitro:** Hoang et al. 2017 (PNAS; **PMID 28196890**) found that "the vast majority of mutations do not affect the ability of dynein to bind a cargo adaptor but do compromise long-range motion of the motor complex." Variants with the strongest motility defects correlated with MCD severity ([PMC5338514](https://pmc.ncbi.nlm.nih.gov/articles/PMC5338514)).

**Other genetic layers**
- **Somatic vs germline:** Germline. Somatic or mosaic DYNC1H1 MCD was not documented in the sources retrieved.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental information

No environmental, lifestyle or infectious contributors have been described. This section is not applicable.

## 6. Mechanism / pathophysiology

**Causal chain**
1. A heterozygous de novo DYNC1H1 missense variant, usually in the motor, stalk or MTBD region, produces a mutant heavy chain that is incorporated into dimeric dynein-1. This is demonstrated genetically (Poirier 2013; Willemsen 2012).
2. This **leads to** reduced processivity of dynein–dynactin–adaptor complexes (e.g., with BICD2), while adaptor binding is preserved. This is shown in vitro (Hoang 2017, PMID 28196890) and in yeast, where 17 disease mutants were tested (Marzo 2019, [eLife 47246](https://elifesciences.org/articles/47246)).
3. In cortical progenitors, impaired dynein **results in** disorganized radial glia, mispositioned abventricular mitoses, and altered Golgi and mitochondrial morphology. This is shown in mouse (Romero 2023, PMID 36933672).
   - **Branch A, progenitors:** Progenitor dysfunction **leads to** fewer neurons and a smaller brain, i.e., microcephaly. This is shown in mouse: "reduced brain and body size". The link to human microcephaly is inferred.
   - **Branch B, migration:** Defective dynein/LIS1/NDEL1-dependent nucleokinesis, in which dynein "pulls the nucleus toward the centrosome", **leads to** impaired radial neuronal migration and lamination. This is shown in mouse (Romero 2023; Ramos 2024 P3018S knock-in with layer I heterotopia) and supported by LIS1 pathway biology (Tsai, Bremner & Vallee 2007, Nat Neurosci 10:970).
4. Migration and lamination failure **results in** MCD: pachygyria, lissencephaly, PMG and heterotopia. Human imaging confirms this.
5. MCD plus abnormal cortical circuitry **leads to** epilepsy (IESS, LGS, focal) and ID/DD. The circuit-level link is inferred.
   - **Parallel branch, long axons:** Defective retrograde axonal transport in long motor and sensory axons **leads to** motor neuron and axon degeneration, causing SMA-LED-like weakness and neuropathy. This is shown in Loa mice: retrograde transport was "significantly slower" (Hafezparast 2003, Science; [Alzforum](https://alzforum.org/node/37283)).
6. **Severity gradient:** The degree of motor dysfunction tracks the phenotype. Milder defects go with motor neuron disease, more severe defects with developmental brain disorders (Marzo 2019 digest; Hoang 2017).

**Checklist summary**

| Category | Finding |
|---|---|
| Pathways | Dynein–dynactin–adaptor (BICD2) motor complex; LIS1/NDE1/NDEL1 regulation of dynein |
| Cellular processes (suggested GO labels) | Microtubule-based movement; retrograde axonal transport; neuronal migration (nucleokinesis); interkinetic nuclear migration (inferred); mitotic spindle organization; Golgi organization |
| Cell types (suggested CL labels) | Radial glial cell; neural progenitor cell; migrating cortical neuron (cerebral cortex neuron); lower motor neuron; proprioceptive sensory neuron (Loa model) |
| Protein dysfunction | Processivity defect with preserved adaptor binding. A force-sensitive MTBD fly mutant revealed a non-canonical mitotic role (Salvador-Garcia et al., [JCB 2024 e202310022](https://rupress.org/jcb/article/223/10/e202310022/276835/A-force-sensitive-mutation-reveals-a-non-canonical)) |
| Metabolic, immune, epigenetic, omics, single-cell, spatial, CRISPR screens | No disease-specific data retrieved |

## 7. Anatomical structures affected

**Organs and systems**
- **Primary:** Brain, specifically cerebral cortex and white matter. Suggested UBERON labels: cerebral cortex; neocortex; perisylvian/insular cortex.
- **Secondary:** Spinal cord lower motor neurons and peripheral nerve (suggested UBERON labels: spinal cord; peripheral nerve), giving lower-limb weakness. Skeletal muscle is affected secondarily.
- **Body systems:** Nervous, plus musculoskeletal through orthopedic complications.

**Cells:** As listed in Section 6.

**Subcellular** (suggested GO cellular component labels): cytoplasmic dynein complex; microtubule; centrosome; axon; Golgi apparatus; mitochondrion (morphology changes in the mouse model).

**Lateralization:** Malformations are typically bilateral. Perisylvian and insular predominance was reported in Fiorillo 2014. Anterior–posterior gradients were not retrieved.

## 8. Temporal development

- **Onset:** Congenital, since MCD arises prenatally. DD is evident in infancy, and seizures often begin in infancy, half as IESS (Cuccurullo 2024).
- **Course:**
  - The cortical malformation itself is static.
  - Epilepsy can evolve, with IESS progressing to LGS in about 25% of IESS cases.
  - The neuromuscular component is usually slowly progressive or static, as in the SMA-LED literature (inferred from Scoto 2015).
  - The disorder is lifelong.
- **Remission:** Rare. Some cases achieve treatment-induced seizure control (Section 12).
- **Critical period:** Neurogenesis and migration happen during mid-gestation. Infancy is the window for treating spasms (inferred).

## 9. Inheritance and population

| Item | Finding |
|---|---|
| Prevalence / incidence | No prevalence or incidence figures. GeneReviews reports "more than 200 individuals with DYNC1H1-related disorders" (all phenotypes). Becker 2020 reported about 120 published patients |
| Inheritance | Autosomal dominant. "typically caused by a de novo pathogenic variant"; for DYNC1H1-NDD, "almost all… de novo" (GeneReviews) |
| Penetrance and expressivity | Highly variable expressivity. In the inherited K3241T family, only one child had mild ID; mother and sibling were normal (Poirier 2013), suggesting incomplete penetrance for some variants |
| Anticipation, founder effects, consanguinity | None reported |
| Germline mosaicism | Not specifically documented for DYNC1H1 in sources retrieved. Counseling should cover the general recurrence risk from parental germline mosaicism |
| Carrier frequency | Not applicable (dominant) |
| Populations, geography, sex ratio | Reported worldwide (European, Chinese and other cohorts). No population enrichment or sex bias reported |

## 10. Diagnostics

- **Imaging:** Brain MRI showing pachygyria or lissencephaly, PMG, or heterotopia, often with microcephaly, should prompt testing.
- **EEG:** Hypsarrhythmia or IESS patterns, and slow spike-wave in LGS evolution.
- **EMG and nerve conduction:** Can document motor axonal neuropathy or anterior horn involvement.
- **Laboratory:** No biochemical biomarker. Laboratory tests serve only to exclude other causes.
- **Genetic testing:**
  - Exome or genome sequencing, or MCD/epilepsy/ID multigene panels that include DYNC1H1, are the main approaches.
  - Trio analysis helps establish de novo status.
  - Exome sequencing was the discovery method (Willemsen 2012; Poirier 2013).
  - Chromosomal microarray (CMA), karyotype, FISH, mtDNA and repeat-expansion testing have no role except in the differential diagnosis.
- **RNA, proteomic and other omics diagnostics:** None established.
- **Clinical criteria:** No formal criteria exist. Diagnosis rests on a heterozygous pathogenic or likely pathogenic DYNC1H1 variant with a compatible phenotype (GeneReviews).
- **Differential diagnosis:** Other tubulinopathy and MCD genes are the main alternatives: TUBA1A, TUBB2B, TUBB3, TUBG1, KIF2A, KIF5C (Poirier 2013), LIS1/PAFAH1B1, NDE1 and NDEL1. Also consider BICD2-related SMA-LED2, SMN1 SMA, and CMT2 genes.
- **Screening:** No newborn or carrier screening applies.

## 11. Outcome and prognosis

- **Survival:** No survival or life-expectancy data were retrieved.
- **Morbidity:**
  - About 60% of DYNC1H1 epilepsy is drug-resistant.
  - Cuccurullo 2024 defined three classes: (1) drug-resistant IESS ± LGS; (2) DEE other than IESS/LGS; (3) milder focal or genetic generalized epilepsy.
  - Complications include severe ID, motor disability and orthopedic problems.
- **Prognostic factors:**
  - Stalk-domain variants and recurrent p.Arg309His or p.Arg1962His predict the severe Class 1 course.
  - Motor/stalk/MTBD location predicts MCD.
  - Tail and dimerization-domain location predicts a predominantly neuromuscular course (Becker 2020; Ge 2023).
- **QoL instruments:** No data.

## 12. Treatment

There is no disease-modifying therapy. Management is symptomatic and multidisciplinary, involving pediatric neurology, developmental pediatrics and orthopedics (GeneReviews).

**Antiseizure treatment** (suggested NCIT labels: antiepileptic agent; ketogenic diet)
- **Vigabatrin:** In a Chinese series of five patients with IESS, one was controlled on vigabatrin for 4 years and one on vigabatrin plus steroids for 1.5 years. Three remained refractory ([Front Neurol 2021](https://www.frontiersin.org/articles/10.3389/fneur.2021.733178/pdf)).
- **Ketogenic diet:**
  - A 2025 case became seizure-free for over 2 years after ACTH, vigabatrin and clobazam had failed ([Epilepsy Behav Rep 2025](https://doaj.org/article/3589bb2298664aadb246827af58ba901)).
  - Another 2025 report also describes marked control ([PMC12263014](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12263014/)).
  - Not every patient responds. One p.Arg292Trp case was refractory to multiple antiseizure drugs, steroids, ketogenic diet and VNS ([PMC8922968](https://pmc.ncbi.nlm.nih.gov/articles/PMC8922968)).
- **Other options:** ACTH/steroids and vagus nerve stimulation have been tried, with no DYNC1H1-specific response rates. Epilepsy surgery is rarely applicable given diffuse MCD (inferred).

**Rehabilitation and supportive care:** Physical, occupational and speech therapy; orthotics and orthopedic surgery for lower-limb weakness and contractures; developmental and educational support.

**Pharmacogenomics:** None identified.

**Gene, ASO and other targeted therapies; clinical trials:** None found. No NCT trials specific to DYNC1H1 were identified. The compensatory mutations that rescued two yeast mutants (Marzo 2019) are a proof of concept only.

**Response rates:** Not available beyond case-level data.

## 13. Prevention

- **Primary:** Not applicable, since most cases are de novo.
- **Genetic counseling:**
  - After a de novo result, sibling recurrence risk is low but above the general population because of possible parental germline mosaicism.
  - An affected individual has a 50% risk of transmission.
  - Prenatal or preimplantation testing is possible once the familial variant is known (standard AD counseling; GeneReviews).
- **Tertiary:** Early recognition and treatment of IESS; orthopedic and neuromuscular surveillance.
- **Vaccines, public-health and environmental measures:** Not applicable.

## 14. Other species and natural disease

- **Animal disease:** No naturally occurring animal disease was found. OMIA was not retrieved.
- **Orthologs:**
  - Mouse Dync1h1. ENU alleles Loa (F580Y), Cra1 (Y1055C) and Swl give dominant motor or sensory neuropathy.
  - Drosophila Dhc64C ([FlyBase](https://flybase.org/reports/FBhh0001596)).
  - Budding yeast Dyn1 (Marzo 2019).
  - NCBI Gene and Taxon IDs were not retrieved.
- **Conservation:** The motor domain is highly conserved, which allows patient variants to be modeled in yeast and flies.
- **Zoonotic potential:** Not applicable.

## 15. Model organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| Dync1h1 p.Lys3334Asn/+ knock-in mouse (human K3336N; MGI allele record possibly MGI:7641512, unverified) | Knock-in | Smaller brain and body, disorganized radial glia, abventricular mitoses, abnormal migration and lamination. **Best match for the cortical phenotype** | Romero 2023, Neurobiol Dis 180:106085, PMID 36933672 |
| Dync1h1 P3018S knock-in mouse | Knock-in | Neocortical migration abnormalities with layer I heterotopia; motor deficits | Ramos 2024, Neurobiol Dis ([DOAJ](https://doaj.org/article/6c07a9ad44774ed0968d3018b7640dc1)) |
| Loa (F580Y), Cra1 (Y1055C), Swl | ENU missense mice | Progressive motor neuron disease and proprioceptive neuropathy; retrograde transport defect. Models SMA-LED/CMT more than MCD | Hafezparast 2003, Science |
| Dhc64C CRISPR knock-ins (6 patient-analog variants, e.g., R3370Q) | Drosophila | Neuronal cargo-trafficking defects, synaptic vesicle accumulation, bristle defects, mitotic arrest | Salvador-Garcia et al., JCB 2024 |
| Yeast dynein (17 variants) | Yeast | Motility defects; severity correlates with disease class | Marzo 2019 eLife |
| Recombinant human dynein–dynactin–BICD2N single-molecule assay | In vitro | Processivity defects | Hoang 2017, PMID 28196890 |

**Limitations:** Mice are lissencephalic, so pachygyria and PMG cannot be fully reproduced. Epilepsy has not been well characterized in these models. No patient iPSC or cortical-organoid DYNC1H1 MCD studies were retrieved in this session.

**Resources:** MGI, FlyBase, SGD.

---

### Gaps to fill before database entry
- PMIDs for Willemsen 2012 (doi:10.1136/jmedgenet-2011-100542), Scoto 2015 (PMC4336105), Becker 2020 (PMC7719554; possibly PMID 32656949, unverified), Ge 2023 (PMC10167015), Fiorillo 2014 (possibly PMID 24307404, unverified) and Hafezparast 2003.
- Orphanet, ICD and MeSH codes.
- ClinVar classifications. ClinGen has only an incomplete draft curation; no final validity call was found ([ClinGen worksheet](https://broadinstitute.atlassian.net/wiki/x/AYCj4Q)).
- All HPO, GO, CL, UBERON and NCIT identifiers.
- Exact verbatim abstract quotes, once PubMed is reachable.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1136/jmedgenet-2011-100542` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.3389/fneur.2021.733178` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013805` (2 mentions) - the report calls it "MONDO"; MONDO calls it **cortical dysplasia, complex, with other brain malformations 13**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.