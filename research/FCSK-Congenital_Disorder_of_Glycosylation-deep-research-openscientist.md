---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T12:23:40.424248'
end_time: '2026-12-04T13:21:01.718043'
duration_seconds: 3441.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FCSK-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0020777
  category: Mendelian
  causal_genes: FCSK
  omim_id: OMIM:618324
  synonyms: FCSK-CDG; FUK-CDG; CDGF2; fucokinase deficiency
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
provider_job_id: efc99792-189f-4f0d-8425-91fb111decfb
provider_job_url: https://www.openscientist.io/job/efc99792-189f-4f0d-8425-91fb111decfb
run_metadata:
  job_id: efc99792-189f-4f0d-8425-91fb111decfb
citation_count: 7
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 9
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 88
  verified: 82
  not_found: 0
  obsolete: 1
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 40
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: NCIT:C15387
    reported_labels:
    - Occupational therapy
    ontology_label: Shave Biopsy
  - term_id: NCIT:C15451
    reported_labels:
    - Speech therapy
    ontology_label: Prior Anthracycline Therapy
  - term_id: NCIT:C15310
    reported_labels:
    - Low vision services / visual rehabilitation
    ontology_label: Paracentesis
  - term_id: NCIT:C15338
    reported_labels:
    - Genetic counseling
    ontology_label: Thrombolytic Therapy
  labels_variant: 4
  obsolete_terms:
  - term_id: GO:0036065
    ontology_label: obsolete fucosylation
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  - RHEA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 27
artifact_sources:
  openscientist_artifacts_zip: 27
artifacts:
- filename: final_report.html
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_12.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_12.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_12.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_12.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_2.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FCSK-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0020777 (if available)
- **Causal gene(s):** FCSK
- **OMIM:** OMIM:618324
- **Synonyms:** FCSK-CDG; FUK-CDG; CDGF2; fucokinase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FCSK-Congenital Disorder of Glycosylation** covering all of the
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

# FCSK-congenital disorder of glycosylation (MONDO:0020777, OMIM 618324)

## Summary

FCSK-CDG is an autosomal recessive congenital disorder of glycosylation caused by biallelic loss-of-function variants in **FCSK** (HGNC:29500, previous symbol *FUK*, NCBI Gene 197258, Ensembl ENSG00000157353, UniProt Q8N0W3), the gene encoding **L-fucokinase** (EC 2.7.1.52). FCSK performs the committed step of the **GDP-fucose salvage pathway**: it phosphorylates cytosolic free L-fucose to beta-L-fucose-1-phosphate, which FPGT then converts to GDP-fucose. Loss of FCSK does not abolish fucosylation, because the independent de novo pathway (GMDS then GFUS/TSTA3) continues to make GDP-fucose from GDP-mannose. What is lost is the salvage contribution. The clinical consequence is a severe infantile neurological disorder: global developmental delay, severe intellectual disability, central hypotonia, epilepsy including infantile spasms, visual loss of mixed cortical and retinal type, feeding failure and recurrent infections. Serum transferrin screening is normal, so the disease is invisible to standard CDG testing and is found only by exome or genome sequencing.

Only **6 patients have been published worldwide** across 5 primary reports ([PMID: 30503518](https://pubmed.ncbi.nlm.nih.gov/30503518/) n=2, [PMID: 34802815](https://pubmed.ncbi.nlm.nih.gov/34802815/), [PMID: 35718084](https://pubmed.ncbi.nlm.nih.gov/35718084/), [PMID: 36426412](https://pubmed.ncbi.nlm.nih.gov/36426412/), [PMID: 38735264](https://pubmed.ncbi.nlm.nih.gov/38735264/)). That count is the central puzzle of the disease. Population genetics predicts a biallelic-null birth prevalence near **1 in 425,000**, which across a world population should produce roughly 19,000 affected individuals, and gnomAD v4 already contains **3 homozygotes for high-confidence predicted loss-of-function alleles**. Three independent tests performed for this report converge on one explanation. Nonsense-mediated decay escape does not account for the homozygotes: classified by premature termination codon position rather than variant position, 2 of the 3 homozygote-carrying alleles trigger decay, and discarding every escaping allele moves the predicted prevalence by only 12%, from 1 in 424,973 to 1 in 475,258. Loss-of-function burden spans 13.8-fold across genetic ancestry groups (chi2 = 1014.4, df = 8, p = 1.15e-213), with two founder alleles, c.1341+1G>C at 1 in 92 carrier frequency in East Asian genomes and c.2005C>T p.Arg669Ter at 1 in 234 in Ashkenazi Jewish genomes, and not one published patient from either population. A calibrated depletion test measures penetrance directly: gnomAD excludes severe pediatric disease, so a fully penetrant infantile encephalopathy gene loses its biallelic nulls from the database. HEXA expects 2.87 homozygotes and has 0, while FCSK expects 0.37 and has 3 (observed/expected 8.12, Poisson 95% CI 1.67 to 23.72), against a substructure calibration of 1.09 to 1.10 in the loss-of-function tolerant genes ACTN3 and CHIT1. The reconciliation is that **FCSK-CDG has incomplete penetrance and wide expressivity**: a substantial fraction of biallelic-null individuals are mildly affected or clinically unremarkable (patient 5, [PMID: 36426412](https://pubmed.ncbi.nlm.nih.gov/36426412/), had normal development, normal brain MRI, normal vision and became seizure-free off medication), and the severe tail is what gets sequenced and published.

The mechanistic answer to "how does a salvage enzyme defect produce a brain disease" is substrate selectivity, not tissue selectivity. FCSK is expressed in every human tissue at similar levels, bulk cell-surface fucosylation is preserved in two independent knockout systems, but specific O-fucosylated and N-glycan species fall: *NOTCH3* transcript drops to 0.26-fold in FCSK-knockout glioblastoma ([PMID: 38722107](https://pubmed.ncbi.nlm.nih.gov/38722107/)), and L1CAM(Asn294) and FBN1(Asn1092) fucosylated glycopeptides are among the most depleted in patient fibroblasts ([PMID: 38735264](https://pubmed.ncbi.nlm.nih.gov/38735264/)). The therapeutic consequence follows from pathway topology: **L-fucose cannot work, because L-fucose must pass through FCSK to be used**. D-mannose, which feeds the intact de novo route, is the rational monosaccharide, and the single published treated patient improved on it.

---

## Findings

### <i class="fa-solid fa-dna"></i> 1. FCSK is completely unconstrained for heterozygous loss of function

gnomAD v4 gives FCSK **LOEUF 1.166**, pLI 2.25e-42, o/e LoF 1.004 (90% CI 0.867 to 1.166), with 123 observed pLoF variants against 122.55 expected. Missense constraint is equally flat (Z = 0.945, o/e 0.942, 1,366 observed / 1,450.4 expected). Heterozygous FCSK loss carries no measurable fitness cost, which is what an autosomal recessive disease gene looks like and what makes carrier status harmless.

Placed against other fucosylation and CDG genes, FCSK sits at the tolerant end with PMM2 (LOEUF 1.399), the commonest CDG gene, while genes whose biology includes dominant or developmental dosage effects cluster at 0.55 to 0.62: FUT8 0.555, POFUT1 0.573, GMDS 0.583, SLC35C1 0.623, POFUT2 0.740. FUCA1 (1.154), FPGT (1.162) and GFUS (1.308) are tolerant like FCSK. The whole salvage arm of the pathway, FCSK plus FPGT, is dispensable in the heterozygous state.

{{figure:plot_1.png|caption=gnomAD v4 loss-of-function constraint for FCSK against other fucosylation-pathway and CDG genes. FCSK (LOEUF 1.166) sits with PMM2 at the unconstrained end, while FUT8, POFUT1, GMDS and SLC35C1 fall between 0.55 and 0.62.}}

### <i class="fa-solid fa-chart-column"></i> 2. Predicted prevalence exceeds the published case count by four orders of magnitude

Cumulative LOFTEE high-confidence pLoF allele frequency in gnomAD v4 is **q = 1.548e-3**. Under Hardy-Weinberg this gives a carrier frequency 2q(1-q) of **1 in 323** and a biallelic-null birth prevalence q² of **1 in 417,134**. Against a world population of roughly 8 billion that is about 19,000 living biallelic-null individuals. Six have been published. gnomAD v4 itself, a reference database built to exclude severe pediatric disease, holds **3 pLoF homozygotes**.

The ratio of observed to expected is 3.6e-4. No amount of diagnostic difficulty alone accounts for a gap that size, which is what motivated the three tests reported as findings 9, 10 and 11.

{{figure:plot_2.png|caption=LOFTEE-filtered pLoF burden in FCSK: cumulative allele frequency, derived carrier frequency, predicted biallelic-null birth prevalence and the three homozygotes actually present in gnomAD v4, set against the 6 published patients.}}

### <i class="fa-solid fa-circle-check"></i> 3. Truncating alleles cause the disease, so the mechanism is loss of function

The first two FCSK-CDG reports contained only missense alleles, which invites a hypomorphic-missense model in which specific substitutions poison a function that complete absence would not. Two later genotypes refute it. Patient 3 is homozygous for the 19-nucleotide deletion c.993_1011del p.Glu335Hisfs*55 ([PMID: 34802815](https://pubmed.ncbi.nlm.nih.gov/34802815/)), and patient 6 carries c.1717_1718delCTinsG p.Leu573Glyfs*89 in trans with an in-frame indel ([PMID: 38735264](https://pubmed.ncbi.nlm.nih.gov/38735264/)). Biallelic truncating genotypes produce the phenotype, so the published missense alleles are reduction-of-function alleles on the same spectrum.

ClinVar holds 760 FCSK records: 317 VUS, 134 likely benign, 8 conflicting, 7 likely pathogenic, 5 benign, 4 pathogenic, 1 pathogenic/likely pathogenic. **Not one of the 9 published disease alleles is classified pathogenic or likely pathogenic**, and 3 have never been submitted. That follows from the "Limited" ClinGen gene-disease validity call and the small patient count, and it is the single biggest practical obstacle to diagnosis: a correctly sequenced patient still receives a non-diagnostic report.

### <i class="fa-solid fa-heart-pulse"></i> 4. The phenotype is CNS-dominant and spares liver, heart, skeleton and face

Across all 6 published patients, seizures occur in 4/4 of those with seizure data, ocular involvement in 4/4, feeding difficulty in 4/4, diarrhoea in 2/2, immunodeficiency in 2/2, global developmental delay or intellectual disability in 5/6, hypotonia in 4/5, growth failure in 4/5, speech impairment in 4/5 and abnormal brain MRI in 2/3 with imaging reported. Hepatopathy, cardiac involvement and dysmorphism are **0/6**, which separates FCSK-CDG from most N-glycosylation CDGs and is diagnostically useful.

{{figure:plot_3.png|caption=Phenotype frequency matrix across all six published FCSK-CDG patients with matching HPO terms. The CNS block is near-uniform; hepatic, cardiac and dysmorphic features are absent in every patient.}}

### <i class="fa-solid fa-microscope"></i> 5. FCSK has a two-domain architecture that mirrors bacterial FKP, and every patient missense position sits in folded core

InterPro assigns a **GDP-fucose pyrophosphorylase-like domain (PF07959, IPR012887) at residues 83 to 495** and a **GHMP kinase module** split into an N-terminal lobe (PF00288, IPR006204) at 817 to 889 with an ATP-binding site at 834 to 845, and a C-terminal lobe (IPR036554) at 923 to 1070. Residues 496 to 704 form an unassigned linker. The AlphaFold model of Q8N0W3 has a mean per-residue pLDDT of **92.1**, and all six published missense positions have pLDDT above 85, so none is in a disordered region. Leu127, Asp132 and Ser223 fall in the pyrophosphorylase-like domain, Arg683 in the linker, Lys994 and Val1005 in the GHMP C-terminal lobe.

The architecture matches bacterial FKP, which fuses the kinase and the GDP-fucose pyrophosphorylase in one polypeptide. In humans the pyrophosphorylase step is attributed to the separate enzyme FPGT. Whether the human N-terminal domain retains catalytic activity or is a vestigial fold has not been tested, and the answer changes how Leu127Met, Asp132His and Ser223Pro should be interpreted.

{{figure:plot_4.png|caption=FCSK domain architecture with the positions of all nine published patient alleles and the AlphaFold per-residue confidence trace. Missense positions cluster in the pyrophosphorylase-like domain and the GHMP kinase C-terminal lobe, all at pLDDT above 85.}}

### <i class="fa-solid fa-pills"></i> 6. D-mannose outperforms L-fucose in patient cells and in the only treated patient

Starosta et al. ([PMID: 38735264](https://pubmed.ncbi.nlm.nih.gov/38735264/)) tested both monosaccharides in patient 6's fibroblasts. **D-mannose raised 67 of the 170 depleted fucosylated glycopeptides, L-fucose raised 50, and the combination raised only 37.** LAMP1 correction was greatest with D-mannose. The patient received **D-mannose 170 mg/kg five times daily, 850 mg/kg/day total**, by gastrostomy from 19 months. Chronic diarrhoea resolved within the first month, oral intake returned, the gastrostomy was removed by about 2 years, and by 31 months he was walking, running and using 10 to 15 words.

The result follows from pathway topology and is developed in the mechanistic model below. The inferiority of the combination is consistent with GDP-fucose and fucose analogues inhibiting GMDS, the first de novo enzyme.

### <i class="fa-solid fa-flask"></i> 7. Zebrafish is the only characterised animal model; the mouse allele exists with no phenotype data

A *fcsk* knockout zebrafish line reproduces the human phenotype at the level of brain development and behaviour: delayed epiboly at gastrulation, elevated apoptosis at the midbrain-hindbrain boundary, adult brain atrophy, locomotor deficits, increased seizure susceptibility on pentylenetetrazole challenge, anxiety-like behaviour, impaired memory, reduced total protein fucosylation and decreased *pofut2* ([PMID: 40049660](https://pubmed.ncbi.nlm.nih.gov/40049660/)). The phenotype is rescued by **GDP-L-fucose supplementation and by human *FCSK* expression**, which establishes it as on-target and shows that restoring the downstream metabolite is sufficient.

An IMPC *Fcsk* allele exists but the phenotype query returns numFound = 0. No mouse phenotype data have been released and no published mouse model exists.

### <i class="fa-solid fa-circle-xmark"></i> 8. Brain-enriched expression does not explain the brain-dominant phenotype

GTEx v8 median TPM for FCSK (indexed under the previous symbol FUK) across 54 tissues ranges from 3.56 (heart left ventricle) to 26.86 (cerebellum), median **11.36**, a 7.5-fold span with no tissue near zero. The 15 neural tissues (13 brain regions plus tibial nerve and pituitary) have a median of **6.76 TPM** against **11.83** for the 39 non-neural tissues, Mann-Whitney U = 213, **p = 0.127**, rank-biserial r = -0.27. Neural tissue is marginally lower, not higher. The Human Protein Atlas independently classifies FCSK as "low tissue specificity" with vesicular subcellular localisation.

This refutes the simplest explanation for CNS dominance and forces the alternative: the tissue selectivity comes from which glycoproteins depend on salvage-derived GDP-fucose. L1CAM and the Notch receptors are the strongest candidates, and both have independent neurodevelopmental loss-of-function phenotypes.

{{figure:plot_6.png|caption=GTEx v8 tissue expression of FCSK and the fucosylation pathway genes. FCSK is expressed in all 54 tissues between 3.56 and 26.86 TPM, with neural tissues slightly below non-neural (6.76 vs 11.83 median, p = 0.127).}}

### <i class="fa-solid fa-circle-xmark"></i> 9. NMD escape does not explain the gnomAD homozygotes

The leading alternative to reduced penetrance was that LOFTEE high-confidence pLoF alleles near the 3' end escape nonsense-mediated decay and retain function, so the predicted prevalence is inflated by alleles that are not true nulls. All 406 HC pLoF alleles were classified by **premature termination codon position**, not by variant position, which is the distinction that makes the 50-nucleotide rule meaningful for frameshifts. The last exon-exon junction of ENST00000288078 sits at CDS 3153, putting the escape boundary at CDS 3103, codon 1034 of 1084. Only **14 of 406 alleles (3.4%)** fall beyond it.

Of the three homozygote-carrying alleles, **two trigger decay**: c.1341+1G>C (splice donor, 41% through the ORF) and c.2005C>T p.Arg669Ter (PTC at codon 669, 62% through the ORF). Only c.3007_3008del p.Leu1003AspfsTer59 escapes. Fisher exact gives OR = 15.0, p = 0.100, suggestive at n = 3 but not significant. Discarding every escaping allele moves q from 1.534e-3 to 1.451e-3 and the predicted prevalence from 1 in 424,973 to 1 in 475,258, a **12% shift** that leaves about 16,800 expected individuals worldwide against 6 published.

The p.Arg669Ter homozygote is the sharpest single observation in this report. That allele removes the entire GHMP kinase module, residues 817 to 1070, including the ATP-binding site at 834 to 845, which is the catalytic activity that defines the protein. The individual appears in a database assembled to exclude severe pediatric disease.

{{figure:plot_7.png|caption=Testing whether NMD escape explains the three gnomAD FCSK pLoF homozygotes. Removing every escaping allele shifts predicted prevalence by 12 percent and leaves the prevalence gap intact.}}

{{figure:plot_8.png|caption=NMD-escape classification of all 406 high-confidence pLoF alleles by premature termination codon position against the CDS 3103 boundary. Fourteen alleles escape; two of the three homozygote-carrying alleles sit well inside the decay-triggering zone.}}

### <i class="fa-solid fa-dna"></i> 10. Two founder alleles exist, and no patient has been published from any of the three highest-burden ancestries

Cumulative LOFTEE HC pLoF burden by genetic ancestry group (median AN >= 5,000) spans **13.8-fold**, chi2 = 1014.4, df = 8, **p = 1.15e-213**.

| Ancestry group | pLoF AF (q) | Carrier frequency | Predicted biallelic-null |
|---|---|---|---|
| East Asian | 5.441e-3 | **1 in 92** | 1 in 33,781 |
| African / African American | 5.025e-3 | **1 in 100** | 1 in 39,599 |
| Admixed American | 3.533e-3 | 1 in 142 | 1 in 80,125 |
| Middle Eastern | 2.427e-3 | 1 in 207 | 1 in 169,744 |
| Ashkenazi Jewish | 2.143e-3 | 1 in 234 | 1 in 217,822 |
| Remaining | 1.540e-3 | 1 in 325 | 1 in 421,745 |
| South Asian | 1.264e-3 | 1 in 396 | 1 in 626,247 |
| Non-Finnish European | 1.187e-3 | 1 in 422 | 1 in 709,694 |
| Finnish | 3.931e-4 | 1 in 1,272 | 1 in 6,469,998 |

Two alleles behave as founder alleles. **c.1341+1G>C** reaches AF 3.95e-3 in East Asian genomes and supplies **70%** of the entire East Asian pLoF burden, enough alone to predict 1 in 64,100 East Asian homozygotes; gnomAD holds 1 homozygote for it. **c.2005C>T p.Arg669Ter** reaches AF 1.95e-3 in Ashkenazi Jewish genomes and supplies **88%** of the Ashkenazi burden, with 1 homozygote in gnomAD, and is also the second commonest pLoF allele in African genomes (AF 6.97e-4). Population-leading alleles elsewhere are c.2974C>T p.Gln992Ter (African, AF 1.13e-3), c.3092_3095dup p.Leu1033SerfsTer31 (Admixed American, AF 6.26e-4) and c.1407-1G>C, which leads in both Non-Finnish European and Middle Eastern groups.

**Published patients from East Asian, African and Ashkenazi Jewish backgrounds: zero.** East Asia has large sequenced populations and active rare-disease exome programmes, and Ashkenazi Jewish populations have unusually dense carrier screening and founder-disease ascertainment. If biallelic FCSK nulls caused severe infantile encephalopathy at appreciable penetrance, patients from these groups would dominate the literature. The published ancestries (Qatari, Iranian, Saudi, Somalian, Hispanic) track consanguinity and referral pattern, not where the alleles are commonest. Caveats: exome capture across 16q22.1 varies with cohort composition, and both founder homozygotes are single observations.

{{figure:plot_9.png|caption=Ancestry-stratified cumulative FCSK pLoF burden in gnomAD v4, spanning 13.8-fold from East Asian (1 in 92 carriers) to Finnish (1 in 1,272), chi2 = 1014.4, df = 8, p = 1.15e-213.}}

{{figure:plot_10.png|caption=Which alleles drive the ancestry differences. One splice-donor allele, c.1341+1G>C, supplies 70 percent of the East Asian burden, and p.Arg669Ter supplies 88 percent of the Ashkenazi Jewish burden.}}

### <i class="fa-solid fa-scale-balanced"></i> 11. A calibrated depletion test refutes full penetrance

gnomAD v4 excludes individuals with severe pediatric disease, so a fully penetrant infantile encephalopathy gene should hold **fewer** pLoF homozygotes than Hardy-Weinberg predicts. One identical estimator was applied to 11 genes: for each LOFTEE HC pLoF allele, the ancestry-specific frequency p<sub>jg</sub> was taken in the 9 groups with median AN >= 5,000, and the expected homozygote count computed as Σ<sub>g</sub> (AN<sub>g</sub>/2) × Σ<sub>j</sub> p<sub>jg</sub>².

| Gene | Class | HC pLoF alleles | Expected hom | Observed hom | O/E (95% CI) |
|---|---|---|---|---|---|
| **FCSK** | test | 406 | 0.37 | **3** | **8.12 (1.67 to 23.72)** |
| HEXA | severe AR (Tay-Sachs) | 138 | 2.87 | 0 | 0.00 (0 to 1.29) |
| IDUA | severe AR (Hurler) | 298 | 1.63 | 1 | 0.61 (0.02 to 3.41) |
| ACTN3 | LoF tolerant | 293 | 147,571 | 161,390 | 1.094 (1.09 to 1.10) |
| CHIT1 | LoF tolerant | 136 | 40,044 | 44,160 | 1.103 (1.09 to 1.11) |

GALT, ASL, CTNS, PMM2 and SLC35C1 all show 0 observed homozygotes, but their expectations run from 0.0006 to 0.026, so they carry no information and their O/E of 0 is not evidence. FUT2 returned only 1 HC pLoF allele and is uninformative. ACTN3 and CHIT1 calibrate the homozygote excess produced by population substructure and consanguinity at about **1.1-fold**; applying that calibration gives FCSK an expectation of 0.41 and an observed/calibrated ratio of 7.4. The one-sided Poisson probability of 3 or more homozygotes given 0.37 expected is **0.0062**, and the depletion p is 0.999.

Reading this correctly matters. The excess itself is best explained by consanguinity and substructure acting on rare founder alleles, not by biological enrichment. What the test establishes is the **absence of depletion**: solving 0.37 × (1 − penetrance) against the Poisson lower limit of 1.635 implied by 3 observations has no solution, so no appreciable penetrance for a gnomAD-excludable phenotype can be fitted. The power limitation is real and stated once: an expectation of 0.37 is 7.8-fold below HEXA's, so a modest depletion would have been missed. What survives is that FCSK does not behave like HEXA, GALT, PMM2 or CTNS in the one database built to exclude severely affected children.

{{figure:plot_11.png|caption=Expected homozygote counts under Hardy-Weinberg per ancestry group against observed counts in gnomAD v4 for FCSK. All three observed homozygotes sit in groups where the expectation is far below one.}}

{{figure:plot_12.png|caption=Calibrated depletion test across severe autosomal recessive and LoF-tolerant control genes. HEXA loses its biallelic nulls (2.87 expected, 0 observed) while FCSK keeps all three (0.37 expected, 3 observed), against a substructure calibration of 1.09 to 1.10 in ACTN3 and CHIT1.}}

---

## Mechanistic model

### <i class="fa-solid fa-arrow-right"></i> The causal chain

Each step names the causal verb. Steps marked **[inferred]** are not directly measured in FCSK-CDG patients.

```dot
digraph fcsk_causal_chain {
  rankdir=TB;
  node [shape=box, style="rounded,filled", fillcolor="#f4f4f4", fontname="Helvetica", fontsize=10];
  edge [fontname="Helvetica", fontsize=9];

  v   [label="Biallelic LoF\nvariants in FCSK", fillcolor="#ffe0e0"];
  enz [label="Fucokinase protein\nand activity reduced"];
  f1p [label="L-fucose-1-phosphate\nnot formed"];
  sal [label="Salvage input to\nGDP-fucose pool lost"];
  den [label="De novo GMDS/GFUS\nflux continues", fillcolor="#e0f0ff"];
  pool[label="GDP-fucose pool\npartially reduced"];
  bulk[label="Bulk surface\nfucosylation preserved", fillcolor="#e8f8e8"];
  na  [label="Branch A: N-glycan\ncore fucose lost\nL1CAM, FBN1, LAMP1"];
  nb  [label="Branch B: O-fucose on\nEGF/TSR repeats lost\nNOTCH3 0.26-fold"];
  nc  [label="Branch C: gut and\nimmune glycoproteins"];
  neu [label="Neuronal migration,\naxon guidance,\nmyelination disrupted", style="rounded,filled,dashed"];
  mri [label="Structural CNS damage\ncallosum, white matter,\ncerebellum"];
  cli [label="GDD, severe ID,\nhypotonia, epilepsy,\nvisual loss", fillcolor="#ffe0e0"];
  gi  [label="Diarrhoea, feeding\nfailure, recurrent\ninfection"];
  dm  [label="D-mannose refills\npool below the block", fillcolor="#fff6d0"];

  v -> enz [label="reduces"];
  enz -> f1p [label="blocks"];
  f1p -> sal [label="starves FPGT"];
  sal -> pool [label="lowers"];
  den -> pool [label="partially\ncompensates"];
  pool -> bulk [label="sufficient for"];
  pool -> na [label="insufficient for"];
  pool -> nb [label="insufficient for"];
  pool -> nc [label="insufficient for", style=dashed];
  na -> neu [style=dashed];
  nb -> neu [style=dashed];
  neu -> mri [label="produces"];
  mri -> cli [label="produces"];
  nc -> gi [label="produces", style=dashed];
  dm -> pool [label="raises", style=dashed];
}
```

1. **Biallelic loss-of-function variants in FCSK** reduce the amount or catalytic competence of L-fucokinase. *Measured:* 80% reduction of FCSK protein in patient 1 fibroblasts and 60% in lymphoblasts by immunoblot ([PMID: 30503518](https://pubmed.ncbi.nlm.nih.gov/30503518/)); about 40% reduction of FCSK mRNA in patient 5 ([PMID: 36426412](https://pubmed.ncbi.nlm.nih.gov/36426412/)).
2. **Reduced fucokinase activity blocks phosphorylation of free cytosolic L-fucose to beta-L-fucose-1-phosphate.** *Measured:* near-absent fucokinase activity in patient 1 cytosolic extract by QAE-purified radiolabel assay; 60% reduction of both GDP-[3H]fucose and [3H]fucose-1-phosphate in the water-soluble fraction.
3. **The block collapses the salvage contribution to the cytosolic GDP-fucose pool.** FPGT has no substrate. *Measured:* 70% reduction of [3H]fucose incorporation into cell-associated protein in patient fibroblasts; complete loss in CRISPR FUK-knockout HAP1 cells (0.20 to 0.27 CPM/ug against 81.20 in vector control), which also proves no other kinase substitutes for FCSK.
4. **De novo synthesis from GDP-mannose via GMDS and GFUS continues and partially compensates.** This branch point is what makes FCSK-CDG mild compared with a total fucosylation block. *Inferred from pathway topology, supported by step 6.*
5. **Free L-fucose accumulates upstream of the block.** *[Inferred.]* No urinary or plasma free fucose measurement has been published in any patient, so whether the accumulation contributes toxicity or sits inert is unknown.
6. **The residual GDP-fucose pool is sufficient for bulk cell-surface fucosylation but not for every acceptor.** *Measured twice independently:* no detectable change in fucose-dependent lectin binding in patient fibroblasts or FUK-knockout HAP1 cells, and in CRISPR FCSK-knockout U-87 MG cells AAL mean fluorescence 407.6 +/- 55.7 against 463.6 +/- 85.5 unedited and UEA-I 23.9 +/- 3.5 against 26.9 +/- 1.5, both non-significant ([PMID: 38722107](https://pubmed.ncbi.nlm.nih.gov/38722107/)). Patient fibroblasts do show a measurable AAL drop (p = 0.0074), so the deficit is detectable but partial.
7. **Branch A: specific N-glycans on secreted and adhesion glycoproteins lose core fucose.** *Measured:* glycoproteomics of patient fibroblasts found 290 glycopeptides reduced at log2FC <= -1, of which **170 were fucosylated**; the most depleted were FBN1(Asn1092) and **L1CAM(Asn294)** fucosylated biantennary glycans, and LAMP1 protein was reduced on western blot.
8. **Branch B: O-fucosylation of EGF-like and TSR repeats falls, reducing Notch output.** *Measured:* *NOTCH3* mRNA at 0.26 +/- 0.02 fold change, p < 0.0001, in FCSK-knockout U-87 MG; *pofut2* decreased in fcsk-knockout zebrafish.
9. **Loss of fucosylation on L1CAM, Notch receptors and other neural adhesion and signalling glycoproteins disrupts neuronal migration, axon guidance, myelination and neural progenitor maintenance.** *[Inferred for humans, supported in zebrafish.]* L1CAM loss of function independently causes a neurodevelopmental syndrome with corpus callosum agenesis and spasticity, which matches the FCSK-CDG MRI pattern closely.
10. **The developing CNS sustains structural damage.** *Measured:* dysmorphic or agenetic corpus callosum, delayed deep white matter myelination, cerebellar atrophy, severe periventricular leukomalacia with cystic encephalomalacia, small pons and cerebellum, across patients 1 to 4. In zebrafish, elevated apoptosis at the midbrain-hindbrain boundary and adult brain atrophy.
11. **Structural CNS damage produces the clinical phenotype:** global developmental delay, severe intellectual disability, central hypotonia with appendicular spasticity, epilepsy including infantile spasms with hypsarrhythmia, cortical visual impairment and optic atrophy, secondary joint contractures from immobility.
12. **Branch C: reduced fucosylation of gut and immune glycoproteins produces the non-neural features**, chronic diarrhoea, feeding intolerance and recurrent respiratory infection. *[Inferred.]* Selectin-ligand sialyl-Lewis X deficiency, the mechanism of LAD II in SLC35C1-CDG, has **never been tested in an FCSK-CDG patient**, so the immune mechanism is assumed by analogy.
13. **Branch D (therapeutic): supplying D-mannose** raises GDP-mannose, drives GMDS and GFUS, and refills GDP-fucose **below the FCSK block**. *Measured:* D-mannose raised 67 of the 170 depleted fucosylated glycopeptides against 50 for L-fucose and 37 for the combination.

{{figure:plot_5.png|caption=Causal chain from the FCSK lesion through GDP-fucose depletion and the fucosyltransferase branches to clinical phenotypes, with the pathway rationale for D-mannose over L-fucose.}}

### <i class="fa-solid fa-lightbulb"></i> Why L-fucose cannot work and D-mannose can

This is the clearest mechanistic statement the disease permits, and it follows from topology alone.

```dot
digraph fucose_pathway {
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#f4f4f4", fontname="Helvetica", fontsize=10];
  edge [fontname="Helvetica", fontsize=9];

  dman [label="oral\nD-mannose", shape=note, fillcolor="#fff6d0"];
  lfuc [label="oral\nL-fucose", shape=note, fillcolor="#ffe0e0"];
  gm   [label="GDP-mannose"];
  kdm  [label="GDP-4-keto-\n6-deoxymannose"];
  fuc  [label="free L-fucose\n(diet, FUCA1)"];
  f1p  [label="L-fucose-\n1-phosphate"];
  gdpf [label="GDP-fucose\n(cytosol)"];
  gol  [label="GDP-fucose\n(Golgi lumen)"];
  fut  [label="FUT1-11\nN-glycan, Lewis"];
  fut8 [label="FUT8\ncore alpha-1,6"];
  po1  [label="POFUT1\nEGF repeats\nNOTCH1-4"];
  po2  [label="POFUT2\nTSR repeats\nADAMTS"];

  dman -> gm   [style=dashed, label="feeds"];
  lfuc -> fuc  [style=dashed, label="feeds"];
  gm   -> kdm  [label="GMDS"];
  kdm  -> gdpf [label="GFUS"];
  fuc  -> f1p  [label="FCSK\nBLOCKED", color=red, fontcolor=red, style=bold];
  f1p  -> gdpf [label="FPGT"];
  gdpf -> gol  [label="SLC35C1"];
  gol  -> fut;
  gol  -> fut8;
  gol  -> po1;
  gol  -> po2;
}
```

Oral L-fucose enters at the top of the salvage arm. To be used it must be phosphorylated by FCSK. In FCSK deficiency that step is the lesion, so **L-fucose cannot bypass its own block**. L-fucose works in SLC35C1-CDG (LAD II) because there the salvage arm is intact and the lesion sits further downstream at the Golgi transporter. D-mannose enters above GMDS and feeds the de novo arm, which is intact. The fibroblast data match the prediction, and the combination was worse than either alone, consistent with GDP-fucose and fucose analogues inhibiting GMDS.

### <i class="fa-solid fa-circle-question"></i> What the model does not explain

The phenotype is CNS-dominant, FCSK expression is not (finding 8). Tissue selectivity has to come from acceptor dependence, which is testable and untested. The second gap is penetrance: three independent analyses establish that penetrance is incomplete, and none of them quantifies it. The bound is one-sided, observed/expected = 3.6e-4 for the severe phenotype, with no lower limit on how often a biallelic null is clinically silent.

---

## Disease characteristics

### 1. Disease information

| Field | Value |
|---|---|
| Preferred name | FCSK-congenital disorder of glycosylation |
| OMIM name | Congenital disorder of glycosylation with defective fucosylation 2 |
| MONDO | **MONDO:0020777** (parent MONDO:0060720) |
| OMIM disease | **618324** (phenotypic series PS618005) |
| OMIM gene | 608675 |
| Causal gene | **FCSK**, HGNC:29500, 16q22.1 |
| UMLS CUI | C5193028 |
| MedGen UID | 1676187 |
| GTR | GTRT000041416 |
| GARD | 0025247 (identifier exists in the GARD back end, no public page) |
| Orphanet | **no ORPHA code exists** (verified against the complete en_product1.xml, 11,645 disorders, 0 hits) |
| ICD-10 | no specific code; falls under **E77.8**, other disorders of glycoprotein metabolism |
| ICD-11 | no specific entity; falls under **5C54**, best subcode 5C54.2 |
| MeSH | no record; parent **D018981**, congenital disorders of glycosylation |
| DOID | no record; parent **DOID:5212** |
| Category | Mendelian, autosomal recessive, ultra-rare |

Synonyms: FCSK-CDG, FUK-CDG, **CDGF2**, congenital disorder of glycosylation with defective fucosylation 2, fucokinase deficiency. Gene and protein synonyms: FUK (previous HGNC symbol, changed 2019-02-13), fucokinase, L-fucose kinase, FLJ39408, EC 2.7.1.52.

The absence of Orphanet, MeSH, DOID and ICD-specific codes is a documented absence, checked against each full downloaded source. Orphanet codes only one fucosylation CDG, SLC35C1-CDG as ORPHA:99843 (LAD II), and has no entries for FCSK-CDG, FUT8-CDG, GFUS-CDG or POFUT1-CDG.

### 2. Etiology

The cause is **biallelic pathogenic variation in FCSK**. No environmental, infectious or acquired route to fucokinase deficiency has been described.

**Risk factors.** Parental consanguinity is the dominant risk factor. Of the 6 published patients, consanguinity is documented in 3 (Qatari, Iranian, Saudi), absent in 2 (Hispanic, Somalian) and unstated in 1. Being born into a population with high rates of cousin marriage raises risk by the standard recessive multiplier. Finding 10 adds a second axis: East Asian and African ancestry carry 4.3-fold and 4.0-fold the global carrier rate.

**Protective factors.** None identified. No modifier allele, dietary factor or comorbidity has been shown to soften the phenotype.

**Gene-environment interaction.** One interaction follows from pathway structure and is not yet demonstrated in patients: **dietary and salvage-derived free L-fucose becomes metabolically inaccessible**. In a healthy individual, fucose released by lysosomal FUCA1 during glycoprotein turnover, and fucose absorbed from food including human milk oligosaccharides, re-enters the GDP-fucose pool through FCSK. In FCSK deficiency that input is cut off and the organism depends entirely on de novo synthesis. The prediction is that conditions stressing de novo flux (mannose limitation, GMDS or GFUS haploinsufficiency, GDP-fucose feedback inhibition of GMDS) would be less well tolerated. The feedback link is documented: Starosta et al. invoke it to explain why combined L-fucose plus D-mannose performed worse than either alone, citing that "both GDP-fucose itself and synthetic fucose analogs have been shown to be inhibitors of GDP-mannose 4,6-dehydratase". This step is **inferred**, not measured in patients. A second, speculative interaction concerns infancy: breast milk is rich in fucosylated oligosaccharides whose fucose would normally be salvaged, and whether feeding mode modulates severity has never been tested.

### 3. Phenotypes

#### 3.1 Official HPO annotation set

All 25 rows annotated to OMIM:618324 in phenotype.hpoa derive from [PMID: 30503518](https://pubmed.ncbi.nlm.nih.gov/30503518/) (evidence code PCS, n=2). The official set reflects only the two index patients, not the full cohort of 6.

| HPO ID | Label | Frequency in HPO (n=2) |
|---|---|---|
| HP:0001263 | Global developmental delay | 2/2 |
| HP:0010864 | Severe intellectual disability | 2/2 |
| HP:0001250 | Seizure | 2/2 |
| HP:0002540 | Inability to walk | 2/2 |
| HP:0001252 | Hypotonia | 2/2 |
| HP:0034392 | Joint contracture | 2/2 |
| HP:0011968 | Feeding difficulties | 2/2 |
| HP:0000505 | Visual impairment | 2/2 |
| HP:0000486 | Strabismus | 1/2 |
| HP:0000639 | Nystagmus | 1/2 |
| HP:0000648 | Optic atrophy | 1/2 |
| HP:0100704 | Cerebral visual impairment | 1/2 |
| HP:0001272 | Cerebellar atrophy | 1/2 |
| HP:0001274 | Agenesis of corpus callosum | 1/2 |
| HP:0002188 | Delayed CNS myelination | 1/2 |
| HP:0006970 | Periventricular leukomalacia | 1/2 |
| HP:0200134 | Epileptic encephalopathy | 1/2 |
| HP:0034353 | Appendicular spasticity | 1/2 |
| HP:0002020 | Gastroesophageal reflux | 1/2 |
| HP:0002093 | Respiratory insufficiency | 1/2 |
| HP:0002205 | Recurrent respiratory infections | 1/2 |
| HP:0030948 | Elevated gamma-glutamyltransferase level | 1/2 |
| HP:0001622 | Premature birth | 1/2 |
| HP:0011463 | Childhood onset | clinical course |
| HP:0000007 | Autosomal recessive inheritance | inheritance |

Terms justified by the full 6-patient literature but absent from the official set: **HP:0012469 Infantile spasms** (2/6), **HP:0002028 Chronic diarrhea** (2/6), **HP:0002721 Immunodeficiency** (3/6 by recurrent infection), **HP:0001508 Failure to thrive** (2/6), **HP:0011344 Severe global developmental delay**, **HP:0001290 Generalized hypotonia**, and for the retinal finding **HP:0007754 Macular dystrophy** (1/6). **HP:0002376 Developmental regression** is explicitly absent in all patients. **HP:0003593 Infantile onset** fits better than the annotated HP:0011463.

#### 3.2 Frequency across all 6 published patients

| Feature | n affected / 6 | Notes |
|---|---|---|
| Global developmental delay | 5/6 | absent in patient 5 |
| Severe intellectual disability | 4/6 | |
| Central hypotonia | 5/6 | absent in patient 5 |
| Non-ambulatory | 4/6 | patient 5 runs and climbs stairs; patient 6 walks after treatment |
| Seizures | 4/6 | 2 are infantile spasms with hypsarrhythmia |
| Abnormal brain MRI | 5/6 | normal only in patient 5 |
| Visual impairment | 4/6 | normal in patient 5, not stated in patient 6 |
| Feeding difficulty / tube | 3/6 | G-J tube (P1), G-tube (P2), G-tube later removed (P6) |
| Recurrent infections | 3/6 | |
| Joint contractures | 2/6 | |
| Chronic diarrhea | 2/6 | P2 (post-NEC bowel resection) and P6 |
| Speech disorder | 1/6 | |
| Hepatopathy | 0/6 | |
| Cardiac involvement | 0/6 | |
| Dysmorphism | 0/6 | consistently absent, diagnostically useful |
| Short stature | 0/6 | stature normal for age in every tabulated patient |

#### 3.3 Type, onset, severity, progression, quality of life

**Type.** Neurodevelopmental and multisystem. The dominant axis is CNS: encephalopathy with epilepsy and visual loss. Secondary axes are gastrointestinal (dysmotility, reflux, aspiration, diarrhoea, tube dependence) and immune (recurrent respiratory infection). Liver, heart, skeleton and facial morphology are spared.

**Onset.** Infantile. Concerns begin in the first year: patient 5 at 6 months with abnormal eye movements, patient 3 at about 3 months with failure to hold the head up or visually fix, patient 1 with metabolic abnormalities at 3 months.

**Severity.** Bimodal within a tiny sample. Four patients are severely affected (non-ambulatory, non-verbal or minimally verbal, severe intellectual disability, cortical and retinal visual loss). Patient 5 is an outlier with isolated treatment-responsive infantile spasms and otherwise normal development, MRI and vision at 3 years. Patient 6 occupies the middle after treatment.

**Progression.** Static, not degenerative. No patient showed developmental regression. Patient 2's MRI was read as "a destructive process rather than delayed myelination or demyelination", pointing to a prenatal or perinatal insult that then stabilised, compounded by extreme prematurity at 25 weeks and necrotising enterocolitis. Patient 5's EEG normalised and he remained seizure-free after vigabatrin withdrawal.

**Quality of life.** Severe impact in 4 of 6: tube feeding, non-ambulation, blindness, refractory epilepsy, recurrent respiratory infection, and apnoea requiring lifesaving intervention in patient 1. Minimal impact in patient 5. No formal QoL instrument has been applied to any patient and no mortality has been reported.

### 4. Genetic and molecular information

#### 4.1 Gene and protein

FCSK is at **16q22.1**, plus strand, GRCh38 chr16:70,454,398 to 70,480,275 (about 25.7 kb), 24 exons. The MANE Select transcript is **NM_145059.3 / ENST00000288078.11**, 3,907 bp, CDS 59 to 3313, encoding **1,084 amino acids, 117.6 kDa** (NP_659496.2, Q8N0W3, CCDS10891.2). Domain boundaries are given in finding 5. The catalytic activity assigned to human FCSK is the kinase half: beta-L-fucose + ATP = beta-L-fucose 1-phosphate + ADP + H+ (RHEA:13241).

#### 4.2 Published disease alleles

| # | Variant (NM_145059.3) | Protein | Zygosity | Patient | ClinVar |
|---|---|---|---|---|---|
| 1 | c.667T>C | p.Ser223Pro | comp het (paternal) | P1 | VCV000619033, VUS |
| 2 | c.2047C>T | p.Arg683Cys | comp het (maternal) | P1 | VCV000619034, conflicting |
| 3 | c.2980A>C | p.Lys994Gln | homozygous | P2 | VCV000619035, conflicting |
| 4 | c.993_1011del | p.Glu335Hisfs*55 | homozygous | P3 | absent from ClinVar |
| 5 | c.379C>A | p.Leu127Met | homozygous, in cis with #6 | P4 | VCV001050808, VUS |
| 6 | c.394G>C | p.Asp132His | homozygous, in cis with #5 | P4 | VCV001050807, VUS |
| 7 | c.3013G>C | p.Val1005Leu | homozygous | P5 | VCV001983807, VUS |
| 8 | c.1717_1718delCTinsG | p.Leu573Glyfs*89 | comp het (non-maternal) | P6 | absent |
| 9 | c.2715_2719delinsCGGTGCTG | p.Leu906_Lys907delinsGlyAlaGlu | comp het (maternal) | P6 | absent |

For Val1005Leu, modelling gives destabilising ddG by mCSM (-0.566 kcal/mol) and DUET (-0.964 kcal/mol), with contacts to Trp990, Glu1001, Pro1002, Thr1004, Met1008 and Asp1010. Lys994 is an annotated ubiquitination site in mouse and human proteomics, raising the possibility that p.Lys994Gln acts on protein turnover rather than catalysis, which no experiment has tested. The Iranian patient's two missense variants sit in cis with identical gnomAD allele counts (AC 20 / AN 1,461,688 each in v4 exomes), a shared-haplotype observation.

#### 4.3 Allele frequency and constraint

Constraint metrics and the prevalence calculation are in findings 1, 2 and 10.

#### 4.4 Modifier genes, epigenetics, chromosomal abnormalities

**Modifier genes.** None identified. Four candidates follow from pathway structure and are untested: *GMDS* and *GFUS* (de novo flux sets how much the salvage loss matters), *FUCA1* (determines how much free fucose accumulates behind the block) and *SLC35C1* (gates whatever GDP-fucose is made). The documented genetic co-findings are incidental: patient 1 carried a de novo *KMT2B* p.Thr215Asn VUS judged benign, patient 6 a *KCNH3* frameshift VUS of uncertain contribution.

**Epigenetics.** No methylation signature, imprinting effect or chromatin finding has been reported. Episignature panels do not include FCSK-CDG.

**Chromosomal abnormalities.** No contiguous gene deletion, translocation or structural variant involving FCSK has been described in a patient. The largest reported FCSK lesion is engineered: a 17,341 bp CRISPR deletion spanning intron 1 to exon 23 used to make the U-87 MG knockout.

### 5. Environmental information

No environmental trigger, teratogen, infectious agent, toxin or geographic clustering has been associated with FCSK-CDG. Every reported case has a biallelic FCSK genotype. Three factors modify course rather than cause the disease:

- <i class="fa-solid fa-triangle-exclamation"></i> **Febrile illness provokes seizures.** Patient 6 had two first-ever generalised tonic-clonic seizures during a febrile illness in the first month of D-mannose supplementation, with no recurrence after the fever resolved.
- <i class="fa-solid fa-triangle-exclamation"></i> **Prematurity and perinatal complications compound the phenotype.** Patient 2 was born at 25 weeks at 810 g and developed necrotising enterocolitis with bowel perforation and partial small-bowel resection, so her severe periventricular leukomalacia and chronic malabsorption cannot be cleanly attributed to FCSK deficiency.
- <i class="fa-solid fa-pills"></i> **Dietary monosaccharide exposure.** D-mannose at 850 mg/kg/day is the only exposure shown to change the clinical course.

The geographic spread of reported cases reflects where consanguinity and exome sequencing coincide, which finding 10 shows is not where the alleles are commonest.

### 6. Mechanism and pathophysiology

See the mechanistic model above.

### 7. Anatomical structures

| Level | Structure | Ontology term | Evidence |
|---|---|---|---|
| Organ | Brain | UBERON:0000955 | abnormal MRI in 5/6 patients |
| Organ part | Corpus callosum | UBERON:0002336 | agenesis or dysmorphism, 2/6 |
| Organ part | Cerebellum | UBERON:0002037 | atrophy or hypoplasia, 2/6; highest FCSK TPM tissue |
| Organ part | Pons | UBERON:0000988 | small pons (P2), T1 shortening (P6) |
| Tissue | Cerebral white matter | UBERON:0002437 | periventricular leukomalacia, delayed myelination, 4/6 |
| Organ | Retina | UBERON:0000966 | symmetric maculopathy (P1) |
| Organ part | Optic nerve | UBERON:0000941 | optic atrophy (P2) |
| Organ | Small intestine | UBERON:0002108 | malabsorption, chronic diarrhoea |
| Organ | Lung / airway | UBERON:0002048 | recurrent respiratory infection, apnoea |
| Cell | Neuron | CL:0000540 | inferred target of L1CAM and Notch hypofucosylation |
| Cell | Oligodendrocyte | CL:0000128 | inferred from delayed myelination |
| Cell | Fibroblast | CL:0000057 | the cell type in which all patient functional work was done |
| Cell | Neutrophil | CL:0000775 | inferred from LAD II analogy, never tested in FCSK-CDG |
| Subcellular | Cytosol | GO:0005829 | where FCSK acts |
| Subcellular | Golgi apparatus | GO:0005794 | where GDP-fucose is consumed |
| Subcellular | Lysosome | GO:0005764 | FUCA1 releases the free fucose that FCSK salvages |
| Subcellular | Cytoplasmic vesicle | GO:0031410 | HPA-assigned FCSK localisation |

Molecular function and process terms: **GO:0050201 fucokinase activity**, **GO:0006004 fucose metabolic process**, **GO:0042350 GDP-L-fucose biosynthetic process, salvage pathway**, **GO:0036065 fucosylation**, **GO:0005524 ATP binding**. Chemical entities: **CHEBI:2181 L-fucose**, **CHEBI:42548 beta-L-fucose 1-phosphate**, **CHEBI:57273 GDP-L-fucose**, **CHEBI:57527 GDP-mannose**, **CHEBI:30616 ATP**.

### 8. Temporal development

| Stage | What happens | Evidence |
|---|---|---|
| Embryonic / fetal | Structural CNS lesions are laid down. Corpus callosum agenesis is a first- and second-trimester event. Zebrafish fcsk knockouts show delayed epiboly, a gastrulation-stage defect. | PMID 30503518, 40049660 |
| Birth | No consistent abnormality. Birth parameters normal in patients 3 and 5. Patient 2 born at 25 weeks (a confounder). No dysmorphism in any patient. | |
| 0 to 6 months | First concerns: failure to hold the head up, failure to visually fix, hypotonia. Patient 1's elevated homocysteine (18.2 to 22.3 umol/L), methylmalonic acid (0.94 to 1.2 nmol/L) and B12 (1,353 pg/mL) found at 3 months. | PMID 30503518, 34802815 |
| 6 to 12 months | Seizure onset. Infantile spasms with hypsarrhythmia in patients 2 and 5, patient 5's beginning at exactly 6 months. Feeding failure becomes apparent. | PMID 36426412 |
| 1 to 3 years | Trajectories diverge. Severe patients remain non-ambulatory and non-verbal with tube dependence. Patient 5 achieves normal milestones. Patient 6 improves on D-mannose from 19 months: gastrostomy removed at about 2 years, 10 to 15 words at 31 months. | PMID 38735264 |
| 3 to 11 years | Static course. Contractures accumulate from immobility. Longest follow-up is 7 years (patient 2) and possibly 11 years (patient 3, age disputed). | |
| Adulthood | **No adult FCSK-CDG patient has been described.** Natural history beyond childhood, life expectancy and adult complications are unknown. | |

No therapeutic window has been established. The single treated patient started at 19 months, after the structural brain lesions would already have formed, which bounds what supplementation could plausibly reverse.

### 9. Inheritance and epidemiology

**Inheritance: autosomal recessive (HP:0000007), with incomplete penetrance.** Every published family is consistent with recessive transmission and parents are uniformly healthy obligate heterozygotes. Recurrence risk per pregnancy for a carrier couple is 25% for the genotype. Of 6 patients, 4 are homozygous (3 from consanguineous unions) and 2 compound heterozygous. Penetrance should be recorded as **incomplete** on the evidence of findings 9, 10 and 11. Expressivity is **wide**, spanning a non-ambulatory blind child with refractory epilepsy and a child with normal development, MRI and vision. Genetic anticipation does not apply. No germline mosaicism has been reported.

**Observed prevalence.** 6 patients worldwide, 2018 to 2024, with no new cases published in 2025 or 2026. Several reviews state 3 or 5 patients; the commonly omitted report is [PMID: 34802815](https://pubmed.ncbi.nlm.nih.gov/34802815/) (Somalian girl, homozygous p.Glu335Hisfs*55). The accurate count is 6.

**The discrepancy.** Four explanations were considered, not mutually exclusive, and two were tested:

1. <i class="fa-solid fa-circle-check"></i> **Reduced penetrance with wide expressivity.** Patient 5 is the proof of concept. Supported by findings 10 and 11.
2. <i class="fa-solid fa-circle-xmark"></i> **NMD escape.** Tested and rejected (finding 9).
3. <i class="fa-solid fa-circle-question"></i> **Under-ascertainment.** Serum transferrin screening is normal, so FCSK-CDG is invisible to the standard CDG workup, and every published allele is a VUS, so even sequenced patients receive non-diagnostic reports. This contributes but cannot account for a 3.6e-4 ratio alone.
4. <i class="fa-solid fa-circle-question"></i> **Residual de novo flux rescues most individuals.** Untested directly, and the mechanistic counterpart of explanation 1.

**Population and ethnicity.** Patients reported from Hispanic, Qatari, Middle Eastern, Somalian, Iranian and Saudi backgrounds. Sex: 4 male, 2 female, no bias expected or observed. Ancestry-specific carrier frequencies are in finding 10. Orphanet gives the whole CDG category (ORPHA:137) a European birth prevalence of 1 to 9 per 100,000; FCSK-CDG contributes a negligible fraction of that.

### 10. Diagnostics

**What does not work.** Serum transferrin isoelectric focusing and carbohydrate-deficient transferrin are **normal**. Ng et al. report a "normal carbohydrate-deficient transferrin result" for patient 1. This is expected, because fucose is not part of the transferrin sialylation pathway that CDT measures, so all fucosylation CDGs are missed by the standard screen. Serum N-glycan mass spectrometry was also unrevealing in patient 1, with "no obvious changes in either total or individual N-glycan composition".

**What does work.**

1. <i class="fa-solid fa-dna"></i> **Exome or genome sequencing.** The only established diagnostic route. All 6 patients were diagnosed this way, usually as a trio or duo.
2. <i class="fa-solid fa-vial"></i> **Segregation by Sanger sequencing** of both parents, mandatory given that every published allele is a VUS.
3. <i class="fa-solid fa-flask"></i> **Fucokinase enzyme assay** on cytosolic extract from fibroblasts or lymphoblasts, with [5,6-3H]-L-fucose substrate and QAE ion-exchange purification. Performed once, in one patient. Not available as a clinical test anywhere.
4. <i class="fa-solid fa-flask"></i> **Metabolic [3H]-fucose labelling** of patient fibroblasts, showing about 70% reduced incorporation. Research use only.
5. <i class="fa-solid fa-microscope"></i> **FCSK immunoblot** (mouse monoclonal MA5-15847, band at about 130 kDa) and RT-qPCR, both research grade.
6. <i class="fa-solid fa-microscope"></i> **AAL lectin fluorescence** on patient fibroblasts, reduced at p = 0.0074. Negative in two knockout cell lines, so a normal lectin result does not exclude the diagnosis.
7. <i class="fa-solid fa-vial"></i> **Glycoproteomics** of fibroblasts, which gave the most specific signature (170 depleted fucosylated glycopeptides). Research only.

**Imaging.** Brain MRI is abnormal in 5 of 6. The pattern that should raise suspicion is corpus callosum agenesis or dysmorphism plus periventricular white matter abnormality plus cerebellar hypoplasia, in a non-dysmorphic infant with hypotonia, visual loss and normal transferrin screening.

**EEG.** Hypsarrhythmia or modified hypsarrhythmia in 2 patients, multifocal epileptiform activity in 1.

**Differential diagnosis.** SLC35C1-CDG (LAD II; distinguished by marked neutrophilia, Bombay blood group, CD15s deficiency and response to L-fucose), FUT8-CDG, POFUT1-CDG (Dowling-Degos disease), GFUS-CDG, fucosidosis (FUCA1 deficiency; distinguished by coarse facies, angiokeratoma, dysostosis multiplex and elevated urinary fucosyl-oligosaccharides, all absent in FCSK-CDG), PMM2-CDG and other N-glycosylation CDGs (abnormal transferrin IEF), L1CAM-related syndromes, and non-specific epileptic encephalopathies.

**NCIT diagnostic terms:** NCIT:C101293 whole exome sequencing, NCIT:C17599 magnetic resonance imaging, NCIT:C38054 electroencephalography, NCIT:C16425 enzyme assay, NCIT:C18156 Western blot.

### 11. Outcome and prognosis

**Mortality.** No death has been reported among the 6 patients. Follow-up is short: ages at report were 31 months, 2 to 3 years, 4.5 years, 6 years, 7 years and possibly 11 years. One life-threatening event is documented: patient 1 had apnoeic episodes, "one of which required lifesaving intervention".

**Morbidity.** In the 4 severely affected patients the expected course is permanent non-ambulation, severe intellectual disability with little or no speech, cortical and retinal visual loss, long-term enteral tube dependence, progressive contractures, and recurrent aspiration and respiratory infection. Those determinants predict respiratory causes of eventual death.

**Favourable outcomes exist.** Patient 5: infantile spasms from 6 months, treated with vigabatrin 50 mg/kg/day plus cosyntropin, EEG normal at 3 months, vigabatrin discontinued, seizure-free thereafter, normal development at 3 years (running, climbing stairs, riding a tricycle, three-word sentences), normal growth, vision and MRI. Patient 6 improved substantially on D-mannose.

**Prognostic indicators (provisional, n = 6).** A normal brain MRI and preserved vision mark the mild end. Corpus callosum agenesis, cerebellar atrophy and severe periventricular leukomalacia mark the severe end. Seizure responsiveness tracks with it: the one patient whose spasms responded durably is the one with the normal MRI.

**Progression.** Static encephalopathy with no reported regression, which distinguishes FCSK-CDG from neurodegenerative and lysosomal disorders. The whole prognostic picture rests on 6 patients with maximum follow-up of about a decade and no adult data, and should be presented to families as provisional.

### 12. Treatment

**There is no approved or standard therapy.** Management is supportive. D-mannose is the only disease-directed treatment ever administered (finding 6), with the authors' own caveats stated plainly: open-label, uncontrolled, n of one, the patient lost to follow-up, and D-mannose stopped for the 7 months before last evaluation, so improvement cannot be separated from natural history.

**L-fucose has no mechanistic basis in FCSK-CDG** and has never been given to a patient. The 2018 paper suggested testing it by analogy with LAD II; the pathway argument above shows why the analogy fails. **The combination of L-fucose and D-mannose was inferior to either alone** in vitro, so combining them should be avoided.

**Antiseizure treatment.** Infantile spasms responded to **vigabatrin 50 mg/kg/day plus cosyntropin 0.25 mg every 12 hours for 14 days** in patient 5, with durable remission after withdrawal. Patient 2's spasms responded to **prednisone** but her subsequent eye-blinking seizures were refractory to multiple agents. Patient 1's epileptic encephalopathy was intractable.

| Intervention | NCIT |
|---|---|
| Gastrostomy tube placement / gastrojejunostomy feeding | NCIT:C15345, NCIT:C15366 |
| Anticonvulsant therapy | NCIT:C264; vigabatrin NCIT:C29502; prednisone NCIT:C769; cosyntropin NCIT:C47521 |
| Physical therapy | NCIT:C15718 |
| Occupational therapy | NCIT:C15387 |
| Speech therapy | NCIT:C15451 |
| Low vision services / visual rehabilitation | NCIT:C15310 |
| Dietary supplement therapy (D-mannose) | NCIT:C1505; D-mannose NCIT:C68491 |
| Antibiotic therapy for recurrent infection | NCIT:C258 |
| Genetic counseling | NCIT:C15338 |

**Approaches not yet tried in FCSK-CDG:** GDP-fucose or a GDP-fucose prodrug (which rescued the zebrafish model), AAV gene replacement, mRNA therapy, and chaperone or stabiliser approaches aimed at the destabilising missense alleles. Lentiviral wild-type *FCSK* fully restored fucose incorporation in patient fibroblasts (CDG-440 plus FCSK at about 178 CPM/ug against 48 with empty vector and 124 in control), which establishes that the cellular defect is correctable by restoring the enzyme.

### 13. Prevention

**Primary prevention.** FCSK appears on some expanded carrier screening panels. A single global carrier figure misleads: the rate is 1 in 92 in East Asian genomes, 1 in 100 in African genomes and 1 in 1,272 in Finnish genomes, so a screening report should quote the ancestry-specific number. The East Asian rate exceeds that of several conditions already on standard panels, and 70% of it comes from one allele, c.1341+1G>C, which makes targeted genotyping feasible. Two obstacles remain. Every published disease allele is a VUS, so a carrier result for a missense allele cannot be acted on. And the penetrance evidence means a positive carrier-couple result cannot be counselled as a 25% risk of severe encephalopathy; it is a 25% risk of a biallelic genotype whose clinical consequence ranges from unremarkable to severe. Genetic counselling for consanguineous couples, PGT-M and prenatal diagnosis by CVS or amniocentesis are available in principle for families with a known biallelic genotype, and none has been reported in an FCSK-CDG family.

**Secondary prevention.** Earlier diagnosis is the realistic target. FCSK-CDG is on no newborn screening panel and no dried-blood-spot marker exists, because transferrin screening is normal. Earlier exome sequencing in infants with hypotonia, visual impairment and abnormal brain MRI is the only route available.

**Tertiary prevention.** Aggressive management of aspiration risk with tube feeding, immunisation and prompt treatment of respiratory infection, physiotherapy and positioning to limit contractures, and seizure control. Early D-mannose remains an option to discuss, with explicit acknowledgement that the evidence is a single uncontrolled case.

### 14. Other species and natural disease

**No naturally occurring FCSK deficiency has been described in any non-human species.** No veterinary case report, spontaneous animal mutant, or livestock or companion animal syndrome exists. Orthologs are widely conserved:

| Species | Ortholog | Note |
|---|---|---|
| *Mus musculus* | *Fcsk* (previously *Fuk*, 1110046B12Rik) | one-to-one ortholog |
| *Danio rerio* | *fcsk* | one-to-one ortholog, the only characterised model |
| *Drosophila melanogaster* | ortholog present | fucosylation is essential for Notch signalling in fly |
| *Caenorhabditis elegans* | ortholog present | |
| Bacteria | *fkp* (e.g. *Bacteroides fragilis*) | bifunctional kinase plus pyrophosphorylase, the architectural template for the human two-domain protein |

### 15. Model organisms

**Zebrafish** is the only characterised animal model (finding 7). The rescue result is the strongest therapeutic lead in the field: it says the pathology is driven by GDP-fucose shortage, not by accumulation of free fucose behind the block, and it supports pursuing a GDP-fucose delivery strategy in humans.

**Human cell models.** CRISPR FCSK-knockout U-87 MG glioblastoma, a 17,341 bp deletion spanning intron 1 to exon 23, null for mRNA and protein, with unchanged cell-surface fucosylation and *NOTCH3* mRNA at 0.26 +/- 0.02 fold (p < 0.0001), the only transcript documented to change in FCSK deficiency. CRISPR FUK-knockout HAP1, three independent frameshift clones (p.Leu45Argfs*22, p.Ala46Glyfs*20, p.Val47Trpfs*24) all with essentially zero [3H]fucose incorporation. Patient fibroblasts and lymphoblasts from patient 1 (the only line with enzyme activity data) and patient 6 (glycoproteomics and supplementation testing).

**Mouse.** An IMPC *Fcsk* allele exists with no released phenotype data. A conditional neural *Fcsk* knockout would test whether the CNS phenotype is cell-autonomous to neurons, and whether D-mannose or GDP-fucose given from conception prevents the structural lesions that supplementation at 19 months cannot reverse.

---

## Evidence base

| PMID | What it contributes | Relation to the findings |
|---|---|---|
| [30503518](https://pubmed.ncbi.nlm.nih.gov/30503518/) | Ng et al. 2018, the index report, patients 1 and 2, with fucokinase assay, [3H]fucose labelling, immunoblot, HAP1 knockouts, normal CDT | Supports findings 3, 6 and the causal chain steps 1 to 3 and 6. Source of the entire official HPO annotation set. |
| [34802815](https://pubmed.ncbi.nlm.nih.gov/34802815/) | Özgün and Şahin 2022, patient 3, homozygous p.Glu335Hisfs*55 | The genotype that refutes the missense-only model (finding 3). The report most often omitted from patient counts. |
| [35718084](https://pubmed.ncbi.nlm.nih.gov/35718084/) | Patient 4, homozygous Leu127Met and Asp132His in cis | Contributes the shared-haplotype observation and 2 of the 6 missense positions in finding 5. |
| [36426412](https://pubmed.ncbi.nlm.nih.gov/36426412/) | Patient 5, homozygous p.Val1005Leu, normal development, normal MRI, normal vision, self-limited infantile spasms, mCSM and DUET modelling | The single strongest clinical evidence for incomplete penetrance and wide expressivity, cited in the summary and finding 11. |
| [38735264](https://pubmed.ncbi.nlm.nih.gov/38735264/) | Starosta et al. 2024, patient 6, glycoproteomics, D-mannose versus L-fucose versus combination, clinical response | The whole of finding 6 and causal chain steps 7 and 13. Source of the GMDS feedback-inhibition statement. |
| [38722107](https://pubmed.ncbi.nlm.nih.gov/38722107/) | Fazelzadeh Haghighi et al. 2024, CRISPR FCSK-knockout U-87 MG, lectin panel, NOTCH3 qPCR | Causal chain steps 6 and 8. The independent replication of preserved bulk fucosylation. |
| [40049660](https://pubmed.ncbi.nlm.nih.gov/40049660/) | Liu et al. 2025, *fcsk* knockout zebrafish, behaviour, seizure susceptibility, GDP-fucose and human FCSK rescue | The whole of finding 7 and the therapeutic argument in section 15. |
| [28518168](https://pubmed.ncbi.nlm.nih.gov/28518168/) | Penetrance estimation from population sequencing databases | Methodological basis for findings 2 and 11. |
| [23447461](https://pubmed.ncbi.nlm.nih.gov/23447461/) | Population-scale variant data and reduced penetrance of reportedly pathogenic variants | Methodological basis for reading gnomAD homozygotes as evidence about penetrance. |

Database sources used directly: OMIM, HPO phenotype.hpoa, ClinVar via NCBI E-utilities, ClinGen gene-disease validity, gnomAD v4 GraphQL, UniProt, InterPro, HGNC, MedGen, GTEx v8/v2 API, Human Protein Atlas, AlphaFold DB, Alliance of Genome Resources, IMPC Solr, Ensembl REST, Orphanet en_product1.xml.

Computational analyses performed for this report: Hardy-Weinberg prevalence modelling from LOFTEE-filtered gnomAD pLoF frequencies; PTC-position NMD classification of 406 alleles against the 50-nucleotide rule; ancestry-stratified burden with a chi-square test of homogeneity; a calibrated homozygote-depletion estimator applied to 11 genes with severe-AR positive controls and LoF-tolerant negative controls; GTEx neural against non-neural expression comparison; AlphaFold pLDDT mapping of missense positions.

---

## Limitations and knowledge gaps

The entire clinical description rests on **6 patients**, of whom detailed functional data exist for 2. Two of the five primary papers are hard-paywalled with no open-access copy, so patients 3 and 4 are characterised from abstracts and review tables with internally conflicting values. Patient 2's phenotype is confounded by extreme prematurity and necrotising enterocolitis. Patient 6's response to D-mannose is a single uncontrolled observation in a patient subsequently lost to follow-up. The HPO annotation set covers only 2 of the 6 patients.

Every published disease allele is a VUS or conflicting in ClinVar, and ClinGen rates the gene-disease relationship "Limited", so a sceptical reading would hold that the gene-disease association itself is not yet definitively established. The prevalence modelling assumes Hardy-Weinberg equilibrium, no consanguinity correction, and that LOFTEE high-confidence pLoF equals null, all of which inflate the predicted figure. The GTEx analysis is bulk tissue and cannot exclude enrichment in a specific neural cell type. The depletion test rests on 3 observed homozygotes against 0.37 expected, so it has the power to exclude strong depletion and not a weak one, and gnomAD v4 is not entirely free of disease-affected participants.

Explicitly unavailable in the literature:

- <i class="fa-solid fa-circle-xmark"></i> **Immunology.** No immunoglobulin value, lymphocyte subset, neutrophil count, or adhesion or rolling assay for any FCSK-CDG patient. **No CD15, CD15s or sialyl-Lewis X flow cytometry has ever been done.** The immune mechanism is assumed from LAD II by analogy.
- <i class="fa-solid fa-circle-xmark"></i> **Ophthalmology.** No ERG, VEP, fundus photography, OCT, refraction or measured visual acuity for any patient. The entire evidence is six descriptive phrases.
- <i class="fa-solid fa-circle-xmark"></i> **Enzymology.** Fucokinase activity has been measured in exactly one patient, as have GDP-fucose and fucose-1-phosphate levels.
- <i class="fa-solid fa-circle-xmark"></i> **Transferrin.** No isoelectric focusing pattern or glycoform percentage has ever been published, only the statement that CDT was normal in patient 1.
- <i class="fa-solid fa-circle-xmark"></i> **Natural history.** No adult patient, no mortality data, no IQ or DQ score, no milestone-by-milestone history, no head circumference percentiles for most patients.
- <i class="fa-solid fa-circle-xmark"></i> **Ontology coverage.** No ORPHA, MeSH, DOID or specific ICD-10 / ICD-11 code exists.

Unresolved conflicts in the source literature: patient 3's age is given as 11 months, 18 months and 11 years in different tables; patient 4's growth is "growth delay" in the 2022 abstract and "normal for age" in the same group's 2024 table; patient 5's age is 3 years in the body text and 2 years in two review tables; patient 1's "age at onset 3 years" in Table 1 of PMID 30503518 is almost certainly a typographical error for 3 months.

---

## Proposed follow-up experiments

1. <i class="fa-solid fa-flask"></i> **A conditional neural mouse knockout.** Tests cell autonomy and tests whether D-mannose or GDP-fucose given prenatally prevents the structural brain lesions that supplementation at 19 months cannot reverse. The IMPC allele already exists.
2. <i class="fa-solid fa-magnifying-glass"></i> **Deep phenotyping of the 3 gnomAD pLoF homozygotes, or a biobank recall study.** This would settle directly whether a mild or silent end of the spectrum exists, and would convert the one-sided penetrance bound into a number. A UK Biobank or All of Us recessive-genotype scan on FCSK is the cheapest version.
3. <i class="fa-solid fa-vial"></i> **CD15s and neutrophil adhesion studies in an FCSK-CDG patient.** Confirms or kills the LAD II analogy that currently underwrites the immune branch of the mechanism, and requires one blood tube.
4. <i class="fa-solid fa-microscope"></i> **Targeted O-fucosylation readouts in patient cells**, specifically NOTCH1 to NOTCH3 EGF-repeat O-fucose occupancy and ADAMTS TSR occupancy. This tests the acceptor-selectivity model that replaced the refuted tissue-expression model.
5. <i class="fa-solid fa-pills"></i> **A GDP-fucose prodrug**, following the zebrafish rescue, which is the only intervention shown to correct a whole-animal phenotype.
6. <i class="fa-solid fa-dna"></i> **Functional assays sufficient to reclassify the nine published alleles out of VUS**, using the HAP1 knockout complementation system already published. This is the single change that would most improve diagnosis.
7. <i class="fa-solid fa-chart-line"></i> **Targeted genotyping of c.1341+1G>C in East Asian cohorts.** One allele supplies 70% of the East Asian pLoF burden at a carrier rate of 1 in 92, so a single assay in a large cohort would find homozygotes and test the penetrance conclusion where the alleles actually are.


## Artifacts

- [OpenScientist final report](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 12](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_12.json)
![OpenScientist plot 12](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_12.png)
- [OpenScientist plot 2](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](FCSK-Congenital_Disorder_of_Glycosylation-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 88 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 5 |
| Terms whose name was checked | 48 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C15387` (1 mention) - the report calls it "Occupational therapy"; NCIT calls it **Shave Biopsy**
- `NCIT:C15451` (1 mention) - the report calls it "Speech therapy"; NCIT calls it **Prior Anthracycline Therapy**
- `NCIT:C15310` (1 mention) - the report calls it "Low vision services / visual rehabilitation"; NCIT calls it **Paracentesis**
- `NCIT:C15338` (1 mention) - the report calls it "Genetic counseling"; NCIT calls it **Thrombolytic Therapy**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0036065` (obsolete fucosylation) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000941` (1 mention) - the report calls it "Optic nerve"; UBERON calls it **cranial nerve II**, and lists "optic nerve" among its other names
- `UBERON:0002048` (1 mention) - the report calls it "Lung / airway"; UBERON calls it **lung**
- `NCIT:C15718` (1 mention) - the report calls it "Physical therapy"; NCIT calls it **Homeopathy Therapy**
- `NCIT:C258` (1 mention) - the report calls it "Antibiotic therapy for recurrent infection"; NCIT calls it **Antibiotic**, and lists "Antibiotic Therapy" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`, `RHEA`.