---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T07:37:40.945302'
end_time: '2026-12-05T08:20:50.937876'
duration_seconds: 2589.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 5D
  mondo_id: MONDO:0014028
  category: Mendelian
  causal_genes: ECEL1
  omim_id: OMIM:615065
  synonyms: DA5D; ECEL1 distal arthrogryposis; distal arthrogryposis caused by mutation
    in ECEL1; distal arthrogryposis type 5 without ophthalmoparesis; distal arthrogryposis
    type 5 without ophthalmoplegia
provider_config:
  timeout: 7200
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
provider_job_id: ac8565d6-296e-411d-882c-16cfe8e13a94
provider_job_url: https://www.openscientist.io/job/ac8565d6-296e-411d-882c-16cfe8e13a94
run_metadata:
  job_id: ac8565d6-296e-411d-882c-16cfe8e13a94
citation_count: 58
reference_validation:
  total_references: 60
  verified: 60
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 60
  on_topic: 21
  off_topic: 2
  off_topic_references:
  - PMID:42402945
  - PMID:42552986
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 79
  verified: 72
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 15
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0014028
    reported_labels:
    - MONDO
    ontology_label: distal arthrogryposis type 5D
  - term_id: NCIT:C15431
    reported_labels:
    - Recurrence risk 25% per pregnancy for carrier couples
    ontology_label: Hematopoietic Cell Transplantation
  - term_id: GO:0007218
    reported_labels:
    - Molecular pathways:** neuropeptide processing
    ontology_label: neuropeptide signaling pathway
  - term_id: DOID:0111594
    reported_labels:
    - Disease Ontology
    ontology_label: distal arthrogryposis type 5D
  - term_id: NCBITaxon:10090
    reported_labels:
    - Mammalian transgenic rescue
    - Mammalian transgenic
    ontology_label: Mus musculus
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  - VGNC
  - CGNC
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 5D
- **MONDO ID:** MONDO:0014028 (if available)
- **Causal gene(s):** ECEL1
- **OMIM:** OMIM:615065
- **Synonyms:** DA5D; ECEL1 distal arthrogryposis; distal arthrogryposis caused by mutation in ECEL1; distal arthrogryposis type 5 without ophthalmoparesis; distal arthrogryposis type 5 without ophthalmoplegia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 5D** covering all of the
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

# Distal arthrogryposis type 5D (DA5D), MONDO:0014028, OMIM:615065, causal gene ECEL1

A disease characteristics report for knowledge base population, assembled over five autonomous research iterations (13 recorded findings, 78 papers reviewed, ClinVar, gnomAD v4, HPO, GTEx, UniProt, NCBI Gene and IMPC queried directly).

---

## Summary

**Distal arthrogryposis type 5D is caused by biallelic loss-of-function variants in ECEL1** (endothelin-converting enzyme-like 1; HGNC:3147; NCBI Gene 9427; 2q37.1; UniProt O95672), which encodes a 775-residue type II membrane-bound M13 family zinc metalloendopeptidase expressed in neurons. The disease is **neurogenic**. ECEL1 peptidase activity is required in embryonic spinal motor neurons for the final, intramuscular step of motor axon branching. When that activity is absent, motor axons reach the muscle but fail to arborize within it, few neuromuscular junctions form, the fetus moves little from the first trimester, and the joints are fixed at birth. McMillin and colleagues identified the gene by linkage plus whole-genome sequencing in a consanguineous multiplex family and found ECEL1 variants in 5 of 7 DA5D families, roughly 70% of the cohort ([PMID: 23261301](https://pubmed.ncbi.nlm.nih.gov/23261301/)).

**A naming caution.** The serially numbered name invites a specific error. Distal arthrogryposis type 5 (DA5) is an autosomal dominant disease caused by gain-of-function variants in **PIEZO2**, with ophthalmoplegia as a defining feature ([PMID: 30938034](https://pubmed.ncbi.nlm.nih.gov/30938034/), [PMID: 35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/), [PMID: 36317804](https://pubmed.ncbi.nlm.nih.gov/36317804/)). DA5D, the subject of this report, is autosomal **recessive**, caused by **ECEL1**, and is defined partly by the absence of ophthalmoplegia, which is why two of its synonyms are "distal arthrogryposis type 5 without ophthalmoparesis" and "distal arthrogryposis type 5 without ophthalmoplegia". Everything below follows MONDO:0014028 / OMIM:615065 / ECEL1, not PIEZO2.

The clinical signature is quantified by the HPO annotation set for OMIM:615065: limited knee flexion (HP:0006389) in 10/10 annotated patients, decreased muscle mass (HP:0003199) 10/10, congenital hip dislocation (HP:0001374) 9/9, hyperlordosis (HP:0003307) 9/9, tongue atrophy (HP:0012473) 7/7, ptosis (HP:0000508) 7/10 and scoliosis (HP:0002650) 7/10. The knee held in **extension** rather than flexion, combined with asymmetric ptosis and a furrowed or atrophic tongue, is the recognizable pattern. ClinVar holds 102 pathogenic or likely pathogenic ECEL1 records against 141 variants of uncertain significance, and the pathogenic set is dominated by truncating and splice-disrupting alleles (nonsense 18, splice or intronic 17, frameshift 13, missense 13). gnomAD v4 gives a cumulative predicted loss-of-function allele frequency of 4.25e-4, a carrier rate near 1 in 1,177 overall, and a tenfold spread across ancestries from 1 in 284 (African/African-American) to 1 in 2,965 (Finnish).

Because the lesion executes before birth and ECEL1 has no appreciable adult skeletal muscle expression (GTEx v8 median TPM near zero in muscle, 134.0 in ovary, 47.3 in hypothalamus, 31.0 in pituitary), there is no disease-modifying therapy and none is plausible postnatally. Management is serial casting, orthopaedic surgery and rehabilitation. The only effective preventive levers are carrier testing, preimplantation genetic testing and prenatal diagnosis, which matter most in consanguineous families and founder populations where local carrier rates reach 1 in 24 ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: DA5D is a neurogenic disease of motor axon terminal arborization

ECEL1 is a neuronal M13 zinc metalloendopeptidase, not a sarcomeric protein. That matters because roughly half of all distal arthrogryposis is caused by contractile and sarcomeric genes, so the mechanism of DA5D sits in a different compartment from most of its clinical neighbours. The gene-discovery paper states it plainly: *"We used linkage analysis and whole-genome sequencing of a multiplex consanguineous family to identify in endothelin-converting enzyme-like 1 (ECEL1) mutations that result in DA5D"* and *"Mice deficient in Ecel1 exhibit perturbed terminal branching of motor neurons to the endplate of skeletal muscles, resulting in poor formation of the neuromuscular junction"* ([PMID: 23261301](https://pubmed.ncbi.nlm.nih.gov/23261301/)).

The mouse work specifies which step fails. *"DINE gene disruption leads to insufficient arborization of motor nerves after arriving at the skeletal muscle"* ([PMID: 26951213](https://pubmed.ncbi.nlm.nih.gov/26951213/)). Pathfinding and motor neuron survival are intact; terminal branching inside the muscle is what breaks.

gnomAD v4 constraint for ECEL1 is unremarkable (observed/expected LoF 0.855, 90% CI 0.719-1.021; pLI 1.9e-25), which is what a recessive disease gene looks like. Heterozygous carriers are unaffected and ECEL1 is not haploinsufficient.

### <i class="fa-solid fa-chart-column"></i> Finding 2: the ECEL1 variant landscape is truncating and splice-dominated

ClinVar, queried against NM_004826.4, returns 367 germline ECEL1 records: 65 pathogenic, 33 likely pathogenic, 4 pathogenic/likely pathogenic (102 P/LP in total), 141 VUS, 20 with conflicting interpretations, and 100 benign or likely benign.

| Molecular class of P/LP ECEL1 alleles | Count |
|---|---|
| Nonsense | 18 |
| Splice site or intronic | 17 |
| Frameshift | 13 |
| Missense | 13 |
| In-frame indel or CNV | 5 |
| Not classifiable from record title | 36 |

{{figure:plot_1.png|caption=ClinVar ECEL1 variant landscape. Left, germline classification counts across 367 records. Right, molecular class of the 102 pathogenic and likely pathogenic alleles, which are dominated by nonsense, splice and frameshift changes.}}

gnomAD v4 contains 5,271 ECEL1 variants, of which 246 are predicted loss of function, with a cumulative exome allele frequency of 4.25e-4. That implies a pLoF carrier frequency near 1 in 1,177 and a null/null birth frequency near 1 in 5.5 million before any correction for missense alleles or consanguinity. The most frequent single pLoF allele is c.110_155del (p.Phe37CysfsTer151), AC 79, AF 5.1e-5, the same recurrent variant reported in Chinese and Israeli DA5D families.

{{figure:plot_2.png|caption=gnomAD v4 standing variation at ECEL1. Cumulative predicted loss-of-function allele frequency is 4.25e-4 across 246 pLoF variants, implying a carrier rate near 1 in 1,177 and a biallelic-null birth frequency near 1 in 5.5 million under random mating.}}

Two consequences follow. The 38% VUS fraction means an ECEL1 missense finding usually needs segregation or functional support before it can be called. The calculated birth frequency sits far below the observed clinical rate in reported series, which is explained by consanguinity and founder effects rather than by the pLoF frequency. A Sardinian intronic allele illustrates the founder route: *"two patients of Sardinian origin harboring a new intronic homozygous variant in ECEL1 (c.1507-9G>A), which was predicted to affect mRNA splicing by activating a cryptic acceptor site"* ([PMID: 33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/)).

### <i class="fa-solid fa-heart-pulse"></i> Finding 3: the phenotype profile, with explicit patient counts

The HPO annotation set for OMIM:615065 contains 30 terms, 15 of them with explicit counts.

| HPO term | ID | Count | Percent |
|---|---|---|---|
| Limited knee flexion | HP:0006389 | 10/10 | 100 |
| Decreased muscle mass | HP:0003199 | 10/10 | 100 |
| Congenital onset | HP:0003577 | 10/10 | 100 |
| Short neck | HP:0000470 | 10/10 | 100 |
| Congenital hip dislocation | HP:0001374 | 9/9 | 100 |
| Hyperlordosis | HP:0003307 | 9/9 | 100 |
| Tongue atrophy | HP:0012473 | 7/7 | 100 |
| Ptosis | HP:0000508 | 7/10 | 70 |
| Scoliosis | HP:0002650 | 7/10 | 70 |
| Open mouth | HP:0000194 | 5/10 | 50 |
| Hypermobility of distal interphalangeal joints | HP:0006201 | 4/8 | 50 |
| Limited elbow movement | HP:0002996 | 3/7 | 43 |
| Narrow mouth | HP:0000160 | 3/10 | 30 |
| Limited shoulder movement | HP:0006467 | 2/8 | 25 |
| Lagophthalmos | HP:0030001 | 1/10 | 10 |

Qualitative terms without counts: camptodactyly HP:0012385, elbow flexion contracture HP:0002987, adducted thumb HP:0001181, micrognathia HP:0000347, bulbous nose HP:0000414, furrowed tongue HP:0000221, round face HP:0000311, highly arched eyebrow HP:0002553, anteverted nares HP:0000463, short stature HP:0004322, autosomal recessive inheritance HP:0000007. Occasional terms: talipes equinovarus HP:0001762, calcaneovalgus deformity HP:0001848, cleft palate HP:0000175, hypoplastic labia majora HP:0000059.

{{figure:plot_3.png|caption=DA5D phenotype frequency profile from HPO annotations of OMIM:615065, first pass.}}

{{figure:plot_4.png|caption=DA5D HPO phenotype frequency profile after correcting the frequency parsing, with gene and medical-action annotations. Fifteen of thirty terms carry explicit patient counts.}}

An independent Indian cohort of 9 patients from 8 families proposed the same lead feature: *"the presence of fixed knee extension contractures with or without scoliosis could be an important early pointer to DA5D"* ([PMID: 38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/)). The facial and ocular set is confirmed by a Chinese family report: *"The clinical symptoms include contractures of the joints of limbs, especially camptodactyly of the hands and/or feet, unilateral ptosis, a round-shaped face, arched eyebrows, and micrognathia, without ophthalmoplegia"* ([PMID: 32566668](https://pubmed.ncbi.nlm.nih.gov/32566668/)). A South Indian family adds the tongue sign: *"All of them exhibited the distal arthogryposis involving hands and feet, scoliosis, unilateral drooping shoulder, ptosis, central furrow over tip of the tongue and typical facial features"* ([PMID: 33491998](https://pubmed.ncbi.nlm.nih.gov/33491998/)).

### <i class="fa-solid fa-clock"></i> Finding 4: adult expression sits in the wrong tissues, because the disease window is fetal

GTEx v8 median TPM for ECEL1 (ENSG00000171551): ovary 134.0, hypothalamus 47.3, pituitary 31.0, adrenal gland 8.0, caudate 6.6, putamen 6.6, fallopian tube 6.5, testis 3.3, tibial nerve 2.7, nucleus accumbens 2.2. Skeletal muscle is near zero.

{{figure:plot_5.png|caption=ECEL1 tissue expression from GTEx v8 alongside cross-species ortholog and mouse model availability. Adult expression is neuroendocrine and ovarian, with none in skeletal muscle, so the adult atlas does not locate the lesion.}}

The developmental pattern is the relevant one: *"DINE has been expected to play an important role in injured neurons as well as in developing neurons, because of its remarkable transcriptional response to neuronal insults and predominant neuronal expression from the embryonic stage"* ([PMID: 30357652](https://pubmed.ncbi.nlm.nih.gov/30357652/)). The original characterization of the enzyme reached a similar conclusion: *"the very specific expression profile of its mRNA in the central nervous system, suggests that ECEL1 is crucially involved in the nervous control of respiration"* ([PMID: 10961933](https://pubmed.ncbi.nlm.nih.gov/10961933/)).

This mismatch explains why DA5D contractures are fixed and non-progressive, and why postnatal ECEL1 replacement would arrive after the critical period has closed.

### <i class="fa-solid fa-magnifying-glass"></i> Finding 5: sequencing is the only diagnostic route

DA5D has no biochemical marker. Diagnostic yields in arthrogryposis cohorts frame the testing decision.

| Cohort | Design | Yield |
|---|---|---|
| 105-person single-centre AMC cohort ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/)) | Postnatal, deep phenotyping | 55/100 overall; 47/81 of neuromuscular cases |
| 89 arthrogryposis families ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)) | Exome sequencing | 65.2% (58/89) |
| Amsterdam 15-year prenatal series ([PMID: 40195522](https://pubmed.ncbi.nlm.nih.gov/40195522/)) | Prenatal, mixed modalities | 28% overall (18/64), WES 41.7% |
| 67 Chinese families, 69 fetuses ([PMID: 41936055](https://pubmed.ncbi.nlm.nih.gov/41936055/)) | ES after negative karyotype and CNV | 33.3% (14/42) |

The same AMC cohort places DA5D in its etiologic bin: *"Among the remaining 100 cases, 81 (81%) presented with neuromuscular AMC, with defects involving motor neurons/peripheral nerves (52%, 42/81), neuromuscular junctions (7%, 6/81), and skeletal muscle (41%, 33/81)"* ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/)). The exome series reports *"A molecular diagnosis was established in 65.2% (58/89) of families"* ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)), and the prenatal series reports *"The overall genetic diagnostic yield was 28% (18/64), and it increased over the 5-year period from 14% to 50%. Whole exome sequencing had the highest yield (41.7%)"* ([PMID: 40195522](https://pubmed.ncbi.nlm.nih.gov/40195522/)).

Chromosomal microarray is uninformative. In a prenatal DA5D case, CMA showed only a 1p31.1 segmental gain of uncertain significance, and the diagnosis came from WES, which found a novel 5' splice site variant c.2151+2T>A ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)). Because 17 of the 102 P/LP ECEL1 alleles are splice-region or deep-intronic (for example c.1507-9G>A and c.2152-15C>A), exon-only panels can miss a second allele, and genome sequencing or RNA analysis is the right escalation in a phenotypically convincing single-hit case.

### <i class="fa-solid fa-microscope"></i> Finding 6: protein architecture and where the missense alleles land

UniProt O95672 (ECEL1_HUMAN, 775 aa, 87.8 kDa):

| Feature | Residues |
|---|---|
| Cytoplasmic tail | 1-59 |
| Transmembrane signal-anchor (type II topology) | 60-82 |
| Lumenal/extracellular region | 83-775 |
| Peptidase M13 domain | 98-775 |
| Catalytic residues | 613 (active site), 676 (proton donor) |
| Zinc binding | 612, 616, 672 |
| N-glycosylation | N255, N322, N656 |
| Disulfide bonds | 123-760, 131-720, 187-441, 649-772 |

UniProt annotates four DA5D missense variants: R404C (rs532757890), R418S (rs587776919), G607S (noted in patients with ophthalmoplegia) and C760R (rs587777129), which destroys a disulfide partner. Molecular dynamics of the DA5D allele p.Lys179Glu showed loss of zinc binding: *"The reason for the lack of the Zn ion binding in mutation in the ECEL1 protein has been identified by average atomic distance and SMD analysis among the wild-type and mutant"* ([PMID: 36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/)).

Localization is dual. *"Immunoblot and cell-surface biotinylation analysis of transfected cells expressing ECEL1 showed that only a fraction of the protein travelled to the cell surface, while most of the enzyme was present in an intracellular compartment identified by confocal immunofluorescence microscopy and cell fractionation as the ER (endoplasmic reticulum)"* ([PMID: 14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/)). Both GO:0005886 plasma membrane and GO:0005783 endoplasmic reticulum are appropriate cellular component annotations.

Missense alleles converge on two failure modes: destruction of the zinc catalytic site, and destabilization of the folded lumenal ectodomain, which given the large ER-resident pool plausibly causes retention and degradation instead of surface delivery. Truncating alleles remove the M13 domain outright. All routes end at the same place, absent peptidase activity at the motor axon terminal.

### <i class="fa-solid fa-chart-column"></i> Finding 7: carrier burden varies tenfold across ancestries

Cumulative predicted loss-of-function allele frequency in gnomAD v4 exomes, by genetic ancestry group:

| Ancestry group | pLoF AC/AN | q | Carrier ~1 in | Homozygote ~1 in |
|---|---|---|---|---|
| African/African-American | 59/33,480 | 1.76e-3 | 284 | 322,000 |
| South Asian | 42/86,258 | 4.87e-4 | 1,027 | 4.2e6 |
| Remaining | 26/60,396 | 4.30e-4 | 1,163 | 5.4e6 |
| Admixed American | 17/44,724 | 3.80e-4 | 1,316 | 6.9e6 |
| Non-Finnish European | 419/1,112,002 | 3.77e-4 | 1,327 | 7.0e6 |
| Middle Eastern | 2/5,768 | 3.47e-4 | 1,441 | 8.3e6 |
| East Asian | 11/39,700 | 2.77e-4 | 1,805 | 1.3e7 |
| Ashkenazi Jewish | 6/26,136 | 2.30e-4 | 2,174 | 1.9e7 |
| Finnish | 9/53,376 | 1.69e-4 | 2,965 | 3.5e7 |

{{figure:plot_6.png|caption=Ancestry-stratified cumulative ECEL1 predicted loss-of-function allele frequency in gnomAD v4 and the implied carrier rates, spanning 1 in 284 in African/African-American samples to 1 in 2,965 in Finnish samples.}}

Two alleles show geographic structure. c.110_155del p.Phe37CysfsTer151 (total exome AC 63, AF 5.11e-5) is enriched 15-fold in Admixed American samples (AC 9/AN 11,998, AF 7.50e-4) relative to Non-Finnish European (AC 50/AN 1,011,176, AF 4.94e-5). The splice allele c.2151+2T>C (AC 15, AF 1.03e-5) appears almost exclusively in Non-Finnish Europeans (AC 14/AN 1,111,946).

Observed DA5D is far rarer than even these random-mating figures in outbred populations, and the published series come disproportionately from consanguineous families (Saudi, Emirati, Pakistani, Indian, Israeli Arab) or founder populations. **Consanguinity, not ancestry-specific allele frequency, is the dominant determinant of incidence.** One extreme local figure makes the point: in a consanguineous community, *"The carrier frequency is 1:24 (4.2% carriers) in the probands' village"* ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

<i class="fa-solid fa-triangle-exclamation"></i> The sixfold higher pLoF burden in African/African-American samples predicts underascertained disease in that group, since no published DA5D family is of African ancestry. Missense and deep-intronic pathogenic alleles are excluded from these sums, so every figure above is a lower bound.

### <i class="fa-solid fa-flask"></i> Finding 8: the knockout mouse phenocopies the human lesion and localizes it precisely

Conventional DINE/Ecel1 knockout mice die shortly after birth. *"Shortly after birth, these mice died of respiratory failure resulting from a dysfunction of the diaphragm, which showed severe atrophy"* ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)). The same paper localizes the lesion: *"Although there were no obvious deficiencies in numbers of motor neurons in the spinal cord or in the nerve trajectories from the spinal cord to the skeletal muscle in DINE-deficient mice, detailed histochemical analysis demonstrated a significant decrease of nerve terminal arborization in the diaphragm from embryonic day 12.5."* The same defect appears in latissimus dorsi and intercostal muscles.

The rescue experiment is what makes the catalytic site pathogenically interpretable: *"The DINE KO mice, which overexpressed wild-type DINE in motor neurons, succeeded in rescuing the aberrant nerve terminal arborization and lethality after birth, while those overexpressing two types of protease domain-mutated DINE failed"* ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)). A glial component accompanies the axonal one: *"Further histochemical analysis showed abnormal behavior of immature Schwann cells along the DINE-deficient axons"* (same paper), and motor neuron / Schwann cell cocultures showed the protease domain is required for Schwann cell alignment.

A viable conditional line exists: *"Recently, we have generated a mature DINE-deficient (KOTg) mouse, in which exogenous DINE is overexpressed specifically in embryonic motor neurons to avoid aberrant arborization of motor nerves and lethality after birth that occurs in the conventional DINE KO mouse"* ([PMID: 28569783](https://pubmed.ncbi.nlm.nih.gov/28569783/)). KOTg mice survive to adulthood with normal retinal structure, but their injured retinal ganglion cells fail to regenerate even with zymosan. Semaphorin 3A was identified as a DINE substrate relevant to axon arborization ([PMID: 26951213](https://pubmed.ncbi.nlm.nih.gov/26951213/)).

<i class="fa-solid fa-scale-balanced"></i> The mouse is more severe than the human disease: murine diaphragm innervation fails outright and causes neonatal death, whereas human patients survive with distal contractures. That gap suggests residual function in most human alleles, or less ECEL1-dependence of human diaphragm innervation.

### <i class="fa-solid fa-heart-pulse"></i> Finding 9: outcomes show preserved cognition and participation against a heavy surgical and pain burden

No DA5D-specific outcome study exists. The figures below are whole-cohort arthrogryposis multiplex congenita data, applied to DA5D by inference.

| Cohort | n | Findings |
|---|---|---|
| Children, North American registry ([PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/)) | 205 | PROMIS Upper Extremity T 33.0, Mobility 37.2 (both >1.3 SD below mean 50); Pain Interference 46.6, Peer Relationships 51.7 near normal. EQ-5D-Y-3L "a lot of problems": looking after myself 57%, mobility 56%, usual activities 50%, pain 46%, worried or sad 37% |
| Adults, 15 countries ([PMID: 28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/)) | 177 | Mean age 39, 72% female; >90% four-limb involvement; 35% scoliosis or lordosis; mean 9 surgeries; 75% independent; three times the general-population rate of graduate degrees; SF-36 physical function markedly reduced, other domains similar or higher; 50% chronic back pain, 60% joint pain |
| Young adults after paediatric care ([PMID: 31260186](https://pubmed.ncbi.nlm.nih.gov/31260186/)) | 23 | 83% good or excellent general health, 69% community ambulatory, 57% employed, 30% living independently, mean pain 2.6/10, 56% satisfied with life |
| Adults, 14 countries ([PMID: 31260181](https://pubmed.ncbi.nlm.nih.gov/31260181/)) | 83 | Mean 9.8 surgeries (78% foot, 45% knee, 31% hip); knee and shoulder surgery correlated negatively with SF-36 physical component score, elbow surgery positively |
| Adults, single centre ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)) | 42 | Mean age 37; pain at back 60%, wrist 58%, hip 50%, shoulder or elbow 25%; only 2 used pain medication regularly |

The pattern is a static motor impairment with normal cognition and social participation, on which secondary musculoskeletal consequences accumulate. Entrapment neuropathy is one of them: in 2,772 adults with AMC against 100,903,909 controls, carpal tunnel syndrome prevalence ratio was 1.84 (95% CI 1.49-2.27) and cubital tunnel 3.76 (95% CI 2.87-4.91), rising to 16.43-fold and 74.70-fold respectively in the 60-69 age stratum ([PMID: 42402945](https://pubmed.ncbi.nlm.nih.gov/42402945/)). Spinal fusion carries excess risk: 5-year reoperation 21.4% in AMC versus 5.8% in matched idiopathic scoliosis, p < 0.001 ([PMID: 41520309](https://pubmed.ncbi.nlm.nih.gov/41520309/)).

Applied to DA5D, where limited knee flexion is 10/10 and congenital hip dislocation is 9/9, the knee and hip are the joints most likely to drive long-term disability. Two Israeli sisters alive at ages 42 and 46 ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)) confirm a normal lifespan.

### <i class="fa-solid fa-dna"></i> Finding 10: ECEL1 is conserved and single-copy, with no natural animal disease and no IMPC line

| Species | NCBI Gene | Model DB ID | NCBI Taxon |
|---|---|---|---|
| *Homo sapiens* | 9427 (2q37.1) | HGNC:3147 | 9606 |
| *Mus musculus* | 13599 (chr 1, 44.06 cM) | MGI:1343461 | 10090 |
| *Rattus norvegicus* | 60417 (9q35) | RGD:61806 | 10116 |
| *Danio rerio* | 100332538 | ZFIN:ZDB-GENE-130530-692 | 7955 |
| *Canis lupus familiaris* | 486161 | VGNC:40183 | 9615 |
| *Bos taurus* | 513144 | VGNC:28304 | 9913 |
| *Gallus gallus* | 424937 | CGNC:52292 | 9031 |
| *Xenopus tropicalis* | 100496473 | Xenbase XB-GENE-989944 | 8364 |
| *Macaca mulatta* | 721061 | - | 9544 |
| *Pan troglodytes* | 460013 | - | 9598 |

Orthologs also exist in *Equus caballus* (100064653), *Callithrix jacchus* (100399806), *Mesocricetus auratus* (101822786) and 30+ teleosts, reptiles, birds and amphibians. Humans carry three pseudogenes: ECEL1P1 (100131546), ECEL1P2 (347694), ECEL1P3 (260332).

Querying the IMPC genotype-phenotype Solr index returned 0 rows for marker_symbol Ecel1. The same query returned 6 rows for Piezo2, confirming the endpoint works, so this is a genuine absence of a high-throughput knockout line, not a query failure. PubMed searches for naturally occurring ECEL1-associated arthrogryposis in cattle, dogs or other domestic species returned no papers, and ECEL1 has no OMIA entry.

<i class="fa-solid fa-circle-xmark"></i> For the knowledge base, record "no natural disease reported in non-human species" as a positive statement rather than leaving the field blank. Inherited arthrogryposis in cattle and dogs is attributed to other loci and to teratogens.

### <i class="fa-solid fa-pills"></i> Finding 11: treatment is symptomatic, and distal arthrogryposis responds better to casting than classic arthrogryposis

No disease-modifying therapy, clinical trial, gene therapy, RNA therapy or pharmacological treatment targeting ECEL1 exists. Searches return only orthopaedic and rehabilitative management.

Serial casting of wrist flexion contractures in 17 infants, mean follow-up 6 years, split sharply by subtype: *"Patients with distal arthrogryposis had the largest improvement in passive wrist motion, were more functionally independent at final follow-up, and had no recurrence of deformity"*, whereas classic arthrogryposis had 75% recurrence and persistent dependence requiring more than 50% assistance with activities of daily living ([PMID: 11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/)). DA5D is a distal arthrogryposis, so this is the directly relevant arm.

The Ponseti method in 16 patients with 32 arthrogrypotic clubfeet: *"Initial correction was obtained in all but 1 patient. Average number of casts required for correction was 7 (range: 5 to 12)"*, mean post-tenotomy dorsiflexion 5 degrees, 4 relapses needing surgery, no talectomies ([PMID: 19223944](https://pubmed.ncbi.nlm.nih.gov/19223944/)).

The knee is harder. *"Knee-flexion deformity in arthrogryposis multiplex congenita is treated by serial casting into extension, distal femoral osteotomies, distal femoral-guided growth, hemiepiphysiodesis, external fixation, capsulotomy, and soft-tissue releases"*, with a documented complication of tension band screws penetrating the posterior femoral cortex during metaphyseal funnelization in 6 of 6 knees at 6.6 years, causing pain relieved by hardware removal ([PMID: 31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/)). DA5D knees are fixed in **extension**, so the specific operation differs, though the surgical toolkit is the same.

Rehabilitation evidence is case-level: *"Outcomes demonstrate improvement in impairments of body structures and functions, participation, and some activities, through a program of stretching, strengthening, splinting, casting, and bilateral Achilles tenotomies for this infant with arthrogryposis multiplex congenita"* ([PMID: 25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/)).

Candidate NCIT intervention terms: NCIT:C15329 physical therapy, NCIT:C15301 occupational therapy, NCIT:C157074 casting, NCIT:C15315 orthopedic surgery, NCIT:C51830 osteotomy, NCIT:C15688 tenotomy, NCIT:C157975 orthotic device, NCIT:C15325 pain management, NCIT:C15431 genetic counseling, NCIT:C15709 spinal fusion.

### <i class="fa-solid fa-circle-xmark"></i> Finding 12: no environmental etiology, and the phenocopies that form the differential

No toxin, infection, drug, occupational or lifestyle exposure has been reported to cause or modify DA5D. ECEL1 has no entry in the gene-environment interaction literature. Arthrogryposis as a **finding** has well-documented environmental causes, which are phenocopies and belong in the differential:

| Phenocopy | Evidence | Distinguishing feature |
|---|---|---|
| Congenital Zika syndrome | Arthrogryposis in 35.9% of 181 children with Zika-related microcephaly ([PMID: 42946001](https://pubmed.ncbi.nlm.nih.gov/42946001/)); *"In children with arthrogryposis, the risk of death was 7 times as high as in those without this condition (adjusted hazard ratio: 6.49; 95% confidence interval: 1.31-32.20; P = 0.022)"* ([PMID: 39853283](https://pubmed.ncbi.nlm.nih.gov/39853283/)) | Microcephaly, brain imaging abnormalities, maternal exposure |
| Congenital Oropouche virus | Severe microcephaly with arthrogryposis in three confirmed cases ([PMID: 40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/)) | Microcephaly, Amazonian exposure |
| Sorghum stover grazing in cattle | Nine outbreaks 2014-2023 in Brazil with axonal spheroids in cervical spinal cord grey matter; *"All the affected pregnant cows had grazed sorghum stover for periods ranging from 25 days to 4 months"* ([PMID: 40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/)) | Bovine, dietary history |
| Trisomy 18 | Prenatal clenched hand series: trisomy 18 in 18/40 (45%) ([PMID: 43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/)) | Aneuploidy on karyotype or CMA |
| STAC3 disorder | c.851G>C homozygous in 25/127 (20%) Southern African patients with congenital hypotonia, arthrogryposis in 38%; *"A carrier rate of 1/56 and a predicted birth rate of 1/12 500 was estimated from a healthy cohort"* ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)) | Hypotonia-dominant, population-specific founder allele |

The one real non-genetic risk factor for DA5D is **parental consanguinity**, which raises the probability of autozygosity for a rare recessive ECEL1 allele. Most published DA5D families are consanguineous.

Prenatal detection of the relevant limb phenotype is poor in routine care: in 703 consecutive patients in a Norwegian congenital upper limb anomaly registry, *"Prenatal ultrasonography detected the upper limb anomaly in 49 (7.0%) of the patients"* ([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)). That rate explains why most DA5D is diagnosed after birth despite a first-trimester lesion, and why targeted scanning in an at-risk consanguineous family is more informative than population screening.

---

## Mechanistic model

### The causal chain, step by step

Steps are tagged by evidence type. **Steps 3 and 7 are inferred rather than demonstrated in humans.**

1. **Biallelic ECEL1 loss-of-function variants** (nonsense, frameshift, canonical or deep-intronic splice, or zinc-site missense) are present in the proband. *(human genetic:* [PMID: 23261301](https://pubmed.ncbi.nlm.nih.gov/23261301/)*)*
2. This **results in** absent or catalytically inactive ECEL1, a type II membrane M13 zinc metallopeptidase with catalytic residues at 613 and 676 and zinc coordination at 612, 616 and 672, in embryonic spinal motor neurons. The p.Lys179Glu allele abolishes zinc binding in molecular dynamics *(computational:* [PMID: 36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/)*)* and most of the protein is ER-retained *(in vitro:* [PMID: 14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/)*)*.
3. Loss of peptidase activity **results in** failure to process semaphorin 3A and related neuropeptide substrates at the axon terminal. *(model organism:* [PMID: 26951213](https://pubmed.ncbi.nlm.nih.gov/26951213/)*)* <i class="fa-solid fa-triangle-exclamation"></i> **Inferred for humans: the human substrate at the motor terminal has not been identified.**
4. This **leads to** failure of intramuscular terminal arborization of motor axons from embryonic day 12.5, with misalignment of immature Schwann cells, while motor neuron number and proximal nerve trajectory stay normal. Rescue requires a protease-competent transgene. *(model organism:* [PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/), [PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)*)*
5. Failed arborization **results in** formation of few neuromuscular junctions and functional denervation of muscle in utero. *(model organism)*
6. This **leads to** reduced fetal movement, detected on ultrasound as *"characteristic findings on ultrasonography of fixated knee extension and reduced fetal movement at the gestational age of 13 weeks + 2 days and 12 weeks + 4 days"*. *(human prenatal:* [PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)*)*
7. Fetal akinesia **leads to** periarticular connective tissue fixation in the held posture and failure of muscle mass to accrue. <i class="fa-solid fa-triangle-exclamation"></i> **Inferred: this is the standard fetal akinesia deformation sequence model, not demonstrated for ECEL1.**
8. This **results in** the clinical picture at birth: limited knee flexion 10/10, decreased muscle mass 10/10, congenital hip dislocation 9/9, hyperlordosis 9/9, tongue atrophy 7/7, ptosis 7/10, scoliosis 7/10.

**Branch A, cranial.** Motor innervation of extraocular, facial and tongue musculature gives ptosis, open mouth, micrognathia and furrowed tongue; the G607S allele is annotated in patients with ophthalmoplegia, which is the source of the DA5 versus DA5D naming problem.

**Branch B, phrenic, species-dependent.** In mouse, diaphragm arborization fails outright and causes neonatal respiratory death ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)). In human DA5D this branch is mild or absent, which is why patients survive.

```dot
digraph DA5D {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  A [label="Biallelic ECEL1\nLoF variants"];
  B [label="No / inactive\nM13 zinc peptidase"];
  C [label="Unprocessed Sema3A-type\nsubstrate at terminal"];
  D [label="Schwann cell\nmisalignment"];
  E [label="Failed intramuscular\naxon arborization (E12.5)"];
  F [label="Sparse neuromuscular\njunctions"];
  G [label="Fetal akinesia\n(12w4d on ultrasound)"];
  H [label="Periarticular fixation,\nno muscle accrual"];
  I [label="Congenital contractures\nknee 10/10, hip 9/9"];
  J [label="Cranial branch:\nptosis, tongue atrophy"];
  K [label="Phrenic branch:\nmouse lethal, human spared"];
  A -> B;
  B -> C [style=dashed, label="inferred"];
  B -> D;
  C -> E;
  D -> E;
  E -> F;
  F -> G;
  G -> H [style=dashed, label="inferred"];
  H -> I;
  F -> J;
  F -> K [style=dashed];
}
```

{{figure:plot_7.png|caption=Ordered causal chain for DA5D from the initiating ECEL1 lesion to clinical contractures, colour-coded by evidence type. Steps resting on inference rather than direct demonstration are marked.}}

### Ontology terms for the mechanism

| Category | Terms |
|---|---|
| Biological process (GO) | GO:0007413 axonal fasciculation, GO:0048675 axon extension, GO:0007528 neuromuscular junction development, GO:0007218 neuropeptide signaling pathway, GO:0016485 protein processing, GO:0003016 respiratory system process |
| Molecular function (GO) | GO:0004222 metalloendopeptidase activity, GO:0008237 metallopeptidase activity |
| Cellular component (GO) | GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum |
| Cell types (CL) | CL:0000100 motor neuron, CL:0002008 Schwann cell precursor, CL:0000187 muscle cell |
| Anatomy (UBERON) | UBERON:0001134 skeletal muscle tissue, UBERON:0003725 phrenic nerve, UBERON:0001103 diaphragm, UBERON:0000982 skeletal joint, UBERON:0002240 spinal cord |
| Chemical (CHEBI) | CHEBI:29105 zinc(2+), the catalytic cofactor |

{{figure:plot_8.png|caption=Summary of the DA5D evidence base. Left, HPO phenotype frequencies for OMIM:615065 with k/n annotations. Right, molecular class distribution of the 102 pathogenic and likely pathogenic ECEL1 alleles in ClinVar.}}

---

## Report by template section

### 1. Disease information

DA5D is an autosomal recessive distal arthrogryposis: congenital contractures predominantly of the distal joints, with knees held in extension, hip dislocation, scoliosis, asymmetric ptosis, a furrowed or atrophic tongue and characteristic facial features (bulbous nose, round face, highly arched eyebrows, anteverted nares, micrognathia), without ophthalmoplegia. Intelligence is normal and the motor deficit is static.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0014028 |
| OMIM | 615065 |
| Orphanet | 329457 |
| Disease Ontology | DOID:0111594 |
| MedGen | 767329 |
| UMLS | C3554415 |
| GARD | 0013059 |
| ICD-10 | Q74.3 (arthrogryposis multiplex congenita) |
| MeSH | D001176 (arthrogryposis), no DA5D-specific descriptor |

Synonyms: DA5D; ECEL1 distal arthrogryposis; distal arthrogryposis caused by mutation in ECEL1; distal arthrogryposis type 5 without ophthalmoparesis; distal arthrogryposis type 5 without ophthalmoplegia.

Source of information: aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD) plus published case series and case reports. No EHR-derived DA5D cohort exists. The HPO frequency denominators (n = 7 to 10) come from curated case reports, not a registry.

### 2. Etiology

**Primary cause:** biallelic pathogenic variants in ECEL1. Genetic, Mendelian, fully penetrant where reported.

**Genetic risk factors:** the causal variants themselves. No susceptibility loci or GWAS signals exist for DA5D, which is expected for a Mendelian recessive disease with no common-variant architecture. <i class="fa-solid fa-circle-xmark"></i> **No modifier genes have been identified.** One report found a homozygous MUSK variant (c.2572C>T, p.Arg858Cys) co-segregating with a homozygous ECEL1 variant in a patient with pretibial vertical skin creases, but its clinical significance is stated as unknown ([PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)), so it cannot be recorded as a modifier.

**Environmental risk factors:** <i class="fa-solid fa-circle-xmark"></i> none identified. The only non-genetic determinant is **parental consanguinity**, which raises autozygosity probability. Age, sex and occupational exposure have no reported effect.

**Protective factors:** <i class="fa-solid fa-circle-xmark"></i> none identified, genetic or environmental. No protective allele is known.

**Gene-environment interactions:** <i class="fa-solid fa-circle-xmark"></i> none reported. ECEL1 has no gene-environment interaction entry relevant to DA5D.

### 3. Phenotypes

See the frequency table in Finding 3. Characteristics across the phenotype set:

- **Onset:** congenital in all patients (HP:0003577, 10/10). The lesion is detectable in utero from 12 weeks 4 days of gestation ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)).
- **Severity:** moderate to severe for joint contractures, mild for facial and ocular features. Variable between families, with an allelic series ranging from severe congenital contractural syndromes to milder DA5D ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)).
- **Progression:** the neurological deficit is **static**. Joint deformity and its musculoskeletal consequences (scoliosis, degenerative change, entrapment neuropathy, chronic pain) progress with age and with surgical history.
- **Phenotype types:** all are clinical signs and physical manifestations. <i class="fa-solid fa-circle-xmark"></i> There are **no laboratory abnormalities** and **no behavioural phenotype**. Creatine kinase is not reported as a DA5D marker. Muscle biopsy shows mild myopathic features with core-like areas and nCAM-positive fibres suggesting an innervation problem ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)); one autopsy series read the secondary muscle histology as a primary myopathy: *"The postmortem examinations confirmed AMC and suggested a diagnosis of centronuclear myopathy (CNM) due to characteristic histological findings in muscle biopsies"* ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)).
- **Electrophysiology:** motor axonopathy is demonstrable. In three DA5D patients from two families, *"Electrophysiology showed prominent motor axonopathy"* ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)).
- **Quality of life impact per phenotype:** limited knee flexion and hip dislocation drive mobility loss (PROMIS Mobility T 37.2 in AMC children, [PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/)); upper limb contractures drive self-care difficulty (57% of AMC children report "a lot of problems" looking after themselves); scoliosis and back pain dominate adult complaint (60% back pain in [PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)); ptosis has ophthalmic consequences requiring long-term follow-up ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

### 4. Genetic and molecular information

**Causal gene:** ECEL1, HGNC:3147, NCBI Gene 9427, Ensembl ENSG00000171551, UniProt O95672, OMIM gene entry 605896, locus 2q37.1, reference transcript NM_004826.4. Aliases DA5D, DINE, ECEX, XCE.

**Variant classification and type:** see Finding 2. 102 P/LP, 141 VUS, 100 B/LB in ClinVar, with pathogenic alleles mostly truncating. Representative published alleles: c.110_155del p.Phe37CysfsTer151 (recurrent, Chinese and Israeli families), c.1507-9G>A (Sardinian founder, [PMID: 33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/)), c.2152-15C>A with c.110_155del in compound heterozygosity ([PMID: 38327621](https://pubmed.ncbi.nlm.nih.gov/38327621/)), c.2151+2T>A splice ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)), c.1184+1G>T splice in an Emirati child ([PMID: 28114145](https://pubmed.ncbi.nlm.nih.gov/28114145/)), c.158C>A p.Pro53Leu in a Pakistani family ([PMID: 31555621](https://pubmed.ncbi.nlm.nih.gov/31555621/)), c.602T>C p.Met201Thr and c.83C>T p.Ala28Val in Indian families ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)), c.1163T>C p.Leu388Pro ([PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)), c.1742_1743insT with c.2314T>G p.Cys772Gly ([PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/)), c.633G>C p.Trp211Cys ([PMID: 33966749](https://pubmed.ncbi.nlm.nih.gov/33966749/)).

**Allele frequency:** cumulative pLoF AF 4.25e-4 in gnomAD v4, ancestry-stratified in Finding 7.

**Origin:** <i class="fa-solid fa-circle-check"></i> germline, biallelic. No somatic ECEL1 involvement in DA5D, so COSMIC is not applicable.

**Functional consequence:** loss of function. Complete for truncating alleles; for missense alleles, either loss of zinc coordination at the catalytic site ([PMID: 36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/)) or destabilization of the lumenal ectodomain, for example p.Cys772Gly, where *"the c.2314T>G missense mutation resulted in the failure of forming 1 disulfide bond"* ([PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/)). <i class="fa-solid fa-circle-xmark"></i> No gain-of-function or dominant-negative mechanism is reported for ECEL1, which contrasts with PIEZO2 in DA5.

**Epigenetic information:** <i class="fa-solid fa-circle-xmark"></i> **no DNA methylation, histone modification or chromatin study of DA5D exists.** One case report predicted that c.2152-15C>A *"impaired the methylation of ECEL1 serving as an H3K27me3 modification site"* ([PMID: 38327621](https://pubmed.ncbi.nlm.nih.gov/38327621/)), but this is a computational prediction without experimental support and should not be recorded as an epigenetic finding.

**Chromosomal abnormalities:** <i class="fa-solid fa-circle-xmark"></i> DA5D is not caused by aneuploidy, translocation or inversion. A small number of ClinVar P/LP records are CNVs affecting ECEL1, but karyotype and CMA are normal in typical DA5D ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)).

### 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **No environmental factor, lifestyle factor or infectious agent causes or modifies DA5D.** This is a positive statement of absence, supported by the lack of any ECEL1 gene-environment literature and by the Mendelian recessive architecture. The arthrogryposis phenocopies with environmental or infectious causes are listed in Finding 12 and belong in the differential diagnosis, not the etiology.

### 6. Mechanism and pathophysiology

The ordered causal chain, the branches and the ontology terms are given in the Mechanistic model section above. Additional detail against the template checklist:

- **Molecular pathways:** neuropeptide processing (GO:0007218) and semaphorin signalling at the growth cone. ECEL1 has no entry in a named canonical cascade (no Wnt, MAPK, mTOR or PI3K-AKT involvement reported), and KEGG and Reactome do not place ECEL1 in a disease pathway.
- **Cellular processes:** axon terminal branching, neuromuscular junction assembly, Schwann cell alignment along axons. <i class="fa-solid fa-circle-xmark"></i> Apoptosis, autophagy and cell cycle dysregulation are **not** part of the mechanism: motor neuron number is normal in the knockout ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)).
- **Protein dysfunction:** loss of function via truncation, zinc-site destruction or ectodomain destabilization with probable ER retention.
- **Metabolic changes:** <i class="fa-solid fa-circle-xmark"></i> none reported. No metabolomic, lipidomic or energy-metabolism phenotype.
- **Immune involvement:** <i class="fa-solid fa-circle-xmark"></i> none. DA5D is not inflammatory or autoimmune.
- **Tissue damage mechanism:** the muscle change is secondary to functional denervation in utero (decreased muscle mass 10/10; nCAM-positive fibres on biopsy, [PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)), with fatty infiltration visible on muscle MRI in older patients: tensor fascia lata, hamstring, lateral compartment and gastrocnemius in one patient, gluteus maximus, quadriceps, hamstrings and both leg compartments in monozygotic twins ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)). No oxidative stress, ischemia or fibrosis mechanism is documented.
- **Biochemical abnormality:** deficiency of a zinc metalloendopeptidase. No circulating enzyme assay exists.
- **Molecular profiling:** <i class="fa-solid fa-circle-xmark"></i> no DA5D transcriptomic, proteomic, metabolomic or lipidomic dataset exists in GEO, PRIDE, MetaboLights or ArrayExpress. GTEx v8 provides normal-tissue expression only (Finding 4).
- **Advanced technologies:** <i class="fa-solid fa-circle-xmark"></i> no single-cell, spatial transcriptomic, multi-omic or CRISPR/RNAi screen data for ECEL1 in a DA5D context.

### 7. Anatomical structures affected

**Organ level.** Primary: skeletal muscle and its motor innervation, and the synovial joints of the limbs. Secondary: vertebral column (scoliosis HP:0002650, hyperlordosis HP:0003307), hip joint (congenital dislocation HP:0001374), eyelid (ptosis HP:0000508), tongue (atrophy HP:0012473), mandible (micrognathia HP:0000347), palate (occasional cleft HP:0000175). Body systems: musculoskeletal and peripheral nervous. <i class="fa-solid fa-circle-xmark"></i> Cardiovascular, digestive, renal and endocrine systems are **not** involved. Respiratory involvement is the mouse branch and is not a feature of human DA5D.

**UBERON terms:** UBERON:0001134 skeletal muscle tissue, UBERON:0000982 skeletal joint, UBERON:0001485 knee joint, UBERON:0001464 hip joint, UBERON:0001130 vertebral column, UBERON:0001711 eyelid, UBERON:0001723 tongue, UBERON:0002240 spinal cord, UBERON:0003725 phrenic nerve (mouse branch), UBERON:0001103 diaphragm (mouse branch).

**Tissue and cell level.** Nervous tissue (lower motor neurons and their terminal arbors), glial tissue (immature Schwann cells), striated muscle (secondarily hypotrophic), periarticular connective tissue (secondarily contracted). **CL terms:** CL:0000100 motor neuron, CL:0002008 Schwann cell precursor, CL:0002573 Schwann cell, CL:0000187 muscle cell, CL:0000188 skeletal muscle cell, CL:0000057 fibroblast.

**Subcellular level.** GO:0005886 plasma membrane and GO:0005783 endoplasmic reticulum, the dual localization established in vitro ([PMID: 14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/)); GO:0043005 neuron projection and GO:0031594 neuromuscular junction as the functional sites.

**Lateralization.** Limb contractures are bilateral and usually roughly symmetric. Ptosis is characteristically **unilateral or asymmetric** ([PMID: 32566668](https://pubmed.ncbi.nlm.nih.gov/32566668/)), and one series describes unilateral drooping shoulder ([PMID: 33491998](https://pubmed.ncbi.nlm.nih.gov/33491998/)). Muscle MRI shows asymmetric fatty infiltration ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)).

### 8. Temporal development

**Onset:** congenital, with the biological lesion in the first trimester. Mouse arborization failure begins at E12.5 ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)); the human correlate is fixed knee extension and reduced fetal movement at 12w4d and 13w2d ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)). The onset pattern is neither acute nor insidious in the usual sense: the phenotype is complete at birth.

**Progression:** the neurological lesion does not progress. Follow-up over 15 years in four families showed a stable phenotype ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)). What progresses is secondary: scoliosis, joint degeneration, fatty muscle infiltration, entrapment neuropathy (reaching a 74.70-fold cubital tunnel rate ratio in the 60-69 stratum, [PMID: 42402945](https://pubmed.ncbi.nlm.nih.gov/42402945/)), and chronic pain.

**Stages:** no formal staging system exists for DA5D. A practical division is prenatal (akinesia), neonatal (fixed contractures, feeding and ptosis), childhood (casting and surgery, mean 9 to 10 lifetime operations), and adult (pain, degenerative change, entrapment neuropathy).

**Duration:** chronic and lifelong. Lifespan is normal; sisters are documented at ages 42 and 46 ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

**Remission:** <i class="fa-solid fa-circle-xmark"></i> no spontaneous remission. Treatment-induced improvement of range is real and, for distal arthrogryposis wrists, durable with no recurrence after infant serial casting ([PMID: 11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/)).

**Critical periods.** The biological window for preventing the lesion closes in the first trimester, before the E12.5-equivalent arborization stage. The window for mechanical correction is infancy and early childhood, when casting gives the largest gain after the first session ([PMID: 11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/)).

### 9. Inheritance and population

**Prevalence and incidence:** <i class="fa-solid fa-circle-xmark"></i> **no direct prevalence or incidence estimate for DA5D exists.** Orphanet classes it as <1/1,000,000. Arthrogryposis multiplex congenita overall has an incidence near 1 in 3,000 live births ([PMID: 35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/)). From gnomAD pLoF frequencies alone, the biallelic-null birth frequency under random mating is roughly 1 in 3 x 10^5 (African/African-American) to 1 in 3.5 x 10^7 (Finnish), with about 1 in 7 x 10^6 for Non-Finnish Europeans. These exclude missense and deep-intronic alleles and ignore consanguinity, so they bracket rather than estimate the true rate.

**Inheritance:** autosomal recessive (HP:0000007). DA5D is the only autosomal recessive subtype among the distal arthrogryposes: *"Distal arthrogryposis is mostly autosomal dominantly inherited, while only one sub-type DA type 5D is inherited in an autosomal recessive manner"* ([PMID: 31555621](https://pubmed.ncbi.nlm.nih.gov/31555621/)).

**Penetrance:** complete in all reported biallelic cases. Heterozygous carriers (parents and siblings in multiple families) are phenotypically normal ([PMID: 28114145](https://pubmed.ncbi.nlm.nih.gov/28114145/), [PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/), [PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)).

**Expressivity:** variable. The allelic spectrum runs from severe congenital contractural syndromes to milder DA5D ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)), and reports have extended the phenotype with pretibial vertical skin creases ([PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)) and knee cartilage degradation on MRI ([PMID: 38327621](https://pubmed.ncbi.nlm.nih.gov/38327621/)). Monozygotic twins with the same c.83C>T allele differed, one having perinatal insult, seizures, mild intellectual disability and primary optic atrophy that the other lacked ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)).

**Genetic anticipation:** <i class="fa-solid fa-circle-xmark"></i> not applicable. ECEL1 is not a repeat expansion locus.

**Germline mosaicism:** <i class="fa-solid fa-circle-xmark"></i> no case reported.

**Founder effects:** documented. The Sardinian c.1507-9G>A intronic allele is attributed to a founder effect: *"The frequency of the variant is very low in the general human population, and its presence in our families can be attributed to a founder effect"* ([PMID: 33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/)). A possible founder variant is reported in an Indian cohort ([PMID: 38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/)), and c.110_155del is enriched 15-fold in gnomAD Admixed American samples.

**Consanguinity:** the dominant determinant of incidence. Reported families are Saudi ([PMID: 23829171](https://pubmed.ncbi.nlm.nih.gov/23829171/)), Emirati ([PMID: 28114145](https://pubmed.ncbi.nlm.nih.gov/28114145/)), Pakistani ([PMID: 31555621](https://pubmed.ncbi.nlm.nih.gov/31555621/)), Indian ([PMID: 38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/), [PMID: 33491998](https://pubmed.ncbi.nlm.nih.gov/33491998/)) and Israeli Arab ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

**Carrier frequency:** ~1 in 1,177 globally for pLoF alleles (gnomAD v4), 1 in 284 to 1 in 2,965 by ancestry (Finding 7), and 1 in 24 in one consanguineous village ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

**Sex ratio:** <i class="fa-solid fa-circle-xmark"></i> no sex bias expected or reported for an autosomal recessive disease. Published cases include both sexes, and no quantitative sex-ratio estimate exists.

**Geographic distribution:** case reports from Saudi Arabia, the United Arab Emirates, Pakistan, India, Israel, Italy (Sardinia), China, Turkey, Canada and the United States. This reflects reporting and consanguinity patterns, not a true endemic distribution.

### 10. Diagnostics

**Laboratory tests:** <i class="fa-solid fa-circle-xmark"></i> none diagnostic. No enzyme assay, no biochemical marker, no LOINC code specific to DA5D.

**Biomarkers:** <i class="fa-solid fa-circle-xmark"></i> none. No circulating protein or metabolite marker is known, and no FDA biomarker entry exists.

**Imaging:** prenatal ultrasound shows fixed knee extension, reduced fetal movement, clubfoot and abnormal facial profile. In 69 AMC fetuses, clubfoot was the most common finding at 50.7% and abnormal facial profile at 30.43% ([PMID: 41936055](https://pubmed.ncbi.nlm.nih.gov/41936055/)). Postnatally, muscle MRI shows asymmetric fatty infiltration ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)), and knee MRI can show cartilage degradation ([PMID: 38327621](https://pubmed.ncbi.nlm.nih.gov/38327621/)). Radiographs document hip dislocation and scoliosis.

**Electrophysiology:** nerve conduction and EMG show motor axonopathy ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)). In an adult AMC cohort more broadly, *"Neurogenic changes were identified in 61% of electrophysiological studies, with 31% showing sensory-motor neuropathy"* ([PMID: 42271604](https://pubmed.ncbi.nlm.nih.gov/42271604/)).

**Biopsy and pathology:** muscle biopsy shows mild myopathic features, core-like areas and nCAM-positive fibres indicating an innervation problem ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)). <i class="fa-solid fa-triangle-exclamation"></i> Biopsy can mislead: secondary changes have been read as centronuclear myopathy ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)).

**Genetic testing, recommended approach:**

| Modality | Utility in DA5D |
|---|---|
| Exome sequencing (trio preferred) | First line. 65.2% yield in postnatal arthrogryposis families ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)), 41.7% prenatally ([PMID: 40195522](https://pubmed.ncbi.nlm.nih.gov/40195522/)). Used to diagnose DA5D in multiple reports |
| Genome sequencing | Escalation when ES finds one allele. Captures deep-intronic splice alleles. Used for trio-WGS diagnosis of DA5D ([PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/)) |
| Arthrogryposis or neuromuscular gene panel | Reasonable with a classic phenotype; DA5D diagnosed by NGS panel ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)). Risk of missing non-coding alleles |
| Single-gene ECEL1 Sanger | Useful after autozygosity mapping in a consanguineous family ([PMID: 23829171](https://pubmed.ncbi.nlm.nih.gov/23829171/)) or for cascade testing of a known familial variant |
| Chromosomal microarray | <i class="fa-solid fa-circle-xmark"></i> Uninformative; normal or incidental findings ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)) |
| Karyotype | <i class="fa-solid fa-circle-xmark"></i> Normal. Useful only to exclude trisomy 18 in a fetus with clenched hand ([PMID: 43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/)) |
| FISH, mtDNA testing, repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> Not applicable |

**Omics-based diagnostics:** <i class="fa-solid fa-circle-xmark"></i> no validated RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy test for DA5D. RNA analysis of patient material is a reasonable adjunct for classifying candidate splice alleles, though no DA5D-specific protocol is published.

**Clinical criteria:** no formal society diagnostic criteria exist. The operational definition is distal joint contractures present at birth plus biallelic pathogenic ECEL1 variants. The clinical pointer is fixed knee **extension** contractures with or without scoliosis ([PMID: 38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/)).

**Differential diagnosis:**

| Condition | Gene or cause | Distinguishing feature |
|---|---|---|
| DA5 (PIEZO2) | PIEZO2 gain of function, AD | Ophthalmoplegia, short stature, restrictive lung disease, dominant pedigree ([PMID: 30938034](https://pubmed.ncbi.nlm.nih.gov/30938034/), [PMID: 35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/)) |
| DA2A (Freeman-Sheldon) | MYH3 | Whistling face, microstomia, dominant ([PMID: 35415130](https://pubmed.ncbi.nlm.nih.gov/35415130/)) |
| Amyoplasia | Sporadic | Internally rotated shoulders, extended elbows, no family history |
| Congenital myasthenic syndrome | MUSK and others | Fatigable weakness, decrement on repetitive stimulation, treatable |
| Congenital Zika or Oropouche syndrome | ZIKV / OROV | Microcephaly, brain calcification, maternal exposure ([PMID: 42946001](https://pubmed.ncbi.nlm.nih.gov/42946001/), [PMID: 40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/)) |
| Trisomy 18 | Aneuploidy | Clenched hand, multisystem anomalies, abnormal karyotype ([PMID: 43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/)) |
| STAC3 disorder | STAC3 c.851G>C | Congenital hypotonia dominant, Southern African founder ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)) |
| Nemaline myopathy | NEB and others | Hypotonia, respiratory failure, rod bodies on biopsy ([PMID: 33966749](https://pubmed.ncbi.nlm.nih.gov/33966749/)) |

**Screening:** <i class="fa-solid fa-circle-xmark"></i> DA5D is not on any newborn screening panel and should not be, since no treatment benefits from presymptomatic detection and the phenotype is visible at birth. Carrier screening is justified in consanguineous families and in founder communities with a known allele. Cascade testing of relatives after a familial variant is identified is standard.

### 11. Outcome and prognosis

**Survival and life expectancy:** normal. No DA5D-specific mortality figure exists, and no death directly attributable to DA5D is reported in the human literature. Documented survival to ages 42 and 46 ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)). <i class="fa-solid fa-triangle-exclamation"></i> The severe end of the ECEL1 allelic spectrum includes fetal akinesia with pregnancy termination ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/), [PMID: 33966749](https://pubmed.ncbi.nlm.nih.gov/33966749/), [PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)), so perinatal outcome depends on where in the spectrum the alleles fall.

**Morbidity, disability and quality of life:** the AMC figures in Finding 9 apply. Mobility and self-care are the worst domains; peer relationships and pain interference sit near population norms in children; adults reach higher-than-average education and 75% independence despite a mean of 9 to 10 operations.

**Complications:** scoliosis requiring fusion, with 21.4% 5-year reoperation versus 5.8% in idiopathic scoliosis ([PMID: 41520309](https://pubmed.ncbi.nlm.nih.gov/41520309/)); fracture after hardware removal in 9.4% of patients and 6.8% per removal event, with 3 fractures in AMC versus 0 in matched cerebral palsy ([PMID: 41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/)); entrapment neuropathy ([PMID: 42402945](https://pubmed.ncbi.nlm.nih.gov/42402945/)); chronic pain with sex differences, 82.7% reporting pain over 7 days and greater intensity in females ([PMID: 42552986](https://pubmed.ncbi.nlm.nih.gov/42552986/)); long-term ophthalmic complications of the ptosis ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)).

**Recovery potential:** the contractures do not resolve spontaneously. Range of motion improves with casting and surgery and, for distal arthrogryposis wrists, the improvement holds without recurrence ([PMID: 11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/)).

**Prognostic factors:** wheelchair use, small for gestational age, prolonged neonatal hospitalization, increased number of orthopaedic surgeries and caregiver stress were all associated with lower health-related quality of life in 205 AMC children ([PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/)). Joint-specific surgical history matters in adults: knee and shoulder surgery correlate negatively with SF-36 physical component score, elbow surgery positively ([PMID: 31260181](https://pubmed.ncbi.nlm.nih.gov/31260181/)).

**Prognostic biomarkers:** <i class="fa-solid fa-circle-xmark"></i> none. Genotype-phenotype correlation within ECEL1 is not established well enough to predict severity from allele class.

### 12. Treatment

See Finding 11 for the evidence. Summary by modality, with NCIT terms:

| Modality | Content | NCIT |
|---|---|---|
| Serial casting | Infant wrist casting, largest gain after the first session, no recurrence in distal arthrogryposis ([PMID: 11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/)) | NCIT:C157074 casting |
| Ponseti clubfoot management | Mean 7 casts, correction in 31/32 feet, no talectomies ([PMID: 19223944](https://pubmed.ncbi.nlm.nih.gov/19223944/)) | NCIT:C157074, NCIT:C15688 tenotomy |
| Knee surgery | Osteotomy, guided growth, hemiepiphysiodesis, external fixation, capsulotomy, soft tissue release ([PMID: 31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/)); Ilizarov distraction corrected 10/10 knees with no recurrence at 1 year 3 months ([PMID: 15363237](https://pubmed.ncbi.nlm.nih.gov/15363237/)) | NCIT:C51830 osteotomy, NCIT:C15315 orthopedic surgery |
| Talectomy (salvage) | 19 talectomies, all feet plantigrade and pain-free, mean follow-up 62 months ([PMID: 38316372](https://pubmed.ncbi.nlm.nih.gov/38316372/)); OxAFQ scores lower than controls in all domains, footwear satisfaction the main concern ([PMID: 35699522](https://pubmed.ncbi.nlm.nih.gov/35699522/)) | NCIT:C15315 |
| Spinal fusion for scoliosis | Higher adverse events and 21.4% 5-year reoperation versus 5.8% in idiopathic scoliosis ([PMID: 41520309](https://pubmed.ncbi.nlm.nih.gov/41520309/)) | NCIT:C15709 spinal fusion |
| Physical and occupational therapy | Stretching, strengthening, splinting with documented range and pain gains ([PMID: 25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/)) | NCIT:C15329, NCIT:C15301 |
| Pain management | 82.7% of adults report pain, yet only 2 of 42 use medication regularly ([PMID: 42552986](https://pubmed.ncbi.nlm.nih.gov/42552986/), [PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)). An undertreated area | NCIT:C15325 pain management |
| Genetic counselling | Recurrence risk 25% per pregnancy for carrier couples | NCIT:C15431 |

<i class="fa-solid fa-circle-xmark"></i> **Pharmacotherapy:** none exists for the disease itself, and no pharmacogenomic consideration attaches to ECEL1. <i class="fa-solid fa-triangle-exclamation"></i> Anaesthetic caution is warranted on general arthrogryposis grounds (difficult intubation, difficult venous access, malignant hyperthermia concern in some distal arthrogryposes, [PMID: 35415130](https://pubmed.ncbi.nlm.nih.gov/35415130/)), though no ECEL1-specific anaesthetic risk is documented.

<i class="fa-solid fa-circle-xmark"></i> **Gene therapy, cell therapy, RNA therapy, targeted therapy, immunotherapy:** none exists and none is in trial. <i class="fa-solid fa-circle-xmark"></i> **No clinical trial with an NCT identifier targets DA5D or ECEL1.** The mechanistic reason is the therapeutic window: the mouse rescue required ECEL1 expression in **embryonic** motor neurons ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)), so any molecular therapy would have to act in the first trimester.

**Treatment strategy:** no published algorithm is specific to DA5D. The practical order is early range-of-motion therapy and serial casting in infancy, Ponseti management of clubfoot, staged orthopaedic surgery for knee and hip, scoliosis surveillance with fusion where indicated, and lifelong pain and function management. Joint-specific decision-making is supported by the divergent SF-36 correlations of knee, shoulder and elbow surgery ([PMID: 31260181](https://pubmed.ncbi.nlm.nih.gov/31260181/)).

### 13. Prevention

**Primary prevention:** <i class="fa-solid fa-circle-xmark"></i> nothing can prevent DA5D in a conceptus that already carries two pathogenic alleles. Population-level primary prevention reduces to lowering autozygosity risk through genetic counselling in consanguineous communities, and carrier screening where a founder allele is known. A carrier rate of 1 in 24 in one village ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)) is the kind of figure that makes community carrier screening cost-effective.

**Secondary prevention:** prenatal diagnosis by chorionic villus sampling or amniocentesis in an at-risk couple with a known genotype, and preimplantation genetic testing for monogenic disease (PGT-M). Targeted first-trimester ultrasound in at-risk pregnancies can detect fixed knee extension and reduced movement from 12w4d ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)). <i class="fa-solid fa-triangle-exclamation"></i> Routine population ultrasound is a poor screen: only 7.0% of congenital upper limb anomalies were detected prenatally in 703 patients ([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)).

**Tertiary prevention:** early physiotherapy and casting to limit contracture, scoliosis surveillance, caution with hardware removal given a 6.8% per-event fracture rate ([PMID: 41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/)), surveillance for entrapment neuropathy which rises steeply with age ([PMID: 42402945](https://pubmed.ncbi.nlm.nih.gov/42402945/)), and active pain management given its current undertreatment.

**Immunization:** <i class="fa-solid fa-circle-xmark"></i> not applicable to DA5D, relevant only to the arboviral phenocopies.

**Behavioural interventions, public health and environmental interventions, prophylaxis:** <i class="fa-solid fa-circle-xmark"></i> none applicable. There is no modifiable exposure.

**Counselling:** autosomal recessive counselling with a 25% recurrence risk per pregnancy for a carrier couple, carrier testing for siblings of the proband and for the extended family in consanguineous pedigrees, and discussion of PGT-M and prenatal diagnosis. Multiple reports document heterozygous unaffected parents and siblings, which supports a straightforward counselling message ([PMID: 28114145](https://pubmed.ncbi.nlm.nih.gov/28114145/), [PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/), [PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)).

### 14. Other species and natural disease

**Taxonomy and orthologs:** see the Finding 10 table. Single-copy ECEL1 orthologs span vertebrates from teleosts to primates, with NCBI Taxon IDs given.

**Breed:** <i class="fa-solid fa-circle-xmark"></i> not applicable. No VBO breed term attaches to an ECEL1 disease.

**Natural disease:** <i class="fa-solid fa-circle-xmark"></i> **no naturally occurring ECEL1-associated disease is recorded in any non-human species.** ECEL1 has no OMIA entry, and PubMed searches for inherited ECEL1 arthrogryposis in cattle, dogs or other domestic species returned nothing. Inherited arthrogryposis in livestock and companion animals is attributed to other loci and to teratogens. The sorghum-associated bovine outbreaks are a toxic axonopathy, not an ECEL1 disease ([PMID: 40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/)).

**Veterinary relevance:** none for ECEL1 specifically. Arthrogryposis is veterinarily important as a syndrome, with Japanese encephalitis virus producing arthrogryposis, scoliosis and kyphosis with myelodysplasia in a subset of 235 JEV-positive piglets ([PMID: 41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/)).

**Comparative pathology:** the mouse and human lesions agree on the cellular target (motor axon terminal arborization) and differ in severity and in respiratory involvement. The mouse dies of diaphragm denervation; humans do not.

**Evolutionary conservation:** single-copy conservation across 40+ vertebrate species, with amino acid conservation across humans and seven other species at the p.Cys772 position ([PMID: 40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/)), supports a conserved developmental function.

**Transmission:** <i class="fa-solid fa-circle-xmark"></i> not applicable. DA5D is genetic, with no zoonotic potential or cross-species susceptibility.

### 15. Model organisms

| Model | Type | Identifier | Phenotype recapitulation |
|---|---|---|---|
| Ecel1/DINE conventional knockout mouse | Mammalian germline knockout | MGI:1343461, NCBITaxon:10090 | <i class="fa-solid fa-circle-check"></i> Recapitulates the cellular lesion: failed terminal arborization from E12.5, sparse NMJs, Schwann cell misalignment, normal motor neuron number and pathfinding ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)). <i class="fa-solid fa-triangle-exclamation"></i> Does not recapitulate the survivable human course: dies neonatally of diaphragm failure |
| DINE KOTg conditional rescue mouse | Mammalian transgenic rescue | NCBITaxon:10090 | Survives to adulthood; used to study adult axon regeneration rather than DA5D contractures ([PMID: 28569783](https://pubmed.ncbi.nlm.nih.gov/28569783/)) |
| Motor-neuron-specific DINE transgenic lines (wild-type and two protease-domain mutants) on KO background | Mammalian transgenic | NCBITaxon:10090 | Structure-function tool: wild-type rescues, protease-dead does not ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)) |
| Motor neuron / Schwann cell coculture | In vitro | - | Shows the protease domain is required for Schwann cell alignment ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)) |
| Transfected cell lines expressing ECEL1 | In vitro | - | Establishes ER and plasma membrane localization ([PMID: 14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/)) |
| Molecular dynamics of wild-type and mutant ECEL1 | Computational | - | Zinc binding lost in the p.Lys179Glu mutant ([PMID: 36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/)) |

<i class="fa-solid fa-circle-xmark"></i> **Gaps in the model inventory:** no rat, zebrafish, Xenopus, Drosophila or C. elegans ECEL1 model is published, despite conserved orthologs with ZFIN and Xenbase identifiers. No IMPC line exists (0 rows for Ecel1 against 6 for Piezo2 in the same Solr query). No patient-derived iPSC line, no motor neuron organoid, no CRISPR knock-in of a specific DA5D allele, and no humanized mouse.

**Applications of existing models:** developmental timing of arborization, the requirement for catalytic activity, Schwann cell interaction, substrate identification (semaphorin 3A), and adult axon regeneration (the KOTg line). **Limitations:** neonatal lethality of the conventional knockout blocks study of contracture formation and of postnatal interventions, and no model carries a human DA5D missense allele, so allele-specific severity cannot be tested.

---

## Hypotheses supported and refuted

| Hypothesis | Status | Basis |
|---|---|---|
| DA5D is neurogenic, caused by failure of motor axon terminal arborization | <i class="fa-solid fa-circle-check"></i> Supported | Mouse arborization defect from E12.5 with normal motor neuron number ([PMID: 20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/)); protease-dependent rescue ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)); human electrophysiology shows motor axonopathy ([PMID: 34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/)) |
| Catalytic activity, not merely protein presence, is the lost function | <i class="fa-solid fa-circle-check"></i> Supported | Protease-domain-mutant transgenes fail to rescue ([PMID: 27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/)); zinc binding lost in a DA5D missense allele ([PMID: 36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/)) |
| The disease window is prenatal and closed at birth | <i class="fa-solid fa-circle-check"></i> Supported | Ultrasound phenotype at 12w4d ([PMID: 25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/)); mouse lesion at E12.5; static postnatal course over 15 years of follow-up ([PMID: 30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/)) |
| Consanguinity rather than ancestry-specific allele frequency drives incidence | <i class="fa-solid fa-circle-check"></i> Supported | gnomAD random-mating expectation far below the reported case rate; reported families overwhelmingly consanguineous; village carrier rate 1 in 24 ([PMID: 36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/)) |
| Adult ECEL1 expression identifies the disease-relevant tissue | <i class="fa-solid fa-circle-xmark"></i> Refuted | GTEx shows ovary, hypothalamus and pituitary with near-zero skeletal muscle expression, none of which is the lesion site |
| An environmental or gene-environment contribution shapes DA5D severity | <i class="fa-solid fa-circle-xmark"></i> Not supported | No exposure, toxin, infection or lifestyle factor is reported, and no ECEL1 gene-environment literature exists |
| Modifier genes explain the variable expressivity | <i class="fa-solid fa-circle-xmark"></i> Not supported | No modifier identified. The only candidate, a homozygous MUSK variant, is reported as of unknown significance ([PMID: 29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/)) |
| A natural animal model of ECEL1 disease exists | <i class="fa-solid fa-circle-xmark"></i> Refuted | No OMIA entry, no veterinary literature, no IMPC line |

---

## Evidence base

| PMID | Role in this report | Evidence type |
|---|---|---|
| [23261301](https://pubmed.ncbi.nlm.nih.gov/23261301/) | Gene discovery; ECEL1 variants in 5/7 DA5D families; states the mouse NMJ defect | Human genetic |
| [26951213](https://pubmed.ncbi.nlm.nih.gov/26951213/) | Arborization defect after axons reach muscle; semaphorin 3A as substrate | Model organism |
| [27122033](https://pubmed.ncbi.nlm.nih.gov/27122033/) | Protease-domain requirement; Schwann cell misalignment | Model organism, in vitro |
| [20484637](https://pubmed.ncbi.nlm.nih.gov/20484637/) | E12.5 timing; diaphragm failure; normal motor neuron number | Model organism |
| [28569783](https://pubmed.ncbi.nlm.nih.gov/28569783/) | Viable KOTg conditional line | Model organism |
| [14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/) | ER and plasma membrane localization | In vitro |
| [36794879](https://pubmed.ncbi.nlm.nih.gov/36794879/) | Zinc binding lost in a DA5D missense allele | Computational |
| [10961933](https://pubmed.ncbi.nlm.nih.gov/10961933/) | CNS-restricted expression | Model organism, expression |
| [30357652](https://pubmed.ncbi.nlm.nih.gov/30357652/) | Embryonic and injury-induced neuronal expression | Review |
| [25708584](https://pubmed.ncbi.nlm.nih.gov/25708584/) | First-trimester ultrasound phenotype; misleading muscle histology | Human prenatal |
| [38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/) | Indian cohort; fixed knee extension as the early pointer; possible founder variant | Human clinical |
| [32566668](https://pubmed.ncbi.nlm.nih.gov/32566668/) | Facial and ocular feature set; absence of ophthalmoplegia | Human clinical |
| [33491998](https://pubmed.ncbi.nlm.nih.gov/33491998/) | Furrowed tongue; unilateral drooping shoulder | Human clinical |
| [34682174](https://pubmed.ncbi.nlm.nih.gov/34682174/) | Motor axonopathy on electrophysiology; muscle MRI fatty infiltration; two novel alleles | Human clinical |
| [30131190](https://pubmed.ncbi.nlm.nih.gov/30131190/) | 15-year follow-up; muscle pathology with nCAM-positive fibres | Human clinical |
| [33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/) | Sardinian founder intronic allele c.1507-9G>A | Human genetic |
| [36459431](https://pubmed.ncbi.nlm.nih.gov/36459431/) | Village carrier rate 1 in 24; long-term ophthalmic complications; survival to 42 and 46 | Human clinical |
| [38327621](https://pubmed.ncbi.nlm.nih.gov/38327621/) | Compound heterozygous c.2152-15C>A and c.110_155del; knee cartilage degradation | Human clinical |
| [39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/) | Prenatal WES diagnosis; CMA uninformative | Human prenatal |
| [40372224](https://pubmed.ncbi.nlm.nih.gov/40372224/) | Trio-WGS diagnosis; disulfide-disrupting missense; cross-species conservation | Human genetic |
| [28114145](https://pubmed.ncbi.nlm.nih.gov/28114145/) | Emirati consanguineous family; splice allele | Human clinical |
| [31555621](https://pubmed.ncbi.nlm.nih.gov/31555621/) | Pakistani family; DA5D as the only AR distal arthrogryposis | Human clinical |
| [29663639](https://pubmed.ncbi.nlm.nih.gov/29663639/) | Pretibial skin creases; MUSK variant of unknown significance | Human clinical |
| [23829171](https://pubmed.ncbi.nlm.nih.gov/23829171/) | Autozygosity mapping plus exome in consanguineous families | Human genetic |
| [33966749](https://pubmed.ncbi.nlm.nih.gov/33966749/) | First-trimester fetal akinesia; DA5D confirmed on amniocentesis material | Human prenatal |
| [40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/) | AMC etiologic breakdown placing DA5D in the motor neuron category | Human clinical |
| [31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/) | 65.2% exome yield in arthrogryposis families | Human clinical |
| [40195522](https://pubmed.ncbi.nlm.nih.gov/40195522/) | 28% prenatal yield, WES 41.7% | Human clinical |
| [41936055](https://pubmed.ncbi.nlm.nih.gov/41936055/) | 33.3% ES yield after negative karyotype and CNV; prenatal ultrasound feature frequencies | Human clinical |
| [11744853](https://pubmed.ncbi.nlm.nih.gov/11744853/) | Serial casting: no recurrence in distal arthrogryposis versus 75% in classic | Human clinical |
| [19223944](https://pubmed.ncbi.nlm.nih.gov/19223944/) | Ponseti correction of 31/32 arthrogrypotic clubfeet | Human clinical |
| [31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/) | Knee surgical options and a tension-band screw complication | Human clinical |
| [15363237](https://pubmed.ncbi.nlm.nih.gov/15363237/) | Ilizarov correction of 10 knees with no recurrence | Human clinical |
| [38316372](https://pubmed.ncbi.nlm.nih.gov/38316372/) | Talectomy outcomes over 10 years | Human clinical |
| [35699522](https://pubmed.ncbi.nlm.nih.gov/35699522/) | OxAFQ after talectomy versus matched controls | Human clinical |
| [25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/) | Rehabilitation case report | Human clinical |
| [39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/) | 205 children, PROMIS and EQ-5D-Y | Human clinical |
| [28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/) | 177 adults, 15 countries | Human clinical |
| [31260186](https://pubmed.ncbi.nlm.nih.gov/31260186/) | 23 young adults after paediatric care | Human clinical |
| [31260181](https://pubmed.ncbi.nlm.nih.gov/31260181/) | 83 adults; joint-specific surgery versus SF-36 | Human clinical |
| [40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/) | 42 adults; pain distribution and function | Human clinical |
| [42552986](https://pubmed.ncbi.nlm.nih.gov/42552986/) | 73 adults; sex differences in pain | Human clinical |
| [42402945](https://pubmed.ncbi.nlm.nih.gov/42402945/) | 2,772 adults; entrapment neuropathy prevalence ratios | Human clinical |
| [41520309](https://pubmed.ncbi.nlm.nih.gov/41520309/) | Spinal fusion reoperation risk | Human clinical |
| [41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/) | Fracture after hardware removal | Human clinical |
| [42271604](https://pubmed.ncbi.nlm.nih.gov/42271604/) | Norwegian adult AMC cohort; neurological findings | Human clinical |
| [34844631](https://pubmed.ncbi.nlm.nih.gov/34844631/) | Psychosocial wellbeing scoping review | Review |
| [30938034](https://pubmed.ncbi.nlm.nih.gov/30938034/) | DA5 / PIEZO2 differential | Human clinical |
| [35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/) | DA5 / PIEZO2 differential; AMC incidence 1 in 3,000 | Human clinical |
| [36317804](https://pubmed.ncbi.nlm.nih.gov/36317804/) | PIEZO2 phenotype extension | Human clinical |
| [35415130](https://pubmed.ncbi.nlm.nih.gov/35415130/) | DA2A differential; anaesthetic cautions | Human clinical |
| [42946001](https://pubmed.ncbi.nlm.nih.gov/42946001/) | Zika phenocopy; arthrogryposis in 35.9% | Human clinical |
| [39853283](https://pubmed.ncbi.nlm.nih.gov/39853283/) | Zika arthrogryposis mortality HR 6.49 | Human clinical |
| [40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/) | Oropouche phenocopy | Human clinical |
| [40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/) | Sorghum axonopathy in cattle | Veterinary |
| [41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/) | JEV piglet arthrogryposis with myelodysplasia | Veterinary |
| [43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/) | Prenatal clenched hand; trisomy 18 in 45% | Human clinical |
| [38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/) | STAC3 founder phenocopy | Human clinical |
| [42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/) | 7.0% prenatal detection of upper limb anomalies | Human clinical |
| [32779773](https://pubmed.ncbi.nlm.nih.gov/32779773/) | Exome yield in severe fetal akinesia | Human clinical |

Databases queried directly: ClinVar via NCBI E-utilities, gnomAD v4 GraphQL API (variants, per-ancestry allele counts, constraint), the HPO annotation API for OMIM:615065, the GTEx v8 median gene expression API, UniProt REST (O95672), NCBI Gene esearch/esummary/efetch for orthologs and model-organism cross-references, EBI OLS4 for MONDO metadata, and the IMPC Solr genotype-phenotype index.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Small denominators.** The HPO frequency table rests on 7 to 10 annotated patients drawn from curated case reports. A figure of "100%" means "10 of 10 reported", not complete penetrance in a population sample. Reporting bias inflates the frequency of striking features.

<i class="fa-solid fa-triangle-exclamation"></i> **No DA5D-specific outcome data.** Every prognosis, quality-of-life, pain and surgical figure in this report comes from mixed AMC cohorts. Applying them to DA5D is inference, and AMC cohorts contain amyoplasia and syndromic cases with different severity profiles.

<i class="fa-solid fa-triangle-exclamation"></i> **Variant class parsing is imperfect.** 36 of the 102 P/LP ClinVar records could not be assigned a molecular class from the record title (mostly CNV records without c. notation), so the class distribution in Finding 2 undercounts every category by an unknown amount.

<i class="fa-solid fa-triangle-exclamation"></i> **Carrier frequencies are lower bounds.** The gnomAD calculation includes only predicted loss-of-function alleles. Pathogenic missense and deep-intronic splice alleles, which together make up 30 of 102 P/LP records, are excluded. gnomAD also underrepresents the consanguineous populations where DA5D concentrates.

<i class="fa-solid fa-triangle-exclamation"></i> **The substrate step is a mouse result.** The human ECEL1 substrate at the motor axon terminal has not been identified. Semaphorin 3A comes from mouse work ([PMID: 26951213](https://pubmed.ncbi.nlm.nih.gov/26951213/)) and is step 3 of the causal chain, flagged as inferred.

<i class="fa-solid fa-triangle-exclamation"></i> **The akinesia-to-contracture step is assumed.** Step 7 applies the general fetal akinesia deformation sequence model. No ECEL1-specific demonstration exists of periarticular connective tissue change following reduced fetal movement.

<i class="fa-solid fa-triangle-exclamation"></i> **Mouse and human severity diverge.** The conventional knockout dies neonatally of diaphragm failure, which humans do not. Whether this reflects residual function in human alleles, species differences in phrenic dependence on ECEL1, or both, is unresolved.

<i class="fa-solid fa-triangle-exclamation"></i> **No genotype-phenotype correlation.** With 102 P/LP alleles and fewer than 60 published patients, there is no basis for predicting severity from allele class, which limits prenatal counselling after an ES result.

<i class="fa-solid fa-triangle-exclamation"></i> **Ascertainment is skewed.** Published DA5D families are Middle Eastern, South Asian, East Asian and Southern European. No family of African ancestry is reported, despite gnomAD showing the highest pLoF carrier burden in African/African-American samples.

<i class="fa-solid fa-circle-question"></i> **Empty fields.** No epigenetic data, no biomarker, no transcriptomic, proteomic or metabolomic dataset, no modifier gene, no protective allele, no environmental factor, no clinical trial, no natural animal disease, no IMPC line, no non-mouse model organism, no patient iPSC line, no prevalence estimate, no sex ratio, no formal diagnostic criteria. Each is an absence verified by direct query, and each should be recorded as such in the knowledge base rather than left blank.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Build a DA5D patient registry with standardized phenotyping.** The HPO frequencies currently rest on 10 patients. Fifty patients with uniform assessment of knee position, hip status, ptosis laterality, tongue morphology and PROMIS/EQ-5D scores would convert the frequency table from case-report aggregate to real epidemiology, and would give the first DA5D-specific outcome data.

<i class="fa-solid fa-flask"></i> **Identify the human ECEL1 substrate at the motor axon terminal.** Proteomic comparison of conditioned medium or membrane fractions from wild-type versus catalytically dead ECEL1-expressing motor neurons, ideally in a human iPSC-derived motor neuron system. This would convert step 3 of the causal chain from inferred to demonstrated and would produce the first candidate biomarker.

<i class="fa-solid fa-dna"></i> **Generate CRISPR knock-in mice carrying specific human DA5D missense alleles** (R404C, R418S, G607S, C760R). A knock-in allele that survives past birth would be the first model of the human disease course, and comparing the G607S line (ophthalmoplegia-associated) with the others would test whether the cranial branch of the chain is allele-dependent.

<i class="fa-solid fa-vial"></i> **Build patient-derived iPSC motor neurons and test ER retention directly.** The hypothesis that destabilizing missense alleles cause ER retention rather than surface delivery rests on an in vitro overexpression result from 2004 ([PMID: 14992683](https://pubmed.ncbi.nlm.nih.gov/14992683/)). Surface biotinylation of endogenous ECEL1 in patient cells would test it properly, and would indicate whether proteostasis modulators could rescue a subset of missense alleles, which matters only if a prenatal delivery route ever becomes feasible.

<i class="fa-solid fa-magnifying-glass"></i> **Screen for ECEL1 variants in African-ancestry arthrogryposis cohorts.** The gnomAD pLoF burden predicts the highest carrier rate in African/African-American samples (1 in 284) against zero published families. Either the prediction is wrong, which would itself be informative about pathogenicity calls, or the disease is underascertained there.

<i class="fa-solid fa-book-open"></i> **Resolve the splice allele burden with RNA evidence.** With 17 of 102 P/LP alleles in splice or intronic positions and 141 VUS outstanding, systematic RNA analysis of candidate ECEL1 splice variants in patient fibroblasts or blood would reclassify a meaningful fraction of the VUS pile and reduce single-hit diagnostic dead ends.

<i class="fa-solid fa-pills"></i> **Gather trial-quality evidence for knee management in DA5D specifically.** Knee surgery correlates negatively with adult SF-36 physical function in mixed AMC cohorts ([PMID: 31260181](https://pubmed.ncbi.nlm.nih.gov/31260181/)), while DA5D knees are fixed in extension, a different mechanical problem from the flexion deformity most of that literature addresses. A DA5D-restricted comparison of casting, guided growth and osteotomy would answer a question the existing evidence cannot.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Distal_Arthrogryposis_Type_5D-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 60 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 60 |
| On topic | 21 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42402945` (10 mentions) - Upper Extremity Entrapment Neuropathies in Adults With Arthrogryposis Multiplex Congenita: A National Database Study.
  - shared terms: arthrogryposis
- `PMID:42552986` (6 mentions) - Pain and Health: Sex-Specific Differences From a Survey Study of Adults With Arthrogryposis Multiplex Congenita.
  - shared terms: arthrogryposis

Weighed against this report's own most characteristic terms: `da5d`, `class`, `fa-solid`, `ecel1`, `allele`, `motor`, `arthrogryposis`, `fa-circle-xmark`, `disease`, `knee`, `human`, `patient`, `muscle`, `exist`, `familie`, `neuron`, `clinical`, `variant`, `distal`, `carrier`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 79 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 20 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014028` (3 mentions) - the report calls it "MONDO"; MONDO calls it **distal arthrogryposis type 5D**
- `NCIT:C15431` (2 mentions) - the report calls it "Recurrence risk 25% per pregnancy for carrier couples"; NCIT calls it **Hematopoietic Cell Transplantation**
- `GO:0007218` (2 mentions) - the report calls it "Molecular pathways:** neuropeptide processing"; GO calls it **neuropeptide signaling pathway**
- `DOID:0111594` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **distal arthrogryposis type 5D**
- `NCBITaxon:10090` (3 mentions) - the report calls it "Mammalian transgenic rescue", "Mammalian transgenic"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Mammalian transgenic rescue", "Mammalian transgenic"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`, `VGNC`, `CGNC`.