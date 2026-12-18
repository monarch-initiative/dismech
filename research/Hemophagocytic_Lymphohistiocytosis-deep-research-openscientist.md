---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T21:04:01.049522'
end_time: '2026-12-05T22:00:22.828541'
duration_seconds: 3381.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hemophagocytic Lymphohistiocytosis
  mondo_id: MONDO:0015541
  category: Mendelian
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: genetic hemophagocytic lymphohistiocytosis; primary hemophagocytic lymphohistiocytosis;
    familial hemophagocytic lymphohistiocytosis; genetic hemophagocytic syndrome
provider_config:
  timeout: 6900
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
    timeout: 6900
provider_instance_url: https://www.openscientist.io
provider_job_id: f8aed9c4-8974-4deb-9dd4-f3476653febe
provider_job_url: https://www.openscientist.io/job/f8aed9c4-8974-4deb-9dd4-f3476653febe
run_metadata:
  job_id: f8aed9c4-8974-4deb-9dd4-f3476653febe
citation_count: 91
reference_validation:
  total_references: 93
  verified: 89
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.043
  quotes_checked: 5
  quotes_valid: 5
  quotes_not_checkable: 1
  relevance_assessed: 89
  on_topic: 45
  off_topic: 1
  off_topic_references:
  - PMID:40153490
  unresolved_references:
  - PMID:40263637
  - PMID:43030384
  - PMID:42536924
  - PMID:6358130
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 104
  verified: 89
  not_found: 1
  obsolete: 1
  unverifiable: 13
  confabulation_rate: 0.011
  labels_checked: 69
  labels_matching: 21
  labels_mismatched: 30
  mislabelled_terms:
  - term_id: HP:0001945
    reported_labels:
    - Clinical sign
    ontology_label: Fever
  - term_id: HP:0001744
    reported_labels:
    - Clinical sign
    ontology_label: Splenomegaly
  - term_id: HP:0002240
    reported_labels:
    - Clinical sign
    ontology_label: Hepatomegaly
  - term_id: HP:0001903
    reported_labels:
    - Laboratory
    ontology_label: Anemia
  - term_id: HP:0001873
    reported_labels:
    - Laboratory
    ontology_label: Thrombocytopenia
  - term_id: HP:0001875
    reported_labels:
    - Laboratory
    ontology_label: Decreased total neutrophil count
  - term_id: HP:0003281
    reported_labels:
    - Laboratory
    ontology_label: Increased circulating ferritin concentration
  - term_id: HP:0002155
    reported_labels:
    - Laboratory
    ontology_label: Hypertriglyceridemia
  - term_id: HP:0011900
    reported_labels:
    - Laboratory
    ontology_label: Hypofibrinogenemia
  - term_id: HP:0030829
    reported_labels:
    - Laboratory
    ontology_label: Abnormal breath sound
  - term_id: HP:0012155
    reported_labels:
    - Pathology
    ontology_label: Decreased corneal sensation
  - term_id: HP:0012177
    reported_labels:
    - Laboratory
    ontology_label: Abnormal natural killer cell physiology
  - term_id: HP:0012638
    reported_labels:
    - Clinical sign
    ontology_label: Abnormal nervous system physiology
  - term_id: HP:0002921
    reported_labels:
    - Laboratory
    ontology_label: Abnormal cerebrospinal fluid morphology
  - term_id: HP:0001250
    reported_labels:
    - Clinical sign
    ontology_label: Seizure
  - term_id: HP:0001268
    reported_labels:
    - Developmental
    ontology_label: Mental deterioration
  - term_id: HP:0007513
    reported_labels:
    - Physical
    ontology_label: Generalized hypopigmentation
  - term_id: HP:0002216
    reported_labels:
    - Physical
    ontology_label: Premature graying of hair
  - term_id: HP:0012205
    reported_labels:
    - Pathology
    ontology_label: Globozoospermia
  - term_id: HP:0001892
    reported_labels:
    - Clinical sign
    ontology_label: Abnormal bleeding
  - term_id: HP:0004313
    reported_labels:
    - Laboratory
    ontology_label: Decreased circulating immunoglobulin concentration
  - term_id: HP:0002028
    reported_labels:
    - Clinical sign
    ontology_label: Chronic diarrhea
  - term_id: NCIT:C491
    reported_labels:
    - Topoisomerase II inhibitor; depletes activated T cells
    ontology_label: Etoposide
  - term_id: NCIT:C563
    reported_labels:
    - Corticosteroid; CNS-penetrant
    ontology_label: Idoxuridine
  - term_id: NCIT:C405
    reported_labels:
    - Calcineurin inhibitor
    ontology_label: Cyclophosphamide
  - term_id: NCIT:C1645
    reported_labels:
    - Polyclonal T-cell depletion
    ontology_label: Dimethyl Ether
  - term_id: NCIT:C1740
    reported_labels:
    - Anti-CD52 monoclonal antibody
    ontology_label: Aromatase Inhibitor
  - term_id: NCIT:C128800
    reported_labels:
    - Anti-IFN-gamma human monoclonal antibody
    ontology_label: Submucosal Lesion
  - term_id: NCIT:C116063
    reported_labels:
    - JAK1/2 inhibitor
    ontology_label: Hour Times Micromole per liter per Gram
  - term_id: NCIT:C47688
    reported_labels:
    - IL-1 receptor antagonist
    ontology_label: Procaine Hydrochloride
  labels_variant: 18
  unresolved_terms:
  - NCBITaxon:11623
  obsolete_terms:
  - term_id: NCIT:C116063
    ontology_label: Hour Times Micromole per liter per Gram
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hemophagocytic Lymphohistiocytosis
- **MONDO ID:** MONDO:0015541 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** genetic hemophagocytic lymphohistiocytosis; primary hemophagocytic lymphohistiocytosis; familial hemophagocytic lymphohistiocytosis; genetic hemophagocytic syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hemophagocytic Lymphohistiocytosis** covering all of the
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

# Hemophagocytic lymphohistiocytosis (MONDO:0015541): a disease characteristics report

## Summary

**MONDO:0015541** is primary, genetic, familial hemophagocytic lymphohistiocytosis. The template lists the causal gene as "not recorded" because the MONDO term is a parent covering every genetic form. The causal genes are **PRF1** (FHL2, OMIM 603553), **UNC13D** (FHL3, OMIM 608898), **STX11** (FHL4, OMIM 603552) and **STXBP2** (FHL5, OMIM 613101), together with the syndromic granule-trafficking genes **RAB27A** (Griscelli syndrome type 2, OMIM 607624), **LYST** (Chediak-Higashi syndrome, OMIM 214500) and **AP3B1** (Hermansky-Pudlak syndrome type 2, OMIM 608233), and the X-linked genes **SH2D1A** (XLP1, OMIM 308240) and **XIAP/BIRC4** (XLP2, OMIM 300635). All nine encode proteins acting at sequential steps of one cell-biological process: delivery of perforin and granzymes into a target cell by CD8+ cytotoxic T lymphocytes and NK cells. Inheritance is autosomal recessive except for the two X-linked genes.

The unifying lesion is failure of perforin delivery at the immunological synapse. Cytotoxic lymphocytes engage antigen-presenting cells but cannot kill them, so stimulation is never terminated and CD8+ T cells expand without limit. The pathology then splits into two arms that were separated genetically in the perforin-deficient mouse: the hematologic features (cytopenias, anemia) depend completely on IFN-gamma production, while the immunologic features depend instead on IL-2 consumption by hyperactivated CD8+ T cells, which starves regulatory T cells ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/), [PMID: 26947179](https://pubmed.ncbi.nlm.nih.gov/26947179/)). XIAP deficiency reaches the same syndrome by a third route, inflammasome-driven IL-18, with no cytotoxicity defect at all.

Three practical conclusions came out of this investigation. Flow-cytometric perforin expression reaches AUC 0.971 for detecting biallelic cytotoxicity defects while the NK-cell cytotoxicity assay that HLH-2004 actually lists reaches AUC 0.690 with a 40.5% false-negative rate, so the current diagnostic criteria specify the worse assay ([PMID: 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/)). Emapalumab response tracks how much of a given patient's disease is IFN-gamma, from 100% in familial HLH to 24% in malignancy-associated HLH (Fisher OR 50.7, p = 2.0e-08), making it subtype-specific therapy ([PMID: 42038293](https://pubmed.ncbi.nlm.nih.gov/42038293/)). Allogeneic transplant outcome is set before day zero by disease and infection control: active infection at transplant costs 58.7 points of one-year survival, a larger effect than the 47-point spread across all conditioning regimens, while genotype produces only a 7.4-point, non-significant spread in event-free survival ([PMID: 42849082](https://pubmed.ncbi.nlm.nih.gov/42849082/), [PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/)).

---

## 1. Disease information

Primary HLH is a hyperinflammatory syndrome of infancy and childhood, less often of adulthood, in which genetically defective cytotoxic lymphocytes fail to terminate an immune response. The result is prolonged, uncontrolled activation of T cells and macrophages with hypercytokinemia, cytopenias, hepatosplenomegaly, hyperferritinemia, coagulopathy, tissue infiltration by activated lymphocytes and histiocytes, and death from multi-organ failure if untreated.

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0015541 (genetic hemophagocytic lymphohistiocytosis) |
| OMIM | 267700 (FHL1, 9q21.3-q22, gene unidentified), 603553 (FHL2, PRF1), 608898 (FHL3, UNC13D), 603552 (FHL4, STX11), 613101 (FHL5, STXBP2), 607624 (Griscelli syndrome 2, RAB27A), 214500 (Chediak-Higashi, LYST), 608233 (Hermansky-Pudlak 2, AP3B1), 308240 (XLP1, SH2D1A), 300635 (XLP2, XIAP) |
| Orphanet | ORPHA:540 (familial HLH), ORPHA:2072 (Griscelli syndrome type 2), ORPHA:167 (Chediak-Higashi), ORPHA:33445 (XLP) |
| ICD-10 | D76.1 Haemophagocytic lymphohistiocytosis |
| ICD-11 | 4A44.2 Haemophagocytic lymphohistiocytosis |
| MeSH | D051359 Lymphohistiocytosis, Hemophagocytic |
| HGNC | PRF1 HGNC:9360, UNC13D HGNC:23147, STX11 HGNC:11429, STXBP2 HGNC:11445, RAB27A HGNC:9766, LYST HGNC:1968, AP3B1 HGNC:566, SH2D1A HGNC:10820, XIAP HGNC:592 |

### Synonyms

Genetic hemophagocytic lymphohistiocytosis; primary hemophagocytic lymphohistiocytosis; familial hemophagocytic lymphohistiocytosis (FHL); genetic hemophagocytic syndrome; familial erythrophagocytic lymphohistiocytosis; familial haemophagocytic reticulosis.

### Evidence source

<i class="fa-solid fa-database"></i> This report draws on aggregated disease-level resources (OMIM, Orphanet, HPO) and on individual-patient clinical cohorts and registries, including the prospective HLH-2004 multinational study (n = 365-369 children), the Italian National Registry (n = 143), a transplant cohort of 153 children, a Chinese genotype series of 311 patients, a diagnostic-assay series of 1614 referrals, the Danish National Patient Registry (325 adult cases), and UK Biobank (469,589 participants). Model-organism and in vitro evidence is marked where used. No primary patient-level dataset was supplied with this task; the investigation was literature-based with computational re-analysis of published summary statistics.

---

## 2. Etiology

### Disease causal factors

The primary cause is biallelic (or hemizygous, for the X-linked genes) loss of function in a gene of the lytic granule exocytosis pathway. The pathway defect is necessary; a trigger that drives sustained antigen presentation is usually also required. In patients with biallelic PRF1 null alleles the trigger is often not identifiable, and disease appears in the first 6 months of life ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)).

> "Primary hemophagocytic lymphohistiocytosis (HLH) is mainly caused by biallelic variants in genes disrupting cytotoxic natural killer (NK) cell and T-cell function (PRF1, UNC13D, STX11, STXBP2, RAB27A, and LYST)" ([PMID: 41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/))

### Genetic risk factors

Causal variants are described in section 4. Beyond the fully penetrant biallelic genotypes, two classes of genetic risk operate.

**Hypomorphic alleles.** PRF1 p.Ala91Val (A91V) is the archetype. Its allele frequency is 3.7% in CEPH reference families representative of the worldwide population against 26.2% among Italian registry FHL patients carrying a PRF1 mutation (P = 0.0002, OR 9.2) ([PMID: 16611257](https://pubmed.ncbi.nlm.nih.gov/16611257/)). At 3.7% the allele is roughly 74-fold more common than the ~0.05% expected of a fully penetrant recessive FHL allele.

**Modifier-level rare variants in a different inflammatory disease.** Rare protein-altering variants of STXBP2 (P = 0.020) and ultrarare variants of STXBP2 (P = 0.006 or 0.007 depending on the analysis) and UNC13D (P = 0.045-0.046) are enriched in systemic juvenile idiopathic arthritis compared with ancestrally matched controls (481 cases, 2924 controls). Rare UNC13D variants differ between sJIA with and without macrophage activation syndrome (P = 0.0047), and sJIA patients carried two or more HLH variants more often than controls (P = 0.007), driven largely by digenic combinations involving LYST ([PMID: 38529491](https://pubmed.ncbi.nlm.nih.gov/38529491/)).

**Germline FHL-gene defects as a lymphoma predisposition.** In 74 patients with mature T- and NK-cell lymphoma, 21 germline mutations in FHL-related genes were found in 14 patients (18.9%): UNC13D (n = 11), STXBP2 (n = 6), PRF1 (n = 3), STX11 (n = 1). UNC13D c.2588G>A (p.G863D) was enriched against the general Chinese Han population (allele frequency 4.7% vs 0.7%, OR 6.785, p = 0.002) ([PMID: 40551559](https://pubmed.ncbi.nlm.nih.gov/40551559/)).

### Environmental risk factors

Consanguinity is the dominant population-level risk factor for recessive forms: 88.1% parental consanguinity in the Kuwaiti national registry of primary immune regulatory disorders, where FHL syndromes accounted for 42.4% of patients and 88.8% of inheritance was autosomal recessive ([PMID: 41688586](https://pubmed.ncbi.nlm.nih.gov/41688586/)). Family history of unexplained infant death is a practical risk marker. Infectious exposure acts as the trigger rather than the cause (section 5). No toxin, occupational exposure, radiation, diet or lifestyle factor has been established as a cause of primary HLH.

### Protective factors

<i class="fa-solid fa-circle-question"></i> No genetic protective variant or modifier allele has been identified for primary HLH. No dietary, lifestyle or environmental protective factor is established. The nearest analogue to a protective factor is residual cytotoxic function: hypomorphic alleles that preserve partial perforin activity defer onset and soften the course (section 8). Avoidance of EBV exposure would in principle protect SH2D1A-deficient males, but it is not achievable in practice given ~95% global EBV seroprevalence ([PMID: 42893919](https://pubmed.ncbi.nlm.nih.gov/42893919/)).

### Gene-environment interactions

The disease is defined by a gene-environment interaction. The genotype sets the activation threshold; the trigger supplies the stimulus. Three pieces of evidence make this concrete.

Trigger identity changes therapeutic response. In perforin-deficient (PKO) mice, LCMV-triggered and MCMV-triggered FHL both fulfil HLH diagnostic criteria, but IFN-gamma neutralisation and CD8+ T-cell depletion have less benefit in the MCMV-triggered model, with a higher contribution of CD4 T cells and NK cells to IFN-gamma production ([PMID: 32419134](https://pubmed.ncbi.nlm.nih.gov/32419134/)).

The microbiome is not sufficient as a trigger. Fostering PKO newborns with Wildling (wild-mouse) microbiota did not produce spontaneous HLH, and vaccinia virus did not cross the activation threshold. LCMV-infected PKO-Wildlings showed lower IFN-gamma and less anemia with higher IL-17 and more liver inflammation ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)).

Carriage alone does not interact with the environment to produce disease. In UK Biobank, 575 individuals carried digenic FHL genotypes (0.1% prevalence) without enrichment for HLH-associated phenotypes (OR 0.95, P = 1), and 4 carried trigenic genotypes with no HLH diagnoses ([PMID: 41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/)).

---

## 3. Phenotypes

{{figure:plot_2.png|caption=Diagnostic screening-test performance and CNS disease burden in primary HLH. Perforin and CD107a flow cytometry outperform the NK cytotoxicity assay listed in HLH-2004, and CSF abnormality is more than twice as frequent as neurological symptoms in genetically verified FHL.}}

### Core phenotype table

| Phenotype | Type | HPO term | Frequency | Onset | Severity, course |
|---|---|---|---|---|---|
| Fever | Clinical sign | HP:0001945 | >90% | First presentation | Severe, persistent or recurrent |
| Splenomegaly | Clinical sign | HP:0001744 | ~90% | At diagnosis | Progressive within the episode |
| Hepatomegaly | Clinical sign | HP:0002240 | High | At diagnosis | Progressive |
| Anemia | Laboratory | HP:0001903 | ~90% | At diagnosis | Severe; IFN-gamma dependent |
| Thrombocytopenia | Laboratory | HP:0001873 | ~90% | At diagnosis | Severe |
| Neutropenia | Laboratory | HP:0001875 | High | At diagnosis | Severe |
| Hyperferritinemia | Laboratory | HP:0003281 | ~90% | At diagnosis | Extreme values (>10,000 ug/L common) |
| Hypertriglyceridemia | Laboratory | HP:0002155 | High | At diagnosis | Moderate to severe |
| Hypofibrinogenemia | Laboratory | HP:0011900 | High | At diagnosis | Consumptive coagulopathy |
| Elevated sCD25 (sIL-2R) | Laboratory | HP:0030829 | High | At diagnosis | Tracks T-cell activation |
| Hemophagocytosis in marrow | Pathology | HP:0012155 | Variable | At diagnosis | Not required for diagnosis |
| Decreased NK-cell activity | Laboratory | HP:0012177 | ~60% sensitivity for biallelic defects | At diagnosis | Trait, not state |
| Neurological symptoms | Clinical sign | HP:0012638 | 33% at diagnosis in HLH-2004 | At or before diagnosis | Episodic, can relapse in isolation |
| Abnormal CSF | Laboratory | HP:0002921 | 57% overall, 73% in verified FHL | At diagnosis | Often asymptomatic |
| Seizures | Clinical sign | HP:0001250 | 70% of CNS-involved patients | During CNS episode | Can be super-refractory status epilepticus |
| Psychomotor retardation | Developmental | HP:0001268 | 25% of post-HSCT survivors | Long-term | Persistent |
| ADHD or autism | Behavioral | HP:0007018 / HP:0000717 | 10% of post-HSCT survivors | Long-term | Persistent |
| Partial oculocutaneous albinism | Physical | HP:0007513 | Syndromic forms only (RAB27A, LYST, AP3B1) | Congenital | Stable |
| Silvery hair | Physical | HP:0002216 | Griscelli type 2, Chediak-Higashi | Congenital | Stable |
| Giant cytoplasmic granules | Pathology | HP:0012205 | Chediak-Higashi | Congenital | Stable |
| Bleeding diathesis | Clinical sign | HP:0001892 | AP3B1, LYST | Congenital | Storage-pool platelet defect |
| Hypogammaglobulinemia | Laboratory | HP:0004313 | 76.9% in SAP deficiency, 14.3% in XIAP | Variable | Persistent |
| Chronic diarrhea, colitis | Clinical sign | HP:0002028 | XIAP deficiency | Variable | Chronic, relapsing |

### Phenotype characteristics

Onset is typically infantile. In the Italian registry of 143 primary HLH patients, median age at diagnosis was 12 months ([PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/)). Biallelic PRF1 null mutations give onset in the first 6 months ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)). Adult onset occurs and is associated with hypomorphic alleles: among 1531 patients with clinical HLH, 175 were adults, and missense and splice-site variants in PRF1, UNC13D or STXBP2 were found in 25 of 175 adults (14%), of whom 12 (48%) carried the A91V-PRF1 genotype ([PMID: 21881043](https://pubmed.ncbi.nlm.nih.gov/21881043/)).

The course is episodic and fulminant rather than slowly progressive. Within an episode progression is rapid, over days. Between episodes patients can appear well. Reactivation occurred in 30% of the Italian registry cohort ([PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/)). Isolated CNS relapse can occur after otherwise successful transplant ([PMID: 41642868](https://pubmed.ncbi.nlm.nih.gov/41642868/)).

Unusual presentations are documented and cause diagnostic delay. Ocular inflammation (acute esotropia with peripheral snowballs and perivascular sheathing) was the first feature in a genetically confirmed PRF1 p.(Arg361Trp) homozygote ([PMID: 40624627](https://pubmed.ncbi.nlm.nih.gov/40624627/)). Neurological symptoms were the initial manifestation in 30% of one CNS-HLH series, and 55% of those patients were initially worked up for an alternative diagnosis ([PMID: 42173047](https://pubmed.ncbi.nlm.nih.gov/42173047/)). Neonatal presentation can be indistinguishable from sepsis ([PMID: 38968556](https://pubmed.ncbi.nlm.nih.gov/38968556/), [PMID: 41412946](https://pubmed.ncbi.nlm.nih.gov/41412946/)).

### Quality of life impact

<i class="fa-solid fa-triangle-exclamation"></i> No validated HLH-specific quality of life instrument exists, and no EQ-5D, SF-36 or PROMIS data for primary HLH were located. The available proxy is long-term neurological morbidity in cured patients: 32% of post-HSCT long-term survivors in HLH-2004 had neurological symptoms at last follow-up, with psychomotor retardation in 25%, seizures in 11% and ADHD or autism in 10% ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/)). These are the dominant determinants of daily functioning in survivors. A separate transplant series of 10 children with Griscelli syndrome type 2 reported 8 survivors in remission with no neurological sequelae, showing that the outcome is not uniform ([PMID: 28836324](https://pubmed.ncbi.nlm.nih.gov/28836324/)).

---

## 4. Genetic and molecular information

{{figure:plot_1.png|caption=Genotype distribution, genotype-stratified transplant outcome, and survival by treatment protocol in primary HLH. The four genetic categories account for all molecularly solved cases, and the spread in 5-year event-free survival across genotypes is 7.4 points and not significant.}}

### Causal genes and pathway position

| Gene | HGNC | Protein | Pathway step | Disease | OMIM |
|---|---|---|---|---|---|
| LYST | HGNC:1968 | LYST / CHS1 | 1. Granule biogenesis | Chediak-Higashi syndrome | 214500 |
| AP3B1 | HGNC:566 | AP-3 complex beta-1 | 1. Granule biogenesis | Hermansky-Pudlak syndrome 2 | 608233 |
| PRF1 | HGNC:9360 | Perforin-1 | 2. Granule content | FHL2 | 603553 |
| RAB27A | HGNC:9766 | Rab27A | 3. Polarized transport | Griscelli syndrome type 2 | 607624 |
| UNC13D | HGNC:23147 | Munc13-4 | 4. Docking at the synapse | FHL3 | 608898 |
| STX11 | HGNC:11429 | Syntaxin-11 | 5. Priming, SNARE fusion | FHL4 | 603552 |
| STXBP2 | HGNC:11445 | Munc18-2 | 5. Priming, SNARE fusion | FHL5 | 613101 |
| SH2D1A | HGNC:10820 | SAP | SLAM-dependent B-cell killing | XLP1 | 308240 |
| XIAP (BIRC4) | HGNC:592 | XIAP | NOD2, inflammasome restraint | XLP2 | 300635 |

FHL1 maps to 9q21.3-q22; the gene is unidentified.

### Genotype distribution

Three independent series agree on the broad shape and differ in the details, which is consistent with ancestry-dependent allele frequencies.

| Series | n | PRF1 | UNC13D | STX11/STXBP2 | RAB27A/LYST | Reference |
|---|---|---|---|---|---|---|
| Pediatric transplant cohort | 153 | 30.1% (46) | 24.8% (38) | 16.3% (25) | 28.8% (44, GS2/CHS) | [PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/) |
| Chinese HLH referrals, gene-positive | 128/311 | 17% | 29% | STXBP2 10% | LYST 21% | [PMID: 32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/) |
| FHL series (review estimate) | - | up to 58% | - | - | - | [PMID: 29355678](https://pubmed.ncbi.nlm.nih.gov/29355678/) |

Within the Chinese series, 39 patients were confirmed primary HLH; 67% had PRF1 or UNC13D defects, with FHL2 predominating under 18 years (12/27, 44%) and FHL3 in adults (6/12, 50%) ([PMID: 32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/)).

### Variant classes and functional consequences

All variant classes occur: missense, nonsense, frameshift, splice-site and larger deletions. The functional consequence is loss of function in every case. No gain-of-function or dominant-negative mechanism is established for the autosomal recessive FHL genes in human disease, with one in vitro exception: two DOCK8 missense variants from patients with cytokine storm syndrome decreased NK-cell cytolytic function in a partial dominant-negative fashion when expressed in NK-92 cells ([PMID: 39423879](https://pubmed.ncbi.nlm.nih.gov/39423879/)).

Variant severity is read out directly by functional assay. In 311 Chinese HLH patients, NK activity and CD107a degranulation tracked the severity of the genetic variant class (P for trend < 0.001) ([PMID: 32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/)).

### Allele frequency and variant interpretation

<i class="fa-solid fa-circle-check"></i> **PRF1 p.Ala91Val should be classified as a risk allele with reduced penetrance, not as pathogenic.** Its frequency of 3.7% in CEPH healthy worldwide families ([PMID: 16611257](https://pubmed.ncbi.nlm.nih.gov/16611257/)) fails ACMG/AMP criterion BS1 (allele frequency greater than expected for the disorder) by roughly two orders of magnitude. The same allele shifts risk for an unrelated immune phenotype: in 1156 multiple sclerosis patients and 1788 controls, the 91V allele in single or double dose gave OR 1.38 (95% CI 1.10-1.74), and carrier phenotype frequency for any PRF1 variation was 17% in patients versus 9% in controls (P = 0.0166, OR 2.06, 95% CI 1.13-3.77) ([PMID: 18496551](https://pubmed.ncbi.nlm.nih.gov/18496551/)).

{{figure:plot_5.png|caption=A91V as a hypomorphic susceptibility allele, the two-arm mechanistic branch, and diagnostic test performance. The allele is 3.7% in healthy CEPH families against 26.2% in PRF1-mutated FHL patients (OR 9.2), roughly 74-fold too common for a fully penetrant recessive allele.}}

<i class="fa-solid fa-triangle-exclamation"></i> Verified gnomAD allele frequencies for individual founder variants were not retrieved during this investigation and are a stated gap. Published searches for founder-variant frequencies in specific populations returned no usable results.

### Somatic versus germline origin

Causal variants are germline. No somatic mechanism is established for primary HLH. Somatic lesions appear in the differential rather than the cause: lymphoma-associated HLH carries the somatic mutation profile of the underlying lymphoma (TET2, RHOA, DNMT3A, IDH2 in peripheral T-cell lymphoma) ([PMID: 40551559](https://pubmed.ncbi.nlm.nih.gov/40551559/)), and KMT2A-rearranged AML can present concurrently with secondary HLH ([PMID: 43104859](https://pubmed.ncbi.nlm.nih.gov/43104859/)).

### Modifier genes

The clearest modifier evidence is IL18. In mice, excess IL-18 and cytotoxic impairment are independent and synergistic causes of hyperinflammation: Il18-transgenic mice infected with LCMV develop cachexia and hyperinflammation comparable to Prf1-/- mice with minimal mortality and normal target-cell killing, while combined perforin deficiency and transgenic IL-18 production causes spontaneous hyperinflammation with CD8 T-cell expansion. Even Il18tg;Prf1-haplosufficient mice show hyperinflammatory features ([PMID: 32589707](https://pubmed.ncbi.nlm.nih.gov/32589707/)). DOCK8 variants modify the threshold in a similar way ([PMID: 39423879](https://pubmed.ncbi.nlm.nih.gov/39423879/)).

### Epigenetics and chromosomal abnormalities

<i class="fa-solid fa-circle-question"></i> No DNA methylation, histone modification or chromatin study specific to primary HLH was identified. No recurrent aneuploidy, translocation or inversion causes primary HLH. Chromosomal microarray and karyotyping are not indicated for this diagnosis. This is a genuine gap rather than a negative finding; the question has not been systematically asked.

---

## 5. Environmental information

### Infectious agents

Infection is the usual trigger. The agent determines neither the genotype nor the eventual therapy, but it does change the response to targeted therapy (section 2).

| Agent | NCBI Taxon | Role | Evidence |
|---|---|---|---|
| Epstein-Barr virus (HHV-4) | NCBITaxon:10376 | Dominant trigger; obligate trigger in XLP1 | [PMID: 29942301](https://pubmed.ncbi.nlm.nih.gov/29942301/), [PMID: 22325832](https://pubmed.ncbi.nlm.nih.gov/22325832/) |
| Lymphocytic choriomeningitis virus | NCBITaxon:11623 | Experimental trigger in Prf1-/- mice | [PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/) |
| Murine cytomegalovirus | NCBITaxon:10366 | Alternative experimental trigger, different therapy response | [PMID: 32419134](https://pubmed.ncbi.nlm.nih.gov/32419134/) |
| Mycoplasma pneumoniae | NCBITaxon:2104 | Trigger in children with partial cytotoxic impairment | [PMID: 43022305](https://pubmed.ncbi.nlm.nih.gov/43022305/) |
| Mycobacterium tuberculosis | NCBITaxon:1773 | Trigger of secondary HLH, frequently immunologically occult | [PMID: 43030384](https://pubmed.ncbi.nlm.nih.gov/43030384/) |
| Brucella melitensis | NCBITaxon:29459 | Trigger of secondary HLH, lymphoma-like presentation | [PMID: 43121424](https://pubmed.ncbi.nlm.nih.gov/43121424/), [PMID: 42984588](https://pubmed.ncbi.nlm.nih.gov/42984588/) |
| Leishmania (visceral) | NCBITaxon:5658 | Trigger, diagnostic challenge outside endemic regions | [PMID: 43011637](https://pubmed.ncbi.nlm.nih.gov/43011637/) |
| Orientia tsutsugamushi (scrub typhus) | NCBITaxon:784 | Trigger | [PMID: 43126468](https://pubmed.ncbi.nlm.nih.gov/43126468/) |
| Streptococcus intermedius | NCBITaxon:1338 | Trigger of secondary HLH in CNS infection | [PMID: 42742016](https://pubmed.ncbi.nlm.nih.gov/42742016/) |

The EBV-infected compartment differs by genotype. In XLP1 and XLP2 the EBV-infected population is CD19+ B cells, unlike sporadic EBV-HLH where EBV resides in CD8+ T cells ([PMID: 22325832](https://pubmed.ncbi.nlm.nih.gov/22325832/)). This is a direct therapeutic prediction: rituximab debulks the antigen source in XLP but not in sporadic EBV-HLH.

### Environmental and lifestyle factors

<i class="fa-solid fa-circle-xmark"></i> No toxin, radiation, pollution, occupational exposure, smoking, diet, exercise or alcohol factor has been established as contributing to primary HLH. The microbiome was tested directly as a potential environmental contributor and found insufficient as a trigger in the mouse model ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)). Iatrogenic immunomodulation changes the infectious risk profile rather than the HLH mechanism, as in fingolimod-treated multiple sclerosis with visceral leishmaniasis-triggered HLH ([PMID: 43011637](https://pubmed.ncbi.nlm.nih.gov/43011637/)).

---

## 6. Mechanism and pathophysiology

### The ordered causal chain

1. A biallelic loss-of-function variant in a lytic granule exocytosis gene (PRF1, UNC13D, STX11, STXBP2, RAB27A, LYST or AP3B1) **abolishes** the ability of CD8+ cytotoxic T lymphocytes (CL:0000625) and NK cells (CL:0000623) to deliver perforin and granzymes into a target cell. The blocked step depends on the gene: granule biogenesis (LYST, AP3B1), granule loading with perforin (PRF1), polarized transport to the immunological synapse (RAB27A), docking (UNC13D), or priming and SNARE-mediated fusion (STX11, STXBP2).

2. An antigenic trigger, usually a virus and most often EBV, **causes** sustained presentation of antigen by dendritic cells, macrophages and infected B cells, which **activates** cytotoxic lymphocytes.

3. The activated cytotoxic lymphocyte forms an immunological synapse with the antigen-presenting cell but **cannot kill it**, so the synapse is not dismantled and the stimulatory contact persists. *This step is inferred from the convergence of all nine genes on one output and from the kinetics of CD8+ expansion, rather than being directly imaged in human disease.*

4. Persistent stimulation **drives** unrestrained proliferation of CD8+ T cells. This is an excess-expansion defect rather than a failed-contraction defect ([PMID: 16962048](https://pubmed.ncbi.nlm.nih.gov/16962048/)).

5. The expanded CD8+ T-cell pool **produces** massive quantities of IFN-gamma and **consumes** IL-2 through high CD25 expression. The chain branches here.

   - **5a. IFN-gamma arm.** IFN-gamma **activates** macrophages (CL:0000235) and **suppresses** hematopoiesis, **producing** anemia, thrombocytopenia, neutropenia, hyperferritinemia, hemophagocytosis and hepatosplenic infiltration. Genetic removal of IFN-gamma production **completely corrects** the hematologic features ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/)).
   - **5b. IL-2 consumption arm.** CD25-dependent IL-2 sequestration by activated CD8+ T cells, combined with lower IL-2 secretion by conventional CD4+ T cells and competitive soluble CD25, **collapses** regulatory T-cell numbers, which **removes** the brake on further T-cell activation and **creates** a feed-forward loop. Reducing IL-2 consumption corrects the immunologic features without touching the hematologic ones ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/), [PMID: 26947179](https://pubmed.ncbi.nlm.nih.gov/26947179/)).
   - **5c. XLP2 branch.** XIAP loss **releases** NOD2-driven inflammasome signalling, which **produces** sustained IL-18 and death-receptor-sensitive lymphocytes, **giving** an inflammasome-type HLH with colitis and no cytotoxicity defect ([PMID: 24084330](https://pubmed.ncbi.nlm.nih.gov/24084330/)).
   - **5d. XLP1 branch.** SAP loss **abolishes** SLAM-family-receptor-dependent killing of B cells specifically, leaving killing of other targets intact, so disease **requires** EBV and the infected compartment **is** CD19+ B cells ([PMID: 29942301](https://pubmed.ncbi.nlm.nih.gov/29942301/), [PMID: 22325832](https://pubmed.ncbi.nlm.nih.gov/22325832/)).

6. Macrophage activation and cytokine release **cause** tissue infiltration of liver, spleen, bone marrow, lymph node and CNS by activated lymphocytes and histiocytes.

7. Infiltration and cytokine action **produce** the clinical syndrome: fever, hepatosplenomegaly, cytopenias, consumptive coagulopathy, hypertriglyceridemia, liver injury with hyperbilirubinemia, and in the CNS a perivascular meningoencephalitis. *The step from cytokine exposure to specific organ injury is partly inferred; direct causal demonstration exists for the hematologic features via IFN-gamma knockout, less so for the hepatic and neurological injury.*

8. Multi-organ failure and death **follow** if the loop is not interrupted. Untreated primary HLH is fatal.

9. Interrupting the loop at any of three points **produces** remission: killing the proliferating T cells (etoposide), blocking the IFN-gamma signal (emapalumab), or blocking JAK1/2-dependent cytokine signalling broadly (ruxolitinib). Definitive cure **requires** replacing the hematopoietic compartment by allogeneic HSCT.

```dot
digraph hlh {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  "Biallelic LOF\nPRF1 UNC13D STX11\nSTXBP2 RAB27A LYST AP3B1" -> "Granule exocytosis\nblocked";
  "Granule exocytosis\nblocked" -> "Target cell\nnot killed";
  "Infectious trigger\nEBV LCMV MCMV" -> "Sustained antigen\npresentation";
  "Sustained antigen\npresentation" -> "Target cell\nnot killed";
  "Target cell\nnot killed" -> "Synapse persists\nstimulation continues" [style=dashed];
  "Synapse persists\nstimulation continues" -> "CD8+ T cell\nexpansion";
  "CD8+ T cell\nexpansion" -> "IFN-gamma\nexcess";
  "CD8+ T cell\nexpansion" -> "IL-2 consumption\nvia CD25";
  "IFN-gamma\nexcess" -> "Macrophage\nactivation";
  "Macrophage\nactivation" -> "Cytopenias\nHyperferritinemia\nHemophagocytosis";
  "Macrophage\nactivation" -> "Tissue infiltration\nliver spleen marrow CNS";
  "IL-2 consumption\nvia CD25" -> "Treg collapse";
  "Treg collapse" -> "CD8+ T cell\nexpansion";
  "SH2D1A loss\nXLP1" -> "SLAM-dependent\nB cell killing lost";
  "SLAM-dependent\nB cell killing lost" -> "EBV+ B cells\npersist";
  "EBV+ B cells\npersist" -> "CD8+ T cell\nexpansion";
  "XIAP loss\nXLP2" -> "NOD2 inflammasome\nunrestrained";
  "NOD2 inflammasome\nunrestrained" -> "Sustained IL-18";
  "Sustained IL-18" -> "Cytopenias\nHyperferritinemia\nHemophagocytosis";
  "Cytopenias\nHyperferritinemia\nHemophagocytosis" -> "Multi-organ failure";
  "Tissue infiltration\nliver spleen marrow CNS" -> "Multi-organ failure";
}
```

### Molecular pathways and cellular processes

The pathway is regulated secretion of a lysosome-related organelle. Munc13-4 was identified biochemically as a direct GTP-Rab27A-binding protein regulating dense core granule secretion in platelets ([PMID: 14699162](https://pubmed.ncbi.nlm.nih.gov/14699162/)), which fixes UNC13D downstream of RAB27A. The Rab27a-Munc13-4-syntaxin-11 cascade at the immunological synapse was mapped from the disease genetics ([PMID: 16260137](https://pubmed.ncbi.nlm.nih.gov/16260137/)).

The node is regulated rather than constitutive. Rab37 binds Munc13-4 in a GTP-independent manner, forms a Rab27-Munc13-4-Rab37 complex, and negatively regulates mast cell degranulation; knockdown of Rab37 causes hypersecretion that is suppressed by simultaneous knockdown of Rab27a/b or Munc13-4 but not by disrupting cortical F-actin ([PMID: 26931073](https://pubmed.ncbi.nlm.nih.gov/26931073/)). Munc13-4 also restricts motility of Rab27a-expressing vesicles to permit LPS-induced priming of exocytosis in neutrophils, and LPS-induced mobilization of a readily releasable vesicle pool is Munc13-4-dependent but Rab27a-independent ([PMID: 21148308](https://pubmed.ncbi.nlm.nih.gov/21148308/)).

**Suggested GO biological process terms:** GO:0001913 T cell mediated cytotoxicity; GO:0006887 exocytosis; GO:0017156 calcium-ion regulated exocytosis; GO:0045954 positive regulation of natural killer cell mediated cytotoxicity; GO:0032727 positive regulation of interferon-gamma production; GO:0032611 interleukin-1 beta production.

**Suggested CL terms:** CL:0000625 CD8-positive alpha-beta T cell; CL:0000623 natural killer cell; CL:0000235 macrophage; CL:0000236 B cell; CL:0000815 regulatory T cell; CL:0000775 neutrophil; CL:0000097 mast cell.

### Protein dysfunction

Perforin is a member of the MACPF (membrane attack complex / perforin) superfamily. Structural work on related MACPF proteins establishes the general mechanism: a soluble monomer binds the target membrane, oligomerises into a prepore, and then deploys the MACPF domain beta-hairpins into a transmembrane beta-barrel. Cryo-EM and crystal structures of Plasmodium vivax PLP2 resolved a 17-subunit pore with the MACPF domains forming the central beta-barrel and peripheral domains anchoring the complex, and a disulfide-stabilized mutant captured the prepore intermediate ([PMID: 42675073](https://pubmed.ncbi.nlm.nih.gov/42675073/)). Molecular dynamics on P. falciparum PLP1 showed water penetration between the oligomer and the bilayer initiating pore opening, with lipids reorganising into a toroidal edge ([PMID: 42104998](https://pubmed.ncbi.nlm.nih.gov/42104998/)). A CDC-like protein study resolved the full prepore-to-pore pathway ([PMID: 40153490](https://pubmed.ncbi.nlm.nih.gov/40153490/)).

<i class="fa-solid fa-triangle-exclamation"></i> These are homologue structures, not human perforin. Residue-level structural interpretation of specific human PRF1 missense variants, including A91V, was not established during this investigation and remains a gap. The functional statement that can be made is that A91V produces partial misfolding with retained lytic activity, inferred from its hypomorphic clinical behaviour rather than from a structure.

For the trafficking proteins the dysfunction is loss of a protein-protein interaction: Munc13-4 cannot be recruited by GTP-Rab27A, or syntaxin-11 cannot form the SNARE complex, or Munc18-2 cannot chaperone syntaxin-11. Lysosomal enzyme activities in Chediak-Higashi show multiple abnormalities, with diminished activity of many enzymes being the predominant finding in granulocytes, though lymphoblastoid lines from a CHS patient showed normal acid phosphatase, beta-glucuronidase and alpha-mannosidase ([PMID: 8032365](https://pubmed.ncbi.nlm.nih.gov/8032365/)).

### Metabolic changes

The metabolic signature has been characterised mainly in lymphoma-associated HLH. Single-cell RNA sequencing (4 LAHS, 3 non-lymphoma HLH, 2 controls) showed enhanced glycolytic activity in expanded monocyte populations, specifically a PTTG1+ monocyte subset, with upregulated thrombospondin signalling. Metabolomic profiling (21 LAHS, 11 NLAHS, 7 controls) confirmed elevated lactate and pyruvate. Hyperlactatemia above 5.1 mmol/L was an independent predictor of poor survival (n = 84, median overall survival 43.5 days, p < 0.001), and treatment-induced remission reversed the hypermetabolic phenotype ([PMID: 42384015](https://pubmed.ncbi.nlm.nih.gov/42384015/)).

<i class="fa-solid fa-circle-question"></i> Whether the same Warburg-like monocyte state occurs in primary HLH has not been tested. Hypertriglyceridemia is a diagnostic criterion but its mechanism (presumed lipoprotein lipase inhibition by TNF) is not established in primary HLH specifically. No metabolomics or lipidomics study restricted to genetically confirmed primary HLH was identified.

### Tissue damage mechanisms

Tissue injury follows from infiltration by activated CD8+ T cells, NK cells and histiocytes, combined with macrophage-derived cytokine action. In the CNS the pattern on imaging is patchy T2 FLAIR prolongation (85% of CNS-involved patients), diffuse atrophy (40%), microhemorrhages (15%) and diffusion restriction (15%) ([PMID: 41726770](https://pubmed.ncbi.nlm.nih.gov/41726770/)). Brain biopsy in a fatal case demonstrated histiocytic infiltration and hemophagocytosis, with diffuse infiltrative lesions involving cortex, deep gray matter, white matter, brainstem, corpus callosum and optic chiasm, marked perivascular and leptomeningeal enhancement, microhemorrhages and cerebral venous thrombosis ([PMID: 41992164](https://pubmed.ncbi.nlm.nih.gov/41992164/)). Oxidative stress and fibrosis are not the primary injury mechanisms.

### Inflammasome involvement

<i class="fa-solid fa-circle-xmark"></i> Inflammasome blockade is not sufficient to prevent fatal inflammation in FHL models. Deletion of Caspase-1 or the inflammasome adapter ASC in perforin-deficient mice infected with LCMV or MCMV nearly abrogated IL-18 production but did not reduce serum IFN-gamma at the peak of inflammation and did not modify inflammatory parameters or fatal outcome ([PMID: 29695416](https://pubmed.ncbi.nlm.nih.gov/29695416/)). This separates the FHL mechanism from the NLRC4-driven inflammasome forms and from XLP2, where IL-18 is the driver.

### Advanced technologies

<i class="fa-solid fa-circle-question"></i> No single-cell, spatial transcriptomic, multi-omic or CRISPR screening dataset specific to primary HLH was identified. The only single-cell work located is the lymphoma-associated HLH study above. Bulk RNA sequencing of splenocytes from LCMV-infected Prf1-/- mice has been done for pharmacology: itacitinib targets inflammatory and metabolic pathway genes in CD8 T cells, fedratinib targets cell proliferation and metabolism genes, and ruxolitinib produces the greatest transcriptional change in CD8 T cells and monocytes, targeting JAK-dependent proinflammatory signalling most ([PMID: 38446698](https://pubmed.ncbi.nlm.nih.gov/38446698/)).

---

## 7. Anatomical structures affected

### Organ level

| Structure | UBERON | Involvement | Manifestation |
|---|---|---|---|
| Spleen | UBERON:0002106 | Primary | Splenomegaly ~90%, histiocytic infiltration |
| Liver | UBERON:0002107 | Primary | Hepatomegaly, transaminitis, hyperbilirubinemia |
| Bone marrow | UBERON:0002371 | Primary | Hemophagocytosis, cytopenias |
| Lymph node | UBERON:0000029 | Primary | Lymphadenopathy |
| Brain | UBERON:0000955 | Primary in a third of children | Meningoencephalitis, seizures, atrophy |
| Meninges | UBERON:0002360 | Primary | Leptomeningeal enhancement, CSF pleocytosis |
| Lung | UBERON:0002048 | Secondary | ARDS, infiltrates |
| Kidney | UBERON:0002113 | Secondary | Acute kidney injury |
| Heart | UBERON:0000948 | Secondary | Stress cardiomyopathy in severe cases |
| Skin and hair | UBERON:0002097, UBERON:0001037 | Primary in syndromic forms | Partial albinism, silvery hair |
| Eye | UBERON:0000970 | Occasional | Retinal vasculitis, perivascular sheathing |
| Large intestine | UBERON:0000059 | XIAP only | Colitis |

Body systems involved: hematopoietic and immune (primary), hepatobiliary, central nervous, integumentary (syndromic forms), gastrointestinal (XIAP), with cardiovascular, respiratory and renal involvement secondary to the systemic inflammatory state. Involvement is bilateral and symmetric where laterality applies; CNS lesions are multifocal and bilateral rather than lateralized.

### Tissue and cell level

The targeted tissue is lymphoid and mononuclear phagocyte tissue. The cells carrying the genetic defect are CD8+ cytotoxic T lymphocytes (CL:0000625) and NK cells (CL:0000623). The effector cells causing tissue injury are macrophages and tissue histiocytes (CL:0000235). Regulatory T cells (CL:0000815) are depleted secondarily. In XLP1 the antigen-bearing cell is the B cell (CL:0000236). Neutrophils (CL:0000775), mast cells (CL:0000097), platelets (CL:0000233) and melanocytes (CL:0000148) are affected in the syndromic forms because they share the same granule-biogenesis machinery, which produces the bleeding diathesis and the hypopigmentation.

### Subcellular level

| Compartment | GO cellular component | Relevance |
|---|---|---|
| Cytolytic granule | GO:0044194 | The organelle whose exocytosis fails |
| Lysosome | GO:0005764 | Enlarged and perinuclear in Chediak-Higashi |
| Secretory granule | GO:0030141 | Loading and maturation step |
| Immunological synapse | GO:0001772 | Site of docking, priming and fusion |
| Plasma membrane | GO:0005886 | Site of SNARE-mediated fusion |
| SNARE complex | GO:0031201 | STX11 and STXBP2 function |
| AP-3 adaptor complex | GO:0030123 | AP3B1 function |

In cultured fibroblasts from humans, cats, mink, cattle and mice with Chediak-Higashi, the acid-phosphatase-positive granules are enlarged, heterogeneous, and restricted to the perinuclear cytoplasm, whereas control lysosomes are more widely distributed ([PMID: 3425619](https://pubmed.ncbi.nlm.nih.gov/3425619/)).

---

## 8. Temporal development

### Onset

Typical onset is infantile. Median age at diagnosis in the Italian registry was 12 months ([PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/)). Onset pattern is acute to subacute, over days to a few weeks. Neonatal presentation occurs and overlaps clinically with sepsis.

<i class="fa-solid fa-circle-check"></i> **Residual cytotoxic function sets the age of onset.** Biallelic PRF1 null mutations give excessive immune cell activation, hypercytokinemia and life-threatening immunopathology in the first 6 months of life, often without an apparent infectious trigger ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)). Hypomorphic missense and splice-site alleles defer onset to adolescence or adulthood with a more indolent course, and account for 14% of adults in a 1531-patient HLH series, with A91V-PRF1 in 48% of those ([PMID: 21881043](https://pubmed.ncbi.nlm.nih.gov/21881043/)).

{{figure:plot_3.png|caption=Granule exocytosis pathway map, XLP1 versus XLP2 phenotypes, epidemiology, and onset age by genetic severity. Null alleles present within months; hypomorphic alleles defer onset to adolescence and adulthood.}}

### Progression and course

No formal staging system exists for HLH. A grading system based on CTCAE v5.0 and known prognostic factors (abnormal bilirubin and transaminases, elevated creatinine, respiratory failure, neutropenia, hypertriglyceridemia, hypoalbuminemia, coagulopathy) has been proposed to standardize diagnosis and guide management ([PMID: 42096681](https://pubmed.ncbi.nlm.nih.gov/42096681/)).

The course is episodic: an acute hyperinflammatory episode, treatment-induced remission, and a risk of reactivation. In the Italian registry, 59% achieved complete and 19% partial response to first-line HLH-94, HLH-2004 or Euro-HIT therapy, and 30% reactivated ([PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/)). Disease duration without transplant is lifelong, because the genetic defect persists.

### Remission patterns and critical periods

Remission is treatment-induced. Spontaneous remission is not described for primary HLH. The critical window is the interval between diagnosis and transplant: the purpose of etoposide, dexamethasone, emapalumab and alemtuzumab is to establish a clean bridge. Pre-transplant remission status is the strongest determinant of overall and event-free survival in every genetic subgroup ([PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/)). A second critical window is the pre-conditioning period: emapalumab given within 21 days of conditioning reduces severe mixed chimerism 7.6-fold ([PMID: 39190435](https://pubmed.ncbi.nlm.nih.gov/39190435/)).

---

## 9. Inheritance and population

### Epidemiology

Reported incidence of FHL is 0.12 per 100,000 live births ([PMID: 41412946](https://pubmed.ncbi.nlm.nih.gov/41412946/)), and HLH overall is cited at 1.2-1.5 cases per million children per year ([PMID: 42453865](https://pubmed.ncbi.nlm.nih.gov/42453865/)).

Adult HLH incidence is rising sharply, which reflects recognition rather than biology. In Denmark over 23 years (2000-2023), 325 adult cases were identified and incidence rose from 0.82 per million person-years (95% CI 0.61-1.04) in 2000-2011 to 4.05 per million person-years (95% CI 3.56-4.53) in 2012-2023, a 4.94-fold rise ([PMID: 41910030](https://pubmed.ncbi.nlm.nih.gov/41910030/)). In the United States, CDC WONDER age-adjusted mortality rates from HLH rose 12-fold from 2010 to 2023 across all census regions and most demographic categories ([PMID: 41835732](https://pubmed.ncbi.nlm.nih.gov/41835732/)).

<i class="fa-solid fa-triangle-exclamation"></i> Adult HLH is predominantly secondary: hematologic malignancies were the triggering diagnosis in 46% of Danish cases, mostly lymphomas (32%) ([PMID: 41910030](https://pubmed.ncbi.nlm.nih.gov/41910030/)). The rising adult incidence should not be read as a rising incidence of MONDO:0015541.

### Inheritance

Autosomal recessive for PRF1, UNC13D, STX11, STXBP2, RAB27A, LYST and AP3B1. X-linked recessive for SH2D1A and XIAP. In the Kuwaiti national registry, 88.8% of primary immune regulatory disorders were autosomal recessive with 88.1% parental consanguinity, and FHL syndromes accounted for 42.4% ([PMID: 41688586](https://pubmed.ncbi.nlm.nih.gov/41688586/)).

### Penetrance and expressivity

Penetrance of biallelic null genotypes is effectively complete, with onset in the first months of life. Penetrance of hypomorphic genotypes is incomplete and trigger-dependent. Expressivity is variable, most clearly for CNS involvement, which varies by genotype: neurological symptoms in 20% of UNC13D, 50% of PRF1, 80% of RAB27A and 50% of STXBP2 patients in a series of 28 molecularly confirmed children, with CNS reactivation most frequent in RAB27A (60%) ([PMID: 41251694](https://pubmed.ncbi.nlm.nih.gov/41251694/)).

<i class="fa-solid fa-circle-xmark"></i> **Monoallelic and digenic heterozygous carriage is clinically silent.** In UK Biobank (469,589 participants), 575 individuals carried digenic FHL genotypes (0.1% prevalence) with no enrichment for HLH-related phenotypes (OR 0.95, P = 1). In a German FHL cohort of 635 sequenced individuals, no symptomatic patient with abnormal NK/CTL degranulation carried a digenic or multigenic heterozygous genotype ([PMID: 41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/)).

### Anticipation, mosaicism, founder effects, carrier frequency

Genetic anticipation does not occur; these are not repeat-expansion disorders. Germline mosaicism is not specifically documented for the FHL genes, though it cannot be excluded and remains relevant to recurrence-risk counselling in families with apparently de novo findings.

<i class="fa-solid fa-triangle-exclamation"></i> Founder effects are described qualitatively in the literature (for example STX11 deletions in Turkish and Kurdish families, PRF1 variants in specific populations) but verified population-specific allele frequencies were not retrieved during this investigation. Pooled null-allele carrier frequency is likewise a stated gap. The single quantified frequency obtained is for the hypomorphic allele A91V: 3.7% in CEPH worldwide reference families ([PMID: 16611257](https://pubmed.ncbi.nlm.nih.gov/16611257/)).

### Population demographics

Geographic variation in genotype is documented: UNC13D 29%, LYST 21%, PRF1 17%, STXBP2 10% among gene-positive Chinese referrals ([PMID: 32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/)) versus PRF1 30.1%, UNC13D 24.8% in a predominantly Turkish transplant cohort ([PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/)). FHL2 predominates under 18 years and FHL3 in adults within the Chinese series ([PMID: 32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/)).

Sex ratio is 1:1 for the autosomal recessive forms. XLP1 and XLP2 affect males. In a Chinese X-linked cohort of 20 patients (13 SAP, 7 XIAP) all were male by definition ([PMID: 31754776](https://pubmed.ncbi.nlm.nih.gov/31754776/)).

Age distribution is bimodal in practice: a large infantile peak for primary HLH and a separate adult peak dominated by secondary disease.

---

## 10. Diagnostics

### Clinical criteria

The HLH-2004 criteria require 5 of 8: fever; splenomegaly; cytopenias affecting at least 2 of 3 lineages; hypertriglyceridemia and/or hypofibrinogenemia; hemophagocytosis in bone marrow, spleen or lymph nodes; low or absent NK-cell activity; ferritin at or above 500 ug/L; soluble CD25 at or above 2400 U/mL. A molecular diagnosis in an HLH gene is independently sufficient.

The HScore is the adult alternative. In 106 consecutive adults with cytopenias and hyperferritinemia, an adapted strict Fardet-style HScore reached AUC 0.970, with sensitivity 94.0% and specificity 87.5% at a threshold above 196 ([PMID: 43042729](https://pubmed.ncbi.nlm.nih.gov/43042729/)).

<i class="fa-solid fa-circle-check"></i> **The HLH-2004 criteria list the wrong functional assay.** In 1614 patients referred for HLH evaluation, sensitivity for detecting biallelic mutations was 59.5% for NK-cell function, 93.8% for CD107a mean channel fluorescence and 96.6% for perforin MCF, with specificities 72.0%, 73% and 99.5%, and AUCs of 0.690, 0.860 and 0.971 respectively ([PMID: 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/)). Perforin MCF gains 37.1 sensitivity points over NK cytotoxicity while also gaining 27.5 specificity points. NK cytotoxicity has a 40.5% false-negative rate for genetically confirmed disease.

> "Perforin and CD107a tests are more sensitive and no less specific compared with NK cytotoxicity testing for screening for genetic HLH and should be considered for addition to current HLH criteria." ([PMID: 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/))

The practical diagnostic logic that follows: perforin flow cytometry identifies PRF1 disease directly by absent protein; CD107a degranulation identifies the trafficking defects (UNC13D, STX11, STXBP2, RAB27A, LYST, AP3B1) that leave perforin expression intact; SAP and XIAP intracellular staining identifies the X-linked forms ([PMID: 20816973](https://pubmed.ncbi.nlm.nih.gov/20816973/)). Together these cover the whole pathway with a same-day turnaround that sequencing cannot match in a patient dying of hyperinflammation. The poor sensitivity of NK cytotoxicity reflects its dependence on circulating NK number and viability in a cytopenic, critically ill patient.

<i class="fa-solid fa-triangle-exclamation"></i> Normal NK or CTL function does not exclude a familial form affecting immune cells other than cytotoxic lymphocytes ([PMID: 42495637](https://pubmed.ncbi.nlm.nih.gov/42495637/)), which is why genetic testing proceeds in parallel.

### Laboratory tests and biomarkers

| Test | Measure | Role |
|---|---|---|
| Ferritin | serum ferritin | Diagnostic criterion; highest-performing single discriminator |
| Glycosylated ferritin | serum glycosylated ferritin | Specificity 71% at 85% sensitivity |
| Soluble CD25 (sIL-2R) | serum soluble IL-2 receptor alpha | Diagnostic criterion; tracks T-cell activation |
| IL-18 | serum IL-18 | Specificity 79% at 85% sensitivity; IL18 plus HScore improves on HScore alone |
| CXCL9 | serum CXCL9 (UniProt Q07325) | IFN-gamma-induced; surrogate for IFN-gamma load |
| sCD163 | serum CD163 | Macrophage activation |
| Neopterin | serum and CSF neopterin | Elevated neopterin flags CNS disease |
| Triglycerides | serum triglyceride | Diagnostic criterion |
| Fibrinogen | plasma fibrinogen | Diagnostic criterion |
| Lactate | plasma lactate | Prognostic in lymphoma-associated HLH (>5.1 mmol/L) |

In 120 critically ill patients (14 with HLH), ferritin was the most discriminating parameter for early diagnosis, followed by IL-18 and glycosylated ferritin. Combining IL-18 with the HScore raised specificity from 70% to 86% at 100% sensitivity. Malignancy-triggered HLH showed highly increased IFN-gamma and CXCL9 compared with infection-triggered HLH ([PMID: 33417087](https://pubmed.ncbi.nlm.nih.gov/33417087/)).

CD8+CD38+HLA-DR+ T cells are an adjunct in adults: AUC 0.824, sensitivity 78% and specificity 81% at a threshold above 16.71% of parent CD8+ T cells. Single-positive CD8+CD38+ (AUC 0.564) and CD8+HLA-DR+ (AUC 0.427) did not discriminate ([PMID: 43042729](https://pubmed.ncbi.nlm.nih.gov/43042729/)).

### CSF and imaging

<i class="fa-solid fa-circle-check"></i> **CSF sampling detects more than twice as much CNS disease as clinical examination.** In genetically verified FHL within HLH-2004, 33% had neurological symptoms but 73% had abnormal CSF at diagnosis ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/)). This supports routine lumbar puncture at diagnosis rather than symptom-triggered sampling.

> "At diagnosis, 33% had neurological symptoms and 57% abnormal cerebral spinal fluid (CSF); 33% and 73%, respectively, in children with verified FHL." ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/))

Brain MRI abnormalities were present in all 19 patients imaged in one CNS-HLH series ([PMID: 42173047](https://pubmed.ncbi.nlm.nih.gov/42173047/)). The pattern includes patchy T2 FLAIR prolongation with and without enhancement, subdural collections, diffuse atrophy, microhemorrhages and diffusion restriction ([PMID: 41726770](https://pubmed.ncbi.nlm.nih.gov/41726770/)). Lesions in molecularly confirmed FHL are predominantly white matter: 39.3% subcortical, 35.7% periventricular, with 78.6% showing cerebral volume loss ([PMID: 41251694](https://pubmed.ncbi.nlm.nih.gov/41251694/)).

CSF EBV-DNA is prognostic in EBV-HLH: EBV-CNS infection was an independent risk factor for poor prognosis (HR 6.077, 95% CI 1.345-27.435, P = 0.019), CSF EBV-DNA load correlated strongly with CSF cell count (r = 0.800, P < 0.0001), and intrathecal methotrexate and dexamethasone reduced CSF viral load (P = 0.003) and cell count (P = 0.042) without a demonstrated survival benefit (P = 0.3) ([PMID: 41652264](https://pubmed.ncbi.nlm.nih.gov/41652264/)).

EEG is used to characterise seizures and status epilepticus. Electrophysiology beyond EEG has no specific role.

### Biopsy and pathology

Bone marrow aspirate and biopsy demonstrate hemophagocytosis and exclude malignancy. A second bone marrow biopsy plus metagenomic next-generation sequencing established a tuberculosis trigger when conventional immunological tests were negative ([PMID: 43030384](https://pubmed.ncbi.nlm.nih.gov/43030384/)). Brain biopsy is reserved for diagnostic impasse ([PMID: 41992164](https://pubmed.ncbi.nlm.nih.gov/41992164/)).

### Genetic testing

The recommended approach is a targeted gene panel covering PRF1, UNC13D, STX11, STXBP2, RAB27A, LYST, AP3B1, SH2D1A and XIAP, run in parallel with functional flow cytometry. Whole exome sequencing is appropriate when the panel is negative and clinical suspicion persists, and resolves the EBV-selective inborn errors (ITK, MAGT1, CD27, CD70, CTPS1, RASGRP1, CORO1A) ([PMID: 29942301](https://pubmed.ncbi.nlm.nih.gov/29942301/)). Whole genome sequencing adds value for deep intronic and structural variants, particularly the known UNC13D intronic and inversion alleles. Single-gene testing is appropriate only for cascade testing of a known familial variant.

Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no role in diagnosing primary HLH. RNA sequencing is useful for confirming the effect of candidate splice variants, and exon trapping was used for this purpose for a DOCK8 splice acceptor variant ([PMID: 39423879](https://pubmed.ncbi.nlm.nih.gov/39423879/)).

### Differential diagnosis

Sepsis is the principal mimic, especially in neonates. Three criteria (history of consanguineous marriage and/or sibling death, hepatomegaly or splenomegaly, hyperferritinemia above 500 ng/mL) were proposed as a screening rule in neonatal sepsis; among 22 such neonates, heterozygous variants were found in 6 (27.2%) ([PMID: 38968556](https://pubmed.ncbi.nlm.nih.gov/38968556/)). Other differentials: secondary HLH from malignancy (particularly extranodal NK/T-cell lymphoma and KMT2A-rearranged AML), rheumatic macrophage activation syndrome, immune effector cell-associated HLH-like syndrome after CAR-T, disseminated infection (tuberculosis, brucellosis, visceral leishmaniasis, scrub typhus), and liver failure of other cause. Extranodal NK/T-cell lymphoma can present in the lungs with CT halo signs and be mistaken for invasive fungal infection while developing a hyperinflammatory state ([PMID: 43053941](https://pubmed.ncbi.nlm.nih.gov/43053941/)).

### Screening

Cascade testing of siblings of an affected proband is standard and actionable, because an asymptomatic sibling with the same biallelic genotype can be transplanted before a first episode. There is no newborn screening programme for HLH and no population carrier screening recommendation. Risk stratification within sepsis cohorts has been proposed as above.

---

## 11. Outcome and prognosis

{{figure:plot_4.png|caption=Emapalumab response by HLH subtype, effect on post-transplant chimerism, conditioning intensity versus pre-transplant state, and natural Chediak-Higashi syndrome across species. Pre-transplant infection has a larger effect on survival than any conditioning comparison.}}

### Survival

| Cohort | n | Outcome | Reference |
|---|---|---|---|
| HLH-94 protocol | - | 5-year probability of survival 54% (95% CI 48-60) | [PMID: 28935695](https://pubmed.ncbi.nlm.nih.gov/28935695/) |
| HLH-2004 protocol | 369 | 5-year probability of survival 61% (95% CI 56-67); 230/369 (62%) alive at median 5.2 years | [PMID: 28935695](https://pubmed.ncbi.nlm.nih.gov/28935695/) |
| Italian registry | 143 | 59% complete and 19% partial response to first line; 64% transplanted, 85% of those survived; 25% died before transplant | [PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/) |
| Egypt, 101 children, 7 transplanted | 101 | Overall survival 26.4% | [PMID: 33150824](https://pubmed.ncbi.nlm.nih.gov/33150824/) |
| Israeli national transplant series | 45 | 5-year overall survival 86%, EFS 82% | [PMID: 33846559](https://pubmed.ncbi.nlm.nih.gov/33846559/) |
| Targeted busulfan-fludarabine, genetic rare diseases | 20 | 10-year OS 90%, EFS 90%, TRM 5%, no engraftment failure | [PMID: 42543075](https://pubmed.ncbi.nlm.nih.gov/42543075/) |
| EBMT adult allo-HSCT | 87 | 3- and 5-year OS 44%; 59% under 30 years versus 23% over | [PMID: 35332305](https://pubmed.ncbi.nlm.nih.gov/35332305/) |
| Alemtuzumab RIC platform, adults | - | 3-year OS 75%, PFS 71%, relapse 15%, NRM 15% | [PMID: 35439287](https://pubmed.ncbi.nlm.nih.gov/35439287/) |
| Danish adults, idiopathic HLH | - | 1-year OS 75% | [PMID: 41910030](https://pubmed.ncbi.nlm.nih.gov/41910030/) |
| Danish adults, hematologic-malignancy-associated | - | 1-year OS 31% | [PMID: 41910030](https://pubmed.ncbi.nlm.nih.gov/41910030/) |

The 35-point gap between the Italian and Egyptian paediatric cohorts is explained mainly by access to allogeneic HSCT, which is the only curative intervention.

### Prognostic factors

<i class="fa-solid fa-circle-xmark"></i> **Genotype does not stratify transplant outcome.** Across 153 children, 5-year event-free survival was 71% (PRF1), 66.6% (UNC13D), 74% (STX11/STXBP2) and 66.7% (GS2/CHS), a 7.4-point spread with a non-significant log-rank comparison. Engraftment, veno-occlusive disease, acute and chronic GVHD and transplant-related mortality also did not differ by genotype ([PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/)).

> "The most important factor affecting OS and EFS in all genetic subgroups was remission status before HSCT." ([PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/))

<i class="fa-solid fa-circle-check"></i> **Ferritin and bilirubin are the independent prognostic biomarkers.** On multivariable analysis in the Italian registry, high ferritin predicted non-response and high bilirubin predicted pre-transplant and overall mortality ([PMID: 38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/)). Both are quantitative read-outs of the processes that kill patients before transplant: macrophage activation and liver injury.

<i class="fa-solid fa-circle-check"></i> **Pre-transplant state dominates conditioning intensity.** In 36 children receiving TCR-alpha-beta/CD19-depleted haploidentical grafts, one-year overall survival was 91.7% without active infection versus 33% with active infection at transplantation, an absolute difference of 58.7 points, with infection the commonest cause of death ([PMID: 42849082](https://pubmed.ncbi.nlm.nih.gov/42849082/)). The spread across conditioning regimens is smaller: 89% (treosulfan reduced-toxicity), 73% (conventional myeloablative), 42% (reduced-intensity), a 47-point range with P = .041 in 36 children, with secondary graft failure in 5/12 (42%) of the RIC group ([PMID: 33740322](https://pubmed.ncbi.nlm.nih.gov/33740322/)).

Elevated CSF protein was associated with inferior survival on univariate analysis in HLH-2004, and children with both neurological symptoms and abnormal CSF had reduced survival on multivariate analysis ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/)). In adults, age is the dominant factor: 59% survival under 30 years versus 23% over 30, with no difference between reduced-intensity and myeloablative conditioning ([PMID: 35332305](https://pubmed.ncbi.nlm.nih.gov/35332305/)), consistent with adult HLH more often being malignancy-driven, where the trigger survives the conditioning.

### Complications and disability

Infection is the leading cause of transplant-related death. CNS disease is the main source of residual disability: 32% of post-HSCT long-term survivors had neurological symptoms at last follow-up ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/)). Status epilepticus carries 45% mortality in reported paediatric HLH cases, with survivors often left with cognitive or motor impairment ([PMID: 41642868](https://pubmed.ncbi.nlm.nih.gov/41642868/)). In one single-centre series, 75% of first-year deaths occurred in patients with CNS involvement ([PMID: 41726770](https://pubmed.ncbi.nlm.nih.gov/41726770/)). Among children with systemic rheumatologic and autoinflammatory disease admitted to PICU, HLH/MAS accounted for 83.3% of deaths while making up 20% of admissions (disease-specific mortality 62.5% vs 6.3%, p < 0.001) ([PMID: 42536924](https://pubmed.ncbi.nlm.nih.gov/42536924/)).

Recovery of hematopoietic function after successful transplant is complete. Mixed chimerism above roughly 20-30% donor cells is generally sufficient to prevent HLH recurrence, because the defect is cell-intrinsic to cytotoxic lymphocytes. Severe mixed chimerism below 25% donor is the threshold that matters ([PMID: 39190435](https://pubmed.ncbi.nlm.nih.gov/39190435/)).

---

## 12. Treatment

### Pharmacotherapy

| Agent | Class and mechanism | NCIT | Role |
|---|---|---|---|
| Etoposide | Topoisomerase II inhibitor; depletes activated T cells | NCIT:C491 | First-line, HLH-94/HLH-2004 backbone |
| Dexamethasone | Corticosteroid; CNS-penetrant | NCIT:C563 | First-line |
| Cyclosporine | Calcineurin inhibitor | NCIT:C405 | HLH-2004 continuation |
| Intrathecal methotrexate | Antifolate | NCIT:C642 | CNS disease |
| Intrathecal prednisolone | Corticosteroid | NCIT:C769 | CNS disease |
| Anti-thymocyte globulin | Polyclonal T-cell depletion | NCIT:C1645 | Conditioning and salvage |
| Alemtuzumab | Anti-CD52 monoclonal antibody | NCIT:C1740 | Bridge to transplant; RIC platform |
| Emapalumab | Anti-IFN-gamma human monoclonal antibody | NCIT:C128800 | Approved for refractory, relapsed or progressive primary HLH |
| Ruxolitinib | JAK1/2 inhibitor | NCIT:C116063 | Refractory disease; blocks both mechanistic arms |
| Tocilizumab | Anti-IL-6 receptor antibody | NCIT:C84217 | MAS and CAR-T-associated hyperinflammation |
| Anakinra | IL-1 receptor antagonist | NCIT:C47688 | MAS |
| Rituximab | Anti-CD20 antibody | NCIT:C1702 | EBV-HLH with B-cell reservoir, including XLP |
| Intravenous immunoglobulin | Polyclonal immunoglobulin | NCIT:C569 | Supportive, hypogammaglobulinemia |
| Allogeneic HSCT | Cell therapy | NCIT:C15431 | The only curative treatment |

Emapalumab received FDA approval in November 2018 for refractory, relapsed or progressive primary HLH and for patients intolerant of conventional therapy ([PMID: 41233139](https://pubmed.ncbi.nlm.nih.gov/41233139/)).

### <i class="fa-solid fa-circle-check"></i> Emapalumab response tracks how much of the disease is IFN-gamma

In 86 patients across 31 real-world publications, clinical response was 100% in familial/genetic HLH (n = 11), 91.7% in rheumatology-associated MAS (n = 12), 90.9% in CAR-T/IEC-HS (n = 11), 80% in other secondary HLH (n = 5), 72.7% in infection-associated HLH (n = 22) and 24% (6/25) in malignancy-associated HLH, with hyperinflammation suppressed within 1-2 weeks ([PMID: 42038293](https://pubmed.ncbi.nlm.nih.gov/42038293/)).

> "Clinical response rates were 100% in familial HLH, 91.7% in rheumatology-associated MAS, 72.7% in infection-associated HLH, 90.9% in CAR-T/IEC-HS-related HLH, and 80% in other secondary HLH." ([PMID: 42038293](https://pubmed.ncbi.nlm.nih.gov/42038293/))

Pooling the three IFN-driven categories (familial, MAS, CAR-T) against the malignancy group gives 32/34 versus 6/25 responders: **Fisher exact OR 50.7, p = 2.0e-08**. This is a natural experiment confirming the mechanism. Where the whole pathology is unopposed IFN-gamma from hyperactivated CD8+ T cells, neutralising IFN-gamma produces complete responses. Where a tumour keeps generating the antigenic stimulus, blocking one downstream cytokine does not touch the driver, and three quarters of patients fail. Emapalumab is subtype-specific therapy, which argues for genetic and functional subtyping before committing to it.

### Dosing and pharmacokinetics

Emapalumab clearance is constant below a total IFN-gamma concentration of about 10,000 pg/mL and increases proportionally above it (population PK, n = 58, 2709 observations) ([PMID: 38662147](https://pubmed.ncbi.nlm.nih.gov/38662147/)). The drug is consumed by its target, so IFN-gamma load sets the dose. This explains why primary HLH dosing escalates from 1 mg/kg to as much as 10 mg/kg by response while sJIA-MAS uses a fixed 6 then 3 mg/kg schedule, and why CXCL9 (an IFN-gamma-induced chemokine) is the practical surrogate for IFN-gamma load.

A small series supports starting higher. Three children given an average starting dose of 1.7 mg/kg had no active HLH by median day 28; four given an average starting dose of 7.2 mg/kg reached the same endpoint by median day 14 (P = 0.0015) ([PMID: 42170590](https://pubmed.ncbi.nlm.nih.gov/42170590/)).

<i class="fa-solid fa-scale-balanced"></i> Adding ruxolitinib to emapalumab plus conventional therapy did not show clear additional benefit in a retrospective series of 10 children, with remission in 2/3 on emapalumab plus conventional therapy versus 2/6 with ruxolitinib added, and the signal was worse in the EBV-associated subgroup (1/1 versus 1/5). The study is small and retrospective ([PMID: 42397658](https://pubmed.ncbi.nlm.nih.gov/42397658/)).

### Transplant and conditioning

<i class="fa-solid fa-circle-check"></i> **Emapalumab before reduced-intensity conditioning reduces graft loss.** In 50 children receiving a first RIC HSCT, 22 who received emapalumab within 21 days of conditioning had mixed chimerism in 48% versus 77% (P = .03), severe mixed chimerism (<25% donor) in 5% versus 38% (P < .01, a 7.6-fold reduction), and 5-year intervention-free survival 73% versus 43% (P = .03), rising to 75% versus 20% in infants under 12 months (P < .01) ([PMID: 39190435](https://pubmed.ncbi.nlm.nih.gov/39190435/)). Residual inflammation at conditioning is itself a cause of graft loss, so clearing IFN-gamma before day 0 converts RIC from a compromise into a durable cure, with the largest gain in infants who are both the sickest and least able to tolerate myeloablation.

Conditioning choice trades graft stability against organ toxicity. Treosulfan-based reduced-toxicity conditioning (89% compound EFS) and pharmacokinetic-targeted busulfan-fludarabine (10-year OS and EFS 90%, TRM 5%, no engraftment failure) both achieve myeloablative-grade chimerism without the toxicity of conventional myeloablation ([PMID: 33740322](https://pubmed.ncbi.nlm.nih.gov/33740322/), [PMID: 42543075](https://pubmed.ncbi.nlm.nih.gov/42543075/)). The Israeli national series found 5-year EFS 72% with RIC versus 100% with myeloablative conditioning (P = .018) and 68% with alternative donors versus 92% with HLA-matched donors (P = .034), the difference driven by transplant-related mortality ([PMID: 33846559](https://pubmed.ncbi.nlm.nih.gov/33846559/)).

### Gene and cell therapy

T-cell gene therapy for perforin deficiency corrects cytotoxicity defects and prevents HLH manifestations ([PMID: 29355678](https://pubmed.ncbi.nlm.nih.gov/29355678/)). This is the most direct demonstration that restoring PRF1 in the T-cell compartment alone is sufficient, which matches the cell-intrinsic nature of the defect and the tolerance of mixed chimerism.

<i class="fa-solid fa-circle-question"></i> No RNA-based therapy (ASO, siRNA, mRNA) is in development for primary HLH. No CAR-T or checkpoint approach applies. Surgical intervention has no role except splenectomy for diagnostic tissue or splenic necrosis, and sinus or neurosurgical drainage for an infectious trigger.

### Supportive care and treatment algorithm

Supportive care includes transfusion support, broad-spectrum antimicrobial and antifungal cover, antiviral therapy against the identified trigger, nutritional support, organ support (mechanical ventilation, renal replacement), and antiseizure medication for CNS disease. Rehabilitation (physical, occupational and speech therapy) is needed for survivors with psychomotor sequelae; no HLH-specific rehabilitation protocol exists.

The algorithm follows from the prognostic data: establish the diagnosis fast using functional flow cytometry plus a gene panel, start HLH-directed therapy immediately, identify and treat the trigger, use targeted agents (emapalumab, ruxolitinib, alemtuzumab) to achieve remission and clear infection, and transplant into remission with a reduced-toxicity regimen and the best-matched available donor. Transplanting into active disease to rescue a deteriorating patient is the decision most likely to fail.

### Adverse events

Etoposide carries myelosuppression and secondary malignancy risk. Emapalumab was generally well tolerated in the real-world series, with CMV reactivation reported in an adult treated for 17 months ([PMID: 42427935](https://pubmed.ncbi.nlm.nih.gov/42427935/)). JAK inhibition raises a cytopenia concern through blockade of JAK2-dependent hematopoietic growth factors; in mice itacitinib (JAK1), fedratinib (JAK2) and ruxolitinib (JAK1/2) were all well tolerated at the doses used, and ruxolitinib gave the best clinical efficacy in both the CpG-induced and LCMV-induced models ([PMID: 38446698](https://pubmed.ncbi.nlm.nih.gov/38446698/)).

### Pharmacogenomics and personalized medicine

<i class="fa-solid fa-circle-question"></i> No HLH-specific pharmacogenomic marker is established, and no CPIC guideline applies to the HLH drugs used. The personalization that does work is mechanism-based rather than metabolism-based: match the agent to the mechanistic arm. Emapalumab for IFN-gamma-dominant disease, rituximab where the antigen reservoir is B cells (XLP1, XLP2), IL-18 blockade for XIAP deficiency, and ruxolitinib where both arms need covering.

### Experimental treatments

<i class="fa-solid fa-triangle-exclamation"></i> NCT identifiers were not retrieved during this investigation and are a stated gap. Agents under active study per the review literature include IL-18 blockade, TNF-alpha inhibition, alemtuzumab in defined platforms, and ruxolitinib in combination regimens ([PMID: 42096681](https://pubmed.ncbi.nlm.nih.gov/42096681/), [PMID: 39511607](https://pubmed.ncbi.nlm.nih.gov/39511607/)). Widespread adoption of the targeted agents is limited by small, non-randomized trials in a heterogeneous population, and head-to-head trials against conventional chemotherapy have been called for ([PMID: 42315498](https://pubmed.ncbi.nlm.nih.gov/42315498/)).

---

## 13. Prevention

### Primary prevention

Primary prevention of the genetic disease is possible only through reproductive intervention. Genetic counselling for consanguineous couples with a family history, preimplantation genetic testing and prenatal diagnosis are the available options. Prenatal diagnosis is well established in the feline Chediak-Higashi model, where fetal neutrophil granule diameter correctly classified 20/20 fetuses (CHS 0.3-3.0 microns versus normal 0.3-1.0 microns) ([PMID: 2543222](https://pubmed.ncbi.nlm.nih.gov/2543222/)); in humans molecular prenatal testing is used once the familial variant is known.

<i class="fa-solid fa-circle-xmark"></i> No vaccine prevents primary HLH. Live vaccines require caution in a child with a known cytotoxicity defect. Avoiding the trigger is not achievable given EBV ubiquity.

### Secondary prevention

Cascade genetic testing of siblings is the highest-yield secondary prevention: an asymptomatic sibling identified with the same biallelic genotype can be transplanted before a first HLH episode, avoiding the organ and CNS damage that determines long-term disability. Screening infants with sepsis who have consanguinity, organomegaly and ferritin above 500 ng/mL is a proposed rule for earlier case-finding ([PMID: 38968556](https://pubmed.ncbi.nlm.nih.gov/38968556/)).

There is no newborn screening programme and no population carrier screening recommendation. The UK Biobank result argues against any benefit from screening the general population for monoallelic carriage ([PMID: 41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/)).

### Tertiary prevention

Preventing complications in a diagnosed patient means: routine CSF sampling at diagnosis regardless of symptoms, because CSF abnormality is 2.2-fold more frequent than neurological symptoms in verified FHL; intrathecal methotrexate and prednisolone for CNS disease; aggressive infection control before transplant, because active infection at HSCT costs 58.7 points of one-year survival; immunoglobulin replacement for hypogammaglobulinemia; and clearing IFN-gamma before conditioning to protect the graft.

### Behavioral and public health interventions

<i class="fa-solid fa-circle-xmark"></i> No lifestyle modification reduces risk. Public health interventions relevant to this disease are genetic counselling services in populations with high consanguinity, and improving access to allogeneic HSCT in low- and middle-income settings, where the survival difference is the largest single modifiable factor (26.4% versus 62-86%).

---

## 14. Other species and natural disease

<i class="fa-solid fa-circle-check"></i> **Chediak-Higashi syndrome occurs naturally in at least seven non-human species at the homologous LYST locus.**

| Species | NCBI Taxon | Notes |
|---|---|---|
| Cat (*Felis catus*) | NCBITaxon:9685 | Prenatal diagnosis by fetal neutrophil granule diameter |
| Mink (*Neogale vison*) | NCBITaxon:452646 | Aleutian mink |
| Cattle (*Bos taurus*) | NCBITaxon:9913 | Japanese Black breed; platelet collagen signalling defect characterised |
| Mouse (*Mus musculus*) | NCBITaxon:10090 | Lyst-bg (beige) allele |
| Killer whale (*Orcinus orca*) | NCBITaxon:9733 | Reported natural occurrence |
| Blue fox and silver fox (*Vulpes*) | NCBITaxon:9627 | Reported natural occurrence |

> "killer whales" appear in the list of species with clinically similar disease ([PMID: 2543222](https://pubmed.ncbi.nlm.nih.gov/2543222/))

The shared triad is partial oculocutaneous albinism, increased susceptibility to pyogenic infection, platelet storage-pool bleeding, and the hallmark enlarged cytoplasmic granules ([PMID: 4575899](https://pubmed.ncbi.nlm.nih.gov/4575899/), [PMID: 3425619](https://pubmed.ncbi.nlm.nih.gov/3425619/)).

### Evidence for locus homology

<i class="fa-solid fa-circle-check"></i> Interspecific somatic-cell hybridisation gives direct evidence. Vinblastine paracrystal formation occurred in 91.0-96.6% of control fibroblasts but only 52% (human), 60% (cat), 47% (mink), 53.8% (cattle) and 90.2% (mouse) of CHS fibroblasts, and human-cat, human-mink, human-cow and human-mouse CHS hybrids failed to complement ([PMID: 3322007](https://pubmed.ncbi.nlm.nih.gov/3322007/)). Failure to complement across species is the strongest available evidence that the same locus is mutated.

### Comparative pathology

The bovine platelet defect localises the lesion further. Collagen-induced [Ca2+]i rise was depressed in CHS cattle platelets with decreased inositol 1,4,5-trisphosphate production. Convulxin and collagen-related peptide (GPVI-specific agonists) raised [Ca2+]i normally in CHS platelets, while rhodocytin (thought to act via GPIa/IIa) raised it less than in normal platelets. Cytochalasin D depressed the collagen and rhodocytin responses but not the convulxin response, and adhesion to acid-soluble type I collagen was normal ([PMID: 11858496](https://pubmed.ncbi.nlm.nih.gov/11858496/)). The defect sits in a rhodocytin-sensitive, actin-coupled arm of collagen signalling, which explains why CHS bleeding is a storage-pool rather than a receptor problem.

Fourteen monogenic cutaneous disorders of man have been compared with similar gene defects in animals, with CHS placed in the group where homology of the underlying gene defect is likely ([PMID: 6358130](https://pubmed.ncbi.nlm.nih.gov/6358130/)).

### Orthologous genes

Mouse orthologues: Prf1, Unc13d, Stx11, Stxbp2, Rab27a, Lyst, Ap3b1, Sh2d1a, Xiap. The classic spontaneous mouse alleles are Lyst-bg (beige), Rab27a-ash (ashen) and Unc13d-jinx.

<i class="fa-solid fa-triangle-exclamation"></i> OMIA and VBO identifiers were not verified during this investigation. The relevant OMIA entry for cattle is Chediak-Higashi syndrome in *Bos taurus*; breed-level VBO identifiers for Japanese Black cattle and Aleutian mink were not retrieved.

### Zoonotic potential and cross-species transmission

<i class="fa-solid fa-circle-xmark"></i> Not applicable. This is a germline genetic disease with no transmission between individuals or species. The triggering infections (EBV in humans, LCMV and MCMV in mice) are species-restricted in their relevance here; LCMV is zoonotic in its own right but that is unrelated to HLH causation.

---

## 15. Model organisms

### The reference model

The reference model of FHL2 is the perforin-deficient mouse (Prf1-/-, PKO, MGI allele Prf1-tm1Sdz) infected with lymphocytic choriomeningitis virus, usually strain Armstrong. PKO mice infected with LCMV recapitulate the full clinical picture of FHL and fulfil HLH diagnostic criteria, with hyperactivated CD8+ T cells and IFN-gamma as the drivers ([PMID: 32419134](https://pubmed.ncbi.nlm.nih.gov/32419134/)).

### Available genetic models

| Model | Type | Gene | Human equivalent |
|---|---|---|---|
| Prf1-/- (Prf1-tm1Sdz) | Knockout | Prf1 | FHL2 |
| Unc13d-jinx | ENU point mutation | Unc13d | FHL3 |
| Stx11-/- | Knockout | Stx11 | FHL4 |
| Stxbp2-/- | Knockout | Stxbp2 | FHL5 |
| Rab27a-ash (ashen) | Spontaneous | Rab27a | Griscelli syndrome 2 |
| Lyst-bg (beige) | Spontaneous | Lyst | Chediak-Higashi |
| Sh2d1a-/- | Knockout | Sh2d1a | XLP1 |
| Il18-transgenic | Transgenic | Il18 | IL-18-driven hyperinflammation |
| Dock8-/- | Knockout | Dock8 | Cytokine storm susceptibility |
| Prf1-/- Ifng-/- | Compound knockout | Prf1, Ifng | Mechanistic dissection |
| Prf1-/- Casp1-/-, Prf1-/- Asc-/- | Compound knockout | Prf1, Casp1, Pycard | Inflammasome dissection |
| EGFP-Rab27a knock-in, Munc13-4-null | Knock-in | Rab27a, Unc13d | Vesicle dynamics imaging |
| PKO-Wildling | Microbiome-humanized | Prf1 | Environmental trigger test |

### In vitro and cellular models

NK-92 cells transduced with patient-derived DOCK8 cDNA were used to measure degranulation (CD107a), cytolytic activity against K562 targets and IFN-gamma production ([PMID: 39423879](https://pubmed.ncbi.nlm.nih.gov/39423879/)). RBL-2H3 mast cells were used for the Rab37-Munc13-4 interaction ([PMID: 26931073](https://pubmed.ncbi.nlm.nih.gov/26931073/)). Primary fibroblast cultures from humans, cats, mink, cattle and mice support the comparative lysosome work ([PMID: 3425619](https://pubmed.ncbi.nlm.nih.gov/3425619/)), and lymphoblastoid cell lines from CHS patients are a satisfactory in vitro model for the disease ([PMID: 8032365](https://pubmed.ncbi.nlm.nih.gov/8032365/)).

<i class="fa-solid fa-circle-question"></i> No iPSC-derived or organoid model of primary HLH was identified. No zebrafish, Drosophila, C. elegans or yeast model is in use, which is expected given that the disease is a property of an adaptive immune cell type these organisms lack.

### Phenotype recapitulation

The Prf1-/- LCMV model reproduces fever-equivalent weight loss and cachexia, cytopenias, splenomegaly, hepatic inflammation, hemophagocytosis, hyperferritinemia and hypercytokinemia with high IFN-gamma, and is fatal, matching human FHL2 closely. Suggested MP terms: MP:0002075 abnormal coat colour for the pigmentary models, MP:0002411 decreased susceptibility to bacterial infection for the immunodeficiency.

### <i class="fa-solid fa-triangle-exclamation"></i> Model limitations

Two limitations change how preclinical data should be read.

**The trigger threshold is higher in mice.** PKO mice do not develop spontaneous HLH and require systemic LCMV infection, unlike human biallelic PRF1-null infants who present in the first 6 months without an apparent trigger. Fostering PKO newborns with Wildling microbiota did not produce spontaneous disease and vaccinia virus did not cross the activation threshold. LCMV-infected PKO-Wildlings showed lower IFN-gamma and less anemia with higher IL-17 and more liver inflammation ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)).

**The trigger choice is not neutral.** IFN-gamma neutralisation and CD8+ T-cell depletion gave less benefit in MCMV-triggered than LCMV-triggered FHL, with a higher contribution of CD4 T cells and NK cells to IFN-gamma production after MCMV and likely MCMV-induced cytopathology ([PMID: 32419134](https://pubmed.ncbi.nlm.nih.gov/32419134/)). A negative preclinical result in one trigger model does not generalise. The human equivalent is the emapalumab subtype gradient.

A third caveat concerns exhaustion. Disrupting IL-33/ST2 signalling in murine FHL2 indirectly promotes CD8+ T-cell exhaustion, but reversing exhaustion does not affect mortality; exhaustion is an effect rather than the cause of extended survival ([PMID: 30515155](https://pubmed.ncbi.nlm.nih.gov/30515155/)). Mechanistic read-outs in these models need to be tied to survival before being treated as therapeutic targets.

### Model resources

MGI (mouse), IMSR and MMRRC (strain distribution), Alliance of Genome Resources (orthology), OMIA (natural animal disease), Cellosaurus and ATCC (cell lines).

---

## Mechanistic model and interpretation

Primary HLH is a single-pathway disease with a two-arm downstream branch and two off-pathway X-linked routes to the same syndrome.

**The pathway.** Nine genes occupy six sequential steps of lytic granule exocytosis, and blocking any one step produces the same clinical syndrome. The order is fixed by biochemistry: Munc13-4 is a GTP-Rab27A-binding protein ([PMID: 14699162](https://pubmed.ncbi.nlm.nih.gov/14699162/)), so UNC13D acts downstream of RAB27A, and the Rab27a-Munc13-4-syntaxin-11 cascade operates at the immunological synapse ([PMID: 16260137](https://pubmed.ncbi.nlm.nih.gov/16260137/)). This single-pathway architecture explains three observations at once: the phenotypic convergence of genetically distinct FHL subtypes; the fact that genotype does not stratify transplant outcome, because the downstream inflammatory burden rather than the upstream lesion determines who dies; and the split between syndromic and isolated forms, since LYST, AP3B1 and RAB27A act on organelles shared with melanocytes and platelets while PRF1, UNC13D, STX11 and STXBP2 act on steps unique to cytotoxic cells.

**The branch.** The genetic dissection in Prf1-/- mice separated two arms that had been conflated.

> "The hematologic features of HLH were completely dependent on IFN-γ production, with complete correction after loss of IFN-γ production without any role for CD8+ T cell-mediated IL-2 consumption. By contrast, the mechanistic contribution of the immunologic features was reversed, with no role for IFN-γ production but substantial correction after reduction of IL-2 consumption" ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/))

This predicts, and explains, the pharmacology. IFN-gamma neutralisation and ruxolitinib each reduce inflammation-associated anemia, but only ruxolitinib reduces T-cell and neutrophil numbers, activation and tissue infiltration ([PMID: 31015190](https://pubmed.ncbi.nlm.nih.gov/31015190/)). Single-agent IFN-gamma blockade controls laboratory abnormalities rapidly yet rarely cures; JAK1/2 inhibition, which covers both arms, gives broader control in models.

**The feed-forward loop.** The IL-2 arm is self-amplifying. Treg numbers collapse after LCMV inoculation in perforin-deficient mice through the combination of lower IL-2 secretion by conventional CD4+ T cells, increased IL-2 consumption by activated CD8+ T cells, and competitive soluble CD25; low Treg numbers were also observed in untreated patients during HLH flares ([PMID: 26947179](https://pubmed.ncbi.nlm.nih.gov/26947179/)). Excessive CD8+ T-cell activation rewires IL-2 homeostasis away from Treg maintenance and toward further inflammation, which converts a triggered inflammatory response into a self-sustaining one.

**Expansion, not failed contraction.** The CD8+ T-cell abnormality is excess expansion rather than failed contraction ([PMID: 16962048](https://pubmed.ncbi.nlm.nih.gov/16962048/)). This matters therapeutically: agents that stop proliferation or block the resulting cytokine signal work, while promoting apoptosis of an already-expanded pool is secondary.

**The off-pathway routes.** SAP couples the SLAM-family receptors that cytotoxic cells use specifically to recognise B cells, so SAP loss leaves killing of most targets intact but abolishes killing of EBV-infected B lymphocytes. XIAP restrains NOD2-driven inflammasome signalling, so its loss gives excess IL-18 and death-receptor-sensitive lymphocytes with no cytotoxicity defect. The clinical consequences differ measurably: in 20 X-linked patients, EBV infection was 76.9% in SAP deficiency versus 28.6% in XIAP deficiency and hypogammaglobulinemia 76.9% versus 14.3%, while HLH occurred in 30.8% versus 42.9% ([PMID: 31754776](https://pubmed.ncbi.nlm.nih.gov/31754776/)). IL-18 stays elevated in XIAP deficiency after clinical recovery while other pro-inflammatory cytokines normalise, with a further rise at each episode ([PMID: 24084330](https://pubmed.ncbi.nlm.nih.gov/24084330/)), making it a trait rather than a state marker and supporting IL-18 blockade in this subgroup.

**The diagnostic rule that follows.** A male with EBV-HLH needs SAP and XIAP protein testing even when NK cytotoxicity and perforin expression are normal.

**The brain as a sanctuary site.** Perivascular infiltration by activated CD8+ T cells and histiocytes produces a meningoencephalitis that systemic etoposide and dexamethasone penetrate poorly. This is why intrathecal methotrexate and prednisolone are part of HLH-2004, why isolated CNS relapse occurs after otherwise successful HSCT, and why CNS involvement is the main determinant of residual disability in cured patients.

---

## Evidence base

### Papers that establish the genetic and mechanistic core

| PMID | What it contributes | Evidence type |
|---|---|---|
| [41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/) | Names the core causal gene set; UK Biobank refutation of digenic carriage (OR 0.95, P = 1) | Human genetic, population-scale |
| [29355678](https://pubmed.ncbi.nlm.nih.gov/29355678/) | PRF1 accounts for up to 58% of FHL; T-cell gene therapy corrects the defect | Human clinical plus in vitro |
| [14699162](https://pubmed.ncbi.nlm.nih.gov/14699162/) | Munc13-4 as a GTP-Rab27-binding protein, fixing the pathway order | In vitro biochemistry |
| [16260137](https://pubmed.ncbi.nlm.nih.gov/16260137/) | Rab27a-Munc13-4-syntaxin-11 cascade at the immunological synapse | Review of disease genetics and biochemistry |
| [16962048](https://pubmed.ncbi.nlm.nih.gov/16962048/) | FHL genes mapped to pathway steps; expansion rather than contraction defect | Human clinical, mechanistic |
| [26931073](https://pubmed.ncbi.nlm.nih.gov/26931073/) | Rab37 as a competing negative regulator of Munc13-4 | In vitro, RBL-2H3 cells |
| [21148308](https://pubmed.ncbi.nlm.nih.gov/21148308/) | Munc13-4 restricts Rab27a-vesicle motility; Rab27a-independent readily releasable pool | Model organism, mouse neutrophils |
| [30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/) | The two-arm branch: IFN-gamma for hematologic, IL-2 consumption for immunologic | Model organism, genetic dissection |
| [26947179](https://pubmed.ncbi.nlm.nih.gov/26947179/) | Treg collapse mechanism; confirmed in patient blood during flares | Model organism plus human clinical |
| [39117812](https://pubmed.ncbi.nlm.nih.gov/39117812/) | CD8+ T cells as the source of pathogenic IFN-gamma | Review |

### Papers that establish the clinical and diagnostic picture

| PMID | What it contributes | Evidence type |
|---|---|---|
| [28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/) | Assay comparison in 1614 referrals; perforin AUC 0.971 vs NK 0.690 | Human clinical, diagnostic accuracy |
| [32375849](https://pubmed.ncbi.nlm.nih.gov/32375849/) | Genotype distribution in 311 Chinese patients; assays track variant severity | Human clinical |
| [42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/) | CNS involvement in HLH-2004: 33% symptoms, 73% abnormal CSF in verified FHL | Prospective multinational cohort |
| [41251694](https://pubmed.ncbi.nlm.nih.gov/41251694/) | Genotype-dependent CNS penetrance in 28 confirmed FHL children | Human clinical |
| [42173047](https://pubmed.ncbi.nlm.nih.gov/42173047/) | CNS as first manifestation in 30%; imaging abnormal in 19/19 | Human clinical |
| [33417087](https://pubmed.ncbi.nlm.nih.gov/33417087/) | Biomarker head-to-head in 120 critically ill adults | Human clinical |
| [43042729](https://pubmed.ncbi.nlm.nih.gov/43042729/) | Adapted HScore AUC 0.970; CD8+CD38+HLA-DR+ AUC 0.824 | Human clinical |
| [20816973](https://pubmed.ncbi.nlm.nih.gov/20816973/) | Flow cytometry for SAP and XIAP protein | Human clinical, methods |
| [21881043](https://pubmed.ncbi.nlm.nih.gov/21881043/) | Hypomorphic alleles in 14% of 175 adults; A91V in 48% of those | Human clinical |
| [16611257](https://pubmed.ncbi.nlm.nih.gov/16611257/) | A91V at 3.7% in CEPH families vs 26.2% in FHL patients (P = 0.0002) | Human genetic |
| [18496551](https://pubmed.ncbi.nlm.nih.gov/18496551/) | A91V shifts multiple sclerosis risk (OR 1.38, 95% CI 1.10-1.74) | Human genetic, case-control |

### Papers that establish outcome and treatment

| PMID | What it contributes | Evidence type |
|---|---|---|
| [40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/) | Genotype does not stratify transplant outcome; remission status does | Human clinical, n = 153 |
| [38385274](https://pubmed.ncbi.nlm.nih.gov/38385274/) | Ferritin predicts non-response, bilirubin predicts mortality | Registry, n = 143 |
| [28935695](https://pubmed.ncbi.nlm.nih.gov/28935695/) | HLH-2004 5-year survival 61% (95% CI 56-67) | Prospective trial |
| [33150824](https://pubmed.ncbi.nlm.nih.gov/33150824/) | Survival 26.4% where HSCT access is limited | Human clinical |
| [42038293](https://pubmed.ncbi.nlm.nih.gov/42038293/) | Emapalumab subtype gradient, 100% to 24% | Scoping review, n = 86 |
| [39190435](https://pubmed.ncbi.nlm.nih.gov/39190435/) | Emapalumab before RIC: severe mixed chimerism 5% vs 38% | Human clinical, n = 50 |
| [38662147](https://pubmed.ncbi.nlm.nih.gov/38662147/) | Target-mediated clearance above ~10,000 pg/mL IFN-gamma | Population PK, n = 58 |
| [42849082](https://pubmed.ncbi.nlm.nih.gov/42849082/) | Pre-transplant infection: 91.7% vs 33% one-year survival | Human clinical, n = 36 |
| [33740322](https://pubmed.ncbi.nlm.nih.gov/33740322/) | Conditioning comparison: treosulfan 89%, MAC 73%, RIC 42% | Human clinical, n = 36 |
| [35332305](https://pubmed.ncbi.nlm.nih.gov/35332305/) | Adult allo-HSCT: age, not conditioning, predicts survival | EBMT registry, n = 87 |
| [31015190](https://pubmed.ncbi.nlm.nih.gov/31015190/) | Ruxolitinib versus anti-IFN-gamma: distinct mechanisms | Model organism |
| [38446698](https://pubmed.ncbi.nlm.nih.gov/38446698/) | JAK1 versus JAK2 versus JAK1/2 selectivity across two HLH models | Model organism plus transcriptomics |

### Papers that challenge or qualify the findings

<i class="fa-solid fa-scale-balanced"></i> [PMID: 29695416](https://pubmed.ncbi.nlm.nih.gov/29695416/) shows that inflammasome blockade (Caspase-1 or ASC deletion) nearly abrogates IL-18 production in perforin-deficient mice without reducing IFN-gamma or improving survival. This separates the FHL mechanism from inflammasome-driven HLH and argues against IL-18 blockade as a general HLH therapy, while leaving the XIAP-specific case intact.

<i class="fa-solid fa-scale-balanced"></i> [PMID: 37228616](https://pubmed.ncbi.nlm.nih.gov/37228616/) found that combining ruxolitinib and anti-IFN-gamma at the doses used was no better than either agent alone, with combination therapy unexpectedly upregulating cell survival and proliferation genes. Two earlier studies of the combination reported conflicting results. This qualifies the "block both arms" prediction.

<i class="fa-solid fa-scale-balanced"></i> [PMID: 42397658](https://pubmed.ncbi.nlm.nih.gov/42397658/) found no clear benefit from adding ruxolitinib to emapalumab plus conventional therapy in 10 children, with a worse signal in the EBV-associated subgroup. Small and retrospective, but consistent with the mouse combination data.

<i class="fa-solid fa-triangle-exclamation"></i> [PMID: 42495637](https://pubmed.ncbi.nlm.nih.gov/42495637/) notes that normal NK or CTL function does not exclude a familial form affecting immune cells other than cytotoxic lymphocytes, limiting the functional-screening-first strategy. The citation snippet for this paper failed automated validation against the stored abstract, so the attribution is recorded here as provisional.

<i class="fa-solid fa-scale-balanced"></i> [PMID: 41121205](https://pubmed.ncbi.nlm.nih.gov/41121205/) reports that in 42 genetically verified XLP1 patients with neurological involvement, HSCT did not significantly improve survival in the primary dataset, though sensitivity analysis suggested a possible benefit. Overall mortality reached 52.4%. This qualifies the claim that transplant cures the X-linked forms once CNS disease is established.

---

## Supported and refuted hypotheses

| Hypothesis | Verdict | Evidence |
|---|---|---|
| Primary HLH is caused by biallelic defects in one pathway, perforin-dependent granule exocytosis | <i class="fa-solid fa-circle-check"></i> Supported | Nine genes mapped to six sequential steps; all molecularly solved cases in a 153-patient series fall into four pathway categories |
| IFN-gamma from hyperactivated CD8+ T cells is the proximal effector of hematologic pathology | <i class="fa-solid fa-circle-check"></i> Supported | Complete correction of hematologic features by loss of IFN-gamma production ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/)) |
| IL-2 consumption drives the immunologic features through Treg collapse | <i class="fa-solid fa-circle-check"></i> Supported | Substantial correction by reducing IL-2 consumption, with no role for IFN-gamma ([PMID: 30578871](https://pubmed.ncbi.nlm.nih.gov/30578871/), [PMID: 26947179](https://pubmed.ncbi.nlm.nih.gov/26947179/)) |
| Residual cytotoxic function sets the age of onset | <i class="fa-solid fa-circle-check"></i> Supported | Null alleles present under 6 months; hypomorphic alleles account for 14% of adult HLH ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/), [PMID: 21881043](https://pubmed.ncbi.nlm.nih.gov/21881043/)) |
| Perforin flow cytometry outperforms NK cytotoxicity for screening | <i class="fa-solid fa-circle-check"></i> Supported | AUC 0.971 vs 0.690 in 1614 referrals ([PMID: 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/)) |
| LYST disease occurs naturally in non-human species at the homologous locus | <i class="fa-solid fa-circle-check"></i> Supported | Interspecific complementation failure in four species pairs ([PMID: 3322007](https://pubmed.ncbi.nlm.nih.gov/3322007/)) |
| Genotype stratifies transplant outcome | <i class="fa-solid fa-circle-xmark"></i> Refuted | 7.4-point EFS spread, log-rank not significant ([PMID: 40263637](https://pubmed.ncbi.nlm.nih.gov/40263637/)) |
| Monoallelic or digenic carriage predisposes to inflammatory disease | <i class="fa-solid fa-circle-xmark"></i> Refuted | UK Biobank n = 469,589, OR 0.95, P = 1 ([PMID: 41915890](https://pubmed.ncbi.nlm.nih.gov/41915890/)) |
| A wild microbiome is sufficient to trigger HLH in perforin-deficient mice | <i class="fa-solid fa-circle-xmark"></i> Refuted | PKO-Wildling mice show no spontaneous disease ([PMID: 39548906](https://pubmed.ncbi.nlm.nih.gov/39548906/)) |
| Neurological symptoms identify CNS involvement | <i class="fa-solid fa-circle-xmark"></i> Refuted | 73% abnormal CSF vs 33% symptoms in verified FHL ([PMID: 42628036](https://pubmed.ncbi.nlm.nih.gov/42628036/)) |
| Emapalumab is a general anti-HLH therapy | <i class="fa-solid fa-circle-xmark"></i> Refuted | 100% response in familial HLH vs 24% in malignancy-associated (OR 50.7, p = 2.0e-08) ([PMID: 42038293](https://pubmed.ncbi.nlm.nih.gov/42038293/)) |
| Inflammasome blockade prevents fatal inflammation in FHL | <i class="fa-solid fa-circle-xmark"></i> Refuted | Caspase-1 and ASC deletion do not improve outcome in Prf1-/- mice ([PMID: 29695416](https://pubmed.ncbi.nlm.nih.gov/29695416/)) |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Methodological limitations of this investigation.** No primary dataset was provided; the work is a literature synthesis with computational re-analysis of published summary statistics. The Fisher exact test on emapalumab response (OR 50.7) pools three subtype categories from a scoping review of heterogeneous real-world publications, not a randomized comparison, so confounding by indication and by publication bias is likely. The odds ratio of 9.2 for A91V was computed from two published frequencies, not from individual-level data, so no confidence interval could be derived. Several PubMed searches for founder-variant frequencies returned no results, so those gaps reflect search failure as well as literature absence. One citation snippet (PMID 42495637) failed automated validation against the stored abstract and one (PMID 38937141) could not be checked because the paper was outside the retrieved literature list; both attributions are marked provisional where used.

<i class="fa-solid fa-triangle-exclamation"></i> **Stated gaps.**

1. **Residue-level structure of human perforin.** The MACPF pore-formation mechanism is resolved in Plasmodium and bacterial homologues, not in human PRF1. No structural explanation for the partial activity of A91V or any other specific missense variant was obtained.
2. **Verified gnomAD allele frequencies for founder variants.** Founder effects are described qualitatively in the literature but the population-specific frequencies were not retrieved. Pooled null-allele carrier frequency is also unknown.
3. **NCT identifiers for ongoing trials.** Agents under investigation are named in the review literature, but no trial registry identifiers were retrieved.
4. **A validated HLH-specific quality of life instrument.** None exists. Long-term neurological morbidity rates are the only available proxy.
5. **Epigenomic, spatial transcriptomic, single-cell and CRISPR screen data for primary HLH.** The only single-cell work located is in lymphoma-associated HLH, a different disease.
6. **OMIA and VBO identifiers.** Not verified for the animal CHS entries.
7. **Metabolomic and lipidomic signatures of primary HLH specifically.** The hypertriglyceridemia that forms a diagnostic criterion has no mechanistic characterization in this disease.

<i class="fa-solid fa-triangle-exclamation"></i> **Limitations in the underlying evidence.** The mouse model requires a trigger the human disease does not, and the therapeutic response depends on which trigger is used, so preclinical efficacy data generalize poorly. The large diagnostic accuracy study is a referral cohort, so spectrum bias toward severe disease is likely and the specificity figures may not transfer to unselected populations. Most transplant comparisons are retrospective single-centre or registry series with substantial era effects across 20 years of changing supportive care. Adult HLH literature is dominated by secondary disease, so adult outcome figures should not be applied to MONDO:0015541 without checking the genetic subgroup.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Revise the HLH-2004 functional criterion.** The simplest high-value action is to replace "low or absent NK-cell activity" with perforin mean channel fluorescence plus CD107a degranulation in the next criteria revision. The supporting data already exist ([PMID: 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/)) and the authors recommended it. A prospective validation in an unselected rather than referral population would close the spectrum-bias objection.

<i class="fa-solid fa-arrow-right"></i> **Make lumbar puncture at diagnosis mandatory rather than symptom-triggered.** Testing this requires a prospective cohort comparing routine against symptom-triggered CSF sampling with long-term neurological outcome as the endpoint. The predicted effect is a reduction in the 25% rate of psychomotor retardation among post-HSCT survivors.

<i class="fa-solid fa-flask"></i> **Prospectively test the emapalumab subtype prediction.** Stratify patients by genetic and functional subtype before treatment and measure CXCL9 as the IFN-gamma load surrogate. The prediction is that response correlates with baseline CXCL9 and with the absence of an ongoing malignant antigen source. This converts a retrospective subtype gradient into a prospective biomarker-guided indication.

<i class="fa-solid fa-flask"></i> **Randomize pre-conditioning emapalumab.** The chimerism result (severe mixed chimerism 5% vs 38%, 5-year intervention-free survival 73% vs 43%) comes from a non-randomized comparison in 50 children. A randomized trial of emapalumab within 21 days of reduced-intensity conditioning, with donor chimerism at one year as the primary endpoint, would settle whether the effect is causal or reflects selection of less inflamed patients.

<i class="fa-solid fa-dna"></i> **Reclassify PRF1 A91V in ClinVar.** Submit the frequency evidence (3.7% in CEPH worldwide families) against ACMG criterion BS1 with a recommendation to classify as a risk allele with reduced penetrance. Pair this with functional perforin testing in A91V carriers presenting with HLH to determine what fraction have measurably impaired lytic activity.

<i class="fa-solid fa-dna"></i> **Close the founder-variant frequency gap.** Query gnomAD v4 directly for each reported founder allele in PRF1, UNC13D, STX11 and STXBP2, stratified by genetic ancestry group, and compute the implied biallelic genotype frequency per population. This is a bounded computational task that would supply the carrier frequencies currently missing from the knowledge base.

<i class="fa-solid fa-microscope"></i> **Single-cell profiling of primary HLH.** No single-cell dataset exists for genetically confirmed primary HLH. Profiling peripheral blood and, where available, liver or marrow at diagnosis and at remission in PRF1, UNC13D and XIAP patients would test whether the PTTG1+ glycolytic monocyte state found in lymphoma-associated HLH ([PMID: 42384015](https://pubmed.ncbi.nlm.nih.gov/42384015/)) is shared or specific, and would quantify the Treg collapse at cell-type resolution.

<i class="fa-solid fa-flask"></i> **Resolve the ruxolitinib-plus-emapalumab combination question.** Three studies conflict, two mouse and one clinical, and the doses differ across all three. A dose-ranging mouse study using one trigger (LCMV-Armstrong) and one readout (survival plus CD8 T-cell transcriptome) across a factorial grid of ruxolitinib and anti-IFN-gamma doses would determine whether the reported antagonism is a real interaction or a dose artefact.

<i class="fa-solid fa-microscope"></i> **Determine the human perforin pore structure with disease variants.** Cryo-EM of human perforin prepore and pore assemblies carrying A91V and other common missense variants, following the approach used for Plasmodium PLP2 ([PMID: 42675073](https://pubmed.ncbi.nlm.nih.gov/42675073/)), would convert the hypomorphic classification from a clinical inference into a structural one.

<i class="fa-solid fa-arrow-right"></i> **Build the access case.** The 26.4% versus 62-86% survival gap between settings with and without allogeneic HSCT access is the largest single modifiable factor in this disease. A costed analysis of extending transplant access in high-consanguinity, low-resource settings would quantify the attainable mortality reduction more directly than any new drug.


## Artifacts

- [OpenScientist final report](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hemophagocytic_Lymphohistiocytosis-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 93 |
| Resolved | 89 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 89 |
| On topic | 45 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:40263637` (16 mentions) - Identifier did not resolve to a record
- `PMID:43030384` (5 mentions) - Identifier did not resolve to a record
- `PMID:42536924` (3 mentions) - Identifier did not resolve to a record
- `PMID:6358130` (3 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40153490` (3 mentions) - Structural basis for the pore-forming activity of a complement-like toxin.
  - shared terms: human

Weighed against this report's own most characteristic terms: `hlh`, `class`, `disease`, `fa-solid`, `primary`, `patient`, `prf1`, `cell`, `genetic`, `fhl`, `gene`, `transplant`, `ifn-gamma`, `unc13d`, `cns`, `stxbp2`, `human`, `genotype`, `trigger`, `cd8`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:40263637`: "The most important factor affecting OS and EFS in all genetic subgroups was remission status before HSCT."
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 104 |
| Resolved | 89 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 13 |
| Terms whose name was checked | 69 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 30 |
| Terms whose name is worth a second look | 18 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001945` (1 mention) - the report calls it "Clinical sign"; HP calls it **Fever**
- `HP:0001744` (1 mention) - the report calls it "Clinical sign"; HP calls it **Splenomegaly**
- `HP:0002240` (1 mention) - the report calls it "Clinical sign"; HP calls it **Hepatomegaly**
- `HP:0001903` (1 mention) - the report calls it "Laboratory"; HP calls it **Anemia**
- `HP:0001873` (1 mention) - the report calls it "Laboratory"; HP calls it **Thrombocytopenia**
- `HP:0001875` (1 mention) - the report calls it "Laboratory"; HP calls it **Decreased total neutrophil count**
- `HP:0003281` (1 mention) - the report calls it "Laboratory"; HP calls it **Increased circulating ferritin concentration**
- `HP:0002155` (1 mention) - the report calls it "Laboratory"; HP calls it **Hypertriglyceridemia**
- `HP:0011900` (1 mention) - the report calls it "Laboratory"; HP calls it **Hypofibrinogenemia**
- `HP:0030829` (1 mention) - the report calls it "Laboratory"; HP calls it **Abnormal breath sound**
- `HP:0012155` (1 mention) - the report calls it "Pathology"; HP calls it **Decreased corneal sensation**
- `HP:0012177` (1 mention) - the report calls it "Laboratory"; HP calls it **Abnormal natural killer cell physiology**
- `HP:0012638` (1 mention) - the report calls it "Clinical sign"; HP calls it **Abnormal nervous system physiology**
- `HP:0002921` (1 mention) - the report calls it "Laboratory"; HP calls it **Abnormal cerebrospinal fluid morphology**
- `HP:0001250` (1 mention) - the report calls it "Clinical sign"; HP calls it **Seizure**
- `HP:0001268` (1 mention) - the report calls it "Developmental"; HP calls it **Mental deterioration**
- `HP:0007513` (1 mention) - the report calls it "Physical"; HP calls it **Generalized hypopigmentation**
- `HP:0002216` (1 mention) - the report calls it "Physical"; HP calls it **Premature graying of hair**
- `HP:0012205` (1 mention) - the report calls it "Pathology"; HP calls it **Globozoospermia**
- `HP:0001892` (1 mention) - the report calls it "Clinical sign"; HP calls it **Abnormal bleeding**
- `HP:0004313` (1 mention) - the report calls it "Laboratory"; HP calls it **Decreased circulating immunoglobulin concentration**
- `HP:0002028` (1 mention) - the report calls it "Clinical sign"; HP calls it **Chronic diarrhea**
- `NCIT:C491` (1 mention) - the report calls it "Topoisomerase II inhibitor; depletes activated T cells"; NCIT calls it **Etoposide**
- `NCIT:C563` (1 mention) - the report calls it "Corticosteroid; CNS-penetrant"; NCIT calls it **Idoxuridine**
- `NCIT:C405` (1 mention) - the report calls it "Calcineurin inhibitor"; NCIT calls it **Cyclophosphamide**
- `NCIT:C1645` (1 mention) - the report calls it "Polyclonal T-cell depletion"; NCIT calls it **Dimethyl Ether**
- `NCIT:C1740` (1 mention) - the report calls it "Anti-CD52 monoclonal antibody"; NCIT calls it **Aromatase Inhibitor**
- `NCIT:C128800` (1 mention) - the report calls it "Anti-IFN-gamma human monoclonal antibody"; NCIT calls it **Submucosal Lesion**
- `NCIT:C116063` (1 mention) - the report calls it "JAK1/2 inhibitor"; NCIT calls it **Hour Times Micromole per liter per Gram**
- `NCIT:C47688` (1 mention) - the report calls it "IL-1 receptor antagonist"; NCIT calls it **Procaine Hydrochloride**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCBITaxon:11623` (1 mention), reported as "Lymphocytic choriomeningitis virus" - NCBITaxon does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `NCIT:C116063` (Hour Times Micromole per liter per Gram) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0015541` (5 mentions) - the report calls it "genetic hemophagocytic lymphohistiocytosis"; MONDO calls it **hereditary hemophagocytic lymphohistiocytosis**, and lists "genetic hemophagocytic lymphohistiocytosis" among its other names
- `NCBITaxon:10376` (1 mention) - the report calls it "Epstein-Barr virus (HHV-4)"; NCBITaxon calls it **human gammaherpesvirus 4**, and lists "Epstein-Barr virus EBV" among its other names
- `NCBITaxon:2104` (1 mention) - the report calls it "Mycoplasma pneumoniae"; NCBITaxon calls it **Mycoplasmoides pneumoniae**
- `NCBITaxon:5658` (1 mention) - the report calls it "Leishmania (visceral)"; NCBITaxon calls it **Leishmania <genus>**, and lists "Leishmania" among its other names
- `NCBITaxon:784` (1 mention) - the report calls it "Orientia tsutsugamushi (scrub typhus)"; NCBITaxon calls it **Orientia tsutsugamushi**
- `UBERON:0002360` (1 mention) - the report calls it "Meninges"; UBERON calls it **meninx**
- `NCIT:C642` (1 mention) - the report calls it "Antifolate"; NCIT calls it **Methotrexate**, and lists "Novatrex" among its other names
- `NCIT:C769` (1 mention) - the report calls it "Corticosteroid"; NCIT calls it **Prednisolone**, and lists "Cortisolone" among its other names
- `NCIT:C84217` (1 mention) - the report calls it "Anti-IL-6 receptor antibody"; NCIT calls it **Tocilizumab**, and lists "IL-6 receptor monoclonal antibodies: tocilizumab" among its other names
- `NCIT:C1702` (1 mention) - the report calls it "Anti-CD20 antibody"; NCIT calls it **Rituximab**, and lists "Chimeric Anti-CD20 Antibody" among its other names
- `NCIT:C569` (1 mention) - the report calls it "Polyclonal immunoglobulin"; NCIT calls it **IgM**, and lists "Immunoglobulin M" among its other names
- `NCIT:C15431` (1 mention) - the report calls it "Cell therapy"; NCIT calls it **Hematopoietic Cell Transplantation**, and lists "Stem Cell Transplant" among its other names
- `NCBITaxon:9685` (1 mention) - the report calls it "Cat (*Felis catus*)"; NCBITaxon calls it **Felis catus**
- `NCBITaxon:452646` (1 mention) - the report calls it "Mink (*Neogale vison*)"; NCBITaxon calls it **Neogale vison**
- `NCBITaxon:9913` (1 mention) - the report calls it "Cattle (*Bos taurus*)"; NCBITaxon calls it **Bos taurus**
- `NCBITaxon:10090` (1 mention) - the report calls it "Mouse (*Mus musculus*)"; NCBITaxon calls it **Mus musculus**
- `NCBITaxon:9733` (1 mention) - the report calls it "Killer whale (*Orcinus orca*)"; NCBITaxon calls it **Orcinus orca**
- `NCBITaxon:9627` (1 mention) - the report calls it "Blue fox and silver fox (*Vulpes*)"; NCBITaxon calls it **Vulpes vulpes**, and lists "silver fox" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.