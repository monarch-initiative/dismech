---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T21:40:49.305126'
end_time: '2026-12-04T22:34:10.988981'
duration_seconds: 3201.68
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Contractural Arachnodactyly
  mondo_id: MONDO:0007363
  category: Mendelian
  causal_genes: FBN2
  omim_id: OMIM:121050
  synonyms: Beals syndrome; Beals-Hecht syndrome; CCA syndrome; CCA; distal arthrogryposis
    type 9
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
provider_job_id: 9d630575-b351-4131-a021-5bc4553309c1
provider_job_url: https://www.openscientist.io/job/9d630575-b351-4131-a021-5bc4553309c1
run_metadata:
  job_id: 9d630575-b351-4131-a021-5bc4553309c1
citation_count: 53
reference_validation:
  total_references: 54
  verified: 54
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 42
  quotes_valid: 42
  relevance_assessed: 54
  on_topic: 31
  off_topic: 1
  off_topic_references:
  - PMID:25524144
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 93
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 65
  labels_matching: 41
  labels_mismatched: 11
  mislabelled_terms:
  - term_id: MONDO:0007363
    reported_labels:
    - MONDO
    - HPO annotation API, retrieved 2026-12-04
    ontology_label: congenital contractural arachnodactyly
  - term_id: HP:0003298
    reported_labels:
    - Muscular hypoplasia
    ontology_label: Spina bifida occulta
  - term_id: UBERON:0000982
    reported_labels:
    - Pes / foot
    ontology_label: skeletal joint
  - term_id: NCIT:C15417
    reported_labels:
    - Occupational Therapy
    ontology_label: Randomized Clinical Trial
  - term_id: NCIT:C50082
    reported_labels:
    - Brace
    ontology_label: Meter Needle Device
  - term_id: NCIT:C51658
    reported_labels:
    - Spinal Fusion
    ontology_label: Gastric Antrectomy
  - term_id: NCIT:C2039
    reported_labels:
    - Adrenergic beta-Antagonist
    ontology_label: Bevacizumab
  - term_id: NCIT:C29172
    reported_labels:
    - Losartan
    ontology_label: M A 131I Osteogenic Sarcoma
  - term_id: NCIT:C16501
    reported_labels:
    - Echocardiography
    ontology_label: Developmental Biology
  - term_id: NCIT:C15648
    reported_labels:
    - Genetic Counseling
    ontology_label: Continuous Infusion Procedure
  - term_id: NCIT:C116473
    reported_labels:
    - Intraoperative Neurophysiological Monitoring
    ontology_label: T Cell-Depleted Donor Lymphocyte Infusion
  labels_variant: 13
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 21
artifact_sources:
  openscientist_artifacts_zip: 21
artifacts:
- filename: final_report.html
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Contractural Arachnodactyly
- **MONDO ID:** MONDO:0007363 (if available)
- **Causal gene(s):** FBN2
- **OMIM:** OMIM:121050
- **Synonyms:** Beals syndrome; Beals-Hecht syndrome; CCA syndrome; CCA; distal arthrogryposis type 9
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Contractural Arachnodactyly** covering all of the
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

# Congenital contractural arachnodactyly (MONDO:0007363, OMIM:121050, FBN2): disease characteristics report

## Summary

Congenital contractural arachnodactyly (CCA, Beals syndrome, Beals-Hecht syndrome, distal arthrogryposis type 9) is an autosomal dominant connective tissue disorder caused by heterozygous variants in **FBN2** (HGNC:3604, fibrillin-2, UniProt P35556, chr5q23.3, NM_001999.4). Affected individuals are born with multiple joint contractures, long slender digits (arachnodactyly) with camptodactyly, a crumpled helix of the external ear, muscular hypoplasia and a dolichostenomelic habitus. Contractures improve spontaneously after birth while kyphoscoliosis progresses, which inverts the usual therapeutic logic of arthrogryposis: the joints need physiotherapy, the spine needs surgery.

This investigation mined the complete ClinVar FBN2 record set (4,343 records, retrieved 2026-12-04 by NCBI E-utilities), gnomAD v4 constraint, the UniProt P35556 domain architecture, the full HPO annotation set for OMIM:121050, IMPC and Alliance of Genome Resources model-organism data, Orphanet, ClinicalTrials.gov and 55 primary papers. The disease allele has a sharp, three-part quantitative signature. **A cysteine is created or destroyed in 73.1% of pathogenic coding changes versus 0.51% of benign (OR 348, 95% CI 66 to 1,850, p = 1.45e-43). 90.4% of pathogenic variants sit inside a calcium-binding EGF-like (cbEGF) domain versus 57.2% of benign (OR 6.74, 95% CI 3.53 to 12.90, p = 9.13e-13). 75.9% fall in exons 23-34 versus 17.8% of benign (OR 14.38, 95% CI 9.57 to 21.60, p = 3.80e-45).** These three signals are nested but not redundant.

The mechanism is dominant negative poisoning of microfibril assembly, and four independent lines rule out haploinsufficiency: gnomAD gives pLI 1.00 and LOEUF 0.347 yet clearly truncating alleles are only 7.2% of the pathogenic spectrum; a recurrent intragenic FBN2 exon 1-8 deletion is carried by 1 in 423 people with zero affected carriers (penetrance upper bound 2.4%); four independent mouse Fbn2 loss-of-function alleles are recessive and give syndactyly rather than contractures, while the Mp allele producing a retained mutant protein is worse than null; and roughly 76% of pathogenic alleles preserve the reading frame, so the mutant monomer is secreted and incorporated. Downstream, the defective microfibril fails at two jobs at once: it releases latent TGF-beta in bone (blunting osterix and collagen I, raising RANKL) and fails to present BMP-7 and GDF5 correctly in the developing limb.

Practical limits of current knowledge: full FBN2 sequencing resolves only 14 of 32 (43.8%) clinically diagnosed probands, Orphanet publishes no prevalence estimate, no natural history cohort or quality of life instrument exists for CCA, and ClinicalTrials.gov contains no registered interventional trial of any CCA-specific therapy.

---

## 1. Disease information

**What it is.** CCA is a Mendelian, autosomal dominant disorder of the extracellular matrix caused by variants in FBN2. The cardinal clinical picture is congenital contractures of large and small joints, arachnodactyly, camptodactyly, a crumpled or folded superior helix of the ear, muscular hypoplasia (especially the calves), a tall thin build with disproportionately long limbs, and kyphoscoliosis that worsens with growth. It was separated from Marfan syndrome by Beals and Hecht on the basis of the crumpled ear and the near-absence of lens dislocation and aortic disease ([PMID: 1308360](https://pubmed.ncbi.nlm.nih.gov/1308360/)).

**Identifiers.**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0007363 |
| OMIM | 121050 (phenotype); FBN2 gene OMIM 612570 |
| Orphanet | ORPHA:115 |
| GARD | GARD:5899 (exact mapping from Orphanet cross-referencing API) |
| Causal gene | FBN2, HGNC:3604, NCBI Gene 2201, ENSG00000138829 |
| Protein | UniProt P35556 (fibrillin-2), 2,912 aa, 314.8 kDa |
| Transcript | NM_001999.4, 65 coding exons |
| ICD-10 | Q87.4 group (Marfan and related); no dedicated code |
| ICD-11 | LD28.0Y group (other specified congenital connective tissue disorders) |
| MeSH | Contracture; Arachnodactyly (no single dedicated descriptor) |

**Synonyms.** Beals syndrome; Beals-Hecht syndrome; CCA; CCA syndrome; distal arthrogryposis type 9; contractural arachnodactyly, congenital.

**Information provenance.** Everything in this report is aggregated disease-level evidence: curated variant databases (ClinVar, gnomAD), ontology annotation sets (HPO, GO, UBERON, MP), model organism databases (IMPC, Alliance, MGI) and published case series. No EHR or individual patient-level dataset was available. The largest clinical series available is 32 probands ([PMID: 19006240](https://pubmed.ncbi.nlm.nih.gov/19006240/)) and the largest surgical series is 8 patients ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)).

---

## 2. Etiology

**Primary cause: genetic, monogenic.** Heterozygous FBN2 variants. FBN2 is the only gene with established causal evidence for CCA. One paper states the position directly: "To date, the FBN2 gene is the only gene reported to cause CCA" ([PMID: 35804365](https://pubmed.ncbi.nlm.nih.gov/35804365/)).

**Genetic risk factors.** The causal variant classes are given in section 4. There is no GWAS, no susceptibility locus and no polygenic component reported for CCA, which is expected for a fully penetrant dominant disorder. Family history is the only recognised risk factor, with de novo variants accounting for sporadic cases including the severe neonatal presentations.

**Modifier candidates (inferred, not demonstrated in humans).** Three lines of evidence nominate modifiers worth testing.

- **ADAMTS6 and ADAMTS10** proteolytically control fibrillin-2 levels. Their loss leaves excess fibrillin-2 in perichondrium with "a drastic reduction of aggrecan and cartilage link protein, impaired BMP signaling in cartilage, and increased GDF5 sequestration in fibrillin-2-rich tissue", and these defects are reversed by genetically reducing Fbn2 ([PMID: 35503090](https://pubmed.ncbi.nlm.nih.gov/35503090/)). Fibrillin-2 dose therefore has both a floor and a ceiling.
- **POGLUT2 and POGLUT3** O-glucosylate EGF repeats of fibrillin-2. "Syndactyly is also observed when genes encoding the POGLUT2/3 substrates fibrillin 2 (FBN2) or both Nidogen 1 and 2 (NID1/2) are knocked out, suggesting that O-glucosylation is important for their function or localization" ([PMID: 40784523](https://pubmed.ncbi.nlm.nih.gov/40784523/)). A post-translational modification step therefore sits upstream of microfibril assembly.
- **COL1A2.** One family carrying both a COL1A2 p.Gly1102Arg and an FBN2 p.Glu1370* variant showed a more severe skeletal phenotype than relatives carrying COL1A2 alone ([PMID: 35804365](https://pubmed.ncbi.nlm.nih.gov/35804365/)). This is a single pedigree, so the synergy is a hypothesis, not an established modifier effect.

**Protective factors.** None identified. No protective allele, dietary factor or exposure has been reported for CCA. The nearest relevant observation is that FBN2 whole-region deletion is phenotypically silent, which is tolerance of loss rather than protection.

**Environmental risk factors and gene-environment interaction.** <i class="fa-circle-question"></i> None established. No toxin, infection, occupational exposure or lifestyle factor has been linked to CCA onset or severity. No entry in CTD links an environmental chemical to CCA. Maternal age, sex and consanguinity have no reported effect. The only plausible gene-environment interaction is mechanical: spinal loading during the adolescent growth spurt acting on an already defective microfibrillar scaffold, which is an inference from the natural history of the scoliosis rather than a measured interaction.

---

## 3. Phenotypes

51 HPO terms are annotated to OMIM:121050 / MONDO:0007363 (HPO annotation API, retrieved 2026-12-04), distributed across Limbs (13), Connective tissue (10), Cardiovascular (7), Head and neck (7), Skeletal system (6), Eye (2), Growth (2), and Ear, Nervous system, Clinical course and Inheritance (1 each). 25 terms carry explicit k/n cohort frequencies with n of 10 or more. Wilson 95% confidence intervals were computed for each.

{{figure:plot_3.png|caption=HPO phenotype frequencies for congenital contractural arachnodactyly with Wilson 95% confidence intervals. Limited elbow extension, arachnodactyly, camptodactyly and crumpled ear form a high-frequency core above 75%, while kyphoscoliosis sits near 46% and the cardiovascular terms come from small ascertained series.}}

### Phenotype table with HPO terms

| Phenotype | HPO term | Frequency (k/n) | 95% Wilson CI | Type | Onset | Course |
|---|---|---|---|---|---|---|
| Limited elbow extension | HP:0001377 | 86.2% (94/109) | 78.5-91.5% | Physical sign | Congenital | Improves |
| Limited knee extension | HP:0003066 | 84.4% (38/45) | 71.2-92.3% | Physical sign | Congenital | Improves |
| Arachnodactyly | HP:0001166 | 83.9% (104/124) | 76.4-89.3% | Physical sign | Congenital | Stable |
| Camptodactyly | HP:0012385 | 78.2% (86/110) | 69.6-84.9% | Physical sign | Congenital | Improves, residual remains |
| Crumpled ear | HP:0009901 | 75.6% (90/119) | 67.2-82.5% | Physical sign | Congenital | Stable |
| Scoliosis | HP:0002650 | 73.3% (11/15) | small n | Skeletal sign | Infancy to adolescence | Progressive |
| Patellar subluxation | HP:0010499 | 54.5% (12/22) | small n | Physical sign | Childhood | Episodic |
| Adducted thumb | HP:0001181 | 46.7% (42/90) | 36.6-57.0% | Physical sign | Congenital | Improves |
| Kyphoscoliosis | HP:0002751 | 45.7% (48/105) | 36.4-55.3% | Skeletal sign | Infancy to adolescence | Progressive |
| Bowing of the long bones | HP:0006487 | 31.6% (25/79) | 22.3-42.7% | Radiographic | Congenital | Stable |
| High palate | HP:0000218 | 29.4% (30/102) | 21.4-38.9% | Physical sign | Congenital | Stable |
| Talipes equinovarus | HP:0001762 | 28.4% (29/102) | 20.6-37.9% | Physical sign | Congenital | Correctable |
| Micrognathia | HP:0000347 | 27.7% (26/94) | 19.6-37.5% | Physical sign | Congenital | Stable |
| Hip contracture | HP:0003273 | 26.4% (32/121) | 19.4-34.9% | Physical sign | Congenital | Improves |
| Pectus excavatum | HP:0000767 | 14.3% (2/14) | small n | Physical sign | Childhood | Variable |
| Elbow dislocation | HP:0003042 | 8.3% (1/12) | small n | Physical sign | Variable | Episodic |
| Mitral valve prolapse | HP:0001634 | 50% (11/22) | 30.7-69.3% | Cardiac sign | Variable | Stable to slow |
| Aortic root aneurysm | HP:0002616 | 50% (11/22) | 30.7-69.3% | Cardiac sign | Variable | Progressive |
| Ectopia lentis | HP:0001083 | "Very rare" | not quantified | Ocular sign | Childhood | Stable |
| Muscular hypoplasia | HP:0003298 | Common, not quantified | - | Physical sign | Congenital | Stable |
| Congenital onset | HP:0003577 | 5/5 annotated reports | - | Clinical course | - | - |
| Autosomal dominant inheritance | HP:0000006 | - | - | Inheritance | - | - |

<i class="fa-triangle-exclamation"></i> **Ascertainment caveat on the cardiovascular numerators.** The 11/22 figures for mitral valve prolapse and aortic root aneurysm come from nine molecularly confirmed case reports in which echocardiography was performed, so they are inflated relative to the clinical literature. The contrasting statement in the review literature is explicit: "Many patients have kyphoscoliosis and mitral valve prolapse and, very occasionally, aortic root dilatation and ectopia lentis have been described" ([PMID: 7815423](https://pubmed.ncbi.nlm.nih.gov/7815423/)). Treat 50% as an upper bound from a severity-selected series, not a population rate.

### Natural history of the phenotypes

The disease partitions cleanly in time. Contractures remit: "Spontaneous improvement of the contractures with age is reported in 94% of cases" ([PMID: 4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/)), and "Spontaneous improvement in camptodactyly and contractures is observed but residual camptodactyly always remains. Early intervention for scoliosis can prevent morbidity later in life" ([PMID: 16740166](https://pubmed.ncbi.nlm.nih.gov/16740166/)). The spine does not remit. In a review of 29 kindreds the high-frequency core was independently described as "abnormally formed ears, camptodactyly, arachnodactyly, adducted thumbs, limited movement of the elbows and knees, and underdevelopment of the calf muscles" ([PMID: 4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/)).

Rarer manifestations recorded in single reports: middle and inner ear dysplasia with temporal encephalocele and hearing loss in a 10-year-old ([PMID: 30579083](https://pubmed.ncbi.nlm.nih.gov/30579083/)), and narrowing of the foramen magnum with partial C2-C3 vertebral body fusion ([PMID: 25493702](https://pubmed.ncbi.nlm.nih.gov/25493702/)).

**Severity.** Variable, from a mild adult phenotype limited to dolichostenomelia and arachnodactyly without contractures, to a severe neonatal form. One pedigree described a mother with dolichostenomelia and arachnodactyly but without contractures or dysmorphic auricles, interpreted as a mild form of the same syndrome ([PMID: 6834743](https://pubmed.ncbi.nlm.nih.gov/6834743/)).

**Quality of life.** <i class="fa-circle-question"></i> No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to a CCA cohort. This is a genuine gap. Functional impact can be stated only qualitatively: residual camptodactyly limits fine manipulation, limited elbow and knee extension limits reach and gait, and severe kyphoscoliosis restricts pulmonary function and causes pain. The one quantitative surrogate is the surgical burden in section 11.

---

## 4. Genetic and molecular information

### Causal gene

FBN2, HGNC:3604, NCBI Gene 2201, ENSG00000138829, chr5:128,257,909-128,659,185 (GRCh38), 65 coding exons, transcript NM_001999.4, protein UniProt P35556 (fibrillin-2), 2,912 aa, 314,775 Da.

**Domain architecture (UniProt P35556):** 43 calcium-binding EGF-like (cbEGF) domains, 9 TGF-beta binding-like (TB / 8-Cys) domains, 4 non-calcium-binding EGF-like domains, together covering 82.6% of residues, with 141 annotated disulfide bonds and 39 glycosylation sites.

### ClinVar classification landscape

Full retrieval of all 4,343 FBN2 ClinVar records with the `germline_classification` field gave: 1,786 VUS, 1,480 likely benign, 483 conflicting, 224 benign, 178 benign/likely benign, 97 likely pathogenic, 60 pathogenic, 8 pathogenic/likely pathogenic. The 165 P/LP records are the pathogenic set used throughout. VUS are 41% of all FBN2 ClinVar records, which is the practical bottleneck in CCA molecular diagnosis.

### Variant position: the exon 23-34 central region

{{figure:plot_1.png|caption=Positional clustering of pathogenic FBN2 variants in exons 23-34 and cysteine residue involvement. Pathogenic and likely pathogenic ClinVar records concentrate in a window that is only 18.9% of the coding sequence, while benign and VUS records are distributed evenly.}}

75.9% of P/LP records with a mappable cDNA position (104/137) fall in c.2862-4489 (exons 23-34), a window that is 18.9% of the 8,613 bp coding sequence. Benign/likely benign variants show no clustering (17.8%, 329/1,847) and nor do VUS (19.8%, 344/1,733). Fisher exact P/LP versus B/LB: OR 14.4, p = 3.80e-45; P/LP versus VUS: OR 12.7, p = 5.4e-41.

The literature states the same clustering independently: "Currently, approximately 200 variants in FBN2 have been identified, with most of the variants located in the middle region of the gene (Exons 24-35)" ([PMID: 42299845](https://pubmed.ncbi.nlm.nih.gov/42299845/)), and "Heterozygous pathogenic variants in the central region (exon 23-34) of FBN2 cause a hereditary connective tissue disorder named congenital contractural arachnodactyly, which presents with obligatory skeletal features but rarely with vascular manifestations" ([PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)).

### Variant position: cbEGF domain class

{{figure:plot_5.png|caption=ClinVar FBN2 pathogenic variants mapped onto the fibrillin-2 UniProt P35556 domain architecture. 90.4% of pathogenic variants fall inside a calcium-binding EGF-like domain against 57.2% of benign variants, while TB domains are relatively depleted and positions outside any annotated domain are nearly empty of pathogenic variants.}}

Mapping protein positions onto the UniProt architecture: 90.4% of P/LP records (94/104) fall inside a cbEGF-like domain versus 57.2% of benign records (642/1,123). Fisher exact OR 6.74, 95% CI 3.53 to 12.90, p = 9.13e-13. Only 6.7% of P/LP variants hit a TB domain (versus 16.3% of benign) and 1.9% fall outside any annotated domain (versus 23.2% of benign).

This resolves the exon 23-34 interval to domain-class resolution: exons 23-34 matter because that is where cbEGF domains run consecutively and uninterrupted. Individual reports match: a variant that "destroyed the 17th calcium-binding epidermal growth factor-like (cbEGF) domain" ([PMID: 37962692](https://pubmed.ncbi.nlm.nih.gov/37962692/)), and "The p.C1257R mutation occurs in the 19th calcium-binding epidermal growth factor-like (cbEGF) domain. The amino acid residue cysteine in this domain is conserved among different species" ([PMID: 27196565](https://pubmed.ncbi.nlm.nih.gov/27196565/)).

### Variant identity: cysteine involvement

Among ClinVar FBN2 records carrying a simple protein substitution annotation, 73.1% (68/93) of P/LP entries involve a cysteine residue versus 0.51% (1/195) of benign/likely benign entries. Fisher exact OR 348.3 (Haldane-corrected, 95% CI 65.6 to 1,849.6), p = 1.45e-43. cbEGF domains are stapled by three internal disulfide bridges; substituting one of the six paired cysteines leaves an unpaired thiol.

Two independent mechanistic statements support this: "Variants affecting cysteine residues may disrupt disulfide bridging, leading to a weakened microfibril scaffold, resulting in CCA phenotypes" ([PMID: 39310807](https://pubmed.ncbi.nlm.nih.gov/39310807/)), and "The structural models of the mutant FBN2 protein in rats exhibited that both the variants could break disulfide bonds" ([PMID: 36936417](https://pubmed.ncbi.nlm.nih.gov/36936417/)).

### Variant class breakdown

{{figure:plot_8.png|caption=Orphanet prevalence record status for CCA and the molecular consequence breakdown of the 165 ClinVar pathogenic and likely pathogenic FBN2 records. Missense and in-frame changes dominate at 56.4%, splice-region variants add 19.4%, and clearly truncating alleles total only 7.2%.}}

| Consequence class | Count | Percentage of 165 P/LP |
|---|---|---|
| Missense or in-frame | 93 | 56.4% |
| Splice-region or intronic | 32 | 19.4% |
| Unclassified / other | 21 | 12.7% |
| Nonsense | 7 | 4.2% |
| Whole- or multi-exon deletion | 7 | 4.2% |
| Frameshift | 5 | 3.0% |
| **Clearly truncating (nonsense + frameshift)** | **12** | **7.2%** |

The splice class is mechanistically continuous with the missense class rather than with the truncating class. RT-PCR on NM_001999.4:c.3598+4A>G showed that it "caused a deletion of exon 27 (126 bp) by disrupting the splice-donor site and destroyed the 17th calcium-binding epidermal growth factor-like (cbEGF) domain" ([PMID: 37962692](https://pubmed.ncbi.nlm.nih.gov/37962692/)). 126 bp is divisible by 3, so the product is a shortened but translated and secreted protein. A second example: a c.4472-3C>A intron 34 variant "was demonstrated to result in the exon 35 skipping and cause an in-frame deletion", and that report proposed exons 31 to 35 as a hotspot region for severe cardiovascular phenotype ([PMID: 38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/)). Missense and splice together give roughly 76% of pathogenic records producing a full-length or near-full-length mutant protein.

Not every missense variant near an exon boundary acts on splicing. A minigene assay on c.3472G>C (p.Asp1158His) in exon 26 showed it "does not affect RNA splicing, instead, it changes the structure and function of the protein by altering the amino acid sequence" ([PMID: 39911746](https://pubmed.ncbi.nlm.nih.gov/39911746/)). A canonical acceptor variant can also produce a frameshift: c.533-1G>C activates a cryptic acceptor 70 bp upstream, giving premature termination after 26 residues, classified pathogenic by PVS1+PM2+PP3 ([PMID: 35598270](https://pubmed.ncbi.nlm.nih.gov/35598270/)). That variant lies in exon 5, outside the central region, consistent with a different mechanism (likely nonsense-mediated decay) and a different phenotype.

### Population allele frequency and constraint

{{figure:plot_2.png|caption=FBN2 gnomAD v4 population constraint set against the pathogenic variant class distribution. FBN2 is among the most loss-of-function-constrained genes (pLI 1.00, LOEUF 0.347) yet clearly truncating alleles make up only 7.2% of its pathogenic spectrum, which is the signature of a dominant negative disease gene.}}

gnomAD v4 constraint for FBN2: observed LoF 105 versus expected 355.6, o/e 0.295 (90% CI 0.252-0.347, LOEUF 0.347), pLI 1.00, LoF Z 11.27; missense o/e 0.873, missense Z 3.33; synonymous Z -0.81.

**Somatic versus germline.** All reported CCA-causing FBN2 variants are germline. No somatic FBN2 variant has been linked to CCA. COSMIC records somatic FBN2 variants in tumours with no relation to this phenotype.

**Functional consequence.** Dominant negative. The four supporting lines are given in section 6 and summarised in the mechanistic model.

### Chromosomal abnormalities and copy number

{{figure:plot_7.png|caption=Diagnostic yield of FBN2 sequencing in CCA, the registered clinical trial count, and the population evidence that the recurrent exon 1-8 FBN2 deletion is a benign Ashkenazi founder polymorphism. 125 carriers in 52,879 microarrays with zero affected individuals bound penetrance below 2.4%.}}

A recurrent intragenic FBN2 deletion of exons 1-8 was found in 125 of 52,879 chromosomal microarray tests in Israel, a carrier frequency of 0.236% or 1 in 423. "Combined with the 34,578 CMA tests in the replication cohort, the overall frequency of FBN2 microdeletions was 0.24% (125/52,879)" and "None of the pre- or postnatal cases had any clinical manifestations of CCA" ([PMID: 32702406](https://pubmed.ncbi.nlm.nih.gov/32702406/)). With 0 affected among 125 carriers, the rule of three gives a 95% upper bound on penetrance of 2.4%. If fully penetrant, CCA prevalence would be 1 in 423, roughly 24-fold the commonly quoted 1 in 10,000. "Of the 28 cases with known parental origin, 27 (96.4%) were of full or partial Ashkenazi Jewish ethnic background" ([PMID: 32702406](https://pubmed.ncbi.nlm.nih.gov/32702406/)), with an allele incidence of 0.36% (18/4,961) in that group. <i class="fa-circle-xmark"></i> This is a benign founder structural variant and the clearest documented false-positive route to a CCA diagnosis.

A different 5' deletion, of exons 9-11, segregated with short stature and brachydactyly rather than classic CCA ([PMID: 40199564](https://pubmed.ncbi.nlm.nih.gov/40199564/)), which fits the prediction that non-central-region loss gives a different phenotype.

No aneuploidy, translocation or inversion involving FBN2 has been reported as a cause of CCA in humans. The mouse Fbn2^Mp allele is a 660 kb inversion, discussed in section 15.

### Epigenetics

<i class="fa-circle-question"></i> No DNA methylation, histone modification or chromatin study of FBN2 or of CCA patient tissue has been published. No CCA entry exists in DiseaseMeth. Searching ENCODE and Roadmap gives regulatory annotation of the FBN2 locus in normal tissue but no disease-associated epigenetic change. There is one post-translational modification pathway of established relevance, EGF-repeat O-glucosylation by POGLUT2/POGLUT3 ([PMID: 40784523](https://pubmed.ncbi.nlm.nih.gov/40784523/), [PMID: 41955902](https://pubmed.ncbi.nlm.nih.gov/41955902/)), which is protein-level rather than epigenetic.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> Not applicable in any demonstrated sense. CCA is a fully genetic Mendelian disorder.

- **Environmental factors:** no toxin, radiation, pollutant or occupational exposure has been associated with CCA onset or severity. No CTD chemical-disease association exists for this disorder.
- **Lifestyle factors:** no smoking, dietary, exercise or alcohol association reported. By analogy with Marfan syndrome management, high-intensity isometric exercise and contact sport are usually restricted in patients with documented aortic root dilatation, which is extrapolated clinical practice rather than CCA-specific evidence.
- **Infectious agents:** none. CCA is not caused or triggered by any pathogen and has no infectious component.

The one measured non-genetic abnormality in human CCA tissue is a redox change in aneurysmal aorta, described in section 6.

---

## 6. Mechanism and pathophysiology

### The causal chain

Steps 1 to 5 form the common trunk. The chain then branches into four, labelled A to D. Step 10 supplies the developmental timing. Each step is marked **demonstrated** or **inferred**, and the species in which it was shown is named.

1. A heterozygous FBN2 variant, most often a missense substitution creating or destroying a cysteine in a cbEGF domain encoded by exons 23-34, **arises** in the germline. **Demonstrated, human** (ClinVar analysis, OR 348 for cysteine, OR 6.74 for cbEGF domain, OR 14.4 for exon 23-34).
2. The substitution **leaves** one cysteine of a disulfide pair unpaired within the affected cbEGF module. **Demonstrated, in silico and human** ([PMID: 36936417](https://pubmed.ncbi.nlm.nih.gov/36936417/), [PMID: 39310807](https://pubmed.ncbi.nlm.nih.gov/39310807/)).
3. The unpaired cysteine **causes** the cbEGF module to fail to fold correctly around its bound calcium ion, which **results in** loss of the rigid rod-like conformation of the consecutive cbEGF array and introduces a hinge. **Inferred in CCA, demonstrated for the homologous fibrillin-1 cbEGF array.**
4. The misfolded but full-length monomer **is still secreted** and **is incorporated** into growing fibrillin-2 microfibrils, because 76% of pathogenic alleles preserve the reading frame. **Inferred for FBN2; demonstrated in principle for FBN1** ([PMID: 37108724](https://pubmed.ncbi.nlm.nih.gov/37108724/) shows MFS fibrillin-1 microfibrils are measurably thinner than non-MFS microfibrils by atomic force microscopy).
5. Incorporation of the mutant monomer **disrupts** the packing and periodicity of the entire multimeric microfibril, so one defective allele **poisons** assemblies built from both alleles (dominant negative). **Inferred in human, supported by the four lines below.**

**Branch A, bone and TGF-beta.**

6A. The disrupted microfibril **fails to sequester** large latent TGF-beta complexes, which **leads to** improper activation of latent TGF-beta in bone. **Demonstrated, mouse:** "Fibrillin-2-null (Fbn2(-/-)) mice display a low bone mass phenotype that is associated with reduced bone formation in vivo and impaired osteoblast maturation in vitro. This Fbn2(-/-) phenotype is accounted for by improper activation of latent TGF-β that selectively blunts expression of osterix, the transcriptional regulator of osteoblast maturation, and collagen I, the structural template for bone mineralization" ([PMID: 20855508](https://pubmed.ncbi.nlm.nih.gov/20855508/)).

7A. Excess active TGF-beta **blunts** osterix (Sp7) and collagen I expression in osteoblasts, which **results in** impaired osteoblast maturation and reduced bone formation. **Demonstrated, mouse** (same source). Supporting in vitro evidence from the opposite direction: knocking down osterix in MC3T3-E1 osteoblasts raises fibrillin-2 and periostin expression ([PMID: 27751812](https://pubmed.ncbi.nlm.nih.gov/27751812/)), placing FBN2 and osterix in a reciprocal relationship. Independent in vitro work shows FBN2 promotes osteoblast proliferation, mineralization and ALP and RUNX2 expression, with knockdown giving the opposite ([PMID: 39924543](https://pubmed.ncbi.nlm.nih.gov/39924543/)).

8A. Heightened TGF-beta activity **up-regulates** RANKL in osteoblasts, which **drives** osteoclastogenesis and bone resorption. **Demonstrated, mouse:** "Greater osteoclastogenic potential of Fbn2(-/-) osteoblasts was largely accounted for by up-regulation of the Rankl gene secondary to heightened TGFβ activity" ([PMID: 20729550](https://pubmed.ncbi.nlm.nih.gov/20729550/)).

9A. Reduced formation plus increased resorption in a growing skeleton with a weakened periosteal and ligamentous scaffold **produces** kyphoscoliosis, bowing of long bones and the dolichostenomelic habitus. **Inferred in human** from the mouse bone phenotype plus the human clinical course.

**Branch B, limb patterning and BMP.**

6B. The disrupted microfibril **fails to present** BMP-7 and GDF5 correctly to responsive mesenchyme in the limb bud. **Demonstrated, mouse:** "mice double heterozygous for null Fbn2 and Bmp7 alleles display the combined digit phenotype of both nullizygotes. Together, these results imply functional interaction between Fbn2-rich microfibrils and BMP-7 signaling" ([PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/)). Independently confirmed through the glycosylation route: "In Poglut2/3 DKOs, bone morphogenetic protein (BMP) signaling was reduced during digit development, especially in the anterior autopod" ([PMID: 40784523](https://pubmed.ncbi.nlm.nih.gov/40784523/)).

7B. Defective BMP presentation **impairs** interdigital apoptosis and mesenchymal differentiation into tendon, joint capsule and periarticular tissue. **Demonstrated for the interdigital arm in mouse** (interdigital tissue in Fbn2-null embryos fails to respond to implanted BMP-4 beads while BMP gene expression is normal, [PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/)); **inferred for the tendon and joint capsule arm.**

8B. Abnormal tendon and joint capsule formation **produces** congenital joint contractures, camptodactyly and adducted thumbs, and abnormal auricular cartilage elastic scaffolding **produces** the crumpled helix. **Inferred in human.** The nosologic literature postulates "similar underlying defects of abnormal tendon attachments, attenuation, and absence" across the distal arthrogryposes including CCA ([PMID: 7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/)).

**Branch C, muscle and tendon elasticity.**

6C. Loss of microfibril elasticity in perimysium and tendon **reduces** muscle force and **gives** muscular hypoplasia. **Demonstrated, mouse:** an ENU amber nonsense allele and the independent Fbn2(fp) allele both give muscle weakness and complement each other, "confirming that the weakness is the result of a lack of Fbn2 activity", with physiological tests showing the mutant muscle produces significantly less force and increased centrally nucleated fibres ([PMID: 20161761](https://pubmed.ncbi.nlm.nih.gov/20161761/)). IMPC records decreased grip strength MP:0010053 at p < 1e-30. **Corresponds to human calf muscle hypoplasia** (demonstrated clinically, [PMID: 4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/)).

**Branch D, cardiovascular.**

6D. Reduced fibrillin-2 microfibril integrity in the aortic media **contributes to** aortic root dilatation and mitral valve prolapse in a minority of patients. **Inferred in human from the Marfan paradigm, not demonstrated in CCA tissue.** The one direct human measurement in CCA aorta is a redox breakdown: "The activities of the antioxidant enzymes GPx, TrxR, SOD isoforms, catalase and peroxidases were decreased in the TAA from patients with BH (p ≤ 0.04) and the OS markers NO3-/NO2-, TAC and thiols were decreased (p ≤ 0.04)" ([PMID: 40436996](https://pubmed.ncbi.nlm.nih.gov/40436996/)). Variants outside the central region give an aortic-predominant phenotype: "A total of 60% of these patients had thoracic aortic disease, but only 20% were diagnosed with congenital contractural arachnodactyly according to an established clinical scoring system" ([PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)), and exons 31 to 35 were proposed as a hotspot for severe cardiovascular phenotype ([PMID: 38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/)).

**Timing.**

10. FBN2 is expressed predominantly in fetal tissue and is replaced by fibrillin-1 postnatally, so the lesion **is laid down** in utero (congenital onset, HP:0003577), contractures **improve** after birth as fibrillin-1 microfibrils take over, and kyphoscoliosis, which depends on continuing growth, **progresses**. **Demonstrated for the isoform switch in human eye:** "the juvenile zonule was composed of fibrillin-1 microfibrils containing MAGP1, but fibrillin-2 was absent and fibrillin-3 was only sparsely detected" ([PMID: 25406291](https://pubmed.ncbi.nlm.nih.gov/25406291/)). **Inferred for the explanation of contracture improvement.**

### Causal chain diagram

```dot
digraph cca {
  rankdir=LR;
  node [shape=box, fontsize=10];

  v [label="FBN2 cysteine\nvariant in cbEGF\n(exons 23-34)"];
  t [label="Unpaired\ncysteine thiol"];
  f [label="cbEGF fails to fold\naround Ca2+"];
  s [label="Mutant monomer\nstill secreted"];
  m [label="Microfibril packing\ndisrupted\n(dominant negative)"];

  v -> t -> f -> s -> m;

  tgf [label="Latent TGF-beta\nreleased in bone"];
  ost [label="Osterix and\ncollagen I down"];
  rank [label="RANKL up\nosteoclastogenesis"];
  bone [label="Kyphoscoliosis\nlong bone bowing"];
  m -> tgf; tgf -> ost; tgf -> rank; ost -> bone; rank -> bone;

  bmp [label="BMP-7 and GDF5\nnot presented"];
  ten [label="Tendon and joint\ncapsule defect"];
  con [label="Congenital contractures\ncamptodactyly\ncrumpled ear"];
  syn [label="Syndactyly\n(mouse only)"];
  m -> bmp; bmp -> ten [style=dashed]; bmp -> syn; ten -> con [style=dashed];

  mus [label="Reduced perimysial\nand tendon elasticity"];
  hyp [label="Muscular hypoplasia\nreduced grip strength"];
  m -> mus -> hyp;

  ao [label="Aortic media\nelastic lamellae"];
  cv [label="Aortic root dilatation\nmitral valve prolapse\n(minority)"];
  m -> ao [style=dashed]; ao -> cv [style=dashed];

  sw [label="Fetal FBN2 to\npostnatal FBN1 switch"];
  tm [label="Contractures improve\nscoliosis progresses"];
  sw -> tm;
}
```

### Molecular pathways, cellular processes and GO terms

| Category | Content | Ontology terms |
|---|---|---|
| Pathways | TGF-beta receptor signaling (excess activation in bone); BMP/SMAD1-5-8 signaling (reduced in limb bud and cartilage); RANKL-RANK-OPG axis | GO:0030512 negative regulation of TGF-beta receptor signaling pathway (ISS); GO:0030509 BMP signaling pathway |
| Cellular processes | Osteoblast maturation arrest; osteoclastogenesis; interdigital apoptosis failure; extracellular matrix assembly; unfolded protein response (mouse Mp allele) | GO:0045669 positive regulation of osteoblast differentiation (ISS); GO:0030501 positive regulation of bone mineralization (ISS); GO:0060346 bone trabecula formation (ISS); GO:0085029 extracellular matrix assembly; GO:0030968 endoplasmic reticulum unfolded protein response |
| Protein dysfunction | cbEGF misfolding from broken disulfide; loss of calcium coordination; dominant negative incorporation; rER retention for a truncating mouse allele | GO:0005509 calcium ion binding; GO:0030023 extracellular matrix constituent conferring elasticity; GO:0005201 extracellular matrix structural constituent |
| Localisation | Microfibril; extracellular matrix | GO:0001527 microfibril (IDA); GO:0031012 extracellular matrix; GO:0005576 extracellular region; GO:0140144 non-collagenous component of basement membrane; GO:0140149 non-collagenous component of interstitial matrix |
| Development | Eye and limb morphogenesis | GO:0043010 camera-type eye development (IEP); GO:0048048 embryonic eye morphogenesis (IEP) |

**Metabolic changes.** <i class="fa-circle-xmark"></i> None established. No energy, lipid or amino acid metabolic abnormality is associated with CCA. An adjacent observation concerns fibrillin-1, where the C-terminal 140 residues are cleaved to form the glucogenic hormone asprosin ([PMID: 36630758](https://pubmed.ncbi.nlm.nih.gov/36630758/)); no equivalent fibrillin-2 cleavage product with hormone activity is known.

**Immune system involvement.** <i class="fa-circle-xmark"></i> None. CCA has no autoimmune, immunodeficiency or chronic inflammatory component. Fbn2-null mice show increased osteolysis specifically after an inflammatory challenge (LPS-coated titanium particles), which is an inflammatory amplification of a matrix defect rather than a primary immune lesion ([PMID: 20729550](https://pubmed.ncbi.nlm.nih.gov/20729550/)).

**Tissue damage mechanisms.** Mechanical: a weakened elastic scaffold under growth and load. Oxidative stress is documented only in CCA thoracic aortic aneurysm tissue ([PMID: 40436996](https://pubmed.ncbi.nlm.nih.gov/40436996/)).

**Molecular profiling.** <i class="fa-circle-question"></i> No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or multi-omic dataset from CCA patient tissue exists in GEO, ArrayExpress, PRIDE, MetaboLights or Metabolomics Workbench. One proteomic study of microfibrils isolated from human skin and eye identified calreticulin and protein-disulfide isomerase as proteins fundamental to fibrillin microfibril biology and showed that microfibrils made in cell culture lack fibrillin-2, MFAP2 and MFAP4 ([PMID: 29453284](https://pubmed.ncbi.nlm.nih.gov/29453284/)). That is normal-tissue work, relevant as a baseline. No CRISPR or RNAi functional genomics screen targeting FBN2 in a disease-relevant readout has been published.

---

## 7. Anatomical structures affected

### Organ level

| Structure | UBERON | Involvement | Manifestation |
|---|---|---|---|
| Vertebral column | UBERON:0002412 vertebra | Primary | Kyphoscoliosis, progressive |
| Elbow joint | UBERON:0001485 | Primary | Limited extension |
| Knee joint | UBERON:0001465 | Primary | Limited extension |
| Manual digit | UBERON:0002389 | Primary | Arachnodactyly, camptodactyly, adducted thumb |
| External ear / auricle | UBERON:0001757 | Primary | Crumpled superior helix |
| Skeletal muscle | UBERON:0001134 | Primary | Muscular hypoplasia, calf predominant |
| Long bone | UBERON:0002495 | Primary | Dolichostenomelia, bowing |
| Hip joint | UBERON:0001464 | Primary | Contracture |
| Pes / foot | UBERON:0000982 | Primary | Talipes equinovarus |
| Hard palate | UBERON:0003216 | Secondary | High arched palate |
| Mandible | UBERON:0001684 | Secondary | Micrognathia |
| Aorta / aortic root | UBERON:0000947 / UBERON:0004178 | Secondary, minority | Root dilatation, aneurysm |
| Mitral valve | UBERON:0002134 | Secondary, minority | Prolapse |
| Lens of eye | UBERON:0000965 | Secondary, very rare | Ectopia lentis |
| Middle and inner ear | UBERON:0001756 / UBERON:0001846 | Secondary, single report | Dysplasia with hearing loss ([PMID: 30579083](https://pubmed.ncbi.nlm.nih.gov/30579083/)) |
| Lung | UBERON:0002048 | Tertiary | Restrictive deficit from severe kyphoscoliosis |

**Body systems:** musculoskeletal (primary), connective tissue (primary), cardiovascular (secondary, minority), ocular (very rare), auditory (rare), respiratory (as a complication of spinal deformity). Nervous system involvement is absent; intelligence is normal.

### Tissue and cell level

Connective tissue is the affected tissue class: tendon, ligament, joint capsule, perichondrium, periosteum, perimysium, elastic cartilage of the auricle, aortic tunica media, periodontal ligament. Epithelial, haematopoietic and nervous tissue are spared.

| Cell type | CL term | Role |
|---|---|---|
| Fibroblast | CL:0000057 | Secretes fibrillin-2, assembles microfibrils |
| Osteoblast | CL:0000062 | Maturation blunted by excess TGF-beta; osterix and collagen I down |
| Osteoclast | CL:0000092 | Activity increased via osteoblast RANKL |
| Chondrocyte | CL:0000138 | Growth plate differentiation delayed in related fibrillin-pathway mutants ([PMID: 31201465](https://pubmed.ncbi.nlm.nih.gov/31201465/)) |
| Tendon cell / tenocyte | CL:0000388 | Tendon growth depends on correct microfibril composition ([PMID: 30738849](https://pubmed.ncbi.nlm.nih.gov/30738849/)) |
| Skeletal muscle fibre | CL:0008002 | Reduced force, centrally nucleated fibres in Fbn2 mutant mice |
| Limb bud mesenchymal cell | CL:0000134 | Fails to respond to BMP-7 and BMP-4 |
| Smooth muscle cell of aorta | CL:0002539 | Aortic media, minority involvement |

Fibrillin-2 expression in developing tissues is documented directly: in developing tooth and periodontal ligament "Fibrillin-2 was expressed with a liner appearance, running parallel to the root axis in PDL, and was partially co-expressed with cytokeratin 14 expression in Hertwig's epithelial root sheath", preceding fibrillin-1 ([PMID: 25524144](https://pubmed.ncbi.nlm.nih.gov/25524144/)). In the developing human eye each fibrillin isoform was found in vascular structures bridging the ciliary body and lens, in the hyaloid vasculature and retina ([PMID: 25406291](https://pubmed.ncbi.nlm.nih.gov/25406291/)).

### Subcellular level

| Compartment | GO CC term | Relevance |
|---|---|---|
| Microfibril | GO:0001527 | The assembly that is disrupted |
| Extracellular matrix | GO:0031012 | Site of fibrillin-2 deposition |
| Extracellular region | GO:0005576 | Secreted protein |
| Endoplasmic reticulum | GO:0005783 | Folding and disulfide formation; rER retention of the mouse Mp mutant protein with UPR ([PMID: 24348270](https://pubmed.ncbi.nlm.nih.gov/24348270/)) |
| Golgi apparatus | GO:0005794 | O-glucosylation of EGF repeats by POGLUT2/3 occurs in the secretory pathway |

### Lateralization

Bilateral and largely symmetric. Joint contractures, arachnodactyly, camptodactyly and crumpled ears affect both sides. Scoliosis is by definition asymmetric in the coronal plane, with curve laterality not systematically reported. The mouse Fbn2-null syndactyly is described as bilateral ([PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/)).

---

## 8. Temporal development

**Onset:** congenital (HP:0003577), annotated in 5 of 5 HPO reports with onset data. Contractures, arachnodactyly and the ear anomaly are present at birth. Prenatal detection is possible from the second trimester by ultrasound. One newborn case was recognised when "it was noted that the infant could not extend either elbow past 90 degrees" ([PMID: 16800419](https://pubmed.ncbi.nlm.nih.gov/16800419/)).

**Onset pattern:** chronic and static at presentation, with no acute phase.

**Stages.** No formal staging system exists for CCA. A practical three-stage description follows from the natural history:

| Stage | Age | Features | Direction |
|---|---|---|---|
| Neonatal | Birth to 1 year | Contractures, camptodactyly, crumpled ears, muscular hypoplasia | Contractures begin to improve |
| Childhood | 1 to 10 years | Residual camptodactyly, arachnodactyly, dolichostenomelia; scoliosis appears | <i class="fa-arrow-trend-up"></i> Spinal curve begins |
| Adolescent and adult | 10 years onward | Kyphoscoliosis reaching severe magnitude; aortic surveillance in a minority | <i class="fa-arrow-trend-up"></i> Curve progresses; contractures stable with residuum |

**Progression rate.** Contractures: spontaneous improvement in 94% of cases ([PMID: 4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/)). Scoliosis: rapid in the infantile and juvenile group, with the curve reaching a mean of 85 degrees by a mean age at surgery of 11.5 years in the pooled surgical series. "The latter, the most important clinical feature of this rare condition, presents in the infantile and juvenile age group and has a tendency to rapid progression. Bracing often fails to control the scoliosis and surgery is the recommended treatment" ([PMID: 16172901](https://pubmed.ncbi.nlm.nih.gov/16172901/)).

**Course pattern.** Mixed: improving for the joints, progressive for the spine, stable for arachnodactyly and the ear. Duration is lifelong.

**Remission.** Spontaneous partial remission of contractures and camptodactyly is the rule, with a residuum that always remains ([PMID: 16740166](https://pubmed.ncbi.nlm.nih.gov/16740166/)). No treatment-induced remission of the underlying disorder exists.

**Critical periods.** Fetal life is the window in which the lesion is laid down and the only window in which a hypothetical corrective therapy acting on fibrillin-2 could work, because FBN2 is a fetal gene replaced by FBN1 postnatally ([PMID: 25406291](https://pubmed.ncbi.nlm.nih.gov/25406291/)). The practical intervention window is infancy to early adolescence for the spine, before the curve becomes rigid.

---

## 9. Inheritance and population

**Inheritance:** autosomal dominant (HP:0000006). Vertical transmission across three generations is documented ([PMID: 42305963](https://pubmed.ncbi.nlm.nih.gov/42305963/)).

**Prevalence and incidence.** <i class="fa-triangle-exclamation"></i> **No validated estimate exists.** Orphanet (ORPHA:115) publishes no prevalence figure; the API returns an exact GARD mapping (GARD:5899) and ICD attributions but no epidemiological point estimate. The frequently circulated figure of about 1 in 10,000 has no registry source and should be recorded as an estimate, not a measurement. The upper bound available from data is indirect: if the recurrent exon 1-8 FBN2 deletion (1 in 423) were causal, prevalence would be 24-fold higher than the quoted estimate, and it is not ([PMID: 32702406](https://pubmed.ncbi.nlm.nih.gov/32702406/)). No incidence figure is available.

**Penetrance.** Reported as complete or near-complete for the classic central-region alleles, with highly variable expressivity. The quantitative penetrance statement available from this investigation is a negative one: for the exon 1-8 deletion, 0 affected among 125 carriers gives a 95% upper bound of 2.4%.

**Expressivity.** Variable within and between families. The same variant can give a severe neonatal phenotype in a child and only dolichostenomelia with arachnodactyly in the transmitting parent ([PMID: 6834743](https://pubmed.ncbi.nlm.nih.gov/6834743/), [PMID: 16800419](https://pubmed.ncbi.nlm.nih.gov/16800419/), [PMID: 42305963](https://pubmed.ncbi.nlm.nih.gov/42305963/)).

**Genetic anticipation.** <i class="fa-circle-xmark"></i> Not applicable. CCA is not a repeat expansion disorder and no anticipation has been reported.

**Germline mosaicism.** <i class="fa-circle-question"></i> Not documented in CCA. De novo variants occur and parental mosaicism is a theoretical recurrence risk in counselling, but no confirmed case is published.

**Founder effects.** The one documented founder allele in FBN2 is benign: the exon 1-8 deletion, 96.4% Ashkenazi, allele incidence 0.36% (18/4,961) in that group ([PMID: 32702406](https://pubmed.ncbi.nlm.nih.gov/32702406/)). No pathogenic FBN2 founder allele has been reported.

**Consanguinity.** No role. CCA is dominant, and consanguinity does not increase risk.

**Carrier frequency.** Not applicable to a dominant disorder. The relevant frequency is the population frequency of pathogenic FBN2 alleles, which is not separately estimable because most are private.

**Population demographics.** Reported cases come from Europe, North America, the Middle East and East Asia, with a large recent case series literature from China. No ethnic group has a demonstrated excess. Sex ratio approximately 1:1, with no evidence of sex-biased severity. Age distribution spans all ages; diagnosis clusters in the neonatal period and in childhood at the time of scoliosis presentation.

**Geographic distribution of specific variants.** No pathogenic FBN2 variant shows a geographic concentration. The benign exon 1-8 deletion is concentrated in Ashkenazi Jewish populations.

---

## 10. Diagnostics

### Diagnostic yield of FBN2 sequencing

<i class="fa-triangle-exclamation"></i> **Full FBN2 gene sequencing resolves only 43.8% of clinically diagnosed CCA.** "We directly sequenced the entire FBN2 gene in 32 probands clinically diagnosed with CCA. In 14 probands, we found 13 new and one previously described FBN2 mutation including a mutation in exon 17, expanding the region in which FBN2 mutations occur in CCA" ([PMID: 19006240](https://pubmed.ncbi.nlm.nih.gov/19006240/)). 14/32 = 43.8%, 95% Jeffreys CI 27.7% to 60.9%.

Two consequences. A negative FBN2 result does not exclude CCA. Candidate explanations are deep intronic and regulatory variants outside exon-directed capture, mosaicism, locus heterogeneity with a second unidentified gene, and phenocopies from distal arthrogryposis genes. The exon 17 variant from that same series means the exon 23-34 hotspot must not be used to restrict the sequenced interval. The hotspot is a prior for interpretation, not a boundary for capture.

### Recommended testing approach

| Modality | Utility in CCA | Comment |
|---|---|---|
| Single gene FBN2 sequencing | Primary. All 65 coding exons plus splice regions | 43.8% yield in clinically typical patients |
| Gene panel (connective tissue / aortopathy / arthrogryposis) | Good first line | Must cover full FBN2 plus FBN1 and distal arthrogryposis genes for differential |
| Whole exome sequencing | Established route | Used in [PMID: 37962692](https://pubmed.ncbi.nlm.nih.gov/37962692/) (trio WES, prenatal), [PMID: 33638605](https://pubmed.ncbi.nlm.nih.gov/33638605/), [PMID: 32335871](https://pubmed.ncbi.nlm.nih.gov/32335871/), [PMID: 42305963](https://pubmed.ncbi.nlm.nih.gov/42305963/), [PMID: 27196565](https://pubmed.ncbi.nlm.nih.gov/27196565/) |
| Whole genome sequencing | Useful for the 56% unsolved fraction | Covers deep intronic and regulatory variants; no published CCA yield |
| RNA studies (RT-PCR, minigene) | Required for splice-region VUS | RT-PCR showed in-frame exon 27 skipping ([PMID: 37962692](https://pubmed.ncbi.nlm.nih.gov/37962692/)); a minigene assay showed an exon-edge missense variant does not affect splicing ([PMID: 39911746](https://pubmed.ncbi.nlm.nih.gov/39911746/)) |
| Chromosomal microarray | Detects FBN2 CNVs, with a serious pitfall | The exon 1-8 deletion (1 in 423) is benign and must be filtered by population frequency before reporting |
| Karyotype, FISH | No role | No recurrent cytogenetic abnormality in CCA |
| mtDNA testing, repeat expansion testing | <i class="fa-circle-xmark"></i> Not applicable | CCA is neither mitochondrial nor a repeat disorder |

### ACMG/AMP interpretation rules derived here

The three variant signatures translate directly into evidence weighting for a novel FBN2 variant in a patient with typical CCA:

| Feature | OR versus benign | Suggested use |
|---|---|---|
| Cysteine created or destroyed | 348 (95% CI 66-1,850) | Strong supporting evidence toward pathogenic |
| Located in a cbEGF domain | 6.74 (95% CI 3.53-12.90) | PM1 domain-hotspot criterion |
| Located in exons 23-34 | 14.4 (95% CI 9.57-21.60) | PM1 regional support |
| FBN2 deletion | <i class="fa-circle-xmark"></i> | Requires population-frequency filtering before being called causal |
| Predicted in-frame skipping of a cbEGF exon | Mechanistically equivalent to a cysteine substitution | Supports pathogenic; order an RNA assay |
| Predicted frameshifted skipping with NMD | Haploinsufficiency is tolerated | Weak support for classic CCA |

### Laboratory tests, biomarkers, imaging, functional tests

- **Laboratory tests:** <i class="fa-circle-xmark"></i> no biochemical or enzymatic test exists. Routine chemistry is normal.
- **Biomarkers:** <i class="fa-circle-xmark"></i> no validated circulating protein, metabolite or imaging biomarker. There is no FDA-listed biomarker for CCA. Circulating TGF-beta has been explored in Marfan syndrome but not validated in CCA.
- **Imaging:** spine radiographs with Cobb angle measurement (the operative measurement in this disease), hand and long bone radiographs for arachnodactyly and bowing, echocardiography for aortic root dimension and mitral valve, CT or MRI of the temporal bone where hearing loss is present ([PMID: 30579083](https://pubmed.ncbi.nlm.nih.gov/30579083/)), craniospinal imaging where cervical anomaly is suspected ([PMID: 25493702](https://pubmed.ncbi.nlm.nih.gov/25493702/)).
- **Functional tests:** pulmonary function testing where kyphoscoliosis is severe. Intraoperative neuromonitoring during spinal deformity surgery is a required functional safeguard; one critical event occurred in 8 patients with no postoperative deficit ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)).
- **Electrophysiology, biopsy, histopathology:** no diagnostic role. Muscle biopsy is normal or shows non-specific hypoplasia. Skin biopsy for fibroblast culture is a research tool rather than a diagnostic test.

### Clinical criteria and differential diagnosis

No formal consensus criteria of the Ghent-nosology type exist for CCA. Diagnosis rests on the combination of congenital contractures, arachnodactyly, camptodactyly and the crumpled superior helix, with molecular confirmation.

| Differential | Distinguishing features |
|---|---|
| Marfan syndrome (FBN1) | Ectopia lentis and aortic dilatation are common; crumpled ears and congenital contractures are absent. Neonatal MFS can overlap: a deletion of FBN1 exons 7-30 "overlapped with the exon deletion hotspot region associated with neonatal Marfan syndrome" ([PMID: 38791509](https://pubmed.ncbi.nlm.nih.gov/38791509/)) |
| Distal arthrogryposis types 1 and 2 | Clenched fists with overlapping fingers, positional foot deformities, no crumpled ear, no dolichostenomelia ([PMID: 7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/)) |
| Arthrogryposis multiplex congenita | Non-progressive, often neurogenic or myopathic, no marfanoid habitus ([PMID: 6834743](https://pubmed.ncbi.nlm.nih.gov/6834743/)) |
| Weill-Marchesani syndrome (ADAMTS10, ADAMTS17, FBN1) | Short stature, brachydactyly, ectopia lentis, thick skin ([PMID: 30060141](https://pubmed.ncbi.nlm.nih.gov/30060141/), [PMID: 28176809](https://pubmed.ncbi.nlm.nih.gov/28176809/)) |
| Geleophysic dysplasia (FBN1, ADAMTSL2) | Severe short stature with progressive contractures, cardiac and skin anomalies ([PMID: 30738849](https://pubmed.ncbi.nlm.nih.gov/30738849/)) |
| Osteogenesis imperfecta (COL1A1, COL1A2) | Fractures, blue sclerae; can co-occur with FBN2 variants in one pedigree ([PMID: 35804365](https://pubmed.ncbi.nlm.nih.gov/35804365/)) |

### Prenatal and preimplantation diagnosis

Fetal ultrasound distinguishes CCA from Marfan syndrome: "During the fetal period, observation of arachnodactyly and folded fingers by fetal ultrasound is the means of differential diagnosis between these two diseases" ([PMID: 33649036](https://pubmed.ncbi.nlm.nih.gov/33649036/)). Molecular prenatal diagnosis by amniocentesis after identification of the familial variant is established ([PMID: 32335871](https://pubmed.ncbi.nlm.nih.gov/32335871/), [PMID: 33638605](https://pubmed.ncbi.nlm.nih.gov/33638605/)). Preimplantation genetic diagnosis by trophectoderm biopsy with multiple displacement amplification, direct mutation sequencing and NGS SNP haplotyping has been performed for CCA with confirmation at 21 weeks and live birth: "After PGD, B4 was unaffected by CCA and SBMA. B5 was affected by CCA and carried SBMA" ([PMID: 27393415](https://pubmed.ncbi.nlm.nih.gov/27393415/)).

### Screening

No newborn screening or population carrier screening exists or is warranted. Cascade testing of at-risk relatives after a familial variant is identified is the applicable screening approach, combined with clinical examination of apparently unaffected parents for mild expression.

---

## 11. Outcome and prognosis

**Survival and life expectancy.** Normal in the classic form. The syndrome "has a relatively favorable prognosis" ([PMID: 6834743](https://pubmed.ncbi.nlm.nih.gov/6834743/)). <i class="fa-circle-question"></i> No 5-year or 10-year survival figure, no mortality rate and no disease-specific mortality figure has been published, because no registry or natural history cohort exists. A severe neonatal form resulting from new mutations is recognised and carries higher early mortality ([PMID: 25493702](https://pubmed.ncbi.nlm.nih.gov/25493702/)), but is not quantified.

**Morbidity.** Driven by two features: kyphoscoliosis (about 46% of patients, progressive, often requiring surgery) and, in a minority, aortic root dilatation. Residual camptodactyly persists in all patients who had it.

### Scoliosis surgical outcomes, pooled

{{figure:plot_4.png|caption=Pooled scoliosis surgical correction in Beals syndrome across the only two published series, n=14. Sample-size weighted mean preoperative Cobb angle is 85.0 degrees with 52.6% immediate correction and a 25% unplanned return-to-theatre rate.}}

| Series | n | Mean age | Pre-op Cobb | Immediate post-op | Correction | Final follow-up | Revision |
|---|---|---|---|---|---|---|---|
| Datcu 2025 ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)) | 8 genetically confirmed | 11.5 y | 82.3° | 42.1° | 48.8% | 46.5° (43.5%) | 2/8 (25%) implant dislodgement |
| Wang 2008 ([PMID: 18646717](https://pubmed.ncbi.nlm.nih.gov/18646717/)) | 6 | 5-14 y | 88.6° scoliosis, 93.6° kyphosis | 37.6° / 38.6° | 62.3% / 68.7% | not stated | 1/4 followed, screw loosening |
| **Pooled (weighted)** | **14** | - | **85.0°** | - | **52.6%** | - | **25%** |

Primary quotes: "The preoperative coronal Cobb was 82.3° which improved to 42.1°(46.8% correction), and 46.5° (43.5% correction) at final follow-up" ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)); "After operation the average Cobb angle of the scoliosis and kyphosis were 37.6 degrees (35 degrees-52 degrees) and 38.6 degrees (28 degrees-54 degrees) immediately, with 62.3% and 68.7% curve correction respectively" ([PMID: 18646717](https://pubmed.ncbi.nlm.nih.gov/18646717/)).

The 25% revision rate reflects poor implant purchase in connective tissue with a defective microfibrillar scaffold. Halo-gravity traction was used preoperatively in 3 of 8 patients, and 4 of 8 had cardiovascular abnormalities requiring treatment, which means echocardiography must precede spinal surgery in every CCA patient.

**Complications.** Progressive kyphoscoliosis with restrictive lung disease; aortic root dilatation and dissection risk in a minority; implant failure after spinal instrumentation; patellar subluxation; hearing loss where middle and inner ear dysplasia is present.

**Recovery potential.** Contractures: substantial spontaneous recovery with a permanent residuum. Spine: surgery achieves about half the correction with a small loss over follow-up (4.4 degrees in the Datcu series). No recovery of the underlying matrix defect is possible.

**Prognostic factors.** Severity of the neonatal presentation, rate of early curve progression, and the presence of cardiovascular involvement. The strongest reported genotype-prognosis association is that variants outside the central region, particularly exons 31 to 35, associate with severe cardiovascular phenotype ([PMID: 38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/)) and with thoracic aortic disease without full CCA ([PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)).

**Prognostic biomarkers.** <i class="fa-circle-xmark"></i> None validated. Cobb angle and aortic root z-score are the operative prognostic measurements, which are clinical rather than molecular.

**Quality of life measures.** <i class="fa-circle-question"></i> No EQ-5D, SF-36 or PROMIS data for any CCA cohort.

---

## 12. Treatment

Management is entirely symptomatic. No disease-modifying therapy exists, and ClinicalTrials.gov API v2 returns only 2 studies for each of "congenital contractural arachnodactyly", "Beals syndrome" and "FBN2", neither of which is a CCA treatment trial: NCT03440697 is an observational aortopathy genetics study and NCT06720883 is an unrelated cholangiocarcinoma surgical study. <i class="fa-circle-xmark"></i> **No interventional trial of any CCA-specific therapy is registered.**

| Intervention | NCIT term | Indication | Evidence |
|---|---|---|---|
| Physical therapy | NCIT:C15415 (Physical Therapy) | Joint contractures, camptodactyly | Standard of care; contractures improve spontaneously in 94% ([PMID: 4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/)) |
| Occupational therapy | NCIT:C15417 (Occupational Therapy) | Hand function, residual camptodactyly | Standard of care |
| Orthotic bracing | NCIT:C50082 (Brace) | Scoliosis, foot deformity | Often fails for the spinal curve ([PMID: 16172901](https://pubmed.ncbi.nlm.nih.gov/16172901/)) |
| Spinal fusion with instrumentation | NCIT:C51658 (Spinal Fusion) | Progressive kyphoscoliosis | 52.6% weighted correction, 25% revision, n=14 |
| Growth-friendly non-fusion instrumentation | NCIT:C15329 (Orthopedic Surgery) | Infantile and juvenile scoliosis | Non-fusion technique reported ([PMID: 16172901](https://pubmed.ncbi.nlm.nih.gov/16172901/)) |
| Halo-gravity traction | NCIT:C15329 (Orthopedic Surgery) | Severe rigid curves preoperatively | Used in 3/8 ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)) |
| Beta blocker therapy | NCIT:C2039 (Adrenergic beta-Antagonist) | Aortic root dilatation | Extrapolated from Marfan syndrome; no CCA trial |
| Angiotensin receptor blocker (losartan) | NCIT:C29172 (Losartan) | Aortic root dilatation, TGF-beta antagonism | Mechanistically plausible from the TGF-beta branch; no CCA trial |
| Echocardiographic surveillance | NCIT:C16501 (Echocardiography) | All patients, especially before spinal surgery | 4/8 surgical patients had cardiovascular abnormality requiring treatment ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)); periodic eye and echocardiographic evaluation of all CCA patients recommended ([PMID: 1308360](https://pubmed.ncbi.nlm.nih.gov/1308360/)) |
| Genetic counselling | NCIT:C15648 (Genetic Counseling) | All families | 50% recurrence risk per pregnancy |
| Intraoperative neuromonitoring | NCIT:C116473 (Intraoperative Neurophysiological Monitoring) | Spinal deformity surgery | 1/8 critical event with no deficit ([PMID: 39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/)) |

**Pharmacogenomics.** <i class="fa-circle-xmark"></i> No PharmGKB or CPIC entry for FBN2. No genotype-guided dosing applies.

**Gene therapy, cell therapy, RNA therapy, targeted therapy, immunotherapy.** <i class="fa-circle-xmark"></i> None exist for CCA. The biology is unfavourable for gene replacement: FBN2 is a 2,912-residue secreted protein assembled into a multimeric extracellular polymer during fetal life, and the disease allele acts by dominant negative poisoning, so correction would require allele-specific silencing (ASO or siRNA targeting the mutant transcript) applied in utero. No such approach has been attempted. Allele-specific knockdown is the mechanistically coherent target, since the data here show that losing one FBN2 allele is tolerated.

**Treatment outcomes and adverse events.** The only quantified outcomes are the surgical ones above. Adverse events reported: implant dislodgement requiring unplanned return to theatre in 2 of 8, screw loosening requiring revision in 1 of 4 followed, and one critical intraoperative neuromonitoring event without deficit. No FAERS signal exists for CCA because no CCA-specific drug exists.

**Treatment algorithm.** At diagnosis: confirm molecularly, examine both parents, obtain baseline echocardiography and spine radiographs. Infancy: physiotherapy and serial splinting for contractures, expectant management as they improve. Childhood: serial Cobb angle measurement, orthotic bracing with the expectation that it will often fail, early referral to a spinal deformity service. Adolescence: surgical correction with growth-friendly or fusion constructs depending on skeletal maturity, with preoperative echocardiography and intraoperative neuromonitoring mandatory. Lifelong: echocardiographic surveillance of aortic root dimension in any patient with dilatation, with beta blocker or ARB therapy by extrapolation from Marfan protocols.

---

## 13. Prevention

**Primary prevention.** <i class="fa-circle-xmark"></i> Not possible for an individual with a pathogenic FBN2 variant. At the family level, preimplantation genetic diagnosis prevents transmission and has been performed for CCA ([PMID: 27393415](https://pubmed.ncbi.nlm.nih.gov/27393415/)). Prenatal diagnosis with informed reproductive choice is the alternative ([PMID: 33638605](https://pubmed.ncbi.nlm.nih.gov/33638605/), [PMID: 32335871](https://pubmed.ncbi.nlm.nih.gov/32335871/)). No vaccination, dietary or behavioural measure applies.

**Secondary prevention.** Early detection of the spinal curve and of aortic root dilatation. "Early intervention for scoliosis can prevent morbidity later in life" ([PMID: 16740166](https://pubmed.ncbi.nlm.nih.gov/16740166/)). Serial echocardiography is recommended because the complications were under-recognised: the review of CCA found that "serial echocardiography and careful eye examinations have not become a standard of medical practice in this condition" ([PMID: 1308360](https://pubmed.ncbi.nlm.nih.gov/1308360/)). Cascade testing of relatives after a familial variant is found allows surveillance of mildly affected individuals.

**Tertiary prevention.** Surgical correction before the curve becomes rigid, growth-friendly instrumentation in young children, preoperative echocardiography before any spinal procedure, physiotherapy to preserve range of motion, and activity modification in patients with aortic dilatation.

**Screening programmes.** No newborn screening and no population carrier screening. Neither is justified: CCA is rare, has no presymptomatic treatment window and is clinically apparent at birth.

**Risk stratification.** The genotype-based stratification available is positional. Patients with variants in exons 31 to 35 warrant more intensive cardiac surveillance ([PMID: 38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/)), and patients with variants outside the central region may present with thoracic aortic disease without full CCA ([PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)).

**Counselling.** Autosomal dominant, 50% recurrence risk per pregnancy from an affected parent. Both parents of an apparently sporadic case should be examined clinically, since mild expression is common and a parent may be undiagnosed. One mother's diagnosis was made only after her newborn was examined: "A careful examination of newborn deformities and extensive history-taking from the parents can reveal previously unknown genetic traits" ([PMID: 16800419](https://pubmed.ncbi.nlm.nih.gov/16800419/)). Germline mosaicism cannot be excluded in de novo cases, so a small recurrence risk should be quoted even when both parents test negative.

**Immunization, public health and environmental interventions, prophylaxis.** <i class="fa-circle-xmark"></i> Not applicable.

---

## 14. Other species and natural disease

### Orthologs

Alliance of Genome Resources stringent orthologs of human FBN2 (HGNC:3604):

| Species | NCBI Taxon | Gene | Database ID |
|---|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | Fbn2 | MGI:95490 |
| *Rattus norvegicus* | NCBITaxon:10116 | Fbn2 | RGD:620910 |
| *Danio rerio* | NCBITaxon:7955 | fbn2 | ZFIN:ZDB-GENE-090112-4 |
| *Danio rerio* | NCBITaxon:7955 | fbn3 | ZFIN:ZDB-GENE-090112-3 |
| *Xenopus laevis* | NCBITaxon:8355 | fbn2.L, fbn2.S | Xenbase |
| *Xenopus tropicalis* | NCBITaxon:8364 | fbn2 | Xenbase |
| *Caenorhabditis elegans* | NCBITaxon:6239 | mua-3 | WB:WBGene00003482 |

Human NCBI Gene for FBN2 is 2201.

**Natural disease in other species.** <i class="fa-circle-xmark"></i> No naturally occurring FBN2 disorder equivalent to CCA is recorded in OMIA for any companion animal, livestock species or wildlife. No breed is affected, so no VBO identifier applies. All animal CCA models are engineered or ENU-induced. A review of fibrillinopathy models confirms the asymmetry: natural bovine models and engineered pig and rabbit models exist for FBN1/Marfan syndrome, while for FBN2 "Variants in FBN2 encoding fibrillin-2 cause congenital contractural arachnodactyly and mouse models for this condition have also been produced" ([PMID: 37972149](https://pubmed.ncbi.nlm.nih.gov/37972149/)).

**Veterinary relevance.** None. CCA has no veterinary importance.

**Comparative pathology.** The informative species difference is that mouse Fbn2 loss-of-function is recessive and produces syndactyly, which is not a human CCA feature, while human CCA is dominant and produces contractures, which mouse nulls do not show. This asymmetry is itself evidence for the dominant negative mechanism.

**Evolutionary conservation.** *C. elegans* mua-3 as the stringent ortholog shows that the cell-matrix attachment function of this protein family predates vertebrates. The fibrillin-3 gene is degenerate and nonfunctional in mice and rats, which complicates modelling of the full fibrillin family ([PMID: 37972149](https://pubmed.ncbi.nlm.nih.gov/37972149/)). Human eye development uses all three fibrillin isoforms including fibrillin-3, which is unique to humans among the common models ([PMID: 25406291](https://pubmed.ncbi.nlm.nih.gov/25406291/)).

**Zoonotic potential and cross-species susceptibility.** <i class="fa-circle-xmark"></i> Not applicable. CCA is genetic and not transmissible.

---

## 15. Model organisms

{{figure:plot_6.png|caption=IMPC Fbn2 knockout phenotype spectrum by organ system and the strongest individual MP terms. The skeleton and limbs dominate with syndactyly at p=3.1e-22 and decreased grip strength below p=1e-30, but no contracture term appears.}}

### Mouse alleles

| Allele | Type | Zygosity for phenotype | Defining phenotype | Reference |
|---|---|---|---|---|
| Fbn2 targeted null | Knockout | Homozygous (recessive) | Bilateral syndactyly, soft and hard tissue digit fusion preceding interdigital apoptosis | [PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/) |
| shaker-with-syndactyly (sy), chr 18 | Spontaneous | Homozygous | Syndactyly; shown allelic to Fbn2-null | [PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/) |
| Fbn2(fp) | Null | Homozygous | Syndactyly plus reduced limb strength | [PMID: 20161761](https://pubmed.ncbi.nlm.nih.gov/20161761/) |
| Mariusz | ENU amber nonsense | Homozygous | Syndactyly plus reduced limb strength, centrally nucleated fibres | [PMID: 20161761](https://pubmed.ncbi.nlm.nih.gov/20161761/) |
| Fbn2^Mp | 660 kb inversion, Fbn2-Isoc1 fusion | Dominant eye effect | rER-retained mutant protein with UPR; severe eye malformation absent from nulls | [PMID: 24348270](https://pubmed.ncbi.nlm.nih.gov/24348270/) |
| Fbn2^em1(IMPC)Rbrc | CRISPR knockout, C57BL/6N | Homozygous | 152 significant calls across 47 MP terms | MGI:6257481, IMPC |

### IMPC phenotype spectrum (Fbn2^em1(IMPC)Rbrc, homozygote)

Affected top-level systems ranked by distinct MP terms: skeleton 18, limbs/digits/tail 10, homeostasis/metabolism 6, cardiovascular 5, growth/size 4, vision/eye 4, behaviour/neurological 3, craniofacial 3, haematopoietic 2, nervous 2, integument 2, liver 1, renal 1.

Strongest individual calls: abnormal digit morphology MP:0002110 p = 1.7e-31; abnormal nail morphology MP:0000579 p = 1.7e-31; abnormal autopod morphology MP:0000572 p = 1.6e-28; **syndactyly MP:0000564 p = 3.1e-22**; **decreased grip strength MP:0010053 p < 1e-30**; abnormal femur, humerus, clavicle and fibula morphology p = 3.1e-22 each; abnormal vertebral arch morphology p = 3.1e-22; decreased body length MP:0001258 p = 2.2e-16; cornea opacity MP:0001314 p = 2.2e-19; increased bone mineral content MP:0010123 p = 4.2e-06; abnormal circulating alkaline phosphatase MP:0000202 p = 2.1e-10.

### Phenotype recapitulation

| Human CCA feature | Mouse Fbn2 model | Verdict |
|---|---|---|
| Autosomal dominant | Recessive in all four null alleles | <i class="fa-circle-xmark"></i> Not recapitulated |
| Congenital joint contractures | Absent | <i class="fa-circle-xmark"></i> Not recapitulated |
| Syndactyly | Defining homozygous phenotype | <i class="fa-circle-xmark"></i> Not a human CCA feature |
| Muscular hypoplasia, weakness | Decreased grip strength MP:0010053, reduced force, centrally nucleated fibres | <i class="fa-circle-check"></i> Recapitulated |
| Skeletal deformity | Abnormal vertebral arch, femur, humerus, clavicle, fibula; decreased body length | <i class="fa-circle-check"></i> Partially recapitulated |
| Low bone mass | Reduced bone formation, impaired osteoblast maturation | <i class="fa-circle-check"></i> Recapitulated |
| Crumpled ear | Not reported | <i class="fa-circle-question"></i> Not assessed |
| Aortic root dilatation | Cardiovascular MP terms present but not aortic dilatation | <i class="fa-circle-question"></i> Not clearly recapitulated |
| Dominant negative mechanism | Fbn2^Mp retained protein with UPR, worse than null | <i class="fa-circle-check"></i> Closest available analogue |

"In the case of Fbn2, four different mutant alleles have been described in the mouse and in all cases syndactyly was reported as the defining phenotypic feature of homozygotes" ([PMID: 20161761](https://pubmed.ncbi.nlm.nih.gov/20161761/)). "We also demonstrate that the Fbn2-null mutation is allelic to the recessive shaker-with-syndactyly (sy) locus on chromosome 18" ([PMID: 11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/)).

The Mp allele is the closest mouse analogue of a human dominant negative FBN2 allele, because the mutant protein is made, misfolds and is retained: "Fibrillin-2(Mp) forms large fibrillar structures within the rough endoplasmic reticulum (rER) associated with an unfolded protein response and quantitative mass spectrometry shows a generalised defect in protein secretion in conditioned media from mutant cells" ([PMID: 24348270](https://pubmed.ncbi.nlm.nih.gov/24348270/)). It produces defects beyond absence of the protein: "The Mp limb phenotype is consistent with that reported in Fbn2 null embryos. However, severe eye malformations, a defining feature of Mp, are not seen in Fbn2 null animals" ([PMID: 24348270](https://pubmed.ncbi.nlm.nih.gov/24348270/)).

### Model limitations

<i class="fa-triangle-exclamation"></i> No mouse carries a knock-in of a human CCA-type cbEGF cysteine substitution. Every available allele is loss of function, which is the wrong mechanism, so the models test what fibrillin-2 does rather than what the CCA allele does. The mouse genome lacks a functional Fbn3, so isoform compensation differs from human. Mouse digit development differs enough from human that syndactyly and contractures do not map onto each other.

### Related pathway models

Several engineered mouse lines inform the microfibril pathway without being CCA models: Adamts6/Adamts10 mutants showing excess fibrillin-2 with impaired cartilage BMP signaling and GDF5 sequestration ([PMID: 35503090](https://pubmed.ncbi.nlm.nih.gov/35503090/)); Adamts10 nulls in which ocular fibrillin-2 persists into adulthood because ADAMTS10 cleaves fibrillin-2 ([PMID: 30201140](https://pubmed.ncbi.nlm.nih.gov/30201140/)); Adamts17 nulls with enhanced fibrillin-2 deposition in the growth plate and reduced phospho-SMAD1 rescued by BMP treatment ([PMID: 31201465](https://pubmed.ncbi.nlm.nih.gov/31201465/)); an ADAMTS10 Weill-Marchesani CRISPR mouse with "abundant fibrillin-2 microfibrils suggesting perturbation of a developmental expression switch" ([PMID: 30060141](https://pubmed.ncbi.nlm.nih.gov/30060141/)); Adamtsl2 limb- and tendon-conditional deletions showing that "proper microfibril composition in tendons is necessary for tendon growth" ([PMID: 30738849](https://pubmed.ncbi.nlm.nih.gov/30738849/)); and Poglut2/3 double knockouts phenocopying Fbn2-null syndactyly with reduced autopod BMP signaling ([PMID: 40784523](https://pubmed.ncbi.nlm.nih.gov/40784523/), [PMID: 41955902](https://pubmed.ncbi.nlm.nih.gov/41955902/)).

**In vitro systems.** MC3T3-E1 murine preosteoblasts have been used for FBN2 knockdown and overexpression, showing effects on viability, mineralization, apoptosis and ALP/RUNX2 expression ([PMID: 39924543](https://pubmed.ncbi.nlm.nih.gov/39924543/)) and for osterix knockdown showing reciprocal induction of fibrillin-2 ([PMID: 27751812](https://pubmed.ncbi.nlm.nih.gov/27751812/)). Minigene splicing assays in pcMINI and pcMINI-C vectors have been used to test FBN2 variants for splicing effect ([PMID: 39911746](https://pubmed.ncbi.nlm.nih.gov/39911746/)). <i class="fa-circle-question"></i> No patient-derived iPSC line, organoid or CCA fibroblast repository has been reported.

**Model resources.** MGI (MGI:95490), IMPC (Fbn2^em1(IMPC)Rbrc, MGI:6257481), RGD (RGD:620910), ZFIN, Xenbase, WormBase, Alliance of Genome Resources.

---

## Mechanistic model and interpretation

{{figure:plot_9.png|caption=Consolidated forest plot of the three independent variant-level signatures separating pathogenic from benign FBN2 variants in ClinVar, with Woolf 95% confidence intervals and Haldane correction. Cysteine involvement is the strongest discriminator at OR 348.}}

The three ClinVar signatures are nested but not redundant: the cysteine signal operates within the domain signal, and the exon signal localises both to the central third of the protein. Together they define the CCA allele: a cysteine substitution in a calcium-binding EGF domain of the central region.

| Signature | Pathogenic | Benign | OR (95% CI, Haldane) | p |
|---|---|---|---|---|
| Cysteine created or destroyed | 73.1% (68/93) | 0.51% (1/195) | 348.3 (65.6-1,849.6) | 1.45e-43 |
| Exon 23-34 location | 75.9% (104/137) | 17.8% (329/1,847) | 14.38 (9.57-21.60) | 3.80e-45 |
| cbEGF domain location | 90.4% (94/104) | 57.2% (642/1,123) | 6.74 (3.53-12.90) | 9.13e-13 |

### Why dominant negative and not haploinsufficiency

| Line of evidence | Observation | What it rules out |
|---|---|---|
| <i class="fa-dna"></i> Constraint paradox | pLI 1.00, LOEUF 0.347, 105 observed versus 355.6 expected LoF, yet truncating alleles are 7.2% of the pathogenic spectrum | LoF as the CCA mechanism, despite strong selection against LoF |
| <i class="fa-database"></i> Population CNV | Exon 1-8 deletion in 125/52,879 (1 in 423), 0 affected, penetrance upper bound 2.4%, 24-fold mismatch with prevalence | Whole-region deletion as a cause of CCA |
| <i class="fa-microscope"></i> Mouse genetics | Four independent Fbn2 LoF alleles recessive, giving syndactyly; Fbn2^Mp retained protein worse than null | Dosage reduction as sufficient to cause disease |
| <i class="fa-table"></i> Allele class | 76% of pathogenic alleles preserve the reading frame (56.4% missense/in-frame plus 19.4% in-frame splice) | Nonsense-mediated decay as the route to disease |

The disease allele must be translated, secreted and built into the microfibril to disrupt it. That is the structural requirement for a dominant negative protein, and it explains every piece of the data at once: why missense dominates, why cysteines dominate within missense, why the cbEGF domain class dominates within position, why in-frame splice skipping behaves like missense, why FBN2 deletion carriers are healthy, and why the mouse nulls fail to phenocopy.

### What the mechanism predicts for the clinic

A non-central-region or truncating FBN2 allele should give something other than classic CCA. It does: a 5' exon 9-11 deletion gave short stature and brachydactyly ([PMID: 40199564](https://pubmed.ncbi.nlm.nih.gov/40199564/)), and variants outside the central region gave thoracic aortic disease with only 20% meeting CCA scoring criteria ([PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)). The fetal expression of FBN2 and its postnatal replacement by FBN1 explains the whole temporal profile in one step: congenital onset, contracture improvement, progressive kyphoscoliosis.

---

## Evidence base

### Human clinical evidence

| PMID | Contribution | Relation to findings |
|---|---|---|
| [19006240](https://pubmed.ncbi.nlm.nih.gov/19006240/) | 32 probands sequenced, 14 solved; exon 17 variant found | Supports the 43.8% yield and extends the mutational region beyond exons 23-34 |
| [32702406](https://pubmed.ncbi.nlm.nih.gov/32702406/) | 52,879 microarrays, 125 FBN2 exon 1-8 deletion carriers, 0 affected, 96.4% Ashkenazi | Refutes the deletion as causal; supports dominant negative |
| [4017278](https://pubmed.ncbi.nlm.nih.gov/4017278/) | 29 kindreds reviewed; core feature list; 94% spontaneous improvement of contractures | Supports the phenotype frequency profile and the natural history split |
| [16740166](https://pubmed.ncbi.nlm.nih.gov/16740166/) | Contractures improve, residual camptodactyly remains, early scoliosis intervention prevents morbidity | Supports the surveillance and treatment priorities |
| [7815423](https://pubmed.ncbi.nlm.nih.gov/7815423/) | Aortic root dilatation and ectopia lentis described very occasionally | Challenges the HPO 11/22 cardiovascular numerators as ascertainment-inflated |
| [39466540](https://pubmed.ncbi.nlm.nih.gov/39466540/) | 8 genetically confirmed patients, Cobb 82.3° to 42.1°, 25% revision | Primary source for the pooled surgical outcome |
| [18646717](https://pubmed.ncbi.nlm.nih.gov/18646717/) | 6 patients, 62.3% and 68.7% correction of scoliosis and kyphosis | Second series in the pooled 14-patient estimate |
| [16172901](https://pubmed.ncbi.nlm.nih.gov/16172901/) | Bracing often fails, rapid progression, non-fusion surgical technique | Supports surgery as the treatment for the spine |
| [40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/) | 60% thoracic aortic disease, only 20% meeting CCA criteria, with variants outside the central region | Supports region-dependent phenotype |
| [38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/) | c.4472-3C>A causes in-frame exon 35 skipping; exons 31-35 proposed as cardiovascular hotspot | Supports the splice class acting in frame and gives a risk-stratification rule |
| [40199564](https://pubmed.ncbi.nlm.nih.gov/40199564/) | Exon 9-11 deletion gives short stature and brachydactyly | Supports the prediction that non-central-region loss gives a different phenotype |
| [27393415](https://pubmed.ncbi.nlm.nih.gov/27393415/) | Successful preimplantation genetic diagnosis for CCA | Supports PGD as the one primary prevention option |
| [33649036](https://pubmed.ncbi.nlm.nih.gov/33649036/) | Fetal ultrasound of arachnodactyly and folded fingers separates CCA from Marfan | Supports prenatal differential diagnosis |
| [40436996](https://pubmed.ncbi.nlm.nih.gov/40436996/) | Antioxidant enzyme activities and oxidative stress markers decreased in CCA thoracic aortic aneurysm tissue | The only direct human tissue measurement, supporting branch D |
| [1308360](https://pubmed.ncbi.nlm.nih.gov/1308360/) | Ectopia lentis with aortic root dilatation; serial echo and eye exam not standard practice | Supports the surveillance recommendation |
| [30579083](https://pubmed.ncbi.nlm.nih.gov/30579083/) | Middle and inner ear dysplasia with temporal encephalocele | Extends the anatomical involvement |
| [25493702](https://pubmed.ncbi.nlm.nih.gov/25493702/) | Foramen magnum narrowing with C2-C3 fusion; neonatal form from new mutations | Extends the anatomical involvement |
| [16800419](https://pubmed.ncbi.nlm.nih.gov/16800419/) | Newborn diagnosis leading to recognition of an undiagnosed affected mother | Supports examining both parents in counselling |
| [6834743](https://pubmed.ncbi.nlm.nih.gov/6834743/) | Mild form limited to dolichostenomelia and arachnodactyly; favourable prognosis | Supports variable expressivity |
| [7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/) | Distal arthrogryposis nosology including CCA; postulated tendon attachment defects | Supports the differential and the tendon step in branch B |

### Variant-level and in vitro evidence

| PMID | Contribution |
|---|---|
| [39310807](https://pubmed.ncbi.nlm.nih.gov/39310807/) | States the disulfide-disruption mechanism for cysteine variants |
| [36936417](https://pubmed.ncbi.nlm.nih.gov/36936417/) | Structural modelling showing CCA variants break disulfide bonds |
| [27196565](https://pubmed.ncbi.nlm.nih.gov/27196565/) | p.C1257R in the 19th cbEGF domain, conserved across species |
| [37962692](https://pubmed.ncbi.nlm.nih.gov/37962692/) | RT-PCR showing in-frame exon 27 skipping destroying the 17th cbEGF domain |
| [39911746](https://pubmed.ncbi.nlm.nih.gov/39911746/) | Minigene assay showing an exon-edge missense variant acts on protein structure, not splicing |
| [35598270](https://pubmed.ncbi.nlm.nih.gov/35598270/) | c.533-1G>C activating a cryptic acceptor with premature termination |
| [42299845](https://pubmed.ncbi.nlm.nih.gov/42299845/) | Independent statement that most of about 200 FBN2 variants are in exons 24-35 |
| [42305963](https://pubmed.ncbi.nlm.nih.gov/42305963/) | Three-generation family with p.Y1306D; phenotypic heterogeneity |
| [33638605](https://pubmed.ncbi.nlm.nih.gov/33638605/), [32335871](https://pubmed.ncbi.nlm.nih.gov/32335871/) | WES plus Sanger with prenatal diagnosis |
| [35804365](https://pubmed.ncbi.nlm.nih.gov/35804365/) | COL1A2 plus FBN2 double heterozygote with more severe skeletal phenotype; FBN2 is the only gene reported to cause CCA |
| [38791509](https://pubmed.ncbi.nlm.nih.gov/38791509/) | FBN1 exon 7-30 deletion in neonatal Marfan; compound heterozygous FBN2 variants in a D-TGA infant |
| [37108724](https://pubmed.ncbi.nlm.nih.gov/37108724/) | Atomic force microscopy showing MFS fibrillin-1 microfibrils are thinner than non-MFS |
| [29453284](https://pubmed.ncbi.nlm.nih.gov/29453284/) | Proteomics of human skin and eye microfibrils; cultured microfibrils lack fibrillin-2 |

### Model organism evidence

| PMID | Contribution |
|---|---|
| [11470817](https://pubmed.ncbi.nlm.nih.gov/11470817/) | Fbn2-null mouse, bilateral syndactyly, allelism with sy, Fbn2-Bmp7 genetic interaction |
| [20855508](https://pubmed.ncbi.nlm.nih.gov/20855508/) | Low bone mass from improper latent TGF-beta activation blunting osterix and collagen I |
| [20729550](https://pubmed.ncbi.nlm.nih.gov/20729550/) | RANKL up-regulation secondary to heightened TGF-beta; TGF-beta antagonism improves osteolysis |
| [20161761](https://pubmed.ncbi.nlm.nih.gov/20161761/) | ENU Mariusz allele, four alleles all giving syndactyly, allelic complementation for muscle weakness |
| [24348270](https://pubmed.ncbi.nlm.nih.gov/24348270/) | Fbn2^Mp retained protein with UPR, severe eye malformation absent from nulls |
| [35503090](https://pubmed.ncbi.nlm.nih.gov/35503090/) | ADAMTS6/10 proteolysis of fibrillin-2 required for skeletal development |
| [40784523](https://pubmed.ncbi.nlm.nih.gov/40784523/), [41955902](https://pubmed.ncbi.nlm.nih.gov/41955902/) | POGLUT2/3 O-glucosylation; DKO syndactyly with reduced autopod BMP signaling |
| [30201140](https://pubmed.ncbi.nlm.nih.gov/30201140/), [31201465](https://pubmed.ncbi.nlm.nih.gov/31201465/), [28176809](https://pubmed.ncbi.nlm.nih.gov/28176809/), [30060141](https://pubmed.ncbi.nlm.nih.gov/30060141/), [30738849](https://pubmed.ncbi.nlm.nih.gov/30738849/) | ADAMTS and ADAMTSL control of fibrillin-2 incorporation, BMP-SMAD1/5/8 signaling and tendon growth |
| [39924543](https://pubmed.ncbi.nlm.nih.gov/39924543/), [27751812](https://pubmed.ncbi.nlm.nih.gov/27751812/) | FBN2 and osterix reciprocal relationship in MC3T3-E1 osteoblasts |
| [26408953](https://pubmed.ncbi.nlm.nih.gov/26408953/), [37972149](https://pubmed.ncbi.nlm.nih.gov/37972149/) | Reviews of fibrillin microfibrils in bone and of fibrillinopathy models |
| [25406291](https://pubmed.ncbi.nlm.nih.gov/25406291/), [25524144](https://pubmed.ncbi.nlm.nih.gov/25524144/) | Fibrillin isoform expression and the fetal-to-postnatal switch in human eye and tooth |

### Computational and database evidence

ClinVar (4,343 FBN2 records, NCBI E-utilities, retrieved 2026-12-04); gnomAD v4 constraint via GraphQL; UniProt P35556 domain and GO annotation; HPO annotation API for OMIM:121050 (51 terms); IMPC solr genotype-phenotype for MGI:95490 (152 significant calls, 47 MP terms); Alliance of Genome Resources orthology for HGNC:3604; Orphanet cross-referencing API for ORPHA:115; ClinicalTrials.gov API v2.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **ClinVar is a biased sample.** Submissions are enriched for variants seen in testing laboratories, so the benign comparator is dominated by population variants ascertained through panel testing, and the pathogenic set is enriched for variants in genes and regions already believed to matter. The exon 23-34 enrichment is partly circular: labs looking for CCA variants look there first. The cbEGF and cysteine signals are less vulnerable to this, because domain class and residue identity are not the criteria by which variants enter the database.

<i class="fa-triangle-exclamation"></i> **Small clinical denominators.** The largest sequenced CCA series is 32 probands and the pooled surgical series is 14 patients. Every clinical percentage in this report carries wide uncertainty. The HPO cardiovascular frequencies of 11/22 come from nine severity-selected case reports and should not be read as population rates.

<i class="fa-triangle-exclamation"></i> **No prevalence estimate.** Orphanet publishes none. The circulating 1 in 10,000 figure has no registry source and is recorded here as an estimate.

<i class="fa-triangle-exclamation"></i> **The dominant negative mechanism is inferred, not directly demonstrated in CCA.** No study has shown a human CCA fibrillin-2 mutant being incorporated into a microfibril and disrupting it. The inference rests on four convergent lines plus the homologous fibrillin-1 evidence. Step 4 of the causal chain is the weakest link and the most valuable one to test.

<i class="fa-triangle-exclamation"></i> **No patient-derived molecular data.** There is no CCA transcriptome, proteome, metabolome, single-cell dataset or iPSC line. The entire molecular mechanism is built from mouse genetics and from sequence analysis.

<i class="fa-triangle-exclamation"></i> **Mouse models are the wrong mechanism.** All available alleles are loss of function, which the human data show is tolerated. No cbEGF-cysteine knock-in mouse exists.

<i class="fa-triangle-exclamation"></i> **56% of clinically diagnosed CCA is molecularly unexplained.** Whether this is deep intronic variation, mosaicism, a second locus or phenocopy is unknown.

<i class="fa-triangle-exclamation"></i> **No natural history study, no quality of life instrument, no survival data, no registered interventional trial.** These four absences bound what any knowledge base entry on prognosis and treatment can claim.

<i class="fa-triangle-exclamation"></i> **One citation failed validation.** The short quote "improper activation of latent TGF-beta" attributed to PMID 20855508 in a synthesis finding did not match the stored abstract text exactly. The full verified quotation from that abstract is given in branch A of section 6 and supports the same claim.

---

## Proposed follow-up experiments and actions

<i class="fa-flask"></i> **Build a cbEGF-cysteine knock-in mouse.** Introduce a human-equivalent cysteine substitution in a central-region cbEGF domain of mouse Fbn2 (for example the residue corresponding to human p.Cys1257) and test for dominance in heterozygotes. The prediction that separates the models from the human data is sharp: a heterozygous knock-in should show contractures and spinal deformity, where a heterozygous null shows nothing. This is the single most informative outstanding experiment.

<i class="fa-microscope"></i> **Test incorporation directly.** Culture CCA patient fibroblasts, isolate microfibrils and image them by atomic force microscopy as was done for Marfan fibrillin-1 microfibrils ([PMID: 37108724](https://pubmed.ncbi.nlm.nih.gov/37108724/)). The prediction is thinner beads and altered periodicity in CCA microfibrils, which would convert step 5 of the causal chain from inferred to demonstrated.

<i class="fa-dna"></i> **Apply WGS plus RNA sequencing to the 56% unsolved fraction.** Sequence a cohort of clinically typical, FBN2-sequencing-negative CCA probands with genome sequencing and fibroblast or blood RNA-seq to detect deep intronic splice-altering variants, structural rearrangements and allelic imbalance. A null result would support locus heterogeneity and justify a GeneMatcher-driven search for a second gene.

<i class="fa-vial"></i> **Systematically assay splice-region VUS.** Every FBN2 splice-region variant in a patient with typical CCA should get a minigene or RT-PCR assay, since the data show in-frame cbEGF exon skipping is mechanistically equivalent to a cysteine substitution while frameshifted skipping with NMD is likely tolerated. This would reclassify a measurable fraction of the 1,786 FBN2 VUS.

<i class="fa-heart-pulse"></i> **Build an international CCA natural history registry.** Record serial Cobb angles, aortic root z-scores, contracture range of motion and an age-appropriate quality of life instrument (PROMIS or PedsQL). This would supply the prevalence, progression rate, survival and QoL numbers that currently do not exist, and would provide the baseline needed for any future trial.

<i class="fa-pills"></i> **Test TGF-beta antagonism in the knock-in model before considering a human trial.** Systemic TGF-beta antagonism already improved osteolysis in Fbn2-null mice ([PMID: 20729550](https://pubmed.ncbi.nlm.nih.gov/20729550/)). The relevant question for CCA is whether losartan or a TGF-beta neutralising antibody slows curve progression or aortic growth in an animal carrying a dominant negative allele. Human trial design in CCA is currently blocked by the absence of a validated progression endpoint, which the registry would supply.

<i class="fa-lightbulb"></i> **Genotype-stratify cardiac surveillance prospectively.** Two reports nominate exons 31 to 35 and the non-central region as cardiovascular risk positions ([PMID: 38602424](https://pubmed.ncbi.nlm.nih.gov/38602424/), [PMID: 40406865](https://pubmed.ncbi.nlm.nih.gov/40406865/)). Test whether variant position predicts aortic root z-score trajectory in a pooled multi-centre cohort. A positive result turns the positional signature into a surveillance protocol.

<i class="fa-magnifying-glass"></i> **Audit reported FBN2 CNVs against population frequency.** The exon 1-8 deletion is one documented benign founder allele at 1 in 423. Other FBN2 CNVs reported as causal should be checked against gnomAD SV and DGV before entering a knowledge base as pathogenic.

<i class="fa-arrow-right"></i> **Deposit the variant-interpretation rule.** Submit the three odds ratios derived here (cysteine 348, exon 23-34 14.4, cbEGF domain 6.74) to ClinGen as evidence for an FBN2-specific PM1 domain-hotspot specification, so that novel cbEGF-cysteine variants in CCA patients can be classified with calibrated weight rather than case-by-case judgement.


## Artifacts

- [OpenScientist final report](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Congenital_Contractural_Arachnodactyly-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 54 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 42 |
| Quoted claims found in source | 42 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 54 |
| On topic | 31 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:25524144` (4 mentions) - Immunohistochemical expression of fibrillin-1 and fibrillin-2 during tooth development.
  - shared terms: fibrillin-2, human

Weighed against this report's own most characteristic terms: `fbn2`, `cca`, `class`, `variant`, `exon`, `allele`, `protein`, `contracture`, `aortic`, `phenotype`, `arachnodactyly`, `fibrillin-2`, `dominant`, `patient`, `mouse`, `disease`, `tissue`, `severe`, `human`, `pathogenic`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 93 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 65 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 11 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007363` (3 mentions) - the report calls it "MONDO", "HPO annotation API, retrieved 2026-12-04"; MONDO calls it **congenital contractural arachnodactyly**
- `HP:0003298` (1 mention) - the report calls it "Muscular hypoplasia"; HP calls it **Spina bifida occulta**
- `UBERON:0000982` (1 mention) - the report calls it "Pes / foot"; UBERON calls it **skeletal joint**
- `NCIT:C15417` (1 mention) - the report calls it "Occupational Therapy"; NCIT calls it **Randomized Clinical Trial**
- `NCIT:C50082` (1 mention) - the report calls it "Brace"; NCIT calls it **Meter Needle Device**
- `NCIT:C51658` (1 mention) - the report calls it "Spinal Fusion"; NCIT calls it **Gastric Antrectomy**
- `NCIT:C2039` (1 mention) - the report calls it "Adrenergic beta-Antagonist"; NCIT calls it **Bevacizumab**
- `NCIT:C29172` (1 mention) - the report calls it "Losartan"; NCIT calls it **M A 131I Osteogenic Sarcoma**
- `NCIT:C16501` (1 mention) - the report calls it "Echocardiography"; NCIT calls it **Developmental Biology**
- `NCIT:C15648` (1 mention) - the report calls it "Genetic Counseling"; NCIT calls it **Continuous Infusion Procedure**
- `NCIT:C116473` (1 mention) - the report calls it "Intraoperative Neurophysiological Monitoring"; NCIT calls it **T Cell-Depleted Donor Lymphocyte Infusion**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001485` (1 mention) - the report calls it "Elbow joint"; UBERON calls it **knee joint**
- `UBERON:0001465` (1 mention) - the report calls it "Knee joint"; UBERON calls it **knee**, and lists "knee region" among its other names
- `UBERON:0001757` (1 mention) - the report calls it "External ear / auricle"; UBERON calls it **pinna**, and lists "auricle of external ear" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "Skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `UBERON:0001464` (1 mention) - the report calls it "Hip joint"; UBERON calls it **hip**, and lists "hip region" among its other names
- `UBERON:0002134` (1 mention) - the report calls it "Mitral valve"; UBERON calls it **tricuspid valve**
- `UBERON:0000965` (1 mention) - the report calls it "Lens of eye"; UBERON calls it **lens of camera-type eye**, and lists "eye lens" among its other names
- `CL:0000388` (1 mention) - the report calls it "Tendon cell / tenocyte"; CL calls it **tendon cell**
- `CL:0008002` (1 mention) - the report calls it "Skeletal muscle fibre"; CL calls it **skeletal muscle fiber**
- `CL:0000134` (1 mention) - the report calls it "Limb bud mesenchymal cell"; CL calls it **mesenchymal stem cell**
- `CL:0002539` (1 mention) - the report calls it "Smooth muscle cell of aorta"; CL calls it **aortic smooth muscle cell**
- `NCIT:C15415` (1 mention) - the report calls it "Physical Therapy"; NCIT calls it **Hyperthermia Treatment**, and lists "Hyperthermia Therapy" among its other names
- `NCIT:C15329` (2 mentions) - the report calls it "Orthopedic Surgery"; NCIT calls it **Surgical Procedure**, and lists "Type of Surgery" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007363` - called "MONDO", "HPO annotation API, retrieved 2026-12-04"
- `MGI:95490` - called "Fbn2", "152 significant calls, 47 MP terms"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `MGI`, `RGD`.