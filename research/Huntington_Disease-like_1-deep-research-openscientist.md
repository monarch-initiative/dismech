---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-28T22:44:40.677975'
end_time: '2026-12-28T22:44:42.139392'
duration_seconds: 1.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Huntington Disease-like 1
  mondo_id: MONDO:0011299
  category: Mendelian
  causal_genes: PRNP
  omim_id: OMIM:603218
  synonyms: Huntington disease-like type 1; HDL1; HLN1; Huntington-like neurodegenerative
    disorder 1; PRNP neurodegenerative disease with chorea; early-onset prion disease
    with prominent psychiatric features; neurodegenerative disease with chorea caused
    by mutation in PRNP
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
provider_job_id: 0ba7194e-3c36-46ca-83b3-3923c81e4227
provider_job_url: https://www.openscientist.io/job/0ba7194e-3c36-46ca-83b3-3923c81e4227
run_metadata:
  job_id: 0ba7194e-3c36-46ca-83b3-3923c81e4227
citation_count: 67
reference_validation:
  total_references: 68
  verified: 68
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 68
  on_topic: 39
  validator_version: 0.8.0
term_validation:
  total_terms: 79
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 20
  confabulation_rate: 0.0
  labels_checked: 45
  labels_matching: 40
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: UBERON:0016527
    reported_labels:
    - occipital lobe
    ontology_label: white matter of cerebral lobe
  - term_id: NCIT:C16478
    reported_labels:
    - Genetic Counseling
    ontology_label: Culture
  - term_id: NCIT:C15328
    reported_labels:
    - Rehabilitation Therapy
    ontology_label: Splenectomy
  labels_variant: 2
  not_configured: 12
  not_configured_terms:
  - ORPHA:157941
  - DOID:0090103
  - OMIM:603218
  - MGI:2447086
  - MGI:5775412
  - MGI:5775417
  - MGI:97769
  - OMIA:000944
  - MGI:1888773
  - MGI:2682338
  - MGI:1934272
  - MGI:2387688
  service_unreachable: 19
  obsolescence_unchecked: 14
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 24
artifact_sources:
  openscientist_artifacts_zip: 24
artifacts:
- filename: final_report.html
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_final_report_v1_iter5.md
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_final_report_v1_iter5.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report v1 iter5
- filename: provenance_plot_1.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_2.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Huntington Disease-like 1
- **MONDO ID:** MONDO:0011299 (if available)
- **Causal gene(s):** PRNP
- **OMIM:** OMIM:603218
- **Synonyms:** Huntington disease-like type 1; HDL1; HLN1; Huntington-like neurodegenerative disorder 1; PRNP neurodegenerative disease with chorea; early-onset prion disease with prominent psychiatric features; neurodegenerative disease with chorea caused by mutation in PRNP
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Huntington Disease-like 1** covering all of the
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

# Huntington disease-like 1 (MONDO:0011299): a PRNP octapeptide repeat insertion disease

## Summary

Huntington disease-like 1 (HDL1, MONDO:0011299, OMIM 603218) is an autosomal dominant inherited prion disease caused by a 192-nucleotide insertion in **PRNP** (HGNC:9449), the prion protein gene on chromosome 20p13. The insertion adds eight octapeptide repeats to the normal five, giving 13 total repeats in the N-terminal repeat tract of PrP. The disease name points at Huntington disease because the presenting syndrome is chorea with psychiatric change and dementia, but the causal gene is PRNP, not HTT (which causes Huntington disease) and not JPH3 (which causes HDL2). Moore et al. 2001 resolved this directly: *"We have examined an HD phenocopy pedigree with linkage to chromosome 20p12 for mutations in the prion protein (PrP) gene (PRNP). This reveals that affected individuals are heterozygous for a 192-nucleotide (nt) insertion within the PrP coding region, which encodes an expanded PrP with eight extra octapeptide repeats."* ([PMID: 11593450](https://pubmed.ncbi.nlm.nih.gov/11593450/)). The same paper states the conclusion plainly: *"This reveals that this HD phenocopy is, in fact, a familial prion disease and that PrP repeat-expansion mutations can provoke an HD 'genocopy.'"*

Five families have been described worldwide. Onset is in the third to fourth decade (OMIM mean 28 years; published range across all five families 18 to 54 years), and the course runs 5 to 15 years, far longer than the months typical of sporadic Creutzfeldt-Jakob disease. In every reported family the insertion sits in cis with methionine at polymorphic codon 129, the genotype associated with earlier onset and longer survival. Chorea is the only phenotype graded "very frequent" in Orphanet, which is why these patients reach Huntington disease clinics.

The mechanism is a toxic gain of function with a repeat-length threshold. Copper coordination in the octarepeat domain becomes energetically arrested above seven total repeats ([PMID: 19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/)), and in cell models PrP with more than seven repeats aggregates and gains protease resistance without any exogenous prion seed ([PMID: 9565627](https://pubmed.ncbi.nlm.nih.gov/9565627/)). Mouse work on the closest available model, Tg(PG14), places synaptic failure upstream of neuronal death: the mutant protein traps the voltage-gated calcium channel alpha-2-delta-1 subunit and suppresses glutamate exocytosis before any neurodegeneration appears, and deleting Bax rescues the neurons without changing age at onset or illness duration. This investigation quantifies the genotype-phenotype relationship at **-6.32 years of onset age per extra repeat** (95% CI -6.96 to -5.69, r² = 0.995, p = 0.0026) and documents that the HDL1 allele is absent from 807,162 gnomAD individuals while benign octarepeat deletions reach a summed frequency of 1.47%. There is no disease-modifying treatment. Diagnosis requires targeted repeat sizing, because short-read sequencing does not reliably call this GC-rich tandem repeat.

---

## 1. Disease information

**What it is.** HDL1 is an inherited prion disease presenting as a Huntington disease phenocopy: chorea, psychiatric disturbance and progressive dementia beginning in early adult life, caused by expansion of the PrP octapeptide repeat tract from five repeats to thirteen. Neuropathology is plaque-predominant and spongiosis-poor, closer to Gerstmann-Straussler-Scheinker syndrome than to classic CJD, which is why the French kindred was labelled GSS and the Swedish kindred HDL1 despite carrying the same class of lesion.

**Identifiers**, retrieved by direct API query rather than from memory:

| Resource | Identifier |
|---|---|
| <i class="fa-database"></i> Mondo | MONDO:0011299 (Huntington disease-like 1) |
| OMIM phenotype | 603218 (mapping key 3, autosomal dominant) |
| OMIM gene | 176640 (PRNP) |
| Orphanet | ORPHA:157941 |
| MeSH | C566398 |
| UMLS | C1864112 |
| MedGen UID | 355137 |
| DOID | DOID:0090103 |
| GARD | 16985 |
| SNOMED CT | 784371009 |
| ICD-10 | G10 (broader term) |
| ICD-11 MMS | 8A01.11 (broader term) |
| Gene | HGNC:9449 (PRNP), 20p13, NCBI Gene 5621, UniProt P04156, ENSG00000171867, NM_000311.5 |

The Mondo definition is "Any neurodegenerative disease with chorea in which the cause of the disease is a mutation in the PRNP gene." Related ontology terms: MONDO:0005071 (nervous system disorder), NCIT:C84826 (Prion Disease), NCIT:C26948 (Creutzfeldt-Jakob Disease).

**Synonyms.** Huntington disease-like type 1; HDL1; HLN1; Huntington-like neurodegenerative disorder 1; PRNP neurodegenerative disease with chorea; early-onset prion disease with prominent psychiatric features.

**Information source.** All content here is from aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, ClinicalTrials.gov, OMIA, MGI) and from published case series. No EHR or individual-patient dataset was available for this investigation. Published HDL1 series are single-kindred case reports, so every clinical statistic below rests on fewer than 50 patients in total across all five families.

{{figure:plot_1.png|caption=Overview of Huntington disease-like 1: the identifier set, the position of the causal lesion in PRNP, and the relationship of HDL1 to the other Huntington disease-like syndromes.}}

---

## 2. Etiology

**Primary cause.** A single germline lesion: a 192 bp (eight-octapeptide-repeat) insertion in the PRNP coding region, heterozygous, inherited as an autosomal dominant trait with apparently complete penetrance in the reported kindreds. The wild-type octarepeat allele comprises an R1 nonapeptide (27 bp) followed by R2-R2-R3-R4 (4 × 24 bp), spanning codons 51 to 91, encoding the motif PHGGGWGQ. Each additional repeat adds 24 bp and 8 amino acids.

**Genetic risk factors.** The insertion itself is causal. Risk is modified by two things that act in cis or in trans on the same gene:

- **PRNP codon 129 (rs1799990, c.385A>G, p.Met129Val)** acts in cis. In a pooled analysis of 164 patients with 2- to 12-OPRI: *"Lower number of OPRI and presence of valine (cis-V) versus methionine (cis-M) on codon 129 were associated with an older age of onset (P < 0.001 and P = 0.025, respectively) and shorter disease duration (P < 0.001 and P = 0.003, respectively)."* ([PMID: 37689591](https://pubmed.ncbi.nlm.nih.gov/37689591/)). The same study rules out the sporadic-CJD model: *"Codon 129 homozygosity versus heterozygosity was not significantly associated with age of onset or disease duration (P = 0.076 and P = 0.409, respectively)."* All reported HDL1 families carry the insertion on a 129-methionine allele.
- **Repeat number** is the strongest modifier within the OPRI class. See section 8 for the quantitative dose-response.
- **Sex.** In the 8-OPRI kindreds, females had significantly earlier onset and earlier death than males, and *"Up to 50% of variability in age of onset was conferred by the combined effect of PRNP polymorphic codon 129 and gender."* ([PMID: 24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/)). This rests on small numbers and needs replication.
- **Unlinked modifiers exist.** Parent-offspring correlation of age at onset and death in three large UK inherited prion disease kindreds gives an overall heritability of the composite phenotype of 0.55 (95% CI 0.35-0.75), which does not incorporate PRNP-linked effects ([PMID: 18729123](https://pubmed.ncbi.nlm.nih.gov/18729123/)). The specific modifier genes are unidentified.

**Environmental risk factors.** None established. No toxin, occupational exposure, dietary factor, infection or lifestyle variable has been linked to onset or progression in OPRI disease. <i class="fa-triangle-exclamation"></i> This is an absence of evidence rather than a demonstrated null: no study has looked.

**Protective factors.** Genetic: cis-valine at codon 129 delays onset (P = 0.025, PMID 37689591). <i class="fa-circle-xmark"></i> No environmental or dietary protective factor is known. Octarepeat contraction is protective in the species sense (see section 14), but no human carries both an 8-OPRI and a compensating deletion.

**Gene-environment interactions.** None demonstrated for HDL1. The nearest analogue in prion biology is the bovine PRNP promoter indel, where a 23 bp promoter and 12 bp intron 1 polymorphism associate with BSE risk (P = 2.01e-03 and P = 8.66e-05, relative risks 1.32-4.01 heterozygous, 1.74-3.65 homozygous, [PMID: 17014722](https://pubmed.ncbi.nlm.nih.gov/17014722/)) against an environmental exposure (contaminated feed). That is a susceptibility-plus-exposure model, which does not apply to a fully penetrant dominant insertion.

---

## 3. Phenotypes

The curated phenotype profile explains the disease name. HPO release 2026-12-09 carries 18 annotations to OMIM:603218 and 44 frequency-graded annotations to ORPHA:157941, a union of 54 distinct HP terms. Chorea is the only term graded "very frequent".

{{figure:plot_6.png|caption=Left: curated HDL1 phenotype frequencies from HPO and Orphanet, showing chorea as the only very frequent term and the Huntington triad of movement, psychiatric and cognitive features dominating the frequent band. Right: the experimentally demonstrated causal chain from the Tg(PG14) mouse model, from octapeptide insertion to clinical illness.}}

### Very frequent (99-80%)

| Phenotype | HPO term | Type | Characteristics |
|---|---|---|---|
| <i class="fa-brain"></i> Chorea | HP:0002072 (Chorea) | Clinical sign, movement | Adult onset, progressive, moderate to severe. The presenting feature in most cases and the reason for referral to HD clinics. |

### Frequent (79-30%)

| Phenotype | HPO term | Type |
|---|---|---|
| Atypical behaviour | HP:0000708 (Atypical behavior) | Behavioural |
| Depression | HP:0000716 (Depression) | Behavioural, psychiatric |
| Dementia | HP:0000726 (Dementia) | Cognitive, progressive |
| Delusion | HP:0000746 (Delusion) | Behavioural, psychiatric |
| Dysarthria | HP:0001260 (Dysarthria) | Clinical sign, bulbar |
| Gait disturbance | HP:0001288 (Gait disturbance) | Clinical sign, motor |
| Gait ataxia | HP:0002066 (Gait ataxia) | Clinical sign, cerebellar |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | Imaging |
| Involuntary movements | HP:0004305 (Involuntary movements) | Clinical sign |
| Cognitive impairment | HP:0100543 (Cognitive impairment) | Cognitive |

### Occasional (29-5%)

33 terms, including HP:0001250 (Seizure), HP:0001272 (Cerebellar atrophy), HP:0002120 (Cerebral cortical atrophy), HP:0002134 (Abnormal basal ganglia morphology), HP:0002171 (Gliosis), HP:0002353 (EEG abnormality), HP:0002067 (Bradykinesia).

### Onset

HP:0011462 (Young adult onset) is annotated at **11/11**, the only frequency-quantified annotation in the OMIM-sourced set, cited to [PMID: 10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/). That paper reports: *"Mean age at onset was 28 years (range 21-34 years)."*

### Psychiatric presentation

The French kindred is explicit about how these patients first present: *"In six instances, these patients were hospitalized in psychiatric institutions with various diagnoses, the most frequent being mania or mania-like symptoms."* ([PMID: 10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/)). The Danish family repeats the pattern: *"Mutation carriers had onset of symptoms in their early thirties, but disease duration varied from 5 to 11 years. Progressive dementia with psychiatric and motor symptoms were the most prominent clinical features."* ([PMID: 31107536](https://pubmed.ncbi.nlm.nih.gov/31107536/)).

### Neuropathological features without HPO mappings

The OMIM clinical synopsis lists three items that have no HPO term because they are autopsy findings: cell loss and gliosis in the basal ganglia (UMLS C1864114), fibrillary plaques in the cerebellar cortex (UMLS C1864115), mild spongiosis (UMLS C1864116). "Spongiform encephalopathy" has no HPO term and is left unmapped here.

### Quality of life

<i class="fa-circle-question"></i> **No quality of life data exist for HDL1.** No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to any OPRI cohort. Inference from the phenotype set is possible (chorea plus dementia plus psychiatric illness beginning at 28 years, running 5 to 15 years, is severely disabling) but no measured data support a number.

---

## 4. Genetic and molecular information

{{figure:plot_3.png|caption=PRNP octarepeat architecture (R1 nonapeptide plus four 24 bp repeats, codons 51-91, motif PHGGGWGQ), pathogenicity of insertion alleles by repeat number with per-row PMID sourcing, and age at onset across the published 8-OPRI kindreds.}}

**Causal gene.** PRNP, HGNC:9449, OMIM 176640, chromosome 20p13, NCBI Gene 5621, UniProt P04156 (Major prion protein), Ensembl ENSG00000171867, transcript NM_000311.5 / ENST00000379440. The OMIM linkage paper reports 20p12 and OMIM places the gene at 20p13; both refer to the same locus and the discrepancy is cytogenetic band annotation.

**The causal variant.** A 192 bp in-frame insertion within the octapeptide repeat region, adding eight repeats to the normal five for 13 total. The variant class is a tandem repeat expansion (structural). Origin is germline, heterozygous, inherited; no somatic contribution is reported.

**ClinVar representation.** <i class="fa-triangle-exclamation"></i> The HDL1 allele has no variant-level record of its own. A ClinVar query returns 240 PRNP records (160 SNVs, 19 copy number gains, 7 deletions, 7 microsatellite records, 4 copy number losses, 3 duplications, 2 inversions), with germline classifications distributed as 97 uncertain significance, 38 likely benign, 20 pathogenic, 17 benign, 11 benign/likely benign, 9 likely pathogenic, 6 conflicting. The octapeptide expansion is folded into a single range allele:

- **VCV000013394**, `NM_000311.5(PRNP):c.154_177[6_13]`, Pathogenic, GRCh38 chr20:4699379-4699380, rs193922906, OMIM allelic variant 176640.0001, trait set "Inherited prion disease; Huntington disease-like 1; Familial Creutzfeldt-Jakob; Gerstmann-Straussler-Scheinker syndrome", review status "no assertion criteria provided", last evaluated 2008-12-18. The range spans 6 to 13 copies, so the 8-OPRI allele is not resolved separately from smaller expansions.

Two expansion records carry modern ACMG review: **VCV004852186** (2-OPRI, `c.246ACAGCCTCATGGTGGTGGCTGGGG[3]`, Likely pathogenic, trait Huntington disease-like 1, evaluated 2025-08-25) and **VCV002683528** (1-OPRI, Conflicting classifications, evaluated 2024-05-08, Mayo VUS 2023 against Blueprint Likely pathogenic 2024). **VCV000689659**, a large multi-repeat insertion, is Pathogenic under "PRNP-associated condition" (Undiagnosed Diseases Network, 2019-07-30). In the opposite direction, **VCV000065494**, `c.204_227del24` (p.Pro84_Gln91del), a one-repeat deletion, is Benign/Likely benign by multiple concordant submitters, last evaluated 2026-01-08.

A query by phenotype label returns 108 records annotated to "Huntington disease-like 1", but inspection shows most are incidental PRNP coding and synonymous SNVs (c.72G>A p.Lys24=, c.162T>C p.Gly54=, c.423C>T p.Phe141=, c.684A>G p.Arg228=, all Likely benign; c.320C>T p.Thr107Ile, c.513C>G p.Asn171Lys, c.139A>G p.Asn47Asp, all VUS) that carry the HDL1 label only because laboratories use it as a generic PRNP condition name. **Counting ClinVar records annotated to HDL1 grossly overstates the evidence.**

{{figure:plot_8.png|caption=Left: timeline of interventional clinical trials in prion disease, from quinacrine through doxycycline to the current PrP-lowering programmes. Right: ClinVar classification of PRNP octarepeat length changes, showing deletions classified benign and insertions classified pathogenic with increasing repeat number. The per-trial enrolment annotations in the left panel render a single repeated value because of a plotting error; the correct enrolments are given in the section 12 tables.}}

**Allele frequency in population databases.** gnomAD v4 covers 730,947 exomes and 76,215 genomes of individuals without a prion disease diagnosis.

| Allele class | Summed allele frequency | Notes |
|---|---|---|
| Octarepeat deletions (1-OPRD, 2-OPRD) | 1.474e-02 | Dominated by 1-OPRD c.246_269del at AF 1.35e-02 |
| Octarepeat insertions (1-OPRI, 2-OPRI) | 1.28e-04 | 115-fold deficit relative to deletions |
| 8-OPRI (the HDL1 allele) | 0 | Zero copies; below the 1-in-807,162 detection floor |

The largest insertion observed anywhere in gnomAD is +48 bp (2-OPRI). <i class="fa-triangle-exclamation"></i> Every OPRI call carries the AS_VQSR filter flag, because the region is a GC-rich tandem repeat that short reads call unreliably, so the insertion frequencies are lower bounds.

**gnomAD v4 constraint for PRNP:** pLI 0.000196, LOEUF 1.086 (observed/expected pLoF 15/21.26 = 0.705), missense o/e 0.836 (CI 0.759-0.922, Z 1.290), synonymous o/e 0.983. PRNP is tolerant of loss of function and essentially unconstrained for missense.

{{figure:plot_9.png|caption=Left: gnomAD v4 octarepeat length variation. Deletions reach a summed allele frequency of 1.474 percent, insertions reach 1.28e-04, and the 8-OPRI HDL1 allele has zero copies in 807,162 individuals (plotted at the detection floor, dotted line). Right: codon 129 valine allele frequency across gnomAD ancestry groups, spanning 0.033 in East Asian to 0.406 in Admixed American, with the overall frequency of 0.3277 marked.}}

**Codon 129 ancestry distribution.** The valine allele frequency is 0.3277 overall (1,062,052 of 3,240,936 alleles), ranging 12-fold across groups: Admixed American 0.406, Amish 0.385, Non-Finnish European 0.343, African/African American 0.339, Middle Eastern 0.308, Finnish 0.302, Ashkenazi Jewish 0.276, South Asian 0.258, East Asian 0.033. East Asian OPRI carriers are therefore almost all cis-methionine, the genotype associated with earlier onset and longer duration.

**Functional consequence.** Toxic gain of function with a partial loss-of-function component. The gain-of-function evidence is biochemical and genetic (sections 6 and 11). The loss-of-function evidence is that *"at equivalent expression levels, PG14 PrP is significantly less efficient than wild-type PrP in suppressing the development of clinical symptoms and neuropathology in Tg(PrPDelta32-134) mice"* ([PMID: 17510630](https://pubmed.ncbi.nlm.nih.gov/17510630/)). Dominant negative action has not been demonstrated.

**Modifier genes.** PRNP codon 129 in cis is the only identified modifier locus. The 0.55 heritability of onset and death in UK kindreds (PMID 18729123) implies unlinked modifiers exist, and mouse QTL studies find multiple incubation-time modifiers unlinked to Prnp, but no human modifier gene has been named.

**Epigenetic information.** <i class="fa-circle-question"></i> No DNA methylation, histone modification or chromatin study of PRNP in HDL1 or any OPRI carrier was found in ENCODE, Roadmap Epigenomics or the primary literature. This is a genuine gap.

**Chromosomal abnormalities.** Not applicable. HDL1 is caused by an intragenic tandem repeat expansion. ClinVar holds 19 copy number gains and 4 losses spanning PRNP, but none is linked to HDL1.

---

## 5. Environmental information

**Environmental factors.** None identified. CTD and the primary literature contain no toxin, radiation, pollutant or occupational exposure associated with HDL1 or with OPRI disease generally.

**Lifestyle factors.** None identified. No smoking, diet, exercise or alcohol association has been tested in OPRI carriers.

**Infectious agents.** Not applicable in the usual sense, and this deserves a precise statement. HDL1 is classified as a prion disease, and prion diseases are transmissible as a class. The HDL1 lesion arises by germline inheritance, not by infection. Whether the resulting aggregate is itself infectious is a separate question with an experimental answer in the closest model: *"Brain homogenates from Tg(PG14) mice fail to transmit disease after intracerebral inoculation into recipient mice, indicating that PG14(spon), although pathogenic, is distinct from PrP(Sc), the infectious form of PrP."* ([PMID: 12805461](https://pubmed.ncbi.nlm.nih.gov/12805461/)). <i class="fa-triangle-exclamation"></i> No bioassay of 8-OPRI human brain material has been published. Transmission evidence for OPRI prions covers 6-OPRI only, where prion transmission characteristics resembled classical sporadic CJD ([PMID: 16923955](https://pubmed.ncbi.nlm.nih.gov/16923955/)). Standard prion precautions apply to surgical instruments and autopsy material regardless.

---

## 6. Mechanism and pathophysiology

### The causal chain

Steps marked **[D]** are demonstrated experimentally in an OPRI system. Steps marked **[I]** are inferred, either by extrapolation from a different repeat length or from prion biology generally.

1. A 192 bp tandem duplication within the PRNP octarepeat tract **leads to** a germline allele encoding PrP with 13 octapeptide repeats instead of 5, in cis with codon 129 methionine. **[D]** ([PMID: 11593450](https://pubmed.ncbi.nlm.nih.gov/11593450/))
2. The expanded repeat tract **results in** a copper coordination domain that cannot cycle between binding modes: with eight or nine total repeats the domain becomes energetically arrested in the multi-histidine mode because both copper uptake capacity and binding affinity rise. **[D in vitro at 8-9 total repeats; I at 13 total repeats]** ([PMID: 19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/))
3. Arrested copper handling plus the added length **leads to** cis destabilisation of the PrP-C fold, so the protein converts spontaneously to a misfolded, aggregation-prone conformer without any exogenous prion seed. **[D]** ([PMID: 9565627](https://pubmed.ncbi.nlm.nih.gov/9565627/), [PMID: 8643624](https://pubmed.ncbi.nlm.nih.gov/8643624/))
4. The misfolded protein **results in** acquisition of PrPSc-like biochemical properties post-translationally: detergent insolubility, partial proteinase K resistance yielding an N-terminally truncated 27-30 kDa core, and metabolic stabilisation. **[D]** ([PMID: 8643624](https://pubmed.ncbi.nlm.nih.gov/8643624/))
5. Misfolding in the secretory pathway **leads to** partial retention of mutant PrP in the endoplasmic reticulum, GO:0005783 (endoplasmic reticulum). **[D in cell models; the in vivo picture conflicts, see Notes]**
6. ER-retained mutant PrP **leads to** binding and intracellular sequestration of the voltage-gated calcium channel alpha-2-delta-1 subunit, so the subunit fails to reach the cell surface and the number of functional channels falls. **[D]** ([PMID: 22542184](https://pubmed.ncbi.nlm.nih.gov/22542184/))
7. Reduced functional calcium channel density **results in** impaired presynaptic calcium dynamics and defective glutamate exocytosis, GO:0007268 (chemical synaptic transmission). **[D]** ([PMID: 22542184](https://pubmed.ncbi.nlm.nih.gov/22542184/))
8. Suppressed glutamatergic transmission **leads to** motor and behavioural deficits that appear **before** any neurodegeneration: *"motor behavioral deficits in Tg(PG14) mice emerge before neurodegeneration and are associated with defective glutamate exocytosis from granule neurons due to impaired calcium dynamics."* **[D]** ([PMID: 22542184](https://pubmed.ncbi.nlm.nih.gov/22542184/))
9. In parallel, mutant PrP accumulates on the plasma membrane of dendrites and unmyelinated axons and forms intra-axonal aggregates along axonal tracts in brain and peripheral nerve, **leading to** dendritic degeneration and myelinated axon pathology. **[D]** ([PMID: 19700753](https://pubmed.ncbi.nlm.nih.gov/19700753/), [PMID: 18514536](https://pubmed.ncbi.nlm.nih.gov/18514536/))
10. Synaptic and axonal failure **results in** loss of synaptophysin-positive terminals and shrinkage of the cerebellar molecular layer in the mouse, and in the human disease in progressive regional atrophy of basal ganglia, frontal and temporal cortex and cerebellum. **[D in mouse; D by imaging in humans]**
11. Accumulated synaptic and axonal injury **leads to** the clinical syndrome of chorea, psychiatric disturbance and progressive dementia in the third to fourth decade. **[I: the human cell-type target is striatal, the mouse target is cerebellar, so this step crosses species]**

### Branches

**Branch A (sets clinical timing).** Steps 6 to 8 are the branch that determines when symptoms begin. This is the load-bearing branch: deleting Bax removes the cell death branch without changing onset or duration.

**Branch B (apoptosis, dispensable for symptoms).** From step 9, mutant PrP accumulation also **leads to** Bax-dependent apoptosis of cerebellar granule neurons, GO:0006915 (apoptotic process). This branch is real and not rate-limiting: *"Bax deletion effectively rescued cerebellar granule neurons from apoptosis, implying that these cells die via a Bax-dependent process. Surprisingly, however, the age at which symptoms began and the duration of the clinical phase of the illness were not altered in Tg(PG14)/Bax(-/-) mice."* **[D]** ([PMID: 15618403](https://pubmed.ncbi.nlm.nih.gov/15618403/)). A preclinical decrease in the calcium/calmodulin-dependent phosphatase calcineurin was detected in granule neurons by differential proteomics before symptom onset, which connects branch A (calcium handling) to branch B (survival signalling) ([PMID: 16572473](https://pubmed.ncbi.nlm.nih.gov/16572473/)).

**Branch C (partial loss of function).** The expanded protein is a less effective version of PrP-C: at equal expression it suppresses the Tg(PrP-delta-32-134) phenotype significantly less well than wild-type PrP ([PMID: 17510630](https://pubmed.ncbi.nlm.nih.gov/17510630/)). This adds to the toxic gain of function rather than explaining it, because Prnp-null mice are healthy.

**Branch D (infectivity, which does not run in the spontaneous disease).** The spontaneously accumulating aggregate PG14-spon behaves identically to authentic PrP-Sc in immobilized metal affinity chromatography, phosphotungstate precipitation and conformational immunoprecipitation, yet cannot seed misfolding in protein misfolding cyclic amplification and cannot transmit disease ([PMID: 18034781](https://pubmed.ncbi.nlm.nih.gov/18034781/), [PMID: 12805461](https://pubmed.ncbi.nlm.nih.gov/12805461/)). When the same mice are inoculated with RML prions they instead accumulate PG14-RML, which is highly protease resistant and fully infectious. The same protein supports two distinct aggregate states, one neurotoxic and non-infectious, one infectious.

```dot
digraph hdl1 {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  A [label="192 bp insertion\nin PRNP octarepeat"];
  B [label="PrP with 13 repeats\ncis codon 129 Met"];
  C [label="Copper coordination\narrested in multi-His mode"];
  D [label="Spontaneous misfolding\nno exogenous seed"];
  E [label="Detergent insoluble\nPK-resistant core"];
  F [label="Partial ER retention"];
  G [label="alpha-2-delta-1 subunit\ntrapped intracellularly"];
  H [label="Fewer surface Ca channels\nimpaired Ca dynamics"];
  I [label="Defective glutamate\nexocytosis"];
  J [label="Motor and behavioural deficits\nBEFORE neuron loss"];
  K [label="Axonal and dendritic\nplasmalemmal accumulation"];
  L [label="Intra-axonal aggregates\ndendritic degeneration"];
  M [label="Bax-dependent\ngranule neuron apoptosis"];
  N [label="Neuron loss\n(dispensable for symptoms)"];
  O [label="Synaptic terminal loss\nregional atrophy"];
  P [label="Reduced neuroprotective\nactivity of PrP"];
  Q [label="Chorea, psychiatric change,\ndementia at 28 y"];
  A -> B;
  B -> C;
  C -> D;
  D -> E;
  D -> F;
  F -> G;
  G -> H;
  H -> I;
  I -> J;
  D -> K;
  K -> L;
  L -> M;
  M -> N [style=dashed];
  L -> O;
  J -> Q;
  O -> Q;
  B -> P [style=dashed];
  P -> Q [style=dashed];
}
```

### Notes on the chain: three unresolved conflicts

<i class="fa-scale-balanced"></i> **Subcellular localisation of mutant PrP in vivo.** The ER-retention model rests on cell culture. Ultrastructural work in Tg(PG14) brain found the opposite emphasis: *"mutant PrP is localized primarily on the plasma membrane of dendrites and unmyelinated axons in the hippocampus and cerebellum, with little labeling of either neuronal cell bodies or intracellular organelles."* ([PMID: 19700753](https://pubmed.ncbi.nlm.nih.gov/19700753/)). Step 5 is the weakest link in the chain as written. A model in which the alpha-2-delta-1 interaction happens during biosynthesis while the bulk of the steady-state protein sits at the membrane reconciles the two, and has not been tested directly.

<i class="fa-scale-balanced"></i> **Copper binding cooperativity.** Reports of positive cooperativity in octarepeat copper binding conflict with later titration work. The conclusion relevant to HDL1 (the coordination-mode transition at 8-9 total repeats) is from a single laboratory and has not been independently replicated.

<i class="fa-circle-xmark"></i> **PrP superoxide dismutase activity is refuted.** Early reports that PrP has intrinsic SOD activity were not sustained by later work. Copper-related mechanisms in HDL1 should not be framed as loss of an antioxidant enzyme.

### Molecular pathways, cellular processes and GO terms

- Protein misfolding and aggregation: GO:0006457 (protein folding) and its failure; GO:0030163 (protein catabolic process) for the degradation arm.
- Copper ion binding and homeostasis: GO:0005507 (copper ion binding), GO:0055070 (cellular copper ion homeostasis). The ligand is CHEBI:29036 (copper(2+)); zinc, CHEBI:29105 (zinc(2+)), also binds the octarepeat.
- Synaptic transmission: GO:0007268 (chemical synaptic transmission).
- Apoptosis: GO:0006915 (apoptotic process).
- Autophagy and lysosomal clearance: GO:0006914 (autophagy). Overexpression of p62/SQSTM1 relieves cytosolic PrP aggregation and apoptosis through an autophagy-lysosome-dependent route in HEK293 cells expressing PrP-PG14 ([PMID: 24240628](https://pubmed.ncbi.nlm.nih.gov/24240628/)). Hsp70 selectively mediates degradation of cytosolic PrPs and restores cytosolic-PrP-induced cytotoxicity ([PMID: 23216755](https://pubmed.ncbi.nlm.nih.gov/23216755/)).
- Cell types: CL:0000540 (neuron), CL:0000120 (granule cell) for the mouse cerebellar model, CL:0000127 (astrocyte) for the gliosis.

**Metabolic changes.** <i class="fa-circle-question"></i> No metabolomic or lipidomic study of HDL1 or any OPRI carrier exists in MetaboLights, Metabolomics Workbench or the primary literature. The only metabolic signal is indirect: MR spectroscopy of the posterior cingulate gyrus in 4 at-risk OPRI carriers versus 13 controls gave *"increased choline/creatine, P = .003 and increased myoinositol/creatine ratio, P = .003"* ([PMID: 22612156](https://pubmed.ncbi.nlm.nih.gov/22612156/)), pointing at membrane turnover and glial activation.

**Immune involvement.** Neuroinflammation is a documented component of prion disease progression and is reversible by PrP lowering: *"Rise in both neuroinflammation and neuronal injury markers can be reversed by a single dose of PrP-lowering ASO administered after the detection of pathological change."* ([PMID: 32776089](https://pubmed.ncbi.nlm.nih.gov/32776089/)). No autoimmune or immunodeficiency component exists. Gliosis is annotated as an occasional HDL1 phenotype, HP:0002171 (Gliosis).

**Molecular profiling.** The only profiling study in an OPRI system is 2-D differential proteomics of Tg(PG14) cerebellum across preclinical, onset and symptomatic stages, which found the preclinical calcineurin decrease ([PMID: 16572473](https://pubmed.ncbi.nlm.nih.gov/16572473/)). <i class="fa-circle-xmark"></i> No transcriptomic, single-cell, spatial, multi-omics or CRISPR/RNAi screen dataset exists for HDL1 or any OPRI model. GEO, ArrayExpress, PRIDE and DepMap searches returned nothing specific to OPRI.

---

## 7. Anatomical structures affected

**Organ level.** Primary: UBERON:0000955 (brain), within UBERON:0001016 (nervous system). No other organ system is primarily affected. Secondary involvement is the end-stage cascade of a progressive neurodegenerative disease: aspiration and respiratory infection, immobility, malnutrition. The peripheral nervous system shows mutant PrP aggregates in the mouse model ([PMID: 18514536](https://pubmed.ncbi.nlm.nih.gov/18514536/)), and no peripheral neuropathy is reported clinically in HDL1.

**Regional localisation (bilateral, symmetric).** Imaging across the five HDL1 families shows *"ventricular enlargement and diffuse brain atrophy, primarily affecting the basal ganglia, frontal lobes, temporal lobes and cerebellum."* ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)).

| Structure | UBERON term | Evidence |
|---|---|---|
| Basal ganglia | UBERON:0010011 (collection of basal ganglia) | Cell loss and gliosis at autopsy (OMIM); atrophy on imaging (PMID 40461170) |
| Frontal lobe | UBERON:0016525 (frontal lobe) | Atrophy (PMID 40461170); cortical thinning in 6-OPRI (PMID 21849340) |
| Temporal lobe | UBERON:0001871 (temporal lobe) | Atrophy (PMID 40461170) |
| Parietal lobe | UBERON:0001872 (parietal lobe) | Atrophy (PMID 40461170); cortical thinning (PMID 21849340) |
| Occipital lobe | UBERON:0016527 (occipital lobe) | Cortical thinning in 6-OPRI (PMID 21849340) |
| Cerebellum | UBERON:0002037 (cerebellum) | Molecular layer atrophy with kuru-type and multicentric plaques (PMID 10581230) |
| Hippocampus | UBERON:0002421 (hippocampal formation) | T2-FLAIR signal increase in 8-OPRI (PMID 40461170); mutant PrP plasmalemmal accumulation in mouse (PMID 19700753) |
| Thalamus | UBERON:0001897 (dorsal plus ventral thalamus) | Spongiosis more marked in thalamus (PMID 10581230) |
| Cerebral ventricle | UBERON:0002286 (third ventricle) and lateral ventricles | Ventriculomegaly, HP:0002119 |

Cortical thinning in 6-OPRI carriers maps onto cognition: *"Cortical thinning distribution correlated with the neuropsychological profile in the 6-OPRI group principally involving the parietal, occipital and posterior frontal regions."* ([PMID: 21849340](https://pubmed.ncbi.nlm.nih.gov/21849340/)).

**Tissue and cell level.** Nervous tissue only. CL:0000540 (neuron) is the primary target, CL:0000127 (astrocyte) shows reactive gliosis. In the mouse model the vulnerable population is CL:0000120 (granule cell) of the cerebellum, a species difference from the human striatal-predominant picture. The human HDL1 cell-type target has not been established by single-cell methods.

**Subcellular level.**

| Compartment | GO term | Role |
|---|---|---|
| Endoplasmic reticulum | GO:0005783 (endoplasmic reticulum) | Partial retention of mutant PrP; site of alpha-2-delta-1 trapping |
| Plasma membrane | GO:0005886 (plasma membrane) | Steady-state location of mutant PrP on dendrites and unmyelinated axons |
| Dendrite | GO:0030425 (dendrite) | Mutant PrP accumulation, degeneration |
| Axon | GO:0030424 (axon) | Intra-axonal aggregates along tracts |
| Synaptic vesicle | GO:0008021 (synaptic vesicle) | Defective glutamate exocytosis |
| Lysosome | GO:0005764 (lysosome) | Autophagy-lysosome clearance of aggregated mutant PrP |
| Cytosol | GO:0005829 (cytosol) | Cytosolic PrP species, Hsp70- and p62-dependent degradation |

Wild-type PrP-C is a GPI-anchored cell surface protein; the specific GO term "anchored component of plasma membrane" was not confirmed by lookup and is left unmapped.

**Lateralization.** Bilateral and broadly symmetric. No report of asymmetric onset or unilateral atrophy in any HDL1 kindred.

---

## 8. Temporal development

**Onset.** Adult, third to fourth decade, insidious. HP:0011462 (Young adult onset) is annotated 11/11 in the French kindred, mean 28 years, range 21-34 ([PMID: 10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/)). The Swedish kindred linkage paper gives onset range 23-41 years, mean 29.7 ([PMID: 11593450](https://pubmed.ncbi.nlm.nih.gov/11593450/)). Across all five published families: *"A literature review identified five families with HDL-1, with age of onset ranging from 18 years to 54 years and disease duration from 3 months to over 20 years."* ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)). Onset is typically psychiatric, with the movement disorder following, which is why six patients in the French kindred were first admitted to psychiatric institutions.

**Repeat length sets onset age at about six years per repeat.** Regressing published mean onset age on the number of extra octapeptide repeats, using four points traceable to a verified abstract or to OMIM (3 extra repeats at the "above 60 years" bin edge, [PMID: 19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/); 5 extra repeats at 44.8 years, SD 9.9, n = 25 from 14 families, [PMID: 42185544](https://pubmed.ncbi.nlm.nih.gov/42185544/); 8 extra repeats at 28 years, OMIM 603218, and 27.5 years, range 21-34, n = 4, [PMID: 10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/)), gives a slope of **-6.32 years per extra repeat, 95% CI -6.96 to -5.69, r = -0.9974, r² = 0.9947, p = 0.0026**, with an intercept of 78.0 years at zero extra repeats. Pairwise slopes computed without the regression span -5.60 to -7.60 years per repeat, so the magnitude is not an artefact of the fit.

{{figure:plot_10.png|caption=Published mean age at symptom onset against number of extra PRNP octapeptide repeats. The fitted slope is -6.32 years per extra repeat (95 percent CI -6.96 to -5.69, r squared 0.995, p = 0.0026). HDL1, at eight extra repeats, sits at the short-onset end of the series.}}

**Progression.** Progressive, with no remission, relapse or fluctuation. Clinical staging for HDL1 has not been formalised; the practical description is an early psychiatric phase (mania, depression, delusion, personality change), a middle phase with chorea, dysarthria, gait disturbance and emerging dementia, and a late akinetic, mute, bed-bound phase. Progression rate is slow relative to sporadic CJD and variable within and between families.

**Duration.** Chronic and lifelong from onset to death. Across published series: 5 to 11 years in the Danish family ([PMID: 31107536](https://pubmed.ncbi.nlm.nih.gov/31107536/)), a mean of 15.1 years in the Swedish kindred, the longest of all 8-OPRI families ([PMID: 24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/)), and 3 months to over 20 years across the full five-family review ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)).

**Inverse onset-duration relationship.** Earlier onset predicts longer survival in 8-OPRI ([PMID: 24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/)), and the same inverse correlation was found in the large 6-OPRI kindred ([PMID: 16923955](https://pubmed.ncbi.nlm.nih.gov/16923955/)). That paper also separates the two phenomena genetically: codon 129 conferred 41% of the variance in age of onset but had no effect on disease duration, *"suggesting different molecular mechanisms are involved in determining disease onset and rate of clinical progression."*

**Remission.** None, spontaneous or treatment-induced.

**Critical periods.** The therapeutic window is the long presymptomatic phase. Carriers are identifiable by PRNP repeat sizing decades before onset, and PrP has a 5-6 day half-life in brain with CSF PrP mirroring brain PrP in real time ([PMID: 39605733](https://pubmed.ncbi.nlm.nih.gov/39605733/)), so a PrP-lowering drug would reach steady-state effect within weeks of dosing. The protracted clinical course of HDL1 widens the window relative to sporadic CJD.

---

## 9. Inheritance and population

**Prevalence and incidence.** <i class="fa-circle-xmark"></i> **No prevalence figure exists for HDL1.** Orphanet publishes no prevalence record for ORPHA:157941, verified by its absence from en_product9_prev.xml. Five families have been reported worldwide. The best available denominator is the inherited prion disease class: UK data over 1990-2019 identified 225 patients with 21 different IPD mutations from 116 kindreds, with an estimated 303 UK families segregating IPD mutations, 1,091 UK mutation carriers and a lifetime risk of roughly 1 in 60,000 ([PMID: 35754056](https://pubmed.ncbi.nlm.nih.gov/35754056/)). HDL1 is a small fraction of that total.

**Inheritance pattern.** Autosomal dominant. All affected individuals in the reported kindreds are heterozygous.

**Penetrance.** Apparently complete and age-dependent in the published 8-OPRI kindreds, with an important qualification that applies across PRNP. Analysis of 16,025 prion disease cases, 60,706 population control exomes and 531,575 individuals genotyped by 23andMe found that *"other variants have genuine effects on disease susceptibility but confer lifetime risks ranging from <0.1 to ~100%"* ([PMID: 26791950](https://pubmed.ncbi.nlm.nih.gov/26791950/)). Penetrance is variant-specific and cannot be generalised across the gene. Prospective follow-up revises retrospective penetrance downward: *"Among 99 initially asymptomatic individuals with the pathogenic E200K variant, more than 936 person-years of follow-up, 18 deaths were observed, significantly fewer than 27.4 expected according to life tables based on retrospective data."* ([PMID: 42662715](https://pubmed.ncbi.nlm.nih.gov/42662715/)). <i class="fa-triangle-exclamation"></i> No prospective penetrance estimate exists for 8-OPRI, and the published figure derives from ascertained families, which inflates it.

**Expressivity.** Wide, both within and between kindreds. Onset spans 18-54 years and duration 3 months to over 20 years across five families carrying the same class of lesion ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)). Codon 129 and sex together explain up to 50% of onset variance within the 8-OPRI group ([PMID: 24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/)).

**Genetic anticipation.** <i class="fa-circle-xmark"></i> Not reported in HDL1. The PRNP octarepeat is not known to expand further on transmission, unlike the CAG tracts of HTT or JPH3. Repeat length appears stable within kindreds. No instability study has been published for the 8-OPRI allele specifically.

**Germline mosaicism.** Not reported in any OPRI kindred.

**Founder effects.** Documented in other OPRI mutations rather than in HDL1. The largest known OPRI kindred, a 6-OPRI family from southeast England, traces to *"a single founder for both this large kindred and a smaller family in the mid-18th century"* by genealogical, SNP and microsatellite haplotype analysis ([PMID: 16923955](https://pubmed.ncbi.nlm.nih.gov/16923955/)). The five HDL1 families arose independently.

**Consanguinity.** Irrelevant to a dominant disorder; no role reported.

**Carrier frequency.** Effectively zero in the general population. The 8-OPRI allele has zero copies in 807,162 gnomAD individuals. "Carrier" in the autosomal recessive sense does not apply; presymptomatic heterozygotes in affected families carry a 50% transmission risk.

**Population demographics.** No ethnic or geographic concentration. The five reported families are Swedish, French, Danish, Chinese and one additional kindred, consistent with independent recurrent mutation rather than a founder distribution. Codon 129 ancestry distribution (section 4) predicts that East Asian OPRI carriers will almost all be cis-methionine. No sex ratio difference in disease occurrence is reported; sex modifies onset age rather than risk.

---

## 10. Diagnostics

### The diagnostic trap

<i class="fa-triangle-exclamation"></i> HDL1 does not produce the imaging or EEG signature that defines sporadic CJD. In the genetically confirmed Chinese 8-OPRI case: *"Neuroimaging showed increased T2-Fluid Attenuated Inversion Recovery (FLAIR) signals in the hippocampi and atrophic changes in the frontal and parietal lobes. Electroencephalography indicated a slowed background rhythm."* ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)). In a 12-OPRI kindred: *"Generalized tonic-clonic seizures developed later in the disease course, and electroencephalography revealed spike and wave discharges but no periodic sharp-wave complexes."* ([PMID: 21911696](https://pubmed.ncbi.nlm.nih.gov/21911696/)). There is no report of cortical ribboning on DWI or of periodic sharp-wave complexes in any OPRI kindred. A negative DWI and a non-periodic EEG do not exclude inherited prion disease.

### Genetic testing: the definitive test

**Targeted PRNP octapeptide repeat sizing by PCR fragment-length analysis is the test that makes the diagnosis.** It must be ordered explicitly. Three structural facts conceal the lesion from routine pipelines:

1. ClinVar folds the lesion into a single range allele, `NM_000311.5(PRNP):c.154_177[6_13]` (VCV000013394), so a search by a specific HGVS insertion string will not retrieve it, and pipelines keying on single-nucleotide HGVS miss it entirely.
2. In gnomAD v4 every octarepeat insertion call carries the AS_VQSR filter flag and the largest insertion observed in 807,162 individuals is 2-OPRI, because short reads do not resolve a GC-rich tandem repeat.
3. The large PRNP penetrance study excluded large insertions for exactly this reason.

| Modality | Utility for HDL1 |
|---|---|
| <i class="fa-circle-check"></i> Repeat expansion testing (PCR sizing of the octarepeat) | Definitive. The only reliable method. |
| Single gene testing (PRNP sequencing) | Detects point mutations; reports the insertion only if the assay includes fragment sizing |
| Gene panels | Useful only if the panel explicitly includes PRNP OPRI sizing; most HD phenocopy panels do not |
| <i class="fa-circle-xmark"></i> WES | Unreliable for this lesion. A negative exome does not exclude HDL1 |
| <i class="fa-circle-xmark"></i> WGS (short read) | Unreliable for the same reason; long-read WGS has not been evaluated at this locus |
| CMA, karyotyping, FISH | Not applicable; the lesion is 192 bp, far below resolution |
| mtDNA testing | Not applicable |

**Diagnostic yield in HD phenocopies.** A Stockholm tertiary centre screened 73 HTT-negative samples for C9orf72, PRNP OPRI, JPH3, ATXN2, ATXN3 and TBP: *"The screening identified two patients with SCA17, one patient with IPD associated with 5-OPRI but none with nucleotide expansions in C9orf72 or for HDL2, SCA2 or SCA3."* ([PMID: 37379724](https://pubmed.ncbi.nlm.nih.gov/37379724/)). PRNP OPRI yield is 1/73 = **1.4%**, the same order as C9orf72, where a meta-analysis of 812 HD phenocopy patients across seven studies gave a pooled frequency of 2% (CI 1-3%, I² = 15%) ([PMID: 32775019](https://pubmed.ncbi.nlm.nih.gov/32775019/)).

Cohorts that omit PRNP return correspondingly lower totals: 159 Indian choreatic patients screened for HTT, JPH3, TBP, ATN1, PPP2R2B and C9orf72 (94 HTT-positive, no other pathogenic expansions, PRNP not tested, [PMID: 32675418](https://pubmed.ncbi.nlm.nih.gov/32675418/)); 20 Portuguese phenocopies yielding 1 C9orf72 with PRNP not tested ([PMID: 29441485](https://pubmed.ncbi.nlm.nih.gov/29441485/)); a black South African series screening ATN1, ATXN2, ATXN7, TBP and C9orf72 with no PRNP arm ([PMID: 29801887](https://pubmed.ncbi.nlm.nih.gov/29801887/)). Published OPRI frequencies in phenocopy cohorts are floor estimates.

{{figure:plot_7.png|caption=Diagnostic yield of expansion testing in Huntington disease phenocopy cohorts, and the therapeutic trial timeline in prion disease. PRNP octarepeat sizing returns 1.4 percent in the one cohort that tested for it, against a pooled 2 percent for C9orf72.}}

### Biomarkers and laboratory tests

**CSF prion biomarkers.** RT-QuIC is the highest-performing CSF assay in prion disease generally. In an endemic Slovak E200K cohort of 77 patients, RT-QuIC sensitivity was 97.4% (75/77), total tau 83.1% and 14-3-3 protein 54.5% ([PMID: 42621919](https://pubmed.ncbi.nlm.nih.gov/42621919/)). A full-length human E200K recombinant substrate raised CSF sensitivity from 78% to 93% for symptomatic CJD and from 19% to 75% for fatal familial insomnia relative to the hamster-sheep substrate, and detected seeding activity in tear fluid in 85% of sCJD, 64% of symptomatic genetic prion disease and 57% of healthy mutation carriers, with 1 of 184 non-prion controls positive ([PMID: 41572403](https://pubmed.ncbi.nlm.nih.gov/41572403/)). Hair root RT-QuIC reached 45.8% sensitivity and 100% specificity in 177 patients ([PMID: 41286547](https://pubmed.ncbi.nlm.nih.gov/41286547/)). <i class="fa-triangle-exclamation"></i> **No RT-QuIC performance data exist for the OPRI subgroup, and none for 8-OPRI.** Modified QuIC assays were developed partly because *"certain prion subtypes, such as rare inherited forms or atypical sporadic variants, can produce structural configurations that resist amplification"* ([PMID: 42807189](https://pubmed.ncbi.nlm.nih.gov/42807189/)), so a negative RT-QuIC in a suspected OPRI case should not close the question.

**Western blot for PrPSc.** <i class="fa-triangle-exclamation"></i> Can be negative in OPRI disease. One of six 144 bp (6-OPRI) insertion cases had PrP deposits composed almost entirely of protease-sensitive PrPSc with no detectable protease-resistant PrPSc: *"The presence of the predominant sPrPSc but absence of rPrPSc in this 144-bp insertion-linked inherited CJD case suggests that mutant sPrPSc is the main component of the PrP deposit patches and sPrPSc is sufficient to cause neurotoxicity and prion disease."* ([PMID: 23515139](https://pubmed.ncbi.nlm.nih.gov/23515139/)). A negative proteinase K blot does not exclude the diagnosis.

**Other CSF markers.** GAP43 positivity by Western blot reached 70.8% in sCJD, 65.7% in T188K gCJD and 72.7% in E200K gCJD against 27.8% in non-prion controls, comparable to 14-3-3 and calmodulin and inferior to RT-QuIC and total tau ([PMID: 41751815](https://pubmed.ncbi.nlm.nih.gov/41751815/)). Neurofilament light chain is elevated in HD and HDL2 ([PMID: 39973395](https://pubmed.ncbi.nlm.nih.gov/39973395/)) and would be expected to rise in HDL1, and has not been measured in any OPRI carrier.

### Imaging

MRI shows ventricular enlargement and diffuse atrophy of basal ganglia, frontal and temporal lobes and cerebellum, with increased T2-FLAIR signal in the hippocampi in the confirmed 8-OPRI case ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)). Cortical thinning in 6-OPRI carriers involves parietal, occipital and posterior frontal regions and correlates with the neuropsychological profile (n = 18 6-OPRI versus 8 P102L GSS, [PMID: 21849340](https://pubmed.ncbi.nlm.nih.gov/21849340/)). FDG-PET change coincided with the onset of cognitive impairment in a longitudinally followed 12-OPRI kindred ([PMID: 32602775](https://pubmed.ncbi.nlm.nih.gov/32602775/)). MR spectroscopy in 4 presymptomatic carriers gave the only quantitative presymptomatic imaging signal: choline/creatine and myoinositol/creatine both elevated at P = .003 ([PMID: 22612156](https://pubmed.ncbi.nlm.nih.gov/22612156/)). <i class="fa-triangle-exclamation"></i> Both the MRS (n = 4) and the FDG-PET series are very small.

### Pathology

Autopsy in the French kindred showed cerebellar molecular layer atrophy with kuru-type and multicentric PrP-positive plaques, spongiosis limited to plaque peripheries and more marked in thalamus ([PMID: 10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/)). The OMIM clinical synopsis records cell loss and gliosis in basal ganglia, fibrillary plaques in cerebellar cortex and mild spongiosis. The plaque-predominant, spongiosis-poor picture is GSS-like.

### Differential diagnosis

| Condition | Gene | Distinguishing feature |
|---|---|---|
| MONDO:0007739 (Huntington disease) | HTT | HTT CAG expansion present; by definition absent in HDL1 |
| HDL2 | JPH3 | CTG/CAG expansion in JPH3; African ancestry predominant; median diagnosis 44 y, median duration 11 y in 33 Brazilian patients, apathy and depression prominent ([PMID: 40914005](https://pubmed.ncbi.nlm.nih.gov/40914005/)); smaller thalamic volumes than HD ([PMID: 30682531](https://pubmed.ncbi.nlm.nih.gov/30682531/)) |
| HDL3 | Unknown | Recessive, single family |
| HDL4 / SCA17 | TBP | Second most common identified phenocopy cause |
| C9orf72 disease | C9orf72 | Pooled 2% of HD phenocopies (PMID 32775019); dystonia, chorea, myoclonus, tremor, rigidity ([PMID: 24363131](https://pubmed.ncbi.nlm.nih.gov/24363131/)) |
| Sporadic CJD | None | Onset 2-4 decades later, duration months, DWI ribboning and periodic sharp waves usually present |
| Other inherited prion diseases | PRNP point mutations | Sequencing distinguishes; E200K, D178N, P102L have distinct phenotypes |

The overlap with HDL2 is the clinically closest: median diagnosis at 44 years and 11-year duration in HDL2 against onset in the third to fourth decade with psychiatric presentation and 15.1-year mean survival in 8-OPRI.

### Screening of asymptomatic individuals

Predictive PRNP repeat sizing in at-risk relatives, offered with genetic counselling under the protocols established for Huntington disease. No newborn or population carrier screening exists or is indicated, given the allele's absence from 807,162 population individuals. Cascade testing within affected families is the appropriate approach. NCIT:C15220 (Genetic Testing) and NCIT:C16478 (Genetic Counseling) apply.

### Clinical criteria

No HDL1-specific diagnostic criteria exist. The WHO and European sporadic CJD criteria perform poorly here because they weight DWI and periodic EEG, both typically absent. The practical criterion is a Huntington-like syndrome with negative HTT testing plus a pathogenic PRNP octarepeat insertion on targeted sizing, with or without a positive family history.

---

## 11. Outcome and prognosis

**Survival.** Uniformly fatal. Median survival from symptom onset across the five HDL1 families ranges from the Danish 5-11 years to the Swedish mean of 15.1 years, the longest among 8-OPRI families ([PMID: 24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/)), with the full five-family range running 3 months to over 20 years ([PMID: 40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/)). With onset at a mean of 28 years and a 5-15 year course, death typically occurs in the fourth or fifth decade, a loss of roughly 40 years of life expectancy.

<i class="fa-circle-xmark"></i> No 5-year or 10-year survival rate, mortality rate or disease-specific mortality figure has been published for HDL1, because the total described population is under 50 patients.

**Prognostic factors.**

| Factor | Direction | Evidence |
|---|---|---|
| Repeat number | More repeats, earlier onset and shorter duration | p < 0.001 for both in 55 patients ([PMID: 15258222](https://pubmed.ncbi.nlm.nih.gov/15258222/)); P < 0.001 for both in 164 patients (PMID 37689591) |
| Codon 129 cis allele | Methionine, earlier onset and longer survival; valine, later onset and shorter duration | PMIDs 24275071, 37689591 |
| Sex | Female, earlier onset and earlier death | PMID 24275071, small numbers |
| Age at onset | Earlier onset predicts longer survival | PMIDs 24275071, 16923955 |
| Codon 129 and duration | Codon 129 explains 41% of onset variance and has no effect on duration | PMID 16923955 |

**Morbidity and disability.** Progressive loss of independent mobility, communication and cognition, ending in an akinetic mute bed-bound state. Complications follow the usual pattern for advanced neurodegenerative disease: aspiration pneumonia, dysphagia and malnutrition, immobility complications, and seizures in a minority (HP:0001250, occasional).

**Recovery potential.** None. No recovery, remission or plateau is reported with any intervention.

**Prognostic biomarkers.** <i class="fa-circle-question"></i> None validated. CSF PrP, neurofilament light chain and RT-QuIC kinetics are plausible candidates by analogy with other prion diseases, and CSF PrP has been established as a pharmacodynamic biomarker for PrP-lowering drugs ([PMID: 31861275](https://pubmed.ncbi.nlm.nih.gov/31861275/)), and none has been measured longitudinally in an OPRI carrier.

**Quality of life measures.** <i class="fa-circle-xmark"></i> None applied to any OPRI cohort.

---

## 12. Treatment

**There is no disease-modifying treatment for HDL1.** Current care is symptomatic and supportive.

### Symptomatic pharmacotherapy

No trial has been conducted in HDL1 or in any OPRI cohort. Management follows Huntington disease practice: antichoreic agents for HP:0002072 (Chorea), antipsychotics and antidepressants for HP:0000746 (Delusion) and HP:0000716 (Depression), antiepileptics for HP:0001250 (Seizure). The relevant general NCIT intervention term is NCIT:C15632 (Drug Therapy). Specific agent-level NCIT terms were not looked up and are left unassigned rather than guessed.

### Interventions that failed in human prion disease

| Trial | Intervention | Phase | n | Sponsor | Outcome |
|---|---|---|---|---|---|
| NCT00104663 (PRION-1) | Quinacrine | Interventional | 160 | MRC | No change in outcome |
| NCT00183092 | Quinacrine vs placebo | 2 | 69 | UCSF | No change in outcome |
| NCT04846335 | Doxycycline vs placebo, preventive in at-risk FFI carriers | 2 | 29 | Mario Negri Institute | No change in outcome |

### Open interventional trials in prion disease

<i class="fa-triangle-exclamation"></i> **None of these is specific to HDL1 or to OPRI alleles.** All enrol prion disease broadly.

| Trial | Intervention | Phase | n | Sponsor | Status |
|---|---|---|---|---|---|
| <i class="fa-pills"></i> NCT06153966 (PrProfile) | ION717, antisense oligonucleotide vs placebo | 1/2 | 85 | Ionis Pharmaceuticals | Active, not recruiting; started 2024-01-04 |
| NCT07444580 | PrP-targeting siRNA | 1 | 45 | Broad Institute of MIT and Harvard | Recruiting from 2026-05-15 |
| NCT07832370 | ALN-6457 | 1/2 | 60 | Regeneron | Not yet recruiting; start 2026-10-23 |
| NCT07482085 | Efavirenz vs placebo in CJD | 3 | 246 | Xuanwu Hospital Beijing | Recruiting from 2026-04-14 |

### Observational cohorts recruiting presymptomatic carriers

NCT05124392 (OBSERVE, Massachusetts General Hospital, n = 150), NCT07732608 (PROSPECT registry, n = 2000), NCT05746715 (natural history of preclinical genetic CJD, Tel-Aviv Sourasky, n = 126), NCT02837705 (therapeutic antibodies from PRNP mutation carriers, University of Zurich, n = 213). These are the realistic enrolment routes for an HDL1 carrier today.

### Why PrP lowering is the right target for an OPRI allele

The strategy is allele-agnostic: the expanded protein cannot misfold if it is not made. Three lines of evidence support it.

**Genetic safety rationale in humans.** *"Truncating variants in PRNP have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, a finding that supports the safety of therapeutic suppression of prion protein expression."* ([PMID: 26791950](https://pubmed.ncbi.nlm.nih.gov/26791950/)). This is reinforced by the gnomAD constraint data reported here: pLI 0.000196, LOEUF 1.086, and a 1-OPRD deletion allele carried at 1.35% frequency and classified Benign/Likely benign.

**Efficacy in prion-infected mice.** *"We demonstrate that <25% PrP suppression is sufficient to extend survival and delay symptoms in a prophylactic paradigm. Rise in both neuroinflammation and neuronal injury markers can be reversed by a single dose of PrP-lowering ASO administered after the detection of pathological change."* ([PMID: 32776089](https://pubmed.ncbi.nlm.nih.gov/32776089/)). And on dose and timing: *"Prophylactic treatments given every 2-3 months extended survival times 61-98%, and a single injection at 120 days post-infection, near the onset of clinical signs, extended survival 55% (87 days). In contrast, a non-targeting control ASO was ineffective."* ([PMID: 31361599](https://pubmed.ncbi.nlm.nih.gov/31361599/)). The non-targeting control result matters: the benefit comes from PrP lowering, not from a sequence-independent ASO effect.

**Expert consensus on the target population.** *"Thus, the most promising therapeutic goal to date is preventing or delaying phenoconversion in carriers of pathogenic mutations by lowering prion protein expression."* ([PMID: 37334903](https://pubmed.ncbi.nlm.nih.gov/37334903/)).

**Pharmacology supporting trial design.** ASOs dosed into CSF are active in every brain cell type, with target RNA suppression in effectively every sequenced cell rather than intense knockdown in a subset, and duration of action differs by cell type, being shorter in microglia than in neurons ([PMID: 37188501](https://pubmed.ncbi.nlm.nih.gov/37188501/)). PrP has a 5-6 day half-life in brain, unaffected by over- or under-expression, with mouse and human PrP turning over at similar rates and CSF PrP mirroring brain PrP in real time ([PMID: 39605733](https://pubmed.ncbi.nlm.nih.gov/39605733/)). CSF PrP measurement is not confounded by ASO binding ([PMID: 31861275](https://pubmed.ncbi.nlm.nih.gov/31861275/)).

### Why HDL1 is an unusually favourable setting for this strategy

Carriers are identifiable presymptomatically by PRNP repeat sizing decades before the mean onset of 28 years, penetrance in the reported kindreds is high so the at-risk window is predictable, and the clinical course runs for years rather than the months typical of sporadic CJD, which widens the treatment window. The obstacle is numbers: five families worldwide means HDL1 will be enrolled within a broader genetic prion disease trial, never studied alone.

### Other therapeutic directions

Gene and epigenome editing of PRNP (CRISPR-Cas, dCas9 repressors) permits permanent or reversible transcriptional control and is preclinical ([PMID: 42259419](https://pubmed.ncbi.nlm.nih.gov/42259419/)). Anti-PrP immunotherapy and modulation of glial dysfunction are also under investigation, with the field having *"shifted from repurposed small molecules toward more mechanism-based strategies"* while *"evidence of clinical efficacy in human patients is lacking"* ([PMID: 42756044](https://pubmed.ncbi.nlm.nih.gov/42756044/)).

<i class="fa-lightbulb"></i> **A mechanism-specific option that has not been tested.** The alpha-2-delta-1 mistrafficking step (PMID 22542184) is a druggable target in its own right: alpha-2-delta-1 is the binding site of gabapentin and pregabalin. Whether a ligand that occupies this site alters mutant PrP binding or restores channel trafficking has not been examined in any OPRI model.

### Supportive and rehabilitative care

Physical therapy for gait disturbance (HP:0001288) and ataxia (HP:0002066), occupational therapy, speech and swallowing therapy for dysarthria (HP:0001260) and later dysphagia, nutritional support, and psychiatric care. NCIT:C15682 (Physical Therapy) and NCIT:C15328 (Rehabilitation Therapy) apply; the specific NCIT term for speech therapy was not confirmed and is omitted. Genetic counselling for the patient and at-risk relatives is part of care.

### Pharmacogenomics, surgery, cell therapy, immunotherapy

<i class="fa-circle-xmark"></i> No pharmacogenomic marker is established for any drug used in HDL1. No surgical intervention is indicated. No cell therapy or approved immunotherapy exists.

---

## 13. Prevention

**Primary prevention.** Not possible for a carrier: the lesion is germline and present from conception. Prevention operates at the level of transmission to the next generation. Options are preimplantation genetic testing and prenatal diagnosis, both technically straightforward once the family's repeat length is characterised, both requiring genetic counselling under the frameworks developed for Huntington disease. The specific ontology terms for preimplantation genetic diagnosis and prenatal diagnosis were not confirmed by lookup and are left unassigned.

**Secondary prevention.** The realistic target. Presymptomatic identification by PRNP repeat sizing in at-risk relatives, followed by enrolment in a natural history cohort (NCT05124392, NCT07732608, NCT05746715) and, if a PrP-lowering drug reaches approval, by treatment before phenoconversion. This is the stated goal of the field (PMID 37334903).

**Tertiary prevention.** Management of complications: aspiration precautions and swallowing assessment, falls prevention, seizure control, pressure area care, nutrition.

**Immunization.** Not applicable. No vaccine exists or is in development for a prion disease.

**Population screening.** Not indicated. The allele is absent from 807,162 gnomAD individuals, so population screening would have a prohibitive false-positive to true-positive ratio. Cascade testing within affected families is the appropriate strategy.

**Risk stratification.** Within a known 8-OPRI family, cis codon 129 genotype and sex refine the expected onset window (together explaining up to 50% of onset variance, PMID 24275071), and the six-years-per-repeat relationship generalises the expectation across OPRI families of different lengths.

**Behavioural and public health interventions, environmental interventions, prophylaxis.** <i class="fa-circle-xmark"></i> None applicable. No lifestyle modification is known to alter risk or course. Standard prion decontamination precautions for surgical instruments and autopsy material apply as a public health measure, not as prevention of the disease itself.

**Counselling.** The counselling content differs sharply between an OPRI expansion and an incidentally discovered PRNP missense variant. Because PRNP penetrance is variant-specific and *"confer lifetime risks ranging from <0.1 to ~100%"* (PMID 26791950), a carrier of an incidentally found missense variant must not be counselled as a carrier of an 8-OPRI. The 6.32 years per repeat relationship (95% CI -6.96 to -5.69) converts a repeat count into an expected onset window, with the caveat that cis codon 129 shifts it further.

---

## 14. Other species and natural disease

**The finding here is a negative one with a clear shape: octapeptide repeat expansion has no natural animal counterpart.** All natural PRNP repeat variation in livestock and cervids runs in the deletion direction.

| Species | NCBITaxon | Natural octarepeat variation | Direction | Evidence |
|---|---|---|---|---|
| Cattle | NCBITaxon:9913 (Bos taurus) | 6 or 5 coding repeats (8/12 animals 6:6, 4/12 6:5) | Deletion | [PMID: 1671225](https://pubmed.ncbi.nlm.nih.gov/1671225/) |
| Goat | NCBITaxon:9925 (Capra hircus) | 3-repeat allele, the shortest natural PrP known; 14/15 carriers survived at least 4 years without disease | Deletion | [PMID: 9880037](https://pubmed.ncbi.nlm.nih.gov/9880037/) |
| Reindeer | NCBITaxon:9870 (Rangifer tarandus) | 24 bp (one-repeat) deletion | Deletion | [PMID: 31852336](https://pubmed.ncbi.nlm.nih.gov/31852336/) |
| Red deer | NCBITaxon:9860 (Cervus elaphus) | 24 bp deletion | Deletion | [PMID: 39095901](https://pubmed.ncbi.nlm.nih.gov/39095901/) |
| Dog | NCBITaxon:9615 (Canis lupus familiaris) | One-repeat deletion; no natural prion disease reported in this species | Deletion | [PMID: 32532135](https://pubmed.ncbi.nlm.nih.gov/32532135/) |
| White-tailed deer | NCBITaxon:9874 (Odocoileus virginianus) | The single reported cervid octarepeat insertion is in the **pseudogene** | Not in PRNP | [PMID: 16760415](https://pubmed.ncbi.nlm.nih.gov/16760415/) |

The 6:5 bovine genotype shows no BSE association in 370 Scottish cattle ([PMID: 7856030](https://pubmed.ncbi.nlm.nih.gov/7856030/)), and transgenic mice expressing bovine 5-repeat PrP were less efficient at replicating BSE prions than 6-repeat controls ([PMID: 17485546](https://pubmed.ncbi.nlm.nih.gov/17485546/)), so fewer repeats is neutral or mildly protective. Supra-wild-type expansions in animals exist only as engineered transgenes: bovine 7OR ([PMID: 14999066](https://pubmed.ncbi.nlm.nih.gov/14999066/)), bovine 10OR ([PMID: 16253245](https://pubmed.ncbi.nlm.nih.gov/16253245/)), mouse PG14 (MGI:2447086), kudu 6OR (MGI:5775412, MGI:5775417).

**Orthologous genes.** Prnp mouse MGI:97769, NCBI Gene 19122. PRNP orthologues are present across mammals; the octarepeat with its four histidines is a mammalian feature, absent in amphibian PrP.

**Natural prion disease in animals is a susceptibility trait, not a Mendelian one.** OMIA holds no separate phenes for scrapie, BSE, chronic wasting disease, transmissible mink encephalopathy or feline spongiform encephalopathy. All 57 species records sit under **OMIA:000944** (spongiform encephalopathy, susceptibility/resistance to), including OMIA:000944-9940 (*Ovis aries*), -9913 (*Bos taurus*), -9874 (*Odocoileus virginianus*), -9870 (*Rangifer tarandus*), -9685 (*Felis catus*), -452646 (*Neogale vison*). This was established by parsing the full 6,232-record OMIA phene table, so it is an exhaustive negative rather than a failed search.

The nearest natural animal analogue of an inherited human PRNP coding mutation is bovine **E211K**, a germline polymorphism equivalent to human E200K ([PMID: 18698343](https://pubmed.ncbi.nlm.nih.gov/18698343/)), not any repeat variant.

**Bovine regulatory indels are not octarepeat variants.** A 23 bp promoter and 12 bp intron 1 indel alter PRNP transcription through RP58 and SP1 sites ([PMID: 16141216](https://pubmed.ncbi.nlm.nih.gov/16141216/)) and associate with BSE in German cattle ([PMID: 17014722](https://pubmed.ncbi.nlm.nih.gov/17014722/)), with the same report stating the main BSE risk factor is environmental. These are regulatory, and conflating them with octarepeat length variation would be an error.

**Breed.** No VBO identifiers are relevant, because no breed-associated octarepeat expansion exists. Breed effects in animal prion disease relate to PRNP codon 136/154/171 haplotypes in sheep, a different mechanism.

**Comparative pathology and evolutionary conservation.** The contraction-permissive, expansion-prohibitive pattern holds in both humans (gnomAD deletions at 1.474% against insertions at 1.28e-04, a 115-fold asymmetry, with zero 8-OPRI alleles) and animals (free sampling down to 3 repeats, never above wild type). The repeat tract is evolutionarily free to shorten and never observed to lengthen in a natural population, which argues that expansion alleles are removed by selection or arise only by rare replication slippage. The octarepeat itself regulates liquid-liquid phase separation of PrP through its regularly spaced tryptophan residues, independently of the histidines and of copper ([PMID: 38657863](https://pubmed.ncbi.nlm.nih.gov/38657863/)), which suggests a conserved function that tolerates shortening better than lengthening.

**Zoonotic potential and cross-species susceptibility.** <i class="fa-circle-xmark"></i> No zoonotic potential is reported for HDL1 or any OPRI allele. No bioassay of 8-OPRI human material in any animal has been published, so cross-species transmissibility is untested. Transmission evidence for OPRI prions covers 6-OPRI only, where characteristics resembled classical sporadic CJD (PMID 16923955).

---

## 15. Model organisms

### The principal model: Tg(PG14)

| Property | Value |
|---|---|
| Allele | Tg(Prnp-PG14)1Dah, **MGI:2447086** |
| Species | NCBITaxon:10090 (Mus musculus) |
| Type | Transgenic, mouse PrP carrying a nine-octapeptide insertion (14 total mouse repeats) |
| Human counterpart | A nine-octapeptide insertion associated with inherited prion disorder, not the 8-OPRI of HDL1 |

**Phenotype recapitulation.** Spontaneous, progressive ataxia with cerebellar atrophy, astrogliosis, synaptic degeneration in the molecular layer, massive apoptosis of granule neurons, and accumulation of a partially protease-resistant mutant PrP. The model reproduces the core molecular events of HDL1: spontaneous misfolding without exogenous seed, intra-axonal aggregation, synaptic failure preceding cell death, and partial loss of normal PrP function.

**Model limitations.** <i class="fa-triangle-exclamation"></i> Three differences matter.
1. **Repeat count.** PG14 carries nine extra mouse repeats; HDL1 carries eight extra human repeats. Given the six-years-per-repeat relationship, this is not a trivial difference.
2. **Cell-type target.** The mouse phenotype is cerebellar and ataxic. The human phenotype is choreic, implying a striatal target. Step 11 of the causal chain crosses species on an unverified assumption.
3. **Overexpression.** Transgenic expression levels exceed physiological; the alpha-2-delta-1 trapping and the apoptosis may be dose-sensitive.

**Applications demonstrated in this model.** Separation of neurotoxicity from infectivity (PMIDs 12805461, 18034781); separation of symptom timing from neuronal death (PMID 15618403); identification of the alpha-2-delta-1 mechanism (PMID 22542184); subcellular localisation by electron microscopy (PMID 19700753); live imaging of aggregate formation using the GFP-tagged variant, which forms intra-axonal aggregates along axonal tracts in brain and peripheral nerve (PMID 18514536); preclinical proteomics (PMID 16572473); and the loss-of-function test by rescue of Tg(PrP-delta-32-134) (PMID 17510630).

### Prnp knockout lines

| Line | Allele ID | Use |
|---|---|---|
| Zurich I | Prnp-tm1Cwe, MGI:1888773 | Null; prion resistant; healthy. Genetic validation of PrP lowering |
| Zurich II | Prnp-tm2.1Cwe, MGI:2682338 | Null |
| Nagasaki | Prnp-tm1Miy, MGI:1934272 | Null |
| Edinburgh | Prnp-tm2Edin, MGI:2387688 | Null |

Prnp-null mice are healthy and completely resistant to prion infection, the genetic basis for PrP-lowering therapy: ablation or suppression of Prnp *"confers complete resistance to prion infection in animal models, providing a strong genetic rationale for PrP-lowering interventions"* ([PMID: 42259419](https://pubmed.ncbi.nlm.nih.gov/42259419/)).

### Cell models

Hamster PrP with 5, 7, 9 or 11 octapeptide repeats expressed in mouse fibroblasts and neuroblastoma cells established the repeat-number threshold (PMID 9565627). Mouse PrP with six extra repeats in CHO cells established post-translational acquisition of PrPSc properties (PMID 8643624). HEK293 cells expressing PrP-PG14 and cytosolic PrP established the Hsp70 and p62/SQSTM1 clearance routes (PMIDs 23216755, 24240628).

### What does not exist

<i class="fa-circle-xmark"></i> Verified absent, after systematic search of MGI, the Alliance of Genome Resources and the primary literature:

- No **OPRI knock-in mouse** (all mouse OPRI models are transgenic overexpressors).
- No **human-PRNP OPRI transgenic mouse** in MGI.
- No OPRI **Drosophila**, **C. elegans**, **zebrafish** or **rat** model.
- No OPRI **iPSC line**, **organoid** or **Cellosaurus-registered cell line** derived from an OPRI patient.
- No published **bioassay of 8-OPRI brain material** in any animal.
- No **biophysical characterisation of a 13-repeat construct**, which is why the copper coordination step is an extrapolation from 9 total repeats.

**Model databases.** MGI (mouse), Alliance of Genome Resources, IMSR and MMRRC for strain availability, Cellosaurus for cell lines, OMIA for natural animal disease.

---

## Mechanistic model and interpretation

The findings assemble into a two-part model: a **threshold** that determines whether an allele causes disease, and a **gradient** that determines when.

### The threshold

Below roughly seven total repeats, octarepeat length variation is tolerated. gnomAD carries 1-OPRD at 1.35% allele frequency with a Benign/Likely benign ClinVar classification from multiple concordant submitters, and animals sample the contraction direction freely down to three repeats with no disease and sometimes reduced prion susceptibility. Above seven total repeats, three independent observations converge:

1. **Biophysics.** *"We find that there is little change in affinity or coordination mode populations for octarepeat domains with up to seven segments (three inserts). However, domains with eight or nine total repeats (four or five inserts) become energetically arrested in the multi-histidine coordination mode, as dictated by higher copper"* uptake capacity and affinity ([PMID: 19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/)).
2. **Cell biology.** *"In mouse neuroblastoma cells, hamster PrP-sen with 5, 9, and 11 octapeptide repeats were expressed normally on the cell surface, but only PrP-sen molecules with 9 or 11 copies of the repeat motif had abnormal properties of aggregation and increased protease resistance."* Across cell types, more than 7 repeats was the boundary ([PMID: 9565627](https://pubmed.ncbi.nlm.nih.gov/9565627/)).
3. **Clinical epidemiology.** *"With up to four extra octarepeats, the average onset age is above 60 years, whereas five to nine extra octarepeats results in an average onset age between 30 and 40 years, a difference of almost three decades."* ([PMID: 19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/)).

A biophysical transition and an epidemiological transition occur at the same repeat count. <i class="fa-triangle-exclamation"></i> This is correlative: no experiment has manipulated coordination mode independently of repeat number. It is the strongest available explanation for why 1- to 4-OPRI alleles behave as late-onset, incompletely penetrant risk factors while 5-OPRI and larger behave as early-onset Mendelian disease.

### The gradient

Above the threshold, each added repeat advances onset by a fixed increment of about six years. The regression gives -6.32 years per repeat (95% CI -6.96 to -5.69, r² = 0.995, p = 0.0026), pairwise slopes computed without the fit span -5.60 to -7.60, and the direction replicates independently in 219 pooled patients not used to build the fit (55 patients at p < 0.001, PMID 15258222; 164 patients at P < 0.001, PMID 37689591). The extrapolated intercept of 78.0 years at zero extra repeats sits close to the age at which sporadic prion disease incidence peaks, consistent with the series describing a continuum of accelerated risk rather than a separate mechanism at each repeat count.

HDL1, at 8 extra repeats, sits at the short-onset end. A family carrying 5-OPRI expects onset roughly 19 years later than a family carrying 8-OPRI, which matches the observed 44.8 against 28 years.

### The population-genetic signature

PRNP is not a haploinsufficiency gene (pLI 0.000196, LOEUF 1.086), and the octarepeat tract shows a 115-fold frequency asymmetry between deletions and insertions, with the HDL1-sized allele absent from 807,162 individuals. The same asymmetry holds across species. That is the population signature of a **toxic gain of function with a length threshold**: losing repeats costs nothing, gaining them past a boundary causes a fatal dominant disease that selection removes.

### Where the disease is caused

Synaptic failure, not neuronal death, sets the timing. The Bax-null experiment is the decisive one: the neurons are rescued and the illness is unchanged in both onset and duration. The alpha-2-delta-1 trapping that precedes neurodegeneration is therefore the mechanistically load-bearing step and the obvious therapeutic target besides PrP itself.

### Summary table of findings

| # | Finding | Effect size / evidence |
|---|---|---|
| 1 | HDL1 is a PRNP 8-OPRI prion disease | 192 nt insertion, 8 extra repeats, heterozygous, 20p12 linkage (PMID 11593450) |
| 2 | Codon 129 and sex modify onset | Up to 50% of onset variance (PMID 24275071) |
| 3 | Repeat number sets misfolding propensity in cells | Threshold above 7 total repeats (PMID 9565627) |
| 4 | Early-adult onset, protracted course | Mean 28 y, range 21-34; 5-15 y duration (PMIDs 10581230, 31107536, 40461170) |
| 5 | No disease-modifying treatment; PrP lowering leads | <25% suppression suffices in mice (PMID 32776089) |
| 6 | Synaptic failure precedes neuronal death | Bax deletion rescues neurons, not symptoms (PMIDs 22542184, 15618403) |
| 7 | Imaging is atrophy-dominant, lacks sCJD signatures | No DWI ribboning, no periodic sharp waves (PMIDs 40461170, 21911696) |
| 8 | Chorea is the only very frequent HPO term | 1 term very frequent, 10 frequent, 33 occasional; onset 11/11 young adult |
| 9 | ClinVar folds the allele into a 6-13 repeat range | VCV000013394; 108 HDL1-labelled records are mostly incidental |
| 10 | PRNP penetrance is variant-specific | Lifetime risk <0.1% to ~100% (PMID 26791950); 18 vs 27.4 expected deaths prospectively (PMID 42662715) |
| 11 | 115-fold deletion/insertion asymmetry in gnomAD | Deletions 1.474%, insertions 1.28e-04, 8-OPRI zero of 807,162 |
| 12 | No natural animal counterpart | All natural variation is deletion; OMIA:000944 covers 57 species as susceptibility only |
| 13 | Copper coordination switch at 8 total repeats | Matches the three-decade onset drop (PMID 19381258) |
| 14 | 1.4% yield of PRNP sizing in HD phenocopies | 1/73 Swedish cohort (PMID 37379724); C9orf72 pooled 2% (PMID 32775019) |
| 15 | -6.32 years of onset per extra repeat | 95% CI -6.96 to -5.69, r² = 0.995, p = 0.0026 |

{{figure:plot_2.png|caption=PRNP octarepeat tract architecture and the position of insertion alleles of increasing size, with the HDL1 eight-repeat insertion marked against the pathogenic range.}}

---

## Supported and refuted hypotheses

### Supported

<i class="fa-circle-check"></i> **HDL1 is caused by PRNP, not by HTT or JPH3.** Direct genetic evidence (PMID 11593450) with the HDL nomenclature confirmed independently (PMID 17805246).

<i class="fa-circle-check"></i> **The mechanism is a toxic gain of function, not haploinsufficiency.** pLI 0.000196, LOEUF 1.086, benign 1-OPRD at 1.35% frequency, healthy prion-resistant Prnp-null mice, and loss-of-function PRNP alleles in healthy older humans (PMID 26791950).

<i class="fa-circle-check"></i> **There is a repeat-length threshold near seven total repeats.** Converging biophysical (PMID 19381258), cell-biological (PMID 9565627) and clinical (PMID 19381258) evidence.

<i class="fa-circle-check"></i> **Onset age falls linearly with repeat number above the threshold.** Slope -6.32 y/repeat, replicated in direction in 219 independent pooled patients.

<i class="fa-circle-check"></i> **Synaptic dysfunction, not apoptosis, determines clinical timing.** Bax-null rescue leaves onset and duration unchanged (PMID 15618403).

<i class="fa-circle-check"></i> **Codon 129 acts in cis, not through homozygosity.** P = 0.025 for cis valine on onset, homozygosity not significant at P = 0.076 (PMID 37689591).

### Refuted

<i class="fa-circle-xmark"></i> **The HDL1 aggregate is infectious.** Tg(PG14) brain homogenate fails to transmit on intracerebral inoculation, and PG14-spon cannot seed misfolding in PMCA despite behaving like PrPSc in every biochemical assay tested (PMIDs 12805461, 18034781).

<i class="fa-circle-xmark"></i> **PrPSc protease resistance is required for OPRI neurotoxicity.** A 144 bp insertion case had deposits composed almost entirely of protease-sensitive PrPSc with no detectable protease-resistant species (PMID 23515139).

<i class="fa-circle-xmark"></i> **Codon 129 homozygosity drives OPRI severity as it does in sporadic CJD.** Not significant for onset (P = 0.076) or duration (P = 0.409) in 164 patients (PMID 37689591).

<i class="fa-circle-xmark"></i> **A natural animal model of octarepeat expansion exists.** Exhaustive OMIA and literature search: all natural variation is in the deletion direction, all expansions are engineered.

<i class="fa-circle-xmark"></i> **PrP has intrinsic superoxide dismutase activity.** Early reports were not sustained; copper-related mechanisms here should not be framed as loss of an antioxidant enzyme.

{{figure:plot_4.png|caption=Curated HDL1 phenotype frequency profile from HPO and Orphanet annotations, grouped by frequency band.}}

{{figure:plot_5.png|caption=The Tg(PG14) mouse causal chain, from octapeptide insertion through alpha-2-delta-1 mistrafficking and defective glutamate exocytosis to clinical illness, with the Bax-dependent apoptosis branch shown as dispensable for symptom timing.}}

---

## Evidence base

| PMID | Contribution | Evidence type | Relationship to findings |
|---|---|---|---|
| [11593450](https://pubmed.ncbi.nlm.nih.gov/11593450/) | 192 nt insertion identified in the 20p-linked HD phenocopy pedigree | Human clinical, genetic | Establishes the causal gene and variant; the founding paper for HDL1 |
| [10581230](https://pubmed.ncbi.nlm.nih.gov/10581230/) | French kindred: mean onset 28 y, range 21-34, psychiatric presentation, cis 129M, cerebellar plaques | Human clinical, neuropathological | Source of the OMIM mean onset and the HP:0011462 11/11 annotation |
| [31107536](https://pubmed.ncbi.nlm.nih.gov/31107536/) | Danish 8-OPRI family: onset early thirties, duration 5-11 y | Human clinical | Independent confirmation of the onset and duration window |
| [40461170](https://pubmed.ncbi.nlm.nih.gov/40461170/) | Chinese 8-OPRI family plus five-family review: onset 18-54 y, duration 3 mo to >20 y, imaging and EEG | Human clinical, imaging | Supplies the full published range and the atrophy-dominant imaging profile |
| [24275071](https://pubmed.ncbi.nlm.nih.gov/24275071/) | Codon 129 and sex explain up to 50% of onset variance; Swedish mean survival 15.1 y | Human clinical, genetic | Quantifies expressivity modifiers in 8-OPRI specifically |
| [37689591](https://pubmed.ncbi.nlm.nih.gov/37689591/) | 164 pooled OPRI patients: repeat number and cis codon 129 on onset and duration | Human clinical, pooled | Independent replication of the repeat-length gradient; refutes the homozygosity model |
| [15258222](https://pubmed.ncbi.nlm.nih.gov/15258222/) | 55 pooled OPRI patients: repeat number vs onset and duration, both p < 0.001 | Human clinical, pooled | Second independent replication of the gradient |
| [42185544](https://pubmed.ncbi.nlm.nih.gov/42185544/) | 5-OPRI systematic review: onset 26-63 y, mean 44.8 ± 9.9, n = 25 from 14 families | Human clinical | The central anchor point of the dose-response fit |
| [19381258](https://pubmed.ncbi.nlm.nih.gov/19381258/) | Copper coordination arrested at 8-9 total repeats; onset drops three decades at the same point | In vitro biophysical plus clinical | Supplies the physical basis of the threshold and the long-onset anchor point |
| [9565627](https://pubmed.ncbi.nlm.nih.gov/9565627/) | Hamster PrP with 5/7/9/11 repeats in fibroblasts and neuroblastoma; threshold above 7 | In vitro, cell culture | Independent cellular confirmation of the threshold |
| [8643624](https://pubmed.ncbi.nlm.nih.gov/8643624/) | Mouse PrP with six extra repeats in CHO cells acquires PrPSc properties post-translationally | In vitro, cell culture | Shows gain of function without infection |
| [23515139](https://pubmed.ncbi.nlm.nih.gov/23515139/) | 144 bp insertion case with protease-sensitive PrPSc only | Human neuropathology, biochemical | The diagnostic caveat for Western blot |
| [22542184](https://pubmed.ncbi.nlm.nih.gov/22542184/) | Tg(PG14): alpha-2-delta-1 mistrafficking, defective glutamate exocytosis before neurodegeneration | Model organism, mouse | The load-bearing mechanistic step |
| [15618403](https://pubmed.ncbi.nlm.nih.gov/15618403/) | Bax deletion rescues granule neurons; onset and duration unchanged | Model organism, mouse | Places apoptosis downstream and dispensable |
| [12805461](https://pubmed.ncbi.nlm.nih.gov/12805461/) | Tg(PG14) homogenate fails to transmit on intracerebral inoculation | Model organism, mouse | Separates neurotoxicity from infectivity |
| [18034781](https://pubmed.ncbi.nlm.nih.gov/18034781/) | PG14-spon matches PrPSc in three biochemical assays and cannot seed in PMCA | In vitro plus model organism | Refines the toxicity/infectivity distinction |
| [17510630](https://pubmed.ncbi.nlm.nih.gov/17510630/) | PG14 PrP less efficient than wild type at rescuing Tg(PrP-delta-32-134) | Model organism, mouse | The loss-of-function branch |
| [19700753](https://pubmed.ncbi.nlm.nih.gov/19700753/) | Mutant PrP on dendritic and unmyelinated axonal plasma membrane, not intracellular organelles | Model organism, electron microscopy | Challenges the ER-retention step as written |
| [18514536](https://pubmed.ncbi.nlm.nih.gov/18514536/) | GFP-tagged PG14 forms intra-axonal aggregates in brain and peripheral nerve | Model organism, mouse | Supports the axonal branch |
| [16572473](https://pubmed.ncbi.nlm.nih.gov/16572473/) | Preclinical calcineurin decrease in Tg(PG14) cerebellum | Model organism, proteomics | The only profiling study in an OPRI system |
| [26791950](https://pubmed.ncbi.nlm.nih.gov/26791950/) | PRNP penetrance from 16,025 cases and 60,706 controls; LoF alleles in healthy elders | Human, population genetic | Variant-specific penetrance; safety rationale for PrP lowering |
| [42662715](https://pubmed.ncbi.nlm.nih.gov/42662715/) | E200K prospective: 18 observed vs 27.4 expected deaths over 936 person-years | Human clinical, prospective | Shows retrospective penetrance is inflated |
| [32776089](https://pubmed.ncbi.nlm.nih.gov/32776089/) | <25% PrP suppression extends survival; single post-onset dose reverses injury markers | Model organism, mouse | Efficacy and dose for PrP lowering |
| [31361599](https://pubmed.ncbi.nlm.nih.gov/31361599/) | Prophylactic ASO extends survival 61-98%; single near-onset dose 55%; control ASO ineffective | Model organism, mouse | Effect size and mechanism specificity |
| [37334903](https://pubmed.ncbi.nlm.nih.gov/37334903/) | Preventing phenoconversion in mutation carriers by lowering PrP is the leading goal | Review | Names the target population HDL1 carriers belong to |
| [39605733](https://pubmed.ncbi.nlm.nih.gov/39605733/) | PrP half-life 5-6 days in brain; CSF PrP mirrors brain PrP | Model organism, mass spectrometry | Sets the time-to-effect for PrP lowering |
| [37188501](https://pubmed.ncbi.nlm.nih.gov/37188501/) | Single-nucleus map of ASO activity across CNS cell types | Model organism, single-cell | Supports CSF biomarker interpretation |
| [31861275](https://pubmed.ncbi.nlm.nih.gov/31861275/) | ASO-PrP binding is sequence-independent and aggregation-driven; CSF PrP measurement unaffected | In vitro | Validates CSF PrP as a pharmacodynamic biomarker |
| [37379724](https://pubmed.ncbi.nlm.nih.gov/37379724/) | 1/73 HD phenocopies carried a 5-OPRI | Human clinical, cohort | The diagnostic yield figure |
| [32775019](https://pubmed.ncbi.nlm.nih.gov/32775019/) | C9orf72 pooled frequency 2% in 812 HD phenocopies | Human clinical, meta-analysis | The comparator yield |
| [16923955](https://pubmed.ncbi.nlm.nih.gov/16923955/) | 86 affected individuals in a 6-OPRI kindred; codon 129 explains 41% of onset variance, no effect on duration | Human clinical | Separates the determinants of onset and progression |
| [21849340](https://pubmed.ncbi.nlm.nih.gov/21849340/) | Cortical thinning in 6-OPRI maps to the neuropsychological profile | Human imaging | Regional atrophy pattern |
| [22612156](https://pubmed.ncbi.nlm.nih.gov/22612156/) | Presymptomatic MRS: choline/creatine and myoinositol/creatine both P = .003 | Human imaging | The only presymptomatic biomarker signal, n = 4 |
| [21911696](https://pubmed.ncbi.nlm.nih.gov/21911696/) | 12-OPRI kindred: spike and wave, no periodic sharp-wave complexes | Human clinical, EEG | Absence of the sCJD EEG signature |
| [18729123](https://pubmed.ncbi.nlm.nih.gov/18729123/) | Heritability of onset/death composite 0.55 (95% CI 0.35-0.75) in three UK IPD kindreds | Human, quantitative genetic | Implies unlinked modifier genes |
| [35754056](https://pubmed.ncbi.nlm.nih.gov/35754056/) | 225 UK IPD patients, 116 kindreds, ~1,091 carriers, lifetime risk ~1 in 60,000 | Human, epidemiological | The best available denominator |
| [17805246](https://pubmed.ncbi.nlm.nih.gov/17805246/) | HDL1 = PRNP, HDL2 = JPH3, HDL4/SCA17 = TBP | Review | Confirms the gene assignment of the HDL nomenclature |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The clinical evidence base is five families.** Every onset, duration and phenotype frequency figure for HDL1 derives from fewer than 50 patients, mostly from single-kindred case reports. Published means carry wide and mostly unreported uncertainty.

<i class="fa-triangle-exclamation"></i> **The dose-response fit uses four summary points.** Each point is a published mean rather than individual-level data; the 3-extra-repeat point is a bin lower bound, not a measured mean; no verified mean onset exists for 2, 4, 6, 7 or 9 to 12 extra repeats; and the model ignores cis codon 129, which independently shifts onset (P = 0.025). The r² of 0.995 should not be over-read with four points. The magnitude is credible to within a year or two per repeat because the pairwise slopes agree and the direction replicates in 219 independent patients.

<i class="fa-triangle-exclamation"></i> **The copper coordination step is an extrapolation.** The biophysical work stops at 9 total repeats. HDL1 carries 13. No construct of that length has been characterised, and the coordination-mode transition has not been independently replicated by a second laboratory.

<i class="fa-triangle-exclamation"></i> **The mechanism rests on a mouse carrying a different allele in a different brain region.** Tg(PG14) has nine extra mouse repeats against HDL1's eight extra human repeats, is an overexpressor, and is cerebellar and ataxic where HDL1 is striatal and choreic.

<i class="fa-triangle-exclamation"></i> **The ER-retention step conflicts with the in vivo localisation data.** The alpha-2-delta-1 mechanism requires intracellular interaction; the electron microscopy shows mutant PrP mainly on dendritic and axonal plasma membrane with little organelle labelling.

Things that could not be established at all:

| Gap | Status |
|---|---|
| Prevalence of HDL1 | <i class="fa-circle-xmark"></i> No figure exists; Orphanet publishes none |
| Penetrance specific to 8-OPRI | <i class="fa-circle-xmark"></i> No prospective estimate |
| Quality of life data | <i class="fa-circle-xmark"></i> No instrument applied to any OPRI cohort |
| Omics of any kind from an HDL1 patient | <i class="fa-circle-xmark"></i> No transcriptomic, proteomic, metabolomic, lipidomic or single-cell data |
| Epigenetic data on PRNP in OPRI carriers | <i class="fa-circle-xmark"></i> None |
| RT-QuIC performance in the OPRI subgroup | <i class="fa-circle-xmark"></i> Not measured; modified QuIC assays were built partly because rare inherited forms resist amplification |
| Bioassay of 8-OPRI brain material | <i class="fa-circle-xmark"></i> Never performed in any animal |
| Repeat instability on transmission | <i class="fa-circle-xmark"></i> No study of the 8-OPRI allele |
| OPRI knock-in mouse, iPSC or organoid | <i class="fa-circle-xmark"></i> None exists |
| Environmental or lifestyle modifiers | <i class="fa-circle-xmark"></i> Never studied |
| NCIT terms for specific drugs used symptomatically | <i class="fa-circle-xmark"></i> Not looked up; left unassigned rather than guessed |

Ontology concepts left without a term because lookup returned nothing: spongiform encephalopathy, executive dysfunction, preimplantation genetic diagnosis, prenatal diagnosis, speech therapy, anchored component of plasma membrane, protein aggregate.

<i class="fa-triangle-exclamation"></i> One figure caveat: in `plot_8.png`, the trial enrolment annotations render a single repeated value because of a loop-variable error. The correct enrolment figures are given in the section 12 tables (160, 69, 29, 85, 246, 45, 60).

---

## Proposed follow-up experiments and actions

<i class="fa-flask"></i> **1. Characterise a 13-repeat construct biophysically.** Measure copper binding capacity, affinity and coordination-mode populations for the actual HDL1 repeat length against 9-repeat and wild-type controls by CD and EPR titration, the methods used in PMID 19381258. This converts the central mechanistic step from extrapolation to measurement and tests whether the arrest at 8-9 repeats saturates or deepens.

<i class="fa-dna"></i> **2. Build an OPRI knock-in mouse at physiological expression.** Every current OPRI mouse is a transgenic overexpressor. A knock-in at the endogenous Prnp locus with eight extra repeats would test whether alpha-2-delta-1 trapping and Bax-dependent apoptosis are dose artefacts, and would establish the true latency of the lesion.

<i class="fa-microscope"></i> **3. Resolve the localisation conflict directly.** Use pulse-chase plus proximity labelling in a neuronal system expressing OPRI PrP to determine where and when mutant PrP meets alpha-2-delta-1. The ER-retention and plasma-membrane findings are reconcilable if the interaction is biosynthetic and the steady-state pool is surface-resident, and that has not been shown.

<i class="fa-vial"></i> **4. Measure RT-QuIC sensitivity in OPRI samples specifically.** Run banked CSF, tear fluid and hair root material from genetically confirmed OPRI patients against the full-length human E200K substrate (PMID 41572403) and the modified ES-QuIC protocol (PMID 42807189). If OPRI seeds resist amplification, as the protease-sensitive PrPSc finding predicts, clinicians need to know before they interpret a negative result.

<i class="fa-chart-line"></i> **5. Pool individual-level onset data across all published OPRI cases.** The six-years-per-repeat slope rests on four published means. An individual-participant-data meta-analysis across 2- to 12-OPRI, modelling repeat number, cis codon 129 and sex jointly, would give a counselling-grade prediction interval with proper uncertainty, and would test whether the relationship is linear or saturates at the top of the range.

<i class="fa-magnifying-glass"></i> **6. Add PRNP octarepeat sizing to HD phenocopy panels as standard.** The yield is 1.4% in the one cohort that tested for it, comparable to C9orf72 at 2%, and the test is an inexpensive PCR fragment-length assay. Three published phenocopy cohorts omitted it. Published OPRI frequencies are floor estimates until this changes.

<i class="fa-pills"></i> **7. Test an alpha-2-delta-1 ligand in Tg(PG14).** Gabapentin and pregabalin bind alpha-2-delta-1. Whether occupying that site alters mutant PrP binding or restores channel surface delivery is a cheap, fast experiment with an approved-drug readout, and it targets the step that sets clinical timing.

<i class="fa-arrow-right"></i> **8. Enrol HDL1 carriers in the existing observational cohorts.** OBSERVE (NCT05124392), PROSPECT (NCT07732608) and the Tel-Aviv preclinical cohort (NCT05746715) are the only routes by which an HDL1 carrier generates longitudinal biomarker data today, and they are the pipeline into the ION717, siRNA and ALN-6457 programmes. With five families worldwide, HDL1 will never support a dedicated trial; it will be treated, if at all, inside a genetic prion disease trial.


## Artifacts

- [OpenScientist final report](Huntington_Disease-like_1-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Huntington_Disease-like_1-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist final report v1 iter5](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_final_report_v1_iter5.md)
- [OpenScientist plot 1](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 2](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Huntington_Disease-like_1-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 68 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 68 |
| On topic | 39 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 79 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 20 |
| Not in the configured ontologies | 12 |
| Terms whose name was checked | 45 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0016527` (1 mention) - the report calls it "occipital lobe"; UBERON calls it **white matter of cerebral lobe**
- `NCIT:C16478` (1 mention) - the report calls it "Genetic Counseling"; NCIT calls it **Culture**
- `NCIT:C15328` (1 mention) - the report calls it "Rehabilitation Therapy"; NCIT calls it **Splenectomy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0055070` (1 mention) - the report calls it "cellular copper ion homeostasis"; GO calls it **copper ion homeostasis**
- `NCIT:C15632` (1 mention) - the report calls it "Drug Therapy"; NCIT calls it **Chemotherapy**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:157941` (3 mentions), reported as "Orphanet"
- `DOID:0090103` (1 mention), reported as "DOID"
- `OMIM:603218` (1 mention)
- `MGI:2447086` (2 mentions)
- `MGI:5775412` (1 mention)
- `MGI:5775417` (1 mention)
- `MGI:97769` (1 mention)
- `OMIA:000944` (3 mentions)
- `MGI:1888773` (1 mention)
- `MGI:2682338` (1 mention)
- `MGI:1934272` (1 mention)
- `MGI:2387688` (1 mention)

### Terms the ontology service could not be reached for

19 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `NCIT:C84826` (1 mention)
- `NCIT:C26948` (1 mention)
- `HP:0000726` (1 mention)
- `HP:0001260` (2 mentions)
- `HP:0001288` (2 mentions)
- `HP:0002134` (1 mention)
- `HP:0002067` (1 mention)
- `GO:0030163` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0010011` (1 mention)
- `UBERON:0016525` (1 mention)
- `UBERON:0002421` (1 mention)
- `GO:0030425` (1 mention)
- `GO:0030424` (1 mention)
- `GO:0005764` (1 mention)
- `NCIT:C15220` (1 mention)
- `NCIT:C15682` (1 mention)
- `NCBITaxon:9874` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

14 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0005071` (1 mention)
- `HP:0000746` (2 mentions)
- `HP:0002120` (1 mention)
- `GO:0006457` (1 mention)
- `GO:0055070` (1 mention)
- `CL:0000540` (2 mentions)
- `CL:0000120` (2 mentions)
- `UBERON:0016527` (1 mention)
- `UBERON:0002286` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0005829` (1 mention)
- `NCBITaxon:9925` (1 mention)
- `NCBITaxon:9870` (1 mention)
- `NCBITaxon:9860` (1 mention)