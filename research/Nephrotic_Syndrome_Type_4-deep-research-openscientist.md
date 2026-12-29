---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T03:07:22.460885'
end_time: '2026-12-11T04:03:46.101958'
duration_seconds: 3383.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nephrotic Syndrome Type 4
  mondo_id: MONDO:0009733
  category: Mendelian
  causal_genes: WT1
  omim_id: OMIM:256370
  synonyms: WT1 nephrotic syndrome; congenital nephrotic syndrome - diffuse mesangial
    sclerosis; nephrotic syndrome caused by mutation in WT1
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
provider_job_id: b389c334-c691-4871-8983-01d145e2b7c4
provider_job_url: https://www.openscientist.io/job/b389c334-c691-4871-8983-01d145e2b7c4
run_metadata:
  job_id: b389c334-c691-4871-8983-01d145e2b7c4
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 44
reference_validation:
  total_references: 67
  verified: 67
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 67
  on_topic: 48
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 37
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:256370
  - ORPHA:220
  - ORPHA:347
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
artifacts:
- filename: final_report.html
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_2.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_wt1_clinvar_plp.csv
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_wt1_clinvar_plp.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist wt1 clinvar plp
- filename: provenance_wt1_clinvar_plp_classified.csv
  path: Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_wt1_clinvar_plp_classified.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist wt1 clinvar plp classified
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nephrotic Syndrome Type 4
- **MONDO ID:** MONDO:0009733 (if available)
- **Causal gene(s):** WT1
- **OMIM:** OMIM:256370
- **Synonyms:** WT1 nephrotic syndrome; congenital nephrotic syndrome - diffuse mesangial sclerosis; nephrotic syndrome caused by mutation in WT1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nephrotic Syndrome Type 4** covering all of the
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

# Nephrotic syndrome type 4 (MONDO:0009733, WT1): disease characteristics report

## Summary

Nephrotic syndrome type 4 (MONDO:0009733, OMIM:256370) is caused by heterozygous, usually de novo, variants in **WT1** (HGNC:12796), the Wilms tumour 1 gene at 11p13 encoding a four-C2H2-zinc-finger transcription factor (UniProt P19544, NCBI Gene 7490, Ensembl ENSG00000184937). The disease presents as steroid-resistant nephrotic syndrome in the first months to first few years of life, with diffuse mesangial sclerosis on biopsy and progression to kidney failure. Curated HPO annotations for OMIM:256370 give nephrotic syndrome in 24/24 annotated patients, diffuse mesangial sclerosis in 20/20, and stage 5 chronic kidney disease in 18/19. In a Chinese multicentre registry, end-stage kidney disease developed in 20 of 33 WT1 patients at a median age of 4.3 years ([PMID: 32891756](https://pubmed.ncbi.nlm.nih.gov/32891756/)).

Three classes of WT1 lesion give three renal phenotypes. Zinc-finger missense variants act as dominant negatives and produce diffuse mesangial sclerosis: analysis of 226 ClinVar germline pathogenic/likely-pathogenic WT1 records showed 46 of 56 missense variants (82.1%) fall inside zinc fingers 1 to 4, which occupy 22.4% of the protein (one-sided binomial p = 4.2e-21), and the diffuse mesangial sclerosis trait is enriched 7.8-fold in that class (Fisher OR 7.77, q = 2.0e-5) while being depleted 8-fold among truncating alleles (OR 0.123, q = 6.1e-6). Intron 9 donor-site variants (c.1447+1 to +6, NM_024426.6) shift the +KTS/-KTS isoform ratio from 1:0.85 in wild-type kidney to 1:3.2-1:3.5 in patients and produce focal segmental glomerulosclerosis with 46,XY gonadal dysgenesis and a median age at kidney failure of 16 years ([PMID: 34622098](https://pubmed.ncbi.nlm.nih.gov/34622098/)). Truncating and whole-gene deletion alleles act through haploinsufficiency and present mainly with Wilms tumour and WAGR.

The mechanism is cell-autonomous failure of the podocyte transcriptional programme. WT1 directly binds almost half of podocyte-specific genes ([PMID: 25993318](https://pubmed.ncbi.nlm.nih.gov/25993318/)) including NPHS1 ([PMID: 15579507](https://pubmed.ncbi.nlm.nih.gov/15579507/)). In the Wt1(+/R394W) knock-in mouse, kidney development is normal and 100% of male heterozygotes become proteinuric and glomerulosclerotic by 4 months on an MF1 but not a B6/129 background ([PMID: 15509792](https://pubmed.ncbi.nlm.nih.gov/15509792/)), and single-cell transcriptomics places podocyte dysregulation with loss of Vegfa and Nrp1 upstream of glomerular endothelial loss, a sequence also seen in human WT1 biopsies ([PMID: 39177649](https://pubmed.ncbi.nlm.nih.gov/39177649/)). This mechanism explains the treatment data: cyclosporin A gives complete remission in 68% of non-genetic steroid-resistant nephrotic syndrome and in 0% of genetic cases, with end-stage kidney disease in 29% versus 71% at a mean 8.6 years ([PMID: 20798252](https://pubmed.ncbi.nlm.nih.gov/20798252/)). No interventional clinical trial targets WT1 nephropathy. Kidney transplantation is the definitive treatment and recurrence is rare because the lesion is intrinsic to the recipient's own podocytes.

---

## Key findings

### 1. Pathogenic WT1 missense variants cluster in the zinc fingers, truncating variants do not

<i class="fa-dna"></i> Of 226 ClinVar germline pathogenic/likely-pathogenic WT1 records, 46 of 56 missense records (82.1%) fall inside zinc fingers 1 to 4, which span residues 391-506 of NP_077744.3 and occupy 22.4% of the protein. The one-sided binomial p value is 4.2e-21. Only 15 of 105 truncating records (14.3%, frameshift plus nonsense) fall in that window. The variant class breakdown is 64 frameshift, 56 missense, 42 nonsense, 22 large copy-number or whole-gene deletion, 21 small indel and 20 splice-site. Seven distinct intron 9 donor variants are pathogenic or likely pathogenic: c.1447+1G>A, +2T>G, +2T>C, +4C>T, +5G>A, +5G>T and +6T>A.

Numbering matters here, and getting it wrong moves every variant by 68 residues. The classic 449-amino-acid isoform (UniProt P19544) plus 68 gives the ClinVar reference protein NP_077744.3 (517 aa), so the hotspot arginines R362, R390 and R394 of the older literature are p.Arg430, p.Arg458 and p.Arg462 in ClinVar.

The positional split matches the clinical split in time. Across 117 WT1 germline cases, the earliest onset was in patients with truncating variants (12 months, 66 patients), then missense (18 months, 30 patients), then deletions (22 months, 21 patients) ([PMID: 15150775](https://pubmed.ncbi.nlm.nih.gov/15150775/)).

{{figure:plot_3.png|caption=WT1 pathogenic variant architecture. Missense variants concentrate in the four C2H2 zinc fingers while frameshift, nonsense and deletion alleles are spread across the gene.}}

{{figure:plot_2.png|caption=ClinVar WT1 pathogenic variants mapped onto zinc-finger coordinates in NP_077744.3 numbering, with the positional enrichment test. 82.1% of missense variants lie in a region covering 22.4% of the protein, one-sided binomial p = 4.2e-21.}}

{{figure:plot_1.png|caption=Positional distribution of WT1 pathogenic variants against the zinc-finger domains, with the variant class breakdown across 226 ClinVar records.}}

### 2. WT1 is among the most loss-of-function-intolerant genes in the genome, and pathogenic alleles are absent from controls

gnomAD v4 gives pLI = 1.00 for WT1, with 8 observed loss-of-function alleles against 60.8 expected (o/e = 0.132, 90% CI 0.077-0.237, LoF z = 5.75). Missense constraint is moderate (o/e = 0.798, z = 2.30) and the synonymous z of -0.52 rules out a coverage artefact. Of 177 ClinVar pathogenic/likely-pathogenic WT1 variants present in the gnomAD mirror, 166 (93.8%) have zero observed alleles in roughly 730,000 chromosomes. The highest frequency reached by any pathogenic or likely-pathogenic variant is 1.21e-4 (p.His474Tyr, 88 of 728,788 alleles, a likely-pathogenic call that merits re-review). Only 4 of 56 pathogenic missense variants are seen at all.

Two consequences follow for variant interpretation. ACMG criterion PM2 (absent from controls) applies to nearly every candidate WT1 variant and therefore carries almost no discriminating power, while PM1 applied to ZF1-ZF4 is informative. The combination of moderate missense constraint with strong positional clustering says that only the subset of missense substitutions corrupting DNA binding is pathogenic, which is why 873 WT1 missense variants currently sit in ClinVar as uncertain significance.

{{figure:plot_4.png|caption=Population frequency of pathogenic WT1 alleles in gnomAD against curated HPO phenotype frequencies for nephrotic syndrome type 4. 93.8% of pathogenic variants have zero observed alleles among roughly 730,000 control chromosomes.}}

### 3. The diffuse mesangial sclerosis trait attaches to zinc-finger missense alleles and is depleted among truncating alleles

<i class="fa-chart-column"></i> Classifying the 226 ClinVar records by lesion type (zinc-finger missense n = 38, intron 9 KTS splice n = 7, truncating or copy-number n = 149, missense outside the fingers n = 18, other splice n = 13), the proportion whose trait set includes nephrotic syndrome type 4 or diffuse mesangial sclerosis is 42.1% (16/38) for zinc-finger missense, 42.9% (3/7) for intron 9 splice, 22.2% (4/18) for missense outside the fingers, 5.4% (8/149) for truncating or copy-number and 7.7% (1/13) for other splice. Fisher exact tests with Benjamini-Hochberg correction across 20 tests: zinc-finger missense enriched, OR = 7.77, p = 2.0e-6, q = 2.0e-5; truncating or copy-number depleted, OR = 0.123, p = 3.0e-7, q = 6.1e-6. The global association of variant class with the joint Frasier and Denys-Drash trait pattern gives chi-square = 52.5, df = 12, p = 5.1e-7, Cramér's V = 0.28, n = 225.

<i class="fa-lightbulb"></i> This is the statistical case for a dominant-negative mechanism. Diffuse mesangial sclerosis requires a mutant WT1 protein that is made, folded and delivered to the podocyte nucleus with its DNA-reading surface altered. An allele that deletes the protein leaves one normal copy and causes Wilms tumour predisposition instead. The enrichment is 7.8-fold for missense inside the fingers, 1.8-fold for missense outside them, and reverses to an 8-fold depletion for protein-deleting alleles. The same gene therefore produces three disorders through three different mechanisms, and the renal phenotype that defines nephrotic syndrome type 4 belongs to the class that keeps the protein.

<i class="fa-triangle-exclamation"></i> The Frasier trait is most frequent among intron 9 splice variants (71.4%, 5/7) but does not survive correction (OR = 3.99, p = 0.116, q = 0.388). The reason is curation noise: ClinVar submitters routinely assign one WT1 variant to all four WT1 disorder traits at once, so 149 truncating records carry a Frasier label 38.3% of the time despite Frasier being a splice-isoform disease. That misclassification biases every contrast toward the null, which means the surviving 7.8-fold enrichment is a lower bound.

{{figure:plot_7.png|caption=ClinVar disease-trait assignment for pathogenic WT1 variants depends on variant class. The diffuse mesangial sclerosis trait is enriched 7.8-fold among zinc-finger missense alleles (q = 2.0e-5) and depleted 8-fold among truncating alleles (q = 6.1e-6).}}

### 4. The zinc fingers are invariant across 450 million years of vertebrate evolution

Needleman-Wunsch global alignment of WT1 orthologous proteins from 16 vertebrates against human NP_077744.3 shows full-length identity declining with divergence time: *Macaca mulatta* 98.1%, *Mus musculus* 93.9%, *Rattus norvegicus* 93.7%, *Gallus gallus* 92.0%, *Ornithorhynchus anatinus* 90.5%, *Xenopus tropicalis* 86.4%, *Danio rerio* wt1a 79.2% and wt1b 72.6%, with a median of 95.3% and a range of 72.6-99.1%.

The four zinc fingers do not follow that decline. Scanning each finger separately, to avoid the alignment artefact that the KTS insertion creates when the fingers are treated as one block, gives a median identity of 100.0% for each of ZF1, ZF2, ZF3 and ZF4, with all four fingers 100% identical to human in 11 of 15 non-human orthologs including chicken and *Xenopus*. The mean of the four fingers exceeds full-length identity by 6.6 percentage points, Wilcoxon signed-rank W = 0.0, p = 6.5e-4, n = 15, with every ortholog shifting in the same direction. The three hotspot arginines p.Arg430, p.Arg458 and p.Arg462 are arginine in 15 of 15 non-human orthologs including both zebrafish paralogues. The lowest finger identities are zebrafish wt1b ZF1 and ZF2 at 84.0%; mouse and rat differ from human at 1 of 25 residues in ZF4 (96.0%).

The part of WT1 that this disease mutates is the part evolution has frozen. That is the formal justification for the knock-in mouse and the zebrafish podocyte assays, it supports applying ACMG PM1 across ZF1-ZF4, and it gives a mechanistic reason why missense substitutions there act as dominant negatives: an invariant residue has no tolerated alternative.

{{figure:plot_5.png|caption=Needleman-Wunsch conservation of WT1 orthologs across 16 vertebrates. Zinc-finger identity to human stays at 100% while full-length identity falls to 72.6%, and the Denys-Drash and Frasier hotspot arginines are invariant in 15 of 15 non-human orthologs.}}

{{figure:plot_6.png|caption=Per-zinc-finger conservation of WT1 across vertebrate orthologs, scanning each finger separately to avoid the KTS insertion artefact. Median identity is 100% for each of the four fingers.}}

### 5. WT1 causes about a quarter of solved monogenic steroid-resistant nephrotic syndrome, and diagnostic yield depends steeply on age at onset

Pooled across the two cohorts that report explicit per-gene counts, WT1 is the cause in 41 of 170 solved cases, 24.1% (95% Wilson CI 18.3-31.1%). In 291 Korean children, overall detection was 43.6% and WT1 was the single most common causative gene at 30/127 solved cases, 23.6% (17.1-31.7%), ahead of COQ6 at 9.4%, NPHS1 at 8.7%, NUP107 at 7.1% and COQ8B at 6.3% ([PMID: 32604935](https://pubmed.ncbi.nlm.nih.gov/32604935/)). In the German cohort WT1 accounted for 11/43, 25.6% (14.9-40.2%) ([PMID: 20798252](https://pubmed.ncbi.nlm.nih.gov/20798252/)). A Chinese multicentre cohort of 283 children also found WT1 the most frequently mutated gene, with 37.5% overall detection and four genes covering 73.6% of solved cases ([PMID: 35755072](https://pubmed.ncbi.nlm.nih.gov/35755072/)).

Yield falls monotonically with age at onset across 1783 international families: 29.5% overall, 69.4% at 0-3 months, 49.7% at 4-12 months, 25.3% at 1-6 years, 17.8% at 7-12 years and 10.8% at 13-18 years ([PMID: 25349199](https://pubmed.ncbi.nlm.nih.gov/25349199/)). Within isolated diffuse mesangial sclerosis, 35 families drawn from 1368 children gave PLCE1 truncating variants in 10 (28.6%) and WT1 variants in 3 (8.5%), with no LAMB2 variants and a median age at onset of 11 months (range 1-72) ([PMID: 18065803](https://pubmed.ncbi.nlm.nih.gov/18065803/)). Among girls with sporadic isolated steroid-resistant nephrotic syndrome the worldwide WT1 detection rate is 10.8% ([PMID: 24338413](https://pubmed.ncbi.nlm.nih.gov/24338413/)).

Combining a French regional incidence of idiopathic nephrotic syndrome of 2.3 per 100,000 children under 15 (95% CI 1.8-3.0) with the 9% steroid-resistant fraction ([PMID: 21458969](https://pubmed.ncbi.nlm.nih.gov/21458969/)) and the pooled WT1 share gives an order-of-magnitude incidence near 0.01-0.03 per 100,000 children per year. <i class="fa-triangle-exclamation"></i> That figure is an inference across three sources, not a measured rate, and MONDO:0009733 has no Orphanet entry carrying a curated prevalence.

{{figure:plot_9.png|caption=Pooled WT1 share of solved monogenic steroid-resistant nephrotic syndrome (41 of 170, 24.1%, 95% CI 18.3 to 31.1%) and the age-of-onset dependence of monogenic diagnostic yield, which falls from 69.4% at 0 to 3 months to 10.8% at 13 to 18 years.}}

### 6. Immunosuppression does not work, and the exceptions are WT1 patients treated early

<i class="fa-pills"></i> In a cohort of 91 genotyped children with steroid-resistant nephrotic syndrome, mutations were found in 52% of families (11 NPHS1, 17 NPHS2, 11 WT1, 1 LAMB2, 3 TRPC6). Cyclosporin A produced remission in 68% of non-genetic cases and complete remission in 0% of genetic cases. The only two partial responders in the genetic group (17%) both carried WT1 variants. End-stage kidney disease at a mean follow-up of 8.6 years was 29% in non-genetic against 71% in genetic disease ([PMID: 20798252](https://pubmed.ncbi.nlm.nih.gov/20798252/)). In a 231-patient follow-up with a median observation of 113 months (IQR 50-178), overall detection was 57% (97% in congenital nephrotic syndrome, 41% in steroid-resistant nephrotic syndrome), NPHS1, NPHS2 and WT1 accounted for 85% of all mutations, 78% of non-genetic patients remitted after a median 2.5 months of cyclosporin A with 82% within 6 months, and 98% of non-genetic complete responders kept normal renal function ([PMID: 26668027](https://pubmed.ncbi.nlm.nih.gov/26668027/)).

<i class="fa-scale-balanced"></i> The exceptions are real and narrow. Two of 21 girls with steroid-resistant focal segmental glomerulosclerosis carried intron 9 WT1 variants with a 46,XY karyotype and both reached partial remission on long-term cyclosporine ([PMID: 20419325](https://pubmed.ncbi.nlm.nih.gov/20419325/)). One Frasier patient held stable partial remission for years on once-daily low-dose cyclosporin A with 2-hour post-dose levels of 212 to 520 ng/ml plus renin-angiotensin blockade ([PMID: 30651406](https://pubmed.ncbi.nlm.nih.gov/30651406/)). Three children with WT1 focal segmental glomerulosclerosis kept normal renal function for years on cyclosporin A plus prednisone plus angiotensin blockade ([PMID: 20191369](https://pubmed.ncbi.nlm.nih.gov/20191369/)). Every responder was treated young and early, before sclerosis was established, and most were co-treated with an ACE inhibitor ([PMID: 21298518](https://pubmed.ncbi.nlm.nih.gov/21298518/)). The cohort statistic and the case reports are both correct and measure different endpoints: complete remission does not happen, partial remission sometimes does.

### 7. Phenotype profiles separate nephrotic syndrome type 4 from the other WT1 disorders by what is absent

Curated HPO annotation counts are 12 for OMIM:256370, 26 for Denys-Drash, 10 for Frasier, 15 for WAGR and 34 for Meacham. Pairwise Jaccard similarity of the term sets is 0.25 for NPHS4 against Frasier, 0.21 against Denys-Drash, 0.19 against WAGR, 0.31 for Denys-Drash against Frasier, and 0.02-0.08 for every comparison with Meacham. The four terms shared by the three nephropathy disorders are HP:0000100 (Nephrotic syndrome), HP:0000097 (Focal segmental glomerulosclerosis), HP:0003774 (Stage 5 chronic kidney disease) and HP:0000006 (Autosomal dominant inheritance).

What distinguishes nephrotic syndrome type 4 is the absence of obligatory extrarenal features. Denys-Drash carries 18 terms that NPHS4 does not, including HP:0000037 (Male pseudohermaphroditism), HP:0000133 (Gonadal dysgenesis), HP:0000822 (Hypertension) and HP:0000776 (Congenital diaphragmatic hernia). WAGR adds HP:0000526 (Aniridia) and HP:0001249 (Intellectual disability). Meacham is dominated by HP:0000037 at 13/13, HP:0002089 (Pulmonary hypoplasia) at 10/13 and HP:0009112 (Aplasia of the left hemidiaphragm) at 7/13. Within NPHS4 itself, HP:0000062 (Ambiguous genitalia) appears in 7/24 and HP:0000150 (Gonadoblastoma) in 2/24, so genital involvement is present but not required.

{{figure:plot_8.png|caption=Curated HPO frequency profiles for the five WT1 disorders and their pairwise phenotype overlap. Nephrotic syndrome and diffuse mesangial sclerosis are annotated at 100% in nephrotic syndrome type 4, while ambiguous genitalia reaches only 29%. Jaccard similarity among the three nephropathy disorders is 0.19 to 0.31.}}

### 8. No interventional trial targets WT1 nephropathy

<i class="fa-circle-xmark"></i> A ClinicalTrials.gov API v2 query returned registries and natural-history studies only: NCT01252901 (Registry for Patients With Wilms' Tumor Suppressor Gene 1 Mutation, n = 52, completed), NCT07605884 (Denys-Drash Syndrome and Risk of Post-transplant Lymphoproliferative Disease, n = 108, start 2026), NCT06065852 (National Registry of Rare Kidney Diseases, n = 35,000), NCT01793168 (Rare Disease Patient Registry and Natural History Study, n = 20,000), NCT02194582 (Genetic Causes of FSGS, Nephrotic Syndrome, or Kidney Failure, n = 2,050) and NCT04571658 (NEPTUNE Match, n = 375). Trials in the broader steroid-resistant population that could enrol a WT1 patient are NCT05003986 (sparsentan in paediatric proteinuric glomerular disease, phase 2, n = 67), NCT01613118 (DUET, sparsentan versus irbesartan, phase 2, n = 109, completed), NCT06607991 (blinatumomab for calcineurin-inhibitor-resistant disease, phase 1, n = 6) and NCT02382575 (rituximab versus calcineurin inhibitors, phase 4, n = 120).

Transplantation is the definitive treatment and the registry mortality figures set the benchmark: 21.4% post-transplant mortality for Drash syndrome (n = 14) and 15.2% for congenital nephrotic syndrome (n = 79), against an all-cause paediatric transplant average of 24.8 deaths per 1000 patient-years ([PMID: 8116040](https://pubmed.ncbi.nlm.nih.gov/8116040/)).

### 9. The Wt1 R394W knock-in mouse reproduces the renal phenotype and yields the first disease-modifying preclinical result

<i class="fa-microscope"></i> Wt1(+/R394W) mice develop normal kidneys, then 100% of male heterozygotes become proteinuric and glomerulosclerotic by 4 months on an MF1 background, with no phenotype on a mixed B6/129 background ([PMID: 15509792](https://pubmed.ncbi.nlm.nih.gov/15509792/)). In that model Nphs1 and Nphs2 fell 25-30% at birth only and podocalyxin fell 20% in newborns, while Cd2ap rose at 2 and 4 months and Tgfb1 and Igf1 rose at 2-4 months. The transcriptional deficit is therefore developmental and the fibrotic signalling is downstream.

Single-cell RNA sequencing identifies podocytes as the first dysregulated cell type, with Vegfa and Nrp1 down in mutant podocytes before glomerular endothelial cell loss, corroborated in human WT1 biopsies; adrenomedullin rose in mutant podocytes and plasma, and recombinant adrenomedullin rescued impaired endothelial looping in vitro ([PMID: 39177649](https://pubmed.ncbi.nlm.nih.gov/39177649/)). Acting on that downstream angiogenic deficit works: Angpt1 mRNA in integrin-targeted lipid nanocomplexes delivered by ultrasound-guided renal artery injection reduced albuminuria, preserved glomerular endothelial integrity, prevented podocyte loss and alleviated glomerulosclerosis ([PMID: 42585291](https://pubmed.ncbi.nlm.nih.gov/42585291/)).

The mouse also covers the extrarenal phenotype. Homozygous R394W embryos lack a genital ridge through coelomic epithelium apoptosis and reduced primordial germ cell proliferation at E11.5-E12.5 ([PMID: 23497137](https://pubmed.ncbi.nlm.nih.gov/23497137/), [PMID: 31583044](https://pubmed.ncbi.nlm.nih.gov/31583044/)). Female heterozygotes have a pregnancy rate near 15% against 88.2% in controls ([PMID: 24009315](https://pubmed.ncbi.nlm.nih.gov/24009315/)), which connects to the finding of WT1 p.Pro126Ser and p.Arg370His in a screen of 384 women with premature ovarian failure ([PMID: 26358501](https://pubmed.ncbi.nlm.nih.gov/26358501/)). In zebrafish, wt1a morphants form fewer podocytes, embryos deficient in any two of wt1a, foxc1a and rbpj completely lack podocytes, and the three proteins interact and synergistically induce the Hey1 promoter ([PMID: 21871448](https://pubmed.ncbi.nlm.nih.gov/21871448/)).

{{figure:plot_10.png|caption=How far each WT1 model system reproduces the human nephrotic syndrome type 4 phenotype. The Wt1(+/R394W) heterozygote matches proteinuria, glomerulosclerosis, podocyte gene loss and progressive renal failure; the homozygous null matches none of them because no kidney forms.}}

### 10. No natural WT1 glomerulopathy exists in any other species

<i class="fa-circle-xmark"></i> WT1 orthologs are annotated in about 130 species, and 15 were retrieved here by NCBI Gene ID: human 7490, mouse 22431, rat 24883, dog 609253, cat 101088518, cattle 280959, pig 397338, horse 100072704, rabbit 100346776, sheep 100101227, rhesus 696061, chicken 396139, *Xenopus tropicalis* 100216184 and zebrafish wt1a 30245 and wt1b 568416. Nephroblastoma occurs naturally in dogs and cats, including the recognised canine intraspinal form in young animals ([PMID: 43036475](https://pubmed.ncbi.nlm.nih.gov/43036475/), [PMID: 40973424](https://pubmed.ncbi.nlm.nih.gov/40973424/), [PMID: 40239699](https://pubmed.ncbi.nlm.nih.gov/40239699/)), with no WT1 genotype reported in any case. No naturally occurring WT1 glomerulopathy or diffuse mesangial sclerosis has been documented in any non-human species. Companion-animal nephroblastoma is a histological phenocopy of the tumour phenotype and not a model of the nephropathy, so every animal model of this disease is engineered.

This also matters for the tumour side of the allelic series in humans. WT1 was the most frequent germline predisposition gene (n = 35) among 129 children with familial or bilateral Wilms tumour ([PMID: 40340749](https://pubmed.ncbi.nlm.nih.gov/40340749/)), and WT1-related syndromes accounted for 10 cases in an unselected 126-case national cohort ([PMID: 35230882](https://pubmed.ncbi.nlm.nih.gov/35230882/)).

---

## Mechanistic model and interpretation

### The ordered causal chain

**Main branch: zinc-finger missense allele giving diffuse mesangial sclerosis, the nephrotic syndrome type 4 phenotype**

1. A de novo heterozygous missense variant arises in WT1 exon 8 or 9, inside zinc finger 2 or 3, for example p.Arg394Trp in 449-aa numbering, p.Arg462Trp in NP_077744.3. **[human clinical]**
2. The substitution alters a DNA-contact residue, which **leads to** a full-length protein that folds, enters the nucleus and binds chromatin with an altered DNA-reading surface. *Inferred* from the positional clustering (82.1% of pathogenic missense in ZF1-ZF4, p = 4.2e-21), the invariance of these residues across 15 vertebrate orthologs, and the exclusively nuclear localisation of WT1 protein in podocytes ([PMID: 8306891](https://pubmed.ncbi.nlm.nih.gov/8306891/)). **[computational, in vitro]**
3. The mutant protein occupies EGR-like target sites alongside the wild-type product, which **results in** dominant-negative interference with WT1 target transcription. *Inferred step*, supported by the 7.8-fold enrichment of the diffuse mesangial sclerosis trait among zinc-finger missense alleles against an 8-fold depletion among protein-deleting alleles, which is the signature of a mechanism requiring the mutant protein to be present. **[computational]**
4. Interference **leads to** failure of the podocyte transcriptional programme, GO:0072112 (podocyte differentiation) and GO:0072015 (podocyte development) in CL:0000653 (podocyte). Almost half of podocyte-specific genes are direct WT1 targets ([PMID: 25993318](https://pubmed.ncbi.nlm.nih.gov/25993318/)). **[in vitro]**
5. Loss of target transcription **results in** reduced NPHS1 (nephrin), PODXL (podocalyxin) and MAGI2 expression. WT1 transcriptionally activates NPHS1 ([PMID: 15579507](https://pubmed.ncbi.nlm.nih.gov/15579507/)); in the independent miR-193a model, WT1 downregulation lowers PODXL and NPHS1 and collapses the podocyte-stabilising system ([PMID: 23502960](https://pubmed.ncbi.nlm.nih.gov/23502960/)). **[in vitro, model organism]**
6. Reduced slit diaphragm components **lead to** failure of GO:0036060 (slit diaphragm assembly) and loss of the GO:0036057 (slit diaphragm) structure between adjacent GO:0098846 (podocyte foot) processes. **[model organism]**
7. Slit diaphragm failure **results in** loss of size and charge selectivity of GO:0003094 (glomerular filtration) across UBERON:0005777 (glomerular basement membrane). **[human clinical]**
8. Barrier failure **leads to** HP:0000093 (Proteinuria), which **leads to** HP:0003073 (Hypoalbuminemia), which **leads to** HP:0000969 (Edema), presenting as HP:0000100 (Nephrotic syndrome). **[human clinical]**
9. In parallel from step 4, podocyte Vegfa and Nrp1 transcription falls, which **results in** loss of podocyte-to-endothelium angiogenic signalling and injury to CL:0002188 (glomerular endothelial cell) in UBERON:0004212 (glomerular capillary). Single-cell RNA sequencing shows podocytes are the first dysregulated cell type and that this precedes endothelial loss, confirmed in human WT1 biopsies ([PMID: 39177649](https://pubmed.ncbi.nlm.nih.gov/39177649/)). Human Denys-Drash podocytes also lack the inhibitory isoform VEGF165b and retain a fetal VEGF165/VEGF165b ratio ([PMID: 17267748](https://pubmed.ncbi.nlm.nih.gov/17267748/)). **[model organism, human clinical]**
10. Podocyte loss and capillary injury **lead to** mesangial matrix expansion by CL:0000650 (mesangial cell) in UBERON:0002319 (mesangium), which is HP:0001967 (Diffuse mesangial sclerosis) in UBERON:0000074 (renal glomerulus). This **leads to** nephron dropout in UBERON:0001285 (nephron) and HP:0003774 (Stage 5 chronic kidney disease) in UBERON:0002113 (kidney). **[human clinical]**
11. Because steps 2 to 5 are nuclear and transcriptional, immunosuppression does not interrupt the chain: 0% complete remission on cyclosporin A against 68% in non-genetic disease ([PMID: 20798252](https://pubmed.ncbi.nlm.nih.gov/20798252/)). **[human clinical]**

**Branch A: intron 9 donor-site allele giving Frasier-class disease**

A1. A heterozygous variant at c.1447+1 to +6 disrupts the alternative donor site, which **leads to** loss of +KTS transcripts from the mutant allele ([PMID: 9398852](https://pubmed.ncbi.nlm.nih.gov/9398852/), [PMID: 9475094](https://pubmed.ncbi.nlm.nih.gov/9475094/)). **[human clinical, in vitro]**
A2. This **results in** a shift of the kidney +KTS/-KTS ratio from 1:0.85 in wild type to 1:3.2-1:3.5 in patients ([PMID: 34622098](https://pubmed.ncbi.nlm.nih.gov/34622098/)). **[human clinical]**
A3. The isoform imbalance **leads to** a quantitative deficit in +KTS-dependent function with an intact protein-coding sequence, giving slower podocyte failure. **[human clinical]**
A4. The result is HP:0000097 (Focal segmental glomerulosclerosis) with kidney failure at a median of 16 years, plus 46,XY gonadal dysgenesis with HP:0010464 (Streak ovary) and HP:0000150 (Gonadoblastoma). Ovarian development is spared, so 46,XX carriers present with isolated glomerulopathy ([PMID: 10505699](https://pubmed.ncbi.nlm.nih.gov/10505699/)). **[human clinical]**

**Branch B: truncating or whole-gene deletion allele**

B1. The allele removes the protein, which **results in** haploinsufficiency rather than dominant-negative interference. **[computational]**
B2. Haploinsufficiency plus a somatic second hit in nephrogenic rests **leads to** HP:0002667 (Nephroblastoma). *The second-hit step is inferred from the tumour genetics literature and was not tested here.* **[human clinical]**
B3. When the deletion extends to PAX6, it **leads to** HP:0000526 (Aniridia) and the WAGR phenotype. **[human clinical]**

**Branch C: homozygous null, mouse only, not a human disease state**

C1. Homozygous Wt1 null **leads to** apoptosis of the metanephric mesenchyme, GO:0006915 (apoptotic process), failed ureteric bud outgrowth and complete absence of GO:0001656 (metanephros development), with embryonic lethality ([PMID: 8395349](https://pubmed.ncbi.nlm.nih.gov/8395349/), [PMID: 10322633](https://pubmed.ncbi.nlm.nih.gov/10322633/)). **[model organism]**

```dot
digraph wt1_mechanism {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "WT1 ZF missense\nexon 8/9" -> "Altered DNA-contact\nresidue";
  "Altered DNA-contact\nresidue" -> "Dominant-negative\nsite occupancy" [style=dashed];
  "Dominant-negative\nsite occupancy" -> "Podocyte programme\nfailure";
  "Podocyte programme\nfailure" -> "NPHS1, PODXL,\nMAGI2 down";
  "NPHS1, PODXL,\nMAGI2 down" -> "Slit diaphragm\nloss";
  "Slit diaphragm\nloss" -> "Filtration barrier\nfailure";
  "Filtration barrier\nfailure" -> "Proteinuria\nHP:0000093";
  "Proteinuria\nHP:0000093" -> "Hypoalbuminaemia,\noedema";
  "Podocyte programme\nfailure" -> "Vegfa, Nrp1 down";
  "Vegfa, Nrp1 down" -> "Glomerular endothelial\nloss";
  "Glomerular endothelial\nloss" -> "Mesangial matrix\nexpansion";
  "Filtration barrier\nfailure" -> "Mesangial matrix\nexpansion";
  "Mesangial matrix\nexpansion" -> "Diffuse mesangial sclerosis\nHP:0001967";
  "Diffuse mesangial sclerosis\nHP:0001967" -> "Stage 5 CKD\nHP:0003774";
  "WT1 intron 9\ndonor variant" -> "+KTS/-KTS shift\n1:0.85 to 1:3.5";
  "+KTS/-KTS shift\n1:0.85 to 1:3.5" -> "FSGS\nHP:0000097";
  "+KTS/-KTS shift\n1:0.85 to 1:3.5" -> "46,XY gonadal\ndysgenesis";
  "FSGS\nHP:0000097" -> "Stage 5 CKD\nHP:0003774";
  "WT1 truncating\nor deletion" -> "Haploinsufficiency";
  "Haploinsufficiency" -> "Nephroblastoma\nHP:0002667" [style=dashed];
  "Haploinsufficiency" -> "Aniridia HP:0000526\nPAX6 co-deletion";
}
```

### What the model explains

Three facts constrain the account, and together they fix it. The lesion must leave a protein behind, because the diffuse mesangial sclerosis trait is enriched 7.8-fold among alleles that make an altered protein and depleted 8-fold among alleles that make none. The target of the lesion is the podocyte transcriptional programme, because WT1 binds almost half of podocyte-specific genes and the DNA-contact residues it uses are invariant across 450 million years. Podocyte failure comes first and endothelial loss follows, because single-cell data order them that way in the mouse and human biopsies agree.

| Property | Zinc-finger missense | Intron 9 donor | Truncating or deletion |
|---|---|---|---|
| Mechanism | Dominant negative | +KTS/-KTS imbalance | Haploinsufficiency |
| Protein present | Yes, altered | Yes, wrong isoform mix | No, from the mutant allele |
| Renal lesion | HP:0001967 | HP:0000097 | Variable, often absent or late |
| Age at kidney failure | Months to about 4 years | Median 16 years | Later or absent |
| Gonadal phenotype | Ambiguous genitalia in 29% | 46,XY gonadal dysgenesis, streak ovary | Genital anomaly in WAGR |
| Tumour risk | Wilms tumour | Gonadoblastoma | Wilms tumour, highest |
| ClinVar NPHS4 or DMS trait | 42.1% | 42.9% | 5.4% |
| ClinVar count | 38 | 7 | 149 |

The clinical consequences follow directly from the chain. A nuclear transcriptional lesion present in every podocyte from conception cannot be reversed by a drug acting on T cells, which is why complete remission on cyclosporin A is 0% in genetic disease against 68% in non-genetic disease, and why a genetic diagnosis is a reason to stop escalating immunosuppression rather than to escalate further. The partial responses that do occur are confined to WT1 patients treated before sclerosis is established, which fits calcineurin inhibition stabilising the podocyte actin cytoskeleton downstream of the transcriptional defect without correcting it. Transplantation works and shows little recurrence (4.5% in genetic cases against 25.8% in non-genetic cases in PodoNet) because the defect is in the recipient's own podocytes and not in a circulating factor. The one place the chain has proved drugable is step 9: Angpt1 mRNA delivered to the kidney slows disease in mice without touching the transcription factor.

### Where the mechanism connects to the wider pathway map

WT1 sits upstream of Wnt signalling and is antagonised by it. WT1 activates WID/CXXC5, which binds Dishevelled and inhibits WNT/beta-catenin signalling, and wid knockdown perturbs zebrafish embryonic kidney development ([PMID: 20220130](https://pubmed.ncbi.nlm.nih.gov/20220130/)). Reciprocally, beta-catenin targets WT1 for ubiquitin-mediated degradation, so the WT1/beta-catenin ratio sets the podocyte differentiation state ([PMID: 25071087](https://pubmed.ncbi.nlm.nih.gov/25071087/)). Podocyte-specific RNA sequencing in a WT1-suppression model found dysregulation of Wnt-signalling and extracellular-matrix genes while classical podocyte markers appeared unaltered at whole-glomerulus resolution ([PMID: 32302353](https://pubmed.ncbi.nlm.nih.gov/32302353/)), which is a reminder that bulk glomerular measurements dilute podocyte-specific change. In early development, Wt1 drives Vegfa in the metanephric mesenchyme and Flk1 signalling from angioblasts maintains Pax2 and Gdnf ([PMID: 16291795](https://pubmed.ncbi.nlm.nih.gov/16291795/)), so the podocyte-to-endothelium axis that fails in the adult disease is the same axis that builds the glomerulus. Three of the four fingers are needed for RNA binding and the +KTS isoform cannot bind the selected RNA ligands ([PMID: 9512553](https://pubmed.ncbi.nlm.nih.gov/9512553/)), which is the biochemical basis for treating the intron 9 class as a separate mechanism rather than a milder version of the missense class.

---

## Evidence base

| PMID | What it supports | Evidence type |
|---|---|---|
| [15150775](https://pubmed.ncbi.nlm.nih.gov/15150775/) | Variant class stratifies onset: truncation 12 mo (n = 66), missense 18 mo (n = 30), deletion 22 mo (n = 21) | Human clinical |
| [9499425](https://pubmed.ncbi.nlm.nih.gov/9499425/) | Denys-Drash features: mesangial sclerosis with early kidney failure, gonadal dysgenesis, high Wilms tumour risk | Human clinical |
| [20595692](https://pubmed.ncbi.nlm.nih.gov/20595692/) | KTS variants give isolated nephrotic syndrome in 46,XX, Frasier with gonadoblastoma risk in 46,XY, slower progression than missense | Human clinical |
| [34622098](https://pubmed.ncbi.nlm.nih.gov/34622098/) | Patient +KTS/-KTS ratios 1:3.2 to 1:3.5 against wild-type 1:0.85; median age at kidney failure 16 years across 126 cases | Human clinical |
| [9607189](https://pubmed.ncbi.nlm.nih.gov/9607189/) | End-stage renal disease concomitant with or within 4 months of onset in 7 of 10 WT1 missense patients | Human clinical |
| [37576146](https://pubmed.ncbi.nlm.nih.gov/37576146/) | Denys-Drash in 29 of 75 (38.7%) and isolated steroid-resistant disease in 37 of 75 WT1 nephropathy cases | Human clinical |
| [9398852](https://pubmed.ncbi.nlm.nih.gov/9398852/), [9475094](https://pubmed.ncbi.nlm.nih.gov/9475094/) | Frasier syndrome is caused by intron 9 donor variants with loss of the +KTS isoform | Human clinical, in vitro |
| [10505700](https://pubmed.ncbi.nlm.nih.gov/10505700/) | Mother-to-daughter transmission of WT1 1228+5 G>A with ratios 0.40 and 0.34 against a normal 1.50 | Human clinical |
| [10505699](https://pubmed.ncbi.nlm.nih.gov/10505699/) | A 46,XX relative with the same intron 9 variant has FSGS and normal female development | Human clinical |
| [10792605](https://pubmed.ncbi.nlm.nih.gov/10792605/) | The +KTS/-KTS RT-PCR ratio is usable as a functional assay | Human clinical |
| [15579507](https://pubmed.ncbi.nlm.nih.gov/15579507/) | WT1 transcriptionally activates NPHS1 | In vitro |
| [25993318](https://pubmed.ncbi.nlm.nih.gov/25993318/) | ChIP-seq shows almost half of podocyte-specific genes are direct WT1 targets | In vitro |
| [23502960](https://pubmed.ncbi.nlm.nih.gov/23502960/) | WT1 downregulation lowers PODXL and NPHS1 and produces FSGS with foot process effacement | Model organism, in vitro |
| [17267748](https://pubmed.ncbi.nlm.nih.gov/17267748/) | Denys-Drash podocytes lack VEGF165b and keep a fetal isoform ratio; endothelial swelling, loss of collagen alpha4(IV) and laminin beta2 | Human clinical |
| [8306891](https://pubmed.ncbi.nlm.nih.gov/8306891/) | WT1 protein is exclusively nuclear and persists in adult podocytes | Human tissue |
| [9512553](https://pubmed.ncbi.nlm.nih.gov/9512553/) | Three of four fingers are needed for RNA binding; the +KTS isoform cannot bind the selected RNA ligands | In vitro |
| [20220130](https://pubmed.ncbi.nlm.nih.gov/20220130/) | WT1 activates WID/CXXC5, which inhibits WNT/beta-catenin via Dishevelled; wid knockdown perturbs zebrafish kidney | In vitro, model organism |
| [25071087](https://pubmed.ncbi.nlm.nih.gov/25071087/) | beta-catenin targets WT1 for ubiquitin-mediated degradation; the ratio sets podocyte differentiation state | Model organism, in vitro |
| [12082525](https://pubmed.ncbi.nlm.nih.gov/12082525/) | R394W alters Wnt-4 expression in mesonephric cells without evidence of direct promoter binding | In vitro |
| [16291795](https://pubmed.ncbi.nlm.nih.gov/16291795/) | Wt1 drives Vegfa in metanephric mesenchyme; Flk1 signalling maintains Pax2 and Gdnf | Model organism |
| [32302353](https://pubmed.ncbi.nlm.nih.gov/32302353/) | Podocyte-specific RNA-seq shows Wnt and extracellular matrix dysregulation with classical markers unaltered in bulk | Model organism |
| [29530281](https://pubmed.ncbi.nlm.nih.gov/29530281/) | Single-glomerulus proteomics links matrix deposition, albumin and LAMP1; ablating correlated lysosomal proteases ameliorates damage | Model organism |
| [8395349](https://pubmed.ncbi.nlm.nih.gov/8395349/) | Homozygous Wt1 null is embryonic lethal with failure of kidney and gonad development | Model organism |
| [10101119](https://pubmed.ncbi.nlm.nih.gov/10101119/) | Continuous requirement for Wt1 during nephrogenesis, specifically for mature glomerulus formation | Model organism |
| [10322633](https://pubmed.ncbi.nlm.nih.gov/10322633/) | Without Wt1 the metanephric mesenchyme becomes apoptotic and the ureteric bud does not grow out | Model organism |
| [15509792](https://pubmed.ncbi.nlm.nih.gov/15509792/) | Wt1(+/R394W): normal development, 100% of male heterozygotes proteinuric by 4 months on MF1, none on B6/129; Nphs1, Nphs2, podocalyxin down at birth | Model organism |
| [39177649](https://pubmed.ncbi.nlm.nih.gov/39177649/) | Podocytes are the first dysregulated cell type; Vegfa and Nrp1 loss precedes endothelial loss, confirmed in human biopsies; adrenomedullin rescues endothelial looping | Model organism, human clinical |
| [42585291](https://pubmed.ncbi.nlm.nih.gov/42585291/) | Angpt1 mRNA nanocomplex reduced albuminuria, preserved endothelial integrity, prevented podocyte loss in Wt1(+/R394W) mice | Model organism |
| [24009315](https://pubmed.ncbi.nlm.nih.gov/24009315/) | About 15% of Wt1(+/R394W) females became pregnant against 88.2% of controls | Model organism |
| [26358501](https://pubmed.ncbi.nlm.nih.gov/26358501/) | WT1 p.Pro126Ser and p.Arg370His found in a screen of 384 women with premature ovarian failure | Human clinical |
| [23497137](https://pubmed.ncbi.nlm.nih.gov/23497137/), [31583044](https://pubmed.ncbi.nlm.nih.gov/31583044/) | Wt1(R394W/R394W) embryos lack a genital ridge through coelomic epithelium apoptosis | Model organism |
| [21871448](https://pubmed.ncbi.nlm.nih.gov/21871448/) | Zebrafish deficient in any two of wt1a, foxc1a and rbpj completely lack podocytes; the three proteins synergise on Hey1 | Model organism |
| [20798252](https://pubmed.ncbi.nlm.nih.gov/20798252/) | 0% complete remission in genetic steroid-resistant disease against 68% non-genetic; the 2 partial responders both WT1; ESKD 29% vs 71% at 8.6 years | Human clinical |
| [26668027](https://pubmed.ncbi.nlm.nih.gov/26668027/) | 57% overall detection in 231 patients; NPHS1, NPHS2 and WT1 account for 85% of mutations; 78% of non-genetic patients remit | Human clinical |
| [20419325](https://pubmed.ncbi.nlm.nih.gov/20419325/) | Two of 21 girls with steroid-resistant FSGS had intron 9 variants and both reached partial remission on long-term cyclosporine | Human clinical |
| [30651406](https://pubmed.ncbi.nlm.nih.gov/30651406/) | Stable partial remission on once-daily low-dose cyclosporin A (C2 212-520 ng/ml) with renin-angiotensin blockade in Frasier syndrome | Human clinical |
| [20191369](https://pubmed.ncbi.nlm.nih.gov/20191369/) | Three children with WT1 FSGS kept normal renal function on cyclosporin A plus prednisone plus angiotensin blockade | Human clinical |
| [21298518](https://pubmed.ncbi.nlm.nih.gov/21298518/) | Young age at treatment and added ACE inhibition may explain the favourable cyclosporin A responses | Human clinical review |
| [23302619](https://pubmed.ncbi.nlm.nih.gov/23302619/) | Partial response to tacrolimus in an individual Denys-Drash case | Human clinical |
| [25349199](https://pubmed.ncbi.nlm.nih.gov/25349199/) | 29.5% single-gene cause in 1783 families; yield 69.4% at 0-3 months falling to 10.8% at 13-18 years | Human clinical |
| [32604935](https://pubmed.ncbi.nlm.nih.gov/32604935/) | 43.6% detection in 291 Korean children; WT1 the most common gene at 23.6% of solved cases | Human clinical |
| [35755072](https://pubmed.ncbi.nlm.nih.gov/35755072/) | WT1 the most frequently mutated gene in 283 Chinese children; 37.5% overall detection; four genes cover 73.6% | Human clinical |
| [18065803](https://pubmed.ncbi.nlm.nih.gov/18065803/) | In isolated diffuse mesangial sclerosis, PLCE1 in 10 of 35 (28.6%) and WT1 in 3 of 35 (8.5%) families | Human clinical |
| [27442391](https://pubmed.ncbi.nlm.nih.gov/27442391/) | PLCE1 patients can respond fully to steroids or cyclosporin A, which changes the value of the differential diagnosis | Human clinical |
| [37985485](https://pubmed.ncbi.nlm.nih.gov/37985485/) | LAMA5 compound heterozygous variants cause congenital nephrotic syndrome with diffuse mesangial sclerosis | Human clinical |
| [24338413](https://pubmed.ncbi.nlm.nih.gov/24338413/) | WT1 detected in 10.8% of girls with sporadic isolated steroid-resistant nephrotic syndrome worldwide | Human clinical |
| [32891756](https://pubmed.ncbi.nlm.nih.gov/32891756/) | WT1 in 33 of 943 screened (3.5%); end-stage kidney disease in 20 of 33 at a median age of 4.3 years | Human clinical |
| [40402239](https://pubmed.ncbi.nlm.nih.gov/40402239/) | Whole genome sequencing solved 56.1% of families in an Egyptian early-onset cohort with no deep intronic variants detected | Human clinical |
| [21458969](https://pubmed.ncbi.nlm.nih.gov/21458969/) | Idiopathic nephrotic syndrome incidence 2.3 per 100,000 (95% CI 1.8-3.0) under age 15, 9% steroid resistant | Human epidemiology |
| [25635037](https://pubmed.ncbi.nlm.nih.gov/25635037/) | PodoNet: onset in the first 5 years in 64% of 1655 patients; post-transplant recurrence 25.8% non-genetic against 4.5% genetic | Human clinical registry |
| [30065916](https://pubmed.ncbi.nlm.nih.gov/30065916/) | A genetic diagnosis predicts non-response to intensified immunosuppression and justifies avoiding it | Human clinical registry |
| [8116040](https://pubmed.ncbi.nlm.nih.gov/8116040/) | Post-transplant mortality 21.4% for Drash syndrome (n = 14) and 15.2% for congenital nephrotic syndrome (n = 79) | Human clinical registry |
| [40340749](https://pubmed.ncbi.nlm.nih.gov/40340749/) | WT1 the most frequent predisposition gene (n = 35) among 129 familial or bilateral Wilms tumour cases | Human clinical |
| [35230882](https://pubmed.ncbi.nlm.nih.gov/35230882/) | WT1-related syndromes in 10 of 126 unselected national Wilms tumour cases | Human clinical |
| [30450160](https://pubmed.ncbi.nlm.nih.gov/30450160/), [30064973](https://pubmed.ncbi.nlm.nih.gov/30064973/) | Wt1 R394W and Wt1 haploinsufficiency drive myelodysplasia and cooperate with Flt3-ITD | Model organism |
| [43036475](https://pubmed.ncbi.nlm.nih.gov/43036475/), [40973424](https://pubmed.ncbi.nlm.nih.gov/40973424/), [40239699](https://pubmed.ncbi.nlm.nih.gov/40239699/) | Nephroblastoma occurs naturally in dogs and cats, with no WT1 genotype reported | Veterinary |
| [26961288](https://pubmed.ncbi.nlm.nih.gov/26961288/), [41100440](https://pubmed.ncbi.nlm.nih.gov/41100440/) | Non-genetic causes of congenital nephrotic syndrome: cytomegalovirus, HIV, syphilis, toxoplasmosis, maternal lupus, mercury | Human clinical |
| [34983935](https://pubmed.ncbi.nlm.nih.gov/34983935/), [32377865](https://pubmed.ncbi.nlm.nih.gov/32377865/) | Management of congenital nephrotic syndrome: complications, and the Finnish protocol of nephrectomy then transplantation at 1-2 years | Human clinical |
| [35784478](https://pubmed.ncbi.nlm.nih.gov/35784478/), [32197499](https://pubmed.ncbi.nlm.nih.gov/32197499/) | Induced podocyte injury models reproduce WT1 loss and FSGS without a WT1 mutation | Model organism, in vitro |

### Where the evidence conflicts

<i class="fa-scale-balanced"></i> The claim that WT1 nephropathy never responds to calcineurin inhibitors is contradicted by three case series ([PMID: 20419325](https://pubmed.ncbi.nlm.nih.gov/20419325/), [PMID: 30651406](https://pubmed.ncbi.nlm.nih.gov/30651406/), [PMID: 20191369](https://pubmed.ncbi.nlm.nih.gov/20191369/)). The reconciliation offered in [PMID: 21298518](https://pubmed.ncbi.nlm.nih.gov/21298518/) is that these patients were young, treated early and co-treated with ACE inhibition. The cohort statistic of 0% complete remission and the case reports of sustained partial remission are both correct and measure different endpoints.

<i class="fa-scale-balanced"></i> ClinVar trait assignment conflicts with the genotype-phenotype literature. 38.3% of truncating records carry a Frasier syndrome label despite Frasier being defined by a splice-isoform defect. This is a curation artefact of submitting laboratories listing all WT1 disorders per variant, and it is the reason the Frasier contrast fails to reach significance in the class analysis while the diffuse mesangial sclerosis contrast survives it.

<i class="fa-scale-balanced"></i> The nomenclature itself conflicts. MONDO:0008682 (Denys-Drash syndrome) lists "nephrotic syndrome type 4" among its own synonyms, and MONDO:0009733 has no Orphanet, MeSH, SNOMED or ICD mapping. Any knowledge base entry keyed on the disease name will merge two distinct clinical presentations unless it is keyed on the identifier.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **No primary data for this disease were available.** The investigation had no uploaded dataset. Every quantitative result was computed from public aggregated resources (ClinVar, gnomAD v4, the HPO annotation API, NCBI E-utilities, UniProt, EBI OLS4, ClinicalTrials.gov API v2) or extracted from published cohorts. Nothing here is based on individual-level patient records that the investigation could inspect.

<i class="fa-triangle-exclamation"></i> **ClinVar trait labels are a proxy, not a phenotype.** The enrichment result in Key finding 3 uses submitter-assigned condition names, which are often assigned to all four WT1 disorders for a single variant. The misclassification biases toward the null, so the 7.8-fold enrichment is a lower bound, but the analysis is not a substitute for a genotype-phenotype table built from individually curated patients with biopsies and karyotypes.

<i class="fa-triangle-exclamation"></i> **The incidence estimate is an inference, not a measurement.** The figure of 0.01-0.03 per 100,000 children per year multiplies a French regional incidence by a steroid-resistant fraction by a pooled WT1 share drawn from Korean and German cohorts. The three populations differ and the confidence interval was not propagated.

<i class="fa-triangle-exclamation"></i> **The dominant-negative mechanism rests on genetic association and conservation, not on direct biochemistry performed here.** No co-occupancy ChIP comparing mutant with null, no allele-specific reporter assay, and no structural measurement of mutant WT1 DNA binding were retrieved or performed. Step 3 of the causal chain is the weakest link in it.

<i class="fa-triangle-exclamation"></i> **Resources not queried:** allele-level MGI and IMPC mouse records, OMIA entries and VBO breed terms, COSMIC somatic variant frequencies, HGMD, ENCODE and Roadmap Epigenomics data, and DECIPHER case-level 11p13 deletion records. Each absence is an absence of evidence rather than evidence of absence.

<i class="fa-triangle-exclamation"></i> **Omics gaps.** No human proteomic, metabolomic, lipidomic, epigenomic or spatial transcriptomic dataset specific to WT1 nephropathy was located. The only single-cell data are from the R394W mouse with human biopsy corroboration. No patient-derived iPSC or kidney organoid model of this disease was found. No CRISPR or RNAi functional genomics screen specific to WT1 nephropathy was found.

<i class="fa-triangle-exclamation"></i> **The mouse model is narrow.** The R394W renal phenotype appears on MF1 and not on B6/129, and in males. No model reproduces the human intron 9 +KTS/-KTS shift at patient ratios, none reproduces the Wilms tumour phenotype of the truncating class, and none informs human gonadoblastoma risk.

<i class="fa-triangle-exclamation"></i> **Quality of life is undocumented.** No EQ-5D, SF-36 or PROMIS data specific to WT1 nephropathy exist in the sources examined, so the functional burden can only be inferred from the care pathway.

<i class="fa-triangle-exclamation"></i> **Human sex-specific renal outcome is unknown.** The mouse phenotype is male-restricted on MF1. Whether human renal progression differs by karyotype or sex of rearing is not answered by the cohort data examined, and the apparent male excess in syndromic series is confounded by the visibility of the genital phenotype in 46,XY patients.

<i class="fa-triangle-exclamation"></i> **Two citation snippets failed exact validation** against stored abstracts during recording (PMIDs 20595692 and 9499425 on the variant-architecture finding) and two were accepted only after normalisation (PMIDs 34622098 and 40340749). The underlying claims are supported by other verified sources in the table above, but these four attributions should be re-checked against the primary text before reuse.

---

## Proposed follow-up experiments and actions

<i class="fa-arrow-right"></i> **Build a curated patient-level genotype-phenotype table.** Extract individual cases carrying a WT1 variant with a karyotype, a biopsy diagnosis and an age at kidney failure from PodoNet, the Chinese registry and the Korean and German cohorts, then test the three-class model directly in place of the ClinVar trait proxy. The prediction is a median age at kidney failure under 5 years for the zinc-finger missense class and near 16 years for the intron 9 class, with non-overlapping interquartile ranges. This is the single analysis that would convert Key finding 3 from an association in curation metadata into a clinical genotype-phenotype rule.

<i class="fa-flask"></i> **Test the dominant-negative step directly.** Compare WT1 ChIP-seq occupancy and target-gene output in isogenic podocyte lines carrying a heterozygous zinc-finger missense allele, a heterozygous null allele, and wild type. The dominant-negative model predicts that the missense heterozygote loses more NPHS1 and PODXL expression than the null heterozygote at matched WT1 protein dose, and that mutant protein is retained at EGR-like sites. A null result would force a revision of step 3 toward a simple dosage model with modifier-dependent expressivity.

<i class="fa-dna"></i> **Map the modifier.** The MF1 versus B6/129 difference in the R394W mouse is the only direct evidence for a modifier of WT1 nephropathy. Backcross mapping would localise it in the mouse, and the orthologous human interval could then be genotyped in patients who carry identical WT1 alleles with discordant presentations (Denys-Drash in one child, isolated diffuse mesangial sclerosis in another). This addresses the clinically most troublesome feature of the disease, which is that genotype predicts class but not severity within class.

<i class="fa-pills"></i> **Design the first interventional trial.** The zero-trial finding is the most actionable gap in the report. Two options have a mechanistic rationale: sparsentan or another dual endothelin and angiotensin receptor antagonist tested in a WT1-genotyped stratum of a paediatric proteinuric glomerular disease trial, building on NCT05003986 and NCT01613118; and an Angpt1 or VEGF-axis agent following the mouse result in [PMID: 42585291](https://pubmed.ncbi.nlm.nih.gov/42585291/). The existing registries NCT01252901 and NCT06065852 can supply a natural-history control arm, since the untreated trajectory (end-stage kidney disease at a median 4.3 years) is well characterised.

<i class="fa-flask"></i> **Define the therapeutic window for calcineurin inhibition.** The 17% partial-response rate confined to WT1 patients, all treated early, is a testable prediction rather than an anecdote. A prospective study stratifying WT1 patients by biopsy sclerosis score at the time of cyclosporin A initiation should find responses only in the low-sclerosis stratum. A clear answer would either justify a short early trial of cyclosporin A plus ACE inhibition in every newly diagnosed WT1 infant, or close the question and spare those children the toxicity.

<i class="fa-microscope"></i> **Obtain human single-cell and spatial data.** The podocyte-first, endothelium-second ordering is established in the mouse with only corroborative human biopsy staining. Single-cell or spatial transcriptomics on archival WT1 nephropathy biopsies staged by sclerosis score would confirm the ordering in humans and identify the point at which the chain becomes irreversible, which is the same point that bounds any future therapeutic window.

<i class="fa-magnifying-glass"></i> **Close the database gaps.** Query MGI and IMPC for allele-level Wt1 records, OMIA for any animal WT1 entry, COSMIC for somatic WT1 frequencies by tumour type, and DECIPHER for 11p13 deletion cases with renal phenotypes. Each query either fills a section of this report or converts an undocumented absence into a documented negative, which matters most for the natural-disease question in Key finding 10.

<i class="fa-arrow-right"></i> **Resolve the nomenclature collision.** Submit a Mondo issue proposing that the "nephrotic syndrome type 4" synonym on MONDO:0008682 be clarified and that MONDO:0009733 acquire an explicit relationship to the WT1 allelic series, with Orphanet and MeSH cross-references added. Until that is done, prevalence for this entity has to be borrowed from ORPHA:220 and ORPHA:347, and any automated pipeline keyed on the disease label will silently merge Denys-Drash syndrome with the renal-limited presentation.


## Artifacts

- [OpenScientist final report](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 2](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_plot_9.png)
- [OpenScientist wt1 clinvar plp](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_wt1_clinvar_plp.csv)
- [OpenScientist wt1 clinvar plp classified](Nephrotic_Syndrome_Type_4-deep-research-openscientist_artifacts/provenance_wt1_clinvar_plp_classified.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 67 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 67 |
| On topic | 48 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 38 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001967` (2 mentions) - the report calls it "Diffuse mesangial sclerosis", "Renal lesion"; HP calls it **Diffuse mesangial sclerosis**, and lists "Mesangial sclerosis" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001967` - called "Diffuse mesangial sclerosis", "Renal lesion"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:256370` (3 mentions)
- `ORPHA:220` (1 mention)
- `ORPHA:347` (1 mention)

39 of 43 terms resolved to a current term; the rest could not be looked up either way.