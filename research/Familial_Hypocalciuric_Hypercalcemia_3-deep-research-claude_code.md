---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T12:36:45.525931'
end_time: '2026-12-02T12:42:41.357970'
duration_seconds: 355.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Hypocalciuric Hypercalcemia 3
  mondo_id: MONDO:0010926
  category: Mendelian
  causal_genes: AP2S1
  omim_id: OMIM:600740
  synonyms: AP2S1 familial hypocalciuric hypercalcemia; FHH type 3; HHC3; familial
    hypocalciuric hypercalcemia caused by mutation in AP2S1; familial hypocalciuric
    hypercalcemia type 3; hpocalciuric hypercalcemia, type III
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
  web_search_requests: 1
  num_turns: 26
  total_cost_usd: 1.0901865
  session_id: 55dd2933-10b8-4c8e-aa5b-b84a639db70d
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 24
  assistant_text_blocks: 3
citation_count: 6
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 34
  on_topic: 16
  off_topic: 1
  off_topic_references:
  - PMID:27761240
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 16
  not_found: 0
  obsolete: 0
  unverifiable: 24
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 2
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0010926
    reported_labels:
    - MONDO
    ontology_label: familial hypocalciuric hypercalcemia 3
  - term_id: DOID:0060702
    reported_labels:
    - DOID
    ontology_label: familial hypocalciuric hypercalcemia 3
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 22
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Hypocalciuric Hypercalcemia 3
- **MONDO ID:** MONDO:0010926 (if available)
- **Causal gene(s):** AP2S1
- **OMIM:** OMIM:600740
- **Synonyms:** AP2S1 familial hypocalciuric hypercalcemia; FHH type 3; HHC3; familial hypocalciuric hypercalcemia caused by mutation in AP2S1; familial hypocalciuric hypercalcemia type 3; hpocalciuric hypercalcemia, type III
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Hypocalciuric Hypercalcemia 3** covering all of the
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

Still gathering sources: I'm pulling the key AP2S1/FHH3 abstracts from PubMed, then I'll write the report.

Still collecting: now reading the full text of the 2015 FHH3 cohort paper (Hannan et al.) and the follow-up papers on how mutant AP2σ disrupts CaSR trafficking.

# Familial Hypocalciuric Hypercalcemia Type 3 (FHH3; MONDO:0010926; OMIM 600740), caused by *AP2S1*: disease knowledge-base research report

**Scope and how this was done.** This report covers familial hypocalciuric hypercalcemia type 3 (FHH3; MONDO:0010926; OMIM 600740). FHH3 is caused by heterozygous germline variants in ***AP2S1*** (HGNC:565; 19q13.32). It is not FHH1 (*CASR*) or FHH2 (*GNA11*).

- **Sources used:** PubMed abstracts retrieved through NCBI E-utilities in this session, Europe PMC full text of Hannan et al. 2015 (PMC4550820), the OLS/MONDO record and the HGNC record.
- **Sources that could not be reached:** OMIM (HTTP 403), Orphanet (bot check) and PMC HTML (bot check) could not be fetched. Statements that would rely only on those pages are marked as not retrieved.
- **Quotes:** Abstract quotes are verbatim but short (under about 125 characters) because of a tool limit.
- **Evidence-type tags:** [H] human clinical, [M] mouse, [IV] in vitro, [C] computational or population-genomic.

---

## 1. Disease information

**Overview.** FHH3 is an autosomal dominant disorder of extracellular calcium sensing. MONDO defines it as *"A form of familial hypocalciuric hypercalcemia caused by a mutation in the AP2S1 gene"* (OLS/MONDO, MONDO:0010926).

- **Gene and protein:** *AP2S1* encodes the σ2 subunit (AP2σ) of the clathrin adaptor protein-2 (AP2) complex. AP2 mediates clathrin-dependent endocytosis of the calcium-sensing receptor (CaSR).
- **Original description:** FHH3 was first characterised as the "Oklahoma variant" of familial benign hypercalcaemia (FBHOk). That kindred showed hypercalcaemia, PTH that rose with age, hypophosphataemia and osteomalacia (McMurtry 1992, PMID 1524075).
- **Linkage:** Trump 1995 (PMID 7635467) linked this kindred to a third FBH locus, and Lloyd 1999 (PMID 9915958) mapped it to 19q13.
- **Gene identification:** Nesbit et al. 2013 (PMID 23222959) identified *AP2S1* Arg15 missense variants as the cause.
- **How FHH3 differs from FHH1:** It is generally more severe, with higher serum calcium and magnesium. It also carries extra non-calcaemic features, mainly cognitive and learning difficulties (PMIDs 26082470, 26963950, 28176280).

**Identifiers** (from the MONDO cross-references retrieved via OLS)

| Resource | ID |
|---|---|
| MONDO | MONDO:0010926 |
| OMIM (phenotype) | 600740 (gene: OMIM 602242, from HGNC) |
| Orphanet | ORPHA:101050 |
| MeSH (supplementary concept) | C537147 |
| UMLS | C1833372 |
| MedGen | 322173 |
| DOID | DOID:0060702 |
| GARD | 0002878 |
| ICD-10 / ICD-11 | Not retrieved; Orphanet could not be reached. |

**Synonyms** (MONDO): FHH type 3; HHC3; AP2S1 familial hypocalciuric hypercalcemia; familial hypocalciuric hypercalcemia caused by mutation in AP2S1; hypocalciuric hypercalcemia, familial, type III/3. MONDO lists these as related synonyms: FBH3; FBHOk; familial benign hypercalcemia, Oklahoma variant. HGNC lists FBHOk and FBH3 as aliases of the *AP2S1* gene symbol.

**Nature of the data.** The evidence base is aggregated disease-level resources (OMIM, Orphanet, MONDO), small case series and cohorts of about 17–22 FHH3 probands, single case reports, and one population exome analysis. No EHR-scale FHH3 cohort was found. A 2026 precision-medicine cohort of 23,850 participants noted that conclusions on *AP2S1* VUS *"remain limited by the absence of P/LP variants in these genes"* (Roth 2026, PMID 43109451).

---

## 2. Etiology

**Causal factors**
- The disease is monogenic. Heterozygous germline missense variants in *AP2S1* almost always change **Arg15** (p.Arg15Cys, p.Arg15His, p.Arg15Leu) [H]. Nesbit 2013: *"missense mutations of AP2 σ subunit (AP2S1) affecting Arg15"* (PMID 23222959).
- A second class of variants (Thr112Met, Met117Ile, Glu142Lys) sits at the AP2σ–α interface (α4–α5 helices). These impair CaSR signalling in vitro [C/IV] (Gorvin 2018, PMID 29325022).

**Genetic risk factors**
- The only established risk factor is carrying a pathogenic *AP2S1* variant.
- In FHH that is negative for *CASR* variants, *AP2S1* variants explain:
  - "**>20%**" of cases (Nesbit 2013, PMID 23222959);
  - ">25%" in the Oxford cohort (Hannan 2015, PMC4550820);
  - 13% (5/39) in a Canadian cohort (Hendy 2014, PMID 24731014);
  - about 6% (2/33) in a Norwegian cohort (Hovden 2017, PMID 27913609).
- No GWAS susceptibility loci or established modifier genes were found.

**Environmental risk factors.** None are established; the disease is genetic. Dietary calcium intake can change biochemistry: a low-calcium formula lowered calcium in an infant with FHH3 (Fujisawa 2013, PMID 24081735).

**Protective factors.** No protective genetic or environmental factors were found in the retrieved literature.

**Gene–environment interactions**
- No established gene–environment interaction was found.
- One case had co-inherited *SPINK1* and *AP2S1* variants with recurrent pancreatitis. Recurrence *"was completely abrogated for 6 years by cinacalcet treatment"* (Scheers 2019, PMID 31391146) [H]. This suggests a gene–gene interaction in pancreatitis susceptibility, but it is a single case.

---

## 3. Phenotypes

Frequencies are mostly from Hannan 2015 (17 probands; PMC4550820) unless stated otherwise.

| Phenotype | Type | HPO suggestion | Frequency / characteristics | Evidence |
|---|---|---|---|---|
| Hypercalcaemia | Lab | HP:0003072 Hypercalcemia | Essentially all affected. Lifelong, often from childhood or infancy. Arg15Leu gives the highest values: "3.06 ± 0.04 mmol/l for Arg15Leu versus 2.83 ± 0.03 mmol/l for Arg15Cys"; Arg15His 2.74 mmol/l | PMC4550820; PMID 26082470 |
| Hypocalciuria (low CCCR) | Lab | HP:0003127 Hypocalciuria | Mean CCCR 0.004 in FHH3 (vs 0.007 in FHH1). A count from the paper's Table 1 (not an author-stated figure) gives about 86% of probands below 0.01. Hypocalciuria is **not universal**: an infant had hypercalciuria (PMID 24081735) | PMC4550820; PMID 24081735 |
| Hypermagnesaemia / high-normal Mg | Lab | HP:0002918 Hypermagnesemia | "1.04 ± 0.02 mmol/l for FHH3 versus 0.95 ± 0.02 mmol/l for FHH1" | PMC4550820; PMID 28176280 |
| Normal or mildly raised PTH (inappropriately non-suppressed) | Lab | HP:0002897 Parathyroid hyperplasia (if present); HP:0003165 Elevated circulating PTH level | In FBHOk, PTH *"became supranormal by about age 30 years"* | PMID 1524075; PMID 25993639 |
| Hypophosphataemia | Lab | HP:0002148 Hypophosphatemia | In the Oklahoma kindred: *"inorganic phosphate levels were lower than in unaffected kindred members"*. Also seen in the mouse model | PMID 1524075; PMID 33729479 |
| Learning disability / cognitive dysfunction | Behavioural / neurodevelopmental | HP:0001328 Specific learning disability; HP:0100543 Cognitive impairment | 7/17 probands (41%), aged 3–37 years. Szalat 2017: *"patients with AP2S1 mutations had significant cognitive and behavioral disorders"* | PMC4550820; PMID 28176280 |
| Behavioural abnormality | Behavioural | HP:0000708 Behavioral abnormality | Reported (PMID 28176280). Frequency not quantified | PMID 28176280 |
| Low bone mineral density / osteoporosis | Sign | HP:0004349 Reduced bone mineral density | 5/10 tested (aged 14–64 years). Also in case reports (PMIDs 39949382, 41501259) | PMC4550820 |
| Osteomalacia | Sign | HP:0002749 Osteomalacia | Oklahoma kindred: *"Osteomalacia, perhaps due to mild hypophosphatemia, can develop during adulthood."* | PMID 1524075 |
| Symptomatic hypercalcaemia (fatigue, musculoskeletal pain) | Symptom | HP:0003326 Myalgia; HP:0012378 Fatigue | ">20% of FHH3 patients in this cohort had symptomatic hypercalcaemia". Howles 2016 described musculoskeletal pain unresponsive to parathyroidectomy | PMC4550820; PMID 27050234 |
| Recurrent pancreatitis | Sign | HP:0100027 Recurrent pancreatitis | 1/17 (Arg15Leu); also PMID 31391146 | PMC4550820; PMID 31391146 |
| Poor weight gain / failure to thrive (infancy) | Sign | HP:0001508 Failure to thrive | Case report | PMID 24081735 |
| Gallstones | Sign | HP:0001081 Cholelithiasis | FHH case report (2026); type not confirmed in the abstract | PMID 42709961 |

**Quality of life.** No EQ-5D, SF-36 or other formal QoL data were found. The most important functional burdens appear to be learning difficulties, bone fragility and the effects of unnecessary parathyroidectomy. An 11-year-old treated with cinacalcet had persistent *"neurological symptoms"* and a lumbar BMD that *"declined further"* (PMID 41501259).

---

## 4. Genetic and molecular information

**Causal gene.** *AP2S1* (adaptor related protein complex 2 subunit sigma 1).
- HGNC:565; Entrez Gene 1175; Ensembl ENSG00000042753; UniProt P53680; OMIM 602242; cytogenetic location 19q13.32 (HGNC REST).

**Pathogenic variants**

| Variant | Class | Notes |
|---|---|---|
| c.43C>T p.(Arg15Cys) | Missense, recurrent | 5/17 probands (PMID 26082470); Hong Kong kindred (PMID 31723423) |
| c.44G>A p.(Arg15His) | Missense, recurrent | 4/17 (PMID 26082470); PMID 32047691 |
| c.44G>T p.(Arg15Leu) | Missense, recurrent; most severe | 8/17 (PMID 26082470); de novo in an infant (PMID 24081735); PMIDs 25993639, 28176280, 39949382 |
| p.Thr112Met, p.Met117Ile, p.Glu142Lys | Missense, α–σ interface | Found by mining exome data; loss of function in vitro; rescued by cinacalcet (PMID 29325022) |

The c.44G>T nomenclature is from PMIDs 25993639 and 28176280; c.43C>T is from PMID 31723423. Two points about codon 15:
- **Codon bias:** Six amino-acid substitutions are possible at Arg15 (CGC), but only Cys, His and Leu are seen. Hannan 2015 proposed that Gly, Pro and Ser substitutions reduce cell viability and may be embryonic lethal (PMC4550820).
- **Lack of other variant classes:** Heterozygous loss-of-function alleles do not cause FHH in mice (see §15). Truncating variants are therefore not expected to cause FHH3 (inference).

**ACMG/ClinVar classification.** ClinVar was not queried in this session. The Arg15 variants are recurrent, functionally validated and segregate in families (PMIDs 23222959, 26082470, 31723423).

**Population frequency.** Gorvin 2018 analysed *">111 995 exomes"* and estimated a *"prevalence of FHH3-associated AP2σ mutations of ∼7.8 per 100 000 individuals"* (PMID 29325022) [C]. Allele frequencies of individual variants in gnomAD were not retrieved.

**Origin.** Germline; usually inherited, occasionally de novo (PMID 24081735). No somatic role has been described.

**Functional consequence.** Loss of CaSR signalling through a **dominant-negative** effect.
- Hannan 2015: *"All three FHH3-causing AP2σ2 mutations impaired CaSR signal transduction in a dominant-negative manner"* (PMID 26082470) [IV].
- Heterozygous null mice are normal (PMID 29479578) [M]. Haploinsufficiency is therefore not the mechanism.

**Modifier genes.** None established. *SPINK1* co-variation affected pancreatitis risk in one case (PMID 31391146).

**Epigenetics.** No data found.

**Chromosomal abnormalities.** None cause FHH3. One adolescent had both 22q11.2 deletion syndrome and FHH3 (p.R15L) (PMID 25993639); this was coincidental.

---

## 5. Environmental information

- **Environmental or toxic exposures:** none known.
- **Infectious agents:** not applicable.
- **Lifestyle factors:** dietary calcium can affect biochemistry, as in the infant given low-calcium formula (PMID 24081735). No evidence was found that lifestyle changes the course of disease.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous germline *AP2S1* missense variant (usually Arg15Cys/His/Leu) **produces** a mutant AP2σ2 subunit that assembles into the heterotetrameric AP2 complex (α, β2, μ2, σ2) [H genetic; PMID 23222959].
2. The mutant AP2σ2 **disrupts** binding of AP2 to the CaSR's dileucine-based endocytic motif and to other AP2 subunits.
   - Nesbit 2013 reported that Arg15 forms key contacts with dileucine motifs, *"whose disruption also decreased intracellular signaling"* (PMID 23222959) [IV].
   - In mice, Hannan 2021 found *"impaired protein-protein interactions between AP2σ2 and the other AP2 subunits"* (PMID 33729479) [M/IV].
   - The CaSR dileucine motif *"is mutated in hypercalcemic patients"* (Wyatt 2025, PMID 40510119) [IV].
3. This **leads to** delayed clathrin-mediated endocytosis of CaSR. Gorvin 2018: the mutations *"delayed CaSR internalization due to prolonged residency time of CaSR in clathrin structures"* and *"increase CaSR PM expression yet paradoxically reduce CaSR signaling"* (PMID 29420171) [IV].
4. Loss of internalisation **results in** loss of sustained endosomal Gαq/11 signalling. CaSR shows *"compartmental bias for CaSR-mediated Gαq/11 endomembrane signaling"* (PMID 29420171). Downstream, intracellular Ca²⁺ mobilisation and MAPK/ERK responses fall (PMIDs 29599414, 23222959).
5. This **results in** a right-shifted calcium set-point. Mutant cells show *"decreased... sensitivity of CaSR-expressing cells to extracellular calcium"* (PMID 23222959). The effect is dominant-negative (PMID 26082470).
6. **Branch A, parathyroid chief cells:** the higher set-point **leads to** inappropriately normal or high PTH secretion at raised serum calcium. In the Oklahoma kindred PTH became supranormal with age, and parathyroid hyperplasia can occur (PMIDs 1524075, 33499837) [H/M]. **Branch B, renal thick ascending limb (TAL):** reduced CaSR signalling **leads to** more paracellular reabsorption of Ca²⁺ and Mg²⁺. This produces hypocalciuria and hypermagnesaemia. FHH3 has *"Renal tubular calcium reabsorption levels... higher"* than FHH1 (PMID 26963950).
7. Together the branches **result in** lifelong PTH-dependent hypercalcaemia with hypocalciuria and high magnesium, which is the core clinical phenotype [H].
8. **Downstream or uncertain consequences:**
   - Low phosphate, osteomalacia and low BMD. Inferred to come from the PTH effects and perhaps from loss of CaSR action in bone (PMIDs 1524075, 26082470).
   - Pancreatitis, inferred to come from hypercalcaemia.
   - Cognitive and learning dysfunction. The mechanism is **unknown**; AP2 and CaSR are both expressed in brain, but this link is inferred and not shown.
9. **Pharmacological rescue:** positive allosteric modulation of CaSR with cinacalcet **reverses** the signalling defect in vitro (Howles 2016, PMID 27050234; PMID 29325022) and in Ap2s1 L15 mice (PMID 33729479). This supports steps 4–6.

### Detail by category

- **Molecular pathways:** CaSR → Gαq/11 → PLCβ → IP3 → intracellular Ca²⁺ release, plus MAPK/ERK1/2. Clathrin-mediated endocytosis (Reactome "Clathrin-mediated endocytosis"); endosomal GPCR signalling.
- **Suggested GO biological processes:**
  - clathrin-dependent endocytosis (GO:0072583)
  - cellular response to calcium ion (GO:0071277)
  - intracellular calcium ion homeostasis (GO:0006874)
  - regulation of parathyroid hormone secretion (GO:2000828)
  - G protein-coupled receptor internalization (GO:0002031)
  - negative regulation of PTH secretion
- **Protein dysfunction:** dominant-negative AP2σ2 with impaired cargo-motif recognition and subunit interaction (PMIDs 23222959, 33729479).
- **Biochemical abnormality:** reduced receptor signalling, leading to raised Ca²⁺ and Mg²⁺ and lowered phosphate in blood. Plasma 1,25-dihydroxyvitamin D *"was normal"* in mice (PMID 33729479).
- **Cell types (CL):** parathyroid chief cell (CL:0000446); kidney loop of Henle thick ascending limb epithelial cell (CL:1001106); neurons (CL:0000540; hypothesised).
- **Immune involvement, tissue damage, epigenetics, omics, single-cell, spatial, CRISPR screens:** no disease-specific data found.

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organs | Parathyroid gland (UBERON:0001132); kidney (UBERON:0002113), specifically the thick ascending limb of the loop of Henle (UBERON:0001291) |
| Secondary organs | Skeleton / bone tissue (UBERON:0002481), through low BMD and osteomalacia; pancreas (UBERON:0001264), through pancreatitis; brain (UBERON:0000955), through cognitive features |
| Body systems | Endocrine, renal/urinary, skeletal, nervous, digestive |
| Cells | See §6 |
| Subcellular (GO CC) | AP-2 adaptor complex (GO:0030122); clathrin-coated pit (GO:0005905); plasma membrane (GO:0005886); early endosome (GO:0005769) (PMID 29420171) |
| Lateralization | Not applicable (systemic; parathyroid involvement is usually multiglandular hyperplasia rather than a single adenoma, inferred from PMIDs 31723423, 33499837) |

---

## 8. Temporal development

- **Onset:** congenital biochemistry, often detected in infancy or childhood.
  - An infant was detected through poor weight gain (PMID 24081735).
  - An adolescent had *"early childhood-onset hypercalcemia"* (PMID 25993639).
  - A 7-year-old presented with hypercalcaemia (PMID 41501259).
  - Many patients are found incidentally as adults (PMIDs 33499837, 39949382).
- **Onset pattern:** insidious.
- **Course:** chronic and lifelong; hypercalcaemia does not remit spontaneously.
  - In the Oklahoma kindred PTH rose with age (*"supranormal by about age 30"*) and osteomalacia developed in adulthood (PMID 1524075).
  - No formal staging system exists.
- **Remission:** only under treatment (calcimimetics; PMIDs 27050234, 39949382). Parathyroidectomy usually does **not** produce remission: *"repeated parathyroidectomy failed to normalize her plasma calcium"* (PMID 31723423).
- **Critical periods:** childhood, for neurodevelopment and bone accrual (inferred from PMIDs 26082470, 41501259).

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant. Segregation has been shown in families, e.g. *"The elder brother and niece of the proband... harbour the same mutation"* (PMID 31723423).
- **Prevalence:** about 7.8 per 100,000 based on carriers of FHH3-associated variants in exome data (PMID 29325022) [C]. No incidence data were found.
- **Penetrance:** biochemical penetrance appears high for Arg15 variants in the reported families; no formal penetrance estimate was found. Penetrance of the interface variants is uncertain.
- **Expressivity:** variable.
  - There is a genotype–phenotype correlation: *"the Arg15Leu mutation leading to marked hypercalcaemia"* (PMID 26082470).
  - Symptoms vary between families and within them.
- **Anticipation:** none reported.
- **De novo variants and germline mosaicism:** de novo variants occur (PMID 24081735). No mosaicism reports were found.
- **Founder effects:** none described. Arg15 changes recur on independent backgrounds (a mutational hotspot).
- **Consanguinity:** not relevant to dominant inheritance.
- **Geographic distribution of reported families:**

| Region | Source |
|---|---|
| UK / Oxford cohort | PMID 26082470 |
| France | PMID 26963950 |
| Canada | PMID 24731014 |
| Norway | PMID 27913609 |
| Israel | PMID 28176280 |
| Japan | PMIDs 24081735, 39949382 |
| Hong Kong Chinese | PMID 31723423 |
| Finland | PMID 25993639 |
| USA (Oklahoma) | PMID 1524075 |
| Poland | PMID 41501259 |

- **Sex ratio:** no sex predilection is expected for an autosomal disorder; no data were found.

---

## 10. Diagnostics

**Laboratory tests**
- Serum total and ionised calcium, PTH, magnesium, phosphate and 25-OH vitamin D.
- 24-hour urine calcium and the calcium/creatinine clearance ratio (CCCR); a CCCR below 0.01 suggests FHH.
- Hannan 2015 described a combined index (sCa × sMg/100 × CCCR) with a cut-off of 5.0. It gave 83% sensitivity and 86% specificity for distinguishing FHH3 from FHH1 (PMC4550820).
- Hypocalciuria can be absent, especially in infants (PMID 24081735). CCCR has also been criticised as a screening tool (Taylor 2026, PMID 42635369).

**Imaging**
- Parathyroid localisation is often negative or misleading. ¹⁸F-fluorocholine PET/CT *"failed to localize to the hyperplastic parathyroid glands"* in one FHH3 case (PMID 33499837).
- DXA is useful for BMD (PMID 26082470).

**Genetic testing**
- **Recommended approach:** a multigene panel covering *CASR*, *GNA11* and *AP2S1*, usually as part of a hereditary hyperparathyroidism/FHH panel with *MEN1*, *CDC73*, *RET*, *CDKN1B* and *GCM2* (PMIDs 34773560, 32430905, 38586466).
- **Stepwise single-gene testing:** sequence *CASR* first, then *AP2S1* exon 2/codon 15 (Hovden 2017: *"screen the CASR and AP2S1 codon 15"*, PMID 27913609; Szalat 2017, PMID 28176280).
- **Exome/genome sequencing:** useful for uncertain cases and for interface variants (PMID 29325022).
- **Diagnostic yield:** in a UK cohort, *"CASR in 11 patients and AP2S1 in a single paediatric case"* among 19 pathogenic findings (PMID 32430905).
- **Not relevant:** CMA, karyotype, FISH, mtDNA and repeat-expansion testing.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| Primary hyperparathyroidism (PHPT) | Higher urinary calcium; single adenoma; cured by surgery (PMID 26963950) |
| FHH1 (*CASR*) | Milder hypercalcaemia; lower magnesium; no cognitive phenotype (PMIDs 26082470, 28176280) |
| FHH2 (*GNA11*) | Genetic testing |
| MEN1 or other familial hyperparathyroidism | MEN phenocopy reported (PMID 27761240) |
| Neonatal severe hyperparathyroidism | Usually biallelic *CASR* variants |
| Autoimmune hypocalciuric hypercalcaemia (CaSR antibodies) | PMID 32311038 |
| Idiopathic infantile hypercalcaemia (*CYP24A1*/*SLC34A1*) | PMID 40384348 |

**Screening.** Cascade testing of first-degree relatives once a familial variant is known (inferred from PMID 31723423). There is no newborn screening.

---

## 11. Outcome and prognosis

- **Survival:** no data. Life expectancy is presumed normal, as for FHH in general, but this was not quantified in the retrieved sources.
- **Morbidity:** learning disability, low BMD/osteomalacia, symptomatic hypercalcaemia in more than 20%, and pancreatitis (PMCs and PMIDs above).
- **Iatrogenic harm:** failed parathyroidectomy is an important source of morbidity. Correct diagnosis *"will spare the patients for going through multiple futile parathyroidectomies"* (PMID 27761240).
- **Prognostic factors:** genotype. Arg15Leu is associated with the highest calcium (PMID 26082470). No prognostic biomarkers have been validated.
- **QoL instruments:** none applied.

---

## 12. Treatment

| Intervention | Suggested NCIT term | Evidence |
|---|---|---|
| **Cinacalcet**, a CaSR positive allosteric modulator (calcimimetic) | Cinacalcet (NCIT C66872, not verified in this session) | **In vitro:** cinacalcet corrected the signalling defect of all three Arg15 mutants. **Clinical:** it reduced symptoms in 3 probands (Howles 2016, PMID 27050234). An adolescent: *"plasma calcium normalized with mild symptoms of hypocalcemia"* (PMID 25993639). Pancreatitis recurrence was abolished for 6 years (PMID 31391146). Described as *"effective and well-tolerated"* in an 11-year-old, although BMD and neurological symptoms did not improve (PMID 41501259). **Mouse:** it lowered calcium and PTH in Ap2s1+/L15 mice (PMID 33729479) |
| **Evocalcet**, a calcimimetic | Not retrieved | 21-year-old with p.Arg15Leu: *"Treatment with evocalcet gradually decreased and normalized the serum Ca level"* (PMID 39949382) |
| Low-calcium formula or diet (infants) | Low calcium diet | Lowered serum and urinary calcium, with catch-up growth (PMID 24081735) |
| Parathyroidectomy | Parathyroidectomy | Generally **not recommended**; often fails (PMIDs 31723423, 27761240) |
| Bisphosphonates (pamidronate) | Pamidronate | Did not relieve pain in Howles' patients (as summarised for PMID 27050234) |

- **Treatment strategy:** most patients need no treatment. Calcimimetics are reserved for symptomatic hypercalcaemia or pancreatitis (Marx 2017 perspective, PMID 28945857; Hannan 2018 review, PMID 29127708).
- **Pharmacogenomics:** none specific. Response to calcimimetics appears genotype-independent across the Arg15 variants (PMID 27050234).
- **Other therapies:** no gene, cell, RNA or immune therapies exist. No registered FHH3 clinical trials were identified, but ClinicalTrials.gov was not queried in this session.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive genetic counselling. Each child of an affected parent has a 50% chance of inheriting the variant (autosomal dominant).
- **Secondary prevention:** cascade testing of relatives and genetic confirmation before any parathyroid surgery (PMIDs 27761240, 31723423).
- **Tertiary prevention:**
  - Avoid unnecessary surgery.
  - Monitor BMD and neurodevelopment.
  - Consider calcimimetics if symptoms or pancreatitis develop (PMIDs 26082470, 31391146).
- **Vaccines and public-health measures:** not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** no FHH3-equivalent disease was found; OMIA was not queried.
- **Orthologs:** mouse *Ap2s1* (MGI:2141861, via HGNC).
- **Conservation:** AP2σ is highly conserved, so the mechanism is likely conserved across vertebrates. This is inferred; the specific conservation data were not retrieved.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Type | Phenotype | Evidence |
|---|---|---|---|
| **Ap2s1 p.Arg15Leu knock-in mouse** (Ap2s1+/L15) | Knock-in, mouse (NCBITaxon:10090) | Recapitulates FHH3: *"marked hypercalcaemia, hypermagnesaemia, hypophosphataemia"*; normal 1,25(OH)₂D; cinacalcet lowered calcium and PTH. Homozygotes *"invariably died perinatally"* | Hannan 2021, PMID 33729479 [M] |
| **ENU-induced Ap2s1 mutants** (Tyr20Asn, Ile123Asn missense; del17 frameshift) | Chemically induced, mouse | Heterozygotes had *"normal plasma concentrations of calcium, phosphate, magnesium"* and normal PTH. Homozygous del17 died *"between embryonic days 3.5 and 9.5"*. This establishes loss-of-function alleles that do not reproduce FHH3 | Gorvin 2017, PMID 29479578 [M] |
| HEK293 cells stably expressing CaSR, transfected with mutant AP2σ | In vitro | Reduced calcium sensitivity, delayed CaSR internalisation, rescue by cinacalcet | PMIDs 23222959, 26082470, 29420171, 29325022 [IV] |

- **What the models capture:** the calcaemic phenotype, endosomal signalling defects, and calcimimetic response.
- **Limitations:**
  - No cognitive or behavioural phenotyping was found for the L15 mouse.
  - Null heterozygotes do not model the disease.
  - Neither zebrafish nor invertebrate *ap2s1* models of FHH3 were found.
- **Resources:** MGI and IMSR. Specific strain IDs were not retrieved.

---

## Key references (PMID)

- **Gene discovery and early description:** 23222959 (Nesbit 2013, *Nat Genet*); 1524075 (McMurtry 1992); 7635467 (Trump 1995); 9915958 (Lloyd 1999).
- **Cohorts and genotype–phenotype:** 26082470 (Hannan 2015; PMC4550820); 26963950 (Vargas-Poussou 2016); 24731014 (Hendy 2014); 27913609 (Hovden 2017); 28176280 (Szalat 2017); 32430905 (Mariathasan 2020).
- **Mechanism:** 29325022 (Gorvin 2018, exomes); 29420171 (Gorvin 2018, *Cell Rep*); 29599414; 40510119.
- **Mouse models:** 33729479 (Hannan 2021); 29479578 (Gorvin 2017).
- **Treatment and case reports:** 27050234 (Howles 2016, *NEJM*); 25993639; 31391146; 39949382; 41501259; 24081735; 31723423; 33499837; 27761240.
- **Reviews and context:** 28945857, 29127708, 43109451, 34773560.

**Web sources:** [PubMed 27050234](https://pubmed.ncbi.nlm.nih.gov/27050234/); [PMC4972445](https://pmc.ncbi.nlm.nih.gov/articles/PMC4972445); [Birmingham repository copy of the NEJM letter](https://research.birmingham.ac.uk/en/publications/cinacalcet-for-symptomatic-hypercalcemia-caused-by-ap2s1-mutation/); [OLS MONDO:0010926](https://www.ebi.ac.uk/ols4/ontologies/mondo/classes?obo_id=MONDO:0010926); [HGNC AP2S1](https://rest.genenames.org/fetch/symbol/AP2S1); Europe PMC full text of [PMC4550820](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4550820/fullTextXML).

**Not checked in this session:** OMIM text, Orphanet prevalence and ICD codes, ClinVar classifications, gnomAD allele frequencies, ClinicalTrials.gov, OMIA, and the NCIT codes. The NCIT code for cinacalcet and the HPO and GO term IDs were suggested from memory and should be validated before ingestion. The PubMed MCP connector was not authorized, so literature was retrieved through public NCBI E-utilities instead.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 34 |
| On topic | 16 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:27761240` (2 mentions) - Multiple endocrine neoplasia phenocopy revealed as a co-occurring neuroendocrine tumor and familial hypocalciuric hypercalcemia type 3.
  - shared terms: none

Weighed against this report's own most characteristic terms: `ap2s1`, `found`, `casr`, `calcium`, `fhh3`, `variant`, `hannan`, `hypercalcaemia`, `ap2`, `pth`, `pancreatitis`, `cell`, `cohort`, `cinacalcet`, `arg15leu`, `phenotype`, `bmd`, `infant`, `pmc4550820`, `arg15`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 24 |
| Terms whose name was checked | 4 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010926` (7 mentions) - the report calls it "MONDO"; MONDO calls it **familial hypocalciuric hypercalcemia 3**
- `DOID:0060702` (1 mention) - the report calls it "DOID"; DOID calls it **familial hypocalciuric hypercalcemia 3**

### Terms the ontology service could not be reached for

22 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0003127` (1 mention)
- `HP:0003165` (1 mention)
- `HP:0002148` (1 mention)
- `HP:0001328` (1 mention)
- `HP:0000708` (1 mention)
- `HP:0004349` (1 mention)
- `HP:0001508` (1 mention)
- `HP:0001081` (1 mention)
- `GO:0071277` (1 mention)
- `GO:2000828` (1 mention)
- `GO:0002031` (1 mention)
- `UBERON:0002113` (1 mention)
- `UBERON:0001291` (1 mention)
- `UBERON:0002481` (1 mention)
- `UBERON:0001264` (1 mention)
- `UBERON:0000955` (1 mention)
- `GO:0030122` (1 mention)
- `GO:0005905` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0005769` (1 mention)
- `MGI:2141861` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002749` (1 mention)
- `HP:0012378` (1 mention)
- `GO:0006874` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.
