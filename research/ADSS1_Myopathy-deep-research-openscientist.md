---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T00:25:16.357431'
end_time: '2026-12-05T00:25:17.466844'
duration_seconds: 1.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ADSS1 Myopathy
  mondo_id: MONDO:0014877
  category: Mendelian
  causal_genes: ADSS1
  omim_id: OMIM:617030
  synonyms: myopathy, distal, 5; MPD5; myopathy, distal, type 5; ADSSL1 distal myopathy;
    ADSSL1-related distal myopathy; MPD5; adenylosuccinate synthetase-like 1-related
    distal myopathy; distal myopathy caused by mutation in ADSSL1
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
provider_job_id: 8f3855c9-0330-4900-ac12-32412d886ce2
provider_job_url: https://www.openscientist.io/job/8f3855c9-0330-4900-ac12-32412d886ce2
run_metadata:
  job_id: 8f3855c9-0330-4900-ac12-32412d886ce2
citation_count: 26
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 26
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 77
  not_found: 1
  obsolete: 0
  unverifiable: 14
  confabulation_rate: 0.013
  labels_checked: 28
  labels_matching: 12
  labels_mismatched: 15
  mislabelled_terms:
  - term_id: HP:0002600
    reported_labels:
    - clinical sign
    ontology_label: Hyporeflexia of lower limbs
  - term_id: HP:0008180
    reported_labels:
    - laboratory
    ontology_label: Mildly elevated creatine kinase
  - term_id: HP:0003555
    reported_labels:
    - histology
    ontology_label: Muscle fiber splitting
  - term_id: HP:0003805
    reported_labels:
    - histology
    ontology_label: Rimmed vacuoles
  - term_id: HP:0001639
    reported_labels:
    - clinical sign
    ontology_label: Hypertrophic cardiomyopathy
  - term_id: HP:0002015
    reported_labels:
    - symptom
    ontology_label: Dysphagia
  - term_id: HP:0003798
    reported_labels:
    - histology
    ontology_label: Nemaline bodies
  - term_id: HP:0003701
    reported_labels:
    - clinical sign
    ontology_label: Proximal muscle weakness
  - term_id: HP:0000508
    reported_labels:
    - physical
    ontology_label: Ptosis
  - term_id: HP:0003394
    reported_labels:
    - symptom
    ontology_label: Muscle spasm
  - term_id: HP:0002460
    reported_labels:
    - clinical sign
    ontology_label: Distal muscle weakness
  - term_id: HP:0003546
    reported_labels:
    - symptom
    ontology_label: Exercise intolerance
  - term_id: HP:0001288
    reported_labels:
    - clinical sign
    ontology_label: Gait disturbance
  - term_id: HP:0001260
    reported_labels:
    - clinical sign
    ontology_label: Dysarthria
  - term_id: HP:0003557
    reported_labels:
    - histology
    ontology_label: Increased variability in muscle fiber diameter
  labels_variant: 1
  unresolved_terms:
  - HP:0009048
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - RHEA
  - MGI
  - RGD
  - SGD
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
artifacts:
- filename: final_report.html
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_2.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ADSS1 Myopathy
- **MONDO ID:** MONDO:0014877 (if available)
- **Causal gene(s):** ADSS1
- **OMIM:** OMIM:617030
- **Synonyms:** myopathy, distal, 5; MPD5; myopathy, distal, type 5; ADSSL1 distal myopathy; ADSSL1-related distal myopathy; MPD5; adenylosuccinate synthetase-like 1-related distal myopathy; distal myopathy caused by mutation in ADSSL1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ADSS1 Myopathy** covering all of the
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

# ADSS1 myopathy (MONDO:0014877, OMIM:617030): disease knowledge base report

## Summary

ADSS1 myopathy is an ultra-rare autosomal recessive muscle disease caused by biallelic loss-of-function variants in **ADSS1** (HGNC:20093, NCBIGene:122622, ENSG00000185100, UniProt Q8N142), the striated-muscle isozyme of adenylosuccinate synthase (EC 6.3.4.4). The gene was formerly symbolised ADSSL1, which is why most of the literature and the MONDO and Orphanet labels still use that name. Loss of the enzyme breaks the return arm of the purine nucleotide cycle: AMP is deaminated to IMP by AMPD1, but IMP cannot be converted back to AMP, so contracting muscle cannot resynthesise its adenine nucleotide pool.

The disease is confined to skeletal muscle and heart for a reason this investigation quantified. The ubiquitous paralogue ADSS2 covers every other tissue, and its expression reaches its body-wide minimum in exactly the two tissues the disease damages. In GTEx v8 the ADSS1:ADSS2 expression ratio is 45.9 in skeletal muscle and 17.0 in heart left ventricle against a median of 0.27 across the other 51 tissues (Wilcoxon signed-rank p = 2.7e-5). A systemic enzyme defect therefore produces a two-organ disease, and the size of the ratio tracks the clinical severity gradient: skeletal muscle is affected in every patient, heart in about a quarter, and no other organ is primarily involved.

Patients present at a median of 8 years with slow running, develop distal then quadriceps weakness over decades, have facial weakness in 80% and oropharyngeal dysfunction in 57%, and die of respiratory muscle weakness. Creatine kinase is near normal (median 214 IU/L) and the muscle biopsy is non-specific, so the diagnosis rests on a distinctive imaging pattern (tongue and distal limb fatty replacement, bright tongue sign) and on sequencing. Two East Asian founder alleles, c.781G>A p.Asp261Asn and c.919del p.Ile307SerfsTer25, carry 92% of the allele burden in Korean and Japanese patients, and their population frequencies predict 18 to 189 times more biallelic individuals than are diagnosed. No treatment is approved; one Phase 1b trial of adenylosuccinic acid is open (NCT07412821, planned n = 2).

This report is assembled from aggregated disease-level resources (OMIM, Orphanet, MONDO, gnomAD v4, GTEx v8, ClinVar, UniProt, AlphaFold, Alliance of Genome Resources, KEGG, Reactome, ClinicalTrials.gov) and from published individual-patient series. No electronic health record data and no primary experimental data were available; all computation was performed on public database content.

{{figure:plot_11.png|caption=Mechanism summary for ADSS1 myopathy. (A) The ADSS1:ADSS2 expression ratio exceeds 1 in only 6 of 54 GTEx tissues, with skeletal muscle at 45.9 and heart left ventricle at 17.0. (B) The 30 annotated catalytic and substrate-site positions are more conserved across 11 orthologs than the other 427 positions (0.882 vs 0.670, Mann-Whitney p = 2.63e-8). (C) The 10-step causal chain from biallelic loss of function to distal, facial and respiratory weakness, with three branches at step 8.}}

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1. Two East Asian founder alleles dominate the disease and predict far more patients than are diagnosed

gnomAD v4 (GraphQL API, GRCh38) shows that ADSS1 NM_152328.5:c.919del (14-104741972-CA-C, p.Ile307SerfsTer25) has an exome allele count of 278 in 1,460,870 with 2 homozygotes, and that this is ancestry restricted: East Asian exome AF 275/39,700 = 6.93e-3 and genome AF 13/5,184 = 2.51e-3, against AF 0.000 in Ashkenazi Jewish, Finnish, Middle Eastern, African and non-Finnish European subsets. The second recurrent allele c.781G>A (14-104741231-G-A, p.Asp261Asn) is likewise East Asian restricted.

The same two alleles dominate the patient population. In 63 Japanese patients, *"Among the 7 distinct variants identified, c.781G>A and c.919delA accounted for 53.2% and 40.5% of alleles, respectively, suggesting the presence of common founders"* ([PMID: 32646962](https://pubmed.ncbi.nlm.nih.gov/32646962/)). The 30-patient Korean cohort independently replicates this: *"Genetic analysis revealed five pathogenic ADSS1 variants, with c.781G > A (51.7% of alleles) and c.919del (40.0% of alleles) being the most prevalent"* ([PMID: 41973717](https://pubmed.ncbi.nlm.nih.gov/41973717/)). The two alleles therefore carry 91.7 to 93.7% of the disease allele burden in the two largest cohorts.

{{figure:plot_1.png|caption=Ancestry distribution of ADSS1 disease alleles in gnomAD v4 and the Hardy-Weinberg projection of biallelic genotype frequency. The two recurrent alleles are East Asian restricted, while c.967C>T p.Gln323Ter is 44-fold enriched in Ashkenazi Jewish individuals.}}

<i class="fa-solid fa-triangle-exclamation"></i> The two gnomAD queries run in this investigation returned different per-allele East Asian frequencies for the two founder variants (c.781G>A 1.12e-4 against 2.81e-3; c.919del 6.42e-3 against 4.5e-4), depending on whether the exome, genome or joint call set was read. The prevalence projection in Finding 10 uses the conservative combined value q = 0.00326. The higher-frequency variant gives q = 6.53e-3 and q² = 4.26e-5, one biallelic individual in 23,462, which would make the ascertainment gap roughly four times larger again. The conservative bound is reported as the headline.

### <i class="fa-solid fa-dna"></i> Finding 2. A third founder allele is enriched in Ashkenazi Jewish individuals and has no reported patient

ADSS1 c.967C>T (14-104743085-C-T, p.Gln323Ter, stop_gained) has total exome AC 58 / AN 1,460,744 and genome AC 4 / AN 152,194, with 0 homozygotes. Ashkenazi Jewish exome AF is 26/26,132 = 9.95e-4 and genome 3/3,466 = 8.66e-4, giving a combined ASJ AF of 9.80e-4 and a carrier frequency of about 1 in 510. Non-Finnish European AF is 2.25e-5, Admixed American 2.24e-5, and East Asian and South Asian are 0. The ASJ:NFE enrichment ratio is 44-fold. ClinVar classifies c.967C>T as Pathogenic/Likely pathogenic with multiple submitters and assertion criteria.

Published ADSS1 cohorts are Korean, Japanese, Indian, Turkish and Australian. No Ashkenazi Jewish cohort has been reported, so c.967C>T carriers are a predicted rather than an observed patient population. A carrier rate of 1 in 510 is in the range at which alleles are routinely placed on Ashkenazi carrier screening panels.

### <i class="fa-solid fa-dna"></i> Finding 3. ADSS1 is LoF-unconstrained while its paralogue ADSS2 is constrained, matching recessive inheritance and muscle-restricted expression

gnomAD v4 constraint metrics separate the two paralogues cleanly.

| Metric | ADSS1 (ENSG00000185100) | ADSS2 (ENSG00000035687) |
|---|---|---|
| pLI | 3.3e-19 | 5.3e-4 |
| Observed / expected pLoF | 57 / 59.05 | 30 / 59.97 |
| o/e LoF (LOEUF) | 0.965 (1.204) | 0.500 (0.678) |
| Missense Z | 0.126 | 3.29 |
| LoF Z | 0.226 | 3.28 |

Heterozygous ADSS1 null alleles are tolerated at population scale, the expected signature of a strictly recessive gene whose expression is restricted to striated muscle. Of 31 ADSS1-specific small pathogenic or likely pathogenic variants in ClinVar (from 596 ADSS1 records, 98 P/LP, 38 non-CNV), 22 are truncating (11 frameshift or nonsense, 11 splice) and only 2 are missense, against 246 variants of uncertain significance and 225 benign or likely benign. Loss of function is the established mechanism, confirmed enzymatically: *"Both the D304N and I350fs mutations in ADSSL1 led to decreased enzymatic activity"* ([PMID: 26506222](https://pubmed.ncbi.nlm.nih.gov/26506222/)). The muscle restriction that permits heterozygous tolerance is stated directly: *"Adenylosuccinate synthase (ADSSL1) is a muscle specific enzyme involved in the purine nucleotide cycle and responsible for the conversion of inosine monophosphate to adenosine monophosphate"* ([PMID: 32331917](https://pubmed.ncbi.nlm.nih.gov/32331917/)).

One practical consequence: with missense Z = 0.13, constraint gives no discriminating power for ADSS1 missense interpretation, so the 246 VUS depend on functional assays and on the structural and conservation criteria developed in Findings 6 and 7.

### <i class="fa-solid fa-chart-column"></i> Finding 4. The HPO annotation for OMIM:617030 captures only the 2016 index family

The HPO/Monarch annotation API returns 12 terms for OMIM:617030, every one sourced to a single four-patient report ([PMID: 26506222](https://pubmed.ncbi.nlm.nih.gov/26506222/)): HP:0008959, HP:0009053, HP:0002600, HP:0008180, HP:0030319, HP:0003198, HP:0003555, HP:0003805, HP:0003693, HP:0003677, HP:0003621, HP:0000007. The features that determine prognosis are absent. Later cohorts document them with frequencies: *"Dysphagia with masticatory dysfunction developed in 26 out of 63 patients; hypertrophic cardiomyopathy developed in 12 out of 48 patients; and restrictive ventilatory insufficiency developed in 26 out of 34 patients in later stages"* ([PMID: 32646962](https://pubmed.ncbi.nlm.nih.gov/32646962/)).

The coding problem extends beyond HPO: *"At the level of international coding systems, ADSS1 myopathy is misclassified under legacy terminology in SNOMED CT and Orphanet and is not independently represented in ICD-11"* ([PMID: 42983737](https://pubmed.ncbi.nlm.nih.gov/42983737/)).

Any phenotype-driven gene prioritisation tool (Exomiser, Phenolyzer, LIRICAL) scoring a patient with nemaline rods plus respiratory failure plus cardiomyopathy will not rank ADSS1 on the current annotation. Recommended additions with frequencies: HP:0001639 hypertrophic cardiomyopathy (~25%), HP:0002091 restrictive ventilatory defect (~76% late stage), HP:0002015 dysphagia (41-57%), HP:0003798 nemaline bodies, HP:0003701 proximal muscle weakness (~30%), HP:0000508 ptosis, HP:0012378 fatigue (~97%), HP:0003394 myalgia (~65%), HP:0002093 respiratory insufficiency, HP:0011675 arrhythmia.

### <i class="fa-solid fa-circle-check"></i> Finding 5. Paralogue backup is lowest in exactly the two tissues the disease damages

This is the central mechanistic result of the investigation. GTEx v8 median expression across 54 tissues:

| Gene | Skeletal muscle | Heart LV | Heart AA | Median (54 tissues) | Max | Tau |
|---|---|---|---|---|---|---|
| ADSS1 | 313.4 TPM | 53.9 TPM | 53.1 TPM | 7.1 TPM | 313.4 (muscle) | 0.963 |
| ADSS2 | 6.83 TPM | 3.16 TPM | 11.4 TPM | 24.9 TPM | 68.2 (testis) | 0.647 |

ADSS1 shows 44-fold enrichment in skeletal muscle over the median tissue and a 1,042-fold dynamic range. ADSS2 has only a 21.5-fold dynamic range, and its two lowest values in the entire body are heart left ventricle (3.16 TPM) and skeletal muscle (6.83 TPM). The ADSS1:ADSS2 ratio is 45.9 in skeletal muscle, 17.0 in heart left ventricle, 8.1 in heart atrial appendage, and median 0.27 across all other tissues; the ratio exceeds 1 in only 6 of 54 tissues (Wilcoxon signed-rank p = 2.7e-5).

Everywhere except striated muscle, ADSS2 supplies 3- to 150-fold more transcript than ADSS1, so biallelic ADSS1 loss is metabolically silent. Skeletal and cardiac muscle are the inverse: they switch ADSS2 down to its body-wide minimum and rely on ADSS1 at 46-fold and 17-fold excess. The gradient predicts the clinical severity hierarchy, with cardiac involvement in about a quarter of patients ([PMID: 32646962](https://pubmed.ncbi.nlm.nih.gov/32646962/)) matching the intermediate ventricular ratio. Smooth-muscle-rich tissues retain near-equal ADSS2 (tibial artery ratio 1.8, aorta 1.2) and are clinically spared, consistent with the absence of vascular phenotypes. The disease name matches the expression data: *"ADSS1 myopathy is an ultra-rare autosomal recessive neuromuscular disorder caused by biallelic pathogenic variants in ADSS1 encoding the striated muscle isozyme of adenylosuccinate synthase involved in purine metabolism"* ([PMID: 42983737](https://pubmed.ncbi.nlm.nih.gov/42983737/)).

{{figure:plot_2.png|caption=GTEx v8 expression of ADSS1 and ADSS2 across 54 tissues. ADSS1 has a Tau tissue-specificity index of 0.963 against 0.647 for ADSS2, and the ADSS1:ADSS2 ratio exceeds 1 in only 6 of 54 tissues. ADSS2 reaches its body-wide minimum in heart left ventricle and skeletal muscle.}}

This result has a direct therapeutic consequence: gene replacement only needs to restore ADSS1 in striated muscle, which supports muscle-tropic AAV capsids and muscle-specific promoters.

### <i class="fa-solid fa-microscope"></i> Finding 6. Every recurrent pathogenic allele removes or perturbs an IMP- or GTP-binding element

UniProt Q8N142 (PURA1_HUMAN, 457 aa, 50.2 kDa, homodimer, cytoplasm) annotates active sites Asp43 (proton acceptor) and His71 (proton donor), IMP-binding residues 43-46, 68-71, 163, 177, 256, 271, 335, GTP-binding elements 42-48, 70-72, 337, 363-365, 445-448, substrate site 331-337, and one Mg2+ per subunit (CHEBI:18420). The catalysed reaction is RHEA:15753, IMP + L-aspartate + GTP to N6-(1,2-dicarboxyethyl)-AMP + GDP + phosphate + 2 H+.

Distances measured on the AlphaFold model AF-Q8N142-F1-v6 (457 residues, mean pLDDT 92.7):

| Variant | Protein change | Distance to nearest site | Local pLDDT | Catalytic residues lost |
|---|---|---|---|---|
| c.781G>A | p.Asp261Asn | 6.1 Å to IMP site | 96.6 | 0 (missense) |
| c.1091T>C | p.Leu364Pro | 3.8 Å, inside the 363-365 GTP loop | 98.4 | 0 (missense) |
| c.296G>A | p.Gly99Asp | 14.7 Å to any site | high | 0 (missense) |
| c.741del | p.Lys248ArgfsTer23 | not applicable | not applicable | 15 of 30 |
| c.746_755del | p.Lys249ArgfsTer19 | not applicable | not applicable | 15 of 30 |
| c.919del | p.Ile307SerfsTer25 | not applicable | not applicable | 13 of 30 |
| c.967C>T | p.Gln323Ter | not applicable | not applicable | 14 of 30 |
| c.1226G>A | p.Trp409Ter | not applicable | not applicable | deletes the 445-448 GTP element |

The founder missense p.Asp261Asn sits in the IMP-binding face between residues 256 and 271, which are IMP contacts contributed to the partner subunit of the homodimer, so it is predicted to lower IMP affinity at the dimer interface. The founder frameshift p.Ile307fs removes the entire C-terminal third of the catalytic machinery and is a functional null regardless of nonsense-mediated decay. In the common compound heterozygous genotype (c.781G>A / c.919del, 73.3% of the Korean cohort), the patient carries one null and one partially active allele, which predicts residual activity above zero and fits a childhood-to-adolescent rather than congenital presentation. The autopsy case of a patient with this genotype who survived to 66 ([PMID: 34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/)) supports partial activity from p.Asp261Asn.

{{figure:plot_3.png|caption=ADSS1 pathogenic variants mapped onto the AlphaFold model AF-Q8N142-F1-v6 with UniProt catalytic, IMP-binding, GTP-binding and substrate-site annotation. The founder missense p.Asp261Asn lies 6.1 Angstrom from the IMP-binding face; truncating alleles delete 13 to 15 of the 30 annotated catalytic residues.}}

ACMG PM1 (well-established functional domain) can be applied to missense changes in the IMP-binding region (residues 43-46, 68-71, 163, 177, 256-271, 335) and the GTP-binding elements, which matters given 246 ADSS1 VUS in ClinVar.

### <i class="fa-solid fa-dna"></i> Finding 7. Disease residues are invariant from Escherichia coli to human, and the ADSS1/ADSS2 duplication is vertebrate-specific

Alliance of Genome Resources (stringent filter) gives 1:1 orthologs of ADSS1 in mouse *Adss1* (MGI:87947, NCBIGene:11565), rat *Adss1* (RGD:1590342, NCBIGene:684425), zebrafish *adss1* (ZFIN:ZDB-GENE-040516-18, NCBIGene:407989), *Xenopus tropicalis adss1* (Xenbase:XB-GENE-5758191), *C. elegans adss-1* (WB:WBGene00016509), *Drosophila Adss* (FB:FBgn0027493, NCBIGene:42466) and *S. cerevisiae ADE12* (SGD:S000005164, NCBIGene:855501), with 9 of 10 prediction algorithms matching and best-score in both directions for mouse, rat, zebrafish, Xenopus and worm. Human ADSS2 maps to the same single gene in worm, fly and yeast but to separate paralogues in mouse, rat, Xenopus and zebrafish, so the muscle isozyme arose by a vertebrate-specific duplication.

Global identity to human ADSS1 (Needleman-Wunsch alignment of UniProt canonical sequences): mouse 96.7%, chicken 89.9%, Xenopus 88.9%, rat 87.7%, zebrafish 80.7%, human ADSS2 paralogue 77.0%, fly 61.3%, yeast Ade12 56.8%, worm 52.5%, *E. coli* PurA 44.2%.

All three recurrent disease missense positions (Gly99, Asp261, Leu364) are identical in 10 of 10 full-length orthologs including *E. coli* PurA, each at the 82nd percentile of conservation across all 457 positions. The 30 annotated catalytic, IMP-binding, GTP-binding and substrate-site positions have mean cross-species identity 0.882 against 0.670 for the other 427 positions (Mann-Whitney U = 10,166, p = 2.63e-8, rank-biserial r = 0.587, a large effect).

{{figure:plot_6.png|caption=Conservation of ADSS1 disease and catalytic residues across 11 curated orthologs using canonical Q8N142 numbering. Gly99, Asp261 and Leu364 are identical in all 10 full-length orthologs from E. coli PurA to human; catalytic-site positions average 0.882 identity against 0.670 elsewhere (p = 2.63e-8).}}

{{figure:plot_5.png|caption=Per-position conservation profile across the 11 curated full-length orthologs, with the three recurrent disease missense positions marked. Each sits at the 82nd percentile or above of the conservation distribution.}}

{{figure:plot_4.png|caption=Ortholog relationships and the vertebrate-specific ADSS1/ADSS2 duplication. Worm, fly and yeast carry a single pre-duplication ADSS gene, so they can model the enzymology but not the paralogue-redundancy mechanism that confines human disease to striated muscle.}}

Invariance across roughly 3.5 billion years of divergence supplies independent computational support for ACMG PM1 and PP3 for p.Gly99Asp, p.Asp261Asn and p.Leu364Pro. The duplication result constrains model choice: only vertebrates with both paralogues can model tissue selectivity, which makes the constitutive *Adss1* knockout mouse and the zebrafish knockdown the appropriate systems for muscle phenotype and preclinical gene replacement. Mouse Adss1 at 96.7% identity means an AAV-delivered human ADSS1 transgene should be enzymatically interchangeable in the mouse. OMIA returns no entry for adenylosuccinate synthase, ADSS1 or ADSSL1, so no naturally occurring animal disease is on record and all animal work is engineered.

### <i class="fa-solid fa-heart-pulse"></i> Finding 8. The diagnostic signature is tongue plus distal fatty replacement with a near-normal creatine kinase

The largest cohort is 30 genetically confirmed patients seen at a single Korean centre between 2002 and 2024, 18 male and 12 female ([PMID: 41973717](https://pubmed.ncbi.nlm.nih.gov/41973717/)): *"The median age at symptom onset was 8.0 years [Interquartile range (IQR): 7.0-14.0] with a median disease duration of 24.0 years [IQR: 17.0-34.0]. The most common initial symptoms were slow running (66.7%), early fatigue (16.7%), and gait disturbances (10.0%). Facial involvement was observed in 80.0% of the patients and oropharyngeal dysfunction in 56.7%. The median serum creatine kinase level was 214.0 IU/L [IQR: 125.0-394.0]"*.

| Feature | n / 30 | Proportion | Wilson 95% CI |
|---|---|---|---|
| Distal-onset presentation | 20 | 66.7% | 48.8-80.8 |
| Proximal-onset presentation | 9 | 30.0% | 16.7-47.9 |
| Isolated hyperCKemia | 1 | 3.3% | 0.6-16.7 |
| Facial involvement | 24 | 80.0% | 62.7-90.5 |
| Oropharyngeal dysfunction | 17 | 56.7% | 39.2-72.6 |
| First symptom: slow running | 20 | 66.7% | 48.8-80.8 |
| First symptom: early fatigue | 5 | 16.7% | 7.3-33.6 |
| First symptom: gait disturbance | 3 | 10.0% | 3.5-25.6 |

{{figure:plot_7.png|caption=Phenotype frequencies with Wilson 95% confidence intervals and founder allele burden in the 30-patient Korean ADSS1 cohort. Facial involvement reaches 80% and oropharyngeal dysfunction 57%, while median creatine kinase is only 214 IU/L.}}

Imaging gives the discriminating pattern: *"Whole body muscle MR imaging showed more fatty replacement in the distal limb and tongue muscles than in the proximal limb and axial muscles"* ([PMID: 28268051](https://pubmed.ncbi.nlm.nih.gov/28268051/)), and *"The magnetic resonance imaging (MRI) revealed bright tongue sign. Muscle biopsy showed only chronic myopathic changes"* ([PMID: 34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/)).

The autopsy of a 66-year-old compound heterozygote defines the anatomical distribution of structural pathology: *"Autopsy revealed that there were many fibres with vacuoles and nemaline rods in the biceps brachii, tongue, diaphragm, and iliopsoas. Many lipopigments and nuclear clumps were also detected. The myocardium and central nervous system had only nonspecific age-related changes"* ([PMID: 34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/)). This matches the paralogue-ratio gradient: skeletal muscle at ratio 45.9 carries the structural pathology, while heart at ratio 17.0 contributes conduction disease and cardiomyopathy in a minority.

Bulbar function is measurably impaired and cognition is spared: *"Analysis of speech and voice performance revealed asthenia (vocal weakness) (p = 0.02), lower intelligibility (p = 0.008), and worse voice quality during the sustained vowel task (p = 0.03) in the ADSS1-deficient myopathy cohort. Cognitive functioning remained unaffected in patients with ADSS1-deficient myopathy"* ([PMID: 42023707](https://pubmed.ncbi.nlm.nih.gov/42023707/)).

In the same 60 alleles, 22 of 30 patients (73.3%) are compound heterozygous for the two founder alleles, whereas random pairing at those allele frequencies predicts 49.2% (binomial p = 0.010), a 24 percentage-point excess that implies homozygotes of either founder allele are systematically milder or unascertained.

### <i class="fa-solid fa-lightbulb"></i> Finding 9. AMPD1 p.Gln12Ter is a quantified modifier candidate absent from every population in which the disease has been described

AMPD1 catalyses the step immediately upstream of the ADSS1 block (AMP to IMP). Its nonsense allele c.34C>T p.Gln12Ter (rs17602729, 1-114693436-G-A) is the commonest enzyme-null allele in the human genome: global AF 0.1089 (AC 157,715 / AN 1,448,344) with 9,863 homozygotes in gnomAD v4. Its frequency differs 824-fold between ancestries.

| Ancestry | AMPD1 p.Gln12Ter AF |
|---|---|
| European non-Finnish | 0.1250 |
| Finnish | 0.1164 |
| Ashkenazi Jewish | 0.0773 |
| Middle Eastern | 0.0657 |
| Admixed American | 0.0506 |
| South Asian | 0.0347 |
| African / African American | 0.0164 |
| East Asian | 0.00015 (AC 6 / AN 39,570) |

In a European ADSS1 cohort, 23.43% would carry at least one AMPD1 null and 1.56% would be homozygous. In the published East Asian cohorts (30 Korean plus about 63 Japanese, roughly 93 patients) the expected number carrying even one AMPD1 null is 0.03, that is, effectively zero. The entire published natural history of ADSS1 myopathy therefore comes from patients who cannot carry this modifier.

Constraint across the purine nucleotide cycle places the two enzymes flanking the IMP node as the two least LoF-constrained: AMPD1 LOEUF 1.083, ADSS1 LOEUF 1.204, ATIC 1.086, NT5C2 0.948, ADSL 0.910, AMPD3 0.863, ADSS2 0.678.

{{figure:plot_8.png|caption=Population genetics of the upstream purine nucleotide cycle null allele AMPD1 p.Gln12Ter and LoF constraint across purine nucleotide cycle genes. The allele reaches 12.5% in non-Finnish Europeans and 0.015% in East Asians, an 824-fold difference.}}

The direction of effect is predicted to be protective. In AMPD1-deficient homozygotes, *"Muscle adenosine monophosphate increased significantly with exercise for homozygous subjects as compared with the other groups (P < 0.05). Inosine monophosphate increased significantly after exercise for control (P < 0.05) but not for the homozygous subjects"*, with no difference in time to exhaustion ([PMID: 11410643](https://pubmed.ncbi.nlm.nih.gov/11410643/)). Since IMP is the substrate that accumulates behind the ADSS1 block, closing the entrance to the leak should help. The same paper notes that *"Myoadenylate deaminase (AMPD) deficiency is present in 1--2 % of the population"*, so homozygous deficiency is common enough to be a realistic modifier.

The opposing branch is weaker but real: in mouse muscle, *"AMPD1 knockdown in EDL exaggerated the AMP response to contractions at LOW (+100%) and MOD (+54%) duty cycles, but not at HIGH duty cycle. This accumulation of AMP was accompanied by increased AMPK phosphorylation"* ([PMID: 36107988](https://pubmed.ncbi.nlm.nih.gov/36107988/)). Chronic AMPK activation in a myofibre already short of ATP could add stress.

Either way the prediction is testable at negligible cost by genotyping rs17602729 in any non-East-Asian ADSS1 cohort, which fits the stated community agenda: *"Discussions identified priorities for harmonized natural history studies, biomarker validation, individualized respiratory and exercise guidance, and coordinated evaluation of metabolic, genetic and rep"* ([PMID: 42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/)).

### <i class="fa-solid fa-chart-line"></i> Finding 10. The disease is diagnosed 18 to 189 times less often than the founder allele frequencies predict

Hardy-Weinberg projection from the combined East Asian founder allele frequency (c.781G>A 0.00281 plus c.919del 0.00045, q = 0.00326) gives q² = 1.063e-5, one biallelic individual in 94,095.

| Population | Size | Predicted biallelic | Reported patients | Gap |
|---|---|---|---|---|
| Japan | 124,000,000 | 1,318 | 63 | 20.9x |
| South Korea | 51,700,000 | 549 | 30 | 18.3x |
| East Asia total | 1,650,000,000 | 17,536 | 93 | 188.6x |

Predicted genetic prevalence is 1.06 per 100,000 in East Asia against an ascertained Korean prevalence of 0.058 per 100,000 and a worldwide clinical count of *"fewer than 200 known patients worldwide"* ([PMID: 41263703](https://pubmed.ncbi.nlm.nih.gov/41263703/)).

{{figure:plot_10.png|caption=HPO annotation status, the genetic-prevalence versus ascertainment gap, and the temporal disease course. Predicted biallelic individuals exceed reported patients by 18.3-fold in South Korea, 20.9-fold in Japan and 188.6-fold across East Asia.}}

Three contributions explain the gap, in descending order of likely size. Underdiagnosis is the largest: creatine kinase is only modestly raised (*"The median serum creatine kinase level was 214.0 IU/L [IQR: 125.0-394.0]"*, [PMID: 41973717](https://pubmed.ncbi.nlm.nih.gov/41973717/)), the biopsy is non-specific, and the disease was defined only in 2016. Direct clinical support comes from a panel study in which 4 of 12 genetically undetermined Korean distal myopathy patients carried ADSS1 variants: *"This study showed that ADSSL1 myopathy was not rare among distal myopathy patients of Korean origin"* ([PMID: 28268051](https://pubmed.ncbi.nlm.nih.gov/28268051/)).

Reduced penetrance is the second contribution, supported by 2 c.919del homozygotes among gnomAD population controls, by the compound-heterozygote excess (p = 0.010), and by a documented asymptomatic adult: *"The older sister showed lower ability in running and jumping compared to her peers at age 7 and experienced notable muscle weakness and atrophy by age 27, whereas the younger sister remained free of symptoms at age 30"* ([PMID: 39587920](https://pubmed.ncbi.nlm.nih.gov/39587920/)).

The third is possible technical inflation of the c.919del frequency, since it is a single-base deletion in a homopolymer tract where short-read alignment error occurs. This affects only one of the two alleles and cannot close a 20-fold gap alone.

---

## Mechanistic model

### Ordered causal chain

1. Biallelic loss-of-function variants in ADSS1 (c.781G>A p.Asp261Asn, c.919del p.Ile307SerfsTer25, c.967C>T p.Gln323Ter, p.Gly99Asp, p.Leu364Pro), inherited autosomal recessive and germline, **lead to** translation of an absent or catalytically crippled adenylosuccinate synthase 1.
2. The altered protein **results in** loss of adenylosuccinate synthase activity (GO:0004019, EC 6.3.4.4, RHEA:15753), because every recurrent allele removes or perturbs an IMP- or GTP-binding element. *Demonstrated (in vitro and computational).*
3. Loss of ADSS1 activity **is not compensated by** ADSS2, because ADSS2 expression reaches its body-wide minimum in exactly the two affected tissues (3.16 TPM heart LV, 6.83 TPM skeletal muscle), giving ADSS1:ADSS2 ratios of 45.9 and 17.0 against a median 0.27 elsewhere. This **results in** a tissue-restricted enzymatic null despite a systemic genetic defect. *Demonstrated (computational, GTEx v8, Wilcoxon p = 2.7e-5).*
4. The enzymatic null **results in** a bottleneck in the purine nucleotide cycle: AMPD1 continues to convert AMP to IMP, but IMP cannot return to AMP (KEGG hsa00230, Reactome R-HSA-73817). *Demonstrated.*
5. The bottleneck **leads to** failure to regenerate ATP from IMP and net loss of the adenine nucleotide pool through inosine and hypoxanthine. *Inferred from the enzymology; the efflux route has not been measured in patients.*
6. Adenine nucleotide loss **results in** low resting muscle ATP that falls further with modest exercise and recovers abnormally slowly. *Demonstrated (human clinical, 31P-MRS, 3 patients vs 5 controls).*
7. Low and poorly defended ATP **leads to** energy failure in the myofibre, with reduced fumarate delivery to the TCA cycle as a contested contributor. *Inferred, and under conflicting evidence (see below).*

   The chain then branches:

   8a. Myofibre energy failure **results in** sarcomeric and Z-disc disorganisation, producing nemaline rods, rimmed vacuoles, fibre size variation, internal nuclei, fibre splitting and endomysial fibrosis. *Demonstrated (human histopathology).*

   8b. Myofibre energy failure **results in** mitochondrial abnormality, lipid accumulation and oxidative stress. *Partly inferred.*

   8c. Myofibre energy failure **results in** neuromuscular junction dysfunction. *Reported; mechanism inferred.*

9. The three branches together **lead to** progressive myofibre loss and fatty replacement, worst in tongue and distal limb muscle. *Demonstrated (human imaging).*
10. Progressive myofibre loss **results in** distal and facial weakness, dysphagia and dysarthria, respiratory insufficiency, and cardiac involvement in a minority. *Demonstrated (human clinical).*

```dot
digraph adss1_causal_chain {
  rankdir=LR;
  node [shape=box, style=rounded, fontname="Helvetica", fontsize=10];

  v   [label="Biallelic ADSS1\nloss-of-function\nvariants"];
  enz [label="Loss of adenylosuccinate\nsynthase activity\n(EC 6.3.4.4)"];
  par [label="No rescue by ADSS2\n(expression minimum in\nmuscle and heart)"];
  pnc [label="Purine nucleotide cycle\nbottleneck: IMP cannot\nreturn to AMP"];
  pool[label="Adenine nucleotide pool\nlost as inosine and\nhypoxanthine"];
  atp [label="Low resting ATP,\nfalls on modest exercise,\nslow recovery (31P-MRS)"];
  fail[label="Myofibre\nenergy failure"];
  fum [label="Reduced fumarate\nanaplerosis to TCA"];
  sarc[label="8a. Sarcomere and Z-disc\ndisorganisation:\nnemaline rods,\nrimmed vacuoles"];
  mito[label="8b. Mitochondrial abnormality,\nlipid accumulation,\noxidative stress"];
  nmj [label="8c. Neuromuscular\njunction dysfunction"];
  loss[label="Progressive myofibre loss\nand fatty replacement\n(tongue, distal limb)"];
  clin[label="Distal and facial weakness,\ndysphagia, dysarthria,\nrespiratory insufficiency,\ncardiac involvement (25%)"];

  v -> enz;
  enz -> par;
  par -> pnc;
  pnc -> pool [style=dashed];
  pool -> atp;
  atp -> fail;
  fail -> fum [style=dashed];
  fail -> sarc;
  fail -> mito [style=dashed];
  fail -> nmj [style=dashed];
  sarc -> loss;
  mito -> loss;
  nmj -> loss;
  loss -> clin;
}
```

{{figure:plot_9.png|caption=KEGG pathway membership of ADSS1 and the ordered causal chain from biallelic loss of function to clinical weakness. ADSS1 belongs to hsa00230 purine metabolism, hsa00250 alanine, aspartate and glutamate metabolism, hsa01232 nucleotide metabolism, hsa01100 metabolic pathways and hsa01240 biosynthesis of cofactors.}}

### Why this model holds together

The chain has a single point of failure with two amplifying features. The failure is enzymatic and complete, since every known allele is a null or a near-null at the catalytic site. The first amplifier is tissue-restricted redundancy: ADSS2 covers the whole body except the two tissues where ADSS1 dominates, so a systemic enzyme defect produces a two-organ disease. The second amplifier is workload, because the purine nucleotide cycle is loaded only during contraction, which is why the energy deficit shows itself as exercise intolerance and slow recovery on 31P-MRS and why the first symptom in two thirds of patients is slow running.

The branch structure matters for therapy. Branches 8a, 8b and 8c all sit downstream of step 6, so any intervention restoring IMP-to-AMP flux (adenylosuccinic acid supplying the product directly, or AAV gene replacement restoring the enzyme) acts above the branch point and should address all three. Interventions aimed at a single branch, such as antioxidants for 8b, cannot.

Direct human measurement anchors step 6: *"Compared to healthy controls, baseline resting muscle ATP measures were low in the ADSS1 myopathy group. Unlike healthy controls, muscle ATP dropped even with modest exercise in the disease group, and restoration of the energy state was abnormally slow"* ([PMID: 42822393](https://pubmed.ncbi.nlm.nih.gov/42822393/)). The overall chain is stated independently: *"Enzymatic defects, engendered by loss-of-function mutations in ADSS1, lead to a bottleneck in the adenine nucleotide cycle, causing metabolic dysfunction that ultimately results in progressive muscle weakness, mobility impairment, and respiratory and cardiac dysfunction, often requiring the use of a ventilator"* ([PMID: 41263703](https://pubmed.ncbi.nlm.nih.gov/41263703/)). Branches 8b and 8c are reported as an expanding phenotype: *"Clinical presentations highlighted an expanding phenotype encompassing mitochondrial abnormalities, neuromuscular junction dysfunction and disturbed muscle energy metabolism"* ([PMID: 42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/)). The terminal manifestations are documented in the autopsy case: *"He showed a gradual progression of limb weakness and developed dyspnoea, dysphagia, and Brugada syndrome at the age of 56"* ([PMID: 34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/)).

### <i class="fa-solid fa-scale-balanced"></i> Conflicting evidence on step 7, fumarate anaplerosis

The purine nucleotide cycle is the main route by which aspartate nitrogen enters muscle as fumarate, so blocking it should in principle starve the TCA cycle. Human and animal evidence point in opposite directions.

Against a dominant anaplerotic mechanism: three AMPD1-deficient homozygotes, who also cannot run the cycle normally, showed no anaplerotic deficit and no reduction in time to exhaustion during exhaustive exercise ([PMID: 11410643](https://pubmed.ncbi.nlm.nih.gov/11410643/)).

For an anaplerotic contribution: pharmacological blockade of adenylosuccinate lyase in mouse muscle raised adenylosuccinate from 0.05 ± 0.01 to 0.60 ± 0.10 nmol per µmol total creatine (P < 0.0001) and IMP from 56 ± 5 to 73 ± 6 (P < 0.03), with developed tension 40% lower (P < 0.002), and the authors concluded that *"defective energy generation is one mechanism whereby disruption of the purine nucleotide cycle produces muscle dysfunction"* ([PMID: 6480832](https://pubmed.ncbi.nlm.nih.gov/6480832/)). Rat work reached the same conclusion, that *"disruption of the purine nucleotide cycle impairs aerobic energy metabolism"* ([PMID: 3777158](https://pubmed.ncbi.nlm.nih.gov/3777158/)). Cycle enzyme activities also rise in parallel at low energy states, with synthetase activity increasing with IMP up to about 4 mM ([PMID: 6486798](https://pubmed.ncbi.nlm.nih.gov/6486798/)).

The disagreement is reconcilable: the human study blocked the cycle at the entrance (AMPD1) while the animal studies blocked it at the exit (ADSL), and only the exit block produces the adenylosuccinate and IMP accumulation that ADSS1 loss also causes. Step 7 is retained in the chain, flagged as contested, and marked dashed in the diagram.

### Ontology annotation for the knowledge base

| Category | Terms |
|---|---|
| <i class="fa-solid fa-database"></i> Disease | MONDO:0014877; OMIM:617030; ORPHA:482601 (parent ORPHA:98006); MedGen C5567521; UMLS C5567521. No ICD-10, ICD-11 or disease-specific MeSH code |
| <i class="fa-solid fa-dna"></i> Gene and protein | HGNC:20093, NCBIGene:122622, ENSG00000185100, ENST00000330877, UniProt Q8N142, OMIM gene 612498 |
| GO molecular function | GO:0004019 adenylosuccinate synthase activity; GO:0005525 GTP binding; GO:0000287 magnesium ion binding; GO:0042301 phosphate ion binding; GO:0000166 nucleotide binding |
| GO biological process | GO:0044208 'de novo' AMP biosynthetic process; GO:0044209 AMP salvage; GO:0006167 AMP biosynthetic process; GO:0046040 IMP metabolic process; GO:0006164 purine nucleotide biosynthetic process |
| GO cellular component | GO:0005829 cytosol; GO:0005737 cytoplasm; GO:0030018 Z disc; GO:0005739 mitochondrion |
| UBERON | UBERON:0001134 skeletal muscle tissue; UBERON:0001723 tongue; UBERON:0001103 diaphragm; UBERON:0001377 iliopsoas; UBERON:0000948 heart; UBERON:0002084 heart left ventricle |
| CL | CL:0008002 skeletal muscle myofibre; CL:0000187 muscle cell; CL:0000746 cardiac muscle cell; CL:0000680 muscle precursor cell |
| CHEBI | CHEBI:17202 IMP; CHEBI:16027 AMP; CHEBI:15422 ATP; CHEBI:15996 GTP; CHEBI:29991 L-aspartate; CHEBI:18420 magnesium(2+); CHEBI:17596 inosine; CHEBI:17368 hypoxanthine; CHEBI:29806 fumarate |
| NCIT (interventions) | C15431 gene therapy; C15313 physical therapy; C15360 noninvasive ventilation; C15277 speech therapy; C98302 assistive device |
| Pathways | KEGG hsa00230, hsa00250, hsa01232, hsa01100, hsa01240; Reactome R-HSA-73817 |

---

## The fifteen template sections

### 1. Disease information

A slowly progressive myopathy of childhood to adolescent onset, described in Korean families in 2016 as a distal myopathy and now recognised to span distal-onset, proximal-onset and isolated hyperCKemia presentations, with facial and bulbar involvement, respiratory insufficiency in advanced disease, and cardiac involvement in a minority. Identifiers are in the ontology table above. Synonyms: myopathy, distal, 5; MPD5; ADSSL1 distal myopathy; ADSSL1-related distal myopathy; adenylosuccinate synthetase-like 1-related distal myopathy; ADSS1-deficient myopathy (the term used in the current trial and the recent biomarker literature).

The Orphanet definition: *"A rare autosomal recessive distal myopathy characterized by slowly progressive diffuse muscle weakness in childhood, followed by predominantly distal muscle weakness in adolescence, and quadriceps muscle weakness in the fourth decade. Facial muscle weakness is commonly reported. Muscle biopsy shows fiber size variation, increased internal nuclei, fiber splitting, rimmed vacuoles, and focal endomysial fibrosis."*

All information in this report is from aggregated disease-level resources and published patient series. No EHR data were available.

### 2. Etiology

Monogenic and entirely genetic. There is no infectious, toxic or autoimmune contribution, and no somatic mechanism: all reported variants are germline. Genetic risk is carriage of one ADSS1 pathogenic allele plus a partner carrying a second. Founder alleles are described in Findings 1 and 2.

No modifier gene is demonstrated. AMPD1 p.Gln12Ter is the quantified candidate (Finding 9), predicted to be protective. No environmental risk factor is established; age is the only consistent non-genetic correlate of severity, because the disease is progressive. Sex is not a risk factor. Consanguinity contributes to homozygous cases, particularly in the Turkish and Indian patients reported outside East Asia ([PMID: 32331917](https://pubmed.ncbi.nlm.nih.gov/32331917/)), but is not required in East Asia where the founder alleles are common.

One gene-environment interaction is mechanistically clear: the purine nucleotide cycle is loaded only during contraction, so the biochemical consequence of the genotype is proportional to exercise intensity. CTD contains no gene-chemical interactions relevant to this disease.

### 3. Phenotypes

Frequencies from the 30-patient Korean cohort with Wilson 95% confidence intervals computed in this investigation, unless otherwise stated. Evidence type: human clinical.

| Phenotype | Type | HPO term | Frequency (95% CI) | Onset | Progression |
|---|---|---|---|---|---|
| Distal muscle weakness | clinical sign | HP:0002460 | 66.7% as onset pattern (48.8-80.8) | adolescence | progressive |
| Proximal muscle weakness | clinical sign | HP:0003701 | 30.0% as onset pattern (16.7-47.9) | childhood to adolescence | progressive |
| Facial weakness | clinical sign | HP:0010628 / HP:0030319 | 80.0% (62.7-90.5) | childhood | slowly progressive |
| Dysphagia, oropharyngeal dysfunction | symptom | HP:0002015 | 56.7% (39.2-72.6); 41% in Japan | adult | progressive |
| Exercise intolerance, slow running | symptom | HP:0003546 | 66.7% as first symptom (48.8-80.8) | median 8.0 y | progressive |
| Easy fatigability | symptom | HP:0003388 / HP:0012378 | 16.7% as first symptom; near-universal by patient report | childhood | progressive |
| Gait disturbance | clinical sign | HP:0001288 | 10.0% as first symptom (3.5-25.6) | childhood | progressive |
| Mildly elevated creatine kinase | laboratory | HP:0008180 | universal but mild, median 214 IU/L | childhood | stable |
| Quadriceps weakness | clinical sign | HP:0009048 | reported in followed patients | early 30s | progressive |
| Restrictive ventilatory insufficiency | clinical sign | HP:0002091 / HP:0002093 | 26/34 (76%) late stage | 5th-7th decade | progressive |
| Hypertrophic cardiomyopathy | clinical sign | HP:0001639 | 12/48 (25%) | 5th-6th decade | progressive |
| Dysarthria, vocal asthenia | clinical sign | HP:0001260 | asthenia p = 0.02, intelligibility p = 0.008 vs controls | adult | progressive |
| Nemaline bodies | histology | HP:0003798 | biceps, tongue, diaphragm, iliopsoas at autopsy | not applicable | not applicable |
| Rimmed vacuoles | histology | HP:0003805 | 3/4 in the index family | not applicable | not applicable |
| Fibre size variation | histology | HP:0003557 | Orphanet description | not applicable | not applicable |
| Muscle fibre splitting | histology | HP:0003555 | 4/4 in the index family | not applicable | not applicable |
| Hyporeflexia of lower limbs | clinical sign | HP:0002600 | 4/4 in the index family | childhood | not applicable |
| Ptosis | physical | HP:0000508 | reported in Indian patients | variable | not applicable |
| Pain, myalgia | symptom | HP:0003394 | 20/31 (64.5%) by patient report | adult | not applicable |
| Normal cognition | not applicable | not applicable | cognition unaffected | not applicable | not applicable |

Severity is variable and the course is always progressive, with no episodic or relapsing pattern. Expressivity varies within a genotype: the same c.781G>A / c.919del compound heterozygous genotype produces both distal-onset and proximal-onset disease.

Quality of life was measured directly in two studies. A 5-adult versus 5-control study found reduced 9-Hole Peg Test and grip strength, lower self-reported mobility, and measurable speech and voice impairment ([PMID: 42023707](https://pubmed.ncbi.nlm.nih.gov/42023707/)). A 31-participant multinational interview study using the INQoL questionnaire found decline in mobility and motor skills (54.8%) and muscle weakness (48.3%) as the most bothersome symptoms, with only 5% reporting no impact on work or social life, pain in 64.5% and fatigue in all but one participant ([PMID: 40994431](https://pubmed.ncbi.nlm.nih.gov/40994431/)). No EQ-5D, SF-36 or PROMIS data exist.

### 4. Genetic and molecular information

Causal gene ADSS1 at 14q32.33. Protein: adenylosuccinate synthetase isozyme 1, 457 aa, 50.2 kDa, homodimer, cytosolic. Variant spectrum, classification and structural consequences are in Findings 3 and 6. Functional consequence is uniform loss of function; no gain-of-function and no dominant-negative mechanism is reported, and heterozygous carriers are unaffected. Origin is entirely germline; COSMIC contains no recurrent somatic ADSS1 driver.

Modifier genes: none demonstrated. AMPD1 p.Gln12Ter is the candidate (Finding 9).

Epigenetics: <i class="fa-solid fa-triangle-exclamation"></i> no DNA methylation, histone modification or chromatin study of ADSS1 or of patient muscle has been published. Information not available.

Chromosomal abnormalities: none reported. No whole-gene deletion, duplication, translocation or inversion involving ADSS1 is recorded in ClinVar or DECIPHER as a cause of this disease, so CMA, karyotyping and FISH have no role.

### 5. Environmental information

No toxin, radiation, pollutant or occupational exposure is associated with ADSS1 myopathy, and CTD lists no relevant gene-chemical disease interaction. Exercise intensity is the only lifestyle variable with a mechanistic link. Smoking, alcohol and dietary associations have not been studied. Dietary purine intake has not been tested and would not be expected to help, because the defect is in interconversion rather than in purine supply. Infectious agents are not applicable.

### 6. Mechanism and pathophysiology

See the ordered causal chain, the Graphviz diagram, the conflicting-evidence note and the ontology table in the Mechanistic model section above. Additional detail:

No signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) is implicated as a primary mechanism. AMPK is a plausible downstream sensor given AMP accumulation but has not been measured in patient muscle. Energy metabolism failure is the primary cellular process; secondary processes are myofibrillar disassembly and nemaline rod formation, autophagic or lysosomal change implied by rimmed vacuoles, lipid accumulation and fibrosis. Apoptosis and cell cycle dysregulation are not implicated.

The immune system is not involved; the disease is not inflammatory. The GO:0002376 immune system process annotation on Q8N142 is a non-traceable author statement and is not supported by disease evidence.

The biochemical abnormality is adenylosuccinate synthase 1 deficiency (EC 6.3.4.4). This is a different disease from adenylosuccinate **lyase** (ADSL) deficiency, which has neurological and developmental features ([PMID: 42424866](https://pubmed.ncbi.nlm.nih.gov/42424866/), [PMID: 42576248](https://pubmed.ncbi.nlm.nih.gov/42576248/)).

Molecular profiling: muscle transcriptomics has been performed. In 4 patient vastus lateralis samples against 3 controls, 1,260 transcripts were differentially expressed (740 up, 520 down), 18 purine metabolism transcripts were changed, and three purine nucleotide cycle genes (ADSSL1, ADSL, AMPD1) were all significantly downregulated in the myopathy group, alongside 10 differentially expressed glycolysis and gluconeogenesis transcripts ([PMID: 30853170](https://pubmed.ncbi.nlm.nih.gov/30853170/)). Plasma proteomics was performed in 5 adults versus 5 controls as a candidate biomarker modality ([PMID: 42023707](https://pubmed.ncbi.nlm.nih.gov/42023707/)). <i class="fa-solid fa-triangle-exclamation"></i> No metabolomics, lipidomics, single-cell, spatial transcriptomic, multi-omics or CRISPR screen dataset exists for this disease, and DepMap shows no ADSS1 dependency in cancer lines, consistent with ADSS2 redundancy outside muscle.

### 7. Anatomical structures affected

Primary organ: skeletal muscle (UBERON:0001134), with tongue (UBERON:0001723) and distal limb muscle most affected, and diaphragm (UBERON:0001103) and iliopsoas (UBERON:0001377) involved in advanced disease. Secondary: heart (UBERON:0000948), particularly left ventricle (UBERON:0002084), in a minority. Body systems: musculoskeletal (primary), respiratory (diaphragm and intercostal weakness), digestive (oropharyngeal dysphagia), cardiovascular (minority). The central and peripheral nervous systems are not affected; the autopsied brain showed only age-related change and cognition is preserved.

Tissue and cell level: striated muscle only, with CL:0008002 skeletal muscle myofibre the primary target. No epithelial, connective, neural or immune cell population is primarily targeted; endomysial fibroblasts contribute to fibrosis as a secondary response.

Subcellular: the enzyme acts in the cytosol (GO:0005829); the pathology appears at the Z disc and sarcomere (GO:0030018), in mitochondria (GO:0005739), and as vacuolar structures implied by rimmed vacuoles.

Localization is bilateral and symmetric in all reported cases. The gradient is proximal-to-distal and axial-to-appendicular, with tongue involvement disproportionate to other bulbar muscle.

### 8. Temporal development

Onset is pediatric and insidious, at a median of 8.0 years (IQR 7.0-14.0, n = 30). It is not congenital: affected children walk normally and the first complaint is slow running rather than hypotonia or delayed milestones. There are no acute episodes, no rhabdomyolysis and no myoglobinuria.

| Stage | Age | Features |
|---|---|---|
| Early | ~5-15 y | exercise intolerance, slow running, early fatigue, mild facial weakness, mildly raised CK |
| Intermediate | adolescence to 3rd decade | established distal weakness, then quadriceps weakness in the early 30s |
| Advanced | 4th-6th decade | proximal spread, oropharyngeal dysfunction, dysarthria, marked fatty replacement on MRI |
| End-stage | 6th-7th decade | dysphagia, dyspnoea, respiratory muscle failure, cardiac involvement |

The intermediate stage is defined by direct observation: *"Patients with ADSSL1 mutations demonstrated distal muscle weakness in adolescence, followed by quadriceps muscle weakness in the early 30s"* ([PMID: 28268051](https://pubmed.ncbi.nlm.nih.gov/28268051/)). Progression is slow and variable; median disease duration at assessment was 24.0 years with patients still ambulant. There is no spontaneous remission and no treatment-induced remission, because no treatment has completed a trial. The window for intervention is wide but closes as muscle is replaced by fat, which argues for intervention in the first two decades. That timing argument is an inference from the natural history, not a tested claim.

### 9. Inheritance and population

Autosomal recessive, heterozygous carriers unaffected. No anticipation (no repeat expansion), no reported germline mosaicism, no X-linked or mitochondrial contribution.

Epidemiology is in Finding 10. Orphanet classifies the prevalence as unknown, with a standard category of <1 / 1,000,000. Penetrance is incomplete and probably age-dependent. Expressivity is variable. Founder effects: three identified (Findings 1 and 2). Carrier frequency: about 1 in 154 in East Asians for the two founder alleles combined, and about 1 in 510 for p.Gln323Ter in Ashkenazi Jewish individuals.

Reported patients are overwhelmingly East Asian (Korea and Japan), with isolated Turkish, Indian and Australian cases showing the disease is not restricted by ancestry. Sex ratio is 18:12 male:female in the Korean cohort (1.5:1, not significantly different from 1:1 at n = 30). Age distribution of living patients spans childhood to the seventh decade. Incidence figures are not available; no national registry exists.

### 10. Diagnostics

Laboratory: serum creatine kinase (LOINC 2157-6), median 214 IU/L, only 1.2 to 2 times the upper limit of normal. <i class="fa-solid fa-triangle-exclamation"></i> A normal or mildly raised CK must not be used to exclude the diagnosis. No specific enzyme assay is clinically available; adenylosuccinate synthase activity assays in muscle have been used in research. No diagnostic urine metabolite exists, which separates this disease from ADSL deficiency where succinylpurines accumulate.

Imaging is the highest-yield non-genetic test (Finding 8). RadLex RID13197 skeletal muscle, RID9622 magnetic resonance imaging.

Functional tests: pulmonary function including supine FVC for diaphragm weakness; 9-Hole Peg Test and grip dynamometry; 31P-MRS before and after exercise, the most mechanism-proximate readout. Electrical impedance myography shows higher resistance and lower reactance and phase across proximal and distal muscle groups relative to matched controls ([PMID: 37682022](https://pubmed.ncbi.nlm.nih.gov/37682022/), [PMID: 42023707](https://pubmed.ncbi.nlm.nih.gov/42023707/), Cliff's delta 0.5-0.9).

Electrophysiology: EMG shows myopathic units, supportive but not specific; a decremental response to repetitive nerve stimulation has been reported ([PMID: 38229919](https://pubmed.ncbi.nlm.nih.gov/38229919/)). ECG and echocardiography are indicated for the cardiac branch, with attention to Brugada pattern.

Biopsy: non-specific chronic myopathic change with a few nemaline rods. Because it can be read as non-specific myopathy or as nemaline myopathy, it does not reach a diagnosis on its own. A second autopsy study found nemaline bodies in the diaphragm and myocardium and noted that the ratio of fibres with nemaline bodies is lower than in other nemaline myopathies ([PMID: 40302423](https://pubmed.ncbi.nlm.nih.gov/40302423/)).

Genetic testing is definitive. A distal or congenital myopathy gene panel including ADSS1, or exome sequencing, is the recommended approach; a 16-gene panel found ADSS1 variants in 4 of 12 previously undiagnosed Korean patients ([PMID: 28268051](https://pubmed.ncbi.nlm.nih.gov/28268051/)). Targeted single-variant testing is cost-effective first-line in Korean and Japanese patients, because two founder alleles carry 91.7% of the allele burden. WGS adds little over WES because all known variants are coding. CMA, karyotyping, FISH, mtDNA testing and repeat expansion testing have no role, though mtDNA testing is reasonable in the differential given the reported mitochondrial abnormalities.

Omics diagnostics: RNA sequencing is not established. Plasma proteomics is under evaluation. Metabolomics, epigenomics and liquid biopsy have no established role.

No society guideline or formal diagnostic criteria exist. The practical criterion is biallelic pathogenic ADSS1 variants in a patient with a compatible myopathy.

Differential diagnosis: GNE myopathy (rimmed vacuoles without nemaline rods, quadriceps sparing); nemaline myopathies from ACTA1, NEB, TPM2, TPM3, KLHL40 (congenital onset, no tongue fatty replacement); Miyoshi myopathy and dysferlinopathies (very high CK, calf-predominant); myofibrillar myopathies (DES, MYOT, desmin aggregates); facioscapulohumeral dystrophy (facial weakness but asymmetric and scapular); AMPD1 myoadenylate deaminase deficiency (exercise cramps without fixed weakness). The discriminating triad is near-normal CK, tongue involvement and childhood-onset slow running.

Screening: no newborn screening. Carrier screening for the two East Asian founder alleles would be technically trivial and is the logical population intervention in Korea and Japan, but no programme exists. Cascade testing of siblings is appropriate, with the caveat that asymptomatic biallelic siblings are documented.

### 11. Outcome and prognosis

<i class="fa-solid fa-triangle-exclamation"></i> No survival curve, 5-year or 10-year survival rate, or disease-specific mortality rate has been published; patient numbers do not support one. The only end-of-life data point is the autopsied patient who died of respiratory muscle weakness at 66, having developed dyspnoea, dysphagia and Brugada syndrome at 56. Life expectancy is reduced with respiratory failure the expected mode of death, but by how much is not quantified. Korean cohort patients had a median disease duration of 24 years at assessment and remained ambulant, so the disease is not rapidly fatal.

Morbidity: progressive loss of running, then walking distance, then hand function; dysphagia with aspiration risk; dysarthria; ventilatory dependence in advanced disease. No ICF-coded disability data exist.

Complications: respiratory insufficiency and recurrent aspiration pneumonia (inferred from dysphagia plus diaphragm weakness), cardiac arrhythmia including Brugada syndrome, joint contractures in some patients, and the general morbidity of reduced mobility.

Recovery potential: none spontaneously. The pathology is progressive myofibre loss with fatty replacement, which does not reverse.

Prognostic factors have not been formally studied. Candidates by mechanism: age at onset, degree of fatty replacement on quantitative MRI, resting ATP and post-exercise recovery on 31P-MRS, and EIM phase. Genotype is a plausible factor given that the founder missense is a hypomorph and truncating alleles are nulls, but no genotype-phenotype correlation has been demonstrated, and the Korean cohort found variable presentation within the common genotype. No prognostic biomarker is validated.

### 12. Treatment

<i class="fa-solid fa-pills"></i> **No approved treatment exists.** A ClinicalTrials.gov API v2 query returns exactly one interventional study: NCT07412821, *A Phase 1b Study of Adenylosuccinic Acid (ASA-001) for Adenylosuccinate Synthase 1 (ADSS1) deficient myopathy*, Phase 1, enrolling by invitation, planned enrolment n = 2. Adenylosuccinic acid is the product of the ADSS1 reaction and bypasses the enzymatic block. The preclinical rationale is in mdx mice: *"ASA treatment significantly improved the histopathological features of murine DMD by reducing damage area, the number of centronucleated fibres, lipid accumulation, connective tissue infiltration and Ca2+ content of mdx tibialis anterior"* ([PMID: 31980663](https://pubmed.ncbi.nlm.nih.gov/31980663/)). Regulatory status is confirmed independently: *"Following US regulatory clearance, the first Phase 1b trial of adenylosuccinic acid was presented, marking progression toward clinical translation"* ([PMID: 42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/)). No efficacy, response rate or adverse event data exist in ADSS1 myopathy.

Gene therapy is preclinical. Gene replacement studies have shown functional and metabolic rescue ([PMID: 42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/)). The GTEx result argues that a muscle-tropic AAV with a muscle-specific promoter is sufficient (NCIT C15431).

Cell therapy, RNA-based therapy, immunotherapy and targeted therapy: none in development. Nonsense suppression is theoretically relevant to p.Gln323Ter and p.Trp409Ter carriers but has not been proposed. No PharmGKB or CPIC entry exists, so pharmacogenomics is not applicable. No disease-specific surgery exists; gastrostomy for advanced dysphagia and contracture release are general measures.

Current standard of care is supportive, extrapolated from neuromuscular practice: non-invasive ventilation with supine FVC monitoring (NCIT C15360); dysphagia management and speech therapy (NCIT C15277); physiotherapy, occupational therapy and ankle-foot orthoses (NCIT C15313, C98302); cardiac surveillance. Pyridostigmine produced a subtle response in Indian patients with a decremental response to repetitive nerve stimulation ([PMID: 38229919](https://pubmed.ncbi.nlm.nih.gov/38229919/)), which is an isolated observation rather than an established treatment.

<i class="fa-solid fa-triangle-exclamation"></i> Exercise guidance needs individualising. The 31P-MRS data show ATP falls with modest exercise and recovers slowly, so standard aerobic conditioning advice should not be applied without monitoring.

Genotype does not currently change management. The one genotype-relevant recommendation from this investigation is to record AMPD1 rs17602729 status in non-East-Asian patients.

### 13. Prevention

Primary prevention is not possible for an inherited enzyme deficiency; the only lever is reproductive, through carrier identification and informed choice. Secondary prevention means early genetic diagnosis: the 18- to 20-fold gap between predicted and ascertained cases in Japan and South Korea means targeted genotyping of the two founder alleles in patients labelled with unclassified distal myopathy, nemaline myopathy or idiopathic hyperCKemia should yield substantial numbers of new diagnoses. This matters now because the first interventional trial has opened.

Tertiary prevention: respiratory surveillance and timely non-invasive ventilation, aspiration precautions, cardiac rhythm surveillance, contracture prevention, and avoidance of exhaustive exercise pending evidence.

No disease-specific vaccine strategy exists; standard influenza and pneumococcal vaccination is appropriate for patients with respiratory muscle weakness, by analogy with other neuromuscular disease.

No newborn screening programme and no entry on any recommended uniform screening panel. Carrier screening for c.781G>A and c.919del is technically simple and population-appropriate in Korea and Japan but is not implemented. Preimplantation genetic testing and prenatal diagnosis are technically available for couples with two known pathogenic alleles. ACMG secondary findings lists do not include ADSS1.

Counselling follows standard autosomal recessive lines, 25% recurrence risk per pregnancy, with two specific caveats. Penetrance is incomplete, so a biallelic genotype in an asymptomatic relative does not guarantee disease. The East Asian carrier rate of about 1 in 154 means a Korean or Japanese patient's unrelated partner has a meaningful carrier risk worth testing before predicting offspring risk.

Public health and environmental interventions are not applicable.

### 14. Other species and natural disease

<i class="fa-solid fa-circle-xmark"></i> No natural disease. OMIA returns no entry for adenylosuccinate synthase, ADSS1 or ADSSL1, so no naturally occurring ADSS1 disease is recorded in any animal species. There is no veterinary relevance, no breed association (no VBO term applies), no zoonotic potential and no cross-species transmission.

| Species | NCBI Taxon | Symbol | MOD ID | NCBI Gene |
|---|---|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | ADSS1 | HGNC:20093 | 122622 |
| *Mus musculus* | NCBITaxon:10090 | Adss1 | MGI:87947 | 11565 |
| *Rattus norvegicus* | NCBITaxon:10116 | Adss1 | RGD:1590342 | 684425 |
| *Danio rerio* | NCBITaxon:7955 | adss1 | ZFIN:ZDB-GENE-040516-18 | 407989 |
| *Xenopus tropicalis* | NCBITaxon:8364 | adss1 | Xenbase:XB-GENE-5758191 | not listed |
| *Caenorhabditis elegans* | NCBITaxon:6239 | adss-1 | WB:WBGene00016509 | not listed |
| *Drosophila melanogaster* | NCBITaxon:7227 | Adss | FB:FBgn0027493 | 42466 |
| *Saccharomyces cerevisiae* | NCBITaxon:559292 | ADE12 | SGD:S000005164 | 855501 |
| *Bos taurus* | NCBITaxon:9913 | ADSS1 | | 784089 |
| *Canis lupus familiaris* | NCBITaxon:9615 | ADSS1 | | 612692 |
| *Sus scrofa* | NCBITaxon:9823 | ADSS1 | | 100048943 |
| *Gallus gallus* | NCBITaxon:9031 | ADSS1 | | 776127 |
| *Macaca mulatta* | NCBITaxon:9544 | ADSS1 | | 706585 |

Comparative biology and conservation are in Finding 7.

### 15. Model organisms

<i class="fa-solid fa-flask"></i> **Mouse (mammalian, genetic).** A constitutive *Adss1* knockout is the first mouse model. Phenotype recapitulation is partial: *"We find that Adss1KO/KO mice have subtle motor deficits and present with histopathological features consistent with patient phenotypes"* ([PMID: 41263703](https://pubmed.ncbi.nlm.nih.gov/41263703/), preprint [PMID: 41256550](https://pubmed.ncbi.nlm.nih.gov/41256550/)). Applications: natural history definition, metabolic pathomechanism, histopathology, and the substrate for preclinical gene replacement and adenylosuccinic acid testing. Limitations: the motor deficit is subtle where patients show progressive weakness, the model is constitutive, and no conditional, knock-in or humanized allele has been reported. No IMPC or KOMP line for *Adss1* is characterised for this phenotype, and repository identifiers are not yet published.

<i class="fa-solid fa-flask"></i> **Zebrafish (vertebrate, genetic knockdown).** *adss1* morpholino knockdown produces disrupted muscle fibres, rescued by co-injection of wild-type protein ([PMID: 26506222](https://pubmed.ncbi.nlm.nih.gov/26506222/)). Applications: rapid validation of variant pathogenicity and muscle structure. Limitation: morpholino knockdown is transient and does not model adult progressive disease; no stable mutant line is reported.

<i class="fa-solid fa-vial"></i> **Nematode and yeast (invertebrate and unicellular).** *"Complementary yeast, nematode, human cell and mouse models provided insights into disrupted nucleotide homeostasis and downstream cellular dysfunction, while preclinical gene replacement studies demonstrated functional and metabolic rescue"* ([PMID: 42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/)). Applications: nucleotide pool measurement, modifier screening, compound screening. Limitation established in this investigation: both species carry a single pre-duplication ADSS gene, so they cannot model tissue selectivity.

<i class="fa-solid fa-microscope"></i> **Human cell and in vitro models.** Human cell models were presented at the 2nd clinical and scientific conference. Patient-derived iPSC myotubes and organoids are not reported as published, characterised models, and no Cellosaurus-registered ADSS1 patient cell line is identified.

<i class="fa-solid fa-pills"></i> **Induced and pharmacological models.** The mdx mouse is a Duchenne model rather than an ADSS1 model, but it is the system in which adenylosuccinic acid efficacy was first shown, which is the preclinical basis for NCT07412821.

Resources: MGI, RGD, ZFIN, Xenbase, WormBase, FlyBase, SGD, Alliance of Genome Resources. IMSR, EMMA and MMRRC do not yet list a distributed *Adss1* knockout line for this disease.

---

## Evidence base

| PMID | Study | Evidence type | How it supports or challenges the findings |
|---|---|---|---|
| [26506222](https://pubmed.ncbi.nlm.nih.gov/26506222/) | *ADSSL1 mutation relevant to autosomal recessive adolescent onset distal myopathy* | human clinical (n = 4), in vitro, zebrafish | Original description; supplies the enzyme-activity data confirming loss of function and the zebrafish knockdown model. Source of all 12 current HPO annotations, which is the annotation gap in Finding 4 |
| [28268051](https://pubmed.ncbi.nlm.nih.gov/28268051/) | *Distal myopathy with ADSSL1 mutations in Korean patients* | human clinical (4 of 12) | Source of the distal-plus-tongue MRI pattern and the intermediate-stage timeline; the 4-in-12 yield supports the under-ascertainment argument in Finding 10 |
| [32646962](https://pubmed.ncbi.nlm.nih.gov/32646962/) | *ADSSL1 myopathy is the most common nemaline myopathy in Japan* | human clinical (n = 63) | Founder allele proportions (53.2% / 40.5%) and the three phenotype frequencies missing from HPO (dysphagia 26/63, cardiomyopathy 12/48, restrictive ventilation 26/34) |
| [41973717](https://pubmed.ncbi.nlm.nih.gov/41973717/) | *Consistent MRI pattern in ADSS1 myopathy: a Korean cohort study* | human clinical (n = 30) | Largest cohort; source of onset age, symptom frequencies, CK distribution and the allele data behind the compound-heterozygote excess |
| [34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/) | *An autopsied case of ADSSL1 myopathy* | human clinical, autopsy (n = 1) | Bright tongue sign, non-specific biopsy, and the anatomical distribution of nemaline rods with a spared myocardium |
| [40302423](https://pubmed.ncbi.nlm.nih.gov/40302423/) | *Two brothers with ADSS1 myopathy* | human clinical, autopsy (n = 2) | Second autopsy series; reports nemaline bodies in diaphragm and myocardium and a lower rod-bearing fibre ratio than other nemaline myopathies. Challenges the single-case view that the myocardium is spared |
| [32331917](https://pubmed.ncbi.nlm.nih.gov/32331917/) | *Expanding the disease phenotype in non-Korean patients* | human clinical | States the muscle-specific role of the enzyme; shows the disease is not restricted to East Asian ancestry |
| [38229919](https://pubmed.ncbi.nlm.nih.gov/38229919/) | *Childhood-onset myopathy with preserved ambulation* | human clinical (n = 6, India) | Adds ptosis, decremental response to repetitive nerve stimulation and seasonal fluctuation; confirms c.781G>A as the commonest Indian allele |
| [39587920](https://pubmed.ncbi.nlm.nih.gov/39587920/) | *Variability in disease severity in siblings with a homozygous missense variant* | human clinical (n = 2) | Documents an asymptomatic 30-year-old with the same genotype as her affected sister, direct evidence for reduced penetrance |
| [42023707](https://pubmed.ncbi.nlm.nih.gov/42023707/) | *Multimodal noninvasive biomarker characterization* | human clinical (5 vs 5) | Quantifies speech, voice, grip, 9-Hole Peg and EIM differences; establishes cognition is spared |
| [37682022](https://pubmed.ncbi.nlm.nih.gov/37682022/) | *Pilot investigation of muscle integrity using electrical impedance myography* | human clinical (3 vs 3) | Independent EIM result: lower phase and reactance, higher resistance across proximal and distal groups |
| [42822393](https://pubmed.ncbi.nlm.nih.gov/42822393/) | *Muscle ATP homeostasis and exercise: insights from ADSS1 myopathy* | human clinical, 31P-MRS (3 vs 5) | The only direct in-vivo measurement of step 6 of the causal chain, and the basis for individualised exercise guidance |
| [40994431](https://pubmed.ncbi.nlm.nih.gov/40994431/) | *Multinational study of patient and caregiver-reported insights* | human clinical (n = 31, 6 countries) | INQoL data: pain 64.5%, fatigue near-universal, 5% report no impact on work or social life |
| [30853170](https://pubmed.ncbi.nlm.nih.gov/30853170/) | *Comparative transcriptome analysis of skeletal muscle* | human clinical (4 vs 3) | 1,260 differentially expressed transcripts with ADSSL1, ADSL and AMPD1 all downregulated, placing the whole purine nucleotide cycle under transcriptional change |
| [41263703](https://pubmed.ncbi.nlm.nih.gov/41263703/) / [41256550](https://pubmed.ncbi.nlm.nih.gov/41256550/) | *Loss of adenylosuccinate synthetase 1 in mice recapitulates features of ADSS1 myopathy* | model organism | First mouse model; states the full causal chain and the worldwide patient count of fewer than 200 |
| [31980663](https://pubmed.ncbi.nlm.nih.gov/31980663/) | *Adenylosuccinic acid therapy ameliorates murine Duchenne muscular dystrophy* | model organism (mdx) | Preclinical efficacy basis for the ASA-001 Phase 1b trial |
| [42981851](https://pubmed.ncbi.nlm.nih.gov/42981851/) | *Meeting report, 2nd clinical and scientific conference on ADSS1 myopathy* | review of multiple model systems | Source for branches 8b and 8c, for the yeast and nematode models, for gene replacement rescue, and for the regulatory status of the trial |
| [42983737](https://pubmed.ncbi.nlm.nih.gov/42983737/) | *Harmonizing gene nomenclature and disease classification for ADSS1 myopathy* | review | Confirms the striated-muscle isozyme designation and documents the SNOMED CT, Orphanet and ICD-11 coding gap |
| [11410643](https://pubmed.ncbi.nlm.nih.gov/11410643/) | *Myoadenylate deaminase deficiency does not affect muscle anaplerosis during exhaustive exercise in humans* | human clinical (3 homozygotes, 4 het, 12 controls) | Supports the protective direction of the AMPD1 modifier prediction, and challenges fumarate anaplerosis as the dominant downstream route |
| [36107988](https://pubmed.ncbi.nlm.nih.gov/36107988/) | *Skeletal muscle contraction kinetics and AMPK responses are modulated by AMPD1* | model organism | Supports the opposing branch of the modifier prediction: AMPD1 loss raises AMP and activates AMPK |
| [6480832](https://pubmed.ncbi.nlm.nih.gov/6480832/) | *Inhibition of adenylosuccinate lyase and muscle function* | model organism (mouse) | Challenges the negative anaplerosis conclusion: exit-side block raised adenylosuccinate 12-fold and IMP 30%, with developed tension 40% lower |
| [3777158](https://pubmed.ncbi.nlm.nih.gov/3777158/) | *Purine nucleotide cycle disruption and aerobic energy metabolism in rat muscle* | model organism (rat) | Second animal result supporting an anaplerotic contribution to muscle dysfunction |
| [6486798](https://pubmed.ncbi.nlm.nih.gov/6486798/) | *Coordinate regulation of purine nucleotide cycle enzyme activities* | in vitro | Shows synthetase activity scales with IMP up to about 4 mM, consistent with flux through the cycle rising at low energy states |
| [42424866](https://pubmed.ncbi.nlm.nih.gov/42424866/) / [42576248](https://pubmed.ncbi.nlm.nih.gov/42576248/) | ADSL deficiency reports | human clinical | Define the separate ADSL disease used in the differential diagnosis |

<i class="fa-solid fa-scale-balanced"></i> One conflict within the clinical evidence: the single-patient autopsy ([PMID: 34635388](https://pubmed.ncbi.nlm.nih.gov/34635388/)) found the myocardium showing only age-related change, while the two-brother autopsy series ([PMID: 40302423](https://pubmed.ncbi.nlm.nih.gov/40302423/)) reports nemaline bodies in the myocardium associated with cardiomyopathy. The GTEx ratio of 17.0 in heart left ventricle sits between the skeletal muscle value (45.9) and the spared-tissue median (0.27) and predicts variable cardiac involvement, which fits both observations and the 25% clinical cardiomyopathy frequency.

---

## Supported and refuted hypotheses

<i class="fa-solid fa-circle-check"></i> **Supported.**

1. Tissue selectivity comes from paralogue redundancy failing in two places. ADSS1:ADSS2 is 45.9 in skeletal muscle and 17.0 in heart left ventricle against a median 0.27 across 51 other tissues (Wilcoxon p = 2.7e-5), and ADSS2's two lowest body values are those same two tissues.
2. The mechanism is uniform loss of function. 22 of 31 ClinVar P/LP variants are truncating; ADSS1 is LoF-unconstrained (LOEUF 1.204) while ADSS2 is constrained (LOEUF 0.678); every recurrent allele removes or perturbs an IMP- or GTP-binding element.
3. Disease residues sit at the most conserved positions. Catalytic-site conservation across 11 orthologs is 0.882 against 0.670 elsewhere (p = 2.63e-8, r = 0.587), and Gly99, Asp261 and Leu364 are invariant back to *E. coli* PurA.
4. The disease is substantially under-ascertained, by 18.3-fold in South Korea, 20.9-fold in Japan and 188.6-fold across East Asia.

<i class="fa-solid fa-circle-xmark"></i> **Refuted or constrained.**

5. Complete penetrance is refuted: 2 c.919del homozygotes among gnomAD controls, a documented asymptomatic 30-year-old homozygote, and a 24 percentage-point excess of compound heterozygotes over random allele pairing among ascertained patients (p = 0.010).
6. Invertebrate and yeast models cannot test the tissue-selectivity mechanism, because the ADSS1/ADSS2 duplication is vertebrate-specific.

<i class="fa-solid fa-scale-balanced"></i> **Contested.**

7. Reduced TCA anaplerosis from fumarate as a downstream mechanism. Human AMPD1-deficient subjects show no anaplerotic deficit ([PMID: 11410643](https://pubmed.ncbi.nlm.nih.gov/11410643/)), while mouse and rat exit-side blockade of the cycle impairs force and aerobic metabolism ([PMID: 6480832](https://pubmed.ncbi.nlm.nih.gov/6480832/), [PMID: 3777158](https://pubmed.ncbi.nlm.nih.gov/3777158/)). The block position differs between the two designs, and ADSS1 loss matches the animal design.

<i class="fa-solid fa-circle-question"></i> **Open prediction generated by this work.**

8. AMPD1 p.Gln12Ter (rs17602729) modifies ADSS1 myopathy severity, most likely protectively. It is carried by 23.4% of Europeans but by effectively none of the roughly 93 East Asian patients in whom the natural history was described.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The evidence base is small. The largest cohort is 30 patients, the deepest phenotyping study has 5, the 31P-MRS study has 3, and the open trial plans to enrol 2. No survival analysis, no validated quality-of-life instrument score, no longitudinal natural history study, and no genotype-phenotype correlation study exist. The published natural history is almost entirely East Asian, which limits generalisation and, as Finding 9 shows, systematically excludes the commonest candidate modifier allele.

Several analyses here are computational projections rather than measurements. The Hardy-Weinberg prevalence estimate assumes random mating, complete penetrance and accurate gnomAD allele frequencies, and the c.919del frequency in particular may be inflated by homopolymer alignment error. Two gnomAD call sets gave founder allele frequencies differing by a factor of up to 25 (Finding 1), so the projected prevalence has a wide bound: one biallelic individual in 94,095 on the conservative frequencies and one in 23,462 on the higher ones. The structural distances come from an AlphaFold model; no experimental PDB entry for human ADSS1 exists. The ortholog alignments used a simple global alignment rather than a profile method. The AMPD1 modifier prediction has no direct supporting observation in an ADSS1 patient.

Information was unavailable for: epigenetic mechanisms, metabolomic and lipidomic signatures, single-cell and spatial transcriptomic data, functional genomics screens, formal survival and mortality statistics, quality-of-life instrument scores, ICD-10, ICD-11 and MeSH coding, and any naturally occurring animal disease.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Genotype rs17602729 in every non-East-Asian ADSS1 patient.** This costs one assay, tests the entrance step of the causal chain directly, and would be the first evidence for or against a modifier in this disease. Roughly one in four European patients should carry a null.

<i class="fa-solid fa-dna"></i> **Run targeted founder-allele genotyping in Korean and Japanese patients labelled with unclassified distal myopathy, nemaline myopathy or idiopathic hyperCKemia.** The predicted yield is 18 to 20 times the current diagnosis rate, and the first interventional trial is now open to receive them.

<i class="fa-solid fa-book-open"></i> **Expand the HPO annotation for OMIM:617030** beyond the 12 terms derived from four patients in 2016, using the frequencies tabulated in section 3. Without this, phenotype-driven gene prioritisation tools will keep missing the diagnosis in patients with cardiomyopathy or respiratory failure.

<i class="fa-solid fa-flask"></i> **Build a conditional and a muscle-specific *Adss1* allele** to separate developmental from adult-onset contributions, since the constitutive knockout shows only subtle motor deficits.

<i class="fa-solid fa-vial"></i> **Measure the adenine nucleotide efflux route (inosine, hypoxanthine, urate) in patient plasma** before and after a standardised exercise challenge. This converts step 5 of the causal chain from inferred to demonstrated and would supply a cheap, blood-based pharmacodynamic marker for the adenylosuccinic acid trial.

<i class="fa-solid fa-chart-line"></i> **Pair quantitative muscle MRI fat fraction with 31P-MRS longitudinally** in the same patients, to establish whether imaging fat fraction or ATP recovery kinetics changes first. The trial endpoints depend on knowing which moves earlier.

<i class="fa-solid fa-scale-balanced"></i> **Measure muscle fumarate, malate and TCA intermediates in the *Adss1* knockout mouse** at rest and after contraction, to settle the step 7 conflict between the human AMPD1 data and the animal ADSL-blockade data.

---

## Evidence sources by type

**Human clinical:** PMIDs 26506222 (n = 4), 28268051 (4 of 12), 30853170 (4 vs 3 transcriptome), 32331917 (non-Korean), 32646962 (n = 63), 34635388 (autopsy, n = 1), 37682022 (EIM, 3 vs 3), 38229919 (n = 6, India), 39587920 (asymptomatic homozygote), 40302423 (autopsy, n = 2), 40994431 (n = 31 INQoL), 41973717 (n = 30), 42023707 (5 vs 5), 42822393 (31P-MRS, 3 vs 5), 11410643 (human AMPD1 physiology).

**Model organism:** PMIDs 41263703 and 41256550 (Adss1 knockout mouse), 26506222 (zebrafish knockdown), 31980663 (adenylosuccinic acid in mdx), 36107988 (AMPD1 knockdown in mouse muscle), 6480832 and 3777158 (purine nucleotide cycle blockade in mouse and rat), 42981851 (yeast, nematode, human cell and mouse models; gene replacement).

**In vitro:** PMIDs 26506222 (enzyme activity of the founder alleles), 6486798 (purine nucleotide cycle enzyme kinetics).

**Computational, performed in this investigation:** gnomAD v4 constraint and per-population allele frequencies; GTEx v8 paralogue expression and Tau specificity; AlphaFold AF-Q8N142-F1-v6 distance mapping; UniProt feature annotation; 11-ortholog alignment and conservation statistics; Alliance of Genome Resources orthology; Hardy-Weinberg prevalence projection; ClinVar variant classification tally; ClinicalTrials.gov API v2 query; EBI OLS4 and Orphanet API identifier resolution; KEGG, Reactome and QuickGO pathway and ontology annotation.


## Artifacts

- [OpenScientist final report](ADSS1_Myopathy-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](ADSS1_Myopathy-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 2](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](ADSS1_Myopathy-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 26 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 77 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 14 |
| Terms whose name was checked | 28 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 15 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0002600` (2 mentions) - the report calls it "clinical sign"; HP calls it **Hyporeflexia of lower limbs**
- `HP:0008180` (2 mentions) - the report calls it "laboratory"; HP calls it **Mildly elevated creatine kinase**
- `HP:0003555` (2 mentions) - the report calls it "histology"; HP calls it **Muscle fiber splitting**
- `HP:0003805` (2 mentions) - the report calls it "histology"; HP calls it **Rimmed vacuoles**
- `HP:0001639` (2 mentions) - the report calls it "clinical sign"; HP calls it **Hypertrophic cardiomyopathy**
- `HP:0002015` (2 mentions) - the report calls it "symptom"; HP calls it **Dysphagia**
- `HP:0003798` (2 mentions) - the report calls it "histology"; HP calls it **Nemaline bodies**
- `HP:0003701` (2 mentions) - the report calls it "clinical sign"; HP calls it **Proximal muscle weakness**
- `HP:0000508` (2 mentions) - the report calls it "physical"; HP calls it **Ptosis**
- `HP:0003394` (2 mentions) - the report calls it "symptom"; HP calls it **Muscle spasm**
- `HP:0002460` (1 mention) - the report calls it "clinical sign"; HP calls it **Distal muscle weakness**
- `HP:0003546` (1 mention) - the report calls it "symptom"; HP calls it **Exercise intolerance**
- `HP:0001288` (1 mention) - the report calls it "clinical sign"; HP calls it **Gait disturbance**
- `HP:0001260` (1 mention) - the report calls it "clinical sign"; HP calls it **Dysarthria**
- `HP:0003557` (1 mention) - the report calls it "histology"; HP calls it **Increased variability in muscle fiber diameter**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0009048` (1 mention), reported as "clinical sign" - HP does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:559292` (1 mention) - the report calls it "Saccharomyces cerevisiae"; NCBITaxon calls it **Saccharomyces cerevisiae S288C**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `RHEA`, `MGI`, `RGD`, `SGD`, `ORPHA`.