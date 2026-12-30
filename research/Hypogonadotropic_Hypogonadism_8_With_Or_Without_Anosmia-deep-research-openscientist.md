---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T07:05:54.120945'
end_time: '2026-12-07T07:59:13.637987'
duration_seconds: 3199.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 8 With or Without Anosmia
  mondo_id: MONDO:0013910
  category: Mendelian
  causal_genes: KISS1R
  omim_id: OMIM:614837
  synonyms: KISS1R hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused
    by mutation in KISS1R
provider_config:
  timeout: 6600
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
    timeout: 6600
provider_instance_url: https://www.openscientist.io
provider_job_id: a552f135-b841-43ad-889b-e1c870f77ea1
provider_job_url: https://www.openscientist.io/job/a552f135-b841-43ad-889b-e1c870f77ea1
run_metadata:
  job_id: a552f135-b841-43ad-889b-e1c870f77ea1
citation_count: 28
reference_validation:
  total_references: 28
  verified: 28
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 22
  quotes_valid: 22
  relevance_assessed: 28
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 54
  not_found: 1
  obsolete: 2
  unverifiable: 6
  confabulation_rate: 0.018
  labels_checked: 17
  labels_matching: 14
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013910
    reported_labels:
    - MONDO
    ontology_label: hypogonadotropic hypogonadism 8 with or without anosmia
  labels_variant: 2
  unresolved_terms:
  - NCIT:C150674
  obsolete_terms:
  - term_id: GO:0038181
    ontology_label: obsolete bile acid receptor activity
  - term_id: CL:0000217
    ontology_label: obsolete insulating cell
  unresolvable_prefixes:
  - OMIM
  - MGI
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 29
artifact_sources:
  openscientist_artifacts_zip: 29
artifacts:
- filename: final_report.html
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_12.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_12.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_12.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_12.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_13.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_13.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 13
- filename: provenance_plot_13.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_13.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 13
- filename: provenance_plot_2.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 8 With or Without Anosmia
- **MONDO ID:** MONDO:0013910 (if available)
- **Causal gene(s):** KISS1R
- **OMIM:** OMIM:614837
- **Synonyms:** KISS1R hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in KISS1R
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 8 With or Without Anosmia** covering all of the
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

# Hypogonadotropic hypogonadism 8 with or without anosmia (MONDO:0013910, OMIM:614837): a disease characteristics report

## Summary

Hypogonadotropic hypogonadism 8 with or without anosmia (HH8) is caused by biallelic loss-of-function variants in **KISS1R** (also called GPR54, AXOR12 and HOT7T175; HGNC:4510; OMIM 604161; UniProt Q969F8; Ensembl ENSG00000116014; NCBI Gene 84634; chr19:917,287-921,005, GRCh38). KISS1R encodes a 398-residue class A G protein-coupled receptor that binds kisspeptin and sits on the gonadotropin-releasing hormone (GnRH) neuron. When both copies are inactivated, the kisspeptin signal that normally activates GnRH pulsatility at puberty cannot be received, GnRH secretion stays at its infantile level, the pituitary is never driven to secrete LH and FSH, the gonads are never driven to make sex steroids or gametes, and puberty does not occur. The MONDO definition names the gene directly: "Any hypogonadotropic hypogonadism in which the cause of the disease is a mutation in the KISS1R gene."

Five database-derived results define this disease against the other congenital hypogonadotropic hypogonadism (CHH) loci. KISS1R carries no heterozygous loss-of-function constraint in gnomAD v4 (pLI = 1.8e-06, observed/expected LoF = 0.862, 90% CI 0.601-1.264, LOEUF = 1.26), which is the population-genetic signature of a recessive gene with healthy carriers. The ClinVar pathogenic spectrum is truncating-dominated, 16 of 26 parseable P/LP small variants (62%) being nonsense, frameshift, splice or stop-loss. The phenotype is the purest reproductive form of CHH after KISS1 itself, carrying only 3 of 14 non-reproductive HPO terms (21%) against 49 of 82 (60%) for the pooled GnRH-migration and olfactory genes (Fisher exact OR = 0.184, p = 0.0096). There is no founder allele: carrier burden spans only 6.1-fold across gnomAD ancestries, and the observed case rate exceeds the outbred Hardy-Weinberg prediction by 50 to 400 fold, a gap that consanguinity accounts for. Mouse Kiss1r nulls phenocopy the human disease, with 64.9% of 111 MGI phenotype statements confined to the hypothalamic-pituitary-gonadal axis, statistically indistinguishable from the human profile (Fisher p = 0.382).

The therapeutic consequence follows from the position of the lesion. Because the block sits strictly upstream of the GnRH neuron, everything downstream is intact: kisspeptin-54 challenge produces essentially no LH rise in CHH (median 0.4 against 12.5 IU/L in healthy men, AUC 1.0), while pulsatile GnRH restores LH pulses, ovulation, spermatogenesis, pregnancy and live birth in genetically confirmed KISS1R patients. No therapy targets the receptor itself, and the one trial of a KISS1R agonist as treatment (TAK-448, NCT02369796, phase 2a, n = 15) was terminated. The disease is rare, non-lethal, treatable for both secondary sexual development and fertility, and its main untreated morbidity is infertility with progressive osteopenia.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: KISS1R has no heterozygous loss-of-function constraint, matching autosomal recessive inheritance

gnomAD v4 constraint metrics for KISS1R place it among genes under no measurable selection against heterozygous truncation. The probability of loss-of-function intolerance is pLI = 1.8e-06. The observed/expected loss-of-function ratio is 0.862 (90% CI 0.601-1.264), built on 19 observed against 22.0 expected LoF alleles, giving LOEUF = 1.26 and a LoF Z score of 0.55. Missense is equally unconstrained: 653 observed against 582 expected, mis_z = -1.26. A confidence interval on o/e that comfortably spans 1.0 means a single inactivated copy of KISS1R carries no fitness cost detectable at a sample size of over 700,000 exomes. That is the exact genomic expectation for a disease requiring two hits, and it argues against haploinsufficiency as a cause of HH8.

Among 3,771 KISS1R variants in gnomAD v4, 115 carry a LOFTEE high-confidence LoF annotation and 75 a low-confidence one. The 51 that are high-confidence and pass all filters give a cumulative allele frequency q = 1.03e-04, a predicted heterozygous carrier rate near 1 in 4,844. Translating that to a biallelic prediction under random mating gives 1 in 94 million using high-confidence alleles alone and 1 in 1.8 million when low-confidence alleles are included, bracketing the true genetic prevalence. The clinical rate sits inside that bracket: CHH occurs at 1/15,000 to 1/50,000 ([PMID: 41623313](https://pubmed.ncbi.nlm.nih.gov/41623313/)) and KISS1R explains 2-5% of the normosmic subset ([PMID: 30905142](https://pubmed.ncbi.nlm.nih.gov/30905142/)).

The in vitro correlate of this constraint picture comes from receptor oligomerisation. KISS1R forms homo-oligomers constitutively, and co-transfection of wild-type receptor with mutant restores signalling function, with attenuation appearing only as the mutant proportion rises ([PMID: 40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/)). The oligomer behaves permissively, which is the molecular reason heterozygotes are clinically normal and why no dominant-negative KISS1R allele has been described.

{{figure:plot_2.png|caption=gnomAD v4 constraint for KISS1R and cumulative loss-of-function allele frequency. pLI near zero with an observed/expected LoF ratio of 0.862 indicates no selection against heterozygous truncating alleles, the expected pattern for a recessive disease gene.}}

{{figure:plot_3.png|caption=Refined KISS1R carrier frequency using LOFTEE high-confidence loss-of-function alleles in gnomAD v4, with the corresponding predicted biallelic genetic prevalence under random mating.}}

### <i class="fa-solid fa-dna"></i> Finding 2: The pathogenic allele spectrum is truncating-dominated

ClinVar holds 260 germline KISS1R records (retrieved via NCBI E-utilities): 35 Pathogenic, 16 Likely pathogenic, 3 Pathogenic/Likely pathogenic, 5 Conflicting, 129 Uncertain significance, 47 Likely benign, 14 Benign and 9 Benign/Likely benign. Object types are 200 SNV, 27 copy number gain, 19 deletion, 6 duplication, 5 copy number loss, 1 indel, 1 microsatellite and 1 insertion.

Of 26 P/LP small variants with parseable HGVS, 16 (62%) are protein-truncating, and the remainder are a short list of missense plus one in-frame deletion:

| Consequence | n | Alleles |
|---|---|---|
| Nonsense | 7 | c.324G>A p.Trp108Ter; c.500G>A p.Trp167Ter; c.621del; c.930C>A p.Cys310Ter; c.969C>A p.Tyr323Ter; c.991C>T p.Arg331Ter; c.1020C>A p.Cys340Ter |
| Frameshift | 4 | c.152del; c.375_377delinsCC; c.725del; c.735del |
| Canonical splice | 4 | c.369+1G>T; c.370-2A>T; c.506-1G>A; c.739-6_887del |
| Stop-loss | 1 | c.1195T>A p.Ter399Arg |
| Missense | 4 | c.305T>C p.Leu102Pro; c.443T>C p.Leu148Ser; c.527C>G p.Pro176Arg; c.710G>C p.Arg237Pro |
| In-frame multi-exon deletion | 1 | c.520_738+70del |
| CNV or other | 5 | large 19p13.3 events |

The pathogenic missense alleles are vanishingly rare in gnomAD v4: p.Leu102Pro at 1.43e-05 (AC 20), p.Leu148Ser at 1.42e-06 (AC 2), p.Pro176Arg at 7.20e-07 (AC 1) and p.Arg237Pro absent, with zero homozygotes for any of them. The 129 VUS against 54 P/LP records gives a VUS fraction of 50% among classified records, so in practice a KISS1R molecular diagnosis rests on segregation plus functional assay rather than on the variant call alone.

Functional support comes from the founding report: "Affected patients in the index pedigree were homozygous for an L148S mutation in GPR54, and an unrelated proband with idiopathic hypogonadotropic hypogonadism was determined to have two separate mutations, R331X and X399R", and "The in vitro transfection of COS-7 cells with mutant constructs demonstrated a significantly decreased accumulation of inositol phosphate" ([PMID: 14573733](https://pubmed.ncbi.nlm.nih.gov/14573733/)). The nonsense allele c.969C>A p.Tyr323Ter recurs in an independent clinical report in compound heterozygous form with the novel c.170T>C p.Leu57Pro: "In molecular analysis of the index case, a compound heterozygous mutation was determined in KISS1R gene c.969C>A (p.Y323X) (known pathogenic) and c.170T>C (p.L57P) (novel)" ([PMID: 30905142](https://pubmed.ncbi.nlm.nih.gov/30905142/)).

{{figure:plot_1.png|caption=ClinVar KISS1R variant spectrum. Classification counts across 260 germline records, and consequence types among pathogenic and likely pathogenic small variants, 62% of which are protein-truncating.}}

### <i class="fa-solid fa-chart-column"></i> Finding 3: HH8 is the purest reproductive form of congenital hypogonadotropic hypogonadism

The HPO annotation for OMIM:614837 / MONDO:0013910 contains 16 terms. Five carry a 6/6 denominator: Hypogonadotropic hypogonadism (HP:0000044), Absence of pubertal development (HP:0008197), Decreased circulating LH (HP:0030344), Decreased circulating FSH (HP:0030341) and Juvenile onset (HP:0003621). The remainder are Micropenis (HP:0000054), Decreased testicular size (HP:0008734), Cryptorchidism (HP:0000028), Azoospermia (HP:0000027), Primary amenorrhea (HP:0000786), Hypoplasia of the uterus (HP:0000013), Gynecomastia (HP:0000771), Osteopenia (HP:0000938), Delayed skeletal maturation (HP:0002750), Anosmia (HP:0000458, frequency "Occasional") and Autosomal recessive inheritance (HP:0000007).

Excluding inheritance and course modifiers, 3 of 14 phenotypes (21%) fall outside reproductive and endocrine organ systems, and two of those three (osteopenia, delayed bone age) are downstream consequences of sex steroid deficiency. Across 11 CHH loci the non-reproductive fraction ranges from 0% to 74%:

| Gene | Disease | Non-reproductive HPO fraction |
|---|---|---|
| KISS1 | HH11 | 0% (0/7) |
| GNRH1 | HH12 | 15% (2/13) |
| **KISS1R** | **HH8** | **21% (3/14)** |
| TACR3 | HH11 | 29% (2/7) |
| GNRHR | HH7 | 30% (3/10) |
| ANOS1 | HH1 | 42% (10/24) |
| FGF8 | HH6 | 50% (6/12) |
| PROK2 | HH4 | 57% (8/14) |
| CHD7 | HH5 | 67% (4/6) |
| PROKR2 | HH3 | 71% (12/17) |
| FGFR1 | HH2 | 74% (17/23) |

Fisher exact test comparing KISS1R (3/14) against the pooled GnRH-neuron-migration and olfactory group ANOS1 + FGFR1 + CHD7 + FGF8 + PROKR2 (49/82, 60%) gives OR = 0.184, p = 0.0096. Jaccard similarity of HPO profiles places HH8 closest to its own ligand gene KISS1 (0.375) and to GNRHR (0.368), then GNRH1 (0.333), PROK2 (0.304) and TACR3 (0.294), and furthest from ANOS1 (0.273) and FGFR1 (0.219).

The ontology-level signal separates two mechanistic classes of CHH. Genes acting on GnRH neuron migration and olfactory placode development (ANOS1, FGFR1, FGF8, PROKR2, CHD7) carry cleft palate, synkinesia, hearing loss, renal agenesis and olfactory bulb aplasia. Genes acting on the kisspeptin-GnRH secretory cascade (KISS1, KISS1R, GNRH1, GNRHR, TAC3, TACR3) produce reproductive failure and little else. KISS1R sits in the second class. The "with or without anosmia" in the disease name misdescribes the typical presentation: anosmia is annotated only as occasional, and the clinical literature calls this condition normosmic CHH. "By contrast, the less common kisspeptin-1 receptor (KISS1R) mutation is more frequently observed in normosmic patients" ([PMID: 41623313](https://pubmed.ncbi.nlm.nih.gov/41623313/)); "KISS1R mutations have been reported in few patients with normosmic congenital hypogonadotropic hypogonadism (nCHH) (OMIM #146110)" ([PMID: 23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/)).

{{figure:plot_4.png|caption=Full HPO profile for KISS1R HH8 and Jaccard overlap with other hypogonadotropic hypogonadism loci. HH8 is closest to its own ligand gene KISS1 (0.375) and to GNRHR (0.368), and furthest from FGFR1 (0.219).}}

{{figure:plot_5.png|caption=Non-reproductive phenotype burden across 11 congenital hypogonadotropic hypogonadism loci. KISS1R carries 3 of 14 non-reproductive HPO terms (21%) against 60% for the pooled GnRH-migration and olfactory genes, Fisher OR 0.184, p = 0.0096.}}

### <i class="fa-solid fa-heart-pulse"></i> Finding 4: The lesion is strictly upstream of the GnRH neuron

Pharmacological dissection places the block at the kisspeptin-to-GnRH-neuron step, with intact machinery on both sides of it.

The upstream probe fails. Intravenous kisspeptin-54 at 6.4 nmol/kg raised LH by a median 12.5 IU/L in 21 healthy men against 0.4 IU/L in 21 men with CHH, with perfect discrimination (AUC 1.0, 95% CI 1.0-1.0) against 0.88 for GnRH. "Maximal luteinizing hormone (LH) rise after KP54 was significantly greater in healthy men (12.5 iU/L) than in men with CHH (0.4 iU/L; p < 0.0001)" ([PMID: 33227799](https://pubmed.ncbi.nlm.nih.gov/33227799/)).

The downstream machinery is intact and recoverable. In a woman homozygous for KISS1R c.953T>C (p.Leu318Pro) in TM7, "Signaling via the mutated receptor was profoundly impaired in HEK293-transfected cells. The mutated receptor was not detected on the membrane of HEK293-transfected cells. After several pulsatile GnRH therapy cycles, an LH surge with ovulation and pregnancy was obtained" ([PMID: 30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/)). In a man compound heterozygous for p.Leu102Pro and p.Ter399Arg, pulsatile GnRH restored pulsatile LH, and combined gonadotropins then induced spermatogenesis and a live birth ([PMID: 23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/)). In two siblings homozygous for c.182C>A (p.Ser61Ter), "The male patient received 1 year of pulsatile GnRH therapy, resulting in significant clinical improvements, including markedly increased testicular volume (from 0.9 to 5.6 mL), penile growth, and the resolution of gynecomastia", with pituitary height rising from 3.5 to 4.5 mm ([PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)).

Receptor-level mechanism is documented in three cell systems. Patient alleles reduce inositol phosphate accumulation in COS-7 cells ([PMID: 14573733](https://pubmed.ncbi.nlm.nih.gov/14573733/)). The TM7 allele p.Tyr313His "affects a highly conserved amino acid, perturbs the conformation of the transmembrane segment, and impairs MAP kinase signaling and intracellular calcium release" ([PMID: 23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/)). The alleles R38P, P46Q, S125L and R198G reduce cell-surface receptor expression with proportional loss of inositol phosphate production ([PMID: 40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/)).

A fourth strand constrains therapy. Continuous rather than pulsatile receptor stimulation desensitises KISS1R. In juvenile male rhesus monkeys given continuous metastin 45-54, "Although the NMDA and GnRH boluses were able to elicit LH pulses, that of hu metastin 45-54 was not, demonstrating functional integrity of GnRH neurons (NMDA) and GnRH receptors (NMDA and GnRH) but desensitization of GPR54" ([PMID: 16469799](https://pubmed.ncbi.nlm.nih.gov/16469799/)).

### <i class="fa-solid fa-circle-xmark"></i> Finding 5 (negative): no transmembrane hot spot in KISS1R

UniProt Q969F8 gives the topology of the 398-residue receptor: extracellular N-terminus 1-46; TM1 47-67; cytoplasmic 68-78; TM2 79-101; extracellular loop 1 102-120; TM3 121-138; cytoplasmic loop 2 139-157; TM4 158-178; extracellular loop 2 179-202; TM5 203-223; cytoplasmic loop 3 224-263; TM6 264-284; extracellular loop 3 285-305; TM7 306-328; cytoplasmic tail 329-398. N-glycosylation sites sit at N10, N18 and N28, a disulfide at C115.

Mapping 14 reported pathogenic residues gives p.Ser61Ter (TM1), p.Leu102Pro (ECL1), p.Trp108Ter (ECL1), p.Leu148Ser (CL2), p.Trp167Ter (TM4), p.Pro176Arg (TM4), p.Arg237Pro (CL3), p.Cys310Ter (TM7), p.Tyr313His (TM7), p.Leu318Pro (TM7), p.Tyr323Ter (TM7), p.Arg331Ter (C-tail), p.Cys340Ter (C-tail) and p.Ter399Arg (beyond the chain). Truncating P/LP alleles span residues 51 to 340, from TM1 to the C-terminal tail.

Pathogenic missense are not enriched in transmembrane helices: 3 of 6 (50%) against a gnomAD background of 514 of 1,521 parseable missense (33.8%), one-sided Fisher OR = 1.96, p = 0.3298, with TM helices occupying 37% of the chain. gnomAD missense by compartment is cytoplasmic 579, TM 514, extracellular 428. Any change preventing the receptor reaching the plasma membrane or coupling to Gq/11 is sufficient to cause disease, which is what a complete-loss recessive model predicts. <i class="fa-solid fa-triangle-exclamation"></i> The test has only 6 pathogenic missense with a parseable position, so it excludes a strong clustering effect and not a weak one.

The contrast with the opposite-direction allele matters for interpretation. The activating p.Arg386Pro in the cytoplasmic tail causes central precocious puberty and leads to prolonged activation of intracellular signalling in response to kisspeptin ([PMID: 18272894](https://pubmed.ncbi.nlm.nih.gov/18272894/)). Position alone does not predict direction of effect in KISS1R, so novel missense require a functional assay.

{{figure:plot_6.png|caption=Structural mapping of pathogenic KISS1R variants onto the UniProt Q969F8 seven-transmembrane topology, with the test of transmembrane-helix enrichment against the gnomAD missense background. Pathogenic alleles occupy every compartment from TM1 to the cytoplasmic tail.}}

### <i class="fa-solid fa-circle-check"></i> Finding 6: mouse Kiss1r nulls phenocopy HH8, and the receptor is conserved in 371 species

Mouse Kiss1r is MGI:2148793 (NCBI Gene 114229, chromosome 10, synonyms Gpr54 and kiSS-1R). Alliance of Genome Resources returns 112 unique phenotype statements across 18 distinct genotypes. Of 111 informative statements, 72 (64.9%) fall in the hypothalamic-pituitary-gonadal axis:

| Category | n | Examples |
|---|---|---|
| Gonad and gamete | 25 | absent testes, small testis, arrest of spermatogenesis, azoospermia, oligozoospermia, decreased Leydig cell number, absent mature ovarian follicles, absent corpus luteum, anovulation |
| Accessory and external genitalia | 29 | small penis, absent male preputial gland, absent prostate gland, absent seminal vesicle, uterus hypoplasia, vagina atresia, abnormal anogenital distance, mammary gland hypoplasia |
| Gonadotropin and sex steroid | 6 | decreased circulating LH, FSH, testosterone and estradiol; abnormal hypothalamus morphology |
| Fertility and mating | 12 | male and female infertility, absent estrous cycle, failure of ejaculation |
| Puberty timing | 4 | delayed sexual maturation, absent sexual maturation, delayed vaginal opening, delayed balanopreputial separation |

Compared with the human HH8 HPO profile (12 of 15 reproductive), Fisher exact gives OR = 0.46, p = 0.382, that is, no detectable difference in the reproductive fraction. Non-reproductive mouse annotations include decreased bone mineral density and content, increased total body fat and decreased lean body mass, which parallel human HP:0000938 Osteopenia and the body composition changes of untreated hypogonadism.

Cell-type attribution comes from conditional genetics. The GnRH-neuron-specific Kiss1r knockout (GKirKO) reproduces the whole syndrome: "Both female and male GKirKO mice were infertile, having low serum LH and FSH levels. External abnormalities such as microphallus and decreased anogenital distance associated with failure of preputial gland separation were present in GKirKO males" ([PMID: 24422632](https://pubmed.ncbi.nlm.nih.gov/24422632/)). The reciprocal rescue works too, with a caveat: "Our data confirm that direct effects of kisspeptins on GnRH cells are sufficient to attain fertility. Yet, such direct actions appear to be insufficient to completely preserve proper functionality of gonadotropic axis, suggesting a role of kisspeptin signaling outside GnRH cells" ([PMID: 26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/)).

NCBI Gene lists 371 species with a KISS1R ortholog, 369 of them named KISS1R/Kiss1r/kiss1r, present in every vertebrate group sampled, from cartilaginous fish through amphibians, reptiles, marsupials and placental mammals.

> <i class="fa-solid fa-triangle-exclamation"></i> **Data-integrity note.** During this work, querying Alliance with MGI:1933388 returned situs inversus, polycystic kidney and cardiac looping phenotypes. That identifier is **Bicc1**, not Kiss1r. The correct mouse identifier is **MGI:2148793**, verified against NCBI Gene 114229. Any downstream knowledge base should use MGI:2148793.

{{figure:plot_7.png|caption=KISS1R ortholog conservation across vertebrate groups. 371 species carry an ortholog, spanning primates, rodents, ungulates, carnivores, marsupials, birds and reptiles, amphibians and cartilaginous fish.}}

{{figure:plot_8.png|caption=Classification of MGI mouse Kiss1r phenotype statements by organ system, used to test whether the mouse model reproduces the reproductive-only human phenotype.}}

{{figure:plot_9.png|caption=Mouse Kiss1r phenotypes are 64.9% confined to the hypothalamic-pituitary-gonadal axis (72 of 111 statements), statistically indistinguishable from the human HH8 HPO profile of 12 of 15 reproductive terms (Fisher p = 0.382).}}

### <i class="fa-solid fa-microscope"></i> Finding 7: expression is restricted to brain, pituitary and pancreas

Human Protein Atlas data for ENSG00000116014 give RNA tissue specificity "Group enriched" with distribution "Detected in some", and tissue-specific nTPM confined to brain 3.5, pancreas 1.3 and pituitary gland 1.0. Single-nuclei brain data give "Group enriched" across neuronal classes (Other Neuron 15.5, Excitatory 12.4, Inhibitory 10.3, Specialized neurotransmitter neurons 5.2, Neurosecretory 4.5 nCPM) with "Low region specificity". Single-cell enrichment outside brain reaches extravillous trophoblasts 75.5 and pancreatic acinar cells 108.5 nCPM. Annotated subcellular location is plasma membrane and vesicles. Protein class entries are G-protein coupled receptors, predicted membrane proteins, disease related genes and potential drug targets.

GTEx v8 bulk median TPM could not be retrieved for ENSG00000116014 at any GENCODE version tried, consistent with expression close to the bulk-RNA detection floor for a receptor restricted to a few thousand hypothalamic neurons. The functionally decisive population, the GnRH neurons, is far too small to dominate bulk tissue signal. Plasma-membrane plus vesicle localisation matches the trafficking defect seen for p.Leu318Pro, which fails to reach the HEK293 membrane. The extravillous trophoblast signal is the highest single-cell value and reflects the placental kisspeptin system, yet no placental phenotype is reported in HH8 patients, so that arm is either dispensable or compensated.

{{figure:plot_11.png|caption=KISS1R tissue expression from the Human Protein Atlas. Tissue-specific signal is confined to brain (3.5 nTPM), pancreas (1.3 nTPM) and pituitary gland (1.0 nTPM).}}

{{figure:plot_12.png|caption=Human Protein Atlas brain-region and single-cell-type specificity for KISS1R. Signal spreads across neuronal classes with low regional specificity, with high single-cell values in extravillous trophoblasts and pancreatic acinar cells.}}

### <i class="fa-solid fa-pills"></i> Finding 8: every treatment bypasses the receptor, and the one KISS1R-agonist therapeutic trial was terminated

ClinicalTrials.gov API v2, searched for kisspeptin, hypogonadotropic hypogonadism and Kallmann syndrome, returns 47 unique studies listing a congenital HH, Kallmann, GnRH-deficiency or delayed-puberty condition. Interventions cluster into five classes:

| Class | Representative trials |
|---|---|
| Pulsatile GnRH / gonadorelin | NCT00383656 (n = 270), NCT01976728 (LutrePulse, 10 µg/pulse, phase 3, n = 39), NCT02310074 (phase 4, n = 76), NCT02705014 |
| hCG with or without hMG/FSH | NCT01403532 (phase 4, n = 100), NCT02880280 (phase 4, n = 40), NCT03019575 (corifollitropin alfa + hCG, phase 3, n = 17), NCT02042638, NCT02728440, NCT03687606, NCT00064987 (terminated) |
| Sex steroid replacement | NCT01601327 (phase 4, n = 119), NCT02110368 |
| Kisspeptin 112-121 as a probe | NCT00914823 (n = 256), NCT01438034 (n = 24), NCT01438073 (n = 96), NCT01952782 (n = 61), NCT07224490 (recruiting, n = 40) |
| KISS1R agonist as therapy | <i class="fa-solid fa-circle-xmark"></i> NCT02369796 (TAK-448, phase 2a, n = 15), **TERMINATED** |

Large genotype-phenotype cohorts are NCT00494169 (n = 4,042), NCT01601171 (recruiting, n = 2,000), NCT05971836 (n = 854) and NCT00392756 (n = 624). The only patient-reported outcome study is NCT01914172 (health needs of patients with Kallmann syndrome, n = 249).

No therapy targets KISS1R itself. Every treatment supplies what the defective receptor fails to trigger: pulsatile GnRH when the pituitary route is wanted, hCG with hMG or FSH when direct gonadal stimulation is wanted, testosterone or estrogen when only virilisation or feminisation is the goal. The termination of NCT02369796 is the relevant negative therapeutic result, and it has two independent causes. An agonist cannot work on a receptor that is absent, and in patients whose receptor is intact continuous agonist exposure desensitises the system within hours ([PMID: 16469799](https://pubmed.ncbi.nlm.nih.gov/16469799/)). Kisspeptin 112-121 therefore has a diagnostic rather than a therapeutic role, exactly as its trial placement indicates.

The NCBI Genetic Testing Registry returns 56 tests that include KISS1R, from targeted single-gene assays through disease panels (Invitae Hypogonadotropic Hypogonadism Panel, Male Infertility Panel, Disorders of Sex Development Panel, Primary ovarian insufficiency panel, a deletion/duplication panel covering FGFR1, GNRH1, GNRHR, KISS1R, NELF and PROK2) to exome sequencing with CNV calling. One GTR entry maps KISS1R to the opposite phenotype, central precocious puberty 1 (OMIM 176400, autosomal dominant), recording the bidirectional genotype-phenotype relationship of this receptor.

{{figure:plot_10.png|caption=GTR genetic tests containing KISS1R (56 tests) and interventions tested across 47 registered congenital hypogonadotropic hypogonadism trials. Pulsatile GnRH and gonadotropins dominate; the single KISS1R-agonist therapeutic trial was terminated.}}

### <i class="fa-solid fa-dna"></i> Finding 9: no founder effect, and consanguinity carries the disease

gnomAD v4 exomes, PASS variants with LOFTEE high-confidence loss-of-function annotation, give cumulative allele frequency by genetic ancestry:

| Ancestry | AC/AN | q | Carrier rate |
|---|---|---|---|
| Finnish | 8/51,590 | 1.55e-04 | 1 in 3,224 |
| African/African American | 4/33,214 | 1.20e-04 | 1 in 4,152 |
| European (non-Finnish) | 106/1,109,242 | 9.56e-05 | 1 in 5,232 |
| Remaining | 4/60,052 | 6.66e-05 | 1 in 7,507 |
| Ashkenazi Jewish | 1/25,968 | 3.85e-05 | 1 in 12,984 |
| South Asian | 3/85,498 | 3.51e-05 | 1 in 14,250 |
| East Asian | 1/39,366 | 2.54e-05 | 1 in 19,683 |
| Admixed American | 0/44,192 | 0 | not observed |
| Middle Eastern | 0/5,734 | 0 | not observed (AN too small) |

Global cumulative q = 8.73e-05 (AC 127 / AN 1,454,856), carrier frequency 1 in 5,728. The spread between the highest and lowest non-zero ancestry is 6.1-fold, within sampling noise for alleles observed 1 to 8 times. No single allele is concentrated in one population: the two most frequent LoF alleles, 19-919984-CTG-C p.Tyr207GlnfsTer36 (AC 27) and 19-920013-GC-G p.Pro216ArgfsTer103 (AC 17), are confined to the European non-Finnish sample because it is the largest (AN about 1.11 million), and none reaches a frequency characteristic of a founder event. The third most frequent is the splice donor 19-920107-G-C (AC 13).

Predicted biallelic frequency under outbred Hardy-Weinberg is 1 in 131,229,833 globally. The measured picture gives roughly 1 in 300,000 to 1 in 2,500,000 for HH8 (CHH incidence 1/15,000 to 1/50,000, [PMID: 41623313](https://pubmed.ncbi.nlm.nih.gov/41623313/), times the KISS1R fraction of 2-5% of normosmic IHH, [PMID: 30905142](https://pubmed.ncbi.nlm.nih.gov/30905142/)), which is 50 to 400 times more common than random mating predicts. Consanguinity raises homozygosity by the inbreeding coefficient F (about 1/16 for first cousins) rather than by q squared, and the published families match: "A homozygous mutation (T305C) leading to a leucine substitution with proline (L102P) was found in three affected kindred (2 males and 1 female) from a consanguineous Saudi Arabian family" ([PMID: 31885997](https://pubmed.ncbi.nlm.nih.gov/31885997/)); a consanguineous Tunisian family with homozygous nonstop c.1195T>C p.Ter399Arg ([PMID: 31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/)); homozygous c.1010_1028del p.Val337AlafsTer82 in a Chinese patient, "an 11.5 years old Chinese patient who presented at birth with micropenis, microorchidia and bilateral cryptorchidism" ([PMID: 39262158](https://pubmed.ncbi.nlm.nih.gov/39262158/)); homozygous c.505+2T>G ([PMID: 41623313](https://pubmed.ncbi.nlm.nih.gov/41623313/)); homozygous c.182C>A p.Ser61Ter siblings ([PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)). Compound heterozygosity appears in a non-consanguineous family ([PMID: 30905142](https://pubmed.ncbi.nlm.nih.gov/30905142/)).

Two practical consequences follow. Population carrier screening for KISS1R is not justified at a carrier rate of 1 in 5,728 with no recurrent allele, while targeted carrier testing of the partner and of relatives in a family with a known variant is informative. Case ascertainment should expect novel, family-specific variants, so a test limited to previously reported alleles will miss most cases, and panel or exome sequencing with deletion/duplication analysis is required.

{{figure:plot_13.png|caption=KISS1R loss-of-function carrier burden and predicted biallelic frequency by gnomAD genetic ancestry. The 6.1-fold spread across non-zero ancestries and the absence of a concentrated allele rule out a founder effect.}}

---

## Mechanistic model

### Causal chain

1. A biallelic loss-of-function variant in KISS1R (nonsense, frameshift, canonical splice, stop-loss, whole-gene or intragenic deletion, or a folding/trafficking-disrupting missense) **leads to** absence of functional kisspeptin receptor protein at the cell surface. For truncating alleles the route is nonsense-mediated decay or a truncated product lacking the transmembrane core (**inferred**, not demonstrated in patient tissue). For missense alleles the route is demonstrated: reduced cell-surface receptor with proportional loss of signalling ([PMID: 40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/)) and complete failure of membrane delivery for p.Leu318Pro ([PMID: 30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/)).
2. Loss of surface KISS1R on GnRH neurons **results in** failure of kisspeptin, released by KNDy neurons of the arcuate/infundibular nucleus and by preoptic neurons, to bind its receptor.
3. Failure of ligand binding **leads to** no activation of Gq/11, therefore no phospholipase C beta activation, no PIP2 hydrolysis, no inositol trisphosphate or diacylglycerol generation, no intracellular Ca2+ mobilisation and no downstream ERK/MAPK activation (**demonstrated in vitro**, PMIDs 14573733, 23349759, 40680729).
4. Absent Ca2+ and MAPK signalling in the GnRH neuron **results in** failure to generate synchronised, pulsatile GnRH secretion (**inferred in humans** from pharmacology, **demonstrated** in rodent conditional knockouts).
5. Absent pulsatile GnRH in the hypophyseal portal circulation **leads to** no GnRH receptor activation on pituitary gonadotropes, therefore no LH and FSH synthesis or release (**demonstrated clinically**: low LH and FSH in 6/6 annotated patients).
6. Absent LH and FSH **results in** no Leydig cell testosterone and no Sertoli-cell-supported spermatogenesis in males, and no follicular development, estradiol or ovulation in females (**demonstrated** by gonadal phenotypes and their reversal on gonadotropin therapy).
7. Absent sex steroids and gametes **lead to** absent or arrested puberty, micropenis, cryptorchidism, small testes, azoospermia, primary amenorrhea, uterine hypoplasia and infertility.
8. **Branch A (bone):** absent sex steroids **result in** failure to accrue peak bone mass and continued unopposed resorption, leading to osteopenia (HP:0000938) and delayed skeletal maturation (HP:0002750).
9. **Branch B (olfaction, occasional):** anosmia occurs in a minority. KISS1R is not required for olfactory bulb development or GnRH neuron migration, and the path from receptor loss to anosmia is not established (**inferred, weak evidence**; coincidence or an unrecognised second locus is the most parsimonious reading).
10. **Branch C (therapeutic bypass):** supplying pulsatile GnRH downstream of the lesion **results in** restoration of the whole axis including ovulation, spermatogenesis and live birth, which confirms that steps 5 to 7 are intact and that the lesion is confined to step 2.

```dot
digraph hh8 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "Biallelic KISS1R\nloss of function" -> "No surface receptor\non GnRH neuron";
  "No surface receptor\non GnRH neuron" -> "No Gq/11, PLC beta\nno IP3, Ca2+, ERK";
  "No Gq/11, PLC beta\nno IP3, Ca2+, ERK" -> "No pulsatile\nGnRH secretion";
  "No pulsatile\nGnRH secretion" -> "Gonadotropes unstimulated\nlow LH and FSH";
  "Gonadotropes unstimulated\nlow LH and FSH" -> "Gonads unstimulated\nno steroids, no gametes";
  "Gonads unstimulated\nno steroids, no gametes" -> "Absent puberty\nmicropenis, amenorrhea\ninfertility";
  "Gonads unstimulated\nno steroids, no gametes" -> "Osteopenia\ndelayed bone age";
  "Biallelic KISS1R\nloss of function" -> "Anosmia\n(occasional)" [style=dashed];
  "Pulsatile GnRH\nor hCG + FSH" -> "Gonadotropes unstimulated\nlow LH and FSH" [label="bypass"];
  "Kisspeptin-54\nchallenge" -> "No surface receptor\non GnRH neuron" [label="no LH rise"];
}
```

### Where the lesion sits, and what that predicts

| Probe or therapy | Acts at | Result in KISS1R disease | Interpretation |
|---|---|---|---|
| Kisspeptin-54 IV | KISS1R on GnRH neuron | LH rise 0.4 IU/L against 12.5 in health, AUC 1.0 | Receptor step is broken |
| GnRH stimulation test | GnRH receptor on gonadotrope | Pituitary responds | Step 5 intact |
| Pulsatile GnRH pump | GnRH receptor on gonadotrope | LH pulses, ovulation, spermatogenesis, live birth | Steps 5-7 intact |
| hCG with hMG or FSH | LH and FSH receptors on gonad | Testicular growth, spermatogenesis | Step 6 intact |
| KISS1R agonist (TAK-448) | KISS1R | Trial terminated | No target; desensitisation where receptor is intact |

---

## The 15 disease characteristics sections

### 1. Disease information

HH8 is a Mendelian, autosomal recessive form of isolated congenital hypogonadotropic hypogonadism. Affected individuals have absent or incomplete spontaneous puberty, low or inappropriately normal LH and FSH against low sex steroids, and normal remaining pituitary function. Smell is usually normal, so HH8 is a normosmic disorder in most patients; the OMIM title retains "with or without anosmia" because anosmia has been reported occasionally.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013910 |
| OMIM | 614837 (phenotype); 604161 (KISS1R gene) |
| Orphanet | ORPHA:174590 (normosmic congenital hypogonadotropic hypogonadism); ORPHA:432 (Kallmann syndrome) as the sibling entry |
| ICD-10 | E23.0 (hypopituitarism, including idiopathic GnRH deficiency and Kallmann syndrome) |
| ICD-11 | 5A61.0 (central hypogonadism) |
| MeSH | D007006 (Hypogonadism); D017436 (Kallmann Syndrome) |
| HGNC | HGNC:4510 |
| UniProt | Q969F8 |
| Ensembl | ENSG00000116014 |
| NCBI Gene | 84634 |

Synonyms: KISS1R hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in KISS1R; HH8; GPR54-related normosmic idiopathic hypogonadotropic hypogonadism; isolated GnRH deficiency, KISS1R type.

Information source: disease-level aggregated resources (OMIM, MONDO, HPO, ClinVar, gnomAD) plus individual case reports and small family series. There is no HH8-specific registry and no EHR-derived cohort. The HPO annotation rests on a denominator of 6 patients for its core terms, which is the practical limit of the published case base.

### 2. Etiology

**Primary cause.** Biallelic (homozygous or compound heterozygous) loss-of-function variants in KISS1R. Monogenic, with no established environmental contribution.

**Genetic risk factors.** The causal variants are the risk factor. Heterozygous carriers are unaffected (pLI 1.8e-06, o/e LoF 0.862). Three heterozygous KISS1R missense variants were reported in men with non-obstructive azoospermia: "Three heterozygous missense variants in KISS1R were identified in three patients, respectively... Two of these three variants, p.A211T and p.G186E, had been reported in the ExAC and dbSNP database, respectively, while the other variant p.A301D was novel" ([PMID: 31821609](https://pubmed.ncbi.nlm.nih.gov/31821609/)). That is a candidate susceptibility signal at VUS level, not established causation.

**Modifier genes.** Oligogenicity is documented across CHH as a class. No KISS1R-specific modifier has been validated, so digenic contributions involving KISS1R remain open. <i class="fa-solid fa-circle-question"></i>

**Environmental risk factors.** None established. Consanguinity is the dominant non-allelic determinant of who becomes affected, and it is a mating-structure factor rather than an exposure.

**Protective factors.** None known. gnomAD contains no KISS1R allele with a protective association. A functional second allele is the only protective state that matters.

**Gene-environment interactions.** The physiologically relevant interaction runs in the opposite direction: energy balance, leptin and metabolic state regulate KISS1 (ligand) expression in the arcuate nucleus. In a patient with no functional receptor that regulation has no target, which is one reason HH8 lacks the nutritional reversibility of functional hypothalamic amenorrhea. Mouse data separate the two arms: "Our data support a global role of kisspeptin signaling in the control of body weight and metabolic homeostasis, with a dominant contribution of gonadal hormone-dependent actions" ([PMID: 31226351](https://pubmed.ncbi.nlm.nih.gov/31226351/)).

### 3. Phenotypes

| HPO term | Name | Type | Frequency | Onset | Course |
|---|---|---|---|---|---|
| HP:0000044 | Hypogonadotropic hypogonadism | Laboratory and clinical | 6/6 | Congenital lesion, detected at expected puberty | Stable, lifelong untreated |
| HP:0008197 | Absence of pubertal development | Clinical sign | 6/6 | Over 13 y girls, over 14 y boys | Stable |
| HP:0030344 | Decreased circulating LH | Laboratory (LOINC 10501-5) | 6/6 | Minipuberty and puberty | Stable |
| HP:0030341 | Decreased circulating FSH | Laboratory (LOINC 15067-2) | 6/6 | As above | Stable |
| HP:0003621 | Juvenile onset | Onset modifier | 6/6 | - | - |
| HP:0000054 | Micropenis | Physical | Males, subset | Birth | Static, treatable |
| HP:0008734 | Decreased testicular size | Physical | Males, common | Childhood onward | Static |
| HP:0000028 | Cryptorchidism | Physical | Males, subset | Birth | Static, may need surgery |
| HP:0000027 | Azoospermia | Laboratory | Males, untreated | Post-pubertal | Reversible with therapy |
| HP:0000786 | Primary amenorrhea | Clinical sign | Females | Adolescence | Reversible with therapy |
| HP:0000013 | Hypoplasia of the uterus | Imaging | Females | Adolescence | Reversible with estrogen |
| HP:0000771 | Gynecomastia | Physical | Subset | Adolescence or during hCG therapy | Variable |
| HP:0000938 | Osteopenia | Imaging (DXA) | Common if untreated | Progressive from adolescence | Progressive, partly reversible |
| HP:0002750 | Delayed skeletal maturation | Imaging | Common | Childhood | Resolves with treatment |
| HP:0000458 | Anosmia | Clinical sign | Occasional | Congenital | Static, not treatable |
| HP:0000007 | Autosomal recessive inheritance | Inheritance | - | - | - |

Severity ranges from complete absence of puberty with micropenis and cryptorchidism to partial puberty with arrest. The endocrine deficit is static. The two features that progress are osteopenia and, in untreated adults, the psychosocial burden of absent secondary sexual characteristics and infertility.

**Quality of life.** No HH8-specific instrument data exist. The relevant evidence is NCT01914172 (n = 249) covering the wider CHH population. The domains affected are body image during adolescence, sexual function, fertility and the consequences of delayed diagnosis. Hormone replacement addresses most of it, including the skeletal component: "For patients with one of the many causes of hypogonadism, sex hormone replacement therapy may be prescribed to stimulate sexual development... It has equally important and highly beneficial effects on bone mineral density" ([PMID: 15649098](https://pubmed.ncbi.nlm.nih.gov/15649098/)).

### 4. Genetic and molecular information

Causal gene KISS1R, HGNC:4510, OMIM 604161, chr19p13.3, 5 exons, 398 amino acids. Variant spectrum, classification and allele frequencies are given in Finding 2; structural distribution in Finding 5.

**Somatic against germline.** All disease-causing variants are germline. KISS1R is not a recurrent somatic cancer driver; the KISS1/KISS1R system appears in cancer literature as a metastasis suppressor pathway, a separate biology from HH8.

**Functional consequence.** Loss of function, demonstrated in COS-7, HEK293 and CHO assays (Finding 4). KISS1R homo-oligomerises and wild-type co-expression rescues mutant function ([PMID: 40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/)), which explains normal heterozygotes and the absence of dominant-negative alleles.

**Modifier genes.** None validated for KISS1R.

**Epigenetics.** No disease-specific human finding. In rats, Kiss1 and Kiss1r promoter methylation changes across the pubertal transition: "Both Kiss1 and Kiss1r showed highly significant puberty-specific differential promoter methylation patterns" ([PMID: 25512707](https://pubmed.ncbi.nlm.nih.gov/25512707/)). That bears on normal puberty timing rather than on HH8 pathogenesis. The gene is not imprinted and no methylation-based diagnostic exists.

**Chromosomal abnormalities.** ClinVar lists 27 copy number gains, 19 deletions, 6 duplications and 5 copy number losses overlapping KISS1R, mostly large 19p13.3 events reported as part of broader CNV assessment. A dedicated deletion/duplication panel covering FGFR1, GNRH1, GNRHR, KISS1R, NELF and PROK2 exists in GTR, so intragenic CNV is a recognised but uncommon mechanism. No translocation or inversion mechanism is established.

**Ontology.** GO:0004930 G protein-coupled receptor activity; GO:0038181 kisspeptin receptor activity; GO:0007186 G protein-coupled receptor signaling pathway; GO:0007200 phospholipase C-activating GPCR signaling pathway.

### 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> Not applicable as a cause. HH8 is fully explained by biallelic KISS1R variants.

Toxins, radiation and occupational exposure have no reported contribution. CTD lists chemical-KISS1R interactions, for example endocrine-disrupting compounds altering Kiss1/Kiss1r expression in rodents: "Both ZEA and EE2 accelerated the vaginal opening, increased the uterine weight and the number of antral follicles in the ovary, and resulted in the increased central expression of gnrh" ([PMID: 26248220](https://pubmed.ncbi.nlm.nih.gov/26248220/)). Those compounds affect the normal kisspeptin system and do not cause or modify HH8.

Lifestyle does not cause the disease. Energy deficit, excessive exercise and eating disorders cause functional hypothalamic hypogonadism, a differential diagnosis rather than a modifier. No infectious agent causes or triggers HH8.

### 6. Mechanism and pathophysiology

The ordered causal chain and the Graphviz diagram are given in the Mechanistic model section above. Supporting detail follows.

**Molecular pathways.** KEGG hsa04080 (neuroactive ligand-receptor interaction); Reactome R-HSA-375276 (peptide ligand-binding receptors) and R-HSA-416476 (G alpha (q) signalling events). The receptor couples to Gq/11, and signalling output is measured as inositol phosphate accumulation, intracellular calcium and ERK phosphorylation.

**Cellular processes.** Receptor trafficking and plasma membrane delivery (the step that fails for missense alleles), GPCR desensitisation and internalisation (relevant to therapy), neuropeptide secretion. GO:0007204 positive regulation of cytosolic calcium ion concentration; GO:0007268 chemical synaptic transmission; GO:0032870 cellular response to hormone stimulus; GO:0042698 ovulation cycle.

**Protein dysfunction.** Loss of function throughout, with no aggregation and no dominant negative.

**Metabolic changes.** No primary metabolic defect. Secondary effects of hypogonadism include increased fat mass and reduced lean mass, matched in mouse Kiss1r nulls by increased total body fat and decreased lean body mass.

**Immune involvement.** None. HH8 is not autoimmune or inflammatory.

**Tissue damage mechanisms.** None in the conventional sense. There is no cell death, fibrosis, ischemia or oxidative injury. GnRH neurons are present and functional and are not receiving their activating input. This is a signalling failure, which is why the disease is pharmacologically reversible while structural CHH with absent olfactory bulbs is not.

**Biochemical abnormality.** Receptor dysfunction: a GPCR that cannot transduce its ligand. Measured patient biochemistry is low LH, low FSH, low testosterone or estradiol, normal prolactin and normal remaining anterior pituitary axes.

**Molecular profiling.** No HH8 transcriptomic, proteomic, metabolomic or lipidomic dataset exists. Expression data come from Human Protein Atlas single-cell and single-nuclei atlases (Finding 7). GTEx bulk returns no usable median TPM. No CRISPR or RNAi screen has nominated KISS1R modifiers relevant to this disease.

**Cell types (CL).** CL:0008025 neurosecretory cell; CL:0000540 neuron (GnRH neuron); CL:0000217 gonadotroph; CL:0000593 Leydig cell; CL:0000216 Sertoli cell; CL:0000501 granulosa cell.

### 7. Anatomical structures affected

**Primary organs.** Hypothalamus (UBERON:0001898), specifically the arcuate/infundibular nucleus (UBERON:0001916) holding KNDy kisspeptin neurons and the preoptic area (UBERON:0001893) holding GnRH cell bodies. Anterior pituitary (UBERON:0002196, within UBERON:0000007). Testis (UBERON:0000473) and ovary (UBERON:0000992). Brain overall UBERON:0000955; pancreas UBERON:0001264 carries expression without a disease phenotype.

**Secondary organs.** Uterus (UBERON:0000995), penis (UBERON:0000989), breast (UBERON:0000310), bone (UBERON:0001474), olfactory bulb (UBERON:0002264) in the occasional anosmic patient.

**Body systems.** Endocrine (primary), nervous (the hypothalamic neurons carrying the receptor), reproductive (the effector), skeletal (secondary).

**Tissue level.** Nervous tissue in the hypothalamus; glandular epithelium in pituitary and gonads.

**Cell populations.** The GnRH neuron is the cell in which the lesion is expressed and whose silence produces the whole disease, settled by mouse conditional genetics ([PMID: 24422632](https://pubmed.ncbi.nlm.nih.gov/24422632/), [PMID: 26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/)).

**Subcellular level.** Plasma membrane (GO:0005886) and vesicles (GO:0031982). UniProt annotates a seven-pass membrane protein. The failure point for missense alleles is delivery to the plasma membrane, so the endoplasmic reticulum (GO:0005783) is where mutant protein is retained (**inferred** from the surface-expression assays).

**Lateralization.** Bilateral and symmetric. Cryptorchidism may be unilateral or bilateral in an individual.

### 8. Temporal development

**Onset.** The lesion is congenital. Clinical recognition occurs in one of three windows. Neonatal: micropenis and cryptorchidism in male infants reflect failure of the fetal and neonatal gonadotropin surge, as in the homozygous c.1010_1028del patient ([PMID: 39262158](https://pubmed.ncbi.nlm.nih.gov/39262158/)). Minipuberty (first 6 months): the postnatal LH/FSH/testosterone surge is absent or blunted, a diagnostic window of opportunity decades ahead of the usual one. Adolescence: no pubertal development by 13 years in girls or 14 years in boys (HP:0003621 Juvenile onset).

**Onset pattern.** Insidious. There is no acute event; the disease is defined by something that fails to happen.

**Stages.** No formal staging. Practically: prepubertal, expected-pubertal (the diagnostic window) and adult untreated.

**Progression rate and course.** The endocrine deficit is static and lifelong without treatment. Bone mineral density declines progressively from adolescence if sex steroids are not replaced. Life expectancy is normal.

**Remission.** Spontaneous reversal is documented in CHH as a class: "Approximately 10% of male individuals with CHH undergo reversal with sustained hypothalamic-pituitary-gonadal (HPG) axis activation and/or fertility after discontinuing hormonal treatment", and "Pathogenic variants in GNRHR favor reversal while ANOS1 variants virtually exclude HPG axis recovery" ([PMID: 41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/)). Kisspeptin responsiveness tracks reversal: "Individuals with sustained reversal of their hypogonadotropism (spontaneous LH pulses) responded to exogenous kisspeptin with a GnRH-induced LH pulse. Individuals who had reversal but then subsequently suffered relapse of their IHH (loss of spontaneous LH pulsatility) did not respond to kisspeptin" ([PMID: 27214398](https://pubmed.ncbi.nlm.nih.gov/27214398/)); "All subjects with abiding IHH failed to demonstrate a GnRH-induced LH response to exogenous kisspeptin. In contrast, the subject who achieved reversal of his hypogonadotropism demonstrated a robust response" ([PMID: 25226293](https://pubmed.ncbi.nlm.nih.gov/25226293/)). <i class="fa-solid fa-circle-question"></i> For KISS1R specifically, reversal is not established and should not be assumed. One patient with the homozygous nonstop c.1195T>C allele recovered hypothalamic-pituitary-adrenal axis function at 20.8 years ([PMID: 31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/)), which is a different axis.

**Critical periods.** Fetal and neonatal minipuberty for genital development and early diagnosis; adolescence for induction of puberty at a physiologically appropriate age, which matters for peak bone mass, final height, body composition and psychosocial development; adulthood for fertility induction, achievable at any age over months of therapy. The gonad retains capacity long after the missed pubertal window, as the 0.9 to 5.6 mL testicular volume response over one year demonstrates ([PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)).

### 9. Inheritance and population

Inheritance is autosomal recessive (HP:0000007), confirmed by the gnomAD constraint profile, by the absence of affected heterozygous parents, and by in vitro rescue of mutant receptor by co-expressed wild type. Carrier frequencies, the absence of a founder effect and the consanguinity argument are given in Finding 9.

**Prevalence and incidence.** No HH8-specific figure exists. Derived estimate 1 in 300,000 to 1 in 2,500,000 (0.04 to 0.33 per 100,000). Treat as an order-of-magnitude estimate.

**Penetrance.** Complete for the biochemical phenotype in reported biallelic cases. **Expressivity** is variable, running from complete absence of puberty with neonatal micropenis to partial puberty, with sibling differences at the same genotype.

**Anticipation.** Not applicable; there is no repeat expansion mechanism.

**Germline mosaicism.** Not reported for KISS1R. Recurrence risk counselling rests on the standard recessive 25%.

**Sex ratio.** Genotype frequency is equal. Ascertainment is male-biased, because micropenis and cryptorchidism give boys a neonatal presentation girls do not have. The HPO profile reflects this, with more male-specific than female-specific terms.

**Geographic distribution.** No endemic area. Reported families come from Saudi Arabia, Tunisia, China, Turkey and Europe, tracking where consanguineous unions and specialist reproductive endocrinology services overlap.

**Age distribution.** Diagnosis clusters in adolescence and early adulthood, with a minority in infancy and a minority at infertility presentation in the twenties or thirties.

### 10. Diagnostics

**Laboratory tests.** Serum LH (LOINC 10501-5) and FSH (LOINC 15067-2), low or inappropriately normal; testosterone (LOINC 2986-8) or estradiol (LOINC 2243-4), low; remaining anterior pituitary axes normal (prolactin, TSH and free T4, IGF-1, morning cortisol or ACTH stimulation). Normality of the other axes distinguishes isolated GnRH deficiency from combined pituitary hormone deficiency. <i class="fa-solid fa-triangle-exclamation"></i> The Tunisian nonstop family is the exception, with reduced cortisol secretion and complete growth hormone deficiency alongside the HH ([PMID: 31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/)). Ferritin and iron studies exclude haemochromatosis in adults. Karyotype excludes Klinefelter and Turner syndrome.

**Biomarkers.** Inhibin B and anti-Mullerian hormone reflect Sertoli cell mass and help separate CHH from constitutional delay in boys, with imperfect discrimination.

**Functional tests.** Kisspeptin-54 challenge is the most informative probe and is diagnostic for the HH8 mechanism, failing by definition because the receptor being probed is the missing one ([PMID: 33227799](https://pubmed.ncbi.nlm.nih.gov/33227799/)). GnRH stimulation separates pituitary from hypothalamic failure. hCG stimulation confirms Leydig cell capacity. Overnight frequent LH sampling demonstrates absent pulsatility. Formal olfactory testing (University of Pennsylvania Smell Identification Test) is required in every CHH workup; most HH8 patients test normosmic.

**Imaging.** MRI of the hypothalamic-pituitary region with dedicated olfactory bulb and sulcus sequences, normal in the usual HH8 case, which distinguishes it from Kallmann syndrome with olfactory bulb aplasia. Pituitary height can be reduced from disuse and recovers with therapy (3.5 to 4.5 mm over one year, [PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)). Pelvic ultrasound shows a small uterus and prepubertal ovaries; testicular ultrasound shows reduced volume; bone age radiograph is delayed; DXA shows osteopenia.

**Genetic testing.** A multigene CHH panel is the correct first-line test, because KISS1R explains only 2-5% of normosmic IHH and the clinical picture does not identify the gene. Exome or genome sequencing with CNV calling follows a negative panel, catching oligogenic contributions and alternative diagnoses. Deletion/duplication analysis must be included given 19 deletions, 6 duplications and multi-exon events such as c.520_738+70del in ClinVar. Targeted single-gene testing is appropriate only for cascade testing once the familial variant is known. Karyotype excludes sex chromosome aneuploidy; chromosomal microarray only if a syndromic picture suggests a contiguous gene event. <i class="fa-solid fa-circle-xmark"></i> FISH, mitochondrial DNA testing and repeat expansion testing have no role.

**Omics-based diagnostics.** No established role. RNA studies on blood cannot assess a gene expressed only in brain, pituitary and pancreas, so splice variants of uncertain effect require minigene or in vitro assay rather than patient RNA.

**Clinical criteria.** No formally codified criteria set. The operational diagnosis is absent or incomplete puberty by 13 years (girls) or 14 years (boys), low sex steroids with low or normal LH and FSH, normal remaining pituitary function, normal pituitary MRI, no systemic illness or energy deficit to explain it, plus a causal genotype where available.

**Differential diagnosis.**

| Condition | Distinguishing feature |
|---|---|
| Constitutional delay of growth and puberty | Self-resolving; family history of late puberty; the commonest and hardest distinction |
| Kallmann syndrome (ANOS1, FGFR1, PROKR2, CHD7, FGF8) | Anosmia with olfactory bulb aplasia on MRI; renal agenesis, synkinesia, dental agenesis, cleft lip or palate, hearing loss by gene |
| Other normosmic CHH (GNRHR, GNRH1, TACR3, TAC3, KISS1) | Clinically indistinguishable; separated by genotype. KISS1 is the nearest phenotypic neighbour (Jaccard 0.375) |
| Primary hypogonadism, Klinefelter, Turner | LH and FSH high; karyotype |
| Combined pituitary hormone deficiency, pituitary tumour, craniopharyngioma | Other pituitary axes abnormal; abnormal MRI |
| Functional hypothalamic amenorrhea, anorexia nervosa, athletic amenorrhea | Energy deficit history; reversible with weight restoration |
| Hyperprolactinaemia | Elevated prolactin |
| Haemochromatosis | Elevated ferritin and transferrin saturation; adult onset |
| CHARGE syndrome (CHD7) | Coloboma, choanal atresia, heart defect, ear anomalies |
| Prader-Willi, Bardet-Biedl | Obesity, hypotonia, developmental features, retinal dystrophy |

**Screening.** No newborn screening programme, and HH8 does not meet the criteria for one. Population carrier screening is not justified at 1 in 5,728 with no recurrent allele. Cascade testing of relatives in a family with a known variant is the only screening with clear yield, including partner testing in consanguineous families.

### 11. Outcome and prognosis

**Survival and mortality.** Normal life expectancy. HH8 does not cause death, and there is no disease-specific or excess all-cause mortality.

**Morbidity.** Infertility without treatment is the dominant morbidity and the main adult presentation. Osteopenia and osteoporosis follow failure to accrue peak bone mass, progressive while untreated and partly reversible with sex steroid replacement ([PMID: 15649098](https://pubmed.ncbi.nlm.nih.gov/15649098/)). Body composition shifts to increased fat and reduced lean mass. Untreated males have low libido and erectile dysfunction, corrected by androgen replacement. Adolescent psychosocial effects on body image, peer relationships and self-esteem are documented in the broader CHH population (NCT01914172, n = 249).

**Disability.** No motor, cognitive or sensory disability, except in the occasional anosmic patient, where anosmia is permanent and carries the usual risks of failing to detect gas, smoke or spoiled food.

**Quality of life.** No HH8-specific EQ-5D, SF-36 or PROMIS dataset. On treatment, quality of life approaches that of the general population in CHH series. Residual issues are lifelong therapy, fertility treatment and the psychological legacy of late diagnosis.

**Complications.** Fragility fracture from untreated osteoporosis; gynecomastia from aromatisation, spontaneously or during hCG therapy; orchidopexy for failed testicular descent; polycythaemia and acne from testosterone; ovarian hyperstimulation and multiple pregnancy during ovulation induction.

**Recovery potential.** <i class="fa-solid fa-circle-check"></i> Excellent with treatment, and specific to this gene, because the lesion is upstream of the GnRH neuron and every downstream component works. Published HH8 outcomes include ovulation and pregnancy on pulsatile GnRH in a p.Leu318Pro homozygote ([PMID: 30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/)), spermatogenesis and a live birth in a p.Leu102Pro/p.Ter399Arg compound heterozygote ([PMID: 23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/)), induced testicular growth in p.Ser61Ter siblings ([PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)) and a homozygous p.Leu102Pro family from Saudi Arabia ([PMID: 31885997](https://pubmed.ncbi.nlm.nih.gov/31885997/)). Across CHH generally, "Both pulsatile GnRH treatment and combined gonadotropin therapy effectively induce spermatogenesis in 75%-80% of males with CHH" ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)).

**Prognostic factors.** Baseline testicular volume and absence of prior cryptorchidism predict spermatogenic success in males. Earlier treatment predicts better bone outcome. Genotype predicts reversal potential across CHH ([PMID: 41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/)), with the KISS1R position in that hierarchy unestablished.

**Prognostic biomarkers.** Inhibin B and testicular volume predict fertility response. Kisspeptin responsiveness tracks reversal in CHH but cannot serve that purpose in HH8, because the receptor is absent.

### 12. Treatment

No therapy targets KISS1R. Treatment is selected by the goal of the moment (virilisation or feminisation, or fertility), not by genotype.

**Sex steroid replacement.** Males: testosterone enanthate or cypionate, transdermal gel or undecanoate, started low and escalated to mimic physiological puberty (NCIT:C845, CHEBI:17347); trials NCT01601327 (phase 4, n = 119) and NCT02110368. Females: transdermal or oral estradiol escalated with a progestin added after breakthrough bleeding or 2 years (CHEBI:16469; NCIT:C1596 hormone replacement therapy). Adequate for bone, body composition, libido and psychosocial wellbeing; does not restore fertility.

**Gonadotropin therapy.** hCG (NCIT:C593) drives Leydig cell testosterone, with hMG/menotropins (NCIT:C29012) or recombinant FSH (NCIT:C2158) added for spermatogenesis; trials NCT01403532, NCT02880280, NCT03019575, NCT02042638, NCT02728440, NCT03687606, with NCT00064987 terminated. In women, FSH plus LH or hMG induces ovulation. In HH8 this produced a live birth ([PMID: 23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/)).

**Pulsatile GnRH (gonadorelin) by subcutaneous pump.** NCIT:C150674, CHEBI:5520, delivered every 90 to 120 minutes; trials NCT01976728 (10 µg/pulse, phase 3, n = 39), NCT02310074 (phase 4, n = 76), NCT00383656, NCT02705014. This is the most mechanistically appropriate therapy for HH8, replacing exactly the signal the absent receptor fails to generate and restoring the LH surge that gonadotropin injection cannot reproduce. A documented case outside HH8 shows the speed achievable: pulsatile subcutaneous GnRH at 10 µg every 90 minutes produced natural conception within two months and a healthy term delivery ([PMID: 42633415](https://pubmed.ncbi.nlm.nih.gov/42633415/)).

**Kisspeptin-receptor agonists.** <i class="fa-solid fa-circle-xmark"></i> Not a therapy for HH8. NCT02369796 (TAK-448, phase 2a, n = 15) was terminated. Two independent reasons make the class futile: no target in a patient without a functional receptor, and desensitisation within hours under continuous exposure in a patient with one ([PMID: 16469799](https://pubmed.ncbi.nlm.nih.gov/16469799/)). The general principle is recognised in the kisspeptin literature: "chronic, high-dose administration of kisspeptin causes desensitisation with rapid subsequent suppression of the hypothalamic-pituitary-gonadal axis" ([PMID: 26277870](https://pubmed.ncbi.nlm.nih.gov/26277870/)). Kisspeptin 112-121 is used as a diagnostic and physiological probe (NCT00914823, NCT01438034, NCT01438073, NCT01952782, NCT07224490).

**Pharmacogenomics.** No PharmGKB or CPIC entry applies. There is no genotype-guided dosing for any CHH therapy; genotype guides prognosis for reversal, not drug choice.

**Advanced therapeutics.** Gene therapy, cell therapy, RNA-based therapy and gene editing: none exist and none are in trial. The target cell is a small, deep hypothalamic neuron population, and effective, cheap, reversible pharmacological bypass already exists. Even a perfect gene replacement would deliver no benefit beyond pulsatile GnRH, because the lesion is a missing signal in an otherwise intact tissue.

**Surgical.** Orchidopexy for cryptorchidism in infancy; correction of persistent gynecomastia. No other surgical indication.

**Supportive and rehabilitative.** Calcium and vitamin D with weight-bearing exercise; bisphosphonates only if osteoporosis persists despite adequate replacement. Psychological support during induction of puberty. Fertility counselling and ICSI when gonadotropin therapy yields few sperm. No physical, occupational or speech therapy indication.

**Treatment algorithm.**

1. Confirm the diagnosis: hormone profile, exclude other pituitary deficits, MRI, olfactory testing, karyotype, genetic panel.
2. Neonate or infant with micropenis: short course of testosterone or hCG for phallic growth; orchidopexy if undescended.
3. Adolescent: induce puberty with escalating sex steroid from an age-appropriate time.
4. Adult not seeking fertility: lifelong sex steroid replacement, with DXA, haematocrit and PSA (males over 40) monitoring.
5. Adult seeking fertility: pulsatile GnRH (first choice in HH8, since pituitary and gonad are intact) or hCG with FSH/hMG, expecting 6 to 24 months. In females, ovulation induction with monitoring for ovarian hyperstimulation.
6. After family completion: return to sex steroid replacement. A supervised withdrawal trial to test for reversal is reasonable, acknowledging that reversal is unproven for KISS1R.

**Adverse events.** Testosterone: polycythaemia, acne, sleep apnoea, suppression of spermatogenesis if used while fertility is wanted. hCG: gynecomastia from aromatisation, injection site reaction. Gonadotropins in women: ovarian hyperstimulation syndrome, multiple pregnancy. Pulsatile GnRH: pump site infection, catheter problems, cost and the burden of continuous wear.

### 13. Prevention

**Primary prevention.** The disease cannot be prevented in a conceived individual with two pathogenic alleles. The only lever at reproductive-planning level is consanguinity, since that converts a 1 in 5,728 carrier rate into observed cases. Community-level genetic counselling in populations with high rates of cousin marriage reduces recessive disease burden generally; targeting it at KISS1R specifically is not warranted.

**Secondary prevention.** Neonatal recognition: micropenis with or without cryptorchidism in a male infant should prompt a hormone profile during minipuberty. Adolescent recognition: no testicular enlargement by 14 or no breast development by 13 warrants evaluation rather than observation. Cascade testing: once a family variant is known, test siblings so that an affected but undiagnosed sibling starts treatment at the right age. Population carrier screening is not recommended.

**Tertiary prevention.** Adequate, uninterrupted sex steroid replacement to prevent osteoporosis; periodic DXA; calcium, vitamin D and weight-bearing exercise; haematocrit monitoring on testosterone; timely fertility counselling; psychological support.

**Genetic counselling.** Recurrence risk for parents of an affected child is 25% per pregnancy, with 50% carriers and 25% unaffected non-carriers. Unaffected siblings have a 2/3 chance of being carriers. An affected individual's children are obligate carriers and are affected only if the partner is also a carrier, which is unlikely at a 1 in 5,728 population carrier rate and substantial within a consanguineous family. Counselling should state that the disease is treatable and compatible with normal life and biological parenthood, which changes the decision calculus against a lethal or degenerative recessive disorder.

**Prenatal testing and PGT.** Technically available once familial variants are known (PGT-M, chorionic villus sampling, amniocentesis), rarely requested, and the request should be met with the information that the condition is treatable and non-lethal.

**Immunization, public health, environmental interventions, prophylaxis.** Not applicable. There is no vaccine, vector, environmental exposure or prophylactic agent.

### 14. Other species and natural disease

**Taxonomy and orthologs.** 371 species carry a KISS1R ortholog (Finding 6). Representative entries:

| Species | NCBI Taxon | Symbol | Gene ID |
|---|---|---|---|
| *Mus musculus* | 10090 | Kiss1r | 114229 (MGI:2148793) |
| *Rattus norvegicus* | 10116 | Kiss1r | 78976 |
| *Pan troglodytes* | 9598 | KISS1R | 741289 |
| *Macaca mulatta* | 9544 | KISS1R | 574305 |
| *Bos taurus* | 9913 | KISS1R | 528699 |
| *Ovis aries* | 9940 | KISS1R | 100144753 |
| *Capra hircus* | 9925 | KISS1R | 106502331 |
| *Sus scrofa* | 9823 | KISS1R | 733704 |
| *Equus caballus* | 9796 | KISS1R | 111774156 |
| *Canis lupus familiaris* | 9615 | KISS1R | 612374 |
| *Felis catus* | 9685 | KISS1R | 109497110 |
| *Oryctolagus cuniculus* | 9986 | KISS1R | 127489908 |
| *Cavia porcellus* | 10141 | Kiss1r | 100725508 |
| *Heterocephalus glaber* | 10181 | Kiss1r | 101713680 |
| *Monodelphis domestica* | 13616 | KISS1R | 100023110 |
| *Anolis carolinensis* | 28377 | kiss1r | 100567120 |
| *Alligator mississippiensis* | 8496 | KISS1R | 102571962 |
| *Xenopus tropicalis* | 8364 | kiss1r | 100316929 |
| *Amblyraja radiata* | 386614 | LOC116989546 | 116989546 |

**Breed (VBO).** No breed-specific KISS1R disorder is catalogued. No VBO identifier applies.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None catalogued. OMIA holds no entry for a naturally occurring KISS1R loss-of-function disorder in any species. All non-human evidence comes from engineered models. A spontaneous homozygous null in a managed population would present as sterility and be removed from breeding before characterisation.

**Veterinary relevance.** The kisspeptin system is of applied interest in livestock for controlling seasonal breeding, puberty onset and ovulation synchronisation in sheep, goats and cattle, where KISS1R is the pharmacological target rather than a disease gene. Intratesticular kisspeptin actions have been described across vertebrates ([PMID: 32950583](https://pubmed.ncbi.nlm.nih.gov/32950583/)).

**Comparative pathology.** Where tested, loss of Kiss1r/Gpr54 produces the same syndrome across mammals: failure of puberty, low gonadotropins, hypoplastic gonads and infertility, with a structurally normal GnRH neuron population. Conservation of the phenotype, and not only of the sequence, makes the mouse interpretable.

**Zoonosis and cross-species transmission.** Not applicable. HH8 is a germline genetic disorder and is not transmissible.

### 15. Model organisms

**Mouse.** Kiss1r is MGI:2148793, NCBI Gene 114229, chromosome 10, synonyms Gpr54 and kiSS-1R. Alliance holds 112 unique phenotype statements across 18 genotypes, 64.9% of them within the HPG axis (Finding 6).

**Genetic model types available.** Global knockout (Gpr54-/- and Kiss1r-/-), with the founding paper showing that Gpr54-deficient mice phenocopy the human disorder ([PMID: 14573733](https://pubmed.ncbi.nlm.nih.gov/14573733/)). Conditional cell-type-specific knockout (GKirKO, Kiss1r deleted only in GnRH neurons; [PMID: 24422632](https://pubmed.ncbi.nlm.nih.gov/24422632/)). Cell-type-specific rescue (Gpr54 restored only in GnRH cells of a Gpr54-/- background; [PMID: 26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/)). Metabolic characterisation of Gpr54-/- mice ([PMID: 31226351](https://pubmed.ncbi.nlm.nih.gov/31226351/)). <i class="fa-solid fa-circle-question"></i> Knock-in of patient alleles and humanised lines are not reported, which is the way to test whether specific human missense alleles are hypomorphic rather than null.

**Other species.** Rat Kiss1r (Gene 78976, RGD) is used mainly for pubertal neuroendocrinology and for promoter methylation across puberty ([PMID: 25512707](https://pubmed.ncbi.nlm.nih.gov/25512707/)). Rhesus monkey (*Macaca mulatta*, Gene 574305) provided the desensitisation experiment that explains the failure of chronic agonist therapy ([PMID: 16469799](https://pubmed.ncbi.nlm.nih.gov/16469799/)) and developmental work on kisspeptin and neurokinin B signalling to GnRH release ([PMID: 28977601](https://pubmed.ncbi.nlm.nih.gov/28977601/)). Zebrafish and other teleosts carry duplicated kiss receptor paralogs, useful for evolution of the system rather than as HH8 models. Invertebrates and yeast have no ortholog.

**In vitro systems.** COS-7 for inositol phosphate accumulation ([PMID: 14573733](https://pubmed.ncbi.nlm.nih.gov/14573733/)), HEK293 for membrane localisation ([PMID: 30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/)), CHO-type systems for surface expression paired with IP production ([PMID: 40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/)). Readouts are IP accumulation, intracellular Ca2+, ERK phosphorylation and surface receptor density. <i class="fa-solid fa-circle-question"></i> No iPSC-derived GnRH neuron model and no hypothalamic organoid model of HH8 has been reported.

**Model limitations.** Mice show no documented anosmia with Kiss1r loss, so the "with or without anosmia" arm is not modelled. The human minipuberty window and its diagnostic use are poorly paralleled. Mouse models are complete nulls, so hypomorphic human alleles and partial puberty phenotypes are not represented. Rodent estrous cycling and litter-based reproduction limit translation of fertility outcomes. Psychosocial and quality-of-life outcomes, which dominate the human burden, have no animal counterpart. The rescue experiment adds a caveat on cell autonomy: direct kisspeptin action on GnRH cells is sufficient for fertility yet insufficient to preserve full gonadotropic axis function ([PMID: 26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/)).

**Applications.** Mapping the cell of action (achieved), dissecting Gq-dependent signalling, testing pulsatile against continuous dosing regimens, bone and body-composition consequences of hypogonadism, and the pharmacology of kisspeptin analogues.

**Resources.** MGI (Kiss1r = MGI:2148793), Alliance of Genome Resources, IMPC/KOMP, IMSR, EMMA, MMRRC, RGD, ZFIN.

---

## Evidence base

| PMID | What it provides | Evidence type | Relation to findings |
|---|---|---|---|
| [14573733](https://pubmed.ncbi.nlm.nih.gov/14573733/) | Founding GPR54 report: L148S homozygous pedigree, R331X + X399R compound heterozygote, decreased inositol phosphate in COS-7 | Human clinical and in vitro | Supports F2, F4; source of three P/LP alleles |
| [33227799](https://pubmed.ncbi.nlm.nih.gov/33227799/) | Kisspeptin-54 LH rise 12.5 against 0.4 IU/L, AUC 1.0 | Human clinical | Supports F4 (upstream block) |
| [30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/) | p.Leu318Pro: no membrane expression, yet pulsatile GnRH gives LH surge, ovulation, pregnancy | Human clinical and in vitro | Supports F4 (downstream intact) |
| [23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/) | Two families, p.Tyr313His impairs MAPK and Ca2+ release, live birth on gonadotropins | Human clinical and in vitro | Supports F2, F3, F4 |
| [42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/) | p.Ser61Ter siblings: testis 0.9 to 5.6 mL, pituitary 3.5 to 4.5 mm on pulsatile GnRH | Human clinical | Supports F4, F9 |
| [40680729](https://pubmed.ncbi.nlm.nih.gov/40680729/) | KISS1R homo-oligomerisation; wild-type co-expression rescues mutants; TM7 at the interface | In vitro | Supports F1 (why heterozygotes are normal), F4 |
| [16469799](https://pubmed.ncbi.nlm.nih.gov/16469799/) | Continuous metastin desensitises GPR54 while NMDA and GnRH still work | Model organism (rhesus) | Supports F4, F8 (why agonists fail) |
| [31885997](https://pubmed.ncbi.nlm.nih.gov/31885997/) | Homozygous L102P in a consanguineous Saudi family, 3 affected kindred | Human clinical | Supports F1, F9 |
| [30905142](https://pubmed.ncbi.nlm.nih.gov/30905142/) | KISS1R is 2-5% of normosmic IHH; compound heterozygote p.Y323X + p.L57P | Human clinical | Supports F1, F2, F9 |
| [41623313](https://pubmed.ncbi.nlm.nih.gov/41623313/) | CHH incidence 1/15,000-1/50,000; KISS1R more often normosmic; homozygous c.505+2T>G | Human clinical | Supports F1, F3, F9 |
| [39262158](https://pubmed.ncbi.nlm.nih.gov/39262158/) | Chinese patient, neonatal micropenis, microorchidia, bilateral cryptorchidism | Human clinical | Supports F3, F9 |
| [31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/) | Consanguineous Tunisian family, nonstop c.1195T>C p.X399R, reduced cortisol and GH deficiency, HPA recovery at 20.8 y | Human clinical | Supports F9; the exception on other pituitary axes |
| [24422632](https://pubmed.ncbi.nlm.nih.gov/24422632/) | GKirKO: GnRH-neuron-specific Kiss1r knockout infertile, low LH and FSH, microphallus | Model organism | Supports F6, cell of action |
| [26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/) | GnRH-cell-only Gpr54 rescue restores fertility but not full axis function | Model organism | Supports F6; adds a caveat on cell autonomy |
| [31226351](https://pubmed.ncbi.nlm.nih.gov/31226351/) | Gpr54-/- metabolic phenotype is mostly gonadal-hormone-dependent | Model organism | Section 2, F6 |
| [18272894](https://pubmed.ncbi.nlm.nih.gov/18272894/) | Activating Arg386Pro causes central precocious puberty, prolonged signalling | Human clinical and in vitro | Supports F5 (direction of effect is not positional) |
| [31821609](https://pubmed.ncbi.nlm.nih.gov/31821609/) | Three heterozygous KISS1R missense in non-obstructive azoospermia | Human clinical | Candidate susceptibility signal, section 2 |
| [41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/) | About 10% of CHH males reverse; GNRHR favours it, ANOS1 excludes it | Human clinical review | Sections 8 and 11 |
| [27214398](https://pubmed.ncbi.nlm.nih.gov/27214398/) | Kisspeptin responsiveness present in sustained reversal, absent in relapse | Human clinical | Section 8 |
| [25226293](https://pubmed.ncbi.nlm.nih.gov/25226293/) | Abiding IHH fails to respond to kisspeptin; the reversed subject responds | Human clinical | Section 8, F4 |
| [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) | 75-80% spermatogenesis success with pulsatile GnRH or combined gonadotropins | Human clinical review | Sections 11 and 12 |
| [42633415](https://pubmed.ncbi.nlm.nih.gov/42633415/) | Pulsatile GnRH 10 µg every 90 min, conception in 2 months, term delivery | Human clinical | Section 12 |
| [26277870](https://pubmed.ncbi.nlm.nih.gov/26277870/) | Chronic high-dose kisspeptin desensitises and suppresses the HPG axis | Human clinical review | Section 12 (why agonists fail) |
| [15649098](https://pubmed.ncbi.nlm.nih.gov/15649098/) | Sex hormone replacement stimulates sexual development and benefits bone mineral density | Human clinical review | Sections 11 and 13 |
| [25512707](https://pubmed.ncbi.nlm.nih.gov/25512707/) | Puberty-specific differential promoter methylation of Kiss1 and Kiss1r | Model organism (rat) | Section 4 (epigenetics) |
| [26248220](https://pubmed.ncbi.nlm.nih.gov/26248220/) | Zearalenone and ethinyl estradiol accelerate puberty through central signalling | Model organism (rat) | Section 5 |
| [32950583](https://pubmed.ncbi.nlm.nih.gov/32950583/) | Intratesticular kisspeptin actions across vertebrates | Comparative review | Section 14 |
| [28977601](https://pubmed.ncbi.nlm.nih.gov/28977601/) | Kisspeptin and neurokinin B signalling underlying the pubertal GnRH rise in rhesus monkeys | Model organism | Section 15 |

**Conflicting or qualifying evidence.** <i class="fa-solid fa-scale-balanced"></i> Two items qualify the simple model. The GnRH-cell-only rescue restores fertility yet leaves gonadotropic axis function incomplete, implying kisspeptin signalling outside GnRH cells contributes ([PMID: 26755241](https://pubmed.ncbi.nlm.nih.gov/26755241/)). The Tunisian nonstop family had reduced cortisol secretion and complete growth hormone deficiency alongside the HH, with later spontaneous HPA recovery ([PMID: 31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/)), which does not fit an isolated-GnRH-deficiency model and is unexplained.

---

## Supported and refuted hypotheses

| Status | Statement | Evidence |
|---|---|---|
| <i class="fa-solid fa-circle-check"></i> Supported | HH8 is caused by complete biallelic loss of KISS1R function with no haploinsufficiency | pLI 1.8e-06, o/e LoF 0.862, LOEUF 1.26; 16/26 P/LP truncating; no P/LP homozygotes in gnomAD; wild-type rescue of mutant in oligomers (PMID 40680729) |
| <i class="fa-solid fa-circle-check"></i> Supported | HH8 is the purest reproductive CHH phenotype after KISS1 | 3/14 (21%) non-reproductive against 49/82 (60%), Fisher OR 0.184, p = 0.0096 |
| <i class="fa-solid fa-circle-check"></i> Supported | The lesion is strictly upstream of the GnRH neuron | Kisspeptin-54 AUC 1.0 (PMID 33227799); pulsatile GnRH gives ovulation, spermatogenesis, live birth (PMIDs 30124894, 23349759, 42145763); GnRH-neuron conditional knockout and rescue (PMIDs 24422632, 26755241) |
| <i class="fa-solid fa-circle-check"></i> Supported | Consanguinity rather than allele frequency produces HH8 cases | Outbred Hardy-Weinberg predicts 1 in 131 million; observed 1 in 300,000 to 1 in 2,500,000; 6.1-fold ancestry spread; consanguineous families in PMIDs 31885997, 31073722, 39262158, 41623313, 42145763 |
| <i class="fa-solid fa-circle-check"></i> Supported | The mouse is a faithful model | 64.9% of 111 MGI statements reproductive against 12/15 human HPO terms, Fisher p = 0.382 |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | Pathogenic KISS1R missense cluster in transmembrane helices | 3/6 (50%) against 514/1,521 (33.8%), one-sided Fisher OR 1.96, p = 0.3298; alleles occupy TM1, ECL1, CL2, TM4, CL3, TM7 and the C-tail |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | A kisspeptin-receptor agonist could treat HH8 | NCT02369796 (TAK-448) terminated; desensitisation within hours (PMID 16469799); no target when the receptor is absent |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | A founder effect explains KISS1R disease clustering | No allele concentrated beyond sample-size effects; 6.1-fold spread across non-zero ancestries |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | KISS1R is detectable in bulk tissue transcriptomics | GTEx returns no usable median TPM for ENSG00000116014 at any GENCODE version |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The HPO annotation for OMIM:614837 rests on 6 patients for its core terms. Frequency statements are annotation denominators and not population estimates.

<i class="fa-solid fa-triangle-exclamation"></i> The structural enrichment test had only 6 pathogenic missense with parseable positions. It excludes strong transmembrane clustering and nothing weaker.

<i class="fa-solid fa-triangle-exclamation"></i> The HH8 prevalence figure is derived (CHH incidence times the KISS1R fraction of normosmic IHH), not measured. No registry exists.

<i class="fa-solid fa-triangle-exclamation"></i> gnomAD ancestry counts for Middle Eastern (AN 5,734) and Admixed American (AN 44,192) are too small to establish absence, and the reported consanguineous families are Middle Eastern and North African, so the carrier estimate is weakest exactly where cases concentrate.

<i class="fa-solid fa-circle-question"></i> Reversal potential, well characterised for GNRHR and ANOS1, is unestablished for KISS1R.

<i class="fa-solid fa-triangle-exclamation"></i> There are no HH8-specific quality-of-life, bone-outcome or long-term follow-up data; section 11 borrows from broader CHH cohorts.

<i class="fa-solid fa-circle-question"></i> No iPSC-derived GnRH neuron model and no patient-allele knock-in mouse exist, so hypomorphic against null distinctions for human missense alleles rest on heterologous cell assays in COS-7, HEK293 and CHO cells.

<i class="fa-solid fa-circle-question"></i> The occasional anosmia in HH8 has no mechanistic explanation. KISS1R is not required for olfactory bulb development or GnRH neuron migration, so the most parsimonious readings are coincidence or an unrecognised second locus.

<i class="fa-solid fa-circle-question"></i> The reduced cortisol and growth hormone deficiency in the Tunisian nonstop family ([PMID: 31073722](https://pubmed.ncbi.nlm.nih.gov/31073722/)) does not fit isolated GnRH deficiency and has not been replicated.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Knock in human KISS1R missense alleles in mouse.** Generate p.Leu102Pro, p.Leu148Ser, p.Pro176Arg, p.Arg237Pro and p.Tyr313His knock-in lines to test whether any are hypomorphic and whether residual signalling predicts partial puberty. This is the direct test of why expressivity varies between siblings sharing a genotype.

<i class="fa-solid fa-vial"></i> **Build an iPSC-derived GnRH neuron or hypothalamic organoid assay.** Variant classification currently happens in COS-7, HEK293 and CHO cells, none of which is the disease-relevant cell type. An assay in a GnRH-like neuron would improve ACMG PS3 evidence for the 129 VUS in ClinVar.

<i class="fa-solid fa-heart-pulse"></i> **Resolve reversal in KISS1R-deficient CHH.** Run systematic supervised treatment-withdrawal trials in genetically confirmed KISS1R patients, with frequent LH sampling. This answers the one prognostic question the gene-specific literature cannot currently answer, and it is the direct clinical translation of the reversal framework in [PMID: 41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/).

<i class="fa-solid fa-dna"></i> **Expand population sequencing in Middle Eastern and North African cohorts.** gnomAD v4 holds AN 5,734 for Middle Eastern, which cannot support a carrier estimate. Case concentration and sequencing coverage are currently inverted.

<i class="fa-solid fa-microscope"></i> **Determine a ligand-bound KISS1R structure.** ECL1 and ECL2 contributions to kisspeptin binding are inferred from mutation positions. A structure would convert missense interpretation from empirical assay to structural prediction, which matters at a 50% VUS fraction.

<i class="fa-solid fa-database"></i> **Build a KISS1R case registry with standardised phenotyping.** The entire published case base is small family series. A registry capturing baseline testicular volume, cryptorchidism history, treatment modality, time to spermatogenesis, DXA and reversal status would convert anecdote into prognostic models.

<i class="fa-solid fa-arrow-right"></i> **Correct MGI:1933388 to MGI:2148793 in any downstream annotation pipeline.** MGI:1933388 is Bicc1. This error produced situs inversus and polycystic kidney phenotypes in a first-pass mouse query and would corrupt an automated knowledge base entry.


## Artifacts

- [OpenScientist final report](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 12](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_12.json)
![OpenScientist plot 12](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_12.png)
- [OpenScientist plot 13](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_13.json)
![OpenScientist plot 13](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_13.png)
- [OpenScientist plot 2](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Hypogonadotropic_Hypogonadism_8_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 22 |
| Quoted claims found in source | 22 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 28 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 2 |
| Unverifiable | 6 |
| Terms whose name was checked | 17 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013910` (3 mentions) - the report calls it "MONDO"; MONDO calls it **hypogonadotropic hypogonadism 8 with or without anosmia**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:C150674` (1 mention) - NCIT does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0038181` (obsolete bile acid receptor activity) (1 mention)
- `CL:0000217` (obsolete insulating cell) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0030344` (2 mentions) - the report calls it "Decreased circulating LH"; HP calls it **Decreased circulating luteinizing hormone level**
- `HP:0030341` (2 mentions) - the report calls it "Decreased circulating FSH"; HP calls it **Decreased circulating follicle stimulating hormone concentration**, and lists "Decreased circulating follicle stimulating hormone level" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `ORPHA`.