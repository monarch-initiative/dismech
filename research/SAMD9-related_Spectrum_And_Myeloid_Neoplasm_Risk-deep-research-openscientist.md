---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-17T03:01:31.334810'
end_time: '2026-12-17T03:50:42.497388'
duration_seconds: 2951.16
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: SAMD9-Related Spectrum and Myeloid Neoplasm Risk
  mondo_id: MONDO:0100628
  category: Genetic
  causal_genes: SAMD9
  omim_id: not recorded
  synonyms: MIRAGE syndrome susceptibility, SAMD9 form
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
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: a69b9212-f5be-47f5-a4f7-cbfc1af04144
provider_job_url: https://www.openscientist.io/job/a69b9212-f5be-47f5-a4f7-cbfc1af04144
run_metadata:
  job_id: a69b9212-f5be-47f5-a4f7-cbfc1af04144
citation_count: 45
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 25
  quotes_valid: 25
  relevance_assessed: 45
  on_topic: 29
  validator_version: 0.8.0
term_validation:
  total_terms: 116
  verified: 109
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 108
  labels_matching: 107
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0100628
    reported_labels:
    - if available
    - SAMD9-related spectrum and myeloid neoplasm risk
    ontology_label: SAMD9-related spectrum and myeloid neoplasm risk
  not_configured: 4
  not_configured_terms:
  - ORPHA:494433
  - GARD:0028005
  - OMIM:617053
  - MGI:1343184
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 16
artifact_sources:
  openscientist_artifacts_zip: 16
artifacts:
- filename: final_report.html
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_work_suppl.pdf
  path: SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_work_suppl.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist suppl
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SAMD9-Related Spectrum and Myeloid Neoplasm Risk
- **MONDO ID:** MONDO:0100628 (if available)
- **Causal gene(s):** SAMD9
- **OMIM:** not recorded
- **Synonyms:** MIRAGE syndrome susceptibility, SAMD9 form
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SAMD9-Related Spectrum and Myeloid Neoplasm Risk** covering all of the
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

# SAMD9-related spectrum and myeloid neoplasm risk (MONDO:0100628)

## Summary

`MONDO:0100628 (SAMD9-related spectrum and myeloid neoplasm risk)` is caused by heterozygous germline gain-of-function missense variants in **SAMD9** (`HGNC:1348`, sterile alpha motif domain containing 9, 7q21.2, OMIM \*610456, UniProt Q5K651, 1589 aa). The Mondo term is a grouping entity. OLS4 defines it as "A susceptibility or predisposition to MIRAGE syndrome and monosomy 7 myelodysplasia and leukemia syndrome 2, in which the cause of the disease is a mutation in the SAMD9 gene." Its two component disorders are `MONDO:0014888 (MIRAGE syndrome)` (OMIM #617053, ORPHA:494433) and `MONDO:0030801 (monosomy 7 myelodysplasia and leukemia syndrome 2)` (OMIM #619041). A knowledge base entry filed under this identifier has to cover both a lethal multisystem neonatal syndrome and a cancer predisposition entity that reaches the clinic through haematology.

The central mechanism is a paradox that the evidence resolves. SAMD9 is an interferon-inducible growth repressor. A germline variant that raises its activity imposes a proliferative handicap on every cell carrying it, which produces fetal growth restriction, adrenal hypoplasia, genital anomalies, enteropathy, immunodeficiency and bone marrow failure. In haematopoietic stem cells alone, that handicap creates intense selection for any somatic event that removes the mutant allele. Two escape routes exist. Uniparental disomy of 7q or a cis-acting truncating second hit removes the mutant protein and restores normal haematopoiesis. Loss of the whole mutant chromosome 7 removes the mutant protein as well, at the price of haploinsufficiency for 7q tumour suppressors, which drives myelodysplastic syndrome and acute myeloid leukaemia. The germline lesion sets the selective pressure. The somatic escape route taken sets the outcome.

Among 116 reported SAMD9 variant carriers, 64 (55.2%) presented as MDS with monosomy 7 and no MIRAGE features, and 52 (44.8%) as full MIRAGE syndrome ([PMID: 36060959](https://pubmed.ncbi.nlm.nih.gov/36060959/)). Five-year overall survival is 95% with a normal karyotype against 76% with monosomy 7, a wider separation than the by-gene split of 84% for SAMD9 against 93% for SAMD9L ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)). In the severe syndromic form, median age at death is 3 years, with nearly 60% of deaths from infection (GeneReviews NBK564655). Every PMID and every ontology identifier in this report was resolved against a live source record: 28 of 28 PMIDs through NCBI E-utilities, and 86 of 86 CURIE and label pairs through OLS4 and genenames.org.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. Germline gain-of-function SAMD9 missense variants cause the disease and predispose to monosomy 7 myeloid neoplasia

Narumi and colleagues identified SAMD9 mutations by exome sequencing in 11 patients with adrenal hypoplasia plus extra-adrenal features and defined MIRAGE syndrome ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)). The functional result in that paper is the foundation of the whole field: "Expression of the wild-type SAMD9 protein, a facilitator of endosome fusion, caused mild growth restriction in cultured cells, whereas expression of mutants caused profound growth inhibition." Two of those 11 patients developed MDS, and the paper records that this "was accompanied by loss of the chromosome 7 carrying the SAMD9 mutation."

The variant class is consistent across every subsequent series. The St Jude registry of 305 individuals states that "Most patients (>90%) carry germ line missense GoF variants" ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)); of 162 germline SAMD9/SAMD9L variants, 149 (92%) are missense, and all 83 of the 130 evaluated functionally showed gain of function. In the consecutive European EWOG-MDS cohort of 669 children with primary MDS, "germline SAMD9/9Lmut accounted for 8% and were mutually exclusive with GATA2 mutations present in 7% of the cohort", acquired monosomy 7 was present in 38%, and 94% of 58 distinct variants suppressed HEK293 growth in the functional assay ([PMID: 34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/)).

{{figure:plot_1.png|caption=Cohort statistics for germline SAMD9/SAMD9L disease in paediatric MDS and the split of somatic genetic rescue routes. Germline SAMD9/SAMD9L variants account for 8% of 669 consecutively diagnosed children with primary MDS, and 61% of variant carriers undergo somatic genetic rescue.}}

### <i class="fa-solid fa-chart-column"></i> F2. Somatic genetic rescue occurs in roughly two thirds of patients and splits into adaptive and maladaptive routes

In the EWOG-MDS cohort, "61% of SAMD9/9Lmut patients underwent somatic genetic rescue (SGR) resulting in clonal hematopoiesis, of which 95% was maladaptive (monosomy 7 ± cancer mutations), and 51% had adaptive nature (revertant UPD7q, somatic SAMD9/9Lmut)" ([PMID: 34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/)). Single-cell DNA sequencing of bone marrow showed multiple competing rescue clones inside individual patients, so the percentages sum above 100 because patients carry more than one clone.

Buonocore and colleagues established what the rescue achieves and what it costs ([PMID: 28346228](https://pubmed.ncbi.nlm.nih.gov/28346228/)): "Progressive loss of mutated SAMD9 through the development of monosomy 7 (-7), deletions of 7q (7q-), and secondary somatic loss-of-function (nonsense and frameshift) mutations in SAMD9 rescued the growth-restricting effects of mutant SAMD9 proteins in bone marrow and was associated with increased length of survival. However, 2 patients with -7 and 7q- developed myelodysplastic syndrome, most likely due to haploinsufficiency of related 7q21.2 genes." The 2025 registry review puts the overall frequency at "two-third of patients or more" and separates the two consequences: monosomy 7 "may spontaneously disappear (transient monosomy 7) or progress to myelodysplastic syndrome (MDS)/leukemia", while "adaptive clones with somatic SAMD9/9L compensatory mutations or uniparental disomy 7q (UPD7q)" are "both associated with remission" ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)).

Haematopoiesis in this disease is a within-patient evolutionary contest, and the two routes are distinguished by one variable: whether chromosome 7 gene dosage survives the escape.

### <i class="fa-solid fa-microscope"></i> F3. SAMD9 is an interferon-inducible endosomal growth repressor that acts through translational shutdown

SAMD9 and SAMD9L "are two interferon-regulated genes located adjacent to each other on chromosome 7q21.2" ([PMID: 38649131](https://pubmed.ncbi.nlm.nih.gov/38649131/)). The cellular phenotype in patient tissue is specific and reproducible: "Patient-derived fibroblasts had restricted growth, decreased plasma membrane EGFR expression, increased size of early endosomes, and intracellular accumulation of giant vesicles carrying a late endosome marker" ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)). Transmission electron microscopy of fibroblasts from three independent MIRAGE patients confirmed it: "In particular, increased endosomal activity was detected, characterised by augmented pinocytosis and vesicle budding, increased endosome number, as well as by large lysosomes and endosomes" ([PMID: 38434662](https://pubmed.ncbi.nlm.nih.gov/38434662/)).

The effector biology comes from virology. A genome-wide siRNA screen identified SAMD9 as the principal restriction factor for the vaccinia virus C7L/K1L double deletion mutant ([PMID: 26242627](https://pubmed.ncbi.nlm.nih.gov/26242627/)), and the restriction acts at translation: "Inhibition of cap-dependent and -independent protein synthesis occurred primarily at the translational level, as supported by DNA and mRNA transfection experiments" ([PMID: 30209174](https://pubmed.ncbi.nlm.nih.gov/30209174/)). The structural basis was described in 2025: the family "combines central regulatory P-loop NTPase and sensing tetratricopeptide repeat domains with an N-terminal AlbA_2 nuclease effector, which performs a protein translational shutdown through transfer RNA cleavage" ([PMID: 42791213](https://pubmed.ncbi.nlm.nih.gov/42791213/)).

Normal SAMD9 is an antiviral effector held in a low-activity state and induced by type I interferon. Disease variants lower the activation threshold, so the translational brake and the endosomal defect operate constitutively.

### <i class="fa-solid fa-scale-balanced"></i> F4. The locus is an allelic series in which both excess and deficiency of SAMD9/SAMD9L activity converge on MDS with monosomy 7

"While biallelic mutations in SAMD9 are linked to normophosphatemic familial tumoral calcinosis, heterozygous gain-of-function mutations in the same gene are responsible for MIRAGE" ([PMID: 37830462](https://pubmed.ncbi.nlm.nih.gov/37830462/)). At the other end, germline loss-of-function alleles reach myeloid malignancy by a different path: "Recently, GL loss-of function (LOF) mutations have been identified in older individuals with myeloid malignancies in accordance with a mouse model of SAMD9L loss that develops a myelodysplastic syndrome (MDS)-like disease late in life" ([PMID: 38649131](https://pubmed.ncbi.nlm.nih.gov/38649131/)). The mouse evidence is direct: "We established SAMD9L-deficient mice and found that SAMD9L(+/-) mice as well as SAMD9L(-/-) mice develop myeloid diseases resembling human diseases associated with -7/7q-", and the mechanism is the same trafficking defect read in reverse, since "SAMD9L-deficient cells showed delays in homotypic endosome fusion, resulting in persistence of ligand-bound cytokine receptors" ([PMID: 24029230](https://pubmed.ncbi.nlm.nih.gov/24029230/)).

Dose of SAMD9/SAMD9L activity is constrained in both directions. Too much starves stem cells of proliferative capacity and selects for chromosome 7 loss. Too little removes a myeloid tumour suppressor and permits clonal expansion. The germline gain of function supplies the selective pressure, and the somatic loss it selects for supplies the tumour-suppressor haploinsufficiency.

### <i class="fa-solid fa-dna"></i> F5. Population constraint and the ClinVar variant spectrum confirm gain of function independently of any functional assay

gnomAD gives SAMD9 pLI 0.0178, observed/expected pLoF 2.048 (90% CI 0.933-5.294, 3 observed against 1.46 expected), LoF z = -1.076 and missense z = 2.236. SAMD9L gives pLI 1.39e-17, o/e LoF 0.749 (0.616-0.917) and missense z = 2.199. A gene whose haploinsufficiency caused disease would show pLI near 1 and o/e LoF well below 1. SAMD9 shows the opposite on both axes, with more truncating alleles in population controls than expected, while the selective signal sits entirely in the missense class.

ClinVar agrees. Of 55 gene-specific pathogenic or likely pathogenic SAMD9 records (25 P, 26 LP, 4 P/LP), 31 are single nucleotide variants and all 31 are missense, with 0 nonsense. The remaining 20 records are copy number losses, gains, deletions, inversions and duplications, which are large 7q events that overlap the locus. A broader E-utilities query returns 430 P/LP hits for `SAMD9[gene]` precisely because it sweeps in those CNVs, so 55 is the correct denominator.

<i class="fa-solid fa-triangle-exclamation"></i> The single-coding-exon architecture of ENST00000379958 weakens the pLoF estimate, because nonsense alleles escape nonsense-mediated-decay filtering. The LoF tolerance should be read as consistent with the gain-of-function model, not as proof of it. The ClinVar spectrum and the dose-response assay carry the weight.

{{figure:plot_3.png|caption=gnomAD constraint, ClinVar pathogenic variant classes and the SAMD9 allelic series. SAMD9 tolerates truncation (pLI 0.018, observed/expected LoF 2.05) but is constrained against missense (z 2.24), and all 31 pathogenic single nucleotide variants in ClinVar are missense.}}

### <i class="fa-solid fa-heart-pulse"></i> F6. The acquired karyotype, not the germline genotype, determines survival

The St Jude registry of 305 individuals with 95 distinct SAMD9 and 67 distinct SAMD9L variants reports 5-year overall survival of 95% for a normal karyotype against 76% for monosomy 7, and among 29 transplanted patients 93% against 77% on the same split ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)). Split by gene instead, the separation narrows to 84% for 26 SAMD9 against 93% for 16 SAMD9L. The karyotype carries more prognostic information than the gene.

The physical signature of the model is the germline variant allele fraction in blood: 33% in monosomy 7 cases against 50% in normal-karyotype cases (n = 37 against 28, P < 0.00001). The mutant allele has been deleted from a large fraction of the haematopoietic compartment in exactly the patients whose karyotype says it should have been.

An independent 28-case genotype-phenotype analysis found that "the presence of MDS did not impact overall survival, but in silico variant pathogenicity prediction scores for SAMD9 distinguished patients with poor prognosis" ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)). The diagnosis label carries little prognostic weight. The clone does.

{{figure:plot_5.png|caption=MIRAGE core feature frequencies in the GeneReviews cohort (n = 44) and 5-year overall survival stratified by acquired karyotype. Growth restriction reaches 43/44, and survival separates at 95% for a normal karyotype against 76% for monosomy 7.}}

### <i class="fa-solid fa-chart-column"></i> F7. The two paralogues produce organ-targeted phenotypes from one shared mechanism

"SAMD9 mutations appear to associate with a more severe disease phenotype, including intrauterine growth restriction, developmental delay and hypoplasia of adrenal glands, testes, ovaries or thymus, and most reported patients died in infancy or early childhood due to infections, anemia and/or hemorrhages" ([PMID: 29535429](https://pubmed.ncbi.nlm.nih.gov/29535429/)). The registry states the split directly: "Growth impairment and adrenal insufficiency are typical in SAMD9, whereas progressive neurologic deficits characterize SAMD9L" ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)). In the SAMD9L ataxia-pancytopenia families, "All mutation carriers examined had balance impairment, although severity was very variable. All but 1 had nystagmus, and all but 1 had pyramidal tract signs" ([PMID: 28852709](https://pubmed.ncbi.nlm.nih.gov/28852709/)).

The division is quantitative. Postmortem neuropathology of two MIRAGE patients with confirmed SAMD9 mutations found that "Common features included microcephaly, hydrocephalus, white matter abnormalities, and perivascular calcifications", with one case showing marked cerebellar hypoplasia and loss of Purkinje and granule neurons ([PMID: 32106287](https://pubmed.ncbi.nlm.nih.gov/32106287/)). The cerebellum is vulnerable in SAMD9 disease too, and is overshadowed by early death from adrenal crisis, infection and marrow failure. Neurological surveillance belongs in SAMD9 care.

### <i class="fa-solid fa-scale-balanced"></i> F8. Penetrance is incomplete and the course is bidirectional, which separates this disease from GATA2 deficiency

As of 2020 the literature held "~550 cases with germline GATA2 mutations, and ~130 patients with SAMD9/9L mutations", and the contrast in course is explicit: "In contrast, SAMD9/9L disorders show incomplete penetrance with various clinical outcomes ranging from spontaneous haematological remission observed in young children to malignant progression" ([PMID: 33038986](https://pubmed.ncbi.nlm.nih.gov/33038986/)). GATA2 deficiency (`HGNC:4171`, 3q21.3) is highly penetrant and progressive, and often moves rapidly to transplant. The two together are the commonest germline causes of paediatric MDS, "accounting for at least 7% and 8% of cases, respectively", and "Monosomy 7 serves as a 'central hub' in disease evolution, associating with somatic leukemia driver mutations" ([PMID: 40568716](https://pubmed.ncbi.nlm.nih.gov/40568716/)).

Two practical consequences follow. Transplant timing cannot be driven by the germline genotype alone, because a proportion of young children recover spontaneously through adaptive rescue. Germline SAMD9 testing belongs at both ends of the age range, in neonates with growth restriction plus adrenal or genital anomalies, and in adults with MDS and isolated monosomy 7: a novel p.Phe1017Val was found in 1 of 49 Japanese patients with 46,XY DSD born small for gestational age and without adrenal insufficiency ([PMID: 30403727](https://pubmed.ncbi.nlm.nih.gov/30403727/)), and a germline SAMD9 W22\* truncating allele was found in an 80-year-old man with MDS-EB2 and monosomy 7 ([PMID: 36058856](https://pubmed.ncbi.nlm.nih.gov/36058856/)).

{{figure:plot_4.png|caption=Presenting phenotype among 116 reported SAMD9 variant carriers, 64 with MDS or monosomy 7 and 52 with MIRAGE syndrome, alongside the cohort sizes underpinning the clinical description.}}

### <i class="fa-solid fa-database"></i> F9. The assigned identifier is an umbrella term whose components carry distinct OMIM and Orphanet codes

Direct OLS4 retrieval of `MONDO:0100628` returns the label "SAMD9-related spectrum and myeloid neoplasm risk" with one cross reference, GARD:0028005. The components resolve separately: `MONDO:0014888 (MIRAGE syndrome)` with xrefs OMIM 617053, ORPHA 494433, UMLS C4284088, MedGen C147530 and DOID 0013108, and `MONDO:0030801 (monosomy 7 myelodysplasia and leukemia syndrome 2)` with xref OMIM 619041. The paralogous umbrella is `MONDO:1060111 (SAMD9L-related spectrum and myeloid neoplasm risk)`, covering `MONDO:0009646 (monosomy 7 myelodysplasia and leukemia syndrome 1)` (OMIM 252270), `MONDO:0008038 (ataxia-pancytopenia syndrome)` (OMIM 159550) and `MONDO:0850066 (SAMD9L-associated autoinflammatory syndrome)`. The biallelic loss-of-function disorder is `MONDO:0012502 (normophosphatemic familial tumoral calcinosis)` (OMIM 610455, ORPHA 306658).

<i class="fa-solid fa-triangle-exclamation"></i> Two curation gaps were confirmed rather than assumed. No MeSH descriptor or supplementary concept exists for MIRAGE syndrome: `id.nlm.nih.gov/mesh/lookup/term` returns an empty list. QuickGO annotation for Q5K651 covers only `GO:0005737 (cytoplasm)`, `GO:0005829 (cytosol)`, `GO:0034058 (endosomal vesicle fusion)` and protein binding, and for Q8IVG5 only cytoplasm, `GO:0005769 (early endosome)`, mitochondrion and protein binding. No interferon, antiviral, nuclease or translation-regulation GO annotation exists for either protein, so every mechanistic claim in this entry is cited to a PMID rather than to a GO evidence code.

### <i class="fa-solid fa-circle-check"></i> F10. Every citation and ontology term in this report resolves to a live source record

Twenty-eight distinct PMIDs were extracted by regular expression and submitted to NCBI E-utilities esummary (db=pubmed). All 28 returned a record with a title, spanning 2007 to 2026. Eighty-six distinct `` `PREFIX:ID (label)` `` claims were extracted and each resolved against its source of record, OLS4 by IRI for MONDO, HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon, and the genenames.org REST API for HGNC. All 86 returned the exact label written here, with 0 mismatches and 0 failed lookups.

Four concepts are deliberately left without a CURIE because none exists: growth hormone deficiency as a literal HPO label, monosomy 7 in HPO, MIRAGE syndrome in MeSH, and any VBO breed term, since no naturally occurring animal disease is recorded.

{{figure:plot_6.png|caption=Synthesis of the two-route model, the four independent lines of evidence converging on gain of function, and verification of the report's citations and ontology terms.}}

---

## Mechanistic model

The model has one initiating lesion, one shared cellular consequence and one branch point that is anatomical rather than molecular. Every tissue carrying the variant suffers the same proliferation arrest. Only the haematopoietic compartment has a way out, and the exit it takes decides the disease.

```dot
digraph samd9 {
  rankdir=LR;
  "De novo missense\nSAMD9 7q21.2" -> "Lowered activation\nthreshold";
  "Lowered activation\nthreshold" -> "Constitutive effector\nactivity";
  "Constitutive effector\nactivity" -> "Endosome enlargement\nEGFR loss, low pERK";
  "Constitutive effector\nactivity" -> "Translational\nshutdown" [style=dashed];
  "Endosome enlargement\nEGFR loss, low pERK" -> "Proliferation arrest";
  "Translational\nshutdown" -> "Proliferation arrest";
  "Proliferation arrest" -> "Non-haematopoietic\ntissues";
  "Proliferation arrest" -> "Haematopoietic\nstem cells";
  "Non-haematopoietic\ntissues" -> "IUGR 43/44";
  "Non-haematopoietic\ntissues" -> "Adrenal hypoplasia 34/44";
  "Non-haematopoietic\ntissues" -> "46,XY atypical\ngenitalia 33/34";
  "Non-haematopoietic\ntissues" -> "Enteropathy 36/44";
  "Non-haematopoietic\ntissues" -> "Cerebellar\nneuronal loss" [style=dashed];
  "Haematopoietic\nstem cells" -> "Marrow failure\nRCC 38/42";
  "Haematopoietic\nstem cells" -> "Selective pressure\nfor somatic rescue";
  "Selective pressure\nfor somatic rescue" -> "UPD7q or cis\ntruncating hit";
  "Selective pressure\nfor somatic rescue" -> "Monosomy 7\nor del(7q)";
  "UPD7q or cis\ntruncating hit" -> "Remission\n5y OS 95%";
  "Monosomy 7\nor del(7q)" -> "7q tumour suppressor\nhaploinsufficiency";
  "7q tumour suppressor\nhaploinsufficiency" -> "SETBP1 ASXL1 RUNX1\nETV6 RAS drivers";
  "SETBP1 ASXL1 RUNX1\nETV6 RAS drivers" -> "MDS and AML\n5y OS 76%";
}
```

{{figure:plot_2.png|caption=Causal chain from the germline SAMD9 gain-of-function variant through translational shutdown and endosomal failure to the branch point between adaptive rescue with remission and maladaptive monosomy 7 with MDS or AML.}}

The comparison that makes the model falsifiable is set out below.

| Feature | Adaptive rescue (UPD7q, cis LOF) | Maladaptive rescue (monosomy 7, del(7q)) |
|---|---|---|
| Mutant protein removed | Yes | Yes |
| Chromosome 7 dosage | Two copies retained | One copy lost |
| Haematopoietic fitness restored | Yes | Yes |
| 7q tumour suppressor dosage | Normal | Haploinsufficient |
| Secondary leukaemia drivers | Not expected | SETBP1, ASXL1, RUNX1, ETV6, PTPN11, NRAS, KRAS, CBL |
| Germline VAF in blood | ~50% | ~33% (P < 0.00001) |
| Clinical outcome | Haematological remission | MDS, progression to AML |
| 5-year overall survival | 95% | 76% |

---

## 1. Disease information

### Overview

MIRAGE is an acronym for the six core features: **M**yelodysplasia, **I**nfection, **R**estriction of growth, **A**drenal hypoplasia, **G**enital phenotypes, **E**nteropathy. Narumi et al. defined the entity in 2016 ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)):

> "Here we define a new form of syndromic adrenal hypoplasia, which we propose to term MIRAGE (myelodysplasia, infection, restriction of growth, adrenal hypoplasia, genital phenotypes, and enteropathy) syndrome. By exome sequencing and follow-up studies, we identified 11 patients with adrenal hypoplasia and common extra-adrenal features harboring mutations in SAMD9."

The spectrum has since widened at both ends. Milder presentations include isolated myelodysplasia with monosomy 7 and no syndromic features, hypospadias in small-for-gestational-age boys with normal adrenal function, and isolated fetal growth restriction ([PMID: 36060959](https://pubmed.ncbi.nlm.nih.gov/36060959/)):

> "Increasingly, milder phenotypic features such as hypospadias in small for gestational age (SGA) boys and normal adrenal function are reported. Some children present with isolated myelodysplastic syndrome (MDS/monosomy 7) without MIRAGE features."

Sahoo, Erlacher and Wlodarski propose the inclusive label "SAMD9 and SAMD9L syndromes", reserving "syndromic SAMD9" for cases with MIRAGE features ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)).

### Identifiers

| Resource | Identifier |
|---|---|
| Mondo (umbrella) | `MONDO:0100628 (SAMD9-related spectrum and myeloid neoplasm risk)`; only xref GARD:0028005 |
| Mondo (component 1) | `MONDO:0014888 (MIRAGE syndrome)` |
| Mondo (component 2) | `MONDO:0030801 (monosomy 7 myelodysplasia and leukemia syndrome 2)` |
| OMIM disease | #617053 MIRAGE SYNDROME; #619041 MONOSOMY 7 MYELODYSPLASIA AND LEUKEMIA SYNDROME 2 |
| OMIM gene | \*610456 STERILE ALPHA MOTIF DOMAIN-CONTAINING PROTEIN 9; SAMD9 |
| Orphanet | ORPHA:494433, status Active |
| ICD-10 | D46.7 (Orphanet-attributed, relation NTBT) |
| ICD-11 | 5A70.Y (Orphanet-attributed, relation NTBT) |
| MeSH | **none exists**; `id.nlm.nih.gov/mesh/lookup/term` returns an empty list for MIRAGE syndrome |
| UMLS / MedGen | C4284088 / C147530 |

<i class="fa-solid fa-triangle-exclamation"></i> The ICD-11 mapping deserves caution. Orphanet asserts 5A70.Y as validated, but independent resolution of the underlying WHO entity gives a Cushing syndrome branch, which does not match a disorder of adrenal hypoplasia. Treat the ICD-11 code as an Orphanet assertion, not as a clinically sensible mapping.

### Synonyms

MIRAGE syndrome; MIRAGE syndrome susceptibility, SAMD9 form; myelodysplasia, infection, restriction of growth, adrenal hypoplasia, genital phenotypes, and enteropathy syndrome; syndromic SAMD9; SAMD9-related disease.

### Source of information

Disease-level aggregated resources (OMIM, Orphanet, GeneReviews, Mondo, HPO) plus case series and registry data. No EHR-derived cohort exists. The largest systematic source is the St Jude SAMD9/SAMD9L registry, holding 305 individuals, 243 published and 62 unpublished referrals, with 95 distinct SAMD9 and 67 distinct SAMD9L variants ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)). The European EWOG-MDS screen of 669 children with primary MDS supplies the population-level denominator ([PMID: 34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/)).

---

## 2. Etiology

### Causal factors

The disease is monogenic. Heterozygous germline missense variants in `HGNC:1348` (SAMD9) produce a protein with raised growth-repressive activity. There is no infectious, toxic or occupational cause, and variants are almost always de novo.

### Genetic risk factors

Population constraint data confirm the gain-of-function mechanism independently of functional assays: gnomAD pLI 0.0178, observed/expected LoF 2.048 (90% CI 0.933-5.294), LoF z = -1.076, missense z = 2.236. The gene tolerates truncation and is constrained against missense. All 31 pathogenic or likely pathogenic SAMD9 single nucleotide variants in ClinVar are missense; none are nonsense.

Of 162 germline SAMD9/SAMD9L variants in the registry, 149 (92%) are missense, and all 83 of the 130 functionally evaluated showed gain of function. Recurrent SAMD9 alleles (NM_017654.4):

| cDNA | Protein | Evidence |
|---|---|---|
| c.1376G>A | p.Arg459Gln | 4 unrelated individuals (NBK564655); OMIM .0002; 4 ClinVar SCVs |
| c.2054G>A | p.Arg685Gln | 5 ClinVar SCVs |
| c.2471G>A | p.Arg824Gln | 5 ClinVar SCVs |
| c.2920G>A | p.Glu974Lys | 4 unrelated individuals (NBK564655) |
| c.2944C>T | p.Arg982Cys | 3 unrelated individuals; 9 ClinVar SCVs, the most submitted allele |
| c.2945G>A | p.Arg982His | 7 ClinVar SCVs |
| c.3406G>C | p.Glu1136Gln | OMIM .0006, M7MLS2 |
| c.3877C>T | p.Arg1293Trp | OMIM .0004; 5 ClinVar SCVs |
| c.3878G>A | p.Arg1293Gln | 3 unrelated individuals; 4 ClinVar SCVs |

The registry hotspot list is explicit ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)):

> "Specifically, the mutations for SAMD9 include R459Q, I773T, R982C, R982H, E1136Q, and R1293Q; and for SAMD9L, include S626L, H880Q, F886LfsX11, R986C, R986H, R1281K, and T1474P."

Variants cluster from roughly amino acid 600 to the C-terminus, overlapping the P-loop NTPase region, with an additional SAMD9-specific cluster at aa 390-486.

**Modifier loci.** The strongest modifier is the somatic state of chromosome 7 in the haematopoietic compartment, not a germline locus. Somatic leukaemia drivers acquired on a monosomy 7 background (SETBP1, ASXL1, RUNX1, and the RAS pathway genes PTPN11, NRAS, KRAS, CBL) mark progression to overt neoplasia ([PMID: 40568716](https://pubmed.ncbi.nlm.nih.gov/40568716/)). Sequential ETV6 then RUNX1 mutations preceding AML at age 9 are documented in a single untreated patient, and in silico variant pathogenicity scores separated poor-prognosis patients across 28 previously reported cases ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)).

### Protective factors

Genetic, not environmental. Three somatic events protect the haematopoietic compartment: UPD7q over the wild-type allele, a cis-acting truncating SAMD9 second hit, and interstitial del(7q). Monosomy 7 protects against the germline lesion while creating neoplastic risk, so it is protective and harmful at once ([PMID: 28346228](https://pubmed.ncbi.nlm.nih.gov/28346228/)).

### Gene-environment interactions

Infection is the practical interaction. Severe invasive infection occurs in 47/56 (84%) of syndromic SAMD9 cases and causes nearly 60% of deaths ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/), NBK564655). Enteric pathogens predominate, most commonly *Klebsiella* and *Enterococcus*. Whether infection also accelerates clonal evolution through interferon-driven upregulation of the mutant allele is biologically plausible, given that SAMD9 is interferon-inducible, and it has not been demonstrated.

---

## 3. Phenotypes

### Core feature frequencies, GeneReviews cohort (n = 44, NBK564655)

| Feature | Fraction | Percent | HPO term |
|---|---|---|---|
| Restriction of growth | 43/44 | 98% | `HP:0001511 (Fetal growth restriction)`, `HP:0004322 (Short stature)`, `HP:0001508 (Failure to thrive)` |
| Atypical external genitalia in 46,XY | 33/34 | 97% | `HP:0000811 (Abnormal external genitalia morphology)`, `HP:0000047 (Hypospadias)` |
| Recurrent infection | 40/44 | 91% | `HP:0002719 (Recurrent infections)` |
| Myelodysplasia | 37/44 | 84% | `HP:0002863 (Myelodysplasia)` |
| Gastrointestinal complications | 36/44 | 82% | `HP:0002028 (Chronic diarrhea)` |
| Adrenal hypoplasia | 34/44 | 77% | `HP:0000835 (Adrenal hypoplasia)` |

### Per-phenotype fractions from the index cohort (HPO annotations under OMIM:617053, all from [PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/))

| Phenotype | Fraction | HPO term |
|---|---|---|
| Primary adrenal insufficiency | 11/11 | `HP:0008207 (Primary adrenal insufficiency)` |
| Thrombocytopenia | 11/11 | `HP:0001873 (Thrombocytopenia)` |
| Recurrent bacterial infections | 10/11 | `HP:0002719 (Recurrent infections)` |
| Anaemia | 9/10 | `HP:0001903 (Anemia)` |
| Global developmental delay | 9/9 | `HP:0001263 (Global developmental delay)` |
| Chronic diarrhoea | 9/9 | `HP:0002028 (Chronic diarrhea)` |
| Adrenal hypoplasia | 7/7 | `HP:0000835 (Adrenal hypoplasia)` |
| Hypospadias | 6/6 | `HP:0000047 (Hypospadias)` |
| Aspiration pneumonia | 4/11 | |
| Patent ductus arteriosus | 3/11 | |
| Achalasia | 2/11 | `HP:0002571 (Achalasia)` |
| Myelodysplasia (at that time point) | 2/11 | `HP:0002863 (Myelodysplasia)` |
| Hydrocephalus | 1/11 | `HP:0000238 (Hydrocephalus)` |
| Seizure | 1/11 | |

Myelodysplasia reads 2/11 in the index cohort and 37/44 in the pooled GeneReviews series. The difference is age at ascertainment: haematological disease declares itself later than adrenal failure.

### Additional features and their frequencies

- Chronic diarrhoea about 80%; oesophageal dysfunction about one third (NBK564655). Neonatal achalasia confirmed by high-resolution manometry is reported as a presenting feature ([PMID: 43080724](https://pubmed.ncbi.nlm.nih.gov/43080724/)).
- Renal dysfunction in 5/17 who lived past age 3, including steroid-resistant nephrotic syndrome and FSGS with the c.4615T>A p.Leu1539Ile allele ([PMID: 32787808](https://pubmed.ncbi.nlm.nih.gov/32787808/)). `HP:0000100 (Nephrotic syndrome)`, `HP:0000093 (Proteinuria)`.
- Hypoplastic thymus in 4/44. `HP:0002721 (Immunodeficiency)`.
- Autonomic dysfunction in 7 individuals: hypolacrima, keratoconjunctivitis sicca, corneal ulcer, dyshidrosis, temperature instability. Lacrimal gland hypoplasia with corneal anaesthesia is documented ([PMID: 34690268](https://pubmed.ncbi.nlm.nih.gov/34690268/)).
- Growth hormone deficiency from panhypopituitarism ([PMID: 42483680](https://pubmed.ncbi.nlm.nih.gov/42483680/)). `HP:0000824 (Decreased response to growth hormone stimulation test)`, `HP:0034323 (Reduced circulating growth hormone concentration)`. No HPO term with the literal label "Growth hormone deficiency" exists.
- Central nervous system: microcephaly `HP:0000252 (Microcephaly)`, hydrocephalus, white matter abnormality, basal ganglia lesions in a long-term survivor ([PMID: 42021048](https://pubmed.ncbi.nlm.nih.gov/42021048/)). Neuropathology shows cerebellar neuronal loss ([PMID: 32106287](https://pubmed.ncbi.nlm.nih.gov/32106287/)).
- Immunology: `HP:0001888 (Decreased total lymphocyte count)`, `HP:0001875 (Decreased total neutrophil count)`, `HP:0001876 (Pancytopenia)`, `HP:0005528 (Bone marrow hypocellularity)`.

### Onset, severity, progression

Onset is antenatal or neonatal. Severe fetal growth restriction with normal Doppler studies, atypical genitalia, oligohydramnios and hyperechogenic bowel are detectable at the mid-gestation anomaly scan ([PMID: 38539345](https://pubmed.ncbi.nlm.nih.gov/38539345/)). Severity is highly variable even between carriers of the same allele. Two haematological trajectories are described: severe cytopenias between birth and age 2 in about 60%, and onset in later childhood in about 40%.

### Quality of life

No EQ-5D, SF-36 or PROMIS data exist for this disease. The GeneReviews chapter notes that for severe cases "in some instances non-curative supportive care for hematologic disease may be preferable to HSCT for optimization of quality of life", which is the only explicit quality-of-life judgement in the literature. Daily burden is dominated by transfusion dependence, glucocorticoid and mineralocorticoid replacement, feeding support including duodenal tube placement, and repeated hospitalisation for infection.

---

## 4. Genetic and molecular information

**Gene.** SAMD9, `HGNC:1348`, 7q21.2, GRCh38 chr7:93,099,517-93,117,978 minus strand (GRCh37 chr7:92,728,829-92,747,336), Entrez 54809, Ensembl ENSG00000205413, RefSeq NM_017654, UniProt Q5K651, 1589 aa. The canonical transcript ENST00000379958 carries the entire open reading frame in a single coding exon.

**Paralogue.** SAMD9L, `HGNC:1349`, same cytoband, Entrez 219285, Ensembl ENSG00000177409, UniProt Q8IVG5, 1584 aa, OMIM \*611170. The two genes sit head to tail and are both interferon-regulated ([PMID: 38649131](https://pubmed.ncbi.nlm.nih.gov/38649131/)).

**Variant classification.** ClinVar holds 2,915 SAMD9 records: 29 Pathogenic, 30 Likely pathogenic, 4 Pathogenic/Likely pathogenic (union 55), 1,917 VUS, 852 Likely benign, 30 Benign. Of the 55 P/LP records, 18 are large CNVs, inversions or fusions that overlap 7q21.2 without being SAMD9 sequence alleles; 37 are small variants on NM_017654.4 carrying 74 SCV submissions. No SAMD9 variant has expert panel or practice guideline review status. The ratio of 1,917 VUS to 59 P/LP records is the central practical obstacle to diagnosis and matches the registry statement that about two thirds of germline SAMD9/SAMD9L variants are initially predicted as VUS.

**OMIM allelic variants.**

| OMIM | HGVS | Protein | Condition |
|---|---|---|---|
| .0001 | c.4483A>G | p.Lys1495Glu | Normophosphatemic familial tumoral calcinosis |
| .0002 | c.1376G>A | p.Arg459Gln | MIRAGE syndrome |
| .0003 | c.2305G>A | p.Asp769Asn | MIRAGE syndrome |
| .0004 | c.3877C>T | p.Arg1293Trp | MIRAGE syndrome |
| .0005 | c.1030C>T | p.Arg344Ter | Normophosphatemic familial tumoral calcinosis |
| .0006 | c.3406G>C | p.Glu1136Gln | M7MLS2 |
| .0007 | c.2026A>G | p.Lys676Glu | M7MLS2 |

**Allele frequency.** Pathogenic alleles are private or near-private and absent from population databases. Narumi et al. found them absent from 400 in-house Japanese controls.

**Functional consequence.** Germline alleles are gain of function. Somatic alleles are loss of function and act as rescue events, the inverse of the usual two-hit tumour suppressor model.

**Allelic series.**

| Genotype | Disorder |
|---|---|
| Monoallelic germline GOF missense | `MONDO:0014888 (MIRAGE syndrome)` / `MONDO:0030801 (monosomy 7 myelodysplasia and leukemia syndrome 2)` |
| Biallelic germline LOF (p.Lys1495Glu, p.Arg344Ter) | `MONDO:0012502 (normophosphatemic familial tumoral calcinosis)`, no phenotypic overlap |
| Germline truncating, adult onset | Myeloid malignancy; a W22\* allele was found in an 80-year-old with MDS-EB2 and monosomy 7 ([PMID: 36058856](https://pubmed.ncbi.nlm.nih.gov/36058856/)) |
| Somatic cis LOF or UPD7q | Adaptive rescue, haematological remission |
| Somatic monosomy 7 or del(7q) | Maladaptive rescue, MDS/AML |

**Epigenetics.** No disease-specific DNA methylation or histone modification data exist for SAMD9 disease. Not applicable as currently characterised.

**Chromosomal abnormalities.** Monosomy 7 is the defining somatic lesion, present in 38-73% of cases depending on cohort and time point. Interstitial del(7q) and UPD7q are the alternatives. UPD7q is documented in 21 registry patients, 17 SAMD9L and 4 SAMD9, always on a germline missense background. Germline variant allele fraction in blood is 33% in monosomy 7 cases against 50% in normal-karyotype cases (n = 37 against 28, P < 0.00001), the direct physical signature of clonal elimination of the mutant allele.

---

## 5. Environmental information

No environmental or occupational cause is known, and none is expected for a de novo monogenic disorder. No lifestyle factor modifies risk. Infectious agents act as consequence rather than cause: severe invasive bacterial, viral and fungal infection follows the immune defect and causes most deaths. Enteric *Klebsiella* and *Enterococcus* predominate; CMV, EBV and herpes simplex are reported ([PMID: 38213203](https://pubmed.ncbi.nlm.nih.gov/38213203/), [PMID: 31620126](https://pubmed.ncbi.nlm.nih.gov/31620126/)). One pharmacological consideration is real: recombinant human growth hormone carries a theoretical risk of accelerating clonal evolution, so its use requires haematological clearance first ([PMID: 42483680](https://pubmed.ncbi.nlm.nih.gov/42483680/)).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A de novo heterozygous missense variant arises in **SAMD9** (`HGNC:1348`) at 7q21.2, clustering at aa 390-486 or from aa 600 to the C-terminus, which **leads to** a single amino acid substitution in the P-loop NTPase or adjacent sensing region of the 1589-residue protein.
2. The substitution **lowers the activation threshold** of the protein's autoinhibitory conformation, which **results in** constitutive rather than interferon-triggered activity. *Demonstrated by heterologous expression: wild-type SAMD9 caused mild growth restriction in HEK293 cells while mutants caused profound growth inhibition ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)).*
3. Constitutive SAMD9 activity **results in** inappropriate engagement of its effector functions in the cytoplasm `GO:0005737 (cytoplasm)`: nuclease-mediated interference with translation `GO:0017148 (negative regulation of translation)` and disordered endosomal trafficking `GO:0005768 (endosome)`, `GO:0005769 (early endosome)`, `GO:0034058 (endosomal vesicle fusion)`. *<i class="fa-solid fa-triangle-exclamation"></i> The nuclease arm is inferred for SAMD9 by homology to the SAMD9L Schlafen-like ribonuclease domain, where translational inhibition of flavivirus RNA is demonstrated ([PMID: 41359666](https://pubmed.ncbi.nlm.nih.gov/41359666/)). It is not directly demonstrated for mutant SAMD9.*
4. Disordered endosomal trafficking **leads to** enlarged early endosomes and giant RAB7A-positive late-endosomal vesicles, which **results in** reduced plasma-membrane EGFR and reduced phospho-ERK. *Demonstrated in patient fibroblasts `CL:0000057 (fibroblast)` ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)).*
5. Blunted growth-factor signalling plus translational suppression **result in** cell-autonomous proliferation arrest `GO:0008285 (negative regulation of cell population proliferation)` in every tissue carrying the variant.

From step 5 the chain branches.

**Branch A, non-haematopoietic tissues (no escape route available).**

6A. Proliferation arrest in the developing placenta and fetus **leads to** severe intrauterine growth restriction `HP:0001511 (Fetal growth restriction)` and postnatal failure to thrive `HP:0001508 (Failure to thrive)`, present in 43/44.

7A. Proliferation arrest in the adrenal primordium `UBERON:0001235 (adrenal cortex)`, affecting `CL:0002097 (cortical cell of adrenal gland)`, **results in** adrenal hypoplasia `HP:0000835 (Adrenal hypoplasia)` with small disorganised glands and foamy dysgenetic cortical cells, which **leads to** primary adrenal insufficiency `HP:0008207 (Primary adrenal insufficiency)` with hyponatraemia, hyperkalaemia, hypoglycaemia `HP:0001943 (Hypoglycemia)`, low cortisol `CHEBI:17650 (cortisol)` and markedly raised ACTH.

8A. Proliferation arrest in the gonadal ridge `UBERON:0000991 (gonad)` **results in** gonadal dysgenesis `HP:0000133 (Gonadal dysgenesis)` and under-virilisation, which **leads to** atypical external genitalia in 46,XY individuals `HP:0000811 (Abnormal external genitalia morphology)`, 33/34 affected, ranging from hypospadias `HP:0000047 (Hypospadias)` through microphallus and bifid shawl scrotum to complete female external genitalia.

9A. Proliferation arrest in intestinal epithelium `CL:0019033 (enterocyte)` of `UBERON:0002108 (small intestine)` and `UBERON:0001155 (colon)` **leads to** enteropathy with chronic diarrhoea `HP:0002028 (Chronic diarrhea)` in about 80%, and in `UBERON:0001043 (esophagus)` **results in** achalasia `HP:0002571 (Achalasia)` and dysphagia with recurrent aspiration.

10A. Arrest in `UBERON:0000955 (brain)` and `UBERON:0002037 (cerebellum)` **leads to** microcephaly `HP:0000252 (Microcephaly)`, hydrocephalus `HP:0000238 (Hydrocephalus)`, white matter abnormality and cerebellar neuronal loss. *<i class="fa-solid fa-triangle-exclamation"></i> Neuropathology is reported in single cases ([PMID: 32106287](https://pubmed.ncbi.nlm.nih.gov/32106287/)); the step from SAMD9 activity to neuronal loss is inferred rather than demonstrated.*

**Branch B, haematopoietic stem cells (escape route available).**

6B. Proliferation arrest in `CL:0000037 (hematopoietic stem cell)` within `UBERON:0002371 (bone marrow)` **results in** marrow hypocellularity `HP:0005528 (Bone marrow hypocellularity)` in 32/42, multilineage cytopenia `HP:0001876 (Pancytopenia)`, thrombocytopenia `HP:0001873 (Thrombocytopenia)` in 11/11, and refractory cytopenia of childhood in 38/42.

7B. Cytopenia with lymphopenia `HP:0001888 (Decreased total lymphocyte count)` and neutropenia `HP:0001875 (Decreased total neutrophil count)`, together with thymic hypoplasia in `UBERON:0002370 (thymus)`, **leads to** immunodeficiency `HP:0002721 (Immunodeficiency)` in about 25% and severe invasive infection `HP:0002719 (Recurrent infections)` in 47/56 of syndromic cases, which **results in** death in nearly 60% of fatalities.

8B. The proliferative disadvantage of mutant HSCs relative to any revertant clone **creates a selective pressure**, which **leads to** somatic genetic rescue in at least two thirds of patients. The pressure then splits by escape route.

**Branch B1, adaptive rescue.**

9B1. UPD7q over the wild-type allele, or a cis-acting truncating SAMD9 second hit, **removes the mutant protein** while preserving two copies of chromosome 7, which **results in** clonal expansion of a genetically normal-dosage haematopoietic compartment.

10B1. That expansion **leads to** spontaneous haematological remission, documented in 3 of 7 longitudinally followed patients at median 0.6 years (range 0.4-2.9) with disappearance of monosomy 7 and expansion of somatic SAMD9/SAMD9L mutations, and to 5-year overall survival of 95%.

**Branch B2, maladaptive rescue.**

9B2. Loss of the entire chromosome 7 carrying the mutant allele **removes the mutant protein**, which **results in** the same relief of growth repression, so the monosomy 7 clone expands. Narumi et al.: "Considering the potent growth-restricting activity of the SAMD9 mutants, the loss of chromosome 7 presumably occurred as an adaptation to the growth-restricting condition" ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)).

10B2. Monosomy 7 simultaneously **creates haploinsufficiency** for 7q tumour suppressors, which **leads to** a genomically unstable, pre-leukaemic clone ([PMID: 28346228](https://pubmed.ncbi.nlm.nih.gov/28346228/)). *<i class="fa-solid fa-triangle-exclamation"></i> Which specific 7q genes mediate this is inferred, not established.*

11B2. That clone **acquires** secondary somatic leukaemia drivers in SETBP1, ASXL1, RUNX1, ETV6 and RAS pathway genes (PTPN11, NRAS, KRAS, CBL), which **results in** myelodysplastic syndrome `HP:0002863 (Myelodysplasia)` and progression to acute myeloid leukaemia `HP:0004808 (Acute myeloid leukemia)`. Sequential ETV6 then RUNX1 acquisition preceding AML at age 9 is documented in serial marrows from one untreated patient ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)).

12B2. Monosomy 7 **results in** 5-year overall survival of 76% against 95% for a normal karyotype, and 77% against 93% among the transplanted.

### Supporting detail

**Molecular pathways.** SAMD9 and SAMD9L are interferon-stimulated genes. Downstream, the demonstrated readouts are reduced EGFR at the plasma membrane and reduced phospho-ERK, placing the lesion upstream of MAPK signalling. One case series reported PI3K-Akt pathway enrichment with B-cell dysregulation ([PMID: 42038248](https://pubmed.ncbi.nlm.nih.gov/42038248/)).

**Protein architecture.** The protein carries an N-terminal AlbA_2-like nuclease effector, a central P-loop NTPase, TPR-like sensing repeats and a SAM domain ([PMID: 42791213](https://pubmed.ncbi.nlm.nih.gov/42791213/)). SAMD9L's ribonuclease activity shuts down translation of flavivirus RNA ([PMID: 41359666](https://pubmed.ncbi.nlm.nih.gov/41359666/)). Disease variants are read as lowering the activation threshold of an otherwise autoinhibited effector.

**Cellular processes.** Proliferation arrest, endosomal mis-trafficking, translational suppression. `GO:0006897 (endocytosis)`, `GO:0007032 (endosome organization)`, `GO:0030097 (hemopoiesis)`, `GO:0001558 (regulation of cell growth)`.

**Gene Ontology caveat.** QuickGO annotation for Q5K651 covers only `GO:0005737 (cytoplasm)`, `GO:0005829 (cytosol)`, `GO:0034058 (endosomal vesicle fusion)` and protein binding. For Q8IVG5 it covers only cytoplasm, `GO:0005769 (early endosome)`, mitochondrion and protein binding. No interferon, antiviral, nuclease or translation-regulation GO annotation exists for either protein. That biology is well published and has never been propagated into GO, so those claims carry PMIDs rather than GO evidence codes in this entry.

**Immune involvement.** Immunodeficiency in about 25%, stated by the registry authors as likely an underestimate. OMIM records that immunological testing in 8 patients found no shared severe defect, so infection susceptibility is partly explained by neutropenia and lymphopenia rather than a single defined immune lesion. B-cell dysregulation with reduced memory and naïve B cells, increased CD8 T cells and M2 macrophages was found by blood transcriptome deconvolution in identical twins with MIRAGE ([PMID: 42038248](https://pubmed.ncbi.nlm.nih.gov/42038248/)).

**Metabolic and biochemical abnormalities.** Secondary to adrenal failure: hyponatraemia, hyperkalaemia, hypoglycaemia, low cortisol `CHEBI:17650 (cortisol)`, deficient aldosterone `CHEBI:27584 (aldosterone)`, raised ACTH. No primary enzyme deficiency.

**Molecular profiling.** No published proteomic, metabolomic or lipidomic dataset exists for SAMD9 disease tissue; one blood RNA-seq case series exists ([PMID: 42038248](https://pubmed.ncbi.nlm.nih.gov/42038248/)). Single-cell DNA sequencing has been applied to track competing clones in the marrow, which is the technique that resolved adaptive from maladaptive rescue at clone level. No CRISPR or RNAi screen targets SAMD9 disease biology, although the original identification of SAMD9 as a vaccinia restriction factor came from a genome-wide siRNA screen ([PMID: 26242627](https://pubmed.ncbi.nlm.nih.gov/26242627/)).

---

## 7. Anatomical structures affected

**Primary organs.** `UBERON:0002371 (bone marrow)`, `UBERON:0002369 (adrenal gland)` and specifically `UBERON:0001235 (adrenal cortex)`, `UBERON:0000991 (gonad)` including `UBERON:0000473 (testis)`, `UBERON:0002108 (small intestine)` and `UBERON:0001155 (colon)`, `UBERON:0001043 (esophagus)`.

**Secondary involvement.** `UBERON:0002113 (kidney)` (nephrotic syndrome, FSGS, end-stage renal disease in a long-term survivor), `UBERON:0002370 (thymus)` (hypoplasia in 4/44), `UBERON:0000955 (brain)` and `UBERON:0002037 (cerebellum)`, `UBERON:0002420 (basal ganglion)` and `UBERON:0002316 (white matter)` (lesions in a 22-year survivor, [PMID: 42021048](https://pubmed.ncbi.nlm.nih.gov/42021048/)), `UBERON:0001817 (lacrimal gland)` (hypoplasia with corneal anaesthesia, [PMID: 34690268](https://pubmed.ncbi.nlm.nih.gov/34690268/)), `UBERON:0000007 (pituitary gland)` (panhypopituitarism with GH deficiency), `UBERON:0002106 (spleen)` (hypoplasia, rare), `UBERON:0001987 (placenta)` (disrupted development), `UBERON:0002097 (skin of body)` (diffuse hyperpigmentation from ACTH excess).

**Body systems.** Haematopoietic, endocrine, reproductive, digestive, immune, nervous, renal.

**Cell populations.** `CL:0000037 (hematopoietic stem cell)`, `CL:0000049 (common myeloid progenitor)`, `CL:0000038 (erythroid progenitor cell)`, `CL:0000556 (megakaryocyte)` (absent in marrow aplasia), `CL:0000763 (myeloid cell)`, `CL:0002097 (cortical cell of adrenal gland)`, `CL:0019033 (enterocyte)`, `CL:0000057 (fibroblast)` (the standard assay cell), `CL:0000084 (T cell)`, `CL:0000236 (B cell)`, `CL:0000121 (Purkinje cell)`.

**Subcellular compartments.** `GO:0005737 (cytoplasm)`, `GO:0005829 (cytosol)`, `GO:0005768 (endosome)`, `GO:0005769 (early endosome)`, `GO:0005770 (late endosome)`. Enlarged early endosomes and giant RAB7A-positive late-endosomal vesicles are the cardinal cellular finding.

**Lateralization.** Bilateral and symmetric throughout; adrenal, gonadal and renal involvement is bilateral.

---

## 8. Temporal development

**Onset.** Antenatal or neonatal (Orphanet ORPHA:494433). Fetal growth restriction is detectable at the mid-gestation scan. Adrenal crisis and cytopenia typically declare in the neonatal period or early infancy. Onset is insidious for growth and progressive for haematology.

**Stages.**
1. Prenatal growth restriction and placental dysfunction.
2. Neonatal adrenal insufficiency, cytopenia, enteropathy, infection.
3. Refractory cytopenia of childhood with hypocellular marrow, 38/42 of the haematological cohort.
4. Clonal selection: emergence of UPD7q, cis LOF or monosomy 7 clones.
5. Either spontaneous remission (adaptive route) or MDS with excess blasts, 4/42, and progression to AML (maladaptive route).

**Progression rate.** Variable. Median age at paediatric MDS diagnosis across the registry is 9.6 years (range 0.2-17.6). Severe cytopenias appear between birth and age 2 in about 60% and in later childhood in about 40%.

**Course pattern.** Bidirectional, which distinguishes this disease from most bone marrow failure syndromes. Sahoo, Kozyra and Wlodarski contrast it with GATA2 deficiency (`HGNC:4171`), which is highly penetrant and progressive, while SAMD9/SAMD9L disorders show incomplete penetrance with outcomes from spontaneous remission to malignant progression ([PMID: 33038986](https://pubmed.ncbi.nlm.nih.gov/33038986/)).

**Remission.** Spontaneous and clone-driven. Three of 7 longitudinally followed patients remitted at median 0.6 years with loss of monosomy 7 and expansion of somatic SAMD9/SAMD9L mutations. Donor-derived somatic genetic rescue after sibling allogeneic transplant has also been reported ([PMID: 41173470](https://pubmed.ncbi.nlm.nih.gov/41173470/)).

**Critical periods.** Age 5 is the practical decision boundary. Children aged 5 or under with monosomy 7 and no significant cytopenia are followed with 3-6 monthly counts and marrows, because spontaneous clonal reversal remains possible. Older children with newly diagnosed monosomy 7 go to transplant.

---

## 9. Inheritance and population

**Prevalence.** Orphanet records point prevalence below 1 per 1,000,000, validated, with the entry marked "Case(s)" and sourced to PMIDs 27182967 and 28346228. GeneReviews counted 44 reported individuals in 2020; the pooled literature reached 116 SAMD9 carriers by 2022 ([PMID: 36060959](https://pubmed.ncbi.nlm.nih.gov/36060959/)); the St Jude registry holds 305 SAMD9 plus SAMD9L individuals ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)). <i class="fa-solid fa-triangle-exclamation"></i> The Orphanet figure is an undercount, because germline SAMD9/SAMD9L variants account for at least 8% of paediatric primary MDS ([PMID: 40568716](https://pubmed.ncbi.nlm.nih.gov/40568716/)) and 8-18.6% of paediatric bone marrow failure and MDS cohorts. Ascertainment through haematology finds cases that a dysmorphology-based registry misses.

**Incidence.** No incidence figure is published.

**Inheritance.** Autosomal dominant, nearly always de novo. GeneReviews notes rare inheritance from a heterozygous parent with no apparent features, and presumed parental germline mosaicism in one sibship.

**Penetrance.** De novo syndromic SAMD9 (MIRAGE) shows complete penetrance. Familial SAMD9L bone marrow failure and MDS penetrance is estimated at 65% (22/34) across 8 pedigrees. The overall spectrum shows incomplete penetrance.

**Expressivity.** Highly variable, including between carriers of the same recurrent allele. Part of that variability is somatic: the organ-level phenotype depends on whether and how the haematopoietic compartment escaped.

**Anticipation.** Not applicable; no repeat expansion.

**Germline mosaicism.** Presumed in one reported sibship.

**Founder effects.** None. Pathogenic alleles are private or recurrent by hotspot rather than shared by descent.

**Consanguinity.** No role for the dominant GOF disease. Consanguinity is relevant only to the biallelic LOF disorder `MONDO:0012502 (normophosphatemic familial tumoral calcinosis)`, reported largely in Jewish families of Yemenite origin, and to the homozygous frameshift NM_017654.4:c.480_481del p.Val162Ilefs\*5 reported in a consanguineous Lebanese family ([PMID: 37830462](https://pubmed.ncbi.nlm.nih.gov/37830462/)).

**Carrier frequency.** Not applicable for a dominant de novo disorder.

**Demographics.** Cases are reported worldwide: Japan (index series), Europe (EWOG-MDS), North America (St Jude), China, Poland. No ethnic predilection is established. Sex ratio is approximately equal for the underlying genotype, and ascertainment is skewed because 46,XY individuals show the genital phenotype while 46,XX individuals do not; GeneReviews therefore requires four or more core features in 46,XY and three or more in 46,XX. Age distribution is bimodal in presentation: neonatal for the syndromic form, median 9.6 years for the MDS form, with rare adult-onset haematological disease (9 registry patients, median age 46, range 21-64, 8 of them SAMD9L).

---

## 10. Diagnostics

**Diagnostic criteria.** GeneReviews states plainly: "Formal diagnostic criteria for MIRAGE syndrome have not been established." Its working definition is "46,XY individuals with four or more of the core features; or 46,XX individuals with three or more of the core features", with confirmation requiring "a heterozygous germline gain-of-function pathogenic variant in SAMD9 identified by molecular genetic testing."

**Laboratory tests.** Complete blood count with differential; serum sodium, potassium, glucose, cortisol; plasma ACTH; serum creatinine, BUN, urinalysis; lymphocyte subsets, IgG, vaccine responses. The adrenal pattern is hyponatraemia with hyperkalaemia, hypoglycaemia, low cortisol and markedly elevated ACTH.

**Bone marrow.** `NCIT:C15644 (Bone Marrow Aspiration)` with biopsy. Findings: hypocellularity or aplasia with absent megakaryocytes, erythroid and megakaryocytic dysplasia, or frank MDS/AML.

**Cytogenetics and genomics.** `NCIT:C16768 (Karyotyping)`, `NCIT:C17563 (Fluorescence In Situ Hybridization)`, `NCIT:C18280 (Cytogenetic Analysis)`, SNP array for UPD7q (which karyotype cannot detect), and targeted somatic sequencing for SETBP1, ASXL1, RUNX1, ETV6 and RAS pathway drivers. Cytogenetic follow-up in bone marrow failure syndromes is covered by GFCH guidelines ([PMID: 38016422](https://pubmed.ncbi.nlm.nih.gov/38016422/)).

**Imaging.** Adrenal ultrasound for aplasia or hypoplasia; brain MRI for microcephaly, hydrocephalus and white matter abnormality, and for pituitary anatomy before any growth hormone decision.

**Genetic testing approach.** `NCIT:C101295 (Whole Exome Sequencing)` or `NCIT:C101294 (Whole Genome Sequencing)`, or a paediatric MDS and bone marrow failure panel including GATA2, RUNX1, CEBPA, ANKRD26, ETV6, SAMD9, SAMD9L, PTPN11, NRAS, SETBP1, DDX41, TP53, FLT3, SRP72, JAK3 ([PMID: 40725152](https://pubmed.ncbi.nlm.nih.gov/40725152/)). GeneReviews reports sequence analysis detected the variant in 44/44 probands. Deletion and duplication analysis is not useful: "In theory, deletion of SAMD9 would cause loss of function and therefore would not cause MIRAGE syndrome."

**<i class="fa-solid fa-triangle-exclamation"></i> The critical testing caveat.** A germline variant can be missed in blood because the mutant allele has been purged from the haematopoietic compartment by somatic rescue. Test non-haematopoietic tissue (skin fibroblasts, hair roots), use SNP array, and sequence deeply (over 1000x). A SAMD9L variant present at 13% VAF in blood illustrates the trap ([PMID: 36553623](https://pubmed.ncbi.nlm.nih.gov/36553623/)). Trio whole-genome sequencing uncovered UPD7q and an additional somatic LOF variant in an asymptomatic transmitting mother, which supports screening for mosaic UPD7q "even in cases with apparently normal variant allele frequency" ([PMID: 42154215](https://pubmed.ncbi.nlm.nih.gov/42154215/)). The germline VAF difference of 33% in monosomy 7 against 50% in normal karyotype (P < 0.00001) quantifies the problem.

**Prenatal diagnosis.** Severe early-onset fetal growth restriction with normal Doppler, atypical genitalia, oligohydramnios and hyperechogenic bowel at the mid-gestation scan, with exome sequencing on amniocentesis material ([PMID: 38539345](https://pubmed.ncbi.nlm.nih.gov/38539345/)).

**Differential diagnosis.** GATA2 deficiency (`HGNC:4171`, 3q21.3), which is highly penetrant and progressive without the bidirectional course; Fanconi anaemia; dyskeratosis congenita; Diamond-Blackfan anaemia; Shwachman-Diamond syndrome; acquired aplastic anaemia `MONDO:0015909 (aplastic anemia)`; Silver-Russell syndrome for the growth phenotype; other causes of 46,XY DSD `MONDO:0020040 (46 XY differences of sex development)` and of congenital adrenal hypoplasia. A heterozygous SAMD9 variant without a MIRAGE phenotype has also turned up in an adult CVID cohort ([PMID: 41071379](https://pubmed.ncbi.nlm.nih.gov/41071379/)), which argues for caution before calling an incidental SAMD9 variant causal.

**Screening.** No newborn or population screening exists and none is warranted for a de novo dominant disorder of this rarity. Cascade testing is offered to parents and siblings, with the leukocyte false-negative caveat above. Asymptomatic carriers identified by cascade testing receive a baseline CBC, marrow evaluation with somatic testing, and immunological parameters.

**Omics-based diagnostics.** Not established. No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for this disease.

---

## 11. Outcome and prognosis

**Survival.** The dominant prognostic variable is the acquired karyotype, not the germline genotype ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)): 5-year overall survival 95% with a normal karyotype against 76% with monosomy 7; among 29 transplanted patients, 93% against 77%. Split by gene, the separation is smaller: 84% for 26 SAMD9 against 93% for 16 SAMD9L. In the earliest two MIRAGE series only 5 of 19 were alive at last follow-up; a later series reported 14/16 alive; one SAMD9L series reported 9/10 alive at median 31 years of follow-up.

**Life expectancy in the severe syndromic form.** GeneReviews: "The median age of death in affected individuals is three years. Nearly 60% of the deaths were due to infectious diseases. The oldest affected individual was reported to be alive at age 20 years." A 22-year survivor has since been reported, with three acquired reversion mutations, end-stage renal disease treated by living-donor kidney transplant, and basal ganglia and white matter lesions ([PMID: 42021048](https://pubmed.ncbi.nlm.nih.gov/42021048/)).

**Cause-specific mortality.** Infection dominates. Adrenal crisis, transplant complications (hepatic veno-occlusive disease, respiratory failure) and leukaemic progression account for the rest.

**Morbidity.** Transfusion dependence, lifelong glucocorticoid and mineralocorticoid replacement, feeding support, developmental delay, hearing impairment `HP:0000407 (Sensorineural hearing impairment)` in some, renal failure in long survivors.

**Complications.** Adrenal crisis; sepsis, meningitis and invasive fungal infection; aspiration pneumonia; progression to AML; post-transplant veno-occlusive disease; chronic kidney disease.

**Recovery potential.** Genuine spontaneous haematological remission occurs through adaptive somatic rescue, in 3 of 7 longitudinally followed patients at median 0.6 years. The non-haematopoietic deficits do not remit, because no comparable selective pressure exists outside the marrow.

**Prognostic factors.** Monosomy 7 (adverse); acquisition of secondary leukaemia driver mutations (adverse); in silico variant pathogenicity score, which separated poor-prognosis patients across 28 cases ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)); age over 5 at monosomy 7 diagnosis (adverse, because spontaneous reversal becomes unlikely); severity of adrenal and systemic involvement at transplant (adverse).

**Prognostic biomarkers.** Serial germline variant allele fraction in blood, serial karyotype and SNP array, and a somatic driver panel. Rentas et al.: "progression of MDS to AML can be monitored by following mutation evolution in leukemia related genes in patients with MIRAGE syndrome" ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)).

---

## 12. Treatment

No disease-modifying therapy targets mutant SAMD9. Management replaces what fails and removes the diseased haematopoietic compartment when it becomes dangerous.

**Endocrine replacement.** Hydrocortisone `NCIT:C555 (Therapeutic Hydrocortisone)`, `CHEBI:17650 (cortisol)`, with fludrocortisone `NCIT:C71629 (Fludrocortisone)`, `CHEBI:50885 (fludrocortisone)` for mineralocorticoid replacement, managed by an endocrinologist with stress dosing and crisis protocols. Thyroxine for hypothyroidism `HP:0000821 (Hypothyroidism)` where present.

**Growth hormone.** `NCIT:C837 (Somatropin)`. Use is contentious because of the theoretical risk of accelerating clonal evolution. One documented case treated from age 6 after pituitary MRI and haematological clearance showed improved growth velocity and height SDS over six years with stable counts and no adverse events ([PMID: 42483680](https://pubmed.ncbi.nlm.nih.gov/42483680/)). Prerequisites: documented GH deficiency, pituitary imaging, and haematological evaluation showing no clonal evolution.

**Haematopoietic stem cell transplantation.** `NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation)` is the only curative option for the haematological disease. GeneReviews: "HSCT is curative treatment for myelodysplasia, chronic severe neutropenia, or chronic transfusion dependence", with the warnings that "Presence of adrenal hypoplasia may complicate transplantation, requiring extreme care" and "Monosomy 7 greatly increases the risk for treatment-resistant leukemia."

Outcomes in severe syndromic disease are poor. In a retrospective series of 12 transplanted patients with SAMD9 or SAMD9L mutations, 10 of 12 were alive at median 3.1 years of follow-up, and "Acute post-transplant course was complicated by syndrome-related comorbidities in MIRAGE cases" ([PMID: 31306780](https://pubmed.ncbi.nlm.nih.gov/31306780/)). Among 8 individuals with severe MIRAGE manifestations across two reports, all experienced severe complications including adrenal crisis with blood pressure instability, electrolyte imbalance, systemic infection, hepatic veno-occlusive disease and respiratory failure, and three died of them. A further patient with prominent gastrointestinal and immunological disease improved haematologically after transplant and died at day 440 from sepsis ([PMID: 31620126](https://pubmed.ncbi.nlm.nih.gov/31620126/)). GeneReviews concludes that "in some instances non-curative supportive care for hematologic disease may be preferable to HSCT for optimization of quality of life."

Registry indications ([PMID: 39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/)): for young children with monosomy 7, "(1) progressive immunodeficiency causing severe infections or progressive cytopenia and/or (2) acquisition of secondary leukemic driver mutations"; and "Older patients (aged >5 years) with newly diagnosed monosomy 7 would undergo HSCT."

Donor selection must exclude the familial variant in related donors. Donor-derived somatic genetic rescue after sibling allogeneic transplant has been reported ([PMID: 41173470](https://pubmed.ncbi.nlm.nih.gov/41173470/)). Haploidentical transplant after cord graft failure succeeded in an infant with SAMD9L ataxia-pancytopenia syndrome ([PMID: 36054901](https://pubmed.ncbi.nlm.nih.gov/36054901/)).

**Supportive care.** Red cell `NCIT:C15409 (Packed Red Blood Cell Transfusion)` and platelet `NCIT:C15366 (Platelet Transfusion)` transfusion; antimicrobial prophylaxis `NCIT:C51993 (Antibiotic Prophylaxis)` with coverage for bacteria, viruses and fungi, since "Infections from mixed pathogens are common, which require adequate coverage for bacteria, viruses, and fungi" ([PMID: 38213203](https://pubmed.ncbi.nlm.nih.gov/38213203/)); immunoglobulin replacement `NCIT:C121331 (Intravenous Immunoglobulin Therapy)`, with subcutaneous administration reported ([PMID: 39348076](https://pubmed.ncbi.nlm.nih.gov/39348076/)); G-CSF `NCIT:C26078 (Granulocyte Colony-Stimulating Factor)` for neutropenia; nutritional support including duodenal tube placement and `NCIT:C29484 (Total Parenteral Nutrition)`; pancrelipase for enteropathy in one responsive case despite a normal faecal elastase ([PMID: 35994417](https://pubmed.ncbi.nlm.nih.gov/35994417/)).

**Hypomethylating agents.** Azacitidine `NCIT:C288 (Azacitidine)`, `CHEBI:2038 (5-azacytidine)` is used in paediatric MDS generally; no SAMD9-specific efficacy data exist.

**Clinical trials.** No trial is specific to MIRAGE syndrome or SAMD9. Two list SAMD9 as an eligible genotype:

- **NCT04965597** (BMT CTN 1904), treosulfan-based conditioning for bone marrow failure diseases, status Completed. Transplant criteria for SAMD9/SAMD9L disorders: a pathogenic variant plus severe neutropenia (ANC under 500/uL), or severe or transfusion-dependent anaemia (haemoglobin under 8 g/dL), or severe or transfusion-dependent thrombocytopenia (platelets under 20,000/uL). All such patients require Eligibility Review Committee review.
- **NCT06923670**, prevalence of germline mutations in myeloproliferative neoplasms with family history, not yet recruiting; SAMD9 and SAMD9L appear only as panel entries.

**Gene and cell therapy.** `NCIT:C15238 (Gene Therapy)` is conceptually attractive, because correcting or silencing the mutant allele in HSCs would reproduce the adaptive rescue that already happens spontaneously. No such programme exists. iPSC models carrying SAMD9 and SAMD9L variants are available for preclinical work ([PMID: 39491640](https://pubmed.ncbi.nlm.nih.gov/39491640/)).

**Pharmacogenomics.** No SAMD9-specific pharmacogenomic guidance exists.

**Treatment algorithm.**
1. Confirm the germline diagnosis, testing non-haematopoietic tissue if blood is negative.
2. Replace adrenal hormones immediately; treat crises as emergencies.
3. Establish a haematological baseline: CBC, marrow with cellularity and dysplasia assessment, karyotype, SNP array, somatic sequencing.
4. Stratify. Mild cytopenia with normal karyotype: monitor. Monosomy 7 under age 5 without transfusion dependence or severe neutropenia: 3-6 monthly counts and marrows, allowing time for spontaneous reversal. Monosomy 7 over age 5, progressive cytopenia, progressive immunodeficiency, or secondary driver mutations: proceed to transplant.
5. Manage growth, nutrition, infection, renal function, development and autonomic symptoms in parallel.

---

## 13. Prevention

**Primary prevention.** Not possible. The disease arises from de novo variants with no known modifiable exposure.

**Reproductive prevention.** Once a familial variant is known, prenatal diagnosis and preimplantation genetic testing are available. Recurrence risk is 50% if a parent carries the variant and "slightly greater than that of the general population" otherwise, reflecting the possibility of parental germline mosaicism. Offspring risk is 50% in principle, and GeneReviews notes that "individuals with the typical MIRAGE syndrome phenotype are not known to reproduce, likely owing to the severity of the condition and/or primary gonadal dysfunction."

**Genetic counselling.** `NCIT:C15240 (Genetic Counseling)`. Counselling must cover three specific traps: a negative leukocyte result in a parent does not exclude carriage, because somatically acquired loss of heterozygosity can purge the allele from blood; roughly two thirds of germline variants are initially classified VUS; and a child's phenotype cannot be predicted from the allele alone, because somatic events shape the outcome. The ERN PaedCan European Standard Clinical Practice document for familial leukaemia covers identification, variant interpretation, counselling and surveillance for SAMD9 and SAMD9L carriers and their relatives ([PMID: 36775010](https://pubmed.ncbi.nlm.nih.gov/36775010/)).

**Secondary prevention (surveillance).** GeneReviews states that "No formal surveillance guidelines are available. The recommendations in Table 6 are based on the authors' personal experience."

| System | Evaluation | Frequency |
|---|---|---|
| Myelodysplasia and marrow failure | CBC with differential | Every 4-6 months |
| | Marrow aspirate and biopsy with somatic testing including chromosome 7 | Annually for anyone with cytopenia |
| Growth | Length/height, weight, head circumference | At least annually |
| Adrenal | Examination; sodium, potassium, glucose, cortisol, ACTH | At least annually |
| Gastrointestinal | Diarrhoea, feeding, oesophageal function | As needed |
| Development | Milestones | Every 3-6 months in year 1, annually thereafter |
| Autonomic | Keratoconjunctivitis sicca, corneal ulcer, dyshidrosis, temperature instability | As needed |
| Renal | Creatinine, BUN, urinalysis | At least annually |

For patients with monosomy 7 and no significant cytopenia aged 5 or under, the registry intensifies this to CBC and marrow with somatic testing every 3-6 months. Lifetime endocrinology follow-up applies to SAMD9; lifetime neurology follow-up for ataxia and polyneuropathy applies to SAMD9L.

**Tertiary prevention.** Stress-dose steroid protocols and a written adrenal crisis plan; aggressive early treatment of febrile episodes; aspiration precautions and duodenal feeding where oesophageal dysfunction exists; donor screening to exclude the familial variant before transplant; haematological clearance before any growth hormone.

**Immunisation.** No disease-specific vaccine strategy is published. Standard practice for a child with cytopenia and possible immunodeficiency applies: assess vaccine responses, use caution with live vaccines.

**Public health and environmental interventions.** Not applicable.

---

## 14. Other species and natural disease

**Species carrying the gene.** `NCBITaxon:9606 (Homo sapiens)` has both SAMD9 and SAMD9L. NCBI Datasets orthology for human SAMD9 (GeneID 54809) returns 153 species, including rat (Samd9, GeneID 500011), Chinese hamster, guinea pig, cow and all primates. `NCBITaxon:10090 (Mus musculus)` is **absent from that list**: the mouse has lost SAMD9 by genomic rearrangement and retains only Samd9l (GeneID 209086, MGI:1343184). Li et al. established this: "Although both genes are present in a variety of species, the orthologue for SAMD9 is lost in the mouse lineage due to a unique genomic rearrangement" ([PMID: 17407603](https://pubmed.ncbi.nlm.nih.gov/17407603/)), and a follow-up showed that mouse Samd9l is not a functional paralogue of human SAMD9 ([PMID: 22716256](https://pubmed.ncbi.nlm.nih.gov/22716256/)). The one NCBI Gene record named Samd9 in a mouse belongs to *Mus pahari*, not *Mus musculus*.

**Natural disease in other species.** None is recorded. OMIA holds no naturally occurring SAMD9 disorder in companion animals or livestock. There is no veterinary relevance and no breed predisposition, so no VBO term applies.

**Comparative biology.** SAMD9 and SAMD9L are antiviral restriction factors targeted by poxviruses, which is why the family is under rapid evolutionary turnover and why gene loss in the mouse lineage is unsurprising. `NCBITaxon:10245 (Orthopoxvirus vaccinia)` encodes antagonists of this family, and the C7 protein interacts with SAMD9 to antagonise its antiviral response ([PMID: 32266167](https://pubmed.ncbi.nlm.nih.gov/32266167/)). SAMD9L's ribonuclease domain inhibits flavivirus translation ([PMID: 41359666](https://pubmed.ncbi.nlm.nih.gov/41359666/)). The conservation of the mechanism matters for interpretation: the growth-repressive and antiviral functions are two readouts of one effector.

**Transmission.** No zoonotic potential and no cross-species transmission. The disease is monogenic and germline.

---

## 15. Model organisms

**The central limitation.** No mouse model of SAMD9 gain of function is possible by orthologue knock-in, because *Mus musculus* has no SAMD9 gene. Samd9l knockouts do not substitute, since mouse Samd9l does not reproduce human SAMD9 function. This is the single largest obstacle in the field and it is structural, not technical.

**What exists.**

| System | What it models | Limitation |
|---|---|---|
| Samd9l-deficient mouse (MGI:1343184) | Samd9l(+/-) and Samd9l(-/-) mice "develop myeloid diseases resembling human diseases associated with -7/7q-" ([PMID: 24029230](https://pubmed.ncbi.nlm.nih.gov/24029230/)), matching germline LOF SAMD9L in older humans | Models the paralogue and the loss-of-function arm, not SAMD9 gain of function |
| Patient-derived fibroblasts `CL:0000057 (fibroblast)` | Restricted growth, reduced plasma-membrane EGFR, enlarged early endosomes, giant late-endosomal vesicles ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)), confirmed ultrastructurally ([PMID: 38434662](https://pubmed.ncbi.nlm.nih.gov/38434662/)) | Non-haematopoietic, no clonal selection, no marrow microenvironment |
| HEK293 heterologous expression | Dose-response of growth repression; the standard assay separating GOF variants from benign ones; 83 of 130 germline variants evaluated this way, and 94% of 58 variants suppressed growth in the EWOG-MDS screen ([PMID: 34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/)) | Overexpression artefact risk; no tissue context |
| Patient-derived and variant knock-in iPSCs | Impaired haematopoietic differentiation; isogenic controls allow genotype-phenotype dissection ([PMID: 39491640](https://pubmed.ncbi.nlm.nih.gov/39491640/)) | Immature haematopoiesis; cannot reproduce multi-year clonal evolution |
| `NCBITaxon:7955 (Danio rerio)` | Zebrafish carries a SAMD9 HomoloGene member (GeneID 101886156) | No published SAMD9 disease model; 1:1 orthology not independently confirmed |

**Research applications.** Fibroblast and HEK293 assays answer the functional classification question, which matters directly because about two thirds of germline variants are initially VUS. iPSC-derived haematopoiesis is the best current route to the stem-cell phenotype. Nothing available models the full clonal competition between germline-mutant, UPD7q-rescued and monosomy-7 clones; that process has been reconstructed only from serial patient marrows and single-cell DNA sequencing.

**What a useful model would need.** A humanised SAMD9 knock-in on a background permitting long-term haematopoietic clonal tracking, with a chromosome whose loss produces 7q-equivalent haploinsufficiency. No such system is published.

**Resources.** MGI (Samd9l only), Alliance of Genome Resources, Cellosaurus and ATCC for cell lines, and the St Jude SAMD9/SAMD9L registry.

---

## Evidence base

Seventy-three papers were reviewed across five iterations. The 28 cited here were verified against NCBI E-utilities. The table lists the ones carrying the load.

| PMID | What it contributes | Evidence type | Relation to the model |
|---|---|---|---|
| [27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/) | Defines MIRAGE in 11 patients; wild-type versus mutant growth repression; 2 patients lost the chromosome 7 carrying the mutation | Human clinical + in vitro | Foundation of the gain-of-function model and of the monosomy 7 link |
| [28346228](https://pubmed.ncbi.nlm.nih.gov/28346228/) | Progressive loss of mutant SAMD9 by -7, 7q- and somatic LOF rescues marrow growth and extends survival, while 2 patients developed MDS | Human clinical | Establishes both arms of somatic rescue and the 7q haploinsufficiency cost |
| [34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/) | 669 consecutive paediatric MDS; 8% SAMD9/9L, mutually exclusive with GATA2; SGR in 61%, 95% maladaptive and 51% adaptive | Human clinical | Supplies the population denominator and the rescue-route split |
| [39475954](https://pubmed.ncbi.nlm.nih.gov/39475954/) | St Jude registry, 305 individuals; >90% missense GOF; karyotype-stratified survival; VAF 33% versus 50%; transplant indications | Human clinical | Largest single source; supplies the prognostic separation |
| [36060959](https://pubmed.ncbi.nlm.nih.gov/36060959/) | 116 reported SAMD9 carriers, 64 MDS/monosomy 7 and 52 MIRAGE; milder phenotypes | Human clinical | Shows the umbrella term is correctly framed as a spectrum |
| [33038986](https://pubmed.ncbi.nlm.nih.gov/33038986/) | ~550 GATA2 against ~130 SAMD9/9L cases; incomplete penetrance and bidirectional outcomes | Review | Separates this disease from the progressive GATA2 comparator |
| [40568716](https://pubmed.ncbi.nlm.nih.gov/40568716/) | GATA2 7% and SAMD9/9L 8% of paediatric MDS; monosomy 7 as the "central hub"; adult spliceosome mutations absent in children | Review | Places monosomy 7 at the centre of progression |
| [38649131](https://pubmed.ncbi.nlm.nih.gov/38649131/) | Interferon regulation and adjacency at 7q21.2; germline LOF in older adults with myeloid malignancy | Review | Supports both arms of the allelic series |
| [24029230](https://pubmed.ncbi.nlm.nih.gov/24029230/) | Samd9l(+/-) and (-/-) mice develop -7/7q--like myeloid disease; delayed homotypic endosome fusion with persistent ligand-bound receptors | Model organism | The only mammalian in vivo evidence; covers the LOF arm |
| [17407603](https://pubmed.ncbi.nlm.nih.gov/17407603/) | SAMD9 orthologue lost in the mouse lineage by genomic rearrangement | Computational + model organism | Explains why no mouse GOF model exists |
| [22716256](https://pubmed.ncbi.nlm.nih.gov/22716256/) | Mouse Samd9l is not a functional paralogue of human SAMD9 | Model organism | Closes the substitute-model option |
| [30209174](https://pubmed.ncbi.nlm.nih.gov/30209174/) | Vaccinia C7/K1 restriction acts at the translational level | In vitro | Identifies translation as the effector readout |
| [26242627](https://pubmed.ncbi.nlm.nih.gov/26242627/) | Genome-wide siRNA screen identifies SAMD9 and WDR6 as restriction factors | In vitro | Origin of the antiviral function assignment |
| [41359666](https://pubmed.ncbi.nlm.nih.gov/41359666/) | SAMD9L inhibits flavivirus translation via its Schlafen-like ribonuclease domain, independently of innate immune activation | In vitro | Source of the inference flagged at causal-chain step 3 |
| [42791213](https://pubmed.ncbi.nlm.nih.gov/42791213/) | Domain architecture: AlbA_2 nuclease effector, P-loop NTPase, TPR sensing repeats; translational shutdown by tRNA cleavage | Review | Gives the structural basis of the effector |
| [38434662](https://pubmed.ncbi.nlm.nih.gov/38434662/) | TEM in fibroblasts from 3 patients: increased pinocytosis, vesicle budding, endosome number, large lysosomes and endosomes | In vitro | Independent replication of the endosomal phenotype |
| [32106287](https://pubmed.ncbi.nlm.nih.gov/32106287/) | Neuropathology of 2 MIRAGE patients: microcephaly, hydrocephalus, white matter abnormality, perivascular calcification, cerebellar neuronal loss | Human clinical | Source of the inference flagged at step 10A; challenges a clean SAMD9 versus SAMD9L organ split |
| [29535429](https://pubmed.ncbi.nlm.nih.gov/29535429/) | SAMD9 more severe with IUGR, developmental delay, adrenal, testis, ovary, thymus hypoplasia and early death | Review | Defines the SAMD9 organ profile |
| [28852709](https://pubmed.ncbi.nlm.nih.gov/28852709/) | Ataxia-pancytopenia: all carriers with balance impairment, nearly all with nystagmus and pyramidal signs | Human clinical | Quantifies the SAMD9L contrast |
| [32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/) | 28-case genotype-phenotype analysis; MDS status did not affect survival; in silico scores separated poor prognosis; serial ETV6 then RUNX1 before AML | Human clinical | Refutes MDS status as a prognostic marker; supports clonal monitoring |
| [36553623](https://pubmed.ncbi.nlm.nih.gov/36553623/) | SAMD9L variant at 13% VAF in blood missed by standard filters because of clonal selection | Human clinical | The diagnostic-pitfall case |
| [42154215](https://pubmed.ncbi.nlm.nih.gov/42154215/) | Trio WGS finds UPD7q and a somatic LOF variant in proband and asymptomatic mother; recommends screening for mosaic UPD7q | Human clinical | Extends the pitfall to apparently normal VAF |
| [37830462](https://pubmed.ncbi.nlm.nih.gov/37830462/) | Homozygous frameshift abolishing SAMD9 protein; biallelic versus heterozygous GOF contrast | Human clinical | Anchors the allelic series |
| [36058856](https://pubmed.ncbi.nlm.nih.gov/36058856/) | Germline SAMD9 W22\* in an 80-year-old with MDS-EB2 and monosomy 7 | Human clinical | Adult LOF end of the spectrum |
| [30403727](https://pubmed.ncbi.nlm.nih.gov/30403727/) | Novel p.Phe1017Val in 1 of 49 patients with 46,XY DSD born SGA without adrenal insufficiency | Human clinical | Mild end of the spectrum |
| [31306780](https://pubmed.ncbi.nlm.nih.gov/31306780/) | 12 allogeneic transplants; 10 alive at median 3.1 years; MIRAGE comorbidities complicated the course | Human clinical | Transplant outcome evidence |
| [42483680](https://pubmed.ncbi.nlm.nih.gov/42483680/) | GH deficiency from panhypopituitarism; six years of rhGH with stable counts after haematological clearance | Human clinical | The only GH safety data |
| [42021048](https://pubmed.ncbi.nlm.nih.gov/42021048/) | 22-year survivor with three reversion mutations, ESRD and living-donor kidney transplant, basal ganglia and white matter lesions | Human clinical | Defines the long-survivor phenotype |

Two papers challenge rather than support parts of the model. [PMID: 32106287](https://pubmed.ncbi.nlm.nih.gov/32106287/) shows cerebellar neuronal loss in SAMD9 disease, which weakens the clean paralogue split used in F7 and turns it into a quantitative difference. [PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/) shows that in silico variant pathogenicity scores carry prognostic signal, so the germline allele is not prognostically inert, and the claim in F6 should be read as the karyotype dominating rather than the genotype being irrelevant.

---

## Hypotheses: supported and refuted

**Supported.**

1. <i class="fa-solid fa-circle-check"></i> *The germline SAMD9 lesion is gain of function, not haploinsufficiency.* Supported on four independent axes: heterologous expression dose-response ([PMID: 27182967](https://pubmed.ncbi.nlm.nih.gov/27182967/)), the 94% growth-suppression rate across 58 variants ([PMID: 34621053](https://pubmed.ncbi.nlm.nih.gov/34621053/)), gnomAD constraint (pLI 0.018, o/e LoF 2.05, missense z 2.24), and the ClinVar variant class spectrum (31/31 pathogenic SNVs missense, 0 nonsense).

2. <i class="fa-solid fa-circle-check"></i> *Monosomy 7 arises as an escape from germline growth repression, not as a primary oncogenic event.* Supported by the demonstration that somatic loss of the mutant allele rescues growth and extends survival ([PMID: 28346228](https://pubmed.ncbi.nlm.nih.gov/28346228/)), by the lower germline VAF in monosomy 7 blood (33% against 50%, P < 0.00001), and by spontaneous reversal with loss of monosomy 7 in 3 of 7 longitudinally followed patients.

3. <i class="fa-solid fa-circle-check"></i> *The somatic escape route determines haematological outcome more than the germline allele does.* Supported by 5-year survival of 95% with a normal karyotype against 76% with monosomy 7, a wider separation than the by-gene split of 84% against 93%.

**Refuted or not supported.**

4. <i class="fa-solid fa-circle-xmark"></i> *Germline genotype predicts phenotype.* Not supported as a clean rule. Recurrent alleles such as p.Arg459Gln and p.Arg982Cys produce both severe neonatal MIRAGE and isolated MDS. In silico pathogenicity score carries some prognostic signal across 28 cases ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)), so the relationship is partial rather than absent.

5. <i class="fa-solid fa-circle-xmark"></i> *MDS status itself predicts survival.* Refuted in the 28-case analysis: "the presence of MDS did not impact overall survival" ([PMID: 32619790](https://pubmed.ncbi.nlm.nih.gov/32619790/)). Karyotype and clonal driver acquisition carry the signal.

6. <i class="fa-solid fa-circle-xmark"></i> *Mouse models can address SAMD9 gain of function.* Refuted by the absence of a SAMD9 orthologue in *Mus musculus* ([PMID: 17407603](https://pubmed.ncbi.nlm.nih.gov/17407603/)) and by the demonstration that Samd9l is not a functional substitute ([PMID: 22716256](https://pubmed.ncbi.nlm.nih.gov/22716256/)).

---

## Limitations and knowledge gaps

- <i class="fa-solid fa-triangle-exclamation"></i> No primary dataset was analysed. This report synthesises published literature and public database queries (OLS4, HPO, gnomAD, ClinVar, Orphadata, NCBI E-utilities, QuickGO, NCBI Datasets).
- Phenotype frequencies come from two overlapping sources of modest size: the GeneReviews cohort of 44 and the HPO annotations from the 11-patient index series. Neither is population-based, and both are ascertainment-biased toward severe syndromic cases.
- The Orphanet prevalence of under 1 per 1,000,000 is inconsistent with germline SAMD9/SAMD9L accounting for 8% of paediatric primary MDS. The true prevalence is unknown.
- OMIM pages could not be fetched directly (HTTP 403). The clinical synopsis content was reconstructed from secondary retrieval and from OMIM's own ClinVar depositions; the allelic variant table is directly verified and the synopsis wording is not.
- The gene-split per-organ frequency figure in the 2025 registry review is a graphic without numbers, and its supplementary data were inaccessible, so SAMD9 against SAMD9L organ frequencies could not be tabulated numerically.
- No MeSH term and no Orphanet HPO frequency bands exist for MIRAGE syndrome; the latter was confirmed absent rather than merely unreachable (zero rows in phenotype.hpoa).
- GO carries no annotation for the interferon, nuclease or translation-regulation biology of either SAMD9 or SAMD9L, so those mechanistic steps rest on PMIDs alone.
- Steps 3 and 10A of the causal chain are inferred, and so is the identity of the 7q genes inside step 10B2. The nuclease-to-translational-shutdown arm is demonstrated for SAMD9L and extrapolated to SAMD9; the route from SAMD9 activity to cerebellar neuronal loss rests on single-case neuropathology.
- Survival percentages come from one registry and are not independently replicated. Transplanted patients are a selected subgroup, so the 93% against 77% comparison carries indication bias.

---

## Proposed follow-up

- <i class="fa-solid fa-flask"></i> Build a humanised SAMD9 knock-in model permitting long-term clonal tracking, since no current system reproduces the competition between germline-mutant, UPD7q-rescued and monosomy-7 clones. The engineering problem is choosing a background chromosome whose loss produces 7q-equivalent haploinsufficiency.
- <i class="fa-solid fa-dna"></i> Determine which 7q genes mediate the MDS risk of monosomy 7, which would convert causal-chain step 10B2 from inference to mechanism and identify a therapeutic target.
- <i class="fa-solid fa-vial"></i> Define a functional assay suitable for routine variant classification, given 1,917 ClinVar VUS records against 55 P/LP and the registry statement that about two thirds of germline variants are initially VUS. The HEK293 growth-suppression assay already separates 94% of known pathogenic variants and needs standardisation and a benign control set.
- <i class="fa-solid fa-chart-line"></i> Test prospectively whether serial germline VAF in blood, combined with SNP array for UPD7q, predicts which children with monosomy 7 revert spontaneously. That is exactly the decision the age-5 threshold currently approximates, and it is the highest-value clinical question in the disease.
- <i class="fa-solid fa-virus"></i> Establish whether interferon exposure during infection accelerates clonal evolution, which would connect the infection phenotype to the leukaemia risk and would make infection control a leukaemia-prevention measure rather than only a survival measure.
- <i class="fa-solid fa-magnifying-glass"></i> Curate the interferon, nuclease and translation-regulation biology of SAMD9 and SAMD9L into GO. Six published mechanisms currently have no GO annotation, which keeps them out of every pathway-enrichment analysis that touches this locus.


## Artifacts

- [OpenScientist final report](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist suppl](SAMD9-related_Spectrum_And_Myeloid_Neoplasm_Risk-deep-research-openscientist_artifacts/provenance_work_suppl.pdf)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 25 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 45 |
| On topic | 29 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 116 |
| Resolved | 109 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 108 |
| Terms named correctly | 107 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0100628` (5 mentions) - the report calls it "if available", "SAMD9-related spectrum and myeloid neoplasm risk"; MONDO calls it **SAMD9-related spectrum and myeloid neoplasm risk**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0100628` - called "if available", "SAMD9-related spectrum and myeloid neoplasm risk"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:494433` (3 mentions)
- `GARD:0028005` (2 mentions)
- `OMIM:617053` (1 mention)
- `MGI:1343184` (2 mentions), reported as "Samd9l-deficient mouse"
