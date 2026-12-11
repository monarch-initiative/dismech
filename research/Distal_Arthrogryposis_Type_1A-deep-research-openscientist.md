---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T00:40:39.196985'
end_time: '2026-12-05T01:46:09.997468'
duration_seconds: 3930.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 1A
  mondo_id: MONDO:0007157
  category: Mendelian
  causal_genes: TPM2
  omim_id: OMIM:108120
  synonyms: AMC; DA1A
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
provider_job_id: c50631d9-6dd9-456b-87f5-d85cb72b19d5
provider_job_url: https://www.openscientist.io/job/c50631d9-6dd9-456b-87f5-d85cb72b19d5
run_metadata:
  job_id: c50631d9-6dd9-456b-87f5-d85cb72b19d5
citation_count: 45
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 46
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - PMID:36657606
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 87
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 5
  labels_mismatched: 9
  mislabelled_terms:
  - term_id: MONDO:0007157
    reported_labels:
    - MONDO
    ontology_label: arthrogryposis, distal, type 1A
  - term_id: DOID:0111597
    reported_labels:
    - DOID
    ontology_label: distal arthrogryposis type 1A
  - term_id: MEDGEN:1887579
    reported_labels:
    - MedGen
    ontology_label: Acute abdomen
  - term_id: HP:0000407
    reported_labels:
    - very rare
    ontology_label: Sensorineural hearing impairment
  - term_id: GO:0003779
    reported_labels:
    - IDA
    ontology_label: actin binding
  - term_id: CL:0000057
    reported_labels:
    - secondary, periarticular remodelling
    ontology_label: fibroblast
  - term_id: GO:0005862
    reported_labels:
    - TAS
    ontology_label: muscle thin filament tropomyosin
  - term_id: GO:0005861
    reported_labels:
    - binding partner
    ontology_label: troponin complex
  - term_id: CHEBI:9637
    reported_labels:
    - Trifluoperazine
    ontology_label: torasemide
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - GARD
  - ORPHA
  - SCTID
  - UMLS
  - MGI
  - RGD
  - SGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 1A
- **MONDO ID:** MONDO:0007157 (if available)
- **Causal gene(s):** TPM2
- **OMIM:** OMIM:108120
- **Synonyms:** AMC; DA1A
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 1A** covering all of the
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

# Distal arthrogryposis type 1A (MONDO:0007157, TPM2, OMIM:108120)

A disease knowledge base report, built from 13 recorded findings, 93 literature records and
11 computational analyses across five investigation iterations.

---

## Summary

**Distal arthrogryposis type 1A** is an autosomal dominant, congenital, non-progressive
contracture disorder caused by heterozygous variants in **TPM2** (HGNC:12011, NCBI Gene 7169,
chromosome 9p13.3, Ensembl ENSG00000198467), which encodes **beta-tropomyosin** (Tpm2.2,
UniProt P07951, 284 residues, 32,851 Da), a coiled-coil protein of the fast skeletal muscle thin
filament. Contractures are restricted to the distal limbs: clenched hands with overlapping
fingers, ulnar deviation, camptodactyly, absent distal interphalangeal flexion creases, and foot
deformity (talipes equinovarus, calcaneovalgus or vertical talus). Cognition is normal, there is
no primary nervous system disease, and life expectancy is normal.

The mechanism is a gain of function at the actin interface of tropomyosin. Three independent
computational analyses performed in this investigation converge on that conclusion. TPM2 is not
haploinsufficient (gnomAD v4 pLI = 5.48e-06, observed/expected loss of function 0.634) but is
strongly missense constrained (o/e missense 0.526, mis_z 3.806), and 30/44 (68.2%) of its
pathogenic coding alleles are non-truncating against 30/763 (3.9%) for the haploinsufficiency
control gene NF1 (Fisher OR = 52.4, p = 2.3e-27). Deriving the coiled-coil heptad register of
TPM2 from hydropathy periodicity shows that only 1 of 25 DA1A residues sits at a buried a or d
core position (4.0% versus 27.8% of 169 gnomAD population missense positions, OR = 0.108,
p = 0.011), while 16 of 25 (64.0%) sit at the fully solvent-exposed f and g positions
(OR = 4.11, p = 0.0014). DA1A alleles decorate the outside face of an intact rod at exactly the
positions that contact actin, and 69.6% of them change a charged residue (D/E/K/R) against a
47.2% background (binomial p = 0.026).

That geometry maps onto the clinic with a large effect. Stratifying the 41 TPM2/TPM3 patients of
the Marttila 2014 mutation update by measured myofilament Ca2+ sensitivity gives limb joint
contractures in 18/19 hypercontractile patients against 2/22 non-hypercontractile
(Fisher OR = 180, Benjamini-Hochberg adjusted p = 5.2e-08), with the direction reversing for
axial contractures (7/19 against 19/22, OR = 0.092, adjusted p = 0.0021). The reversal rules out
a severity gradient and shows the two allele classes produce anatomically opposite diseases from
one gene. Sustained Ca2+-sensitised contraction of fetal distal limb muscle converts reduced
fetal joint excursion into fixed contracture before birth. Management is orthopaedic and
rehabilitative: serial Ponseti casting corrects the foot in most cases but needs 2.4 more casts
than idiopathic clubfoot (95% CI 1.5-3.3, Cohen d = 1.83, p = 1.1e-05) and has a 21.2% lower
primary correction rate (OR = 0.18, p = 0.0078). No drug is approved and no DA1A trial is
registered.

---

## 1. Disease information

**What it is.** A distal arthrogryposis: congenital, non-progressive contractures of two or more
different body areas, predominantly in the hands and feet, without primary neurological disease.
DA1A is the TPM2-associated form of DA1. The strict definition and the diagnostic criteria come
from Bamshad, Jorde and Carey ([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)), who
wrote: *"We propose a strict definition of DA and diagnostic criteria for DA disorders."*
<i class="fa-solid fa-heart-pulse"></i> human clinical.

**Identifiers.**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0007157 |
| OMIM | 108120 (ARTHROGRYPOSIS, DISTAL, TYPE 1A; DA1A) |
| DOID | DOID:0111597 |
| GARD | GARD:0024527 |
| MedGen | MEDGEN:1887579 |
| UMLS | C6022280 |
| SNOMED CT | 715314008 |
| Orphanet | ORPHA:1146 (distal arthrogryposis type 1, gene-level grouping) |
| ICD-10 | Q74.3 (arthrogryposis multiplex congenita) |
| ICD-11 | LB98.0 |
| MeSH | D001176 (Arthrogryposis) |
| Causal gene | TPM2, HGNC:12011, NCBI Gene 7169, Ensembl ENSG00000198467 |
| Protein | UniProt P07951 (TPM2_HUMAN), beta-tropomyosin, Tpm2.2 |
| ClinVar reference transcript | NM_003289.4 |

The cross-reference set (DOID:0111597, GARD:0024527, MEDGEN:1887579, OMIM:108120,
SCTID:715314008, UMLS:C6022280) was retrieved from the Monarch Initiative API during this
investigation.

**Synonyms.** DA1A; distal arthrogryposis type 1A; arthrogryposis multiplex congenita, distal,
type 1 (historical). The supplied synonym "AMC" is a parent term rather than an exact synonym:
arthrogryposis multiplex congenita covers more than 400 genetically distinct conditions
([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)), of which DA1A is one.

**Source of information.** Aggregated disease-level resources (OMIM, HPO, ClinVar, Orphanet,
gnomAD, Alliance of Genome Resources, UniProt, Monarch) plus published patient series. There is
no EHR-derived cohort and no disease registry specific to DA1A. Every quantitative result in
this report is either taken directly from a published study or recomputed from published summary
statistics.

---

## 2. Etiology

**Primary cause: genetic.** Heterozygous variants in TPM2. DA1A is fully Mendelian. The DA1 and
DA2B labels do not separate genetically: Beck and colleagues genotyped 153 DA kindreds and found
that *"In TNNI2, TNNT3, and TPM2 the same mutation caused DA1 in some families and DA2B in
others"* ([PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/)).
<i class="fa-solid fa-dna"></i> human clinical.

**Genetic risk factors.** The causal variants themselves (section 4). TPM2 is not a
susceptibility locus in any GWAS for contracture phenotypes, and no modifier gene has been
identified for DA1A. Family history is the only recognised risk factor: an affected parent
carries a 50% transmission risk.

**Environmental risk factors.** <i class="fa-solid fa-circle-xmark"></i> None identified. No
toxin, radiation, pollutant, occupational exposure, maternal lifestyle factor or infectious agent
has been reported as a cause or modifier of TPM2-related DA1A. Extrinsic causes (uterine
constraint, oligohydramnios, maternal myasthenia gravis with transplacental acetylcholine
receptor antibodies, Zika and Akabane virus infection) produce phenocopies of arthrogryposis in
general, not DA1A.

**Protective factors.** None known, genetic or environmental.

**Gene-environment interactions.** None reported. Marked not applicable for this entry.

---

## 3. Phenotypes

Thirty-three HPO terms are annotated to OMIM:108120 / MONDO:0007157 (ontology.jax.org API,
retrieved 2026-12-05). Frequencies are from the Bamshad DA1A kindred of 15 affected individuals
([PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)), with Jeffreys 95% intervals computed
in this work. All are physical manifestations and clinical signs present at birth,
non-progressive, with variable severity. <i class="fa-solid fa-heart-pulse"></i> human clinical.

| Phenotype | HPO | Frequency | 95% CI | Type |
|---|---|---|---|---|
| Overlapping fingers | HP:0010557 | 14/15 = 93.3% | 72.8-99.3 | sign, congenital |
| Absent distal interphalangeal creases | HP:0001032 | 11/15 = 73.3% | 48.3-90.3 | sign, congenital |
| Talipes equinovarus | HP:0001762 | 9/15 = 60.0% | 35.3-81.2 | sign, congenital |
| Ulnar deviation of the hand | HP:0001193 | 8/15 = 53.3% | 29.4-76.1 | sign, congenital |
| Rocker bottom foot (vertical talus) | HP:0001838 | 11/25 = 44.0% | 26.1-63.2 | sign, congenital |
| Camptodactyly | HP:0012385 | 6/15 = 40.0% | 18.8-64.7 | sign, congenital |
| Intellectual disability | HP:0001249 | 0/15 = 0% | 0-15.2 | absent |

{{figure:plot_5.png|caption=Phenotype frequencies in the Bamshad DA1A kindred (n = 15 affected individuals, PMID 8923936) with Jeffreys 95% intervals. Overlapping fingers and absent distal interphalangeal creases are the most consistent signs. Intellectual disability is absent in every patient (0/15, upper bound 15.2%).}}

Terms annotated to DA1A without a published frequency: hand clenching HP:0001188, adducted thumb
HP:0001181, calcaneovalgus deformity HP:0001848, congenital hip dislocation HP:0001374, hip
contracture HP:0003273, knee flexion contracture HP:0006380, elbow flexion contracture
HP:0002987, joint contracture of the hand HP:0009473, overlapping toe HP:0001845, single
transverse palmar crease HP:0000954, decreased hip abduction HP:0003184, stiff shoulders
HP:0009742, scoliosis HP:0002650, trismus HP:0000211, retrognathia HP:0000278, narrow mouth
HP:0000160, webbed neck HP:0000465, low-set ears HP:0000369, ptosis HP:0000508, generalized
hypotonia HP:0001290, short stature HP:0004322, cryptorchidism HP:0000028, sensorineural hearing
impairment HP:0000407 (very rare), autosomal dominant inheritance HP:0000006.

**Laboratory abnormalities.** Creatine kinase is normal or mildly raised. There is no diagnostic
biochemical marker and no LOINC-coded test specific for DA1A.

**Onset, severity, progression.** Onset is congenital in all cases, detectable prenatally from
about 18 weeks by ultrasound. Severity varies markedly, including within one family carrying one
allele ([PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)): *"The most consistent findings
among individuals were overlapping fingers at birth, abnormal digital flexion creases, and foot
deformities, including talipes equinovarus and vertical talus. There was marked intrafamilial
variation in the expression of DA1A."* The course is stable after birth.

**Quality of life.** Measured at the level of arthrogryposis as a whole, not DA1A specifically.
In 177 adults ([PMID: 28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/)): *"Participants
reported lower physical function scores than the general US population; however, they reported
similar or higher scores for the other quality of life domains of the SF-36."* Chronic back pain
affects 50% and joint pain 60%. In 42 adults
([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)), pain affects back 60%, wrist 58%,
hip 50%, shoulder or elbow 25%. Per phenotype: hand contractures limit fine motor tasks and
self-care and drive the Quick-DASH score; foot deformity limits walking distance and footwear;
scoliosis contributes to back pain and may require surgery.

---

## 4. Genetic and molecular information

### Causal gene and protein

TPM2 encodes beta-tropomyosin, an alpha-helical coiled-coil dimer of 284 residues that lies in
the groove of the actin thin filament and controls myosin access in a Ca2+-dependent manner.
UniProt annotates the entire sequence 1-284 as coiled coil, with disordered regions at 1-65 and
117-136.

### ClinVar content

Queried via NCBI E-utilities on 2026-12-05 (NM_003289.4): 481 submitted records, 87 pathogenic,
40 likely pathogenic, 32 benign, 156 likely benign. Among pathogenic and likely pathogenic
records the majority are large 9p copy number gains that merely span TPM2 (66 of 121).
Restricting to NM_003289 small variants gives 44 coding or splice pathogenic/likely pathogenic
alleles: 24 missense, 6 in-frame indels, 14 truncating or splice.

{{figure:plot_1.png|caption=ClinVar TPM2 pathogenic variant spectrum: consequence classes, associated conditions and residue positions along the 284-residue protein. Pathogenic alleles are dominated by missense and small in-frame changes distributed across all seven actin-binding quasi-repeats, with no mutational hotspot.}}

**Variants annotated to "Arthrogryposis, distal, type 1A" (26 records):** c.26A>C p.Gln9Pro,
c.41A>T p.Asp14Val, c.70C>T p.Gln24Ter, c.121G>A p.Glu41Lys, c.180T>G p.Tyr60Ter,
c.220del p.Ala74fs, c.271C>G p.Arg91Gly, c.349G>A p.Glu117Lys, c.364G>A p.Glu122Lys,
c.382A>G p.Lys128Glu, c.394_396dup p.Asn132dup, c.397C>T p.Arg133Trp, c.463G>A p.Ala155Thr,
c.479G>T p.Arg160Leu, c.493-2A>G, c.563+1G>T, c.606C>A p.Asn202Lys,
c.620_631dup p.Gln210_Ala211insValGluAlaGln, c.628C>T p.Gln210Ter, c.640-1G>A,
c.663T>A p.Tyr221Ter, c.782A>G p.Tyr261Cys, p.Lys7del, p.Lys49del, p.Asp121del, p.Glu139del.

### <i class="fa-solid fa-circle-check"></i> Finding 1: TPM2 is not haploinsufficient

Three independent lines agree that the functional consequence is gain of function or dominant
negative action, not loss of one copy.

| Metric | TPM2 | NF1 (haploinsufficiency control) |
|---|---|---|
| pLI | 5.48e-06 | 1.00 |
| o/e loss of function (90% CI) | 0.634 (0.465-0.880) | 0.375 |
| lof_z | 1.99 | high |
| o/e missense | 0.526 | near 1 |
| mis_z | 3.806 | low |
| Non-truncating fraction of P/LP coding alleles | 30/44 = 68.2% | 30/763 = 3.9% |

Fisher exact test on the variant class composition: OR = 52.4, p = 2.3e-27.

{{figure:plot_2.png|caption=TPM2 pathogenic variants are enriched for non-truncating classes relative to the haploinsufficient control gene NF1, set against gnomAD v4 constraint metrics. TPM2 tolerates heterozygous loss of function (pLI 5.48e-06) while being strongly constrained against missense change (mis_z 3.806).}}

{{figure:plot_3.png|caption=Fisher exact test of TPM2 against NF1 pathogenic variant class composition, computed on the correct ClinVar reference transcripts. Non-truncating alleles make up 68.2% of TPM2 pathogenic coding variants against 3.9% for NF1 (OR = 52.4, p = 2.3e-27).}}

Clinical corroboration comes from a recessive TPM2 family in which the parents each carry a
splice-abolishing (null-like) allele: *"Parents of the proband, both healthy adults with no
clinical features, were heterozygous for the variant"*
([PMID: 33558124](https://pubmed.ncbi.nlm.nih.gov/33558124/)). A true TPM2 null in the
heterozygous state is clinically silent, which is what the gnomAD constraint predicts. The same
source confirms the dominant mode for the disease alleles: *"Most are heterozygous changes
associated with autosomal-dominant disease"*
([PMID: 24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/)).

### <i class="fa-solid fa-circle-check"></i> Finding 2: DA1A variants target charged residues of the actin interface

Twenty-three DA1A variant positions were mapped onto UniProt P07951. All 23 wild-type residues
matched the reference sequence exactly (23/23 concordance), which validates the variant list.
Of these, 16/23 (69.6%) change a charged residue (Asp, Glu, Lys, Arg) against a background
charged fraction of 47.2% across the whole protein (exact binomial p = 0.026, 1.47-fold
enrichment). The affected sites spread across all seven actin-binding quasi-repeats with no
clustering.

{{figure:plot_4.png|caption=DA1A TPM2 variants mapped onto beta-tropomyosin, testing enrichment of charged wild-type residues at pathogenic sites. 69.6% of affected residues are charged (D/E/K/R) against a 47.2% protein-wide background (binomial p = 0.026), matching the electrostatic actin-tropomyosin interface.}}

The chemistry is expected from the structure of the interface. Marston and colleagues describe it
directly: *"Actin binds to tropomyosin electrostatically at two points, through Asp25 and through
a cluster of amino acids that includes Lys326, mutated in the gain-of-function mutation"*
([PMID: 23886664](https://pubmed.ncbi.nlm.nih.gov/23886664/)). The independent in silico analysis
of 53 TPM2 families reached the same conclusion: *"Our in silico predictions show that most
mutations affect tropomyosin-actin association or tropomyosin head-to-tail binding"*
([PMID: 24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/)).

The practical consequence is that no mutational hotspot exists in TPM2, so full coding-region
sequencing or a panel is needed rather than targeted hotspot testing.

### <i class="fa-solid fa-circle-check"></i> Finding 10: DA1A alleles sit on the exposed heptad face

The coiled-coil heptad register of TPM2 was derived from Kyte-Doolittle hydropathy periodicity
without assuming a published assignment. Of the seven possible offsets, offset 0 (residue 1 at
heptad position a) maximises the core-minus-surface hydropathy gap at +4.48 units, the next best
offset giving +1.41. Validation: mean hydropathy +2.071 at a/d against -2.409 at b/c/e/f/g,
Mann-Whitney U = 14,383, p = 7.3e-24.

Heptad distribution of the 25 DA1A/TPM2-contracture residues: a 1, b 5, c 1, d 0, e 2, f 8, g 8.

| Comparison | DA1A | Comparator | OR | p |
|---|---|---|---|---|
| Buried a/d position against whole protein | 1/25 = 4.0% | 82/284 = 28.9% | 0.092 | 0.0022 |
| Buried a/d position against gnomAD missense | 1/25 = 4.0% | 47/169 = 27.8% | 0.108 | 0.011 |
| Exposed f/g position against gnomAD missense | 16/25 = 64.0% | 51/169 = 30.2% | 4.11 | 0.0014 |

{{figure:plot_10.png|caption=Heptad position of DA1A variants against gnomAD population missense variants in TPM2. Only 1 of 25 DA1A residues occupies a buried a or d core position (4.0% versus 27.8%, OR = 0.108, p = 0.011), while 64.0% occupy the fully solvent-exposed f and g positions (OR = 4.11, p = 0.0014).}}

{{figure:plot_9.png|caption=Comparison of heptad position between DA1A variants and ClinVar benign TPM2 missense variants. The ClinVar benign facet query returned too few records to support the comparison, so gnomAD v4 population missense positions were substituted as the neutral control in the analysis above.}}

<i class="fa-solid fa-circle-xmark"></i> This refutes the prediction that a dominant negative
sarcomeric allele would destabilise the coiled coil. Mutations that break the heptad hydrophobic
seam (a and d positions) would unfold the dimer and behave as loss of function; they are almost
absent from the DA1A set. The single exception, A155T at an a position, is also the mildest DA1
allele in the set ([PMID: 31966463](https://pubmed.ncbi.nlm.nih.gov/31966463/)).

In vitro mapping supports the same conclusion: *"We have also mapped the amino acids altered by
the mutation to regions important for actin binding and note that two of the mutations cause
altered protein conformation, which could account for impaired actin affinity"*
([PMID: 22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/)).

### Allele frequency, somatic origin, modifiers

All DA1A alleles are absent or singleton in gnomAD v4. TPM2 carries 2,442 gnomAD v4 variants in
total, of which 169 are missense at positions matching the P07951 wild-type residue; none
overlaps a reported DA1A allele. Origin is germline only; no somatic TPM2 contracture phenotype
is known. No modifier gene has been identified, and the variable expressivity within kindreds is
unexplained. No DNA methylation, histone or chromatin mechanism has been reported for DA1A.
9p13.3 copy number gains spanning TPM2 appear in ClinVar but are not reported to cause DA1A, and
chromosomal microarray has no established role.

**Variant classification approach.** ACMG/AMP. PS3 is available for alleles with published
Ca2+-sensitivity assays. PM1 is supportable for the actin-binding quasi-repeats. PP3 should be
used cautiously, because conservation does not separate DA1A alleles from TPM2 myopathy alleles
(section 14). The heptad position result gives a usable additional prior: a charged missense
change at an f or g position in a child with distal contractures is more likely DA1A than a
change at an a or d position, which is more likely to produce a hypocontractile nemaline or cap
myopathy phenotype.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** No environmental factor, lifestyle
factor or infectious agent causes or modifies DA1A. Reduced fetal movement from extrinsic causes
produces phenocopies within the wider arthrogryposis group
([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)): *"Their common pathophysiological
mechanism is fetal akinesia, a sustained reduction of fetal movement that may arise from
intrinsic disturbances-such as central nervous system malformations, motor neuronopathies,
neuropathies, neuromuscular junction defects, congenital myopathies, muscular dystrophies, or
metabolic diseases-or from extrinsic factors including uterine constraint, maternal illness,
infections, or toxic exposures."* DA1A belongs to the intrinsic, myopathic category.
<i class="fa-solid fa-heart-pulse"></i> human clinical.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous **TPM2** variant arises de novo or is inherited, altering a single charged
   residue on the solvent-exposed f or g face of the beta-tropomyosin coiled coil (16/25 DA1A
   residues at f/g, OR 4.11 against population missense, p = 0.0014)
   <i class="fa-solid fa-magnifying-glass"></i> **computational, this work**, which **leads to** a
   full-length, correctly folded mutant protein rather than a degraded or truncated one
   (*inferred* from the near-absence of a/d core substitutions, 1/25 = 4.0%, and from retained
   dimerisation in vitro).
2. The mutant beta-tropomyosin **is incorporated** into the thin filament of fast skeletal muscle
   as a heterodimer with wild-type beta- or alpha-tropomyosin, **which results in** a mixed
   filament population carrying the altered surface charge at the actin interface
   <i class="fa-solid fa-vial"></i> **in vitro**
   ([PMID: 22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/)).
3. The altered surface charge **changes** the azimuthal resting position of tropomyosin in the
   actin groove, **which leads to** a shift of the equilibrium between the blocked, closed and
   open states toward the open state <i class="fa-solid fa-vial"></i> **in vitro**. For the DA1A
   allele R91G this was shown directly: *"During the ATPase cycle the movement of the mutant
   tropomyosin is restrained, it is located near the open position, which allows strong binding of
   the myosin heads to actin even at low Ca2+. This may be the reason for both high
   Ca2+-sensitivity and contractures associated with the Arg91Gly mutation"*
   ([PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/)).
4. The shifted equilibrium **results in** increased myofilament Ca2+ sensitivity, that is, force
   generated at a lower free Ca2+ concentration: a hypercontractile molecular phenotype
   <i class="fa-solid fa-vial"></i> **in vitro**: *"Previous studies have shown that five of the
   mutations in TPM2 and one in TPM3 cause increased Ca(2+) sensitivity resulting in a
   hypercontractile molecular phenotype"*
   ([PMID: 24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/)).
5. <i class="fa-solid fa-scale-balanced"></i> **Branch point.** Alleles that instead reduce actin
   affinity or impair Ca2+ activation (E41K, Q93H, R133W, Q147P, N202K) **lead to** a
   hypocontractile phenotype and a different disease: nemaline myopathy, cap myopathy or core-rod
   myopathy with axial contractures and weakness <i class="fa-solid fa-vial"></i> **in vitro** plus
   <i class="fa-solid fa-heart-pulse"></i> **human clinical**
   ([PMID: 22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/),
   [PMID: 17434307](https://pubmed.ncbi.nlm.nih.gov/17434307/),
   [PMID: 33919826](https://pubmed.ncbi.nlm.nih.gov/33919826/)). The remainder of this chain
   follows the hypercontractile branch (K7del, D20H, K49del, R91G, E97K, E139del, K168E, E181K).
6. Increased Ca2+ sensitivity in fetal muscle **results in** sustained low-level contraction and
   incomplete relaxation of the small, fast-twitch, beta-tropomyosin-rich muscles of the hand and
   foot (*inferred*; no direct fetal measurement exists in human DA1A).
7. Sustained contraction of distal limb muscles **leads to** reduced excursion of the fetal wrist,
   finger, ankle and foot joints, a local form of fetal akinesia (*inferred*,
   [PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)).
8. Reduced fetal joint excursion during the second trimester **results in** failure to form normal
   distal interphalangeal flexion creases (present in 11/15 patients,
   [PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)), which dates the onset of the
   contractile defect to before creases normally appear.
9. Persistent immobilisation **leads to** periarticular connective tissue remodelling, joint
   capsule shortening, tendon and ligament contracture and secondary muscle shortening
   (*inferred* from the general fetal akinesia literature, not demonstrated histologically in TPM2
   patients).
10. Connective tissue remodelling **results in** fixed congenital contractures at birth: clenched
    hands with overlapping fingers, ulnar deviation, camptodactyly, talipes equinovarus, vertical
    talus or calcaneovalgus <i class="fa-solid fa-heart-pulse"></i> **human clinical**.
11. <i class="fa-solid fa-scale-balanced"></i> **Branch.** When the same hypercontractile mechanism
    involves the muscles of mastication it **results in** trismus (jaw contractures 6/19
    hypercontractile against 1/22 non-hypercontractile, OR 9.69, p = 0.036), giving the
    trismus-pseudocamptodactyly (DA7) presentation seen with p.Lys7del
    ([PMID: 23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/)).
12. Because the primary lesion is a resting-state bias and not progressive tissue destruction, the
    contractures **do not progress** after birth; growth, physiotherapy and casting can partially
    remodel them, while the underlying Ca2+ sensitivity persists lifelong
    <i class="fa-solid fa-heart-pulse"></i> **human clinical**.
13. Fixed contractures **lead to** the lifelong secondary burden: repeated orthopaedic surgery,
    joint pain, limited range of movement and reduced physical function, with preserved cognition
    and normal life expectancy <i class="fa-solid fa-heart-pulse"></i> **human clinical**
    ([PMID: 28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/),
    [PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/),
    [PMID: 26499455](https://pubmed.ncbi.nlm.nih.gov/26499455/)).

```dot
digraph da1a_mechanism {
  rankdir=LR;
  "Heterozygous TPM2\nvariant on f/g face" -> "Folded mutant\nbeta-tropomyosin";
  "Folded mutant\nbeta-tropomyosin" -> "Incorporated into\nthin filament";
  "Incorporated into\nthin filament" -> "Azimuthal shift\ntoward open state";
  "Azimuthal shift\ntoward open state" -> "Raised myofilament\nCa2+ sensitivity";
  "Azimuthal shift\ntoward open state" -> "Reduced actin affinity\nE41K Q93H R133W\nQ147P N202K" [style=dashed];
  "Reduced actin affinity\nE41K Q93H R133W\nQ147P N202K" -> "Nemaline / cap myopathy\naxial contractures\nOR 0.092, p = 0.0021";
  "Raised myofilament\nCa2+ sensitivity" -> "Sustained fetal contraction\nof distal limb muscle" [style=dashed];
  "Sustained fetal contraction\nof distal limb muscle" -> "Reduced fetal joint\nexcursion" [style=dashed];
  "Reduced fetal joint\nexcursion" -> "Absent DIP creases\n11/15 patients";
  "Reduced fetal joint\nexcursion" -> "Periarticular\nremodelling" [style=dashed];
  "Periarticular\nremodelling" -> "Fixed distal contractures\nat birth\nOR 180, p = 5.2e-08";
  "Raised myofilament\nCa2+ sensitivity" -> "Masticatory muscle\ninvolvement" [style=dashed];
  "Masticatory muscle\ninvolvement" -> "Trismus, DA7\n6/19, p = 0.036";
  "Fixed distal contractures\nat birth" -> "Nine lifetime surgeries\npain 50-60%\nnormal cognition";
}
```

### <i class="fa-solid fa-circle-check"></i> Finding 11: the genotype-to-phenotype bridge

The step with the strongest statistical support links steps 4 and 10. Stratifying the 41 TPM2/TPM3
patients of the Marttila mutation update
([PMID: 24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/)) by whether the allele had been shown
in vitro to increase myofilament Ca2+ sensitivity:

| Feature | Hypercontractile (n = 19) | Non-hypercontractile (n = 22) | OR | p | BH-adjusted p |
|---|---|---|---|---|---|
| Limb joint contractures | 18/19 = 94.7% (CI 77.3-99.7) | 2/22 = 9.1% (CI 1.6-26.0) | 180 | 1.7e-08 | 5.2e-08 |
| Jaw contractures (trismus) | 6/19 = 31.6% | 1/22 = 4.5% | 9.69 | 0.036 | 0.036 |
| Axial contractures | 7/19 = 36.8% | 19/22 = 86.4% | 0.092 | 0.0014 | 0.0021 |

{{figure:plot_11.png|caption=Hypercontractile TPM2 alleles predict distal limb and jaw contractures; non-hypercontractile alleles predict axial contractures instead. The direction reverses between distal and axial (OR 180 against OR 0.092), which rules out a simple severity gradient and shows the two allele classes produce anatomically opposite diseases from one gene.}}

The source counts are stated directly in the abstract: *"Patients with hypercontractile phenotype
more often had contractures of the limb joints (18/19) and jaw (6/19) than those with
nonhypercontractile ones (2/22 and 1/22), whereas patients with the non-hypercontractile molecular
phenotype more often (19/22) had axial contractures than the hypercontractile group (7/19)"*
([PMID: 24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/)). The same study records that
*"Patients with TPM2 mutations tended to present with milder symptoms than those with TPM3
mutations, DA being present only in the TPM2 group."*

The anatomical split follows muscle fibre-type composition and the mechanics of fetal movement.
Distal limb muscles are small, fast-twitch and beta-tropomyosin rich, and a modest resting increase
in actomyosin duty cycle there is enough to hold a fetal hand clenched and a foot in equinovarus
through the second and third trimesters. Axial muscles show their deficit when force generation is
reduced, giving a rigid spine and scoliosis.

### Supporting detail by category

**Molecular pathways.** Thin filament Ca2+ regulation of striated muscle contraction (Reactome
R-HSA-390522 striated muscle contraction; KEGG hsa04260 as the nearest annotated analogue). No
signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) is implicated.

**Cellular processes.** Muscle contraction GO:0006936, regulation of muscle contraction GO:0006937,
actin filament organization GO:0007015, regulation of ATP-dependent activity GO:0043462 (IDA for
P07951), myotube differentiation GO:0014902. Apoptosis, autophagy, cell cycle dysregulation and
inflammation are not involved.

**Protein dysfunction.** Gain of function at a protein-protein interface. Molecular functions
annotated to P07951: actin binding GO:0003779 (IDA), actin filament binding GO:0051015, structural
constituent of muscle GO:0008307, protein homodimerization GO:0042803, protein heterodimerization
GO:0046982. There is no misfolding and no aggregation in DA1A; the aggregative phenotypes (nemaline
rods, caps) belong to the hypocontractile branch. Head-to-tail polymerisation of adjacent
tropomyosin dimers is affected by N-terminal alleles such as K7del
([PMID: 23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/)). An alpha/beta heterodimer preference
exists and is disturbed by tropomyosin mutations
([PMID: 15562513](https://pubmed.ncbi.nlm.nih.gov/15562513/)): *"we show that the level of betaTm,
but not alphaTm(fast) protein, is reduced in human patients with mutations in alphaTm(slow) and in
a transgenic mouse model of alphaTm(slow)(Met9Arg) nemaline myopathy."*

**Metabolic changes.** None specific. Sustained low-level contraction would raise resting ATP
consumption, which is inferred and unmeasured in DA1A.

**Immune system.** Not involved. No autoimmunity, immunodeficiency or chronic inflammation.

**Tissue damage mechanisms.** Mechanical and developmental: periarticular fibrosis and capsular
shortening secondary to immobility. No oxidative stress, ischaemia or necrosis mechanism is
established.

**Biochemical abnormality.** Altered actomyosin ATPase regulation, specifically a leftward shift of
the force-pCa relationship. There is no enzyme deficiency, receptor dysfunction or ion channel
defect.

**Epigenetic changes.** None reported for DA1A.

**Molecular profiling.** <i class="fa-solid fa-triangle-exclamation"></i> No DA1A-specific
transcriptomic, proteomic, metabolomic or lipidomic dataset exists in GEO, PRIDE, MetaboLights or
Metabolomics Workbench. Not available. GTEx confirms TPM2 expression is highest in skeletal muscle
and smooth-muscle-rich tissues.

**Advanced technologies.** No single-cell, spatial transcriptomic, multi-omic or CRISPR screen
study of DA1A has been published. Not available.

**Cell types involved.** Skeletal muscle fibre CL:0000188, fast muscle cell CL:0008002, myotube
CL:0002372, fibroblast of connective tissue CL:0000057 (secondary, periarticular remodelling).

---

## 7. Anatomical structures affected

**Organ level.** Primary: skeletal muscle (UBERON:0001134) of the distal limbs, and the synovial
joints (UBERON:0002217) of hands, wrists, feet and ankles. Secondary: tendon (UBERON:0000043),
joint capsule, skin flexion creases, and with time the vertebral column (UBERON:0002412) through
scoliosis and the hip joint (UBERON:0001485) through dysplasia or dislocation. Body systems:
musculoskeletal only. The cardiovascular, nervous, digestive, respiratory and endocrine systems
are not primarily involved. Cardiac muscle is spared because TPM2 is a skeletal and smooth muscle
isoform; cardiac thin filament regulation uses TPM1.

**Specific sites (UBERON).** manus UBERON:0002398, pes UBERON:0002387, digit UBERON:0002544,
interphalangeal joint of manus UBERON:0003695, ankle joint UBERON:0001488, knee UBERON:0001465,
elbow UBERON:0001461, shoulder UBERON:0001467, temporomandibular joint UBERON:0003700 (trismus
branch), limb UBERON:0002101.

**Tissue and cell level.** Striated muscle tissue, specifically fast (type 2) fibres, which carry
the highest beta-tropomyosin content; periarticular dense connective tissue secondarily. Cell
Ontology: CL:0000188 skeletal muscle fiber, CL:0008002 fast muscle cell, CL:0002372 myotube,
CL:0000057 fibroblast of connective tissue.

**Subcellular level (GO cellular component, from UniProt P07951).** muscle thin filament
tropomyosin GO:0005862 (TAS), striated muscle thin filament GO:0005865, actin filament GO:0005884,
actin cytoskeleton GO:0015629, sarcomere GO:0030017, troponin complex GO:0005861 (binding partner),
cytosol GO:0005829.

**Lateralization.** Bilateral, usually symmetric, though asymmetry of severity between limbs
occurs. The hands are more consistently involved than the feet (93.3% against 60.0%).

Whole-body muscle MRI gives an anatomical signature across the TPM2 phenotypes
([PMID: 22980765](https://pubmed.ncbi.nlm.nih.gov/22980765/)): *"most patients with TPM2 mutations
show a predominant involvement of masticatory and distal leg muscles with the other regions
relatively spared. [...] This cephalic-distal MRI pattern is not frequent in other known
myopathies."* <i class="fa-solid fa-microscope"></i> human clinical.

---

## 8. Temporal development

**Onset.** Congenital. The contractile defect operates from fetal life; absence of distal
interphalangeal creases in 11/15 patients shows the fingers were already fixed before creases
normally form, placing onset before the second half of gestation. Detectable by ultrasound from
about 18-24 weeks, the window quoted for the closely related Sheldon-Hall syndrome
([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). Onset pattern is insidious and
prenatal, never acute.

**Progression.** None in the sense of ongoing disease activity. Sheldon-Hall syndrome, which shares
the TPM2 mechanism, is described as follows
([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)): *"Typically, the contractures are
most severe at birth and non-progressive."* The same applies to DA1A. There are no disease stages.
The course is stable and lifelong. Secondary deterioration does occur: scoliosis may progress during
growth, joints may become degenerative and painful in adult life, and corrected clubfeet relapse
(83.3% recurrence in arthrogrypotic feet against 44.6% in idiopathic,
[PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)).

**Patterns.** Spontaneous remission does not occur. Treatment-induced improvement is real: serial
casting corrects the foot deformity in the majority, and hand contractures improve with splinting,
therapy and surgery.

**Critical periods.** <i class="fa-solid fa-clock"></i> The fetal period is the window during which
contractures form, so any disease-modifying pharmacology would have to act prenatally. The
postnatal critical window is the first weeks to months of life, when Ponseti casting is most
effective and the foot is most plastic. A second window is early childhood, before weight-bearing
patterns and bony deformity are established.

---

## 9. Inheritance and population

**Inheritance.** Autosomal dominant (HP:0000006). About half of distal arthrogryposis cases in the
related DA2B are sporadic ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), and de
novo TPM2 variants are reported, for example in multiple pterygium syndrome
([PMID: 32092148](https://pubmed.ncbi.nlm.nih.gov/32092148/)): *"This was confirmed to have arisen
as a de novo event in the two patients with parental samples."* Autosomal recessive TPM2 disease
exists but causes the Escobar variant of multiple pterygium syndrome rather than DA1A
([PMID: 33558124](https://pubmed.ncbi.nlm.nih.gov/33558124/)).

**Penetrance and expressivity.** Penetrance is high, expressivity markedly variable, including
within a single kindred ([PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)). Minimally
affected carriers exist, which is why both parents should be examined before a variant is called
de novo.

**Anticipation.** Not reported and not expected; TPM2 is not a repeat expansion locus.

**Germline mosaicism.** Not specifically documented for TPM2. Standard recurrence counselling for
an apparently de novo dominant variant applies (roughly 1% empirical risk).

**Founder effects, consanguinity, carrier frequency.** No founder variant is known for DA1A.
Consanguinity is relevant only for the recessive Escobar presentation. Carrier frequency is not a
meaningful concept for a dominant condition, and TPM2 is not on carrier screening panels.

### <i class="fa-solid fa-circle-check"></i> Finding 8: derived birth prevalence

No registry reports DA1A directly, so the figure was built by propagating five published
proportions through 400,000 Monte Carlo draws with Jeffreys beta priors and Poisson uncertainty on
case counts. Inputs: fixed talipes equinovarus incidence 1.6 per 1,000 live births and 6/83 of those
being non-syndromal distal arthrogryposis
([PMID: 20306970](https://pubmed.ncbi.nlm.nih.gov/20306970/)): *"There were 17 syndromal cases in
the fixed group (20.8%), 6 cases of non-syndromal distal arthrogryposis (7.2%), and a strong family
history in 12 cases (14.5%)."*; talipes present in 9/15 DA1A patients
([PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)); 48/153 DA kindreds classified DA1 and
14/48 of those solved ([PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/)); TPM2 as one of
four nearly equal gene shares, modelled Dirichlet(1,1,1,1).

| Entity | Median per 100,000 | 95% interval | Equivalent |
|---|---|---|---|
| All distal arthrogryposis | 20.0 | 7.6-46.9 | 1 in 4,995 |
| DA1, all genetic causes | 6.3 | 2.3-15.1 | 1 in 15,988 |
| DA1A with confirmed TPM2 variant | 0.35 | 0.013-1.92 | 1 in 287,000 |

{{figure:plot_8.png|caption=Monte Carlo birth prevalence estimate for distal arthrogryposis and TPM2-confirmed DA1A, propagating five published proportions through 400,000 draws with Jeffreys priors. The interval for TPM2-confirmed DA1A spans two orders of magnitude, dominated by uncertainty in the TPM2 share of solved DA1 kindreds.}}

<i class="fa-solid fa-scale-balanced"></i> Two independent ascertainment routes disagree 2.4-fold.
The Western Australian population register gives arthrogryposis multiplex congenita at 1 in 12,000
(8.3 per 100,000, 95% CI 5.6-11.4) from 30 cases in the 1980-1993 birth cohort
([PMID: 9928642](https://pubmed.ncbi.nlm.nih.gov/9928642/)): *"Thirty cases were identified, giving
a birth prevalence of approximately 1 in 12000."* A 2026 review gives 1 in 3,000-5,000 for AMC
([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)): *"Although individually rare, these
disorders are estimated to affect 1 in 3000-5000 live births."* The clubfoot-derived route (20 per
100,000) exceeds the register route (8.3 per 100,000), which fits under-ascertainment of mild DA1A
in population registers: a child whose only sign is absent finger creases is not referred as having
arthrogryposis, but a clubfoot clinic examines every fixed talipes. For DA2B, no epidemiological
data exist at all ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)):
*"Epidemiological data for the prevalence of SHS are not available, but less than 100 cases have
been reported in the literature."*

The defensible statement for the knowledge base: distal arthrogryposis affects roughly 1 in 3,000
to 1 in 10,000 live births, DA1 is about one third of that, and genetically confirmed TPM2 DA1A is
of the order of 1 in 100,000 to 1 in 1,000,000. Incidence equals birth prevalence, since onset is
congenital.

**Population demographics.** No ethnic group is over-represented. TPM2 DA1A families are reported
from Europe, North America, the Middle East and East Asia, including a Korean R133W family
([PMID: 23678273](https://pubmed.ncbi.nlm.nih.gov/23678273/)) and a Chinese A155T family
([PMID: 31966463](https://pubmed.ncbi.nlm.nih.gov/31966463/)). No geographic clustering of specific
variants. Sex ratio is 1:1, as expected for an autosomal dominant condition; the female
predominance in adult arthrogryposis survey cohorts (72% in
[PMID: 28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/)) reflects survey participation. Age
distribution is lifelong from birth.

---

## 10. Diagnostics

### Clinical criteria and differential diagnosis

DA1A is a clinical diagnosis confirmed genetically. Bamshad criteria
([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)) require congenital contractures of two
or more different body areas, with distal predominance and no primary neurological disease. The
practical pattern: clenched fists with overlapping fingers and ulnar deviation, absent or shallow
distal interphalangeal creases, camptodactyly, foot deformity, normal tone elsewhere, normal
cognition, normal face.

| Condition | Distinguishing feature |
|---|---|
| DA2B (Sheldon-Hall, OMIM 601680) | Craniofacial involvement. All 14 DA2B-specific HPO terms are craniofacial (triangular face, downslanted palpebral fissures, prominent nasolabial fold, wide nasal bridge, micrognathia, mandibular prognathia, high palate, long philtrum); none is annotated to DA1A <i class="fa-solid fa-magnifying-glass"></i> computational, this work |
| DA2A (Freeman-Sheldon, MYH3) | Whistling face, microstomia, deep nasolabial folds |
| DA7 (trismus-pseudocamptodactyly, MYH8 or TPM2 p.Lys7del) | Trismus with pseudocamptodactyly on wrist extension ([PMID: 23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/)) |
| Amyoplasia | Sporadic, symmetric, internally rotated shoulders, extended elbows, midfacial haemangioma; worse casting outcomes ([PMID: 39342344](https://pubmed.ncbi.nlm.nih.gov/39342344/)) |
| Escobar / multiple pterygium syndrome (CHRNG, recessive TPM2) | Pterygia across joints ([PMID: 33558124](https://pubmed.ncbi.nlm.nih.gov/33558124/), [PMID: 32092148](https://pubmed.ncbi.nlm.nih.gov/32092148/)) |
| TPM2 nemaline, cap and core-rod myopathy | Weakness and axial contractures predominate; biopsy shows rods or caps ([PMID: 17434307](https://pubmed.ncbi.nlm.nih.gov/17434307/), [PMID: 22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/)) |
| Isolated idiopathic clubfoot | Hands normal, creases normal, responds to fewer casts ([PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/)) |
| Fetal akinesia deformation sequence / LCCS | Generalised contractures, pulmonary hypoplasia, often lethal ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/), [PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)) |

### Tests

**Laboratory.** Creatine kinase normal to mildly raised. No specific biomarker, no circulating,
metabolic or liquid biopsy marker.

**Imaging.** Plain radiographs of feet and hands for deformity and bony adaptation; ultrasonography
for hip dysplasia. Prenatal ultrasound detects fixed fetal hands and foot position from about 18-24
weeks ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), though routine prenatal
detection of upper limb anomalies is low: 49/703 = 7.0% in a Norwegian registry
([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)), in which *"congenital contractures
(amyoplasia, distal arthrogryposis), reduction deficiencies (transverse, radial, ulnar), and ulnar
polydactyly had the highest detection rates."* Whole-body muscle MRI shows a recognisable
cephalic-distal pattern in TPM2-related disease
([PMID: 22980765](https://pubmed.ncbi.nlm.nih.gov/22980765/)). RadLex: RID10312 (MRI), RID10345
(ultrasound).

**Electrophysiology.** Nerve conduction studies are normal, which is a required negative for the
Bamshad criteria. Needle EMG is normal or shows minimal myopathic change. There is no decrement on
repetitive nerve stimulation in DA1A.

**Biopsy and pathology.** Not required for diagnosis and usually normal or showing non-specific
type 1 fibre predominance in DA1A. Biopsy becomes informative when the phenotype shifts toward the
hypocontractile branch, where nemaline rods, caps of disarranged thin filaments with enlarged Z
discs, cores or fibre-type disproportion appear
([PMID: 17434307](https://pubmed.ncbi.nlm.nih.gov/17434307/),
[PMID: 25079567](https://pubmed.ncbi.nlm.nih.gov/25079567/),
[PMID: 23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/)).

### <i class="fa-solid fa-dna"></i> Genetic testing: recommended approach

1. **Multigene panel** for distal arthrogryposis and congenital myopathy, covering at minimum TPM2,
   TNNI2, TNNT3, MYH3, MYBPC1, TPM3, ACTA1, ECEL1, PIEZO2, MYH8, CHRNG. First-line test.
2. **Exome or genome sequencing** when the panel is negative, which is frequent. Only 56/153 (37%)
   of DA kindreds and 14/48 (29%) of DA1 kindreds receive a molecular diagnosis
   ([PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/)): *"Disease-causing mutations in
   56/153 (37%) kindreds including 14/48 (29%) with DA1 and 42/105 (40%) with DA2B were distributed
   nearly equally across TNNI2, TNNT3, TPM2, and MYH3."* About 50% of arthrogryposis overall remains
   undiagnosed after sequencing ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)):
   *"Around 50% remain undiagnosed following comprehensive prenatal, diagnostic or research"*
   screening. Genome sequencing adds deep intronic and structural variants, which matter for TPM2: a
   homozygous intronic allele causes Escobar syndrome
   ([PMID: 33558124](https://pubmed.ncbi.nlm.nih.gov/33558124/)). Exome sequencing identified a novel
   TPM2 splice-site allele in a congenital myopathy with distal arthrogryposis
   ([PMID: 27726070](https://pubmed.ncbi.nlm.nih.gov/27726070/)).
3. **Targeted single-variant testing** for at-risk relatives once a familial variant is known.
4. **Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion
   testing** have no established role in DA1A and should not be first-line.

**Omics-based diagnostics.** RNA sequencing of muscle can resolve splice variants of uncertain
significance (c.563+1G>T, c.640-1G>A, c.493-2A>G are reported in DA1A) but is not routine.
Proteomics, metabolomics, epigenomics and liquid biopsy are not applicable.

**Screening.** DA1A is not part of any newborn screening programme and should not be: the diagnosis
is visible at birth and there is no presymptomatic treatment. Carrier screening is not applicable.
Cascade testing of relatives of a proband is appropriate, with physical examination of both parents
before declaring a variant de novo.

---

## 11. Outcome and prognosis

### <i class="fa-solid fa-circle-check"></i> Finding 9: adult outcome across 284 patients

| Cohort | n | Findings |
|---|---|---|
| Nouraei 2017 ([PMID: 28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/)) | 177 | >90% four-limb involvement, 35% scoliosis or lordosis, 16% jaw problems, median 9 lifetime surgeries (range 0-70), 75% living independently, graduate degrees about 3x the US rate, SF-36 physical function below norm and other domains at or above norm, back pain 50%, joint pain 60% |
| Luria 2026 ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)) | 42 | Pain in back 60%, wrist 58%, hip 50%, shoulder or elbow 25%; only 2/42 regularly used analgesia; Quick-DASH correlated with both upper and lower limb symptoms (p < 0.05) |
| Dubousset 2015 ([PMID: 26499455](https://pubmed.ncbi.nlm.nih.gov/26499455/)) | 65 | 38 married with 34 children of whom 4 affected; 35 fully self-sufficient, 20 partially, 10 totally dependent; 29 free walkers, 18 permanent wheelchair users; 36 drove a car; 26 required spinal surgery; 38 reached university level |

The Nouraei abstract states the surgical burden directly: *"Participants had an average of nine
(0-70) surgeries at the time of the study."* The Dubousset abstract records family outcome:
*"38 are married and had 34 children with only 4 having arthrogryposis."*

**Survival and mortality.** Life expectancy is normal, and no excess adult mortality is reported in
any of the three cohorts. The 37% mortality in the Western Australian AMC register
([PMID: 9928642](https://pubmed.ncbi.nlm.nih.gov/9928642/)) is attributable to the central nervous
system subgroup: *"Prognosis is worse in cases with serious central nervous system involve"*ment.
Disease-specific mortality for DA1A is effectively zero.

**Quality of life.** SF-36 physical function below population norm, other domains at or above norm.
Pain is common and under-treated ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)):
*"Despite high rates of musculoskeletal pain in the back (60%), hip (50%), shoulder-elbow (25%), and
wrist (58%), only 2 participants reported regularly using pain medication."*
<i class="fa-solid fa-triangle-exclamation"></i> This gap between 50-60% pain prevalence and 4.8%
regular analgesic use is an actionable deficiency in adult follow-up.

**Complications.** Clubfoot relapse, hip dysplasia and dislocation, scoliosis, joint pain,
entrapment neuropathy from altered posture and repeated surgery, and in the trismus branch,
difficulty with oral intake and airway management during anaesthesia.

**Recovery potential.** Contractures do not resolve spontaneously, but function improves
substantially with early casting, splinting, therapy and surgery. Distal arthrogryposis does better
than amyoplasia after Ponseti treatment
([PMID: 39342344](https://pubmed.ncbi.nlm.nih.gov/39342344/)).

**Prognostic factors.** The dominant factor is total contracture load rather than any single joint:
in 42 adults, upper limb Quick-DASH correlated not only with shoulder, elbow and wrist symptoms but
also with hip, knee and foot symptoms (p < 0.05). Diagnosis subtype matters (distal arthrogryposis
better than amyoplasia). Within TPM2, allele class predicts the anatomical pattern (section 6).
There is no validated prognostic biomarker.

**Reproduction.** In the Dubousset cohort, 4 of 34 offspring were affected, far below the 50%
expected for a fully penetrant dominant allele. That cohort was of mixed aetiology (amyoplasia is
sporadic and not heritable) and ascertained adults mild enough to reproduce, so the figure does not
estimate DA1A transmission.

---

## 12. Treatment

### Pharmacotherapy

<i class="fa-solid fa-circle-xmark"></i> No drug is approved for DA1A and no interventional trial is
registered. Pharmacogenomics is not applicable, with one safety caveat: anaesthetic care requires
attention to difficult intubation when trismus is present.

### <i class="fa-solid fa-lightbulb"></i> Finding 12: Ca2+ desensitisation is the mechanistically matched target

Lowering myofilament Ca2+ sensitivity is the rational target for the hypercontractile allele class.
Three preclinical lines support it and one compound points the wrong way.

| Agent or intervention | Evidence type | Result | PMID |
|---|---|---|---|
| W7, troponin Ca2+-sensitivity inhibitor | <i class="fa-solid fa-vial"></i> in vitro, muscle fibres | Restores strong myosin binding at high Ca2+ and stops it at relaxation in the E173A model | [32580284](https://pubmed.ncbi.nlm.nih.gov/32580284/) |
| HcTnI-C27 peptide (troponin I 184-210) | <i class="fa-solid fa-vial"></i> in vitro, skinned fibres | Binds tropomyosin at about 10 µM, lowers Ca2+ sensitivity without reducing maximum force | [33814345](https://pubmed.ncbi.nlm.nih.gov/33814345/) |
| TnI-PP (pseudophosphorylated troponin I) | <i class="fa-solid fa-flask"></i> model organism, mouse | Prevents pathological hypertrophy in the Ca2+-sensitising Tm180 mouse | [24585742](https://pubmed.ncbi.nlm.nih.gov/24585742/) |
| Trifluoperazine (CHEBI:9637) | <i class="fa-solid fa-vial"></i> in vitro plus zebrafish | Raises Ca2+ sensitivity, predicted to worsen hypercontractile TPM2 alleles | [36657606](https://pubmed.ncbi.nlm.nih.gov/36657606/) |
| Anticholinesterase | <i class="fa-solid fa-heart-pulse"></i> human clinical, n = 1 | Benefited a TPM2 cap myopathy patient from the hypocontractile branch | [25127990](https://pubmed.ncbi.nlm.nih.gov/25127990/) |

Direct quotes: *"W7, an inhibitor of troponin Ca2+-sensitivity, restores the increase in the number
of myosin heads strongly bound to F-actin at high Ca2+ and stops their strong binding at relaxation,
suggesting the possibility of using Ca2+-desensitizers to reduce the damaging effect of the E173A
mutation on muscle fibre contractility"*
([PMID: 32580284](https://pubmed.ncbi.nlm.nih.gov/32580284/)); *"When added to skinned muscle
fibers, HcTnI-C27 reduces the Ca2+-sensitivity of activated myofibrils and facilitates relaxation
without decreasing the maximum force production"*
([PMID: 33814345](https://pubmed.ncbi.nlm.nih.gov/33814345/)); *"The development of pathological
hypertrophy did not occur in mice expressing both Tm180 and TnI-PP"*
([PMID: 24585742](https://pubmed.ncbi.nlm.nih.gov/24585742/)); *"TFP increased regulated cardiac
actomyosin activity in vitro and elevated embryonic zebrafish heart rates at effective drug
concentrations"* ([PMID: 36657606](https://pubmed.ncbi.nlm.nih.gov/36657606/)).

<i class="fa-solid fa-triangle-exclamation"></i> The therapeutic window is the problem. Contractures
are established in utero and are fixed connective tissue changes by birth, so a Ca2+ desensitiser
given postnatally cannot undo them; at most it would reduce ongoing muscle stiffness and relapse
after casting. Disease modification would require prenatal dosing, a barrier no current compound has
cleared. Allele class also matters for safety: a desensitiser is predicted to help hypercontractile
alleles and to worsen hypocontractile ones, and an anticholinesterase is predicted to do the
reverse. DA1A is therefore a genotype-stratified therapeutic problem, not a gene-stratified one.
CHEBI anchors: calcium(2+) CHEBI:29108, trifluoperazine CHEBI:9637.

### Gene, cell and RNA therapies

None exist for DA1A. Allele-specific silencing is theoretically attractive for a dominant
gain-of-function allele, since TPM2 tolerates heterozygous loss of function (pLI 5.48e-06), but no
such programme has been reported, and the prenatal timing of contracture formation limits the
achievable benefit.

### <i class="fa-solid fa-circle-check"></i> Finding 5: surgical and interventional treatment

Serial Ponseti casting is first-line for the foot deformity and works, so arthrogryposis is no
longer an indication for primary extensive surgical release. It costs more than in idiopathic
clubfoot.

| Outcome | Distal arthrogryposis | Idiopathic | Statistic | PMID |
|---|---|---|---|---|
| Casts to initial correction | 6.9 ± 2.1 (24 feet) | 4.5 ± 1.2 (219 feet) | difference 2.4 (95% CI 1.5-3.3), Welch t = 5.50, p = 1.07e-05, d = 1.83 | [18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/) |
| Primary correction rate | 13/18 = 72.2% | 312/334 = 93.4% | Fisher OR = 0.18, p = 0.0078, difference -21.2% | [38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/) |
| Recurrence | 83.3% | 44.6% | p = 0.001 | [38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/) |
| Good to excellent after initial cast series | 74% (17 patients, 31 feet) | reference | 23/31 feet still needed major surgery at mean 2.9 ± 2.2 y, 8.9 y follow-up | [39342344](https://pubmed.ncbi.nlm.nih.gov/39342344/) |

{{figure:plot_6.png|caption=Ponseti clubfoot treatment outcomes in distal arthrogryposis against idiopathic clubfoot. Arthrogrypotic feet need 2.4 more casts (Cohen d = 1.83, p = 1.1e-05) and have a 21.2% lower primary correction rate (Fisher OR = 0.18, p = 0.0078), yet casting remains the first-line approach.}}

Source quotes: *"Initial correction was achieved in all clubfeet with a mean of 6.9 +/- 2.1 casts
(95% confidence interval, 5.6 to 8.3 casts), which was significantly greater than the mean of 4.5
+/- 1.2 casts"* ([PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/)); *"In all, 93.4% of
idiopathic and 72.2% of arthrogrypotic patients successfully achieved correction with Ponseti
casting and Achilles tenotomy"* ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/));
*"After the last cast removal within the initial Ponseti cast series, 74% of the clinical results
were good to excellent. However, the clinical outcomes in the patients with AP were significantly
worse"* ([PMID: 39342344](https://pubmed.ncbi.nlm.nih.gov/39342344/)).

Other procedures: percutaneous Achilles tenotomy, soft tissue release, tendon transfer, osteotomy,
hand and thumb reconstruction for the clenched hand and adducted thumb, one-stage release for
neglected vertical talus ([PMID: 31356505](https://pubmed.ncbi.nlm.nih.gov/31356505/)), and
posterior spinal fusion for scoliosis.

### Supportive and rehabilitative care

Early and sustained physiotherapy and occupational therapy, passive stretching from the neonatal
period, static and dynamic splinting, orthoses, adaptive equipment, and pain management in adult
life. In a 23-patient arthrogryposis series, *"The treatment was based on physical therapy and
orthotics in all cases, and improvement was better in the wrist and fingers"*
([PMID: 26141802](https://pubmed.ncbi.nlm.nih.gov/26141802/)).

**NCIT intervention terms.** Physical Therapy NCIT:C15351, Occupational Therapy NCIT:C15347,
Orthopedic Surgery NCIT:C16555, Orthotic Device NCIT:C50125, Pain Management NCIT:C16489, Genetic
Counseling NCIT:C15516.

### Treatment algorithm

```dot
digraph treatment {
  rankdir=LR;
  "Birth\nclinical diagnosis\nexamine parents" -> "Weeks 0-6\nPonseti casting\nhand splinting\nhip ultrasound";
  "Weeks 0-6\nPonseti casting\nhand splinting\nhip ultrasound" -> "Weeks 6-12\nAchilles tenotomy\nfoot abduction brace";
  "Weeks 6-12\nAchilles tenotomy\nfoot abduction brace" -> "Months 3-12\npanel then exome\ngenetic counselling";
  "Months 3-12\npanel then exome\ngenetic counselling" -> "Years 1-5\nrelapse surveillance\nsoft tissue release\nhand reconstruction";
  "Years 1-5\nrelapse surveillance\nsoft tissue release\nhand reconstruction" -> "Adolescence\nscoliosis surveillance\ntransition planning";
  "Adolescence\nscoliosis surveillance\ntransition planning" -> "Adulthood\npain assessment\njoint surveillance\nreproductive counselling";
}
```

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-xmark"></i> Not possible. DA1A is caused by a
germline variant with no environmental trigger, so there is no exposure to avoid, no vaccine and no
behavioural modification.

**Secondary prevention.** Early detection and early intervention. Prenatal ultrasound from 18-24
weeks can identify fixed fetal hands and foot position
([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), allowing delivery planning and
immediate referral. Recognising the diagnosis in the first days of life allows casting to start
while the foot is maximally plastic, which is the single largest determinant of orthopaedic outcome.

**Tertiary prevention.** Foot abduction bracing to prevent clubfoot relapse (all six relapses in the
Boehm series followed brace non-compliance,
[PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/)), hip surveillance to prevent late
dislocation, spinal surveillance through the growth spurt, therapy to preserve range of movement,
and active pain management in adults.

**Genetic screening.** Prenatal diagnosis by chorionic villus sampling or amniocentesis is available
once a familial TPM2 variant is known, as is preimplantation genetic testing for monogenic disease
(PGT-M). Non-invasive prenatal testing for a paternal or de novo variant is technically feasible but
not standard. Population carrier screening is not applicable.

**Genetic counselling.** Autosomal dominant with 50% recurrence for an affected parent; markedly
variable expressivity, so a severely affected child may have a minimally affected parent; both
parents should be examined and ideally tested before calling a variant de novo; empirical recurrence
risk of about 1% for apparently de novo variants because of possible germline mosaicism; normal
cognition and normal life expectancy should be stated explicitly, since families often assume
otherwise.

**Immunization, public health and environmental interventions.** Not applicable.

---

## 14. Other species and natural disease

### <i class="fa-solid fa-circle-check"></i> Finding 7: orthologues and conservation

Orthology assignments were retrieved from the Alliance of Genome Resources API for HGNC:12011 and
sequences aligned globally to P07951 by Needleman-Wunsch (match +2, mismatch -1, gap -3).

| Species | NCBI Taxon | Gene | Database ID | UniProt | Identity to human TPM2 | Methods matched |
|---|---|---|---|---|---|---|
| Homo sapiens | 9606 | TPM2 | NCBI Gene 7169 | P07951 | reference | reference |
| Mus musculus | 10090 | Tpm2 | MGI:98810 | P58774 | 99.6% (283/284) | 8/10, reciprocal best |
| Rattus norvegicus | 10116 | Tpm2 | RGD:1559479 | P58775 | 99.6% | 7/10 |
| Danio rerio | 7955 | tpm2 | ZFIN:ZDB-GENE-040625-114 | Q6IQD7 | 89.1% (253/284) | 5/10 |
| Xenopus tropicalis | 8364 | tpm2 | Xenbase:XB-GENE-6071381 | Q5BKL2 | 77.1% | 6/10 |
| Caenorhabditis elegans | 6239 | lev-11 | WB:WBGene00002978 | Q22866 | 54.6% | 7/10 |
| Drosophila melanogaster | 7227 | Tm2 | FB:FBgn0004117 | P09491 | 47.9% | 6/10 |
| Saccharomyces cerevisiae | 559292 | TPM1 | SGD:S000005023 | P17536 | 31.7% | 2/10 |

All 25 DA1A-associated residues are identical to human in mouse, rat and zebrafish. Identity at DA1A
positions exceeds background identity in every species tested.

| Species | DA1A residue identity | Background identity | OR | p |
|---|---|---|---|---|
| Danio rerio | 100% | 88.0% | infinite | 0.048 |
| Caenorhabditis elegans | 76.0% | 52.5% | 2.86 | 0.019 |
| Drosophila melanogaster | 68.0% | 45.9% | 2.50 | 0.028 |
| Xenopus tropicalis | 88.0% | 76.1% | 2.31 | 0.13 |
| Saccharomyces cerevisiae | 40.0% | 30.9% | 1.49 | 0.24 |

{{figure:plot_7.png|caption=Evolutionary conservation of DA1A-associated TPM2 residues across eight species. All 25 positions are invariant through zebrafish. Identity at DA1A positions exceeds background in every species tested, though no individual p-value survives Bonferroni correction at 0.05/7 = 0.0071.}}

<i class="fa-solid fa-triangle-exclamation"></i> Seven tests were run and no individual p-value
survives Bonferroni correction at 0.0071. The consistent direction across all seven species is the
stronger signal. A caveat for variant interpretation follows: conservation does not discriminate
DA1A alleles from TPM2 nemaline or cap myopathy alleles, because both classes occupy the same
conserved regions. The discriminator is heptad position and assay direction, not conservation score.

### Natural disease and comparative pathology

<i class="fa-solid fa-circle-xmark"></i> No naturally occurring TPM2 distal arthrogryposis is
recorded in OMIA for any domestic or companion animal species, and no VBO breed term applies.
Congenital arthrogryposis is common and economically important in cattle, sheep and pigs, but the
recognised causes are different: Akabane, Schmallenberg, bluetongue and Japanese encephalitis virus
infection of the fetus ([PMID: 41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/), in which
*"Arthrogryposis, scoliosis, and kyphosis were observed in a small subset of the cases, which had
myelodysplasia"*), lupine alkaloid ingestion, and genes other than TPM2. Veterinary relevance of
TPM2 specifically is nil.

The contracture phenotype produced in model organisms by TPM2 disease alleles (section 15) is
muscle-intrinsic and developmental in every species, matching human DA1A. No species develops the
human craniofacial variant.

**Transmission.** Not applicable. DA1A has no zoonotic potential and no cross-species
susceptibility; it is a germline Mendelian condition.

---

## 15. Model organisms

### Available systems

- *Drosophila melanogaster* (Tm2, FBgn0004117), *Danio rerio* (tpm2, ZDB-GENE-040625-114) and
  mammalian myotube culture have been used to test human TPM2 disease alleles by overexpression
  ([PMID: 35579956](https://pubmed.ncbi.nlm.nih.gov/35579956/)): *"we expressed a series of
  dominant, pathogenic TPM2 variants in Drosophila embryos and found 4 variants significantly
  affected muscle development and muscle function. Transient overexpression of the 4 variants also
  disrupted the morphogenesis of mouse myotubes in vitro and negatively affected zebrafish muscle
  development in vivo."* The same study reported that *"The consistency of musculoskeletal phenotypes
  in our assays correlated with the severity of clinical phenotypes observed in our patients with
  DA."* <i class="fa-solid fa-flask"></i> model organism.
- Zebrafish expression of the p.K7del allele
  ([PMID: 23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/)): *"p.K7del β-tropomyosin fails to
  localize properly within the thin filament compartment and its expression alters sarcomere length,
  suggesting that the mutation interferes with head-to-tail β-tropomyosin polymerization and with
  overall sarcomeric structure."*
- Transgenic mouse carrying the Ca2+-sensitising alpha-tropomyosin E180G allele (Tm180), used to
  prove that lowering myofilament Ca2+ sensitivity prevents the gain-of-function phenotype
  ([PMID: 24585742](https://pubmed.ncbi.nlm.nih.gov/24585742/)). This models the mechanism class, in
  cardiac muscle, rather than DA1A itself.
- Transgenic mouse expressing alpha-tropomyosin(slow) Met9Arg, which showed that tropomyosin
  mutations perturb isoform levels and dimer preference
  ([PMID: 15562513](https://pubmed.ncbi.nlm.nih.gov/15562513/)).
- Human and mouse tissue culture of beta-tropomyosin mutants
  ([PMID: 24039757](https://pubmed.ncbi.nlm.nih.gov/24039757/)): *"The K49del-β-TM(EGFP) and
  E122K-β-TM(EGFP) mutants induced the formation of rod-like structures in human cells."*
- Reconstituted thin filament systems: actin cosedimentation, in vitro motility and actomyosin
  ATPase with recombinant mutant beta-tropomyosin, which established the hypercontractile against
  hypocontractile classification
  ([PMID: 22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/),
  [PMID: 33919826](https://pubmed.ncbi.nlm.nih.gov/33919826/),
  [PMID: 38156416](https://pubmed.ncbi.nlm.nih.gov/38156416/),
  [PMID: 40657867](https://pubmed.ncbi.nlm.nih.gov/40657867/)).
- Skinned muscle fibre and ghost fibre preparations for force-pCa and polarised fluorescence
  measurement ([PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/),
  [PMID: 32580284](https://pubmed.ncbi.nlm.nih.gov/32580284/),
  [PMID: 33814345](https://pubmed.ncbi.nlm.nih.gov/33814345/)).
- Chicken embryo for developmental tropomyosin isoform expression
  ([PMID: 30255988](https://pubmed.ncbi.nlm.nih.gov/30255988/)).

### Genetic model types and the principal gap

Knockout, knock-in, transgenic, conditional and humanised lines are technically available for mouse
Tpm2 through MGI, IMPC, KOMP, IMSR, EMMA and MMRRC, and for zebrafish through ZFIN.

<i class="fa-solid fa-triangle-exclamation"></i> **No published knock-in mouse or zebrafish carries
a human DA1A TPM2 allele at the endogenous locus.** This is the single largest gap in the model
resources for this disease. All existing work uses overexpression of mutant protein, which inflates
the mutant-to-wild-type ratio above the 50% present in patients.

### Phenotype recapitulation and limitations

Overexpression models reproduce the molecular phenotype (increased Ca2+ sensitivity, altered actin
affinity, abnormal myofibrillar organisation) and impaired muscle development. They do not reproduce
the human clinical readout, fixed distal limb contractures present at birth. Mouse and zebrafish limb
and fin anatomy and fetal movement patterns differ enough from human hands and feet that the clinical
endpoint may not be modellable; the sarcomeric endpoint clearly is. Other limitations: no cardiac
phenotype to measure, since TPM2 is not the cardiac isoform; no validated joint contracture readout;
unquantified genetic background effects.

### Applications and resources

Testing whether a novel TPM2 variant is hypercontractile or hypocontractile (the classification that
determines both diagnosis and rational therapy); screening Ca2+ desensitising compounds; studying
thin filament assembly and tropomyosin isoform competition. Because all 25 DA1A residues are
conserved in zebrafish, zebrafish tpm2 is the cheapest vertebrate system in which to knock in the
exact human allele.

Resources: MGI (mouse), RGD (rat), ZFIN (zebrafish), FlyBase (Drosophila), WormBase (C. elegans),
SGD (yeast), Alliance of Genome Resources (integrated), IMPC, KOMP, IMSR, EMMA, MMRRC (mouse lines),
Cellosaurus and ATCC (cell lines).

---

## Mechanistic model: one gene, two opposite diseases

The synthesis that holds the 13 findings together is that TPM2 disease is defined by the *direction*
in which an allele pushes myofilament Ca2+ sensitivity, and that direction is predictable from where
the residue sits on the coiled coil.

| Property | Hypercontractile class (DA1A) | Hypocontractile class (myopathy) |
|---|---|---|
| Example alleles | K7del, D20H, K49del, R91G, E97K, E139del, K168E, E181K | E41K, Q93H, R133W, Q147P, N202K |
| Myofilament Ca2+ sensitivity | <i class="fa-solid fa-arrow-trend-up"></i> increased | <i class="fa-solid fa-arrow-trend-down"></i> decreased |
| Tropomyosin azimuthal position | near open, strong myosin binding at low Ca2+ | frozen near blocked or closed |
| Limb joint contractures | 18/19 = 94.7% | 2/22 = 9.1% |
| Axial contractures | 7/19 = 36.8% | 19/22 = 86.4% |
| Jaw contractures | 6/19 = 31.6% | 1/22 = 4.5% |
| Muscle biopsy | normal or non-specific | nemaline rods, caps, cores, fibre-type disproportion |
| Predicted drug direction | Ca2+ desensitiser (W7, HcTnI-C27) | myosin activator or anticholinesterase |
| Contraindicated | trifluoperazine | Ca2+ desensitiser |

The mechanistic evidence for the two directions is explicit in the literature. For the two poles
within one protein: *"In conclusion, the hypo- and hypercontractile phenotypes associated with
mutations Q93H and E97K in Tpm2.2 are caused by defects in Ca2+-dependent regulation of actin-myosin
interactions"* ([PMID: 33919826](https://pubmed.ncbi.nlm.nih.gov/33919826/)). For the structural
basis of gain of function: *"we identified four tropomyosin motifs interacting with Asp25 (K6-K7,
K48-K49, R90-R91 and R167-K168) and three E-E/D-K/R motifs interacting with Lys326 (E139, E181 and
E218), and we predicted that the known skeletal myopathy mutations ΔK7, ΔK49, R91G, ΔE139, K168E and
E181K would cause a gain of function. Tests by an in vitro motility assay confirmed that these
mutations increased Ca(2+) sensitivity"*
([PMID: 23886664](https://pubmed.ncbi.nlm.nih.gov/23886664/)). Six of those seven predicted
gain-of-function residues are in the DA1A set, and the heptad analysis performed here places them on
the exposed f/g face.

### <i class="fa-solid fa-circle-check"></i> Finding 13: fetal akinesia is the shared final pathway

DA1A sits inside a larger convergent architecture. More than 400 genes cause arthrogryposis, and
about 40% of presentations come from the extended motor unit
([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)): *"Variants in more than >400 genes
are known to cause AMC, and it is increasingly recognized that variants in genes encoding critical
components (including ventral horn cell, peripheral nerve, neuromuscular junction, skeletal muscle)
of the extended motor unit underlie ∼40% of presentations."* TPM2 occupies the skeletal muscle node
of that topography. The convergence is on reduced fetal movement, whatever the upstream lesion
([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). What makes DA1A distinctive within
the group is that the reduction in movement is local, confined to the distal limbs, which is why the
contractures are distal and the lungs, brain and life expectancy are spared.

---

## Evidence base

### Papers that establish the mechanism

| PMID | Contribution | Evidence type |
|---|---|---|
| [24692096](https://pubmed.ncbi.nlm.nih.gov/24692096/) | Mutation update on 93 TPM2/TPM3 families. Supplies the hypercontractile and non-hypercontractile counts used for the OR 180 stratification, the in silico prediction that mutations affect actin association, and the observation that DA occurs only in the TPM2 group | in vitro plus human clinical |
| [23886664](https://pubmed.ncbi.nlm.nih.gov/23886664/) | Defines the electrostatic actin-tropomyosin motifs and predicts, then confirms by motility assay, gain of function for ΔK7, ΔK49, R91G, ΔE139, K168E, E181K | in vitro |
| [29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/) | Shows R91G tropomyosin sits near the open position, permitting strong myosin binding at low Ca2+ | in vitro |
| [33919826](https://pubmed.ncbi.nlm.nih.gov/33919826/) | Q93H and E97K, neighbouring residues, produce opposite contractile phenotypes through the same Ca2+ regulation mechanism | in vitro |
| [22084935](https://pubmed.ncbi.nlm.nih.gov/22084935/) | Maps TPM2 disease residues to actin-binding regions and separates affinity defects from Ca2+ activation defects | in vitro |
| [23413262](https://pubmed.ncbi.nlm.nih.gov/23413262/) | K7del: computational prediction plus zebrafish modelling; links one allele to trismus-pseudocamptodactyly | in vitro plus model organism |
| [33558124](https://pubmed.ncbi.nlm.nih.gov/33558124/) | Healthy heterozygous parents of a TPM2 splice-null proband, the clinical counterpart of the gnomAD constraint result | human clinical |
| [15562513](https://pubmed.ncbi.nlm.nih.gov/15562513/) | Tropomyosin mutations perturb alpha/beta isoform levels, showing the dimer partner matters | model organism plus human |

### Papers that establish the clinical picture

| PMID | Contribution |
|---|---|
| [8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/) | Strict definition and diagnostic criteria for the distal arthrogryposes |
| [8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/) | The 15-member DA1A kindred: all phenotype frequencies and the variable expressivity statement |
| [23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/) | 153 DA kindreds: 37% molecular yield, equal gene shares, same allele giving DA1 or DA2B |
| [22980765](https://pubmed.ncbi.nlm.nih.gov/22980765/) | Cephalic-distal whole-body MRI pattern across TPM2 phenotypes |
| [28374968](https://pubmed.ncbi.nlm.nih.gov/28374968/), [40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/), [26499455](https://pubmed.ncbi.nlm.nih.gov/26499455/) | Adult outcome in 284 patients: surgeries, pain, independence, SF-36 |
| [18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/), [38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/), [39342344](https://pubmed.ncbi.nlm.nih.gov/39342344/) | Ponseti casting outcomes against idiopathic clubfoot and against amyoplasia |
| [9928642](https://pubmed.ncbi.nlm.nih.gov/9928642/), [20306970](https://pubmed.ncbi.nlm.nih.gov/20306970/), [42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/) | Epidemiological anchors for the prevalence cascade |
| [40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/) | Extended motor unit topography, more than 400 AMC genes, about 50% undiagnosed |
| [19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) | Sheldon-Hall syndrome: non-progressive course, prenatal detection window, absence of prevalence data |

### <i class="fa-solid fa-scale-balanced"></i> Where papers conflict

Two ascertainment routes for prevalence disagree 2.4-fold
([PMID: 20306970](https://pubmed.ncbi.nlm.nih.gov/20306970/) clubfoot clinic against
[PMID: 9928642](https://pubmed.ncbi.nlm.nih.gov/9928642/) population register). The clubfoot-derived
route is higher, which fits under-ascertainment of mild DA1A in registers rather than an arithmetic
error in either source.

One study reports *"no relation between the types or locations of TPM2 mutations and the clinical
characteristics"* ([PMID: 30285720](https://pubmed.ncbi.nlm.nih.gov/30285720/)), and a review of
TPM2-associated myopathies states that *"There is no clear relation between the type of mutation or
the localisation of the mutated residue in the β-tropomyosin molecule and the clinical and
morphological phenotype"* ([PMID: 22749895](https://pubmed.ncbi.nlm.nih.gov/22749895/)). The heptad
and Ca2+-sensitivity results here do not contradict these statements at the level they were made,
which is linear sequence position and mutation type. The structural axis that does separate the
classes is heptad face (buried a/d against exposed f/g) combined with the measured direction of Ca2+
sensitivity, neither of which is visible from a linear mutation map.

---

## Supported and refuted hypotheses

### <i class="fa-solid fa-circle-check"></i> Supported

1. **DA1A is caused by a gain of function or dominant negative TPM2 allele, not by
   haploinsufficiency.** gnomAD constraint (pLI 5.48e-06, o/e LoF 0.634; o/e missense 0.526,
   mis_z 3.806) plus variant spectrum (68.2% non-truncating for TPM2 against 3.9% for NF1, Fisher
   OR 52.4, p = 2.3e-27), corroborated by clinically normal heterozygous carriers of a TPM2
   splice-null allele.
2. **DA1A variants target the actin-binding interface.** Charged residue enrichment (69.6% against
   47.2%, binomial p = 0.026) plus heptad position (64.0% at f/g against 30.2% of population
   missense, OR 4.11, p = 0.0014).
3. **Ca2+ sensitisation determines the anatomical distribution of contractures.** OR 180 (adjusted
   p = 5.2e-08) for limb joint contractures with hypercontractile alleles, reversing to OR 0.092
   (adjusted p = 0.0021) for axial contractures.
4. **DA1A residues are conserved across the vertebrate lineage to a degree that permits exact allele
   modelling in zebrafish.** 25/25 identity in mouse, rat and zebrafish.
5. **Craniofacial features separate DA1A from DA2B operationally.** All 14 DA2B-specific HPO terms
   are craniofacial; none is annotated to DA1A.

### <i class="fa-solid fa-circle-xmark"></i> Refuted

1. **That DA1A alleles destabilise the tropomyosin coiled coil.** Only 1/25 DA1A residues sits at a
   buried a or d heptad position, against 28.9% of the protein (OR 0.092, p = 0.0022) and 27.8% of
   population missense (OR 0.108, p = 0.011).
2. **That DA1 and DA2B are distinct genetic entities.** The same TPM2, TNNI2 and TNNT3 alleles
   produce DA1 in some families and DA2B in others
   ([PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/)).
3. **That arthrogryposis carries high mortality.** The 37% register mortality
   ([PMID: 9928642](https://pubmed.ncbi.nlm.nih.gov/9928642/)) is attributable to the central nervous
   system subgroup; adult DA cohorts show no excess mortality.
4. **That environmental exposure contributes to DA1A.** No supporting evidence in any toxicological
   or infectious source; extrinsic causes apply only to phenocopies.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No patient-level data.** No DA1A-specific dataset
was available. Every quantitative result here is derived from public databases or recomputed from
published summary statistics.

<i class="fa-solid fa-triangle-exclamation"></i> **Epidemiology is a chained estimate.** Five
proportions are multiplied, the interval spans two orders of magnitude, and the two ascertainment
routes disagree 2.4-fold. The dominant source of uncertainty is the TPM2 share of solved DA1
kindreds, modelled as a flat Dirichlet because the source states only that the four genes contribute
"nearly equally".

<i class="fa-solid fa-triangle-exclamation"></i> **The Ca2+ stratification pools two genes.** The 41
patients combine TPM2 and TPM3 carriers, and the hypercontractile classification rests on assays
performed in different laboratories with different methods and different temperatures. Arrhenius
analysis of E181K shows temperature dependence strong enough to change direction below 30 °C
([PMID: 40657867](https://pubmed.ncbi.nlm.nih.gov/40657867/)), so a single assay temperature can
mislead.

<i class="fa-solid fa-triangle-exclamation"></i> **Publication bias in the allele set.** The 25
residues were assembled from ClinVar plus the literature and are biased toward severe and recurrent
alleles. Mild DA1A alleles that never reach a clinic are missing by construction.

<i class="fa-solid fa-triangle-exclamation"></i> **Multiple testing in the conservation analysis.**
Seven Fisher tests, none surviving Bonferroni correction at 0.0071. Only the consistent direction
across species supports the claim.

<i class="fa-solid fa-triangle-exclamation"></i> **Adult outcome cohorts are not genotyped** and mix
distal arthrogryposis with amyoplasia, so the surgery counts, pain rates and independence figures are
upper-bound estimates of burden for DA1A specifically.

<i class="fa-solid fa-circle-question"></i> **Steps 6 to 9 of the causal chain are inferred.** No
fetal muscle measurement exists in human DA1A, and no histological study of periarticular tissue in a
TPM2 patient has been published. The link from raised Ca2+ sensitivity to fixed contracture rests on
association (OR 180) plus mechanistic plausibility, not on direct observation of a fetal muscle
holding a joint.

<i class="fa-solid fa-circle-question"></i> **Expressivity is unexplained.** One allele gives a
severe clenched hand in one relative and only subtle crease abnormality in another. No modifier
locus, epigenetic mark or environmental factor accounts for this.

---

## Proposed follow-up experiments

1. <i class="fa-solid fa-flask"></i> **Endogenous knock-in of a single human DA1A allele** in
   zebrafish tpm2 (all 25 residues are conserved, so the codon is unambiguous), read out as fetal and
   larval fin and trunk movement, joint position and force-pCa. This converts steps 6 to 9 of the
   causal chain from inference to demonstration and replaces the current overexpression models, which
   inflate the mutant-to-wild-type ratio above the 50% present in patients.
2. <i class="fa-solid fa-vial"></i> **Systematic force-pCa assay across all 25 DA1A alleles** in one
   laboratory at one physiological temperature, using alpha/beta heterodimers rather than
   beta-homodimers, since the heterodimer properties differ from the homodimer
   ([PMID: 30545627](https://pubmed.ncbi.nlm.nih.gov/30545627/)). This would turn the
   hypercontractile and hypocontractile split into a usable ACMG PS3 resource and would test the
   prediction made here that f/g heptad position predicts the hypercontractile direction.
3. <i class="fa-solid fa-dna"></i> **Prospective test of the heptad prior** on an independent set of
   TPM2 variants of uncertain significance: classify each by heptad position first, then assay. If
   the prior holds, a/d variants should assay hypocontractile and f/g variants hypercontractile.
4. <i class="fa-solid fa-chart-line"></i> **A genotyped distal arthrogryposis registry** recording
   Ponseti cast counts, relapse, Quick-DASH, pain scores and surgery counts by allele. This is the
   only way to replace the current allele-blind adult outcome data with allele-level prognosis, and
   it would also resolve the 2.4-fold prevalence disagreement by direct counting.
5. <i class="fa-solid fa-pills"></i> **Fetal safety and pharmacokinetic profiling of a Ca2+
   desensitiser.** Disease modification requires prenatal dosing because contractures are fixed by
   birth. No current compound (W7, HcTnI-C27) has an established fetal safety profile. This is the
   rate limiting step for any therapy, and until it is addressed, Ca2+ desensitisers can only be
   tested for the secondary endpoints of postnatal stiffness and casting relapse.
6. <i class="fa-solid fa-microscope"></i> **Histology of periarticular tissue** from a DA1A surgical
   specimen taken at soft tissue release, compared with idiopathic clubfoot tissue, to test whether
   step 9 (capsular and connective tissue remodelling) differs quantitatively from the remodelling
   seen in non-genetic fixed deformity.
7. <i class="fa-solid fa-book-open"></i> **A pain management audit in adult arthrogryposis clinics.**
   Pain prevalence of 50-60% against 4.8% regular analgesic use
   ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)) is a gap that can be closed with
   existing treatment, without any new biology.

---

## Reference list (PMIDs cited)

8923935, 8923936, 9928642, 15562513, 17434307, 18594099, 19309503, 20306970, 22084935, 22749895,
22980765, 23401156, 23413262, 23678273, 23886664, 24039757, 24585742, 24692096, 25079567, 25127990,
26141802, 26499455, 27726070, 28374968, 29097206, 30255988, 30285720, 30545627, 31356505, 31966463,
32092148, 32580284, 33558124, 33814345, 33919826, 35579956, 36657606, 38156416, 38689454, 39342344,
40356365, 40657867, 40823691, 41738435, 42353834, 42770475


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Distal_Arthrogryposis_Type_1A-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 46 |
| On topic | 20 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:36657606` (4 mentions) - Increasing the calcium sensitivity of muscle using trifluoperazine-induced manipulations in silico, in vitro and in vivo systems.
  - shared terms: disease, muscle

Weighed against this report's own most characteristic terms: `tpm2`, `da1a`, `class`, `fa-solid`, `allele`, `distal`, `contracture`, `variant`, `arthrogryposis`, `patient`, `disease`, `ca2`, `residue`, `human`, `position`, `phenotype`, `gene`, `muscle`, `mutation`, `joint`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 87 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Terms whose name was checked | 16 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 9 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007157` (3 mentions) - the report calls it "MONDO"; MONDO calls it **arthrogryposis, distal, type 1A**
- `DOID:0111597` (2 mentions) - the report calls it "DOID"; DOID calls it **distal arthrogryposis type 1A**
- `MEDGEN:1887579` (2 mentions) - the report calls it "MedGen"; MEDGEN calls it **Acute abdomen**
- `HP:0000407` (1 mention) - the report calls it "very rare"; HP calls it **Sensorineural hearing impairment**
- `GO:0003779` (1 mention) - the report calls it "IDA"; GO calls it **actin binding**
- `CL:0000057` (2 mentions) - the report calls it "secondary, periarticular remodelling"; CL calls it **fibroblast**
- `GO:0005862` (1 mention) - the report calls it "TAS"; GO calls it **muscle thin filament tropomyosin**
- `GO:0005861` (1 mention) - the report calls it "binding partner"; GO calls it **troponin complex**
- `CHEBI:9637` (2 mentions) - the report calls it "Trifluoperazine"; CHEBI calls it **torasemide**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001193` (1 mention) - the report calls it "Ulnar deviation of the hand"; HP calls it **Ulnar deviation of the hand or of fingers of the hand**
- `HP:0001838` (1 mention) - the report calls it "Rocker bottom foot (vertical talus)"; HP calls it **Rocker bottom foot**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `ORPHA`, `SCTID`, `UMLS`, `MGI`, `RGD`, `SGD`.