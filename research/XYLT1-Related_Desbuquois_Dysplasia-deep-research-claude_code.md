---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T08:54:13.622686'
end_time: '2026-12-18T08:59:13.047353'
duration_seconds: 299.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: XYLT1-Related Desbuquois Dysplasia
  mondo_id: MONDO:0014343
  category: Mendelian
  causal_genes: XYLT1
  omim_id: OMIM:615777
  synonyms: Desbuquois dysplasia type 2; Baratela-Scott syndrome; Desbuquois dysplasia
    caused by mutation in XYLT1; XYLT1 Desbuquois dysplasia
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
  web_search_requests: 18
  num_turns: 27
  total_cost_usd: 1.2969151499999998
  session_id: ee07c975-86b6-43cc-ac31-7a684b0b80bb
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 142
  retrieval_calls: 139
  assistant_text_blocks: 3
citation_count: 18
reference_validation:
  total_references: 21
  verified: 8
  not_found: 3
  unverifiable: 10
  confabulation_rate: 0.273
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37296099
  quotes_not_checkable: 2
  relevance_assessed: 8
  on_topic: 8
  unresolved_references:
  - DOI:10.1038/jhg.2016.30
  - DOI:10.1038/jhg.2016.143
  - DOI:10.1186/s12887-022-03132-5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 69
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 48
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: CL:0000057
    reported_labels:
    - fibroblast; patient cell studies
    ontology_label: fibroblast
  - term_id: CL:0000062
    reported_labels:
    - osteoblast; early perichondral bone in zebrafish
    ontology_label: osteoblast
  not_configured: 1
  not_configured_terms:
  - ORPHA:1425
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** XYLT1-Related Desbuquois Dysplasia
- **MONDO ID:** MONDO:0014343 (if available)
- **Causal gene(s):** XYLT1
- **OMIM:** OMIM:615777
- **Synonyms:** Desbuquois dysplasia type 2; Baratela-Scott syndrome; Desbuquois dysplasia caused by mutation in XYLT1; XYLT1 Desbuquois dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **XYLT1-Related Desbuquois Dysplasia** covering all of the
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

Gathering sources now. I've confirmed the key papers on how XYLT1 was linked to this disease, the repeat expansion and the mouse model, and I'm getting identifiers and clinical case series next.

Searches are mostly done; PubMed and PMC can't be opened from here, so I'm relying on search snippets. Two more lookups, then I'll write the report.

# XYLT1-Related Desbuquois Dysplasia (Desbuquois Dysplasia 2 / Baratela-Scott Syndrome): Research Report

**Scope and caveats**

- **Which disease this covers.** This report covers MONDO:0014343 (Desbuquois dysplasia 2) / OMIM 615777, which is caused by biallelic variants in **XYLT1** (HGNC:15516, "protein xylosyltransferase 1"). In MONDO, "Baratela-Scott syndrome" is an exact synonym of this entry, so the two names are treated as one disorder here.
- **How the sources were read.** PubMed, PMC, Europe PMC and publisher pages could not be opened directly from this environment. They returned a bot-check page (HTTP 203), HTTP 503, or a proxy refusal.
  - All literature claims below come from abstract and full-text excerpts returned by web search.
  - PMIDs are given only where a retrieved record showed them.
  - Text in quotation marks is abstract wording as relayed by the search results. Before using any quote as an "exact abstract quote" in the knowledge base, check it against PubMed.
- **Ontology terms.** All ontology IDs were checked in EBI OLS4 during this session.

---

## 1. Disease Information

**Overview.** Desbuquois dysplasia type 2 (DBQD2) is an autosomal recessive skeletal dysplasia (a bone-growth disorder).
- **Core features:** severe growth retardation before and after birth, dislocations of large joints, joint laxity, and a flat face with prominent eyes.
- **Radiographic features:** a "monkey wrench" (Swedish-key) shape of the proximal femur, epiphyseal dysplasia, knee dislocation and advanced carpal bone age ([Bui et al. 2014, PMID 24581741](https://pubmed.ncbi.nlm.nih.gov/24581741/); [MedGen C4014294](https://ncbi.nlm.nih.gov/medgen/C4014294)).
- **How it differs from type 1:** Desbuquois dysplasia was split into DBQD1 (MIM 251450, mostly CANT1-related) and DBQD2 (MIM 615777) by the presence or absence of characteristic hand abnormalities ([Bui 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3951945)).

**Baratela-Scott syndrome (BSS).** BSS was first described in 2012 as "a newly recognized syndrome with characteristic facial features, skeletal dysplasia, and developmental delay." That series had seven males from six families, and the authors first suspected X-linked inheritance ([Baratela Wagner et al. 2012, PMID 22711505](https://zendy.io/title/10.1002/ajmg.a.35445)). Later work showed it is XYLT1-related and autosomal recessive ([LaCroix et al. 2019, PMID 30554721](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323552)).

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0014343 (Desbuquois dysplasia 2) | Parent: MONDO:0015426 (Desbuquois dysplasia) |
| OMIM (phenotype) | 615777 | |
| OMIM (gene) | 608124 (XYLT1) | XYLT1 maps to 16p12.3 ([MedGen](https://ncbi.nlm.nih.gov/medgen/C4014294)) |
| MedGen | C4014294 | |
| Orphanet | ORPHA:1425 (Desbuquois dysplasia, umbrella entry) | GARD maps ORPHA:1425 to OMIM 251450 ([GARD](https://rarediseases.info.nih.gov/assets/singles/1818.json)). No separate Orphanet entry for the XYLT1 form was found. |
| ICD-10 / ICD-11 / MeSH | Not retrieved | |
| HGNC | HGNC:15516 (XYLT1) | |

**Synonyms:** Desbuquois dysplasia type 2; DBQD2; Baratela-Scott syndrome (BSS); XYLT1-related Desbuquois dysplasia; Desbuquois dysplasia caused by mutation in XYLT1.

**Evidence base:** The data are aggregated from case reports and case series (individual patients summarised at disease level). There are no EHR cohorts or registries.

## 2. Etiology

**Cause.** The disease is fully genetic. It is caused by biallelic loss-of-function or hypomorphic (partial-function) variants in XYLT1, either homozygous or compound heterozygous. There are two kinds of disease allele:

1. **Sequence variants.** These include missense, nonsense, frameshift and splice variants. They were first found by exome sequencing in consanguineous families: "five distinct homozygous xylosyltransferase 1 (XYLT1) mutations in seven DBQD type 2 subjects from six consanguineous families" ([PMID 24581741](https://pubmed.ncbi.nlm.nih.gov/24581741/)).
2. **A non-coding GGC repeat expansion in the XYLT1 promoter.** The expansion causes methylation of exon 1 and silencing of that allele.
   - LaCroix et al. found it in 8 of 10 BSS families. "The hypermethylated allele accounts for 50% of disease alleles in our cohort and is not present in 130 control subjects" ([PMID 30554721](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323552)).
   - When a sequence variant or deletion was also present, the methylated allele was always in trans (on the other chromosome copy). Both alleles were methylated in patients with no sequence variant.

**Risk factors**
- **Genetic:** Biallelic XYLT1 pathogenic alleles.
- **Parental consanguinity:** This is a major risk factor. All index families in Bui 2014 were consanguineous. The Piwar 2024 review of 111 Desbuquois dysplasia cases (all types) reported "about 60%" parental consanguinity ([PMID 39273648](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11395126/)).
- **Environmental:** None are known.

**Protective factors and gene–environment interactions:** None are reported. No protective variants or modifier alleles are known.

## 3. Phenotypes

**Sources for this section:** Bui 2014; Baratela Wagner 2012; Schreml 2014; Jamsheer 2016; Rajabi 2022; MedGen. Reliable per-feature frequencies are not available. Values are qualitative unless stated otherwise.

| Phenotype | HPO | Onset / course | Frequency / source |
|---|---|---|---|
| Prenatal and postnatal growth retardation; short stature | HP:0004322 (Short stature); HP:0003498 (Disproportionate short stature) | Prenatal (femur below the 3rd centile at 18 weeks in one fetus); lifelong | Core feature (MedGen; Rajabi 2022) |
| Short long bones / micromelia | HP:0003026 (Short long bone); HP:0002983 (Micromelia) | Prenatal | Rajabi 2022 (BMC Pediatr, PMC8790879) |
| Dislocations of large joints (hip, knee, elbow) | HP:0002827 (Hip dislocation); HP:0003042 (Elbow dislocation) | Congenital | Core feature (MedGen; Bui 2014) |
| Patellar dislocation | HP:0002999 (Patellar dislocation) | Childhood | BSS series (PMID 22711505) |
| Joint laxity | HP:0001382 (Joint hypermobility); HP:0002761 (Generalized joint hypermobility) | Congenital | Core feature (MedGen) |
| Flat face / midface retrusion; prominent eyes | HP:0012368 (Flat face); HP:0011800 (Midface retrusion); HP:0000520 (Proptosis) | Congenital | DBQD2 (MedGen) and BSS (PMID 22711505) |
| Cleft palate / bifid uvula | HP:0000175 (Cleft palate); HP:0000193 (Bifid uvula) | Congenital | BSS (PMID 22711505) |
| Synophrys | HP:0000664 (Synophrys) | Congenital | BSS (PMID 22711505) |
| Developmental delay / intellectual disability | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | Preschool onset, with short attention span | 7/7 in the original BSS series ("all of the patients demonstrated pre-school onset of a cognitive developmental delay"). Moderate ID in the Schreml family ([PMID 23982343](https://kups.ub.uni-koeln.de/45224)). |
| Platyspondyly | HP:0000926 (Platyspondyly) | Childhood | BSS (PMID 22711505) |
| Short femoral neck; "monkey-wrench" proximal femur | HP:0100864 (Short femoral neck); HP:6000816 (Prominent lesser trochanter) | Childhood | Radiographic hallmark (Bui 2014) |
| Shallow acetabular roof | HP:0003180 (Flat acetabular roof) | Childhood | BSS (PMID 22711505) |
| Brachymetacarpalia / stub thumbs | HP:0001156 (Brachydactyly) | Congenital | BSS. Typical DBQD1 hand changes are absent by definition. |
| Advanced carpal ossification | HP:0004233 (Advanced ossification of carpal bones) | Childhood | Bui 2014 |
| Kyphoscoliosis | HP:0002751 (Kyphoscoliosis) | Childhood, progressive | Not retrieved for this XYLT1 cohort |
| Altered fat distribution / obesity | HP:0001513 (Obesity) | Childhood | Schreml 2014 (2 sibs) |
| GH/IGF-1 deficiency | — (no verified HPO term) | Childhood | 1 Polish patient ([Jamsheer 2016, doi:10.1038/jhg.2016.30](https://www.nature.com/articles/jhg201630)) |

**Quality of life:** No EQ-5D, SF-36 or other QoL instrument data were found. The expected impact comes from short stature, joint instability and dislocations (mobility), and intellectual disability (education and independence).

## 4. Genetic / Molecular Information

**Gene:** XYLT1 (HGNC:15516; OMIM 608124; 16p12.3). It encodes xylosyltransferase I (XT-I), which "catalyzes the very first step in proteoglycan (PG) biosynthesis" ([Bui 2014](https://pubmed.ncbi.nlm.nih.gov/24581741/)).

**Reported variants (examples)**

| Variant | Type | Zygosity | Source |
|---|---|---|---|
| c.1441C>T, p.(Arg481Trp) | Missense in the putative catalytic domain; hypofunctional; absent from >13,000 EVS alleles | Homozygous (Turkish family) | Schreml 2014, PMID 23982343 |
| 5 distinct variants (4 predicted LoF) | Missense and LoF | Homozygous | Bui 2014, PMID 24581741 |
| c.595C>T p.(Gln199\*) + c.1651C>T p.(Arg551Cys) | Nonsense + missense | Compound heterozygous | Jamsheer 2016, J Hum Genet 61:577 |
| c.2169dupA | Frameshift in the catalytic domain | Homozygous | Al-Jezawi 2017, [PMID 28462984](https://pubmed.ncbi.nlm.nih.gov/28462984) |
| c.742G>A p.(Glu248Lys) + c.1537C>A p.(Leu513Met) | Missense | Compound heterozygous (fetus) | Rajabi 2022, BMC Pediatr (PMC8790879) |
| Promoter GGC repeat expansion with exon 1 hypermethylation | Non-coding repeat expansion (epigenetic silencing) | Homozygous, or in trans with an SNV or deletion | LaCroix 2019, PMID 30554721 |
| Novel and recurrent variants in 2 Turkish families | — | Homozygous | Guo 2017, J Hum Genet 62:447 ([doi:10.1038/jhg.2016.143](https://www.nature.com/articles/jhg2016143)) |

**Repeat size ranges.** LaCroix 2019 reports normal alleles of about 9–20 GGC repeats. Its tables give pathogenic sizes of about 120–800 repeats, with a lower-bound threshold of about >72 in another table ([PMC6323552](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323552)).

**Classification and evidence curation**
- ClinVar classifications for individual variants were not retrieved.
- Genomics England PanelApp rates XYLT1 green (high evidence) for biallelic DBQD2 and notes at least 10 patients from at least 8 families with the GGC expansion ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/309/gene/XYLT1/)).

**Functional consequence:** Loss of function or hypomorphic alleles.
- XYLT1 transcripts were sharply reduced in fibroblasts from two patients, with lower proteoglycan content (Bui 2014).
- p.Arg481Trp alters Golgi localization and changes decorin glycosylation (Schreml 2014).
- Missense and frameshift mutants are retained in the ER (Al-Jezawi 2017).
- Expression of the methylated allele is severely reduced in fibroblasts (LaCroix 2019).

**Other genetic questions**
- **Allele frequency:** All variants are rare. gnomAD frequencies were not retrieved. The repeat expansion was absent from 130 controls.
- **Origin:** Germline only. No somatic data exist.
- **Modifier genes:** None reported.
- **Epigenetics:** Exon 1 and 5′UTR CpG hypermethylation linked to the GGC expansion is a core disease mechanism, not a secondary marker. Targeted long-read sequencing can detect the expansion and its methylation on the same read ([AJHG 2021 figure, PMC8387463](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387463/figure/fig1)).
- **Chromosomal abnormalities:** LaCroix 2019 found intragenic or larger deletions in trans with the expansion. No other cytogenetic abnormalities are reported.

## 5. Environmental Information

None. There are no environmental, lifestyle or infectious causes. The disorder is purely Mendelian.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic XYLT1 lesions — LoF/missense SNVs, frameshifts, or a promoter GGC expansion causing exon 1 hypermethylation and **transcriptional silencing** — **lead to** loss or deep reduction of XT-I activity. This is shown in patient fibroblasts and by the methylated-allele expression data (Bui 2014; LaCroix 2019).
   - **Branch A:** Missense or frameshift mutants are mislocalized (ER retention or abnormal Golgi distribution), so they **fail to reach** their Golgi site of action (Schreml 2014; Al-Jezawi 2017; in vitro).
   - **Branch B:** Null and expansion alleles **result in** reduced mRNA.
2. Loss of XT-I **leads to** failure of the first step in glycosaminoglycan (GAG) linker formation: xylose is not transferred from UDP-xylose onto core-protein serines. This defect **results in** fewer and/or shorter chondroitin, dermatan and heparan sulfate chains on proteoglycans. This is shown as reduced proteoglycan in patient fibroblasts, altered decorin glycosylation, and in mouse growth plate.
3. Proteoglycan-poor cartilage extracellular matrix **leads to** premature chondrocyte maturation and hypertrophy, plus disorganized columns and collagen fibres in the growth plate. This is shown in mice and zebrafish.
   - Taieb 2023 found that loss of XylT-I "induces a hypertrophic phenotype in chondrocytes" with "reduced collagen fiber arrangement" ([PMID 37296099](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10256685/)).
   - In pug mice, premature maturation came before changes in Ihh and Fgf signalling ([Mis 2014, PMID 24161523](https://pmc.ncbi.nlm.nih.gov/articles/PMC3895954)).
   - In zebrafish, cartilage matrix PGs "control timing of endochondral ossification by inhibiting chondrocyte maturation." Early perichondral bone is Ihh-dependent and is suppressed by an *ihha* mutation ([Eames 2011, PLoS Genet, PMC3161922](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3161922/)).
4. Abnormal endochondral ossification **results in** short long bones, prenatal-onset short stature, epiphyseal and metaphyseal dysplasia, platyspondyly and an abnormal proximal femur. That this explains the human features is inferred from the animal models.
5. Defective PG-rich connective tissue (ligament, joint capsule, skin) **is thought to lead to** joint laxity and large-joint dislocations. This step is inferred by analogy with other linkeropathies and was not directly shown for XYLT1.
6. Loss of PGs outside the skeleton, including heparan sulfate PGs in brain development, **is presumed to lead to** cleft palate, facial dysmorphism and developmental delay or intellectual disability. This step is inferred; no direct mechanistic data were found.

**Checklist coverage**
- **Pathway:** proteoglycan and GAG linker biosynthesis (Golgi). Downstream, Ihh-dependent timing of chondrocyte maturation.
- **GO terms:** GO:0030158 (protein xylosyltransferase activity); GO:0006024 (glycosaminoglycan biosynthetic process); GO:0050650 (chondroitin sulfate proteoglycan biosynthetic process); GO:0015012 (heparan sulfate proteoglycan biosynthetic process); GO:0002062 (chondrocyte differentiation); GO:0003415 (chondrocyte hypertrophy); GO:0001958 (endochondral ossification); GO:0031012 (extracellular matrix).
- **CHEBI terms:** CHEBI:65327 (D-xylose); CHEBI:16082 (UDP-alpha-D-xylose); CHEBI:37396 (proteoglycan); CHEBI:18085 (glycosaminoglycan); CHEBI:37397 (chondroitin sulfate); CHEBI:28815 (heparan sulfate); CHEBI:18376 (dermatan sulfate).
- **Cell types:** CL:0000138 (chondrocyte); CL:0000743 (hypertrophic chondrocyte); CL:0000744 (columnar chondrocyte); CL:0020022 (prehypertrophic chondrocyte); CL:0000057 (fibroblast; patient cell studies); CL:0000062 (osteoblast; early perichondral bone in zebrafish).
- **Immune involvement:** None known.
- **Omics:** No transcriptomic, proteomic, metabolomic or single-cell data were found. An in vitro study of XYLT1-deficient human mesenchymal stem cells exists ([PMC12347940](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12347940/)), but its details were not retrieved.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0001434 (skeletal system); UBERON:0004129 (growth plate cartilage); UBERON:0002418 (cartilage tissue); UBERON:0000981 (femur); UBERON:0001486 (hip joint); UBERON:0001485 (knee joint); UBERON:0001130 (vertebral column); UBERON:0010996 (articular cartilage of joint).
- **Secondary:** craniofacial structures (palate, midface) and the central nervous system (cognition).
- **Subcellular:** GO:0000139 (Golgi membrane) and GO:0032580 (Golgi cisterna membrane) are the normal sites of XT-I. GO:0005789 (endoplasmic reticulum membrane) is where mutant protein is retained.
- **Laterality:** Bilateral and symmetric skeletal involvement is typical.

## 8. Temporal Development

- **Onset:** Congenital, and prenatal. Short limb bones were seen on ultrasound at 18 weeks (Rajabi 2022). Developmental delay is evident before school age.
- **Course:** Chronic and lifelong. Growth failure persists, and skeletal and spinal deformities are expected to progress with growth. No natural-history study or staging exists.
- **Remission:** None.
- **Critical periods:** The fetal and childhood growth-plate period, and early childhood for developmental intervention and orthopaedic management of dislocations.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (HP:0000007, Autosomal recessive inheritance). BSS was initially thought to be X-linked, but this was revised.
- **Penetrance and expressivity:** Biallelic disease appears fully penetrant. Expressivity is variable, ranging from the classic DBQD2 picture to BSS (with more prominent intellectual disability and facial features) to the milder Schreml short-stature phenotype.
- **Anticipation, mosaicism and founder effects:** No anticipation has been described, and repeat-length instability between generations was not assessed in the sources retrieved. Neither germline mosaicism nor a founder variant has been documented.
- **Consanguinity:** Prominent (see Section 2).
- **Prevalence:** Unknown. Fewer than 30 molecularly proven DBQD2 patients had been reported by about 2022 ([context in PMC8680350](https://pmc.ncbi.nlm.nih.gov/articles/PMC8680350/table/T1)). The 2024 review counted 39 DBQD2 case reports, but these are not all XYLT1-related ([PMID 39273648](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11395126/)).
- **Populations:** Cases are reported from France and other European countries, Turkey, Poland, the UAE/Arab populations, Iran and North America. Carrier frequency is unknown.
- **Sex ratio:** Both sexes are affected. The male predominance in the 2012 BSS series reflects how that cohort was assembled.

## 10. Diagnostics

**Imaging**
- Skeletal survey showing the proximal femur "monkey wrench" appearance, short femoral necks, a flat acetabular roof, advanced carpal age, platyspondyly and epiphyseal or metaphyseal changes.
- Prenatal ultrasound showing short long bones.

**Genetic testing**
1. Start with exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing) or a skeletal dysplasia panel containing XYLT1 (for example, Genomics England PanelApp panel 309).
2. **Key pitfall:** standard ES/GS short-read pipelines often miss the GC-rich promoter GGC expansion. Only 2 of 10 BSS families were solved by standard sequencing (LaCroix 2019).
3. If one or no XYLT1 variant is found and the phenotype fits, add:
   - methylation testing of XYLT1 exon 1 (bisulfite or methylation-specific assays);
   - Southern blot;
   - repeat-expansion analysis of genome data;
   - targeted or long-read sequencing, which captures both the repeat size and its methylation.
4. CMA or deletion analysis can identify deletions in trans with the expansion.

**Laboratory:** There is no routine biochemical biomarker. In research, patient fibroblasts show reduced proteoglycan and GAG synthesis. GH and IGF-1 should be tested if growth failure is disproportionate (Jamsheer 2016).

**Differential diagnosis**
- DBQD1 and the Kim variant (CANT1), which have hand abnormalities.
- Other "linkeropathies": B3GAT3, B4GALT7 and B3GALT6-related disorders. These overlap in joint laxity and dislocation, and Ehlers-Danlos-like features are typical of the B3GAT3 and B4GALT7 forms.
- Larsen syndrome (FLNB).
- Pseudodiastrophic dysplasia.
- Spondyloepiphyseal dysplasia with joint laxity.

**Screening:** No newborn or population screening exists. Cascade carrier testing is possible once the familial variants are known.

## 11. Outcome / Prognosis

There are no survival, life-expectancy or QoL data specific to XYLT1.
- **Pregnancy:** Prenatal detection has led to termination (Rajabi 2022).
- **Morbidity:** Severe short stature, joint dislocations needing orthopaedic care, spinal deformity, and intellectual disability.
- **Lethality:** Perinatal lethality (for example, from respiratory problems) is described for Desbuquois dysplasia in general, but was not confirmed for XYLT1 cases in the sources retrieved.
- **Prognostic factors:** Genotype–phenotype data are limited. Hypomorphic missense alleles such as p.Arg481Trp may give milder disease (Schreml 2014; inferred).

## 12. Treatment

There is no disease-specific or disease-modifying therapy, and no clinical trials were found. Management is supportive and multidisciplinary:
- **Orthopaedics** for dislocations and spine: NCIT:C16186 (Orthopedic Surgical Procedure); NCIT:C157986 (Spinal Fusion).
- **Rehabilitation:** NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy).
- **Education:** developmental and educational support, NCIT:C159269 (Special Education).
- **Cleft palate repair.**
- **Endocrine evaluation.** GH therapy has been considered only where GH deficiency is documented (Jamsheer 2016); its outcome was not retrieved.
- **Counselling:** NCIT:C15240 (Genetic Counseling).

Gene, RNA and cell therapies: none. Pharmacogenomics: not applicable.

## 13. Prevention

- **Primary prevention:** genetic counselling (25% recurrence risk for carrier couples), carrier testing of relatives, and prenatal or preimplantation genetic diagnosis when familial variants are known. If the expansion is the familial allele, the test must be able to detect it.
- **Secondary prevention:** prenatal ultrasound detection of short long bones (Rajabi 2022) and early molecular diagnosis.
- **Tertiary prevention:** orthopaedic surveillance for dislocation and scoliosis, and early developmental intervention.
- **Vaccination, behavioural and public-health measures:** not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring XYLT1 disease in animals was found; OMIA was not checked.
- The XYLT1 pathway is conserved in NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio), where it controls the timing of chondrocyte maturation. This shows the mechanism is conserved across vertebrates.
- No zoonotic aspect.

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| ***pug* mouse** (Xylt1 missense, ENU) | Hypomorphic forward-genetic allele | Recessive dwarfism. Skeleton patterned normally but about 20% shorter. Reduced Xylt1 activity, altered localization and less GAG. Premature chondrocyte maturation before Ihh and Fgf changes. | Mis 2014, PMID 24161523 |
| **Xylt1 global and chondrocyte-targeted KO mice** | Knockout / conditional knockout | PG loss mainly in resting and proliferative zones. Accelerated hypertrophy, disrupted columns and collagen disorganization. | Taieb 2023, PMID 37296099 |
| **Zebrafish *xylt1* b1128** | ENU mutant | Less Alcian-blue cartilage matrix, less chondroitin sulfate PG, early perichondral bone (Ihh-dependent) | Eames 2011, PLoS Genet 7:e1002246 (ZFIN ZDB-PUB-110914-16) |
| **Patient fibroblasts; transfected HeLa cells** | In vitro | Reduced PG and transcript levels; mutant ER retention | Bui 2014; Al-Jezawi 2017 |

**Limitations:** The models reproduce the growth-plate and short-stature features well. Joint dislocation, cleft palate and neurodevelopmental features are poorly characterised in them. No model carries the GGC repeat expansion or methylation-based silencing.

**Resources:** MGI (Xylt1 alleles) and ZFIN.

---

### Key references (as retrieved)

- Baratela Wagner WA et al. *Am J Med Genet A* 2012;158A:1865–76. PMID 22711505.
- Schreml J et al. *Hum Genet* 2014;133:29–39. PMID 23982343.
- Bui C et al. *Am J Hum Genet* 2014;94:405–14. PMID 24581741.
- Mis EK et al. *Dev Biol* 2014;385:67–82. PMID 24161523.
- Eames BF et al. *PLoS Genet* 2011;7:e1002246. PMC3161922 (PMID not retrieved).
- Jamsheer A et al. *J Hum Genet* 2016;61:577–83. doi:10.1038/jhg.2016.30 (PMID not retrieved).
- Guo L et al. *J Hum Genet* 2017;62:447–51. doi:10.1038/jhg.2016.143. The PMID is likely 27881841, but that is inferred from a search link and not confirmed.
- Al-Jezawi NK et al. *Am J Med Genet A* 2017. PMID 28462984.
- LaCroix AJ et al. *Am J Hum Genet* 2019;104:35–44. PMID 30554721.
- Rajabi F et al. *BMC Pediatr* 2022. doi:10.1186/s12887-022-03132-5; PMC8790879.
- Taieb M et al. *Cell Death Dis* 2023;14:355. PMID 37296099.
- Piwar K et al. *Int J Mol Sci* 2024;25:9700. PMID 39273648.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 10 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 8 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/jhg.2016.30` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/jhg.2016.143` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1186/s12887-022-03132-5` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37296099`: "reduced collagen fiber arrangement"
  - Text part not found as substring: 'reduced collagen fiber arrangement'

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC6323552`: "The hypermethylated allele accounts for 50% of disease alleles in our cohort and is not present in 130 control subjects"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10256685`: "reduced collagen fiber arrangement"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 69 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 50 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000057` (1 mention) - the report calls it "fibroblast; patient cell studies"; CL calls it **fibroblast**
- `CL:0000062` (1 mention) - the report calls it "osteoblast; early perichondral bone in zebrafish"; CL calls it **osteoblast**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1425` (2 mentions), reported as "Desbuquois dysplasia, umbrella entry"