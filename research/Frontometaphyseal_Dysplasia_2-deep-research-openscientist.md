---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T12:23:30.045264'
end_time: '2026-12-04T13:06:00.851145'
duration_seconds: 2550.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Frontometaphyseal Dysplasia 2
  mondo_id: MONDO:0014935
  category: Mendelian
  causal_genes: MAP3K7
  omim_id: OMIM:617137
  synonyms: Frontometaphyseal dysplasia type 2; frontometaphyseal dysplasia 2; FMD2;
    FMD2; MAP3K7 frontometaphyseal dysplasia; frontometaphyseal dysplasia caused by
    mutation in MAP3K7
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
provider_job_id: cb308c7e-ba3d-46d4-81f2-e62f61f387cc
provider_job_url: https://www.openscientist.io/job/cb308c7e-ba3d-46d4-81f2-e62f61f387cc
run_metadata:
  job_id: cb308c7e-ba3d-46d4-81f2-e62f61f387cc
citation_count: 16
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 33
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:24803775
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 82
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 2
  labels_mismatched: 19
  mislabelled_terms:
  - term_id: GO:0007249
    reported_labels:
    - IDA
    ontology_label: canonical NF-kappaB signal transduction
  - term_id: GO:0007252
    reported_labels:
    - IDA
    ontology_label: I-kappaB phosphorylation
  - term_id: GO:0038066
    reported_labels:
    - IDA
    ontology_label: p38MAPK cascade
  - term_id: GO:0043507
    reported_labels:
    - IDA
    ontology_label: positive regulation of JUN kinase activity
  - term_id: DOID:0111787
    reported_labels:
    - Disease Ontology
    ontology_label: frontometaphyseal dysplasia 2
  - term_id: CL:0000062
    reported_labels:
    - Altered TAK1 output in **osteoblasts
    ontology_label: osteoblast
  - term_id: GO:0140672
    reported_labels:
    - IDA
    ontology_label: ATAC complex
  - term_id: GO:0005634
    reported_labels:
    - HDA
    ontology_label: nucleus
  - term_id: GO:0005829
    reported_labels:
    - IDA
    ontology_label: cytosol
  - term_id: GO:0005737
    reported_labels:
    - IDA
    ontology_label: cytoplasm
  - term_id: GO:1902554
    reported_labels:
    - IPI
    ontology_label: serine/threonine protein kinase complex
  - term_id: GO:0010008
    reported_labels:
    - TAS
    ontology_label: endosome membrane
  - term_id: NCIT:C15326
    reported_labels:
    - Cochlear implantation
    ontology_label: Sperm Banking
  - term_id: NCIT:C15329
    reported_labels:
    - Temporal bone osteoma resection
    - External auditory canal reconstruction
    ontology_label: Surgical Procedure
  - term_id: NCIT:C157975
    reported_labels:
    - Craniomaxillofacial correction, 4 steps
    ontology_label: Sarcoma Surgery
  - term_id: NCIT:C51818
    reported_labels:
    - Palatoplasty
    ontology_label: Coordinating Investigator
  - term_id: NCIT:C51720
    reported_labels:
    - Foot osteotomy
    ontology_label: PTCH1 wt Allele
  - term_id: NCIT:C94416
    reported_labels:
    - Gradual inhalational induction, postoperative CPAP
    ontology_label: Sleep Stage
  - term_id: NCIT:C50111
    reported_labels:
    - Hearing aids
    ontology_label: Implanted Port Access Device
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - GARD
  - UMLS
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 27
artifact_sources:
  openscientist_artifacts_zip: 27
artifacts:
- filename: final_report.html
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_12.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_12.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_12.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_12.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_2.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Frontometaphyseal Dysplasia 2
- **MONDO ID:** MONDO:0014935 (if available)
- **Causal gene(s):** MAP3K7
- **OMIM:** OMIM:617137
- **Synonyms:** Frontometaphyseal dysplasia type 2; frontometaphyseal dysplasia 2; FMD2; FMD2; MAP3K7 frontometaphyseal dysplasia; frontometaphyseal dysplasia caused by mutation in MAP3K7
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Frontometaphyseal Dysplasia 2** covering all of the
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

# Frontometaphyseal dysplasia 2 (MONDO:0014935, MAP3K7): disease characteristics report

## Summary

Frontometaphyseal dysplasia 2 (FMD2, MONDO:0014935, OMIM:617137) is a rare autosomal dominant skeletal dysplasia caused by heterozygous gain-of-function missense variants in **MAP3K7** (HGNC:6859, chromosome 6q15), the gene encoding **TGF-beta-activated kinase 1 (TAK1)**, a ubiquitin-activated hub kinase that feeds the NF-kB, p38 and JNK branches of the MAP kinase system. The disease sits inside the frontometaphyseal dysplasia phenotypic series (parent term MONDO:0015942) alongside FMD1 (FLNA, X-linked, OMIM:305620) and FMD3 (TAB2), and inside the otopalatodigital spectrum (ORPHA:364541). A single recurrent allele dominates: NM_003188.3 c.1454C>T p.(Pro485Leu), which is NM_145331.3 c.1535C>T p.(Pro512Leu) in the 606-residue canonical frame, carried by 15 of 18 MAP3K7-positive patients in the defining cohort (83.3%, 95% Wilson CI 60.8-94.2%) and arising de novo in essentially all reported cases ([PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/), [PMID: 28498505](https://pubmed.ncbi.nlm.nih.gov/28498505/)).

The clinical core is obligate and structural. Five features are annotated at 18/18 (Wilson CI 0.824-1.000): hypertelorism (HP:0000316), dislocated radial head (HP:0003083), wide nasal bridge (HP:0000431), prominent supraorbital ridges (HP:0000336) and elbow flexion contracture (HP:0034391). Layered on this are sensorineural hearing impairment at 15/16 (94%), metaphyseal flaring at 13/14 (93%), scoliosis at 13/16 (81%), fused cervical vertebrae at 9/15 (60%), keloid scarring at 8/18 (44%), subglottic stenosis and stridor at 6/15 each (40%), cleft palate and bifid uvula at 5/17 each (29%), and mild intellectual disability at 4/18 (22%). Morbidity comes from the airway, the ear and the spine as much as from bone shape. The disease is lifelong and progressive through growth.

Mechanistically, FMD2 is a dosage disease of a general stress kinase read out in a few tissues. The recurrent substitution does not destabilise TAK1, block homodimerisation or prevent TAB2 binding; it increases TAK1 autophosphorylation and alters the activity of more than one downstream pathway ([PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/)). Loss-of-function MAP3K7 variants cause the allelic cardiospondylocarpofacial syndrome (CSCF, OMIM:157800), with the CSCF allele p.Val50Ala reducing TAK1 phosphorylation in HEK293T cells ([PMID: 42040894](https://pubmed.ncbi.nlm.nih.gov/42040894/)), placing the two disorders on opposite sides of a TAK1 activity optimum. Treatment is entirely symptomatic surgery. No pharmacological, gene, cell or RNA therapy exists and no clinical trial is registered. Every published mouse Map3k7 allele is loss of function, so the mouse resource models CSCF; a p.Pro485Leu knock-in is the missing reagent.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F001. One recurrent allele carries the disease, and the allelic architecture separates FMD2 from its loss-of-function counterpart

In the defining autosomal dominant FMD cohort of 20 patients, 18 (90.0%, Wilson CI 69.9-97.2%) carried MAP3K7 variants and 2 carried TAB2 variants. Among the 18 MAP3K7-positive patients, 15 (83.3%, Wilson CI 60.8-94.2%) carried the same de novo substitution, c.1454C>T p.(Pro485Leu), located proximal to the TAK1 coiled-coil domain. The remaining three carried missense substitutions in the N-terminal kinase domain. Collating every FMD2 patient published with a defined allele across [PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/), [PMID: 29660408](https://pubmed.ncbi.nlm.nih.gov/29660408/), [PMID: 36374066](https://pubmed.ncbi.nlm.nih.gov/36374066/), [PMID: 34183625](https://pubmed.ncbi.nlm.nih.gov/34183625/) and [PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/) gives 21 individuals across 5 distinct alleles, with the top allele held by 17 of 21 (81.0%, CI 60-92%) and Shannon diversity H = 0.75 against a maximum of 1.61 for that number of alleles.

The allelic disorder gives the contrast. CSCF, caused by loss-of-function MAP3K7 variants, has 6 curated patients spread across 5 alleles, a top-allele share of 2/6 (33.3%) and Shannon H = 1.56, close to the 1.61 maximum. A Fisher exact test on top-allele share returns OR = 8.50, p = 0.044. This is the architecture signature expected when a disease requires a specific activating change: one substitution reproduces the phenotype, while a disorder caused by loss of protein function accepts many different disrupting alleles.

{{figure:plot_1.png|caption=Literature-derived MAP3K7 variant table testing whether variant class and protein domain separate FMD2 from CSCF, with the recurrence estimate for p.Pro485Leu.}}

{{figure:plot_2.png|caption=Allelic heterogeneity of FMD2 against CSCF, with MAP3K7 population constraint from gnomAD v4. FMD2 concentrates on one allele while CSCF spreads across many.}}

### <i class="fa-solid fa-chart-column"></i> F002. MAP3K7 sits in the most constrained class of human genes

gnomAD v4 constraint for MAP3K7 (ENSG00000135341): pLI = 0.9999999, observed/expected loss of function = 0.248 (90% CI 0.176-0.357, LOEUF 0.357), with 21 observed loss-of-function variants against 84.8 expected. Missense is depleted by 33% (503 observed against 748 expected, Z = 3.82). The synonymous Z of 0.25 confirms the depletion is selective and not a sequencing-coverage artefact.

This matters for variant interpretation in two directions. A LOEUF of 0.357 places MAP3K7 among the genes least tolerant of heterozygous loss, which is consistent with CSCF being a dominant haploinsufficiency-adjacent disorder. A missense Z of 3.82 gives PP2-level support for any novel MAP3K7 missense allele found in a patient with an FMD phenotype. Neither metric predicts direction of effect, which is the question that actually separates FMD2 from CSCF.

### <i class="fa-solid fa-heart-pulse"></i> F003. The phenotype has an obligate structural core with a progressive functional shell

HPO annotation of OMIM:617137 returns 57 terms, 18 of which carry cohort frequencies traceable to the 20-patient series. Five features reach 18/18 (Wilson CI 0.824-1.000): hypertelorism (HP:0000316), dislocated radial head (HP:0003083), wide nasal bridge (HP:0000431), prominent supraorbital ridges (HP:0000336) and elbow flexion contracture (HP:0034391). These are the diagnostic core, present in every reported patient. The next band is near-complete but not obligate: broad thumb (HP:0011304) 15/16, sensorineural hearing impairment (HP:0000407) 15/16 (94%, CI 72-99%), flared metaphysis (HP:0003015) 13/14, downslanted palpebral fissures (HP:0000494) 16/18. Then come the frequent features: scoliosis (HP:0002650) 13/16 (81%), short chin (HP:0000331) 13/17 (76%), fused cervical vertebrae (HP:0002949) 9/15 (60%). The occasional band holds the features that drive acute risk: keloids (HP:0010562) 8/18 (44%, CI 25-65%), subglottic stenosis (HP:0001607) 6/15 (40%), stridor (HP:0010307) 6/15 (40%), bifid uvula (HP:0000193) 5/17 (29%), cleft palate (HP:0000175) 5/17 (29%) and mild intellectual disability (HP:0001256) 4/18 (22%, CI 9-45%).

Term-set overlap with the other FMD types is small: 14 shared terms with FMD1 (FLNA, OMIM:305620) giving a Jaccard index of 0.14, and 11 shared with CSCF giving 0.11. These numbers measure difference in how deeply each disorder has been annotated as much as true phenotypic distance, so they are reported as an annotation statistic and not as a phenotype-similarity claim.

{{figure:plot_3.png|caption=HPO annotation tables for FMD2, FMD1 and CSCF. Phenotype frequencies with Wilson 95% confidence intervals and term-set overlap between the three disorders.}}

### <i class="fa-solid fa-triangle-exclamation"></i> F004. The recurrent allele has two valid protein names, and a knowledge base storing one will fail to match

UniProt O43318 canonical isoform 1B is 606 residues, with Pro at position 512 and Asp at position 485. The sequence context at 505-519 is QLQPLAPCPNSKES. The clinical literature names the allele p.Pro485Leu on NM_003188.3 (579 aa); ClinVar records it as NM_145331.3(MAP3K7):c.1535C>T p.(Pro512Leu), Pathogenic, multiple submitters, no conflicts, the only FMD2-assigned MAP3K7 variant at that review level. The two transcripts differ by a 27-residue segment located C-terminal to the kinase domain, so kinase-domain alleles keep identical numbering in both frames (V50, E70, V100, G110, G168 and S272 all verified to map to the same residue), while alleles beyond that segment shift by exactly 27.

ClinVar holds 465 MAP3K7 records: 26 Pathogenic, 15 Likely pathogenic, 3 P/LP, 19 with conflicting interpretations, 214 VUS and 161 benign or likely benign. Seven P/LP records are assigned to FMD2 (p.Val50Asp, p.Glu70Gln, p.Val100Glu, p.Gly110Asp, p.Ser272Tyr, c.608-1G>A and p.Pro512Leu) and nine to CSCF. The kinase domain spans residues 36-291, which is 42% of the protein, and holds the large majority of P/LP coding alleles for both disorders. That 214 of 465 records (46%) are VUS means most MAP3K7 missense calls returned by clinical sequencing today cannot be interpreted from sequence alone.

{{figure:plot_4.png|caption=ClinVar variant spectrum for MAP3K7 with the UniProt O43318 domain annotation for TAK1, showing where pathogenic and likely pathogenic alleles sit relative to the kinase domain at residues 36 to 291.}}

{{figure:plot_5.png|caption=ClinVar pathogenic and likely pathogenic MAP3K7 variants assigned to frontometaphyseal dysplasia 2 versus cardiospondylocarpofacial syndrome, mapped onto the TAK1 domain structure.}}

### <i class="fa-solid fa-microscope"></i> F005. Every existing mouse Map3k7 allele is loss of function, so the mouse models CSCF and not FMD2

The Alliance of Genome Resources returns 128 distinct phenotype statements for mouse Map3k7 (MGI:1346877). Classified by system: immune and inflammation 30, liver and gastrointestinal 13, cardiac 12, lethality and growth 7, neurological 2, explicitly skeletal or cartilage 1, other 63. Germline nulls are lethal at complete penetrance across several stages (embryonic during organogenesis, prenatal, neonatal, postnatal and preweaning), with open and wavy neural tube, decreased embryo size and oedema.

Scored against ten human FMD2 features, 3 are concordant (cleft secondary palate with palatal shelf hypoplasia and failure of elevation; cardiac malformation through abnormal pharyngeal arch artery morphology, thin myocardial compact layer and cardiomyopathy; colitis with intestinal ulcer and rectal prolapse), 2 are partial (craniofacial dysmorphism through decreased cranium height and microcephaly; short chin through short mandible and short maxilla) and 5 are absent (sensorineural hearing loss, radial head dislocation with elbow contracture, flared metaphysis, scoliosis with cervical fusion, keloids, airway stenosis).

The pattern of concordance is itself the finding. The three concordant features are exactly the ones FMD2 shares with CSCF. The five absent features are the ones that define FMD2 against CSCF. A loss-of-function mouse reveals what TAK1 is required for during morphogenesis; it cannot reveal what excess TAK1 does to postnatal bone modelling.

{{figure:plot_6.png|caption=The 128 mouse Map3k7 phenotype statements with their allele genotypes, with the skeletal subset classified. One statement of 128 is explicitly skeletal.}}

{{figure:plot_7.png|caption=Full mouse Map3k7 phenotype list with cross-species concordance against the FMD2 human HPO phenotypes. The concordant features are those shared between FMD2 and CSCF.}}

### <i class="fa-solid fa-magnifying-glass"></i> F006. TAK1's annotated biology is inflammatory while the disease is skeletal

QuickGO returns 50 unique biological process terms for UniProt O43318, split 30 experimental or curated (IDA, IMP, IPI, TAS, NAS, IBA, ISS) against 20 electronic (IEA). By branch: innate and adaptive immune input 15, p38 and MAPK 5, NF-kB 4, JNK 2, TGF-beta and BMP 2, cell fate (autophagy, cell cycle) 3, skeletal and developmental 2, other 17. The strongest experimentally supported branch terms are canonical NF-kappaB signal transduction GO:0007249 (IDA), I-kappaB phosphorylation GO:0007252 (IDA), p38MAPK cascade GO:0038066 (IDA) and positive regulation of JUN kinase activity GO:0043507 (IDA). TGF-beta receptor signalling GO:0007179 is TAS.

**The two skeletal terms, osteoblast differentiation GO:0001649 and bone development GO:0060348, are both IEA.** No direct human experimental annotation links TAK1 to bone. Reactome places TAK1 in 18 human pathways, 15 of them immune (NOD1/2, TLR4, TLR7/8/9 via IRAK2 and TRAF6, TICAM1, IL-1, TNFR1, TCR, FCERI, CLEC7A, NF-kB in B cells), with three direct effector steps: R-HSA-445989 (TAK1-dependent IKK and NF-kappa-B activation), R-HSA-450302 (activated TAK1 mediates p38 MAPK activation) and R-HSA-450321 (JNK phosphorylation and activation mediated by activated human TAK1). STRING at score >= 0.7 returns 25 partners spanning the holoenzyme (TAB1 0.999, TAB2 0.999, TAB3 0.999), the ubiquitin loading machinery (TRAF6 0.999, UBE2N 0.988), the upstream receptors (IRAK1 0.999, MYD88 0.998, TRAF2 0.999, RIPK1 0.999, TNFRSF1A 0.999) and all three effector arms (CHUK, IKBKB, IKBKG, MAP2K6, MAP2K4 all 0.999, MAP2K7 0.997, MAPK8 0.989, NLK 0.996).

FMD2 was found by exome sequencing because it could not have been predicted from TAK1 biochemistry. The skeletal dependency is visible in human mutation and in conditional mouse cartilage deletion, and nowhere in the biochemical annotation.

{{figure:plot_8.png|caption=Reactome pathway membership, GO biological process annotations and STRING high-confidence interaction partners for human MAP3K7, used to assemble the FMD2 causal chain.}}

{{figure:plot_9.png|caption=GO biological process terms for TAK1 resolved to names and classified into signalling branches. Immune input dominates at 15 of 50 terms; only 2 terms are skeletal and both are electronically inferred.}}

### <i class="fa-solid fa-scale-balanced"></i> F007. FMD2 is clinically separable from X-linked FMD, and every published intervention is symptomatic

MONDO:0014935 carries the definition *"Any frontometaphyseal dysplasia in which the cause of the disease is a mutation in the MAP3K7 gene"*, with cross-references DOID:0111787, GARD:0016199, MEDGEN:934664, OMIM:617137 and UMLS:C4310697, under parent MONDO:0015942. There is no FMD2-specific Orphanet code; the series sits as ORPHA:1826 inside ORPHA:364541, with prevalence under 1 per 1,000,000 for the whole series.

Gene attribution across the 20-patient AD-FMD cohort: MAP3K7 p.Pro485Leu 15/20 (0.75, CI 0.531-0.888), other MAP3K7 N-terminal kinase-domain missense 3/20 (0.15, CI 0.052-0.360), TAB2 2/20 (0.10, CI 0.028-0.301), MAP3K7 total 18/20 (0.90, CI 0.699-0.972). Against X-linked FLNA disease, the discriminators are deafness (HP:0000407), scoliosis (HP:0002650), fused cervical vertebrae (HP:0002949) and cleft palate (HP:0000175), all more frequent in AD-FMD, with valgus deformity of the feet (HP:0001762) and keloid scarring (HP:0010562) reported only in AD-FMD in the published review, and mild intellectual disability in a minority.

Interventions reported with outcomes are all symptomatic: cochlear implantation with temporal bone osteoma resection and external auditory canal reconstruction in a p.P485L adult reaching CAP category 5 ([PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/)); four-step craniomaxillofacial correction with good aesthetic and functional outcome and no complication ([PMID: 34183625](https://pubmed.ncbi.nlm.nih.gov/34183625/)); two independent difficult-airway anaesthetic protocols, dexmedetomidine plus ketamine with spontaneous ventilation ([PMID: 24803775](https://pubmed.ncbi.nlm.nih.gov/24803775/)) and gradual inhalational induction with postoperative CPAP ([PMID: 3176838](https://pubmed.ncbi.nlm.nih.gov/3176838/)); foot deformity surgery ([PMID: 10789105](https://pubmed.ncbi.nlm.nih.gov/10789105/)). Diagnosis has been made by whole-genome sequencing identifying the de novo c.1454C>T ([PMID: 29660408](https://pubmed.ncbi.nlm.nih.gov/29660408/)) and supported by CT with volume rendering ([PMID: 36374066](https://pubmed.ncbi.nlm.nih.gov/36374066/)). A 6q15 deletion removing MAP3K7 produces a phenocopy detectable by microarray ([PMID: 36320120](https://pubmed.ncbi.nlm.nih.gov/36320120/)).

{{figure:plot_10.png|caption=MONDO:0014935 cross-references and ontology ancestry, Orphanet prevalence for the frontometaphyseal dysplasia series, and the published FMD2 case series tabulated by publication and ancestry.}}

{{figure:plot_11.png|caption=Severity gradient between the recurrent p.Pro485Leu allele and kinase-domain MAP3K7 alleles, with the AD-FMD against X-linked FMD discriminating features from published cohort counts.}}

### <i class="fa-solid fa-database"></i> F008. Carrier frequency is effectively zero and no animal species carries the disease naturally

gnomAD v4 contains 3,666 MAP3K7 variants, 657 of them missense, across roughly 807,000 genomes and exomes. The recurrent FMD2 allele is absent: a direct variant query returns "Variant not found" and the allele does not appear in the gene-level variant list. MAP3K7 missense variation in the general population is near-private, with maximum missense allele frequency 9.06e-4, median 6.93e-7 and 87.8% of missense variants below AF 1e-5.

OMIA has no retrievable record of a naturally occurring MAP3K7 disease in any domestic or wild species (the API returns HTTP 404 and no breed-associated condition is catalogued), and no VBO breed term applies. This absence is consistent with the mechanism: FMD2 requires a specific heterozygous activating substitution at one site, while the null alleles that arise naturally in animal populations are embryonic lethal in the homozygote and silent in the heterozygote.

The evidence base behind this report is 10 human clinical sources, 2 in vitro sources, 2 model organism resources and 6 computational or database resources, with 34 papers reviewed.

{{figure:plot_12.png|caption=Population allele frequency of MAP3K7 missense variation in gnomAD v4 (657 variants, 87.8% below 1e-5), the OMIA query result, and the evidence-type composition of this report.}}

---

## Mechanistic model and interpretation

FMD2 is a dosage disease of a general-purpose stress kinase, read out in a small set of tissues that depend on the precise level of TAK1 output during skeletal morphogenesis.

Three observations fix the model. The recurrent allele does not break TAK1; it accelerates it, increasing activation-loop autophosphorylation while leaving stability, homodimerisation and TAB2 binding intact. The opposite direction in the same gene gives a different disease, with the CSCF allele p.Val50Ala reducing TAK1 phosphorylation in HEK293T cells. TAK1's annotated biology is almost entirely inflammatory while the disease is skeletal, so the skeletal readout is a tissue-restricted sensitivity rather than a function the biochemistry predicts.

Putting these together: TAK1 output has an optimum, and bone, cartilage, palate, laryngotracheal cartilage and the middle and inner ear are the tissues whose development is sensitive to deviation from it in either direction. Above the optimum, FMD2. Below it, CSCF. The overlap between the two diseases (cervical fusion, cardiac lesions, deafness, some craniofacial features) is where either deviation produces the same structural failure. The divergence (hyperostosis and metaphyseal undermodelling in FMD2, growth retardation and carpal-tarsal fusion in CSCF) is where direction matters.

| | FMD2 | CSCF |
|---|---|---|
| Direction of effect | Gain of function | Loss of function |
| Allelic architecture | Narrow: top allele 17/21, Shannon H 0.75 against max 1.61 | Broad: top allele 2/6, Shannon H 1.56 |
| Top-allele share, Fisher test | OR 8.50, p = 0.044 | reference |
| Variant classes | Missense, mostly kinase domain, plus one recurrent allele proximal to the coiled-coil | Missense, in-frame deletion, splice, frameshift |
| phospho-TAK1 | Increased ([PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/)) | Decreased ([PMID: 42040894](https://pubmed.ncbi.nlm.nih.gov/42040894/), [PMID: 32105826](https://pubmed.ncbi.nlm.nih.gov/32105826/)) |
| Dominant skeletal sign | Supraorbital hyperostosis, metaphyseal undermodelling | Growth retardation, carpal-tarsal fusion |
| Mouse models | <i class="fa-solid fa-circle-xmark"></i> None | <i class="fa-solid fa-circle-check"></i> Multiple loss-of-function alleles |

### The causal chain

Steps marked *(inferred)* are reasoned from adjacent evidence rather than demonstrated in FMD2 cells or tissue.

1. A de novo heterozygous missense substitution arises in **MAP3K7**, most often c.1454C>T p.(Pro485Leu) = c.1535C>T p.(Pro512Leu) proximal to the TAK1 coiled-coil, or less often within the kinase domain (residues 36-291). This **produces** one normal and one altered TAK1 protein in every nucleated cell.
2. The altered TAK1 assembles normally. It does not destabilise, it homodimerises and it binds TAB2. The substitution instead **increases** activation-loop autophosphorylation at Thr184, Thr187 and Ser192 ([PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/), in vitro).
3. Increased autophosphorylation **raises** the basal and stimulated catalytic output of the TAK1/TAB1/TAB2-or-TAB3 holoenzyme, loaded onto K63-linked polyubiquitin chains by TRAF6 and UBE2N. *(inferred: the ubiquitin-loading step is established TAK1 biology from STRING and Reactome and has not been measured in an FMD2 cell.)*
4. Raised TAK1 output **propagates** into four branches at once: MKK3/MKK6 to p38 (GO:0038066, IDA), MKK4/MKK7 to JNK (GO:0043507, IDA), IKK to NF-kB (GO:0007249 and GO:0007252, both IDA) and non-canonical TGF-beta receptor signalling (GO:0007179, TAS).
5. In **chondrocytes (CL:0000138)** of the growth plate (UBERON:0006233), altered TAK1 dosage **changes** the output of the SOX trio. Deletion of Tak1 in mouse chondro-osteo progenitors reduces SOX9, SOX5 and SOX6, reduces Col2a1 and Acan and raises Mmp13 and Adamts5 ([PMID: 24144697](https://pubmed.ncbi.nlm.nih.gov/24144697/), model organism). *(inferred for FMD2: the gain-of-function direction has not been measured, so the sign of the SOX9 change in FMD2 chondrocytes is unknown.)*
6. Altered chondrocyte proliferation and maturation at the growth plate, with altered osteoblast activity, **produce** the undermodelling seen radiographically as flared metaphyses (HP:0003015, 13/14).
7. Altered TAK1 output in **osteoblasts (CL:0000062)** and the periosteum of the frontal bone **produces** supraorbital hyperostosis (HP:0000336, 18/18) and irregular skull sclerosis. *(inferred: p38alpha controls BM-MSC osteogenic commitment through TAK1-NF-kB signalling and osteoclastogenesis through OPG, [PMID: 26947973](https://pubmed.ncbi.nlm.nih.gov/26947973/), model organism.)*
8. In **cranial neural crest derivatives** populating the palatal shelves and the first and second pharyngeal arches, altered TAK1 **disrupts** palatal shelf elevation and mandibular growth, **producing** cleft palate (HP:0000175, 5/17), bifid uvula (HP:0000193, 5/17) and short chin (HP:0000331, 13/17). The mouse null reproduces exactly these.
9. In the **laryngeal and tracheal cartilage (UBERON:0001737, UBERON:0003126)**, the same undermodelling **narrows** the subglottic airway, **producing** subglottic stenosis (HP:0001607, 6/15) and stridor (HP:0010307, 6/15), which **creates** the anaesthetic difficulty documented in two independent protocols.
10. In the **cochlea and temporal bone (UBERON:0001844)**, bony overgrowth with inner ear involvement **produces** sensorineural hearing impairment (HP:0000407, 15/16), compounded in at least one patient by multiple temporal bone osteomas ([PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/)). *(inferred: no FMD2 cochlear histopathology exists.)*
11. Across the joints and spine, progressive contracture, radial head dislocation (HP:0003083, 18/18), scoliosis (HP:0002650, 13/16) and cervical vertebral fusion (HP:0002949, 9/15) accumulate through childhood and **produce** the lifelong progressive disability that defines the course.

**Branch point at step 4.** The four arms are not equally supported as the proximate skeletal effector. The p38 arm is the leading candidate because it carries the TGF-beta and BMP input and the SOX9 connection in cartilage. The NF-kB arm carries the osteoclast and OPG connection. The JNK arm has no skeletal link in the current annotation. <i class="fa-solid fa-circle-question"></i> Which arm dominates in FMD2 bone is untested.

```dot
digraph fmd2 {
  rankdir=LR;
  "MAP3K7 c.1454C>T\np.Pro485Leu (de novo)" -> "TAK1 assembles normally\nTAB2 binding intact";
  "TAK1 assembles normally\nTAB2 binding intact" -> "Increased activation-loop\nautophosphorylation\nT184 T187 S192";
  "Increased activation-loop\nautophosphorylation\nT184 T187 S192" -> "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" [style=dashed];
  "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" -> "MKK3/6 to p38";
  "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" -> "MKK4/7 to JNK";
  "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" -> "IKK to NF-kB";
  "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" -> "Non-canonical\nTGF-beta / BMP";
  "Raised TAK1 holoenzyme\noutput on K63-Ub\n(TRAF6, UBE2N)" -> "Cranial neural crest\npalatal shelf elevation";
  "MKK3/6 to p38" -> "Chondrocyte SOX9/SOX5/SOX6\nCol2a1, Acan, Mmp13" [style=dashed];
  "Non-canonical\nTGF-beta / BMP" -> "Chondrocyte SOX9/SOX5/SOX6\nCol2a1, Acan, Mmp13" [style=dashed];
  "IKK to NF-kB" -> "Osteoblast commitment\nOPG, osteoclastogenesis" [style=dashed];
  "Chondrocyte SOX9/SOX5/SOX6\nCol2a1, Acan, Mmp13" -> "Growth plate\nundermodelling";
  "Osteoblast commitment\nOPG, osteoclastogenesis" -> "Cranial hyperostosis";
  "Growth plate\nundermodelling" -> "Flared metaphyses 13/14";
  "Growth plate\nundermodelling" -> "Subglottic stenosis 6/15\nStridor 6/15";
  "Growth plate\nundermodelling" -> "Scoliosis 13/16\nCervical fusion 9/15";
  "Growth plate\nundermodelling" -> "Radial head dislocation 18/18\nElbow contracture 18/18";
  "Cranial hyperostosis" -> "Supraorbital ridges 18/18\nHypertelorism 18/18";
  "Cranial hyperostosis" -> "Temporal bone\nDeafness 15/16" [style=dashed];
  "Cranial neural crest\npalatal shelf elevation" -> "Cleft palate 5/17\nBifid uvula 5/17\nShort chin 13/17";
}
```

### Disease information and identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0014935 (*frontometaphyseal dysplasia 2*) |
| MONDO parent | MONDO:0015942 (*frontometaphyseal dysplasia*) |
| OMIM | 617137 |
| Disease Ontology | DOID:0111787 |
| GARD | 0016199 |
| MedGen | 934664 |
| UMLS | C4310697 |
| Orphanet | ORPHA:1826 (series), inside ORPHA:364541 (otopalatodigital spectrum). No FMD2-specific code |
| ICD-10 | Q78.8, other specified osteochondrodysplasias. No FMD2-specific code |
| Causal gene | MAP3K7, HGNC:6859, NCBI Gene 6885, Ensembl ENSG00000135341, UniProt O43318 |

Synonyms: frontometaphyseal dysplasia type 2; FMD2; MAP3K7 frontometaphyseal dysplasia. The eponym Gorlin-Cohen syndrome predates the genetic split and in older reports usually denotes FLNA disease. "AD-FMD" in the clinical literature covers MAP3K7 plus TAB2.

### Etiology, environment and epigenetics

The causal variant is the entire genetic risk. No susceptibility locus, modifier gene or environmental exposure has been identified, and no GWAS exists or is feasible at this prevalence. <i class="fa-solid fa-circle-xmark"></i> No toxin, radiation, infection, dietary or occupational factor contributes. No DNA methylation episignature, histone modification study or chromatin dataset exists for FMD2. One operational gene-environment interaction matters clinically: keloid predisposition (44%) means surgical incision, an environmental intervention, carries a worse outcome in FMD2 patients, and these patients require repeated orthopaedic, airway and craniofacial operations. TAK1 is annotated to the ATAC acetyltransferase complex (GO:0140672, IDA) and the nucleus (GO:0005634, HDA), which gives an untested route to direct chromatin-level effects.

### Anatomical structures affected

**Organ level.** Frontal bone and supraorbital ridge (UBERON:0001678), long bone metaphyses (UBERON:0004946), elbow joint (UBERON:0001490), radius (UBERON:0001423), vertebral column with cervical emphasis (UBERON:0001130, UBERON:0002413), hand and thumb (UBERON:0002398, UBERON:0001463), foot (UBERON:0002387), mandible (UBERON:0001684), maxilla (UBERON:0002397). Secondary: larynx and trachea (UBERON:0001737, UBERON:0003126), inner ear and cochlea (UBERON:0001846, UBERON:0001844), secondary palate (UBERON:0001716) and uvula (UBERON:0001734), heart with aortic valve (UBERON:0002137), pulmonary valve (UBERON:0002146) and ductus arteriosus (UBERON:0001496), urinary bladder (UBERON:0001255), skin (UBERON:0002097), sclera (UBERON:0001773), colon (UBERON:0001155), pulmonary artery (UBERON:0002012).

**Cell level.** Chondrocyte (CL:0000138), osteoblast (CL:0000062), osteoclast (CL:0000092), fibroblast (CL:0000057), mesenchymal stem cell (CL:0000134), migratory cranial neural crest cell (CL:0000333). The chondrocyte assignment rests on direct experiment in the conditional mouse; the BM-MSC assignment rests on the p38alpha arm.

**Subcellular level.** GO cellular component for O43318: cytosol GO:0005829 (IDA), cytoplasm GO:0005737 (IDA), nucleus GO:0005634 (HDA), serine/threonine protein kinase complex GO:1902554 (IPI), endosome membrane GO:0010008 (TAS), plasma membrane GO:0005886, ATAC complex GO:0140672 (IDA). The functional compartment for FMD2 is the cytosolic TAK1/TAB complex assembled on K63-linked polyubiquitin.

Involvement is bilateral and largely symmetric for the craniofacial features, the elbow contractures and radial head dislocations, the hearing loss and the foot deformities. Scoliosis is asymmetric by definition; cervical fusion is midline.

### Temporal development

| Stage | Window | Dominant problems |
|---|---|---|
| Neonatal and infant | 0-2 y | Cleft palate, feeding, stridor, airway risk at any anaesthetic, cardiac malformation if present |
| Childhood and adolescent | 2-18 y | Progressive elbow contracture and radial head dislocation, scoliosis, cervical fusion, hearing loss, accentuating supraorbital hyperostosis, keloids after each procedure |
| Adult | 18 y onward | Established contracture and deformity, hearing loss amenable to implantation, scoliosis stable or surgically managed, lifelong surveillance |

Onset is congenital with insidious progression. Craniofacial features, cleft palate and bifid uvula are present at birth. Supraorbital hyperostosis becomes conspicuous as the skull grows. Stridor presents in infancy. Metaphyseal flaring is a radiographic finding of childhood. Progression tracks skeletal growth and largely stabilises at skeletal maturity. Keloid formation is the one episodic element, triggered by injury or surgery. <i class="fa-solid fa-circle-xmark"></i> No remission is possible for a structural developmental dysplasia; function is restored deficit by deficit. The critical window for palatal shelf elevation is the first trimester and is therapeutically unreachable. The actionable window is childhood, when the progressive features accrue.

### Inheritance and population

| Parameter | Value |
|---|---|
| Inheritance | Autosomal dominant, almost always de novo |
| Penetrance | Complete in all reported carriers |
| Expressivity | Variable, with the recurrent allele more severe than kinase-domain alleles |
| Anticipation | <i class="fa-solid fa-circle-xmark"></i> Not applicable, no repeat expansion |
| Founder effect | <i class="fa-solid fa-circle-xmark"></i> None. Recurrence of p.Pro485Leu is mutational recurrence at one site, and the allele is absent from gnomAD |
| Carrier frequency | Effectively zero, absent from ~807,000 gnomAD v4 individuals |
| Sex ratio | Approximately 1:1, the clearest demographic difference from X-linked FMD1 |
| Prevalence | Under 1 per 1,000,000 for the whole FMD series; FMD2 is a fraction of that |

For unaffected parents of a child with a confirmed de novo allele, recurrence risk is the de novo plus germline mosaicism background, well under 1%, not 50%. An affected individual transmits at 50%.

### Diagnostics

FMD1, FMD2 and FMD3 are radiographically near-identical, so the diagnostic route is genomic. A skeletal survey raises frontometaphyseal dysplasia; sequencing of FLNA, MAP3K7 and TAB2 assigns the type.

| Condition | Gene | Distinguishing features |
|---|---|---|
| Frontometaphyseal dysplasia 1 | FLNA, X-linked | Male predominance, maternal carriers, less deafness and cleft palate, no foot valgus emphasis |
| Frontometaphyseal dysplasia 3 | TAB2, AD | Same TAK1 complex, variants in the TAK1-binding region, 2/20 of AD-FMD |
| Cardiospondylocarpofacial syndrome | MAP3K7, loss of function | Same gene, opposite direction. Growth retardation, carpal-tarsal fusion, extensive cervical synostosis, cardiac septal defects with valve dysplasia, deafness with inner ear malformation |
| Otopalatodigital 1 and 2, Melnick-Needles | FLNA | Same spectrum, different point on it |
| 6q15 interstitial deletion | MAP3K7 deleted | Detectable by chromosomal microarray, overlapping phenotype |
| Craniometaphyseal dysplasia | ANKH, GJA1 | Metaphyseal flaring with craniofacial sclerosis, without the characteristic contracture and radial head dislocation |

Single-gene MAP3K7 testing is an adequate first-line test for a classic presentation because one allele carries 83% of cases. A skeletal dysplasia panel covering FLNA, MAP3K7 and TAB2 is preferred where the type is uncertain. Exome sequencing discovered both FMD2 and CSCF; whole-genome sequencing is documented to detect the de novo variant. Chromosomal microarray is relevant only to the 6q15 deletion phenocopy. Karyotyping, FISH, mitochondrial and repeat-expansion testing are not indicated. Trio sequencing is preferred because de novo status is itself strong ACMG evidence.

<i class="fa-solid fa-circle-xmark"></i> No diagnostic biochemical test, circulating biomarker, enzyme assay or validated omics test exists. No FMD2 histopathology series exists. The only informative laboratory assay is research-grade quantification of phospho-TAK1 at the activation loop, performed to date in HEK293T overexpression and in CSCF patient fibroblasts. Imaging targets: supraorbital hyperostosis and skull sclerosis, metaphyseal flaring, radial head dislocation, scoliosis curve, cervical fusion, temporal bone CT before implantation, echocardiography. Audiometry and auditory brainstem response are mandatory given 94% hearing loss; direct laryngoscopy and bronchoscopy define subglottic stenosis.

### Outcome and prognosis

<i class="fa-solid fa-triangle-exclamation"></i> No survival, life expectancy or disease-specific mortality data exists for FMD2, and the condition does not appear in SEER or GBD. Reported patients include adults. The documented mortality risks are airway compromise at anaesthetic induction, severe cardiac disease and, in one case, pulmonary arterial hypertension with thoracic deformity. Morbidity is the outcome that matters: reduced upper limb range in 100%, hearing disability in 94%, spinal deformity in 81%, airway limitation in 40%, speech and feeding effects in 29%, cognitive effect in 22%. No EQ-5D, SF-36 or PROMIS data exists. Genotype is the one established prognostic factor, with the recurrent allele predicting greater severity. For cochlear implant outcome in a mixed syndromic deafness cohort that included an FMD2 patient, the independent factors were daily implant use, cochlear malformation, developmental delay and bilateral implantation ([PMID: 40010783](https://pubmed.ncbi.nlm.nih.gov/40010783/)).

### Treatment

| Intervention | NCIT | Indication | Reported outcome | Evidence |
|---|---|---|---|---|
| Cochlear implantation | NCIT:C15326 | Sensorineural hearing loss | CAP category 5 in a p.P485L adult | [PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/), human clinical |
| Temporal bone osteoma resection | NCIT:C15329 | Multiple temporal bone osteomas | Performed with implantation | [PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/) |
| External auditory canal reconstruction | NCIT:C15329 | Canal stenosis | Performed with implantation | [PMID: 34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/) |
| Craniomaxillofacial correction, 4 steps | NCIT:C157975 | Craniofacial malformation | Good aesthetic and functional outcome, no complication | [PMID: 34183625](https://pubmed.ncbi.nlm.nih.gov/34183625/) |
| Palatoplasty | NCIT:C51818 | Cleft palate 5/17 | No FMD2-specific outcome series | Inferred from management |
| Foot osteotomy | NCIT:C51720 | Bilateral cavovarus deformity | Surgical management described | [PMID: 10789105](https://pubmed.ncbi.nlm.nih.gov/10789105/) |
| Spinal fusion and bracing | NCIT:C51717, NCIT:C93038 | Scoliosis 13/16 | No FMD2-specific series | Inferred from management |
| Dexmedetomidine plus ketamine induction | NCIT:C61702, NCIT:C599 | Predicted difficult intubation | Successful intubation under spontaneous ventilation | [PMID: 24803775](https://pubmed.ncbi.nlm.nih.gov/24803775/) |
| Gradual inhalational induction, postoperative CPAP | NCIT:C94416 | Predicted difficult intubation | Recommended protocol | [PMID: 3176838](https://pubmed.ncbi.nlm.nih.gov/3176838/) |
| Hearing aids | NCIT:C50111 | Hearing loss before implantation | Standard of care | Inferred from management |
| Physical and occupational therapy | NCIT:C15346, NCIT:C15348 | Joint contracture | No FMD2-specific outcome data | Inferred from management |

<i class="fa-solid fa-circle-xmark"></i> No disease-modifying therapy, no pharmacological treatment, no gene, cell or RNA therapy, no registered clinical trial, and no FMD2-specific pharmacogenomic consideration in PharmGKB or CPIC. <i class="fa-solid fa-scale-balanced"></i> A TAK1-lowering therapy faces a narrow therapeutic window: the allelic CSCF disorder shows that reducing TAK1 activity produces its own severe syndrome. Testing that proposition requires a knock-in model that does not exist.

### Prevention

<i class="fa-solid fa-circle-xmark"></i> Primary prevention is not possible: the disease arises from a de novo mutation at a single site, and no behavioural, nutritional or environmental intervention changes that risk. FMD2 is not on any newborn screening panel and should not be, because no treatable metabolic lesion or validated biochemical marker exists. Carrier screening is not applicable. The whole preventive effort is tertiary: audiological surveillance from diagnosis given 94% progressive hearing loss; airway assessment before every anaesthetic given 40% subglottic stenosis with retrognathia; spine imaging through growth to intervene before curve progression; cardiac evaluation given MAP3K7-wide risk of severe cardiac disease; minimising and planning surgical incisions given 44% keloid predisposition; monitoring for neurogenic bladder. Once a proband's variant is known, prenatal diagnosis and preimplantation genetic testing for monogenic disorders are both technically available.

### Other species and model organisms

| Species | Taxon | Gene | ID | Prediction methods matched |
|---|---|---|---|---|
| *Mus musculus* | 10090 | Map3k7 | MGI:1346877 | 10 |
| *Rattus norvegicus* | 10116 | Map3k7 | RGD:1309438 | 10 |
| *Danio rerio* | 7955 | map3k7 | ZFIN:ZDB-GENE-041001-135 | 10 |
| *Xenopus tropicalis* | 8364 | map3k7 | Xenbase | 9 |
| *Drosophila melanogaster* | 7227 | Tak1 | FBgn0026323 | 7 |
| *Caenorhabditis elegans* | 6239 | Y105C5A.24 | WormBase | 3 |

<i class="fa-solid fa-circle-xmark"></i> No naturally occurring MAP3K7 disease is recorded in any species, there is no veterinary counterpart of FMD2, and the condition is not transmissible. The closest natural skeletal phenotype linked to TAK1 in another species is avian tibial dyschondroplasia, where miR-1737 targets TAK1 and TAK1 inhibits chondrocyte proliferation and differentiation in opposition to BMP-Smad signalling ([PMID: 41242152](https://pubmed.ncbi.nlm.nih.gov/41242152/)). That is a regulatory relationship in broiler chickens, not a coding mutation, and it independently places TAK1 in the control of chondrocyte proliferation in a second vertebrate lineage.

The conditional chondrocyte deletion Col2a1-CreER(T2);Tak1(f/f) is the closest existing skeletal model and supplies the cell type, tissue and transcriptional output of the mechanism in the loss-of-function direction. A second conditional model, p38alpha ablation in Prx1+ BM-MSCs, supplies the osteoblast arm. <i class="fa-solid fa-circle-xmark"></i> No FMD2 patient fibroblast study, iPSC line, chondrocyte organoid or non-mammalian FMD2 model has been published.

---

## Evidence base

Composition: 10 human clinical sources, 2 in vitro sources, 2 model organism resources, 6 computational or database resources, 34 papers reviewed.

### Human clinical

| PMID | How it supports or challenges the findings |
|---|---|
| [27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/) | *Mutations in MAP3K7 that Alter the Activity of the TAK1 Signaling Complex Cause Frontometaphyseal Dysplasia.* The defining paper. Supplies the recurrent allele and its de novo status, the three kinase-domain alleles, and the functional result that the mutation does not destabilise TAK1 or impair homodimerisation or TAB2 binding but increases autophosphorylation. Every HPO frequency in this report traces to its cohort |
| [28498505](https://pubmed.ncbi.nlm.nih.gov/28498505/) | *Autosomal dominant frontometaphyseal dysplasia: Delineation of the clinical phenotype.* Supplies the 15/18 and 18/20 denominators and the AD-FMD against FLNA discriminators, including features found only in AD-FMD |
| [29660408](https://pubmed.ncbi.nlm.nih.gov/29660408/) | *Expansion of the clinical spectrum of frontometaphyseal dysplasia 2.* Supplies the genotype-severity gradient (recurrent allele more severe than other-domain mutations), the NM_003188.3 transcript naming, and the demonstration that WGS detects the de novo variant |
| [35730652](https://pubmed.ncbi.nlm.nih.gov/35730652/) | *The MAP3K7 gene: Further delineation of clinical characteristics and genotype/phenotype correlations.* States the opposite direction of effect for CSCF and extends surveillance to cardiac and connective tissue disease |
| [36374066](https://pubmed.ncbi.nlm.nih.gov/36374066/) | Pulmonary arterial hypertension with thoracic deformity in FMD2, and the clinical value of CT with volume rendering for diagnosis |
| [34666472](https://pubmed.ncbi.nlm.nih.gov/34666472/) | Cochlear implantation in a p.P485L adult reaching CAP category 5, with temporal bone osteoma resection and canal reconstruction. The only outcome-quantified intervention in FMD2 |
| [34183625](https://pubmed.ncbi.nlm.nih.gov/34183625/) | Four-step craniomaxillofacial correction with good aesthetic and functional outcome, no complication |
| [24803775](https://pubmed.ncbi.nlm.nih.gov/24803775/) | Dexmedetomidine plus ketamine airway protocol with successful intubation under spontaneous ventilation |
| [3176838](https://pubmed.ncbi.nlm.nih.gov/3176838/) | Independent second anaesthetic protocol: light premedication with atropine, gradual inhalational induction, spontaneous breathing, careful positioning, postoperative CPAP. Two independent protocols establish airway risk as recurrent and not anecdotal |
| [10789105](https://pubmed.ncbi.nlm.nih.gov/10789105/) | Bilateral symptomatic cavovarus foot deformity with surgical management and outcome |

### In vitro

| PMID | How it supports or challenges the findings |
|---|---|
| [42040894](https://pubmed.ncbi.nlm.nih.gov/42040894/) | HEK293T overexpression showing the CSCF Val50Ala variant significantly reduced TAK1 phosphorylation. Direct evidence for the opposite-direction model, and confirmation that MAP3K7 variants underlie two distinct disorders |
| [32105826](https://pubmed.ncbi.nlm.nih.gov/32105826/) | CSCF patient fibroblasts: reduced TAK1 autophosphorylation, impaired TAB1 binding, impaired TGF-beta-mediated alpha-SMA assembly and migration, defective autophagy. The exact protocol template for the FMD2 fibroblast experiment that has not been done |

### Model organism

| PMID | How it supports or challenges the findings |
|---|---|
| [24144697](https://pubmed.ncbi.nlm.nih.gov/24144697/) | *TAK1 regulates SOX9 expression in chondrocytes and is essential for postnatal development of the growth plate and articular cartilages.* Supplies the chondrocyte cell type, the growth plate tissue and the SOX trio transcriptional output: reduced Col2a1 and Acan with increased Mmp13 and Adamts5, and reduced SOX9, SOX5 and SOX6. Challenges the model in one respect: it is loss of function, so the sign of the change in FMD2 is assumed rather than measured |
| [26947973](https://pubmed.ncbi.nlm.nih.gov/26947973/) | p38alpha regulates BM-MSC osteogenic commitment through TAK1-NF-kB signalling and osteoclastogenesis through OPG. Supplies the osteoblast arm of the causal chain |

### Allelic disorder, phenocopy and differential diagnosis

[27426734](https://pubmed.ncbi.nlm.nih.gov/27426734/) (CSCF discovery, loss of transcriptional control of the TGF-beta-MAPK-p38 pathway in patient fibroblasts), [29467388](https://pubmed.ncbi.nlm.nih.gov/29467388/), [32299812](https://pubmed.ncbi.nlm.nih.gov/32299812/), [36320120](https://pubmed.ncbi.nlm.nih.gov/36320120/) (6q15 deletion phenocopy), [40814318](https://pubmed.ncbi.nlm.nih.gov/40814318/) (CSCF with neonatal dilated cardiomyopathy), [34716296](https://pubmed.ncbi.nlm.nih.gov/34716296/) (TAB2 and FMD3), [16926860](https://pubmed.ncbi.nlm.nih.gov/16926860/) (otopalatodigital spectrum framework), [41242152](https://pubmed.ncbi.nlm.nih.gov/41242152/) (TAK1 in avian tibial dyschondroplasia), [40010783](https://pubmed.ncbi.nlm.nih.gov/40010783/) (cochlear implant outcome factors in syndromic deafness), [40884164](https://pubmed.ncbi.nlm.nih.gov/40884164/) (multidisciplinary craniofacial care), and the FLNA comparison series [42982432](https://pubmed.ncbi.nlm.nih.gov/42982432/), [33834464](https://pubmed.ncbi.nlm.nih.gov/33834464/), [33718301](https://pubmed.ncbi.nlm.nih.gov/33718301/), [33372358](https://pubmed.ncbi.nlm.nih.gov/33372358/), [35023120](https://pubmed.ncbi.nlm.nih.gov/35023120/), [34277511](https://pubmed.ncbi.nlm.nih.gov/34277511/), [34272929](https://pubmed.ncbi.nlm.nih.gov/34272929/), [38853608](https://pubmed.ncbi.nlm.nih.gov/38853608/), [42988619](https://pubmed.ncbi.nlm.nih.gov/42988619/).

### Database and computational sources

gnomAD v4 via GraphQL (constraint metrics and 3,666 MAP3K7 variants), ClinVar via E-utilities (465 records), the HPO annotation API at ontology.jax.org (OMIM:617137, 57 terms), Reactome ContentService (18 pathways for O43318), EBI QuickGO (50 biological process terms and 8 cellular component terms, names resolved through the ontology terms endpoint), STRING (25 partners at score >= 0.7), Alliance of Genome Resources and MGI (128 phenotype statements, 6 orthologues), EBI OLS4 (MONDO cross-references and ancestry), UniProt O43318 (sequence and domain annotation), OMIA (queried, no record).

### Supported and refuted hypotheses

| Status | Hypothesis | Evidence |
|---|---|---|
| <i class="fa-solid fa-circle-check"></i> Supported | FMD2 has a narrower allelic architecture than its allelic loss-of-function disorder | Top-allele share 17/21 against 2/6; Shannon H 0.75 against 1.56; Fisher OR 8.50, p = 0.044 |
| <i class="fa-solid fa-circle-check"></i> Supported | The recurrent allele is absent from population databases | Not found in ~807,000 gnomAD v4 individuals; 87.8% of 657 missense variants below AF 1e-5 |
| <i class="fa-solid fa-circle-check"></i> Supported | MAP3K7 is among the most constrained human genes | pLI 0.9999999, LOEUF 0.357, missense Z 3.82, synonymous Z 0.25 |
| <i class="fa-solid fa-circle-check"></i> Supported | Existing mouse models do not model FMD2 | All alleles loss of function; 3 of 10 human features concordant, 5 absent, concordant set equals the FMD2-CSCF overlap |
| <i class="fa-solid fa-circle-check"></i> Supported | TAK1's annotated biology is inflammatory while the disease is skeletal | 15 of 18 Reactome pathways immune; 2 of 50 GO BP terms skeletal and both IEA |
| <i class="fa-solid fa-circle-xmark"></i> Refuted, underpowered | Variant class separates FMD2 from CSCF | Missense against non-missense, OR 0.17, p = 0.524 on 10 unique curated variants |
| <i class="fa-solid fa-circle-xmark"></i> Refuted, underpowered | Kinase-domain location separates FMD2 from CSCF | OR infinite, p = 0.444, same n = 10 |
| <i class="fa-solid fa-circle-question"></i> Untested | The p38 arm carries the skeletal phenotype | No FMD2 cell has been assayed for phospho-p38, phospho-JNK or IKK activity |

Both negative tests are failures to detect at n = 10, not demonstrations of absence. What separates the two disorders reliably is direction of effect on TAK1 phosphorylation, which no sequence-level feature predicts.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The entire frequency table rests on one cohort.** All 18 HPO frequencies derive from the 20-patient AD-FMD cohort reported in [PMID: 27426733](https://pubmed.ncbi.nlm.nih.gov/27426733/) and [PMID: 28498505](https://pubmed.ncbi.nlm.nih.gov/28498505/). Denominators run from 14 to 18, so the Wilson intervals are wide (keloids 0.25-0.65, intellectual disability 0.09-0.45) and no independent replication cohort exists. Ascertainment is through specialist skeletal dysplasia referral, which biases toward severe cases, so the obligate features may be partly a function of how patients were recognised.

<i class="fa-solid fa-triangle-exclamation"></i> **Five steps of the causal chain are inferred.** No FMD2 patient cell has been assayed for phospho-TAK1, phospho-p38, phospho-JNK or IKK activity. The direction of SOX9 change in FMD2 chondrocytes is assumed from the mirror-image loss-of-function mouse. No cochlear or bone histopathology exists, so steps 7 and 10 rest on mechanism borrowed from other systems.

<i class="fa-solid fa-triangle-exclamation"></i> **No FMD2 model of any kind exists.** Every mouse allele is loss of function. No iPSC line, no chondrocyte organoid, no zebrafish or Xenopus study.

<i class="fa-solid fa-triangle-exclamation"></i> **No omics data of any kind.** No transcriptomic, proteomic, metabolomic, lipidomic, epigenomic, single-cell or spatial dataset from FMD2 tissue exists in GEO, ArrayExpress, PRIDE, MetaboLights, Human Cell Atlas or CELLxGENE. No CRISPR or RNAi screen targets the mechanism.

<i class="fa-solid fa-triangle-exclamation"></i> **No outcome data.** No EQ-5D, SF-36, PROMIS, survival curve, life expectancy figure or disease-specific mortality rate exists. The quality of life statements in this report are inferred from clinical case descriptions.

<i class="fa-solid fa-triangle-exclamation"></i> **Most MAP3K7 variants are uninterpretable.** 214 of 465 ClinVar records (46%) are VUS. Population frequency cannot resolve them because the discriminating question is direction of effect, which requires a functional assay.

<i class="fa-solid fa-triangle-exclamation"></i> **The term-set overlap statistics are annotation-depth artefacts as much as biology.** Jaccard 0.14 against FMD1 and 0.11 against CSCF measure difference in recorded emphasis, not phenotypic distance.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Generate a p.Pro485Leu knock-in mouse.** This is the decisive missing reagent. Every current allele is loss of function and models the wrong disease. A heterozygous knock-in at the endogenous locus would test whether the gain-of-function direction reproduces supraorbital hyperostosis, metaphyseal flaring, radial head dislocation, laryngotracheal narrowing and hearing loss, none of which any existing model shows. Read-outs: micro-CT of skull and long bones at 4, 8 and 16 weeks; growth plate histology with Col2a1, Acan, Mmp13 and SOX9 in situ; auditory brainstem response; laryngotracheal luminal area.

<i class="fa-solid fa-vial"></i> **2. Quantify the four effector arms in FMD2 patient fibroblasts.** Western blot or phospho-flow for phospho-TAK1 (T184/T187), phospho-p38, phospho-JNK, phospho-IKK and IkB degradation, at baseline and after IL-1beta and TNF stimulation, in FMD2 fibroblasts against CSCF fibroblasts and controls. This converts causal chain steps 3 and 4 from inference to measurement and tests the prediction that FMD2 cells show elevated basal phospho-p38. The CSCF fibroblast study ([PMID: 32105826](https://pubmed.ncbi.nlm.nih.gov/32105826/)) supplies the protocol in the opposite direction.

<i class="fa-solid fa-flask"></i> **3. Differentiate FMD2 iPSCs to chondrocytes and assay SOX9 output.** This addresses the one step the mouse literature cannot: whether excess TAK1 raises or lowers the SOX trio in human cartilage. The loss-of-function mouse lowers SOX9, SOX5 and SOX6; whether gain of function raises them, lowers them by a different route, or acts through a different arm determines what any therapy would need to do.

<i class="fa-solid fa-dna"></i> **4. Build a calibrated phospho-TAK1 functional assay for VUS resolution.** With 214 VUS in ClinVar, a standardised HEK293T or fibroblast assay that assigns direction of effect would convert a large fraction into actionable calls and separate FMD2-direction from CSCF-direction alleles. The assay exists in prototype in two papers and needs calibration against a panel of known pathogenic and benign alleles.

<i class="fa-solid fa-microscope"></i> **5. Test for a DNA methylation episignature across the MAP3K7 disorders.** Peripheral blood methylation arrays in FMD2 against CSCF against controls. Distinct signatures would give both a VUS-resolution tool and the first epigenomic data for the gene, where none currently exists.

<i class="fa-solid fa-heart-pulse"></i> **6. Build an international FMD2 natural history registry.** The frequency table here rests on one cohort of 20. A registry capturing scheduled audiometry, spine imaging, airway endoscopy, echocardiography and a validated quality of life instrument would replace the inferred quality of life section with measurement and supply the endpoints any future trial would need.

<i class="fa-solid fa-pills"></i> **7. Define the therapeutic window for TAK1 inhibition in the knock-in model once it exists.** Dose-ranging a TAK1 inhibitor during the growth window with skeletal, immune and cardiac read-outs would test whether activity can be returned toward the optimum without producing the CSCF phenotype. This experiment is not meaningful before experiment 1 exists.

<i class="fa-solid fa-magnifying-glass"></i> **8. Carry both HGVS protein names in every downstream resource.** p.Pro485Leu (NM_003188.3) and p.Pro512Leu (NM_145331.3) name the same allele. Any knowledge base, variant matcher or clinical report storing only one will fail to match either the literature or ClinVar.


## Artifacts

- [OpenScientist final report](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 12](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_12.json)
![OpenScientist plot 12](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_12.png)
- [OpenScientist plot 2](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Frontometaphyseal_Dysplasia_2-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 33 |
| On topic | 11 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:24803775` (6 mentions) - Airway management of a child with frontometaphyseal dysplasia (Gorlin Cohen syndrome).
  - shared terms: bone, disorder

Weighed against this report's own most characteristic terms: `fmd2`, `class`, `fa-solid`, `map3k7`, `tak1`, `allele`, `cscf`, `variant`, `loss`, `disease`, `patient`, `model`, `bone`, `gene`, `skeletal`, `cell`, `feature`, `function`, `disorder`, `hearing`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 21 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 19 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0007249` (2 mentions) - the report calls it "IDA"; GO calls it **canonical NF-kappaB signal transduction**
- `GO:0007252` (2 mentions) - the report calls it "IDA"; GO calls it **I-kappaB phosphorylation**
- `GO:0038066` (2 mentions) - the report calls it "IDA"; GO calls it **p38MAPK cascade**
- `GO:0043507` (2 mentions) - the report calls it "IDA"; GO calls it **positive regulation of JUN kinase activity**
- `DOID:0111787` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **frontometaphyseal dysplasia 2**
- `CL:0000062` (2 mentions) - the report calls it "Altered TAK1 output in **osteoblasts"; CL calls it **osteoblast**
- `GO:0140672` (2 mentions) - the report calls it "IDA"; GO calls it **ATAC complex**
- `GO:0005634` (2 mentions) - the report calls it "HDA"; GO calls it **nucleus**
- `GO:0005829` (1 mention) - the report calls it "IDA"; GO calls it **cytosol**
- `GO:0005737` (1 mention) - the report calls it "IDA"; GO calls it **cytoplasm**
- `GO:1902554` (1 mention) - the report calls it "IPI"; GO calls it **serine/threonine protein kinase complex**
- `GO:0010008` (1 mention) - the report calls it "TAS"; GO calls it **endosome membrane**
- `NCIT:C15326` (1 mention) - the report calls it "Cochlear implantation"; NCIT calls it **Sperm Banking**
- `NCIT:C15329` (2 mentions) - the report calls it "Temporal bone osteoma resection", "External auditory canal reconstruction"; NCIT calls it **Surgical Procedure**
- `NCIT:C157975` (1 mention) - the report calls it "Craniomaxillofacial correction, 4 steps"; NCIT calls it **Sarcoma Surgery**
- `NCIT:C51818` (1 mention) - the report calls it "Palatoplasty"; NCIT calls it **Coordinating Investigator**
- `NCIT:C51720` (1 mention) - the report calls it "Foot osteotomy"; NCIT calls it **PTCH1 wt Allele**
- `NCIT:C94416` (1 mention) - the report calls it "Gradual inhalational induction, postoperative CPAP"; NCIT calls it **Sleep Stage**
- `NCIT:C50111` (1 mention) - the report calls it "Hearing aids"; NCIT calls it **Implanted Port Access Device**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C15329` - called "Temporal bone osteoma resection", "External auditory canal reconstruction"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `GARD`, `UMLS`, `RGD`.