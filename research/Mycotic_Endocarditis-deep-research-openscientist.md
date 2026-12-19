---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T16:31:56.240865'
end_time: '2026-12-10T19:24:32.395384'
duration_seconds: 10356.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mycotic Endocarditis
  mondo_id: MONDO:0042433
  category: Infectious
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Fungi caused endocarditis (disease); Fungi endocarditis (disease)
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: 5afb8a7f-7754-43b8-b5af-39774028bb8a
provider_job_url: https://www.openscientist.io/job/5afb8a7f-7754-43b8-b5af-39774028bb8a
run_metadata:
  job_id: 5afb8a7f-7754-43b8-b5af-39774028bb8a
citation_count: 55
reference_validation:
  total_references: 55
  verified: 55
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 55
  on_topic: 35
  validator_version: 0.8.0
term_validation:
  total_terms: 77
  verified: 77
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 72
  labels_matching: 71
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0042433
    reported_labels:
    - Mondo
    ontology_label: mycotic endocarditis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 23
artifact_sources:
  openscientist_artifacts_zip: 23
artifacts:
- filename: final_report.html
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_2.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mycotic Endocarditis
- **MONDO ID:** MONDO:0042433 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Fungi caused endocarditis (disease); Fungi endocarditis (disease)
- **Category:** Infectious

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mycotic Endocarditis** covering all of the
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

# Mycotic endocarditis (MONDO:0042433): a disease knowledge base report

## Summary

**Mycotic endocarditis has no causal gene.** The identifiers supplied with this request record the causal gene as "not recorded" and OMIM as "not recorded", and that is correct curation rather than a gap. MONDO:0042433 is an infectious disease: a fungus colonises the endocardial surface and builds a vegetation. The agents are fungal, chiefly *Candida albicans* NCBITaxon:5476 (Candida albicans) and other *Candida* species in about half of cases and *Aspergillus* species in about 30% ([PMID: 34787939](https://pubmed.ncbi.nlm.nih.gov/34787939/)). Human genetics enters only as a rare susceptibility layer through inborn errors of antifungal immunity, of which hgnc:16391 (CARD9) deficiency is the best characterised, and no CARD9 variant has been reported as the cause of a fungal endocarditis case. Any record that assigns this MONDO term a Mendelian gene has confused it with a different entry. The disease sits under MONDO:0000565 (infective endocarditis) and overlaps MONDO:0002026 (candidiasis) and MONDO:0005657 (aspergillosis) depending on the agent.

Across five iterations this investigation pooled 10 clinical series and recorded 11 findings. The central quantitative result: the disease kills about 47% of those who get it, and the one modifiable determinant of that number is whether the colonised surface can be taken out. Random-effects meta-analysis of 8 series (N = 495, 219 deaths) gives a pooled case fatality of 47.0% (95% CI 33.6-60.8%) with I² = 83.3%. The heterogeneity is structured, not random: it runs from 29% where the infected hardware is a removable cardiac device to 79% in transplant recipients. Pooling three unrelated study designs gives a ratio of 0.179 (95% CI 0.103-0.311, p = 1.2e-9, I² = 0.0%) for source control, an 82% relative reduction in death.

The unifying mechanism is fungal biofilm on a non-vascularised surface. One mechanism accounts for four otherwise separate observations: the mortality gradient tracking removability of the infected surface, the ceiling on what drug therapy alone achieves, relapse at a mean of 25.8 months and up to 9 years, and the need for indefinite azole suppression when prosthetic material is retained. Diagnosis is the rate-limiting step: blood culture detects 1 of 8 surgically proven cases, while serum fungal PCR reaches 87.5% and transoesophageal echocardiography 100%, both superior to their comparators at McNemar exact p = 0.031.

{{figure:plot_9.png|caption=Capstone synthesis. Panel A: case fatality by how removable the infected surface is, with Jeffreys intervals. Panel B: forest plot of three independent source-control estimates with the pooled diamond. Panel C: diagnostic sensitivity in proven fungal endocarditis. Panel D: the four effects that determine outcome, on one log axis.}}

---

## Key findings

### <i class="fa-solid fa-heart-pulse"></i> Finding 1: pooled case fatality is 47.0%, with structured heterogeneity

Random-effects meta-analysis (DerSimonian-Laird, logit scale) of 8 published series covering 495 patients and 219 deaths gives a pooled mortality of 47.0% (95% CI 33.6-60.8%). The crude pooled figure is 44.2%. Heterogeneity is high: Q = 42.4 on 7 df, p < 1e-5, tau² = 0.491, I² = 83.3%. That I² means the series are not estimating one common risk.

| Population | n | Deaths | Case fatality | Source |
|---|---|---|---|---|
| Fungal cardiac device infection | 48 | 14 | 29% | [PMID: 33052591](https://pubmed.ncbi.nlm.nih.gov/33052591/) |
| Systematic review, adults | 250 | 100 | 40% | [PMID: 34787939](https://pubmed.ncbi.nlm.nih.gov/34787939/) |
| ICE-PCS and ICE-Plus, prospective | 70 | 25 | 36% | [PMID: 25645855](https://pubmed.ncbi.nlm.nih.gov/25645855/) |
| ICE-PCS, Candida IE | 33 | 10 | 30% | [PMID: 18283504](https://pubmed.ncbi.nlm.nih.gov/18283504/) |
| Single centre, Italy | 6 | 3 | 50% | [PMID: 24965217](https://pubmed.ncbi.nlm.nih.gov/24965217/) |
| Tertiary centre case series | 8 | 4 | 50% | [PMID: 42535998](https://pubmed.ncbi.nlm.nih.gov/42535998/) |
| Post cardiac surgery | 8 | 6 | 75% | [PMID: 9835202](https://pubmed.ncbi.nlm.nih.gov/9835202/) |
| Transplant recipients | 72 | 57 | 79% | [PMID: 32557938](https://pubmed.ncbi.nlm.nih.gov/32557938/) |

Within the same prospective cohort, Candida infective endocarditis killed 30.3% against 17.0% for non-fungal infective endocarditis, RR 1.78 (95% CI 1.05-3.01) on reconstructed counts ([PMID: 18283504](https://pubmed.ncbi.nlm.nih.gov/18283504/)). Fungal endocarditis therefore carries roughly twice the case fatality of bacterial endocarditis treated in the same units.

{{figure:plot_1.png|caption=Forest plot of pooled mortality across 8 series of fungal endocarditis, with the random-effects pooled estimate of 47.0% and the independent predictors of death.}}

{{figure:plot_2.png|caption=Independent predictors of death in fungal endocarditis, plotted on a log effect axis against the null.}}

### <i class="fa-solid fa-chart-column"></i> Finding 2: Aspergillus aetiology, immunocompromise and absence of source control determine death

In 250 proven adult cases, multivariable Cox regression identified three independent effects ([PMID: 34787939](https://pubmed.ncbi.nlm.nih.gov/34787939/)):

> "On multivariate analysis, Aspergillus endocarditis (HR 3.7, 95% CI 1.4-9.7; p = .009) and immunocompromised state (HR 2.8, 95% CI 1.24-6.3; p = .013) were independently associated with mortality."

> "Patients treated with surgery along antifungals had better survival (HR 0.20, 95% CI 0.09-0.42; p < .001) compared to those treated with antifungals alone."

The same series gives the aetiology split (Candida 49.6%, Aspergillus 30%, *Scedosporium* 3.2%), prosthetic valve endocarditis in 35.2%, injection drug use in 16%, recurrence in 10.4% and overall mortality 40%.

<i class="fa-solid fa-scale-balanced"></i> The surgical effect is contested. The prospective ICE-PCS and ICE-Plus cohort of 70 Candida endocarditis cases reports: *"Mortality was not affected by use of surgical therapy or choice of antifungal agent."* ([PMID: 25645855](https://pubmed.ncbi.nlm.nih.gov/25645855/)). This contradiction is addressed in the mechanistic model below and in the limitations.

### <i class="fa-solid fa-dna"></i> Finding 3: no causal human gene, with CARD9 as the susceptibility layer

MONDO:0042433 has no OMIM entry, no causal gene and no inheritance pattern. The relevant human genetics is the set of inborn errors of antifungal immunity. A review of 102 CARD9-deficient patients found candidiasis in 34.3%, dermatophytosis in 27.5% and phaeohyphomycosis in 23.5%, with 43 distinct CARD9 alterations, the commonest being D274fsX60 (21.6%), Q289X (17.7%) and Q295X (12.8%) ([PMID: 41688856](https://pubmed.ncbi.nlm.nih.gov/41688856/)). An independent series of 90 cases identified 32 CARD9 mutations, with homozygous p.Q295X linked to candidiasis ([PMID: 38483073](https://pubmed.ncbi.nlm.nih.gov/38483073/)). The molecular consequence is loss of NF-κB activation: *"CARD9 R70W failed to activate NF-κB and abrogated NF-κB activation by WT CARD9"* ([PMID: 30429846](https://pubmed.ncbi.nlm.nih.gov/30429846/)).

<i class="fa-solid fa-triangle-exclamation"></i> No CARD9 variant has been reported as a cause of fungal endocarditis specifically. The link from CARD9 to this disease is a mechanistic extrapolation, labelled as such throughout this report.

### <i class="fa-solid fa-circle-check"></i> Finding 4: two prognostic effects replicate across independent datasets

Fixed-effect combination of Meena 2022 (250 mixed fungal cases, Cox HRs) with Valerio 2022 (61 Aspergillus cases from GAMES plus literature, ORs) gives near-identical estimates with no between-study heterogeneity.

| Effect | Study 1 | Study 2 | Combined | Q, df 1 |
|---|---|---|---|---|
| Immunosuppression | HR 2.8 (1.24-6.3) | OR 4.09 (1.26-13.19) | 3.19 (1.65-6.16), z = 3.45, p = 5.6e-4 | 0.29, p = 0.592 |
| Cardiac surgery plus antifungal | HR 0.20 (0.09-0.42) | OR 0.22 (0.07-0.72) | 0.21 (0.11-0.39), z = -4.82, p = 1.4e-6 | 0.02, p = 0.894 |

> "A greater mortality was observed in immunosuppressed patients (59.4% vs. 24.1%, OR = 4.09, 95%CI = 1.26-13.19, p = .02), and lower mortality was associated with undergoing cardiac surgery plus azole therapy (28.1% vs. 65.5%, OR = 0.22, 95%CI = 0.07-0.72, p = .01)." ([PMID: 34931375](https://pubmed.ncbi.nlm.nih.gov/34931375/))

The disease is rare as a fraction of infective endocarditis. *"4528 patients with infectious endocarditis (IE) were included in the GAMES cohort, of them 10 (0.2%) were AE."* ([PMID: 34931375](https://pubmed.ncbi.nlm.nih.gov/34931375/)), giving 0.22% (95% CI 0.11-0.39%) for Aspergillus. All fungal causes accounted for 6 of 229 episodes, 2.62% (95% CI 1.10-5.32%), at a single Italian centre ([PMID: 24965217](https://pubmed.ncbi.nlm.nih.gov/24965217/)). An independent review states: *"Fungal endocarditis accounts for 1% to 3% of all infective endocarditis cases, is associated with high morbidity and mortality (>70%), and presents numerous challenges during clinical care."* ([PMID: 37439685](https://pubmed.ncbi.nlm.nih.gov/37439685/)).

{{figure:plot_3.png|caption=Cross-study replication of the two headline prognostic effects. The immunosuppression and source-control estimates from two independent datasets overlap almost exactly.}}

{{figure:plot_4.png|caption=Aetiology and valve distribution in fungal endocarditis, with Candida accounting for about half of cases and Aspergillus about 30%.}}

### <i class="fa-solid fa-microscope"></i> Finding 5: Als3 cadherin mimicry is the initiating molecular step

In vitro human cell evidence places the first mechanistic step at the endothelial surface. *"Therefore, Als3 is a fungal invasin that mimics host cell cadherins and induces endocytosis by binding to N-cadherin on endothelial"* cells ([PMID: 17311474](https://pubmed.ncbi.nlm.nih.gov/17311474/)). Als3 binds N-cadherin hgnc:1759 (CDH2) on endothelium and E-cadherin hgnc:1748 (CDH1) on epithelium. Latex beads coated with the recombinant N-terminal Als3 domain were endocytosed by CHO cells expressing human N-cadherin or E-cadherin; BSA-coated beads were not.

The uptake machinery is the host's own: *"These data indicate that C. albicans, like L. monocytogenes, hijacks the clathrin-dependent endocytic machinery to invade host cells."* ([PMID: 19416270](https://pubmed.ncbi.nlm.nih.gov/19416270/)). Depletion of clathrin, dynamin or cortactin strongly inhibits internalisation. Septin 7 hgnc:1717 (SEPTIN7) completes the complex: *"Affinity purification studies indicated that a complex containing N-cadherin and SEPT7 was recruited by C. albicans and that formation of this complex around C. albicans was mediated by the fungal Als3 and Ssa1 invasins."* ([PMID: 24345743](https://pubmed.ncbi.nlm.nih.gov/24345743/)).

The platelet arm is the counterweight, and it is the strongest in vivo evidence in the field. In the rabbit transaortic catheter model, *Candida albicans* resistant to thrombin-induced platelet microbicidal protein 1 produced significantly more severe endocarditis than an isogenic susceptible parent, 15 animals per group, p < 0.001 ([PMID: 8606104](https://pubmed.ncbi.nlm.nih.gov/8606104/)). Susceptibility to the same peptide predicted greater fluconazole efficacy in the same model ([PMID: 15273120](https://pubmed.ncbi.nlm.nih.gov/15273120/)).

### <i class="fa-solid fa-virus"></i> Finding 6: the Aspergillus branch is defined by culture negativity and large embolising vegetations

Valerio 2022 pooled 61 Aspergillus endocarditis cases: 55.7% male, median age 45 years, prior prosthetic valve surgery 34.4%, solid organ transplantation 19.7%, *A. fumigatus* 47.5%, *A. flavus* 24.6%, antifungals in 90.2%, heart surgery in 85.2%, mortality 52.5% ([PMID: 34931375](https://pubmed.ncbi.nlm.nih.gov/34931375/)).

> "Mainly affecting mitral (36.1%) and aortic valve (29.5%). Main isolated species were as follows: Aspergillus fumigatus (47.5%) and Aspergillus flavus (24.6%). Embolisms occurred in 54%."

Culture negativity is the operational problem: *"Blood cultures yield negative results in the case of various fungal infections, and for this reason, molecular diagnostic methods such as circulating cell-free DNA (cfDNA) and real-time polymerase chain reaction (PCR) are increasingly being used."* ([PMID: 42428660](https://pubmed.ncbi.nlm.nih.gov/42428660/)). Native-valve disease in 74 case reports from 1950 to 2022 gives the host picture: *"Immunocompromised status (patients with solid tumor/oncohematological cancer or transplanted patients) was confirmed to be the main risk factor for this rare opportunistic infection with a high rate of metastatic infection (above all, central nervous system) and mortality."* ([PMID: 37508286](https://pubmed.ncbi.nlm.nih.gov/37508286/)). In one proven case both galactomannan and beta-D-glucan were negative and the diagnosis came only from valve culture after replacement ([PMID: 41440662](https://pubmed.ncbi.nlm.nih.gov/41440662/)).

Pathogen-specific therapy follows: *"surgery is usually required and should be accompanied by long-term systemic antifungal therapy, such as echinocandin therapy for Candida endocarditis or voriconazole therapy for Aspergillus endocarditis"* ([PMID: 37439685](https://pubmed.ncbi.nlm.nih.gov/37439685/)).

### <i class="fa-solid fa-pills"></i> Finding 7: combination antifungal therapy raises the odds of a favourable outcome 3.6-fold

Two populations separated by about 50 years of age give statistically indistinguishable effects.

| Population | Combination | Monotherapy | OR (95% CI) | p |
|---|---|---|---|---|
| Neonates, [PMID: 25933094](https://pubmed.ncbi.nlm.nih.gov/25933094/) | 25/33 survived | 14/29 survived | 3.35 (1.14-9.85) | 0.036 |
| Adults, valve retained, [PMID: 21694646](https://pubmed.ncbi.nlm.nih.gov/21694646/) | 38/45 cured or improved | 11/19 cured or improved | 3.95 (1.17-13.32) | 0.049 |
| **Fixed-effect pooled** | | | **3.60 (1.61-8.07)** | **0.0019** |

Between-study Q = 0.039 on 1 df, p = 0.843.

> "Initiation with combined antifungal treatment was associated with lower mortality than monotherapy (24.2% vs. 51.7%, respectively, P = 0.036)" ([PMID: 25933094](https://pubmed.ncbi.nlm.nih.gov/25933094/))

> "Among 19 patients for whom fluconazole was administered as the sole antifungal therapy, 11 (58%) were cured or improved. In contrast, among 45 patients who received 1 or more other antifungal agents in addition to fluconazole, 38 (84%) were cured or improved (p = 0.02)." ([PMID: 21694646](https://pubmed.ncbi.nlm.nih.gov/21694646/))

Relapse runs at 10.5% combined (34/325, Jeffreys 95% CI 7.5-14.1%) across three series, and it happens late. *"36% of patients developed recurrent fungal prosthetic valve endocarditis, at an average of 25.8 months after their first operation for fungal prosthetic valve endocarditis."* ([PMID: 7893833](https://pubmed.ncbi.nlm.nih.gov/7893833/)). *"Two patients had 3 late relapses of fungal PVE up to 9 years after the preceding episode."* ([PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)). Long suppression answers this: *"Twenty of 21 (95%) patients who received fluconazole as chronic suppressive therapy for ≥6 months were cured."* ([PMID: 21694646](https://pubmed.ncbi.nlm.nih.gov/21694646/)).

{{figure:plot_5.png|caption=Combination antifungal therapy against monotherapy in two independent populations, neonates and adults with the valve retained, with the fixed-effect pooled odds ratio of 3.60.}}

### <i class="fa-solid fa-clock"></i> Finding 8: the neonatal variant is right-sided and catheter-anchored, with identical case fatality

Pana 2015 collected 71 neonatal cases from 1971 to 2013 ([PMID: 25933094](https://pubmed.ncbi.nlm.nih.gov/25933094/)):

> "Median birth weight was 940 g [interquartile range (IQR): 609], median gestational age 27 weeks (IQR: 6) and median postnatal age at diagnosis 20 days (IQR: 20). Ninety-two percent of the patients were premature. Right atrium was the most common vegetation site (63%). Seventy-one percent of the cases reported were associated with previous central venous catheters."

An independent review of 79 cases from 1983 to 2024 replicates the picture: *"Prematurity was predominant, with extremely low birth weight neonates being most affected. Congenital malformations were present in 10.2 % of cases."* and *"Catheter use was strongly associated with the majority of cases. The overall mortality rate was 38 %."* ([PMID: 40179651](https://pubmed.ncbi.nlm.nih.gov/40179651/)).

Right-sided involvement is 45/71 (63.4%) in neonates against at most 21/61 (34.4%) in adult Aspergillus endocarditis, Fisher exact p = 0.0016, RR 1.84 (95% CI 1.25-2.72, conservative because the adult count is an upper bound). Mortality does not differ by age: neonates 60/150 (40.0%) against adults 219/495 (44.2%), Fisher p = 0.397.

{{figure:plot_6.png|caption=Neonatal and adult fungal endocarditis compared. The anatomical site differs, with 63.4% right-sided disease in neonates against at most 34.4% in adults, while case fatality is the same (p = 0.397).}}

### <i class="fa-solid fa-circle-check"></i> Finding 9: removing the colonised surface reduces death by about 82%

Three independent estimates of source control, expressed as the effect on death, agree to within sampling error.

| Estimate | Design | Effect on death (95% CI) |
|---|---|---|
| Valve surgery plus antifungal, [PMID: 34787939](https://pubmed.ncbi.nlm.nih.gov/34787939/) | 250 adults, multivariable Cox | HR 0.20 (0.09-0.42) |
| Cardiac surgery plus antifungal, [PMID: 34931375](https://pubmed.ncbi.nlm.nih.gov/34931375/) | 61 Aspergillus cases | OR 0.22 (0.07-0.72) |
| Catheter removal, [PMID: 41193764](https://pubmed.ncbi.nlm.nih.gov/41193764/) | 158 paediatric invasive candidiasis episodes | 0.118 (0.040-0.356), inverted from OR 8.44 for retention |
| **Fixed-effect pooled** | | **0.179 (0.103-0.311)**, z = -6.08, p = 1.2e-9 |

Q = 0.742 on 2 df, p = 0.690, I² = 0.0%. An adult surgical cohort, an Aspergillus-only cohort and a paediatric candidaemia cohort give the same answer.

> "Catheter removal significantly reduced mortality (OR = 8.44, 95% CI: 2.81-25.3, p < 0.001)." ([PMID: 41193764](https://pubmed.ncbi.nlm.nih.gov/41193764/))

Guidance codifies the same principle: *"In candidaemia, removal of indwelling catheters is strongly recommended."* and *"Native valve endocarditis requires surgery within a week, while in prosthetic valve endocarditis, earlier surgery may be beneficial. The antifungal regimen of choice is liposomal amphotericin B +/- flucytosine."* ([PMID: 23137135](https://pubmed.ncbi.nlm.nih.gov/23137135/)).

{{figure:plot_7.png|caption=Three independent estimates of the effect of removing colonised foreign material on death, with the fixed-effect pooled ratio of 0.179 and zero between-study heterogeneity.}}

### <i class="fa-solid fa-vial"></i> Finding 10: blood culture has 12.5% sensitivity, so the Duke criteria depend on imaging and non-culture assays

Badiee 2014 used valve, vegetation and embolic material obtained at surgery as the reference standard ([PMID: 24915853](https://pubmed.ncbi.nlm.nih.gov/24915853/)):

> "Of 25 patients with suspected infective endocarditis (IE), 8 were found to have proven FE according to the direct culture results. The etiologic agents were Aspergillus niger (three cases), A. flavus (two cases), A. fumigatus (one case), and Candida albicans (two cases). Blood culture was positive in only 1 case."

> "The sensitivity, specificity, positive and negative predictive values, and positive and negative likelihood ratios of the results from the galactomannan test were 83.3%, 84.2%, 62.5%, 94.1%, 5.3, and 0.2; these same values, obtained from real-time PCR, were 87.5%, 94.4%, 87.5%, 94.4%, 15.6, and 0.14, respectively."

| Test | Sensitivity | Jeffreys 95% CI | Additional metrics |
|---|---|---|---|
| Blood culture | 12.5% (1/8) | 1.4-45.4% | surgical tissue reference standard |
| Transthoracic echocardiography | 60% (9/15) | 35.3-81.2% | [PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/) |
| Serum galactomannan | 83.3% | 44.2-98.1% | specificity 84.2%, LR+ 5.3, LR- 0.2 |
| Serum real-time PCR | 87.5% (7/8) | 54.6-98.6% | specificity 94.4%, LR+ 15.6, LR- 0.14 |
| Transoesophageal echocardiography | 100% (15/15) | 84.8-100% | [PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/) |

Both paired comparisons favour the newer test at the same significance. PCR detected 6 cases that blood culture missed with no discordance in the other direction, McNemar exact p = 0.031. Transoesophageal imaging detected 6 lesions that transthoracic imaging missed, also p = 0.031: *"Transesophageal echocardiography (sensitivity = 100%) was more useful than transthoracic echocardiography (sensitivity = 60%) in detecting lesions due to fungal PVE."* ([PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)).

Applied to a 20% pre-test probability, which fits a febrile patient with a prosthetic valve and sterile blood cultures, a positive galactomannan gives 57%, a positive PCR gives 80% and a negative PCR gives 3%.

{{figure:plot_8.png|caption=Diagnostic test performance in proven fungal endocarditis, with sensitivities and the post-test probability curves derived from the reported likelihood ratios.}}

### <i class="fa-solid fa-table"></i> Finding 11: every headline statistic reproduces

All statistics above were recomputed from raw counts and published interval estimates in a single script. The four effects that determine outcome, on one axis:

{{figure:plot_10.png|caption=The four pooled effects that determine outcome in mycotic endocarditis, on a log scale. Source control and combination antifungal therapy are protective; immunosuppression and Aspergillus aetiology are harmful.}}

---

## Mechanistic model

### The causal chain

The template requires an ordered causal chain. Each step names what it causes next, and steps that are inferred rather than demonstrated are marked.

1. A fungus enters the bloodstream from a catheter hub, a gut translocation site, an injection site or inhaled spores, which **leads to** transient or sustained fungaemia, HP:0034749 (Fungemia).
2. Circulating fungal cells reach the endocardial surface. On a damaged or prosthetic surface, pre-existing fibrin and platelet deposit, GO:0007596 (blood coagulation) and GO:0030168 (platelet activation), **provides** the adhesion substrate. On an intact surface the fungus must invade directly, which **leads to** step 3.
3. For *Candida*, the hyphal invasin Als3 binds host N-cadherin hgnc:1759 (CDH2) on endothelial cells CL:0000115 (endothelial cell) by mimicking the cadherin fold, which **results in** the endothelial cell being induced to engulf the fungus. Demonstrated in vitro ([PMID: 17311474](https://pubmed.ncbi.nlm.nih.gov/17311474/)).
4. Als3 and the heat shock protein invasin Ssa1, acting with host hgnc:1717 (SEPTIN7), **trigger** GO:0072583 (clathrin-dependent endocytosis) through clathrin, dynamin and cortactin, which **results in** fungal internalisation without active fungal effort ([PMID: 19416270](https://pubmed.ncbi.nlm.nih.gov/19416270/), [PMID: 24345743](https://pubmed.ncbi.nlm.nih.gov/24345743/)).
5. Internalisation and escape **lead to** endothelial damage and local GO:0007596 (blood coagulation), which **results in** fibrin and platelet deposition over the adherent fungus: the vegetation begins.
6. Within the vegetation the organism switches to GO:0030447 (filamentous growth) and builds GO:0044010 (single-species biofilm formation) through GO:0043708 (cell adhesion involved in biofilm formation), which **results in** an extracellular matrix that shields the fungus physically and metabolically.
7. The biofilm matrix **causes** reduced penetration and reduced activity of antifungal drugs, which **results in** a reservoir that survives systemic therapy. <i class="fa-solid fa-triangle-exclamation"></i> This step is inferred for the human vegetation. Biofilm drug tolerance is demonstrated in vitro and in catheter models; the human inference rests on the clinical pattern of relapse, not on measured drug concentration inside a human vegetation.
8. Platelets release thrombin-induced platelet microbicidal protein 1 into the vegetation, which **kills** susceptible fungal cells. Strains resistant to this peptide produce more severe disease, 15 rabbits per group, p < 0.001 ([PMID: 8606104](https://pubmed.ncbi.nlm.nih.gov/8606104/)).
9. Vegetation growth **leads to** three branches.
   - **Branch A, mechanical.** The vegetation fragments, which **causes** embolism to brain, spleen, kidney, retina, coronary arteries and limbs, producing HP:0001297 (Stroke) and HP:0002204 (Pulmonary embolism) for right-sided disease. 54% of Aspergillus cases embolise.
   - **Branch B, destructive.** Local invasion **causes** leaflet destruction and perivalvular abscess, which **results in** HP:0001659 (Aortic regurgitation) or HP:0001653 (Mitral regurgitation) and then HP:0001635 (Congestive heart failure).
   - **Branch C, disseminating.** Continuous seeding **causes** metastatic foci: endophthalmitis, HP:0002754 (Osteomyelitis), HP:0001369 (Arthritis), renal fungal balls with HP:0000083 (Renal insufficiency), and HP:0100806 (Sepsis).
10. For *Aspergillus*, the chain diverges at step 2. Tissue-invasive hyphae invade vessel walls, which **results in** large friable vegetations without sustained fungaemia. That **causes** persistently negative blood cultures, which **leads to** diagnostic delay, which **leads to** delayed source control and the observed 52.5% mortality.
11. Neutrophils CL:0000775 (neutrophil) and macrophages CL:0000235 (macrophage) mount GO:0050832 (defense response to fungus), but the avascular vegetation core **prevents** effective phagocyte access, which **results in** a protected niche. <i class="fa-solid fa-triangle-exclamation"></i> Inferred from the general histology of vegetations.
12. Failure to remove the colonised surface **leads to** persistence or relapse; removal **leads to** an 82% relative reduction in death. This is the terminal and most consequential step.

```dot
digraph mechanism {
  rankdir=TB;
  "Catheter / prosthesis /\ninhaled spores" -> "Fungaemia";
  "Fungaemia" -> "Als3 binds N-cadherin\non endothelium";
  "Als3 binds N-cadherin\non endothelium" -> "Clathrin-dependent\nendocytosis of hypha";
  "Clathrin-dependent\nendocytosis of hypha" -> "Endothelial damage +\nfibrin-platelet deposition";
  "Endothelial damage +\nfibrin-platelet deposition" -> "Vegetation";
  "Vegetation" -> "Biofilm on\nnon-vascularised surface";
  "Biofilm on\nnon-vascularised surface" -> "Antifungal drug\ntolerance" [style=dashed];
  "Biofilm on\nnon-vascularised surface" -> "Phagocyte exclusion" [style=dashed];
  "Antifungal drug\ntolerance" -> "Relapse\nmean 25.8 months";
  "Vegetation" -> "Embolism\n54% in Aspergillus";
  "Vegetation" -> "Valve destruction ->\nheart failure";
  "Vegetation" -> "Metastatic foci:\neye, bone, kidney";
  "Fungaemia" -> "Aspergillus:\nangioinvasive hyphae";
  "Aspergillus:\nangioinvasive hyphae" -> "Sterile blood cultures";
  "Sterile blood cultures" -> "Diagnostic delay";
  "Diagnostic delay" -> "Delayed source control";
  "Delayed source control" -> "Death 47%";
  "Relapse\nmean 25.8 months" -> "Death 47%";
  "Embolism\n54% in Aspergillus" -> "Death 47%";
  "Valve destruction ->\nheart failure" -> "Death 47%";
  "Source control:\nvalve or catheter removed" -> "Death 47%" [label="x0.179"];
  "Biofilm on\nnon-vascularised surface" -> "Source control:\nvalve or catheter removed";
}
```

### What the model explains

| Observation | Explained by |
|---|---|
| Mortality gradient 29% (device) to 79% (transplant) | removability of the biofilm substrate |
| Combination therapy helps but rarely cures | drugs reach planktonic cells, not biofilm |
| Relapse at 25.8 months, up to 9 years | viable organisms persist in retained material |
| 95% cure with ≥6 months azole suppression | continuous suppression of the protected reservoir |
| Aspergillus HR 3.7 for death | sterile cultures, diagnostic delay, delayed source control |
| Neonatal right-sided disease, same mortality | catheter tip delivers fungaemia to the right heart; downstream biology identical |

---

## The 15 template sections

### 1. Disease information

Mycotic endocarditis is infection of the endocardium UBERON:0002165 (endocardium), most often of a cardiac valve UBERON:0000946 (cardiac valve), by a fungus. The lesion is a vegetation: fibrin, platelets CL:0000233 (platelet), host inflammatory cells and fungal hyphae or yeast adherent to the valve surface. Fungal vegetations are larger and more friable than bacterial ones, so large emboli are common.

| Resource | Value | Status |
|---|---|---|
| Mondo | MONDO:0042433 | supplied with this request |
| Parent term | MONDO:0000565 (infective endocarditis) | retrieved from OLS4 |
| OMIM | none | correct; the disease is infectious |
| Orphanet | not retrieved | likely absent; fungal endocarditis is a complication rather than a listed rare disease entity |
| ICD-10, ICD-11, MeSH | not independently retrieved | <i class="fa-solid fa-triangle-exclamation"></i> reported as unavailable rather than recalled from memory |

Synonyms: Fungi caused endocarditis (disease); Fungi endocarditis (disease); fungal endocarditis; fungal infective endocarditis. In clinical use "fungal endocarditis" dominates. The word "mycotic" carries a second meaning in cardiovascular medicine, where "mycotic aneurysm" denotes an infected arterial aneurysm that is usually bacterial. That ambiguity is a known source of mis-indexing.

All human evidence here is aggregated at disease level: systematic reviews of published cases, multicentre registries (ICE-PCS, GAMES) and single-centre series. No individual patient dataset or EHR extract was available. Mechanistic evidence is from in vitro endothelial infection assays and a rabbit catheter model.

### 2. Etiology

**Primary cause: infection.** There is no genetic lesion in the patient, no toxin and no autoimmune trigger. Species with retrieved taxon identifiers: NCBITaxon:5476 (Candida albicans), NCBITaxon:5480 (Lodderomyces parapsilosis), the OLS4 label for *Candida parapsilosis*, NCBITaxon:5482 (Candida tropicalis), NCBITaxon:498019 (Candidozyma auris), the current label for *Candida auris*, NCBITaxon:746128 (Aspergillus fumigatus), NCBITaxon:5059 (Aspergillus flavus). *Histoplasma capsulatum* NCBITaxon:5037 (Histoplasma capsulatum) and other endemic fungi are reported but rare.

**Genetic risk factors.** No causal variant, no GWAS locus, no established susceptibility allele specific to fungal endocarditis. The relevant layer is inborn errors of antifungal immunity, chiefly autosomal recessive hgnc:16391 (CARD9) deficiency signalling through hgnc:989 (BCL10), hgnc:6819 (MALT1) and hgnc:25574 (TRIM62) downstream of C-type lectin receptors, supporting GO:0072539 (T-helper 17 cell differentiation). Related genes affecting antifungal immunity include *IL17A*, *IL17F*, *IL17RA*, *IL17RC*, *STAT1* gain of function and *STAT3* ([PMID: 35863627](https://pubmed.ncbi.nlm.nih.gov/35863627/)).

**Environmental and clinical risk factors.** These dominate: prosthetic valve endocarditis 35.2% and injection drug use 16% of 250 adult cases; prior prosthetic valve surgery 34.4% and solid organ transplantation 19.7% of 61 Aspergillus cases; prematurity in 92% and prior central venous catheter in 71% of 71 neonatal cases. Other exposures: candidaemia from any source, long catheter dwell times, broad-spectrum antibacterial therapy, neutropenia, haemodialysis, parenteral nutrition, and prior bacterial endocarditis (38% in [PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)). Immunosuppression carries a pooled effect on death of 3.19 (95% CI 1.65-6.16).

**Protective factors.** No genetic protective variant is known. The protective factors are interventions: prompt removal of intravascular catheters, removal or replacement of infected prosthetic material, and early treatment of candidaemia before a vegetation forms.

**Gene-environment interaction.** <i class="fa-solid fa-circle-question"></i> Not demonstrated. The plausible untested interaction is that a host with impaired CARD9-dependent GO:0050832 (defense response to fungus) tolerates a smaller fungal inoculum before a vegetation establishes. No cohort has genotyped fungal endocarditis patients for inborn errors of immunity.

### 3. Phenotypes

No pathognomonic phenotype. The presentation is infective endocarditis with an unusually high embolic burden and an unusually sterile blood culture.

| Phenotype | Type | HP term | Frequency and source |
|---|---|---|---|
| Fever | symptom | HP:0001945 (Fever) | 83% of 16 fungal prosthetic valve cases ([PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)). Three of 53 infective endocarditis patients presented euthermic ([PMID: 30347946](https://pubmed.ncbi.nlm.nih.gov/30347946/)), so absence does not exclude |
| Embolic event | clinical sign | HP:0001297 (Stroke), HP:0002204 (Pulmonary embolism) | 54% of 61 Aspergillus cases; stroke in 32% of 16 fungal prosthetic valve cases |
| Vegetation, abnormal valve morphology | physical manifestation | HP:0001654 (Abnormal heart valve morphology), HP:0001627 (Abnormal heart morphology) | defining lesion |
| Congestive heart failure | clinical sign | HP:0001635 (Congestive heart failure) | frequency not extracted |
| Aortic regurgitation | clinical sign | HP:0001659 (Aortic regurgitation) | follows aortic valve destruction |
| Mitral regurgitation | clinical sign | HP:0001653 (Mitral regurgitation) | mitral valve involved in 36.1% of Aspergillus cases |
| Fungaemia | laboratory abnormality | HP:0034749 (Fungemia) | positive in 1 of 8 surgically proven cases |
| Sepsis | clinical sign | HP:0100806 (Sepsis) | frequency not extracted |
| Splenomegaly | physical manifestation | HP:0001744 (Splenomegaly) | 2 of 16 neonates and infants ([PMID: 7789013](https://pubmed.ncbi.nlm.nih.gov/7789013/)) |
| Petechiae | physical manifestation | HP:0000967 (Petechiae) | 2 of 16 neonates |
| Renal insufficiency | laboratory abnormality | HP:0000083 (Renal insufficiency) | renal fungal balls and amphotericin B toxicity ([PMID: 22333013](https://pubmed.ncbi.nlm.nih.gov/22333013/)) |
| Anaemia | laboratory abnormality | HP:0001903 (Anemia) | typical of subacute endocarditis |
| Elevated C-reactive protein | laboratory abnormality | HP:0011227 (Elevated circulating C-reactive protein concentration) | typical, non-specific |
| Cerebral haemorrhage | clinical sign | HP:0001342 (Cerebral hemorrhage) | from mycotic aneurysm rupture |
| Weight loss, night sweats | symptoms | HP:0001824 (Weight loss), HP:0030166 (Night sweats) | constitutional features of the indolent course |
| Osteomyelitis, arthritis | secondary infection | HP:0002754 (Osteomyelitis), HP:0001369 (Arthritis) | arthritis in 2 of 16 neonates |
| Prematurity | predisposing state | HP:0001622 (Premature birth) | 92% of 71 neonatal cases |

<i class="fa-solid fa-triangle-exclamation"></i> Two concepts are left unannotated rather than guessed: myocardial or perivalvular abscess, and endogenous endophthalmitis. Endophthalmitis matters here: Candida endocarditis carries an odds ratio of 1.84 for endogenous endophthalmitis among 98,783 hospitalised candidaemia patients ([PMID: 33075547](https://pubmed.ncbi.nlm.nih.gov/33075547/)).

**Onset, severity, progression.** Onset spans the life course, from postnatal day 20 in extremely premature neonates to the eighth decade. Severity is uniformly high; this disease has no mild form. Progression is subacute and smouldering, punctuated by abrupt embolic events, and relapsing when infected material is retained.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data for fungal endocarditis were found. Per-phenotype impact can only be inferred: stroke and limb-threatening embolism produce lasting disability, valve replacement commits the patient to lifelong anticoagulation, and retained prosthetic material commits the patient to lifelong oral azole therapy with its drug interaction burden ([PMID: 37158828](https://pubmed.ncbi.nlm.nih.gov/37158828/)).

### 4. Genetic and molecular information

**Causal genes: none.** No OMIM entry, no pathogenic variant, no ACMG/AMP classification, no gnomAD allele frequency, no somatic versus germline distinction, no chromosomal abnormality. Genetic testing has no diagnostic role.

**Susceptibility genes, as a separate layer.** hgnc:16391 (CARD9), with hgnc:989 (BCL10), hgnc:6819 (MALT1) and hgnc:25574 (TRIM62). Biallelic loss of function causes invasive fungal disease. No endocarditis case reported.

**Host genes with a demonstrated mechanistic role in invasion, normal in the patient.** hgnc:1759 (CDH2), N-cadherin, bound by Als3; hgnc:1748 (CDH1), E-cadherin, the epithelial counterpart; hgnc:1717 (SEPTIN7), required with Als3 and Ssa1 for endothelial invasion.

**Fungal genetics is where the actionable variation sits.** *ERG11* and *TAC1B* changes and *MRR1* gain of function in *Candida parapsilosis*, where a single G982E substitution raised the fluconazole MIC above 256 µg/mL and caused treatment failure in vivo ([PMID: 42696756](https://pubmed.ncbi.nlm.nih.gov/42696756/)). A useful negative: *MSH2* point mutations in *Candida glabrata* did not correlate with resistance ([PMID: 30397068](https://pubmed.ncbi.nlm.nih.gov/30397068/)).

**Epigenetics.** <i class="fa-solid fa-circle-xmark"></i> No DNA methylation, histone modification or chromatin study of host tissue in fungal endocarditis was found. Not applicable in the current evidence base.

### 5. Environmental information

**Infectious agents** are the entire aetiology; see section 2.

**Clinical environment.** The dominant exposure is iatrogenic hardware: central venous catheters, prosthetic valves and cardiac implantable electronic devices.

**Lifestyle.** Injection drug use accounts for 16% of adult cases and carries an odds ratio of 3.12 for endogenous endophthalmitis in candidaemia ([PMID: 33075547](https://pubmed.ncbi.nlm.nih.gov/33075547/)). No dietary, smoking, alcohol or occupational exposure has been linked to this disease.

**Toxins, radiation, pollution.** <i class="fa-solid fa-circle-xmark"></i> No evidence of a role. Not applicable.

### 6. Mechanism and pathophysiology

The ordered causal chain and the Graphviz diagram are given in the mechanistic model section above. Supporting detail follows.

**Molecular pathways.** The demonstrated pathway is host endocytic machinery hijacked by fungal invasins: cadherin engagement, clathrin and dynamin recruitment, cortactin and septin scaffolding. On the host defence side, C-type lectin receptor signalling through the CARD9-BCL10-MALT1 signalosome drives NF-κB-dependent transcription and GO:0072539 (T-helper 17 cell differentiation). <i class="fa-solid fa-triangle-exclamation"></i> The specific GO term for positive regulation of NF-κB transcription factor activity returned a wrong match on lookup and is left unannotated.

**Cellular processes.** GO:0006898 (receptor-mediated endocytosis) and GO:0072583 (clathrin-dependent endocytosis) in endothelium; GO:0030168 (platelet activation) and GO:0007596 (blood coagulation) in the vegetation; GO:0042710 (biofilm formation) and GO:0030447 (filamentous growth) in the fungus; GO:0050832 (defense response to fungus) in the host phagocyte compartment.

**Protein dysfunction.** No host protein is misfolded or mutated. The relevant protein biology is fungal: Als3 mimics the host cadherin binding interface, and secreted aspartic proteases carried on fungal extracellular vesicles contribute to virulence, demonstrated by loss of lethality in *sap1/2/3Δ* and *sap9Δ* strains ([PMID: 42899683](https://pubmed.ncbi.nlm.nih.gov/42899683/)).

**Immune involvement.** Immunodeficiency is permissive rather than causal, with a pooled effect on death of 3.19. There is no autoimmune component. Chronic inflammation within the vegetation contributes to tissue destruction.

**Metabolic, epigenetic and omics profiling.** <i class="fa-solid fa-circle-xmark"></i> No transcriptomic, proteomic, metabolomic or lipidomic study of human fungal endocarditis tissue was found. No single-cell or spatial dataset. No CRISPR or RNAi screen specific to this disease. The nearest functional genomics work is a transposon insertion-site screen of *Streptococcus canis* adhesion to endothelium under shear ([PMID: 42445851](https://pubmed.ncbi.nlm.nih.gov/42445851/)), a bacterial model of the same adhesion step, cited only as a methodological analogue.

### 7. Anatomical structures affected

**Organ level, primary.** The heart: endocardium UBERON:0002165 (endocardium) and cardiac valves UBERON:0000946 (cardiac valve). Adult left-sided predominance, mitral UBERON:0002135 (mitral valve) 36.1% and aortic UBERON:0002137 (aortic valve) 29.5%. Neonatal right-sided predominance, right cardiac atrium UBERON:0002078 (right cardiac atrium) 63%, with the tricuspid valve UBERON:0002134 (tricuspid valve) also involved. Prosthetic valves and device leads are frequent sites and have no UBERON term.

**Organ level, secondary.** Brain (embolic stroke, mycotic aneurysm, haemorrhage), spleen, kidney, eye, lung (right-sided septic emboli), bone and joints, coronary arteries, limbs. Systems: cardiovascular primarily, then nervous, renal, ocular, respiratory and musculoskeletal.

**Tissue and cell level.** Valve-surface endothelium CL:0000115 (endothelial cell) is the point of entry. The vegetation is organised fibrin and platelet CL:0000233 (platelet) matrix. Infiltrating cells are neutrophils CL:0000775 (neutrophil) and macrophages CL:0000235 (macrophage). Valve connective tissue is destroyed by direct hyphal invasion and local proteolysis. The epithelial counterpart receptor for the mucosal route of entry is hgnc:1748 (CDH1).

**Subcellular level.** The host compartment that matters is the clathrin-coated endocytic apparatus at the endothelial plasma membrane. <i class="fa-solid fa-triangle-exclamation"></i> Specific GO cellular component terms were not looked up and are therefore not given.

**Lateralization.** Left-sided in adults, right-sided in neonates and in people who inject drugs. Bilateral cardiac involvement occurs but is uncommon. Left-sided lesions embolise systemically, right-sided lesions embolise to the lung.

### 8. Temporal development

**Onset age.** Bimodal by mechanism. Neonatal onset at a median postnatal age of 20 days in extremely premature infants of median birth weight 940 g and median gestational age 27 weeks. Adult onset at a median age of 45 years in the Aspergillus series. Prosthetic valve cases span 8 days to 3.4 years after valve replacement, mean patient age 51 years ([PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)).

**Onset pattern.** Subacute and insidious in most cases. Acute presentation occurs when the first manifestation is a major embolus: stroke was the presenting event in 32% of fungal prosthetic valve cases.

**Stages.** <i class="fa-solid fa-circle-question"></i> No formal staging system exists. A practical sequence drawn from the series reviewed: (i) fungaemia or local inoculation without cardiac lesion; (ii) established vegetation, often fever alone; (iii) embolic and destructive complications; (iv) heart failure, sepsis or multi-organ involvement; (v) post-treatment latency with viable organisms in retained material, from which relapse arises.

**Progression rate and course.** The Aspergillus branch progresses fastest, HR 3.7 for death. The course is relapsing-remitting when infected material is retained: 10.4% of 250 cases, 6.2% of 64 cases treated without valve replacement, 36.4% of 11 fungal prosthetic valve cases at a mean of 25.8 months, combined 10.5%. Longest documented relapse interval 9 years.

**Duration.** Never self-limited. Treated disease needs weeks of intravenous therapy and a mean of 134 days for a successful fluconazole-containing regimen. When the prosthesis cannot be removed, treatment is lifelong.

**Remission.** Treatment-induced only. Spontaneous resolution has not been described.

**Critical periods.** Two windows. During candidaemia, before a vegetation forms, when catheter removal and prompt antifungal therapy prevent the disease outright. And the first week after diagnosis of native valve disease, where ESCMID places surgery.

### 9. Inheritance and population

**Inheritance: not applicable.** No inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effect, consanguinity contribution or carrier frequency, because there is no causal gene. Genetic counselling has no role.

**Epidemiology.** Aspergillus accounted for 10 of 4,528 infective endocarditis episodes in GAMES, 0.22% (95% CI 0.11-0.39%). All fungal causes accounted for 6 of 229 episodes, 2.62% (95% CI 1.10-5.32%), at a single Italian centre. Reviews quote 1-3% of all infective endocarditis. One series puts fungal prosthetic valve endocarditis below 0.1% incidence against 2-4% for prosthetic valve endocarditis overall ([PMID: 9587868](https://pubmed.ncbi.nlm.nih.gov/9587868/)). <i class="fa-solid fa-triangle-exclamation"></i> Population incidence and prevalence per 100,000 have not been estimated; the disease is counted as a fraction of infective endocarditis, not as a standalone registry entity.

In paediatric healthcare-associated infective endocarditis the fungal share is much higher: *Candida* was the leading cause at 8 of 30 cases, 27% ([PMID: 21289530](https://pubmed.ncbi.nlm.nih.gov/21289530/)).

**Demographics.** Male 55.7% in the Aspergillus series. No ethnic group has a reported excess of fungal endocarditis itself, although among candidaemia patients the risk of endogenous endophthalmitis differs by group, with odds ratios of 1.58 for Hispanic, 3.51 for Asian or Pacific Islander and 5.22 for Native American patients against White patients ([PMID: 33075547](https://pubmed.ncbi.nlm.nih.gov/33075547/)). Geographic distribution follows healthcare intensity rather than climate. There are no endemic areas and no geographic variant distribution, since there are no variants.

**Age distribution.** Two peaks. Mortality does not differ between them: neonates 40.0% against adults 44.2%, p = 0.397.

### 10. Diagnostics

Covered quantitatively in Finding 10. Supplementary points:

**Other tests.** Broad-range fungal PCR on blood detected fungal superinfection of bacterial endocarditis in the 2 culture-confirmed patients and in no control ([PMID: 12642937](https://pubmed.ncbi.nlm.nih.gov/12642937/)), supporting specificity at the cost of sensitivity in that small series. Histopathology of the resected valve with fungal stains and culture of the vegetation remain the definitive confirmation. Blood cultures should still be drawn: they establish the species when positive, and a positive blood culture in candidaemia mandates transoesophageal echocardiography and fundoscopy ([PMID: 23137135](https://pubmed.ncbi.nlm.nih.gov/23137135/)). Chemical entities relevant to serology: CHEBI:27680 (galactomannan) and CHEBI:37671 ((1->3)-beta-D-glucan).

**Clinical criteria.** The modified Duke criteria, the 2015 Duke-ESC revision and the 2023 Duke-ISCVID and Duke-ESC revisions are the framework. The 2023 revisions matter here because they broaden microbiological evidence beyond culture, which is what a 12.5% culture sensitivity demands. Differential diagnosis: bacterial infective endocarditis including fastidious and intracellular organisms (*Coxiella*, *Bartonella*, *Tropheryma*), non-bacterial thrombotic endocarditis, Libman-Sacks endocarditis, cardiac myxoma, valve thrombus and papillary fibroelastoma. Features favouring a fungal cause: sterile blood cultures with a large vegetation, a major embolic event, a prosthetic valve or long-dwell catheter, and immunosuppression.

**Genetic testing: not applicable.** WGS, WES, gene panels, single gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no role in diagnosing this disease. The one defensible genetic investigation runs in the opposite direction: sequencing the fungal isolate for resistance determinants such as *ERG11*, *TAC1B* and *MRR1*.

<i class="fa-solid fa-lightbulb"></i> One exception for the knowledge base: a child or young adult with invasive fungal disease at multiple sites and no iatrogenic portal of entry warrants evaluation for an inborn error of antifungal immunity including hgnc:16391 (CARD9). That is screening of the host, not diagnosis of the endocarditis.

**Screening of asymptomatic individuals.** No newborn screening, no carrier screening, no cascade screening. The nearest equivalent is targeted echocardiography in every patient with candidaemia, which is secondary prevention.

### 11. Outcome and prognosis

Mortality and prognostic factors are given in Findings 1, 2, 4 and 9. Additional detail:

**Long-term survival.** Five-year survival is reported in one series: 55% with an aggressive strategy of perioperative amphotericin B, radical debridement, tissue valve replacement and chronic oral azole suppression ([PMID: 7893833](https://pubmed.ncbi.nlm.nih.gov/7893833/)). A tertiary centre reported 87% in-hospital and 67% overall survival at a mean follow-up of 4.5 years with combined valve replacement and amphotericin B ([PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/)).

**Morbidity and complications.** Stroke and systemic embolism with lasting neurological deficit, heart failure from valve destruction, perivalvular abscess, renal failure from infarction, fungal balls and amphotericin B nephrotoxicity, endophthalmitis with vision loss, metastatic bone and joint infection, repeat cardiac surgery for relapse, and in retained-prosthesis patients a lifetime of azole therapy with QT prolongation and drug interactions. <i class="fa-solid fa-triangle-exclamation"></i> No GBD, ICF or disability-adjusted estimates exist for this disease specifically.

**Prognostic biomarkers.** <i class="fa-solid fa-circle-question"></i> None validated. Serial galactomannan and (1→3)-β-D-glucan are used to follow Aspergillus and Candida disease, but no study established either as a validated prognostic marker in endocarditis.

**Additional paediatric prognostic data.** A series of 25 Candida endocarditis episodes found thrombotic endocarditis carried RR 4.74 for death (χ² p = 0.004) and multidrug-resistant bacterial co-infection RR 2.0, not significant ([PMID: 30725003](https://pubmed.ncbi.nlm.nih.gov/30725003/)).

### 12. Treatment

| Agent | Class and mechanism | CHEBI | NCIT |
|---|---|---|---|
| Amphotericin B | polyene, binds ergosterol and permeabilises the fungal membrane | CHEBI:2682 (amphotericin B) | NCIT:C238 (Amphotericin B) |
| Liposomal amphotericin B | lipid formulation, less nephrotoxic | | NCIT:C1566 (Liposomal Amphotericin B) |
| Flucytosine | pyrimidine analogue, inhibits fungal DNA and RNA synthesis | CHEBI:5100 (flucytosine) | NCIT:C501 (Flucytosine) |
| Fluconazole | triazole, inhibits lanosterol 14α-demethylase | CHEBI:46081 (fluconazole) | NCIT:C500 (Fluconazole) |
| Voriconazole | triazole with Aspergillus activity | CHEBI:10023 (voriconazole) | NCIT:C1707 (Voriconazole) |
| Isavuconazole | triazole without QT prolongation, used for lifelong suppression when fluconazole is contraindicated | CHEBI:85979 (isavuconazole) | NCIT:C64543 (Isavuconazole) |
| Caspofungin | echinocandin, inhibits (1→3)-β-D-glucan synthase | CHEBI:474180 (caspofungin) | NCIT:C28910 (Caspofungin) |
| Micafungin | echinocandin | | NCIT:C1850 (Micafungin) |

General class terms: NCIT:C514 (Antifungal Agent), NCIT:C15704 (Antifungal Therapy). Procedure terms: NCIT:C17173 (Surgery), NCIT:C15329 (Surgical Procedure), NCIT:C99546 (Cardiac Valve Procedure), NCIT:C168093 (Valve Replacement).

**Treatment algorithm.**

1. Confirm the diagnosis with transoesophageal echocardiography, blood cultures, and galactomannan or fungal PCR when cultures are sterile.
2. Start liposomal amphotericin B with or without flucytosine as induction. Echinocandins are the alternative induction class and were used successfully after amphotericin B failure in a preterm infant ([PMID: 22333013](https://pubmed.ncbi.nlm.nih.gov/22333013/)).
3. Remove the source. Catheter removal in candidaemia; surgery within a week for native valve disease; earlier surgery for prosthetic valve disease. Radical debridement with homograft or tissue valve replacement is the described technique for aortic prosthetic disease with periannular abscess ([PMID: 9587868](https://pubmed.ncbi.nlm.nih.gov/9587868/)).
4. Step down to an oral azole once the patient is stable and the isolate is susceptible.
5. Continue suppression. Indefinite when prosthetic material is retained; 20 of 21 patients given ≥6 months of fluconazole suppression were cured.
6. Follow long term. Relapse occurs at a mean of 25.8 months and up to 9 years.

**Pharmacogenomics.** Host pharmacogenomics is relevant for voriconazole through *CYP2C19* metaboliser status. <i class="fa-solid fa-triangle-exclamation"></i> No study specific to fungal endocarditis was retrieved, so this is general antifungal pharmacology applied here. The pharmacogenomics that drives outcome is fungal: *MRR1* G982E in *Candida parapsilosis*.

**Advanced therapeutics.** <i class="fa-solid fa-circle-xmark"></i> Gene therapy, cell therapy, RNA-based therapy, host-targeted small molecules and immunotherapy have no established role and no clinical trial programme for this disease. Two experimental directions exist. Recombinant tissue plasminogen activator was used to clear *Candida albicans* vegetations in an extremely low birth weight preterm infant ([PMID: 20492524](https://pubmed.ncbi.nlm.nih.gov/20492524/), single case). Incorporation of liposome-encapsulated amphotericin into prosthetic valve material has been proposed to prevent recurrence ([PMID: 10687888](https://pubmed.ncbi.nlm.nih.gov/10687888/)), a hypothesis without experimental data. Chemosensitisation of azole-resistant *Candida albicans* with dehydronuciferine gave fractional inhibitory concentration indices of 0.063-0.265 and improved larval survival ([PMID: 42708603](https://pubmed.ncbi.nlm.nih.gov/42708603/)), which is preclinical.

**Adverse events.** Amphotericin B nephrotoxicity and infusion reactions, flucytosine myelosuppression requiring level monitoring, azole hepatotoxicity, QT prolongation that contraindicated fluconazole in one documented case ([PMID: 37158828](https://pubmed.ncbi.nlm.nih.gov/37158828/)), and the drug interaction burden of long-term azoles. Surgery carries its own mortality: postoperative mortality was 36.4% in neonates ([PMID: 40179651](https://pubmed.ncbi.nlm.nih.gov/40179651/)).

<i class="fa-solid fa-scale-balanced"></i> **Where the algorithm is contested.** A paediatric series of 25 Candida endocarditis episodes found higher mortality in patients who underwent vegetation resection, 66.7%, RR 3.16, χ² p = 0.029 ([PMID: 30725003](https://pubmed.ncbi.nlm.nih.gov/30725003/)). This runs opposite to the adult surgical data and reads as confounding by indication in the other direction: the sickest children with the largest vegetations were the ones operated on. Recorded rather than discarded.

### 13. Prevention

**Primary prevention.** No vaccine, no primary prevention in the general population. Primary prevention here means preventing candidaemia and preventing endocardial colonisation once candidaemia occurs. The strongest intervention is catheter removal, with mortality odds ratio 8.44 for retention in 158 paediatric invasive candidiasis episodes.

Antifungal prophylaxis has a narrow evidence-supported indication that does not include cardiac surgery: *"Prophylactic usage of fluconazole is supported in patients with recent abdominal surgery and recurrent gastrointestinal perforations or anastomotic leakages."* ([PMID: 23137135](https://pubmed.ncbi.nlm.nih.gov/23137135/)). <i class="fa-solid fa-circle-xmark"></i> No trial supports routine antifungal prophylaxis before valve replacement.

**Secondary prevention.** Every patient with candidaemia should have transoesophageal echocardiography and fundoscopy before endocardial and ocular involvement becomes clinically obvious, with blood cultures repeated daily until negative. In the neonatal unit this means echocardiography in any premature infant with a catheter and a positive fungal blood culture.

**Tertiary prevention.** Indefinite oral azole suppression when infected prosthetic material is retained, with 95% cure in those suppressed for 6 months or longer, and isavuconazole as the alternative when fluconazole is contraindicated by QT prolongation. Long-term follow-up is required because relapse occurs years later.

**Not applicable.** Immunisation, population screening programmes, genetic screening, carrier screening, preimplantation genetic diagnosis, prenatal testing, genetic counselling, risk stratification by genotype, vector control and environmental decontamination. Behavioural intervention has one narrow application: harm reduction and needle exchange reduce injection-related endocarditis, which accounts for 16% of adult cases, though no study has measured the effect on the fungal subset.

### 14. Other species and natural disease

**Taxonomy of the affected host.** Humans. The species used in model systems are *Oryctolagus cuniculus* NCBITaxon:9986 (Oryctolagus cuniculus), *Mus musculus* NCBITaxon:10090 (Mus musculus) and *Galleria mellonella* NCBITaxon:7137 (Galleria mellonella), all induced models rather than natural disease.

**Breed.** Not applicable. No VBO terms are given because VBO is outside the permitted ontology list and no breed predisposition exists for an acquired fungal infection.

**Orthologous genes.** Not applicable, since there is no disease gene. The host receptors the fungus exploits (CDH2, SEPTIN7) are conserved across mammals, which is why the rabbit model works, but they are not disease genes.

<i class="fa-solid fa-circle-xmark"></i> **Natural disease in other species: not available.** Targeted searches of the veterinary literature returned no series of naturally occurring fungal endocarditis in companion animals, livestock or wildlife. What the searches returned was bacterial: *Streptococcus canis* endocarditis in dogs ([PMID: 42445851](https://pubmed.ncbi.nlm.nih.gov/42445851/), [PMID: 40741973](https://pubmed.ncbi.nlm.nih.gov/40741973/)), *Bartonella* endocarditis and myocarditis in dogs ([PMID: 41296553](https://pubmed.ncbi.nlm.nih.gov/41296553/)), and *Paenibacillus lautus* endocarditis in a dog. One review of canine infective endocarditis states: *"Staphylococcus spp., Streptococcus spp., and Escherichia coli are the most commonly isolated bacteria causing infective endocarditis in dogs"* without listing a fungal cause ([PMID: 40468308](https://pubmed.ncbi.nlm.nih.gov/40468308/)). This is an absence in the evidence base reviewed here rather than a confirmed zero: sporadic veterinary case reports may exist outside the queries run.

The absence is mechanistically consistent. Human fungal endocarditis is overwhelmingly iatrogenic, driven by long-dwell central venous catheters, prosthetic valves and transplant immunosuppression, and those exposures are rare in animals.

**Comparative pathology.** The rabbit model reproduces the human vegetation faithfully enough to test pathogenesis hypotheses, which argues the underlying endothelial and platelet biology is conserved among mammals. No cross-species comparison of natural disease is possible given the absence above.

**Zoonotic potential: none.** *Candida albicans* and *Aspergillus fumigatus* are not transmitted from animals to humans in a way that causes endocarditis. *Aspergillus* is acquired from environmental spores. *Candida auris* spreads person to person in hospitals, but what spreads is colonisation, not endocarditis.

### 15. Model organisms

**Rabbit transaortic catheter model, the reference system.** A polyethylene catheter is passed across the aortic valve of *Oryctolagus cuniculus* NCBITaxon:9986 (Oryctolagus cuniculus) to produce sterile vegetations, followed by intravenous challenge with *Candida albicans*. It recapitulates the human lesion: vegetation on a damaged valve, measurable fungal burden per gram of vegetation, renal and splenic seeding, and a response to antifungal therapy that tracks clinical experience. Two results from this model are the strongest mechanistic evidence in the report because they are in vivo and controlled: tPMP-1 resistance increased disease severity (15 animals per group, p < 0.001, [PMID: 8606104](https://pubmed.ncbi.nlm.nih.gov/8606104/)), and tPMP-1 susceptibility predicted fluconazole efficacy ([PMID: 15273120](https://pubmed.ncbi.nlm.nih.gov/15273120/)). The model has also been used for antifungal comparison and for combination therapy studies ([PMID: 9174196](https://pubmed.ncbi.nlm.nih.gov/9174196/), [PMID: 10582868](https://pubmed.ncbi.nlm.nih.gov/10582868/), [PMID: 11158745](https://pubmed.ncbi.nlm.nih.gov/11158745/)).

<i class="fa-solid fa-triangle-exclamation"></i> Limitations: rabbits are immunocompetent and the model is acute, so it does not reproduce the transplant or neutropenic context that carries 79% mortality in humans, nor the years-long relapse behaviour, nor Aspergillus disease.

**Mouse.** *Mus musculus* NCBITaxon:10090 (Mus musculus) is used for disseminated candidiasis, including the neutropenic model ([PMID: 9174196](https://pubmed.ncbi.nlm.nih.gov/9174196/)) and intraperitoneal challenge where *Candida albicans* extracellular vesicles worsened lethality only when co-injected with yeast, while vaccination with the same vesicles protected immunosuppressed mice ([PMID: 42899683](https://pubmed.ncbi.nlm.nih.gov/42899683/)). <i class="fa-solid fa-circle-xmark"></i> No mouse model of fungal endocarditis specifically was identified.

**Invertebrate.** *Galleria mellonella* NCBITaxon:7137 (Galleria mellonella) larvae are the standard rapid virulence screen, appearing in six recent *Candida* virulence papers: attenuated virulence after microaerobic adaptation in *Candida auris* ([PMID: 43061122](https://pubmed.ncbi.nlm.nih.gov/43061122/)), the virulence cost of azole resistance mutations in genitourinary *Candida albicans* ([PMID: 43025587](https://pubmed.ncbi.nlm.nih.gov/43025587/)), the in vivo consequence of *MRR1* G982E ([PMID: 42696756](https://pubmed.ncbi.nlm.nih.gov/42696756/)), the contribution of vesicle-borne secreted aspartic proteases ([PMID: 42899683](https://pubmed.ncbi.nlm.nih.gov/42899683/)), antifungal chemosensitiser efficacy ([PMID: 42708603](https://pubmed.ncbi.nlm.nih.gov/42708603/)) and oxidative stress effects on *Candida parapsilosis* virulence ([PMID: 43130691](https://pubmed.ncbi.nlm.nih.gov/43130691/)). *Galleria* has no heart valve and no platelets, so it models fungal virulence and drug efficacy, not endocarditis.

**In vitro systems.** Human endothelial monolayers CL:0000115 (endothelial cell) are where the invasion mechanism was worked out. Biofilm assays on polystyrene and catheter material measure GO:0042710 (biofilm formation) and antifungal tolerance. A microfluidic endothelial infection assay under venous-range shear stress has been used for the analogous bacterial adhesion problem ([PMID: 42445851](https://pubmed.ncbi.nlm.nih.gov/42445851/)), a design directly transferable to fungal adhesion.

**Genetic models.** Knockout, knock-in, conditional and humanised mouse lines exist for host immune genes, but no model carries a "fungal endocarditis gene", because none exists. The genetic manipulation that matters is on the fungal side: *als3Δ*, *ssa1Δ*, *sap1/2/3Δ*, *sap9Δ* deletion strains and CRISPR-Cas9 knock-in of resistance alleles.

**Phenotype recapitulation.**

| Human feature | Rabbit catheter model | Mouse | *Galleria* | Endothelial culture |
|---|---|---|---|---|
| Valve vegetation | yes | no | no | no |
| Measurable fungal burden in vegetation | yes | no | no | no |
| Embolic complications | partial (renal, splenic seeding) | partial | no | no |
| Response to antifungal therapy | yes | yes | yes | partial |
| Biofilm drug tolerance | partial | no | no | yes |
| Relapse after apparent cure | no | no | no | no |
| Immunosuppressed host context | no | yes | no | no |
| Aspergillus disease | no | yes | yes | yes |

**Resources.** MGI for mouse lines, the Alliance of Genome Resources for cross-species gene data, Cellosaurus and ATCC for cell lines. No model organism database curates fungal endocarditis as a disease term, which follows from it having no gene.

---

## Evidence base

The findings above rest on 98 papers reviewed across five iterations. The ones that carry the most weight, and how each supports or challenges the conclusions:

| Paper | Role | Supports or challenges |
|---|---|---|
| [PMID: 34787939](https://pubmed.ncbi.nlm.nih.gov/34787939/), systematic review of 250 cases | largest adult dataset, multivariable Cox | Supports Findings 1, 2, 4, 9. Supplies Aspergillus HR 3.7, immunocompromise HR 2.8, surgery HR 0.20, aetiology split |
| [PMID: 25645855](https://pubmed.ncbi.nlm.nih.gov/25645855/), ICE-PCS and ICE-Plus, n = 70 | the only prospective cohort | <i class="fa-solid fa-scale-balanced"></i> Challenges the surgical benefit: mortality was not affected by surgery or antifungal choice |
| [PMID: 34931375](https://pubmed.ncbi.nlm.nih.gov/34931375/), GAMES plus literature, n = 61 | independent replication | Supports Findings 4, 6, 9. Replicates both effect sizes with Q near zero |
| [PMID: 41193764](https://pubmed.ncbi.nlm.nih.gov/41193764/), paediatric candidiasis, n = 158 | third source-control design | Supports Finding 9 from outside endocarditis, which is why the I² of 0% is informative |
| [PMID: 24915853](https://pubmed.ncbi.nlm.nih.gov/24915853/), n = 25 with surgical reference standard | diagnostic performance | Supports Finding 10. Gives blood culture 1/8, galactomannan and PCR operating characteristics |
| [PMID: 9100737](https://pubmed.ncbi.nlm.nih.gov/9100737/), 16 fungal prosthetic valve cases | imaging comparison and relapse timing | Supports Finding 10 (TOE 100% vs TTE 60%) and Finding 7 (relapse up to 9 years) |
| [PMID: 25933094](https://pubmed.ncbi.nlm.nih.gov/25933094/), 71 neonates | neonatal variant and combination therapy | Supports Findings 7 and 8 |
| [PMID: 21694646](https://pubmed.ncbi.nlm.nih.gov/21694646/), 64 adults, valve retained | combination therapy and suppression | Supports Finding 7. Gives the 95% cure rate with ≥6 months suppression |
| [PMID: 17311474](https://pubmed.ncbi.nlm.nih.gov/17311474/), in vitro | Als3 cadherin mimicry | Supports Finding 5, step 3 of the causal chain |
| [PMID: 19416270](https://pubmed.ncbi.nlm.nih.gov/19416270/), in vitro | clathrin-dependent entry | Supports Finding 5, step 4 |
| [PMID: 24345743](https://pubmed.ncbi.nlm.nih.gov/24345743/), in vitro | septin 7 and Ssa1 | Supports Finding 5, step 4 |
| [PMID: 8606104](https://pubmed.ncbi.nlm.nih.gov/8606104/), rabbit model | tPMP-1 resistance increases severity | Supports Finding 5, step 8. The strongest in vivo mechanistic evidence |
| [PMID: 23137135](https://pubmed.ncbi.nlm.nih.gov/23137135/), ESCMID 2012 | guideline | Supports Findings 9 and the treatment and prevention sections |
| [PMID: 41688856](https://pubmed.ncbi.nlm.nih.gov/41688856/), 102 CARD9 patients | susceptibility layer | Supports Finding 3. Shows the CARD9 phenotype spectrum contains no endocarditis |
| [PMID: 30725003](https://pubmed.ncbi.nlm.nih.gov/30725003/), 25 paediatric episodes | surgical outcome | <i class="fa-solid fa-scale-balanced"></i> Challenges the surgical benefit in children, RR 3.16 for death after vegetation resection |
| [PMID: 40468308](https://pubmed.ncbi.nlm.nih.gov/40468308/), canine endocarditis review | veterinary comparison | Supports section 14 as a negative: lists only bacterial causes in dogs |

**Evidence source types.** Human clinical: all of Findings 1, 2, 4, 6, 7, 8, 9, 10. Model organism: Finding 5 steps 8 and the rabbit and *Galleria* work in section 15. In vitro: Finding 5 steps 3 and 4, plus the fungal resistance and virulence work. Computational: the meta-analytic pooling, the likelihood ratio calculations and the ontology resolution, all performed in this investigation.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The evidence base is almost entirely retrospective.** The largest dataset, 250 patients, is a systematic review of published case reports, which over-represents unusual presentations and successful outcomes and under-represents patients who died before diagnosis. No randomised controlled trial of any intervention in fungal endocarditis exists, and none is likely given the rarity.

<i class="fa-solid fa-triangle-exclamation"></i> **Small numbers of studies behind pooled estimates.** Several pools rest on two or three studies. The fixed-effect models assume a common effect, which the near-zero heterogeneity statistics support but cannot prove with so few studies.

<i class="fa-solid fa-triangle-exclamation"></i> **Diagnostic estimates come from 8 and 15 patients.** The intervals are wide enough to accommodate substantially worse performance. The reference standard in Badiee 2014 required surgery, which selects operable patients.

<i class="fa-solid fa-triangle-exclamation"></i> **Reconstructed counts.** Two counts used in the neonatal versus adult anatomical comparison were reconstructed from reported percentages, and the adult right-sided count is an upper bound, which makes that relative risk conservative.

<i class="fa-solid fa-scale-balanced"></i> **The surgical effect is unresolved.** Three retrospective or case-derived designs agree on a ratio near 0.18; the prospective ICE cohort found none; a paediatric series found the opposite. Indication bias explains the pattern, but the current evidence cannot adjudicate the magnitude. The direction is supported by three designs plus the biofilm mechanism; the size in an unselected population is probably smaller than an 82% reduction.

<i class="fa-solid fa-circle-xmark"></i> **No molecular profiling of human disease tissue exists.** The mechanistic chain is assembled from in vitro endothelial work, one rabbit model and clinical pattern inference. Step 7, biofilm-mediated drug tolerance inside a human vegetation, is the least directly evidenced link.

<i class="fa-solid fa-triangle-exclamation"></i> **Identifiers not retrieved.** ICD-10, ICD-11, MeSH and Orphanet identifiers were not independently looked up and are reported as unavailable rather than recalled. Several ontology concepts (perivalvular abscess, endogenous endophthalmitis, positive regulation of NF-κB transcription factor activity, GO cellular components) are left without terms because lookups returned wrong or no matches.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Prospective fungal PCR in blood-culture-negative endocarditis.** Apply serum fungal PCR to all patients with blood-culture-negative endocarditis and measure time to diagnosis and time to source control against historical controls. The likelihood ratios (LR+ 15.6, LR- 0.14) support testing it, and a 12.5% culture sensitivity makes the current pathway indefensible for the Aspergillus branch.

<i class="fa-solid fa-arrow-right"></i> **Propensity-matched analysis of surgical benefit.** Use a prospective registry such as ICE or GAMES with propensity matching on severity, comorbidity and operability to separate the surgical effect from indication bias. This would resolve the single contradiction in this report.

<i class="fa-solid fa-dna"></i> **Genotype fungal endocarditis patients for inborn errors of antifungal immunity.** Sequence *CARD9*, *IL17RA*, *IL17RC*, *STAT1* and *STAT3* in a consecutive cohort. The answer is currently unknown because nobody has looked, and a negative would be as informative as a positive for a disease whose knowledge base entry records no gene.

<i class="fa-solid fa-flask"></i> **Measure antifungal concentration and fungal viability inside explanted human vegetations.** This converts step 7 of the causal chain from inference to evidence, and it would quantify how much of the residual mortality after surgery is attributable to incomplete drug penetration before surgery.

<i class="fa-solid fa-microscope"></i> **Microfluidic fungal adhesion assay under physiological shear.** The design already exists for *Streptococcus canis* ([PMID: 42445851](https://pubmed.ncbi.nlm.nih.gov/42445851/)). Transferring it to *Candida albicans* with *als3Δ* and *ssa1Δ* mutants would test whether cadherin mimicry survives arterial shear, which the static assays cannot address.

<i class="fa-solid fa-book-open"></i> **Targeted veterinary literature review.** Section 14 is marked as not available on the basis of searches that returned only bacterial causes. A systematic search of OMIA and VetCompass would convert that provisional absence into a documented one.


## Artifacts

- [OpenScientist final report](Mycotic_Endocarditis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Mycotic_Endocarditis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 2](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Mycotic_Endocarditis-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 55 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 55 |
| On topic | 35 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 77 |
| Resolved | 77 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 72 |
| Terms named correctly | 71 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0042433` (4 mentions) - the report calls it "Mondo"; MONDO calls it **mycotic endocarditis**