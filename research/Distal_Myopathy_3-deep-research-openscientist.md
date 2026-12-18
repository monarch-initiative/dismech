---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T00:54:57.316523'
end_time: '2026-12-05T00:54:58.155098'
duration_seconds: 0.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Myopathy 3
  mondo_id: MONDO:0012410
  category: Mendelian
  causal_genes: HNRNPA1
  omim_id: OMIM:610099
  synonyms: MPD3; distal myopathy type 3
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
provider_job_id: eb4c89c2-90ef-45c2-8a0b-6ea0b96bce56
provider_job_url: https://www.openscientist.io/job/eb4c89c2-90ef-45c2-8a0b-6ea0b96bce56
run_metadata:
  job_id: eb4c89c2-90ef-45c2-8a0b-6ea0b96bce56
citation_count: 29
reference_validation:
  total_references: 38
  verified: 38
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 38
  on_topic: 16
  off_topic: 4
  off_topic_references:
  - PMID:10769024
  - PMID:16847328
  - PMID:15738418
  - PMID:22546510
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 81
  verified: 76
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 36
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: MONDO:0012410
    reported_labels:
    - MONDO
    - EBI OLS4
    ontology_label: Finnish upper limb-onset distal myopathy
  - term_id: DOID:0111189
    reported_labels:
    - Disease Ontology
    ontology_label: distal myopathy 3
  - term_id: UBERON:0004264
    reported_labels:
    - Musculature of lower leg
    ontology_label: lower leg skin
  - term_id: UBERON:0004468
    reported_labels:
    - Infraspinatus
    ontology_label: set of muscles of vertebral column
  - term_id: CL:0000594
    reported_labels:
    - involvement untested
    ontology_label: skeletal muscle satellite cell
  - term_id: HP:0012722
    reported_labels:
    - asymmetric involvement
    ontology_label: Heart block
  - term_id: NCIT:C15630
    reported_labels:
    - Supportive care
    ontology_label: Vegan Diet
  - term_id: NCIT:C15682
    reported_labels:
    - Physical therapy
    ontology_label: Dose-Rate
  - term_id: NCIT:C15317
    reported_labels:
    - Occupational therapy
    ontology_label: Second-Look Surgery
  - term_id: NCIT:C50085
    reported_labels:
    - Orthotic device (ankle-foot orthosis)
    ontology_label: Oxygen Monitor Subassembly Device
  - term_id: NCIT:C15329
    reported_labels:
    - Genetic counseling
    ontology_label: Surgical Procedure
  - term_id: NCIT:C16501
    reported_labels:
    - Echocardiography (surveillance)
    ontology_label: Developmental Biology
  labels_variant: 12
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - UniProtKB
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Myopathy 3
- **MONDO ID:** MONDO:0012410 (if available)
- **Causal gene(s):** HNRNPA1
- **OMIM:** OMIM:610099
- **Synonyms:** MPD3; distal myopathy type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Myopathy 3** covering all of the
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

# Distal myopathy 3 (MPD3, MONDO:0012410, OMIM:610099): a disease knowledge base report

## Summary

Distal myopathy 3 is an autosomal dominant, adult-onset distal myopathy caused by heterozygous variants in **HNRNPA1** (HGNC:5031, OMIM \*164017), the gene encoding heterogeneous nuclear ribonucleoprotein A1 at 12q13.13. The defining lesion in the original Finnish pedigree is a 160 bp deletion that removes the whole of exon 10, the last coding exon, together with the native stop codon (ClinVar VCV002575312, NM_031157.4:c.1064-63_\*4+37del, GRCh38 chr12:54,284,194-54,284,353). Hackman and colleagues identified it in 2021 by genome sequencing with structural-variant calling ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)), which resolved a 17-year ambiguity left by the 2004 linkage study that produced equal maximum multipoint LOD scores of 3.01 at two loci, 8p22-q11 and 12q13-q22 ([PMID: 15036327](https://pubmed.ncbi.nlm.nih.gov/15036327/)). The 12q locus carries the causal variant.

This investigation added the molecular consequence that the primary literature had not stated. Reconstructing the mutant transcript from the Ensembl GRCh38 genomic sequence of ENST00000340913 and translating it gives **p.(Gly356AsnfsTer4)** in isoform A1-B numbering, equivalently p.(Gly304AsnfsTer4) in A1-A numbering: a 358-residue protein that loses the terminal 17 residues GYGGSSSSSSYGSGRRF and gains the three-residue stub NKA. The new stop codon sits at nucleotides 1,156-1,158 of the mutant mRNA, 11 nt downstream of the final exon-exon junction and inside the last exon, so the 50-nucleotide rule for nonsense-mediated decay is not triggered. That computed prediction matches the published RNA sequencing result exactly: the mutant allele produces a stable shorter transcript alongside the wild-type one. The mutant protein is made.

The mechanism is a C-terminal gain of function, not haploinsufficiency. All 11 reported pathogenic HNRNPA1 variants fall in the C-terminal prion-like domain (11/11 in residues 186-321, binomial p = 8.2 × 10⁻⁵, relative risk 2.35), with 8 of 11 between the start of the M9/PY-NLS motif and the terminus (p = 6.7 × 10⁻⁵, RR 4.31) and 6 of 11 in the terminal 21 residues (p = 2.8 × 10⁻⁵). HNRNPA1 is among the most loss-of-function-constrained genes in gnomAD (pLI 0.999998, LOEUF 0.296, 7 observed versus 44.4 expected LoF alleles), yet no myopathy allele anywhere in the gene is a simple null. A conservation analysis found that all 13 hnRNP A/B proteins and hnRNPA1 orthologues examined end in an aromatic residue against a 10.9 % background frequency (one-sided binomial p = 3.2 × 10⁻¹³), and that hnRNPA1 has ended in Gly-Arg-Arg-Phe since the last common ancestor of zebrafish and human. Three allele classes that cause HNRNPA1 distal myopathy all destroy that terminal motif: the MPD3 deletion removes it, the \*373Tyr and \*373Ser stop-loss alleles bury Phe372 behind six new residues, and N319I (A1-B) substitutes a residue at the start of the M9 motif that carries the terminus into Transportin-1. The predicted downstream consequence is failed Transportin-1-dependent nuclear re-import, cytoplasmic retention of hnRNPA1 in myofibres, capture into stress granules, and maturation into the p62- and TDP-43-positive inclusions with rimmed vacuoles seen on patient biopsy. Weakness starts in the intrinsic, thenar and hypothenar hand muscles in the fourth to fifth decade, spreads to the lower legs and then proximally, and does not shorten life span. No disease-modifying therapy or interventional trial exists.

---

## 1. Disease information

### Overview

Distal myopathy 3 is a rare, autosomal dominant, slowly progressive skeletal muscle disease defined in a single large Finnish pedigree. Weakness begins in the small muscles of the hand, which inverts the usual tibial-onset pattern of the other Finnish distal myopathies (GNE myopathy, titin-related tibial muscular dystrophy). Muscle biopsy at advanced stage shows dystrophic change with rimmed vacuoles and cytoplasmic inclusions. Creatine kinase is normal or mildly elevated and electromyography is myopathic, which distinguishes the condition from neurogenic causes of distal weakness.

The name is a serial number and the entity has been confused with other numbered distal myopathies. MPD2 is caused by MATR3, MPD4 by FLNC, MPD5 by ACTN2. This report follows MONDO:0012410 / OMIM 610099 / HNRNPA1 throughout.

### Identifiers

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0012410 | Finnish upper limb-onset distal myopathy |
| OMIM | 610099 | Myopathy, distal, 3 (MPD3) |
| Orphanet | ORPHA:399086 | HNRNPA1-related adult-onset distal myopathy |
| Disease Ontology | DOID:0111189 | |
| MedGen | 400595 | |
| UMLS | C1864706 | |
| SNOMED CT | 763718009 | |
| GARD | 0017652 | |
| ICD-10 | G71.0 (muscular dystrophy) | No MPD3-specific code |
| ICD-11 | 8C70.Y (other specified muscular dystrophy) | No MPD3-specific code |
| MeSH | D049288 (Distal Myopathies) | No MPD3-specific descriptor |
| Causal gene | HGNC:5031, HNRNPA1, OMIM \*164017, Ensembl ENSG00000135486 | 12q13.13 |
| Protein | UniProt P09651 | hnRNPA1 |

Cross-references were retrieved from the EBI OLS4 API for MONDO:0012410 and from Orphanet's api.orphacode.org for ORPHA:399086. MONDO parents: distal myopathy (MONDO:0019952), autosomal dominant distal myopathy. Orphanet preferential parent: ORPHA:98006 rare neurologic disease.

### Synonyms

MPD3; distal myopathy type 3; myopathy, distal, 3; Finnish upper limb-onset distal myopathy; HNRNPA1-related adult-onset distal myopathy; Welander-like distal myopathy (historical); Mahjneh distal myopathy (historical).

### Source of information

<i class="fa-solid fa-triangle-exclamation"></i> All clinical information derives from aggregated disease-level resources (OMIM, Orphanet, HPO) and from published case series, principally the single Finnish pedigree of Hackman et al. 2021 and a small number of unrelated HNRNPA1 myopathy families. No electronic health record cohort, no patient registry and no natural history study exists for MPD3 specifically.

---

## 2. Etiology

### Disease causal factors

MPD3 is a Mendelian, monogenic disease. The cause is a heterozygous germline variant in HNRNPA1. There is no infectious, toxic or nutritional contribution reported. In the index family the lesion is a 160 bp deletion of exon 10, segregating with disease by Sanger sequencing in the affected members tested.

> "Genome sequencing of three affected family members combined with structural variant calling revealed a small heterozygous deletion of 160 base pairs spanning the second last exon 10 of the heterogeneous nuclear ribonucleoprotein A1 (HNRNPA1) gene, which is in the linked region on chromosome 12." ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/))

### Genetic risk factors

The causal variant is the entire genetic risk. No susceptibility locus, GWAS signal or polygenic contribution has been described for MPD3. The GWAS Catalog holds no entry for distal myopathy 3.

### Environmental risk factors

<i class="fa-solid fa-circle-question"></i> None identified. Age is the only consistent correlate of manifestation: the disease is not detectable clinically before the fourth decade in reported individuals. No sex bias has been reported. Family history is the operative risk factor, with 50 % transmission risk from an affected parent.

### Protective factors

<i class="fa-solid fa-circle-question"></i> No genetic or environmental protective factor is known. gnomAD contains no HNRNPA1 variant reported as protective. No dietary or lifestyle intervention has been tested.

### Gene-environment interactions

<i class="fa-solid fa-circle-question"></i> No GxE interaction has been demonstrated for MPD3. One mechanistically plausible candidate follows from hnRNPA1 cell biology rather than from patient data: cellular stress drives hnRNPA1 into the cytoplasm. Osmotic shock and UVC irradiation cause marked cytoplasmic accumulation of hnRNPA1 through MKK3/6-p38 signalling ([PMID: 10769024](https://pubmed.ncbi.nlm.nih.gov/10769024/)), and stress-induced cytoplasmic hnRNPA1 collects in stress granules in an Mnk1/2-dependent manner ([PMID: 16847328](https://pubmed.ncbi.nlm.nih.gov/16847328/)). If the mutant protein cannot return to the nucleus, repeated stress cycles would ratchet it into the cytoplasm. This is a prediction, not an observation in MPD3 muscle. The Comparative Toxicogenomics Database records no chemical-disease association for MPD3.

---

## 3. Phenotypes

The HPO annotation set for OMIM:610099 contains 14 terms, retrieved from the ontology.jax.org API.

| HPO term | Label | Type | Onset | Severity | Progression | Frequency |
|---|---|---|---|---|---|---|
| HP:0002460 | Distal muscle weakness | Clinical sign | 4th-5th decade | Moderate to severe | Progressive | Obligate |
| HP:0003693 | Distal amyotrophy | Physical manifestation | 4th-5th decade | Moderate | Progressive | Frequent |
| HP:0009473 | Joint contracture of the hand | Physical manifestation | Early | Mild to moderate | Progressive | 20/20 (100 %) |
| HP:0003694 | Late-onset proximal muscle weakness | Clinical sign | Late, after distal | Moderate | Progressive | Frequent |
| HP:0003805 | Rimmed vacuoles | Laboratory (histopathology) | Advanced stage | Not applicable | Accumulates | Frequent at biopsy |
| HP:0003560 | Muscular dystrophy | Laboratory (histopathology) | Advanced stage | Moderate | Progressive | Frequent |
| HP:0003458 | EMG: myopathic abnormalities | Laboratory (electrophysiology) | At presentation | Not applicable | Stable finding | Frequent |
| HP:0003376 | Steppage gait | Clinical sign | After hand onset | Moderate | Progressive | Frequent |
| HP:0002312 | Clumsiness | Symptom | Early | Mild | Progressive | Frequent |
| HP:0008180 | Mildly elevated creatine kinase | Laboratory (serum) | At presentation | Mild | Stable | Frequent |
| HP:0003677 | Slowly progressive | Course descriptor | Lifelong | Not applicable | Not applicable | Obligate |
| HP:0001760 | Abnormal foot morphology | Physical manifestation | Later | Mild | Progressive | Occasional |
| HP:0001171 | Split hand | Physical manifestation | Later | Mild | Progressive | Occasional |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | Not applicable | Not applicable | Not applicable | Obligate |

Joint contracture of the hand (HP:0009473) is the only term with a recorded frequency, annotated 20/20, that is 100 % of the 20 described family members.

Terms supported by the clinical description but not currently in the OMIM:610099 annotation set, suggested for the knowledge base entry: HP:0009004 distal upper limb amyotrophy, HP:0007126 distal lower limb amyotrophy, HP:0003547 adult onset, HP:0003676 progressive disorder, HP:0003202 skeletal muscle atrophy, HP:0003557 increased variability in muscle fibre diameter, HP:0003828 variable expressivity.

> "Small hand muscles (intrinsic, thenar, and hypothenar) were first involved with spread to the lower legs and later proximal muscles." ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/))

### Quality of life impact

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for MPD3. Impact is inferred from the weakness distribution. Loss of thenar and hypothenar bulk with hand contractures removes pinch grip and fine manipulation, affecting writing, buttoning, keyboard use and tool handling, and it arrives first, during working life. Steppage gait from anterior and posterior lower-leg involvement brings tripping risk and later requires ankle-foot orthoses. Proximal spread affects stair climbing and rising from a chair. No respiratory failure, no cardiomyopathy and no loss of ambulation has been reported in the index pedigree, so the burden is functional and does not shorten life.

### Phenotypes absent in MPD3 that define the related HNRNPA1 phenotype

No Paget disease of bone, no frontotemporal dementia and no motor neuron disease term appears in the OMIM:610099 annotation set. Their absence separates MPD3 from HNRNPA1 multisystem proteinopathy caused by D262V/D262N, despite the shared gene and the shared C-terminal mutational region.

---

## 4. Genetic and molecular information

### Causal gene

HNRNPA1, HGNC:5031, OMIM \*164017, Ensembl ENSG00000135486, 12q13.13. Two protein isoforms are in active clinical and literature use, and they differ by 52 residues:

| Isoform | UniProt | Length | Transcript | Status |
|---|---|---|---|---|
| A1-A | P09651-2 | 320 aa | | Common in older literature |
| A1-B | P09651-1 | 372 aa | NM_031157.4 / ENST00000340913 | MANE Select |

Domain architecture (A1-A numbering): RRM1 residues 14-97, RRM2 residues 105-184, C-terminal low-complexity prion-like domain approximately 186-320, PY-NLS (M9 motif) approximately 268-305 recognised by Transportin-1 / Karyopherin-β2.

### The MPD3 allele

| Attribute | Value |
|---|---|
| ClinVar accession | VCV002575312 |
| HGVS cDNA | NM_031157.4(HNRNPA1):c.1064-63_\*4+37del |
| Genomic (GRCh38) | chr12:54,284,194-54,284,353, 160 bp deletion |
| Classification | Pathogenic, for "Finnish upper limb-onset distal myopathy" |
| Variant type | Intragenic structural variant (small deletion) |
| Origin | Germline, heterozygous |
| Allele frequency | Absent from gnomAD, ExAC and TOPMed |
| Exon removed | Exon 10 of ENST00000340913, chr12:54,284,258-54,284,317 (60 bp), entirely within the deletion |
| Predicted protein | p.(Gly356AsnfsTer4) (A1-B) = p.(Gly304AsnfsTer4) (A1-A) |
| Functional class | Gain of function / dominant negative at the C-terminus |

{{figure:plot_3.png|caption=The MPD3 deletion chr12:54,284,194-54,284,353 mapped onto the HNRNPA1 canonical transcript ENST00000340913. Exon 10, the last coding exon, lies entirely inside the deletion and no other exon overlaps it. Exons 1-9 contribute 1,063 nt, which is not a multiple of three, so splicing exon 9 to exon 11 shifts the reading frame.}}

### Predicted protein consequence (original computation)

Deleting chr12:54,284,194-54,284,353 removes exon 10 in full and leaves the intron 9 donor and intron 10 acceptor intact, so exon 9 splices directly to exon 11. Translating the resulting mRNA from the normal start codon gives the following.

| Quantity | Wild type | MPD3 mutant |
|---|---|---|
| Protein length | 372 aa | 358 aa |
| C-terminal sequence | ...GGQYFAKPRNQG \| GYGGSSSSSSYGSGRRF-stop | ...GGQYFAKPRNQG \| NKA-stop |
| First divergent codon | not applicable | 356 (A1-B) = 304 (A1-A) |
| mRNA length | 3,744 nt | 3,684 nt |
| Last exon-exon junction | not applicable | nt 1,145/1,146 |
| Stop codon position | not applicable | nt 1,156-1,158 |
| Distance from stop to last junction | not applicable | +11 nt, inside the final exon |
| NMD predicted | not applicable | <i class="fa-solid fa-circle-xmark"></i> No (50-nt rule not triggered) |

The computed NMD prediction matches the published observation:

> "RNA sequencing showed that the mutant allele produces a shorter mutant mRNA transcript compared with the wild-type allele." ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/))

Amino acid composition of the lost 17-mer GYGGSSSSSSYGSGRRF: 29.4 % glycine, 35.3 % serine, 17.6 % aromatic (Tyr356, Tyr366, Phe372), 11.8 % charged. The three-residue replacement NKA contains no glycine and no aromatic residue and is 33.3 % charged. For reference, the whole prion-like domain (A1-B 203-372) is 44.7 % glycine and 15.9 % aromatic.

{{figure:plot_5.png|caption=Predicted MPD3 mutant protein p.(Gly356AsnfsTer4). Left, the 17 lost C-terminal residues and the three-residue NKA replacement. Centre, amino acid composition of the deleted segment against the whole prion-like domain. Right, the position of the new stop codon 11 nt inside the final exon, which explains why the transcript escapes nonsense-mediated decay.}}

<i class="fa-solid fa-lightbulb"></i> The composition result refines the mechanism. Aromatic residues are the stickers that drive prion-like-domain phase separation. This allele deletes three of them together with five glycines, which should lower the intrinsic phase-separation propensity of the mutant chain. A strengthened-steric-zipper model therefore does not transfer to this particular allele. Cross-seeding of the wild-type product through the intact proximal prion-like domain remains available.

### Positional clustering of all reported pathogenic variants

Eleven curated disease-associated HNRNPA1 lesions in consistent A1-A numbering: D262V, D262N, N267 (reported as N319I in A1-B numbering), P288A, P288S, G304Nfs\*3, the MPD3 exon-10 deletion (frameshift at 304), \*321Eext\*6, \*321Qext\*6, \*321Yext\*6, \*321Sext\*6.

| Window (A1-A) | Fraction of protein | Observed | Expected | Binomial p (one-sided) | Relative risk |
|---|---|---|---|---|---|
| Prion-like domain 186-321 | 42.5 % | 11/11 | 4.67 | 8.17 × 10⁻⁵ | 2.35 |
| M9 start to terminus 268-321 | 16.9 % | 8/11 | 1.86 | 6.67 × 10⁻⁵ | 4.31 |
| Terminal 21 residues 301-321 | 6.6 % | 6/11 | 0.73 | 2.77 × 10⁻⁵ | 8.25 |

The two RNA recognition motifs (RRM1 14-97, RRM2 105-184), which together make up 57 % of the protein, carry no reported pathogenic variant at all.

{{figure:plot_1.png|caption=Reported pathogenic HNRNPA1 variants mapped onto the protein domain architecture. Every variant falls in the C-terminal prion-like domain, and the sharpest clustering is in the segment running from the M9/PY-NLS motif to the terminus. The two RNA recognition motifs carry no reported pathogenic variant.}}

> "Pathogenic HNRNPA1 variants underlying myopathy have been reported only in the prion-like domain of the heterogenous nuclear ribonucleoproteins A1, while two variants in the nuclear localization (PY-NLS) domain were described in ALS." ([PMID: 35550112](https://pubmed.ncbi.nlm.nih.gov/35550112/))

### Numbering correction

<i class="fa-solid fa-triangle-exclamation"></i> Direct inspection of UniProt P09651-2 and P09651-1 shows that A1-A residue 319 is Arg and residue 320 is Phe, so an Asn319 does not exist in A1-A numbering. A1-B residue 319 is Asn, which maps to A1-A residue 267, at the N-terminal end of the M9/PY-NLS motif. The variant published as N319I is therefore numbered on A1-B. An earlier figure from this investigation of 9/11 in residues 281-321 with p = 3.9 × 10⁻⁷ used the mis-assigned position and is superseded by the table above. Any knowledge base entry should record both coordinates for every allele: D262V (A1-A) = D314 (A1-B), P288A = P340, p.Gly304Asnfs (A1-A) = p.Gly356Asnfs (A1-B), \*321ext = \*373ext.

### Variant classification in ClinVar

HNRNPA1 holds 142 ClinVar records: 10 Pathogenic, 18 Likely pathogenic, 59 variants of uncertain significance, 42 Likely benign, 6 Benign, 3 Benign/Likely benign, and the remainder with other or conflicting assertions.

### Population constraint and why PVS1 should not be applied

gnomAD v4 constraint for ENSG00000135486, retrieved from the gnomAD GraphQL API:

| Metric | Value |
|---|---|
| Observed LoF | 7 |
| Expected LoF | 44.44 |
| o/e LoF | 0.158 (90 % CI 0.090-0.296) |
| LOEUF | 0.296 |
| pLI | 0.999998 |
| LoF Z | 4.76 |
| Observed missense | 193 |
| Expected missense | 465.8 |
| o/e missense | 0.414 |
| Missense Z | 5.39 |

{{figure:plot_2.png|caption=HNRNPA1 reference data assembled from four APIs: the full HPO annotation set for OMIM:610099, ClinVar detail for the MPD3 deletion, orthologue and model-organism allele counts from the Alliance of Genome Resources, and gnomAD v4 constraint metrics showing pLI 0.999998 and LOEUF 0.296.}}

<i class="fa-solid fa-circle-check"></i> Strong constraint shows that HNRNPA1 dosage matters. The absence of any myopathy-causing truncating allele upstream of exon 10 shows that MPD3 is not a haploinsufficiency disorder. The practical consequence for variant interpretation: PVS1 should not be applied to HNRNPA1 truncating variants in a myopathy context, and only C-terminal alleles carry the established mechanism.

### Conservation of the deleted segment

Human and mouse hnRNPA1 (A1-A, 320 aa) are 100.0 % identical at every position, so all 119 sliding 17-residue windows across the prion-like domain score 100 % identity and the MPD3-deleted segment is not a conserved island relative to its neighbours. Divergence appears only at greater evolutionary distance. Terminal-17 identity to human is 100 % in cow, rat and mouse, 58.8 % in coelacanth (*Latimeria chalumnae*) and 41.2 % in zebrafish, while the terminal Gly-Arg-Arg-Phe is retained in all of them. Among paralogues, terminal-17 identity is 94.1 % for hnRNPA1L2, 47.1 % for hnRNPA2B1 and 41.2 % for hnRNPA3.

{{figure:plot_6.png|caption=Conservation test. Human hnRNPA1 isoform A1-A compared against true orthologues retrieved from the Ensembl homology endpoint and against human paralogues, with the MPD3-deleted 17-mer placed in the distribution of all prion-like-domain windows. Human and mouse hnRNPA1 are identical at every residue, so the deleted segment is not a conserved island: the whole protein is invariant in mammals.}}

### The terminal basic-aromatic motif

C-terminal analysis of 13 sequences: 8 human hnRNP A/B family members (hnRNPA1 A1-A P09651-2, hnRNPA2B1 P22626, hnRNPA3 P51991, hnRNPA1L2 Q32P51, hnRNPAB Q99729, hnRNPD Q14103, hnRNPA0 Q13151, hnRNPDL O14979) and 5 hnRNPA1 orthologues from Ensembl homology (mouse, rat, cow, coelacanth, zebrafish). All 13 terminate in an aromatic residue, Phe in 8 and Tyr in 5. The pooled aromatic frequency across these sequences is 10.9 %, giving an expected count of 1.42 of 13 and a one-sided binomial p = 3.2 × 10⁻¹³. The last five residues of all 5 hnRNPA1 orthologues plus hnRNPA3 and hnRNPA1L2 contain exactly 2 basic residues, and every hnRNPA1 orthologue from zebrafish to human ends in G-R-R-F.

{{figure:plot_7.png|caption=The terminal aromatic residue of the hnRNP A/B family. All 13 sequences examined end in Phe or Tyr against a 10.9 percent background aromatic frequency (one-sided binomial p = 3.2e-13). The MPD3 deletion removes this terminus and substitutes NKA, while the *373Tyr and *373Ser stop-loss alleles bury Phe372 behind six added residues.}}

<i class="fa-solid fa-lightbulb"></i> A free C-terminal aromatic residue preceded by basic residues is the invariant feature of this protein family, held for more than 400 million years. The three allele classes that cause HNRNPA1 distal myopathy all destroy it by three different routes. This gives one structural statement covering alleles previously described as unrelated types (structural deletion, stop loss, missense).

### Somatic versus germline

All reported HNRNPA1 myopathy variants are germline. COSMIC records somatic HNRNPA1 alterations in tumours, but none is linked to a myopathy phenotype and no somatic mechanism applies to MPD3.

### Modifier genes

<i class="fa-solid fa-circle-question"></i> No modifier gene has been identified for MPD3. A precedent for digenic modification exists in the wider distal myopathy space: pathogenic SQSTM1 variants cause distal myopathy when combined with a common TIA1 polymorphism ([PMID: 33458580](https://pubmed.ncbi.nlm.nih.gov/33458580/)). Whether an analogous modifier shapes MPD3 expressivity is untested, and the single-family pedigree is too small to detect one.

### Epigenetic information

<i class="fa-solid fa-circle-question"></i> No DNA methylation, histone modification or chromatin study of MPD3 muscle exists. ENCODE, Roadmap Epigenomics and DiseaseMeth contain no MPD3 entry. The deletion lies in a coding exon and the adjoining intronic sequence, with no reported effect on a regulatory element.

### Chromosomal abnormalities

Not applicable. MPD3 is caused by a 160 bp intragenic deletion, far below the resolution of karyotyping or standard chromosomal microarray. No aneuploidy, translocation or inversion is associated with the disease.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> No environmental factor, lifestyle factor or infectious agent is implicated in the causation of distal myopathy 3. The Comparative Toxicogenomics Database holds no chemical-disease association for MONDO:0012410 or OMIM:610099. No occupational exposure, radiation exposure, smoking, alcohol, dietary or exercise association has been reported. No pathogen triggers or modifies the disease.

The only environmental dimension with mechanistic support is cellular stress as a modulator of hnRNPA1 localisation, described in section 2 under gene-environment interactions. That evidence is in vitro cell biology, not patient data.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous 160 bp germline deletion (chr12:54,284,194-54,284,353) removes the whole of HNRNPA1 exon 10 and the native stop codon, which **leads to** loss of the last coding exon from the gene on one allele. *Demonstrated, [PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/).*
2. Loss of exon 10 with intact flanking splice sites **results in** exon 9 splicing directly to exon 11. *Inferred computationally from the ClinVar coordinates mapped onto ENST00000340913; the assumption of clean exon skipping has not been verified by direct transcript sequencing.*
3. Exons 1-9 supply 1,063 nt, which is not a multiple of three, so the junction **causes** a frameshift after codon 355, producing p.(Gly356AsnfsTer4): a 358-residue protein that loses GYGGSSSSSSYGSGRRF and gains NKA. *Computed in this work; the predicted shorter transcript is confirmed by patient RNA sequencing ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)).*
4. The new stop codon lies 11 nt downstream of the final exon-exon junction, inside the last exon, which **means** the 50-nucleotide rule is not triggered and the transcript escapes nonsense-mediated decay, so the altered protein is translated. *Computed; matches the observed stable mutant transcript.*
5. The lost 17 residues include the Gly-Arg-Arg-Phe terminus and the distal part of the M9/PY-NLS motif, which **leads to** reduced Transportin-1 / Karyopherin-β2 affinity for the mutant protein. *Inferred. The motif is invariant from zebrafish to human and all three myopathy allele classes destroy it, but Transportin-1 binding has not been measured for any of them.*
6. Reduced nuclear-import-receptor affinity **results in** failure of hnRNPA1 to be re-imported after each shuttling cycle, so the mutant protein accumulates in the myofibre cytoplasm. *Inferred from the import function, which is an experimentally supported GO annotation (GO:0051170 import into nucleus, IDA).*
   - Branch 6a: stress exposure (p38 and Mnk1/2 signalling) drives both wild-type and mutant hnRNPA1 into the cytoplasm and into stress granules, which **accelerates** cytoplasmic loading ([PMID: 10769024](https://pubmed.ncbi.nlm.nih.gov/10769024/), [PMID: 16847328](https://pubmed.ncbi.nlm.nih.gov/16847328/)). *Demonstrated in cell lines, inferred for muscle.*
   - Branch 6b: the retained proximal prion-like domain allows the cytoplasmic mutant to cross-seed the wild-type product, which **recruits** normal hnRNPA1 into the same deposits ([PMID: 23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/)). *Demonstrated in vitro for other prion-like-domain alleles, inferred for this one.*
7. Cytoplasmic hnRNPA1 **is captured into** cytoplasmic stress granules (GO:0010494) and persistent ribonucleoprotein granules in post-mitotic myofibres. *Inferred for MPD3; demonstrated for D262V and other prion-like-domain alleles ([PMID: 23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/), [PMID: 25002999](https://pubmed.ncbi.nlm.nih.gov/25002999/)).*
8. Persistent granules **mature into** insoluble inclusions that recruit the autophagy receptor p62/SQSTM1 and TDP-43, which **produces** the small p62 and larger TDP-43 inclusions observed on immunofluorescence of patient muscle. *Demonstrated in MPD3 muscle ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)).*
9. Inclusion accumulation over decades, with a concurrent reduction in available nuclear hnRNPA1, **causes** failure of autophagic clearance and the rimmed vacuolar pathology with dystrophic change seen at advanced stage. *Demonstrated as pathology; the autophagy-failure step is inferred from the p62 signal.*
   - Branch 9a: depletion of hnRNPA1 from the nucleus **impairs** regulation of alternative mRNA splicing (GO:0000381), a splicing contribution that is experimentally supported for hnRNPA1 generally and inferred for MPD3 muscle. *Inferred.*
10. Loss of contractile myofibres in the muscles with the heaviest burden **produces** progressive weakness and wasting, beginning in intrinsic, thenar and hypothenar hand muscles in the fourth to fifth decade and spreading to the lower legs and then proximally. *Demonstrated clinically ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)).*

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  del [label="160 bp deletion\nexon 10 + stop codon"];
  skip [label="Exon 9 splices\nto exon 11"];
  fs [label="Frameshift\np.Gly356AsnfsTer4"];
  nmd [label="Stop 11 nt inside\nlast exon: NMD escape"];
  prot [label="358 aa protein made\nGRRF terminus lost"];
  trn [label="Reduced Transportin-1\naffinity"];
  imp [label="Failed nuclear\nre-import"];
  cyto [label="Cytoplasmic hnRNPA1\naccumulation"];
  stress [label="p38 / Mnk1-2\nstress signalling"];
  seed [label="Cross-seeding of\nwild-type hnRNPA1"];
  sg [label="Stress granule\ncapture"];
  incl [label="p62 and TDP-43\ninclusions"];
  nucdep [label="Nuclear hnRNPA1\ndepletion"];
  splice [label="Altered alternative\nsplicing"];
  vac [label="Rimmed vacuoles,\ndystrophic change"];
  loss [label="Myofibre loss"];
  hand [label="Hand weakness\n4th-5th decade"];
  spread [label="Lower leg,\nthen proximal"];

  del -> skip -> fs -> nmd -> prot;
  prot -> trn [style=dashed];
  trn -> imp [style=dashed];
  imp -> cyto;
  stress -> cyto [style=dashed];
  prot -> seed [style=dashed];
  seed -> sg;
  cyto -> sg -> incl;
  cyto -> nucdep -> splice [style=dashed];
  incl -> vac;
  splice -> vac [style=dashed];
  vac -> loss -> hand -> spread;
}
```

{{figure:plot_4.png|caption=Composite figure: HNRNPA1 exon and protein architecture with the MPD3 deletion marked, and the ordered causal chain running from the 160 bp deletion to distal weakness.}}

### Molecular pathways

The disease operates on RNA-binding-protein homeostasis rather than on a classical signalling cascade. No Wnt, MAPK, mTOR or PI3K-AKT pathway is causally implicated. The MKK3/6-p38 stress pathway modulates hnRNPA1 localisation and is therefore a potential accelerator rather than a cause ([PMID: 10769024](https://pubmed.ncbi.nlm.nih.gov/10769024/)). The Reactome pathways touching hnRNPA1 function are mRNA splicing, processing of capped intron-containing pre-mRNA, and transport of mature mRNA out of the nucleus.

### Cellular processes

Experimental GO annotations retrieved from QuickGO for UniProtKB:P09651 restricted to experimental evidence codes (ECO:0000269, ECO:0000314, ECO:0000315, ECO:0000353 and descendants) returned 25 distinct terms.

| GO term | Label | Evidence | Relevance to MPD3 |
|---|---|---|---|
| GO:0051170 | Import into nucleus | IDA | The function the frameshift attacks directly |
| GO:0051168 | Nuclear export | IDA | Shuttling partner function, retained |
| GO:0010494 | Cytoplasmic stress granule | | Site of cytoplasmic accumulation |
| GO:0034063 | Stress granule assembly | | Mechanism of inclusion seeding |
| GO:1903936 | Cellular response to sodium arsenite | IDA | Experimental route into granules |
| GO:0042149 | Cellular response to glucose starvation | IMP | Second stress route |
| GO:0000381 | Regulation of alternative mRNA splicing via spliceosome | IMP | Nuclear function lost by depletion |
| GO:0043484 | Regulation of RNA splicing | IDA | |
| GO:0003723 | RNA binding | HDA | Retained, RRMs intact |
| GO:0036002 | Pre-mRNA binding | IDA | Retained |
| GO:0003697 | Single-stranded DNA binding | IDA | |
| GO:0035198 | miRNA binding | IDA | |
| GO:0098505 | G-rich strand telomeric DNA binding | IDA | |
| GO:0061752 | Telomeric repeat-containing RNA binding | IDA | |
| GO:0032212 / GO:0032211 | Positive / negative regulation of telomere maintenance via telomerase | | Not implicated in the muscle phenotype |
| GO:0005634 | Nucleus | EXP | Compartment depleted |
| GO:0005654 | Nucleoplasm | IDA | |
| GO:0005737 | Cytoplasm | EXP | Compartment loaded |
| GO:0005681 | Spliceosomal complex | IDA | |
| GO:0071013 | Catalytic step 2 spliceosome | IDA | |
| GO:1990904 | Ribonucleoprotein complex | IDA | |
| GO:0070062 | Extracellular exosome | HDA | |
| GO:0019904 | Protein domain specific binding | IPI | |

<i class="fa-solid fa-lightbulb"></i> The protein retains RNA binding through intact RRMs but cannot return to the nucleus. A protein that still binds RNA and is stuck in the cytoplasm is the substrate for stress-granule capture and inclusion formation.

### Protein dysfunction

Full-length hnRNPA1 forms amyloid fibrils whose core is a 45-residue segment of the prion-like low-complexity domain, with the remaining 275 residues forming a fuzzy coat around that core, resolved by cryo-electron microscopy ([PMID: 37481159](https://pubmed.ncbi.nlm.nih.gov/37481159/)). Prion-like-domain missense mutations at the conserved gatekeeper aspartate generate potent steric zippers that accelerate self-templating fibril formation ([PMID: 25002999](https://pubmed.ncbi.nlm.nih.gov/25002999/)).

> "Indeed, the pathogenic mutations strengthen a 'steric zipper' motif in the PrLD, which accelerates the formation of self-seeding fibrils that cross-seed polymerization of wild-type hnRNP." ([PMID: 23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/))

<i class="fa-solid fa-circle-xmark"></i> That model does not transfer to the MPD3 allele. The deletion removes three aromatic stickers and five glycines and adds none, so the intrinsic phase-separation propensity of the mutant chain should fall. Transport failure is the better explanation for this allele, with cross-seeding available as a secondary amplifier through the retained proximal prion-like domain.

### Metabolic changes

<i class="fa-solid fa-circle-question"></i> No metabolomic or lipidomic study of MPD3 muscle exists. No enzyme deficiency, no energy-metabolism defect and no specific metabolite abnormality has been reported. HMDB, MetaboLights and Metabolomics Workbench contain no MPD3 dataset.

### Immune system involvement

<i class="fa-solid fa-circle-xmark"></i> MPD3 is a non-inflammatory myopathy. No autoimmunity, immunodeficiency or chronic inflammation has been reported. This distinguishes it from sporadic inclusion body myositis, which shares the rimmed vacuolar and TDP-43 pathology but includes mononuclear cell invasion of muscle fibres ([PMID: 26785370](https://pubmed.ncbi.nlm.nih.gov/26785370/)).

### Tissue damage mechanisms

Myofibre injury proceeds by protein aggregation and failure of clearance, with oxidative stress, ischaemia and necrosis absent as primary events. Rimmed vacuoles are the histological marker of the autophagic-lysosomal arm of this process, and p62/SQSTM1 accumulation marks cargo that has engaged the autophagy receptor but has not been degraded.

> "Dystrophic changes with rimmed vacuoles and cytoplasmic inclusions were observed in muscle biopsies at advanced stage." ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/))

> "Immunofluorescence studies on muscle biopsies revealed small p62 and larger TDP-43 inclusions." ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/))

### Biochemical abnormalities

No enzyme deficiency, receptor dysfunction or ion channel defect. The biochemical defect is a protein-transport and protein-solubility defect in a nucleocytoplasmic shuttling RNA-binding protein.

### Epigenetic changes

<i class="fa-solid fa-circle-question"></i> None reported for MPD3.

### Molecular profiling

**Transcriptomics.** RNA sequencing of patient material in the index study showed a shorter mutant transcript alongside the wild-type one ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)). No genome-wide expression or splicing profile of MPD3 muscle has been published. No GEO or ArrayExpress series exists for MPD3.

<i class="fa-solid fa-triangle-exclamation"></i> A GTEx query for HNRNPA1 tissue expression failed on two attempts (first a column-key error, then zero records returned for gencodeId ENSG00000135486.14 on gtex_v8). No tissue expression panel is reported here, in place of quoting numbers that were not retrieved.

**Proteomics.** No MPD3 proteomics dataset exists in PRIDE or ProteomeXchange. Relevant proteomic-adjacent evidence comes from immunohistochemistry in sporadic inclusion body myositis, where hnRNPA1 is depleted from 15 % of myonuclei and hnRNPA2B1 from 7 %, against 1 % and 0 % in non-sIBM muscle, with sarcoplasmic aggregates distinct from TDP-43 aggregates and with gene expression unaltered ([PMID: 24857366](https://pubmed.ncbi.nlm.nih.gov/24857366/)). This establishes that nuclear depletion plus sarcoplasmic aggregation of hnRNPA1 happens at the protein level without a transcript change, which is the pattern the MPD3 mechanism predicts.

**Metabolomics and lipidomics.** <i class="fa-solid fa-circle-question"></i> No data.

**Genomic structural features.** The causal lesion is itself a structural feature: a 160 bp intragenic deletion spanning the last coding exon and the native stop codon, detectable only by structural-variant-aware analysis.

### Advanced technologies

<i class="fa-solid fa-circle-question"></i> No single-cell, spatial transcriptomic, multi-omics or CRISPR/RNAi screen has been applied to MPD3. DepMap contains HNRNPA1 dependency data for cancer cell lines, which does not bear on the muscle phenotype.

### Cell types where the mechanism operates

Primary cell type: skeletal muscle myofibre (CL:0000188 cell of skeletal muscle, CL:0008002 skeletal muscle myotube). Fast and slow fibre type specificity has not been determined for MPD3.

---

## 7. Anatomical structures affected

### Organ level

| Structure | UBERON | Involvement |
|---|---|---|
| Skeletal muscle organ | UBERON:0014892 | Primary, directly affected |
| Musculature of hand | UBERON:0005451 | Earliest and most severely affected |
| Musculature of lower leg | UBERON:0004264 | Second site, anterior and posterior compartments |
| Musculature of forearm | UBERON:0001504 | Later involvement |
| Gluteus medius | UBERON:0001370 | Fatty degeneration on imaging |
| Triceps brachii | UBERON:0001505 | Later involvement |
| Infraspinatus | UBERON:0004468 | Later involvement |

Body system involved: musculoskeletal system only. No cardiovascular, respiratory, digestive, endocrine or central nervous system involvement has been reported in MPD3. Secondary organ involvement: none documented. Specifically, no cardiomyopathy, no respiratory insufficiency, no Paget disease of bone and no cognitive involvement.

### Specific muscles in order of involvement

Intrinsic hand muscles, thenar eminence and hypothenar eminence first, with progressive fatty degeneration. Then anterior and posterior lower-leg compartments and gluteus medius. Then forearm, triceps and infraspinatus, and proximal lower limb. Asymmetry between sides is common.

### Tissue and cell level

| Level | Term | Identifier |
|---|---|---|
| Tissue | Skeletal muscle tissue | UBERON:0001134 |
| Cell | Skeletal muscle fibre | CL:0000188 |
| Cell | Skeletal muscle myotube | CL:0008002 |
| Cell | Skeletal muscle satellite cell | CL:0000594 (involvement untested) |

Connective tissue change (endomysial fibrosis) accompanies the dystrophic process at advanced stage as a secondary feature. Nervous tissue is not primarily affected in MPD3, which separates it from HNRNPA1 motor neuron disease.

### Subcellular level

| Compartment | GO CC | Role |
|---|---|---|
| Nucleus | GO:0005634 | hnRNPA1 is depleted from this compartment |
| Nucleoplasm | GO:0005654 | Normal site of splicing function |
| Cytoplasm | GO:0005737 | Site of pathological accumulation |
| Cytoplasmic stress granule | GO:0010494 | Site of capture and inclusion seeding |
| Spliceosomal complex | GO:0005681 | Function impaired by nuclear depletion |
| Ribonucleoprotein complex | GO:1990904 | |
| Lysosome / autolysosome | GO:0005764 | Implied by rimmed vacuoles and p62 signal |
| Nuclear pore | GO:0005643 | The barrier the mutant protein fails to re-cross |

### Lateralization

Bilateral with common asymmetry between sides, documented by Orphanet for ORPHA:399086. HP:0012722 (asymmetric involvement) is appropriate as a modifier.

---

## 8. Temporal development

### Onset

Adult onset in the fourth to fifth decade. Onset pattern is insidious and chronic: the first symptom is loss of hand dexterity and clumsiness, noticed gradually rather than at a discrete moment. HPO: HP:0003581 adult onset / HP:0003596 middle age onset.

<i class="fa-solid fa-clock"></i> Decades of preclinical latency precede onset. A germline variant present from conception produces no detectable weakness for 35 to 50 years. This fits an aggregation mechanism with a kinetic threshold: the mutant protein must accumulate in post-mitotic myofibres long enough for inclusion formation to pass a damage threshold, which is why biopsy findings are described at advanced stage rather than at onset.

### Progression

| Stage | Features | Approximate timing |
|---|---|---|
| Preclinical | Normal examination, germline variant present | Birth to 4th decade |
| Early | Thenar and hypothenar wasting, hand contractures, clumsiness, mildly elevated or normal CK | 4th-5th decade |
| Intermediate | Lower leg anterior and posterior involvement, steppage gait, foot drop | Following decade |
| Advanced | Proximal spread (forearm, triceps, infraspinatus, proximal lower limb), dystrophic biopsy with rimmed vacuoles and inclusions | Later |

Progression rate is slow. The course is steadily progressive, with no episodic or relapsing-remitting pattern. Duration is chronic and lifelong. No spontaneous remission and no treatment-induced remission has been reported, since no disease-modifying treatment exists.

### Critical periods

<i class="fa-solid fa-lightbulb"></i> The long preclinical latency defines a wide intervention window. Any therapy aimed at preventing cytoplasmic accumulation would have decades in which to act before clinical onset, in individuals identifiable by cascade genetic testing. No such therapy exists, and no biomarker is available to measure preclinical accumulation, so the window is theoretical at present.

---

## 9. Inheritance and population

### Epidemiology

<i class="fa-solid fa-triangle-exclamation"></i> No prevalence or incidence figure is available. The Orphanet epidemiology sub-endpoint for ORPHA:399086 returned HTTP 404, so no prevalence class could be retrieved. The published patient set remains the single large Finnish pedigree plus a small number of unrelated HNRNPA1 myopathy families, placing reported prevalence below 1 per 1,000,000. For context, a Valencian cohort study found a minimum prevalence of distal myopathies of all causes of 3.9 per 100,000, with HNRNPA1 not among the eight genes accounting for 85 % of molecular diagnoses ([PMID: 39775307](https://pubmed.ncbi.nlm.nih.gov/39775307/)).

### Inheritance pattern

Autosomal dominant (HP:0000006). The 2004 linkage study established dominant segregation in the index family before the gene was known ([PMID: 15036327](https://pubmed.ncbi.nlm.nih.gov/15036327/)).

### Penetrance

Age-dependent and apparently complete in the index family by the fifth to sixth decade. The 20/20 frequency annotation for hand contractures indicates that all 20 described family members with the genotype showed that feature. Formal penetrance estimation is not possible from one pedigree.

### Expressivity

Variable in the severity and the rate of spread, with asymmetry between sides commonly reported. HPO: HP:0003828 variable expressivity.

### Genetic anticipation

<i class="fa-solid fa-circle-xmark"></i> Not applicable and not reported. MPD3 is not a repeat expansion disorder.

### Germline mosaicism

<i class="fa-solid fa-circle-question"></i> Not reported for HNRNPA1. No recurrence through an unaffected parent has been documented.

### Founder effects

The MPD3 deletion was found in a single Finnish family and has not been reported elsewhere, so a founder haplotype in Finland is plausible but unproven. Finland has a well-characterised disease heritage, and other Finnish distal myopathies (titin-related tibial muscular dystrophy, GNE myopathy) do show founder alleles. Whether the MPD3 deletion recurs in other Finnish families remains untested.

### Consanguinity

<i class="fa-solid fa-circle-xmark"></i> Not relevant. The disease is dominant and heterozygous.

### Carrier frequency

The MPD3 deletion is absent from gnomAD, ExAC and TOPMed. Population carrier frequency is effectively zero outside affected families. Carrier screening is not applicable for a dominant adult-onset disease.

### Population demographics

Reported in Finland in the defining pedigree. HNRNPA1 variants causing distal myopathy have since been reported in a Colombian series ([PMID: 39207128](https://pubmed.ncbi.nlm.nih.gov/39207128/)) and in two Korean families with hnRNPA1-associated distal myopathy ([PMID: 42421412](https://pubmed.ncbi.nlm.nih.gov/42421412/)), establishing that HNRNPA1 distal myopathy occurs outside Finland even though the specific exon-10 deletion has been seen only there. Sex ratio is approximately 1:1 with no reported bias. Age distribution of affected individuals: fourth decade and older.

---

## 10. Diagnostics

### Laboratory tests

Serum creatine kinase is normal or mildly elevated (HP:0008180). This is a discriminating observation: markedly elevated CK points away from MPD3 and towards dysferlinopathy or other limb-girdle muscular dystrophies. LOINC: 2157-6 creatine kinase, serum or plasma. No specific enzyme assay, urine test or circulating biomarker exists for MPD3.

### Biomarkers

<i class="fa-solid fa-circle-xmark"></i> No validated biomarker. No entry in the FDA Biomarker list. hnRNPA1 cytoplasmic mislocalisation on muscle biopsy is a tissue marker and not a circulating one, and it is not specific, since it also occurs in sporadic inclusion body myositis ([PMID: 24857366](https://pubmed.ncbi.nlm.nih.gov/24857366/)) and in limb-girdle muscular dystrophy 1D muscle ([PMID: 26362252](https://pubmed.ncbi.nlm.nih.gov/26362252/)).

### Imaging

Muscle MRI or CT showing the specific pattern of fatty degeneration is the most informative non-genetic test. Orphanet documents involvement of the intrinsic hand muscles, gluteus medius, and both anterior and posterior lower-leg compartments, with later spread to forearm, triceps, infraspinatus and proximal lower limb. The combination of early intrinsic hand muscle fatty degeneration with gluteus medius involvement is unusual and should prompt HNRNPA1 testing.

### Electrophysiology

Electromyography shows a myopathic pattern (HP:0003458): short-duration, low-amplitude motor unit potentials with early recruitment. Nerve conduction studies are normal, which excludes distal hereditary motor neuropathy and Charcot-Marie-Tooth disease as causes of the hand wasting.

### Biopsy and pathology

Muscle biopsy at advanced stage shows dystrophic change with increased fibre size variation, rimmed vacuoles (HP:0003805) and cytoplasmic inclusions. Immunofluorescence shows small p62/SQSTM1-positive inclusions and larger TDP-43-positive inclusions ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)). Immunohistochemistry for hnRNPA1 is informative in research settings. A biopsy early in the course may show only non-specific myopathic change, since the vacuolar pathology is a late feature.

### Genetic testing

**Recommended approach.** <i class="fa-solid fa-dna"></i> Structural-variant-aware genome sequencing. The MPD3 lesion is a 160 bp intragenic deletion that standard exome SNV and small-indel calling pipelines miss. The index family's 17-year diagnostic gap, from the 2004 linkage study to the 2021 gene identification, is the demonstration.

| Modality | Utility for MPD3 |
|---|---|
| Genome sequencing with SV calling | <i class="fa-solid fa-circle-check"></i> The method that solved the index family. First-line for unsolved distal myopathy |
| Exome sequencing | <i class="fa-solid fa-scale-balanced"></i> Detects HNRNPA1 missense and stop-loss alleles. Misses the 160 bp deletion unless coverage-based CNV calling is applied |
| Multi-gene panel | <i class="fa-solid fa-scale-balanced"></i> NCBI GTR lists 62 test records containing HNRNPA1, all multi-gene panels: Distal Weakness, Neuromuscular, Muscular Dystrophy, Motor Neuron Disease, FTD and ALS panels. Same SV blind spot as exome unless the panel includes CNV analysis |
| Single-gene HNRNPA1 testing | <i class="fa-solid fa-circle-xmark"></i> No single-gene HNRNPA1 diagnostic test exists in GTR |
| Chromosomal microarray | <i class="fa-solid fa-circle-xmark"></i> 160 bp is far below array resolution |
| Karyotyping | <i class="fa-solid fa-circle-xmark"></i> Not applicable |
| FISH | <i class="fa-solid fa-circle-xmark"></i> Not applicable |
| Mitochondrial DNA testing | <i class="fa-solid fa-circle-xmark"></i> Not applicable |
| Repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> Not applicable for HNRNPA1. Relevant to the differential: LRP12, RILPL1 and ABCD3 repeat expansions cause oculopharyngodistal myopathy ([PMID: 39017652](https://pubmed.ncbi.nlm.nih.gov/39017652/), [PMID: 41125376](https://pubmed.ncbi.nlm.nih.gov/41125376/)) |

**Long-read sequencing.** Nanopore long-read sequencing resolved a 639 bp insertion missed by other methods in GNE myopathy ([PMID: 39332896](https://pubmed.ncbi.nlm.nih.gov/39332896/)). The same argument applies to HNRNPA1: a technology that resolves small structural variants directly is appropriate when a distal myopathy remains unsolved after exome analysis.

### Omics-based diagnostics

RNA sequencing of patient muscle or blood has direct diagnostic value here, since it detects the shorter mutant transcript and confirms the splicing consequence of a structural variant. This was done in the index study. No proteomic, metabolomic, epigenomic or liquid biopsy diagnostic exists for MPD3.

### Clinical criteria

No formal society diagnostic criteria exist for MPD3 specifically. A practical diagnostic combination is: autosomal dominant family history, adult-onset weakness beginning in intrinsic hand muscles, myopathic EMG with normal nerve conduction, normal or mildly elevated CK, rimmed vacuoles on biopsy if performed, and a pathogenic HNRNPA1 variant in the C-terminal prion-like domain.

### Differential diagnosis

| Condition | Gene | Distinguishing features |
|---|---|---|
| GNE myopathy | GNE | Autosomal recessive, tibial onset with quadriceps sparing, earlier onset. Prevalence estimates 11.0-95.4 per million from gnomAD allele frequencies ([PMID: 40225917](https://pubmed.ncbi.nlm.nih.gov/40225917/)) |
| Sporadic inclusion body myositis | None (sporadic) | Age over 50, quadriceps and finger flexor weakness, mononuclear cell invasion of fibres ([PMID: 26785370](https://pubmed.ncbi.nlm.nih.gov/26785370/)) |
| VCP multisystem proteinopathy | VCP | Limb-girdle weakness pattern, Paget disease of bone, frontotemporal dementia, cardiac diastolic dysfunction, loss of ambulation and death recorded only in VCP-MSP ([PMID: 36861178](https://pubmed.ncbi.nlm.nih.gov/36861178/)) |
| MATR3 distal myopathy (VCPDM) | MATR3 | Vocal cord and pharyngeal weakness, rhinolalia ([PMID: 34659085](https://pubmed.ncbi.nlm.nih.gov/34659085/)) |
| Dysferlinopathy | DYSF | Autosomal recessive, markedly elevated CK, Miyoshi calf onset or limb-girdle, loss of ambulation by the fourth decade ([PMID: 37716854](https://pubmed.ncbi.nlm.nih.gov/37716854/)) |
| Limb-girdle muscular dystrophy 1D | DNAJB6 | Rimmed vacuoles with DNAJB6 and Z-disc protein inclusions; hnRNPA1 and hnRNPA2B1 also aggregate ([PMID: 26362252](https://pubmed.ncbi.nlm.nih.gov/26362252/)) |
| Oculopharyngodistal myopathy | LRP12, RILPL1, ABCD3 (repeat expansions) | Ptosis, ophthalmoplegia, facial weakness ([PMID: 39017652](https://pubmed.ncbi.nlm.nih.gov/39017652/)) |
| BAG3 neuromuscular disease | BAG3 | Childhood onset, restrictive cardiomyopathy, respiratory insufficiency, premature death ([PMID: 40493734](https://pubmed.ncbi.nlm.nih.gov/40493734/)) |
| Distal hereditary motor neuropathy | HSPB1, HSPB8, others | Neurogenic EMG, abnormal nerve conduction |
| HNRNPA1 juvenile stop-loss myopathy | HNRNPA1 | Same gene, adolescent onset, facial weakness, winged scapula, cardiomyopathy in one case ([PMID: 39072769](https://pubmed.ncbi.nlm.nih.gov/39072769/)) |

### Screening

<i class="fa-solid fa-circle-xmark"></i> No newborn screening and no population carrier screening is applicable. Cascade testing of at-risk adult relatives of an affected individual is the only appropriate screening approach, and it is predictive testing for an adult-onset untreatable disease, so it requires genetic counselling and informed consent.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-solid fa-circle-check"></i> Life expectancy is preserved. No MPD3-attributable death has been reported in the index pedigree. No respiratory failure and no cardiomyopathy has been documented, which are the usual causes of early death in myopathies. No survival rate, mortality rate or disease-specific mortality figure exists, and none is expected to differ from the background population on current evidence.

For contrast, in the wider multisystem proteinopathy space, loss of ambulation and death were recorded only in VCP-MSP patients and not in the other genotypes ([PMID: 36861178](https://pubmed.ncbi.nlm.nih.gov/36861178/)). BAG3 p.(Pro209Leu) disease shows the opposite extreme: 8 of 16 patients died at a mean age of 22.5 years ([PMID: 40493734](https://pubmed.ncbi.nlm.nih.gov/40493734/)). MPD3 sits at the benign end of this spectrum for survival.

### Morbidity and function

Disability is functional and progressive. Loss of hand dexterity in the fourth to fifth decade affects occupation and self-care. Foot drop brings falls risk and the need for ankle-foot orthoses. Proximal spread affects mobility. No loss of ambulation has been reported in MPD3. ICF domains affected: d440 fine hand use, d445 hand and arm use, d450 walking, d465 moving around using equipment.

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for MPD3, so all quality-of-life statements are inferred from the weakness distribution.

### Complications

No respiratory insufficiency, no cardiac involvement, no dysphagia and no cognitive impairment has been reported in MPD3. Falls secondary to foot drop are the expected complication. Surveillance for respiratory and cardiac involvement is still appropriate by analogy with other rimmed-vacuolar distal myopathies, where cardiac involvement occurred in 29 % of myofibrillar myopathy and 16 % of distal myopathy patients in an Italian cohort, concentrated in DES and MYH7 ([PMID: 39102614](https://pubmed.ncbi.nlm.nih.gov/39102614/)).

### Recovery potential

<i class="fa-solid fa-circle-xmark"></i> None. Myofibre loss is irreversible and no disease-modifying treatment exists. Rehabilitation maintains function without reversing weakness.

### Prognostic factors and biomarkers

<i class="fa-solid fa-circle-question"></i> No validated prognostic factor and no prognostic biomarker for MPD3. Age at onset, rate of spread to the lower limbs, and degree of asymmetry are the candidate clinical factors, untested in any cohort because no cohort exists.

---

## 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> **No disease-modifying therapy exists.** A ClinicalTrials.gov API v2 query covering HNRNPA1, distal myopathy 3 and multisystem proteinopathy returned **0 interventional studies** for HNRNPA1-related myopathy. Only 4 relevant observational records exist, all for the wider multisystem proteinopathy and VCP space.

| NCT | Status | Focus |
|---|---|---|
| NCT01353430 | Recruiting | Characterization of Inclusion Body Myopathy Associated With Paget's Disease (IBMPFD) |
| NCT01793168 | Recruiting | Rare Disease Patient Registry and Natural History Study |
| NCT04823143 | Completed | Natural History Study of Patients With VCP-related Disease |
| NCT03492060 | Recruiting | Longitudinal Study of Neurogenetic Disorders |

### Pharmacotherapy

No pharmacological treatment is indicated or approved. No pharmacogenomic consideration applies. PharmGKB holds no HNRNPA1 clinical annotation relevant to myopathy.

### Supportive and rehabilitative care

| Intervention | NCIT term | Rationale |
|---|---|---|
| Supportive care | NCIT:C15630 | The standard of care |
| Physical therapy | NCIT:C15682 | Maintain range of motion, counter hand contractures |
| Occupational therapy | NCIT:C15317 | Adaptive aids for loss of pinch grip and fine manipulation |
| Orthotic device (ankle-foot orthosis) | NCIT:C50085 | Foot drop and steppage gait |
| Genetic counseling | NCIT:C15329 | 50 % transmission risk, predictive testing of relatives |
| Rehabilitation therapy | NCIT:C15316 | Maintain function across the progressive course |
| Pulmonary function test (surveillance) | NCIT:C38081 | Precautionary, by analogy with other rimmed-vacuolar myopathies |
| Echocardiography (surveillance) | NCIT:C16501 | Precautionary; no cardiac involvement reported in MPD3 |

### Surgical interventions

<i class="fa-solid fa-circle-question"></i> No MPD3-specific surgical intervention. Hand contracture release and tendon transfer are used in other distal myopathies on an individual basis; no outcome data exist for MPD3.

### Advanced therapeutics

No gene therapy, cell therapy, RNA-based therapy, targeted therapy or immunotherapy exists or is in trial for MPD3.

<i class="fa-solid fa-lightbulb"></i> **The therapeutic lead with the most direct mechanistic support is nuclear-import-receptor augmentation.** Nuclear-import receptors act in the cytoplasm as chaperones and disaggregases for PY-NLS-bearing clients, and they inhibit and reverse aberrant phase transitions of prion-like-domain RNA-binding proteins including hnRNPA1 ([PMID: 34464655](https://pubmed.ncbi.nlm.nih.gov/34464655/)). Fare and colleagues defined a minimal Karyopherin-β2 construct comprising HEAT repeats 8 to 20 that reproduces all the salient features of full-length Kapβ2 activity and is small enough for adeno-associated virus packaging ([PMID: 36529289](https://pubmed.ncbi.nlm.nih.gov/36529289/)).

> "Thus, we define a minimal Kapβ2 construct for delivery in adeno-associated viruses as a potential therapeutic for amyotrophic lateral sclerosis/frontotemporal dementia, multisystem proteinopathy, and related disorders." ([PMID: 36529289](https://pubmed.ncbi.nlm.nih.gov/36529289/))

<i class="fa-solid fa-triangle-exclamation"></i> A caveat specific to MPD3: Kapβ2 engages its clients through the PY-NLS, and this allele damages the PY-NLS. Whether Kapβ2 augmentation helps a protein that has lost part of its own recognition signal is an open question that the proposed binding experiment in the follow-up section would answer directly.

A second consideration argues for caution with any dosage-raising strategy. Targeted expression of wild-type hnRNPA1 in rat motor neurons caused severe degeneration ([PMID: 38003404](https://pubmed.ncbi.nlm.nih.gov/38003404/)), so raising total hnRNPA1 is not a safe therapeutic direction.

### Treatment outcomes, adverse events and algorithms

<i class="fa-solid fa-circle-xmark"></i> Not applicable. No treatment exists, so no response rate, adverse event profile, treatment algorithm, combination therapy or genotype-guided approach can be reported.

---

## 13. Prevention

### Primary prevention

<i class="fa-solid fa-circle-xmark"></i> Not possible for a dominant germline Mendelian disease other than by reproductive choice. No risk factor modification applies.

### Secondary prevention

Cascade genetic testing of at-risk adult relatives identifies carriers before symptom onset. The value of doing so is limited while no disease-modifying treatment exists, so this is predictive testing for personal and reproductive planning. Pre-test genetic counselling is required (NCIT:C15329).

### Tertiary prevention

Preventing complications in affected individuals: physiotherapy to limit hand contracture, ankle-foot orthoses to reduce fall risk from foot drop, occupational therapy for adaptive aids, falls-risk assessment, and precautionary respiratory and cardiac surveillance.

### Immunization

<i class="fa-solid fa-circle-xmark"></i> Not applicable. No infectious component.

### Genetic screening and reproductive options

Prenatal diagnosis and preimplantation genetic diagnosis are technically available for a known familial HNRNPA1 variant. For an adult-onset, non-life-shortening, non-cognitive disease, uptake is a matter for counselling rather than recommendation. Population carrier screening is not applicable.

### Risk stratification

Within an affected family, risk is binary and determined entirely by genotype: a carrier of the familial variant is expected to develop the disease by the fifth to sixth decade. No modifier and no environmental stratifier is known.

### Behavioural and public health interventions

<i class="fa-solid fa-circle-xmark"></i> No lifestyle modification, public health intervention, environmental intervention or prophylactic medication is applicable.

---

## 14. Other species and natural disease

### Taxonomy and orthologous genes

| Species | NCBI Taxon | Gene | Protein identity to human hnRNPA1 (A1-A) |
|---|---|---|---|
| *Homo sapiens* | 9606 | HNRNPA1 | 100 % (reference) |
| *Mus musculus* | 10090 | Hnrnpa1 | 100.0 % at all 320 positions |
| *Rattus norvegicus* | 10116 | Hnrnpa1 | Terminal 17 residues 100 % identical |
| *Bos taurus* | 9913 | HNRNPA1 | Terminal 17 residues 100 % identical |
| *Latimeria chalumnae* | 7897 | hnrnpa1 | Terminal 17 residues 58.8 % identical; GRRF retained |
| *Danio rerio* | 7955 | hnrnpa1a | Terminal 17 residues 41.2 % identical; GRRF retained |
| *Drosophila melanogaster* | 7227 | Hrb87F | Functional orthologue |

### Natural disease in other species

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring HNRNPA1-related myopathy is recorded in any non-human species.** OMIA contains no entry for HNRNPA1 in any animal. No companion animal, livestock or wildlife disease corresponds to MPD3. No breed-associated condition exists, so no VBO term applies. Veterinary relevance is nil.

### Comparative biology

<i class="fa-solid fa-circle-check"></i> The protein is extraordinarily conserved. Human and mouse hnRNPA1 are identical at every one of the 320 residues of isoform A1-A. The terminal Gly-Arg-Arg-Phe motif is retained in all five vertebrate orthologues examined, spanning more than 400 million years of divergence from zebrafish to human. That degree of conservation implies strong purifying selection on the C-terminus and supports its functional importance, which is the structure this disease destroys.

<i class="fa-solid fa-triangle-exclamation"></i> One anomaly: the chicken (*Gallus gallus*) orthologue terminal-17 sequence returned as RQLRRREEVLTPAGNKA with 5.9 % identity to human, inconsistent with every other vertebrate including more distant ones. This is treated as a probable annotation artifact and excluded from the terminal-aromatic test.

### Transmission

<i class="fa-solid fa-circle-xmark"></i> Not applicable. MPD3 is a germline Mendelian disease with no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

### Existing models

<i class="fa-solid fa-triangle-exclamation"></i> **No animal or cellular model carries the MPD3 exon-10 deletion.** Every model organism statement about MPD3 is an extrapolation from other HNRNPA1 prion-like-domain alleles.

| Model | Type | What it shows | Relevance to MPD3 |
|---|---|---|---|
| Transgenic animal models of PrLD mutants | Mammalian, transgenic | Disease mutations promote excess incorporation of hnRNPA1 and hnRNPA2 into stress granules and drive cytoplasmic inclusions recapitulating human pathology ([PMID: 23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/)) | Models the inclusion step (chain steps 7-8), not this allele |
| hnRNPA1-overexpressing rat | Rat, motor-neuron-targeted transgene | Wild-type hnRNPA1 overexpression causes severe motor neuron loss and denervation muscle atrophy ([PMID: 38003404](https://pubmed.ncbi.nlm.nih.gov/38003404/)) | Shows dosage toxicity; wrong cell type and wrong lesion for MPD3 |
| rAAV-mycHnrnpa1 mouse | Mouse, AAV transduction | HNRNPA1 overexpression shifts DM1-relevant splicing to fetal isoforms and causes muscle weakness and myopathy within 4-6 weeks ([PMID: 32086392](https://pubmed.ncbi.nlm.nih.gov/32086392/)) | Demonstrates that hnRNPA1 dysregulation alone produces myopathy in vivo |
| DNAJB6 F93L transgenic mouse (LGMD1D) | Mouse, transgenic | hnRNPA1 and hnRNPA2B1 accumulate and co-localise at sarcoplasmic stress granules ([PMID: 26362252](https://pubmed.ncbi.nlm.nih.gov/26362252/)) | Models the sarcoplasmic aggregation endpoint by a different route |
| In vitro fibril assembly | Cell-free biochemistry | PrLD mutations introduce potent steric zippers enhancing self-templating fibril formation ([PMID: 25002999](https://pubmed.ncbi.nlm.nih.gov/25002999/)) | The aggregation model this allele does not fit |
| Cryo-EM fibril structure | In vitro structural biology | 45-residue PrLD fibril core with 275-residue fuzzy coat ([PMID: 37481159](https://pubmed.ncbi.nlm.nih.gov/37481159/)) | Structural reference for any MPD3 aggregation study |
| Yeast and human cell Kapβ2 assays | In vitro, cellular | HEAT repeats 8-20 of Kapβ2 recapitulate chaperone and disaggregase activity ([PMID: 36529289](https://pubmed.ncbi.nlm.nih.gov/36529289/)) | The therapeutic test system |

### Knockout data

<i class="fa-solid fa-circle-xmark"></i> The IMPC has **no Hnrnpa1 knockout phenotype data** (genotype-phenotype query returned 0 rows). The mouse null phenotype of Hnrnpa1 is unknown. This is a genuine gap: it leaves the loss-of-function side of the mechanism untested in vivo, although the human genetics already argue that MPD3 is not haploinsufficiency.

### Allele resources

Alliance of Genome Resources allele counts for the orthologue set: mouse Hnrnpa1 121 alleles, *Drosophila* Hrb87F 86, zebrafish hnrnpa1a 6, human HNRNPA1 95. No curated disease model annotation returned for the MPD3 allele specifically.

<i class="fa-solid fa-triangle-exclamation"></i> Two Alliance endpoints failed during the investigation: /diseases returned a JSONDecodeError and /alleles returned unparseable symbols. Curated model-organism disease annotations for HNRNPA1 could not be retrieved and are reported here as unretrieved, not as absent.

### Phenotype recapitulation and limitations

Existing models reproduce the downstream pathology (cytoplasmic inclusions, stress granule incorporation, muscle weakness) but none reproduces the initiating lesion. None captures the upper-limb-onset distal distribution, the fourth-to-fifth-decade onset, or the rimmed vacuolar pathology of MPD3 specifically. Dosage models (hnRNPA1 overexpression) test a different perturbation from the one the patients carry.

<i class="fa-solid fa-lightbulb"></i> **A mouse knock-in needs no humanisation.** Since mouse and human hnRNPA1 are identical at all 320 residues of isoform A1-A, the equivalent exon-10 deletion can be engineered directly into the mouse locus and will produce exactly the human mutant protein sequence.

### Model databases

MGI (mouse), RGD (rat), ZFIN (zebrafish), FlyBase (*Drosophila*), IMSR, EMMA, MMRRC, Alliance of Genome Resources, IMPC, Cellosaurus (cell lines).

---

## Mechanistic model and interpretation

Three independent lines of evidence converge on a single statement: **MPD3 is a disease of the hnRNPA1 C-terminus, acting through the nuclear-import signal rather than through strengthened aggregation propensity.**

The first line is positional. Every one of 11 reported pathogenic HNRNPA1 variants lies in the C-terminal prion-like domain, and the sharpest clustering (8 of 11, p = 6.7 × 10⁻⁵, RR 4.31) is in the 54-residue window running from the start of the M9/PY-NLS motif to the terminus. The RRMs, which do the RNA binding, carry no pathogenic variant at all. A disease that spares RNA binding and concentrates on the transport signal was already pointing at transport.

The second line is compositional. Deriving p.(Gly356AsnfsTer4) showed that this allele deletes three aromatic residues and five glycines from the prion-like domain and replaces them with a charged three-residue stub. Aromatic stickers drive prion-like-domain phase separation, so a deletion that removes them should lower aggregation propensity. The steric-zipper model that explains D262V ([PMID: 23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/)) therefore does not transfer to this allele, which forces a different primary mechanism.

The third line is evolutionary. All 13 hnRNP A/B proteins and hnRNPA1 orthologues examined end in an aromatic residue against a 10.9 % background (p = 3.2 × 10⁻¹³), and hnRNPA1 has ended in Gly-Arg-Arg-Phe since the fish-mammal split. The three allele classes that cause HNRNPA1 distal myopathy destroy that terminus by three unrelated routes: the MPD3 deletion removes it, \*373Tyr and \*373Ser bury it behind six added residues, and N319I (A1-B) alters the entry point of the M9 motif that carries it into Transportin-1. Three different lesion types producing one phenotype indicates a shared function, and the function all three disturb is nuclear import.

| Evidence line | Observation | Statistic | What it rules in or out |
|---|---|---|---|
| Positional clustering | 8/11 variants in M9-to-terminus | p = 6.7 × 10⁻⁵, RR 4.31 | <i class="fa-solid fa-circle-check"></i> Rules in the transport signal |
| Positional sparing | 0/11 variants in RRM1 or RRM2 | 0 observed in 57 % of the protein | <i class="fa-solid fa-circle-xmark"></i> Rules out loss of RNA binding |
| gnomAD constraint vs allele spectrum | pLI 0.999998, yet no myopathy null allele | o/e LoF 0.158 | <i class="fa-solid fa-circle-xmark"></i> Rules out haploinsufficiency |
| NMD prediction | Stop 11 nt inside last exon | 50-nt rule not met | <i class="fa-solid fa-circle-check"></i> Rules in a translated mutant protein |
| Composition of deleted segment | 3 aromatic stickers lost, 0 gained | 17.6 % to 0 % aromatic | <i class="fa-solid fa-circle-xmark"></i> Rules out strengthened steric zipper for this allele |
| Terminal motif conservation | 13/13 end in aromatic | p = 3.2 × 10⁻¹³ | <i class="fa-solid fa-circle-check"></i> Rules in a conserved C-terminal function |
| Cross-species identity | Human = mouse at 320/320 residues | 100 % | <i class="fa-solid fa-circle-xmark"></i> Rules out a conserved-island interpretation of the deleted segment |

The resulting model: a translated 358-residue protein with a damaged PY-NLS fails Transportin-1-dependent re-import, accumulates in the cytoplasm of post-mitotic myofibres over decades, is captured into stress granules under normal physiological stress cycling, cross-seeds the wild-type product through its retained proximal prion-like domain, matures into p62- and TDP-43-positive inclusions, overwhelms autophagic clearance to produce rimmed vacuoles, and kills myofibres in the muscles with the highest burden, beginning in the hand.

Why the hand and not the tibialis anterior remains unexplained. The disease is muscle-restricted even though hnRNPA1 is ubiquitous, and it is hand-first even though the related D262V allele produces limb-girdle inclusion body myopathy with Paget disease and dementia. Fibre-type composition, muscle-specific stress-granule dynamics and local hnRNPA1 expression level are candidate explanations, none tested.

---

## Supported and refuted hypotheses

| # | Hypothesis | Status | Evidence |
|---|---|---|---|
| H1 | MPD3 is caused by HNRNPA1, not by a locus on chromosome 8 | <i class="fa-solid fa-circle-check"></i> Supported | 160 bp exon-10 deletion segregating with disease in the 12q-linked region ([PMID: 34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/)) |
| H2 | Pathogenic HNRNPA1 variants cluster in the C-terminal prion-like domain | <i class="fa-solid fa-circle-check"></i> Supported | 11/11 in residues 186-321, p = 8.17 × 10⁻⁵, RR 2.35 |
| H3 | The clustering is sharpest in the M9/PY-NLS-to-terminus segment | <i class="fa-solid fa-circle-check"></i> Supported | 8/11 in residues 268-321, p = 6.67 × 10⁻⁵, RR 4.31; 6/11 in 301-321, p = 2.77 × 10⁻⁵ |
| H4 | MPD3 acts by haploinsufficiency | <i class="fa-solid fa-circle-xmark"></i> Refuted | pLI 0.999998 yet no myopathy null allele exists anywhere in the gene; PVS1 should not be applied |
| H5 | The deletion removes exon 10 entirely and frameshifts the C-terminus | <i class="fa-solid fa-circle-check"></i> Supported | ClinVar coordinates mapped onto ENST00000340913: exon 10 (54,284,258-54,284,317) lies wholly inside the deletion; no other exon overlaps |
| H6 | The mutant transcript escapes nonsense-mediated decay | <i class="fa-solid fa-circle-check"></i> Supported | Computed stop at nt 1,156-1,158, 11 nt past the final junction; matches the observed stable shorter transcript |
| H7 | The MPD3 allele works by strengthening the prion-like-domain steric zipper | <i class="fa-solid fa-circle-xmark"></i> Refuted for this allele | Deletion removes 3 aromatic stickers and 5 glycines and adds none; propensity should fall |
| H8 | The deleted 17-mer is an unusually conserved island within the prion-like domain | <i class="fa-solid fa-circle-xmark"></i> Refuted | Human = mouse at 320/320 residues, so all 119 PrLD windows score 100 % identity; the whole protein is invariant in mammals |
| H9 | The hnRNP A/B terminal aromatic residue is a conserved structural feature | <i class="fa-solid fa-circle-check"></i> Supported | 13/13 sequences end in Phe or Tyr against a 10.9 % background, p = 3.2 × 10⁻¹³; GRRF retained from zebrafish to human |
| H10 | Three HNRNPA1 myopathy allele classes converge on one structure | <i class="fa-solid fa-circle-check"></i> Supported | Deletion removes the terminal motif, \*373 stop-loss buries it, N319I alters the M9 entry point |
| H11 | The N319I allele is numbered on isoform A1-A | <i class="fa-solid fa-circle-xmark"></i> Refuted | A1-A residue 319 is Arg; the allele is A1-B numbered and equals A1-A N267 |
| H12 | Impaired Transportin-1 binding is the primary defect | <i class="fa-solid fa-circle-question"></i> Open | Supported by position, composition and conservation; Transportin-1 affinity has never been measured for any of these alleles |

---

## Evidence base

| PMID | Paper | Evidence type | How it bears on the findings |
|---|---|---|---|
| [34722876](https://pubmed.ncbi.nlm.nih.gov/34722876/) | *Dominant Distal Myopathy 3 (MPD3) Caused by a Deletion in the HNRNPA1 Gene* | Human clinical and genomic | The defining paper. Identifies the 160 bp exon-10 deletion, documents the shorter mutant transcript by RNA-seq, the hand-first clinical progression, and the p62 and TDP-43 inclusions with rimmed vacuoles |
| [15036327](https://pubmed.ncbi.nlm.nih.gov/15036327/) | *Linkage to two separate loci in a family with a novel distal myopathy phenotype (MPD3)* | Human genetic linkage | Documents the equal LOD 3.01 at 8p22-q11 and 12q13-q22 that created the 17-year ambiguity resolved in 2021 |
| [35550112](https://pubmed.ncbi.nlm.nih.gov/35550112/) | *A novel missense HNRNPA1 variant in the PY-NLS domain in a patient with late-onset distal myopathy* | Human clinical | States that myopathy variants had been reported only in the prion-like domain and places PY-NLS variants in the same C-terminal region. Source of the N319I allele |
| [39072769](https://pubmed.ncbi.nlm.nih.gov/39072769/) | *Dominant stop-loss HNRNPA1 variants in juvenile-onset myopathy* | Human clinical | Supplies the \*373Tyrext\*6 and \*373Serext\*6 alleles, the third class that destroys the terminal motif, with a juvenile-onset phenotype |
| [34291734](https://pubmed.ncbi.nlm.nih.gov/34291734/) | *Characterization of HNRNPA1 mutations defines diversity in pathogenic mechanisms and clinical presentation* | Human clinical and functional | Supplies \*321Eext\*6, \*321Qext\*6 and G304Nfs\*3, the frameshift whose predicted product is identical to the MPD3 product |
| [23455423](https://pubmed.ncbi.nlm.nih.gov/23455423/) | *Mutations in prion-like domains in hnRNPA2B1 and hnRNPA1 cause multisystem proteinopathy and ALS* | In vitro and model organism | The steric-zipper gain-of-function model. Supports the cross-seeding branch; the composition analysis argues it does not explain this allele's primary defect |
| [25002999](https://pubmed.ncbi.nlm.nih.gov/25002999/) | *Disease mutations in the prion-like domains of hnRNPA1 and hnRNPA2/B1 introduce potent steric zippers that drive excess RNP granule assembly* | In vitro | Extends the steric-zipper mechanism to the gatekeeper aspartate residues |
| [37481159](https://pubmed.ncbi.nlm.nih.gov/37481159/) | *Cryo-EM Structure of the Full-length hnRNPA1 Amyloid Fibril* | In vitro structural | 45-residue PrLD fibril core with a 275-residue fuzzy coat; several disease positions are in the core while the most aggregation-prone segments are not |
| [36529289](https://pubmed.ncbi.nlm.nih.gov/36529289/) | *A minimal construct of nuclear-import receptor Karyopherin-β2 defines the regions critical for chaperone and disaggregation activity* | In vitro and yeast | Defines Kapβ2 HEAT repeats 8-20 as an AAV-packageable therapeutic construct for PY-NLS clients including hnRNPA1 |
| [34464655](https://pubmed.ncbi.nlm.nih.gov/34464655/) | *Nuclear-Import Receptors Counter Deleterious Phase Transitions in Neurodegenerative Disease* | Review | Establishes the chaperone and disaggregase role of nuclear-import receptors for hnRNPA1 beyond transport |
| [38003404](https://pubmed.ncbi.nlm.nih.gov/38003404/) | *Increase in hnRNPA1 Expression Suffices to Kill Motor Neurons in Transgenic Rats* | Model organism | Wild-type hnRNPA1 overexpression alone causes motor neuron loss and denervation atrophy, arguing against dosage-raising therapy |
| [32086392](https://pubmed.ncbi.nlm.nih.gov/32086392/) | *HNRNPA1-induced spliceopathy in a transgenic mouse model of myotonic dystrophy* | Model organism | HNRNPA1 overexpression causes muscle weakness and myopathy within 4-6 weeks and shifts splicing to fetal isoforms |
| [24857366](https://pubmed.ncbi.nlm.nih.gov/24857366/) | *Abnormal distribution of heterogeneous nuclear ribonucleoproteins in sporadic inclusion body myositis* | Human pathology | hnRNPA1 depleted from 15 % of myonuclei with sarcoplasmic aggregates and unchanged transcript levels, the pattern the MPD3 mechanism predicts |
| [26362252](https://pubmed.ncbi.nlm.nih.gov/26362252/) | *Myofibrillar disruption and RNA-binding protein aggregation in a mouse model of limb-girdle muscular dystrophy 1D* | Model organism and human | hnRNPA1 and hnRNPA2B1 accumulate at sarcoplasmic stress granules in both the mouse model and LGMD1D patients |
| [10769024](https://pubmed.ncbi.nlm.nih.gov/10769024/) | *The MKK(3/6)-p38-signaling cascade alters the subcellular distribution of hnRNP A1* | In vitro | Osmotic shock and UVC cause cytoplasmic hnRNPA1 accumulation through p38; the stress-modifier branch |
| [15738418](https://pubmed.ncbi.nlm.nih.gov/15738418/) | *Regulation of heterogenous nuclear ribonucleoprotein A1 transport by phosphorylation in cells stressed by osmotic shock* | In vitro | F-peptide phosphorylation adjacent to the M9 motif modulates the hnRNPA1 interaction with Transportin-1, direct support that the region the MPD3 deletion damages controls import |
| [16847328](https://pubmed.ncbi.nlm.nih.gov/16847328/) | *hnRNP A1 relocalization to the stress granules reflects a role in the stress response* | In vitro | Cytoplasmic hnRNPA1 collects in stress granules via Mnk1/2, the capture step of the causal chain |
| [36861178](https://pubmed.ncbi.nlm.nih.gov/36861178/) | *Multisystem proteinopathies (MSPs) and MSP-like disorders* | Human clinical cohort | 31 patients across VCP, SQSTM1+TIA1, TIA1, MATR3, HNRNPA1, HSPB8 and TFG; rimmed vacuolar myopathy in 20/24 biopsies; distal-predominant weakness in non-VCP-MSP; death and loss of ambulation only in VCP-MSP |
| [33458580](https://pubmed.ncbi.nlm.nih.gov/33458580/) | *Panorama of the distal myopathies* | Review | Places HNRNPA1 among ~20 autosomal dominant distal myopathy genes and documents the SQSTM1 + TIA1 digenic precedent for modifiers |
| [39017652](https://pubmed.ncbi.nlm.nih.gov/39017652/) | *Current advance on distal myopathy genetics* | Review | Records that HNRNPA1 variants cause late-onset distal myopathy without ALS, and supplies the RILPL1/ABCD3 repeat-expansion differential |
| [40036368](https://pubmed.ncbi.nlm.nih.gov/40036368/) | *Myopathic aggregation-prone variants in the TDP-43 prion-like domain* | Review | Places hnRNPA1 alongside TDP-43 and hnRNPA2B1 as RNA-binding protein causes of myopathy, and notes that aggregation propensity does not map simply onto toxicity |
| [28389532](https://pubmed.ncbi.nlm.nih.gov/28389532/) | *RNA-binding proteins with prion-like domains in health and disease* | Review | ~70 human RBPs carry a prion-like domain; phase transitions underlie membraneless organelle biogenesis and predispose to aggregation |
| [24065100](https://pubmed.ncbi.nlm.nih.gov/24065100/) | *hnRNP A1: the Swiss army knife of gene expression* | Review | Background on the normal functions disrupted: splicing, mRNA stability, nuclear export, microRNA processing, telomere maintenance |
| [32292882](https://pubmed.ncbi.nlm.nih.gov/32292882/) | *Role of RNA Binding Proteins with prion-like domains in muscle and neuromuscular diseases* | Review | Muscle-specific context for prion-like-domain RBP disease |
| [26785370](https://pubmed.ncbi.nlm.nih.gov/26785370/) | *Sporadic inclusion body myositis: clinical, pathological, and genetic analysis of eight Polish patients* | Human clinical | Differential diagnosis; no causative HNRNPA1 mutation found in 12 patients with rimmed vacuolar pathology |
| [24119545](https://pubmed.ncbi.nlm.nih.gov/24119545/) | *hnRNPA2B1 and hnRNPA1 mutations are rare in patients with multisystem proteinopathy and FTLD phenotypes* | Human genetic screen | No disease-causing mutation in 17 MSP and 60 FTLD/FTLD-ALS patients, establishing rarity |
| [29131108](https://pubmed.ncbi.nlm.nih.gov/29131108/) | *Genetic and Pathological Assessment of hnRNPA1, hnRNPA2/B1, and hnRNPA3 in Familial and Sporadic ALS* | Human genetic screen | No HNRNPA1 mutation in an Australian ALS cohort, confirming these are not common causes |
| [39775307](https://pubmed.ncbi.nlm.nih.gov/39775307/) | *Clinical features, mutation spectrum and factors related to reaching molecular diagnosis in a cohort of patients with distal myopathies* | Human clinical cohort | 219 patients; minimum distal myopathy prevalence 3.9 per 100,000 in the Valencian Community; HNRNPA1 not among the 8 genes covering 85 % of diagnoses |
| [39102614](https://pubmed.ncbi.nlm.nih.gov/39102614/) | *Clinical, Histopathologic, and Genetic Features of Patients With Myofibrillary and Distal Myopathies* | Human clinical cohort | 132 MFM and 298 DM patients; cardiac involvement 29 % and 16 %, concentrated in DES and MYH7, the comparator for MPD3's absent cardiac involvement |
| [39207128](https://pubmed.ncbi.nlm.nih.gov/39207128/) | *Clinical and genetic characterisation of hereditary distal myopathies in a series of Colombian patients* | Human clinical | HNRNPA1 among the genes identified, showing HNRNPA1 distal myopathy occurs outside Finland |
| [42421412](https://pubmed.ncbi.nlm.nih.gov/42421412/) | *Expansion of the Clinical and Genetic Spectra of hnRNPA1-Associated Distal Myopathy in Two Korean Families* | Human clinical | Two further families, broadening the geographic and allelic spectrum |
| [40225917](https://pubmed.ncbi.nlm.nih.gov/40225917/) | *Estimating the Prevalence of GNE Myopathy Using Population Genetic Databases* | Computational epidemiology | Methodological comparator: 11.0-95.4 cases per million for GNE myopathy from gnomAD allele frequencies, an approach not applicable to a dominant private allele |
| [39332896](https://pubmed.ncbi.nlm.nih.gov/39332896/) | *Novel variants and genotype-phenotype correlation in a multicentre cohort of GNE myopathy in China* | Human genetic | Nanopore long-read sequencing resolved a 639 bp insertion, supporting long-read sequencing for unsolved distal myopathy |
| [34659085](https://pubmed.ncbi.nlm.nih.gov/34659085/) | *First Family of MATR3-Related Distal Myopathy From Italy* | Human clinical | Differential diagnosis; places MATR3 in the multisystem proteinopathy group with VCP, HNRNPA2B1, HNRNPA1 and SQSTM1 |
| [37716854](https://pubmed.ncbi.nlm.nih.gov/37716854/) | *Dysferlinopathy in Tunisia* | Human clinical | Differential diagnosis: recessive, loss of ambulation in the fourth decade, 55 % wheelchair-bound |
| [40493734](https://pubmed.ncbi.nlm.nih.gov/40493734/) | *Disease spectrum and long-term prognosis of patients with BAG3-associated neuromuscular diseases in Europe* | Human clinical cohort | Prognostic comparator at the severe end: 8/16 p.(Pro209Leu) patients died at a mean 22.5 years |
| [41125376](https://pubmed.ncbi.nlm.nih.gov/41125376/) | *A Family with Patients Manifesting Different Phenotypes of Neuromuscular Disease Depending on the CGG Repeat Number in LRP12* | Human clinical | Differential diagnosis for repeat-expansion distal muscle atrophy |
| [22546510](https://pubmed.ncbi.nlm.nih.gov/22546510/) | *Expression profile and interactions of hnRNP A3 within hnRNP/mRNP complexes in mammals* | In vitro | Family context for the paralogue comparison |

### Database queries performed

| Resource | Query | Outcome |
|---|---|---|
| Ensembl REST | lookup, sequence/region, homology for ENST00000340913 / HNRNPA1 | Mutant transcript reconstruction and orthologue sequences |
| gnomAD GraphQL | HNRNPA1 constraint, GRCh38 | pLI 0.999998, LOEUF 0.296 |
| NCBI eutils (ClinVar) | HNRNPA1 variants | 142 records; VCV002575312 detail |
| NCBI eutils (GTR) | HNRNPA1[gene] | 62 test records, all multi-gene panels |
| EBI OLS4 | MONDO:0012410 | Cross-references and synonyms |
| EBI QuickGO | UniProtKB:P09651, experimental evidence codes | 25 experimentally supported GO terms |
| UniProt REST | P09651-1, P09651-2 and 7 paralogue accessions | Isoform numbering verification, terminal motif analysis |
| HPO (ontology.jax.org) | OMIM:610099 | 14 annotated phenotype terms |
| ClinicalTrials.gov v2 | HNRNPA1, distal myopathy 3, multisystem proteinopathy | 0 interventional, 4 observational studies |
| Orphanet api.orphacode.org | ORPHA:399086 | Disease definition and classification; epidemiology sub-endpoint returned HTTP 404 |
| IMPC Solr | Hnrnpa1 genotype-phenotype | 0 rows |
| Alliance of Genome Resources | HNRNPA1 orthologues and alleles | Allele counts retrieved; /diseases and /alleles endpoints failed |
| GTEx | ENSG00000135486 median tissue expression | Failed on two attempts, no data reported |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **One family, one allele.** The defining clinical description rests on a single Finnish pedigree of 20 described members. Penetrance, expressivity, prevalence and prognosis cannot be estimated properly from one family. Reports from Colombia and Korea broaden the gene-disease association without characterising this specific allele further.

<i class="fa-solid fa-triangle-exclamation"></i> **Clean exon skipping is assumed, not verified.** The derivation of p.(Gly356AsnfsTer4) assumes that deleting exon 10 with intact flanking splice sites produces a simple exon 9 to exon 11 junction. Cryptic splice site activation or intron retention would give a different product. The published RNA-seq shows a shorter transcript but its sequence was not reported, so the exact junction is unconfirmed.

<i class="fa-solid fa-triangle-exclamation"></i> **The transport hypothesis is untested experimentally.** Every element pointing to impaired Transportin-1 binding is positional, compositional or evolutionary. No binding measurement, no localisation experiment and no import assay has been performed on any HNRNPA1 myopathy allele, including this one.

<i class="fa-solid fa-triangle-exclamation"></i> **No model carries this lesion.** Every animal and cellular statement about MPD3 extrapolates from D262V and other prion-like-domain alleles, or from hnRNPA1 overexpression, which is a different perturbation.

<i class="fa-solid fa-triangle-exclamation"></i> **The mouse null phenotype is unknown.** IMPC has no Hnrnpa1 genotype-phenotype data at all, leaving the loss-of-function arm untested in vivo.

<i class="fa-solid fa-triangle-exclamation"></i> **Muscle specificity and hand-first distribution are unexplained.** hnRNPA1 is ubiquitous. Why this allele affects skeletal muscle alone, and why it starts in the intrinsic hand muscles rather than the tibialis anterior, has no mechanistic account.

<i class="fa-solid fa-triangle-exclamation"></i> **Three data retrievals failed.** GTEx tissue expression for ENSG00000135486 returned no records on two attempts, so no expression panel is reported. The Orphanet epidemiology sub-endpoint returned HTTP 404, so no prevalence class is available. Alliance of Genome Resources /diseases and /alleles endpoints returned unparseable responses, so curated model-organism disease annotations could not be retrieved. These are reported as unretrieved, not as absent.

<i class="fa-solid fa-triangle-exclamation"></i> **One cross-species anomaly.** The chicken orthologue terminal sequence (RQLRRREEVLTPAGNKA, 5.9 % identity) is inconsistent with every other vertebrate and was excluded from the terminal-aromatic test as a probable annotation artifact rather than investigated.

<i class="fa-solid fa-triangle-exclamation"></i> **No data at all exist for MPD3 on:** metabolomics, lipidomics, proteomics, epigenomics, single-cell or spatial transcriptomics, functional genomics screens, quality-of-life measures, natural history over time, modifier genes, or treatment response.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Measure Transportin-1 affinity for three constructs.** Express recombinant full-length hnRNPA1 (A1-B, 372 aa), the MPD3 product (358 aa, ending NKA) and the \*373Tyrext\*6 product (378 aa), and measure Kapβ2/Transportin-1 binding by isothermal titration calorimetry or biolayer interferometry. The import hypothesis predicts reduced affinity for both mutant constructs. The aggregation hypothesis predicts no affinity change. This single experiment separates the two models and is the highest-priority test in this report.

<i class="fa-solid fa-vial"></i> **2. Sequence the mutant transcript junction.** Targeted long-read cDNA sequencing of patient muscle or fibroblasts to confirm that exon 9 joins exon 11 cleanly, which would convert chain step 2 from inferred to demonstrated and validate p.(Gly356AsnfsTer4).

<i class="fa-solid fa-dna"></i> **3. Build a mouse knock-in.** Delete the orthologous exon 10 region in the mouse Hnrnpa1 locus by CRISPR. Since mouse and human hnRNPA1 are identical at all 320 residues of isoform A1-A, no humanisation of the coding sequence is required: the mouse will express exactly the human mutant protein sequence. Read out hnRNPA1 subcellular localisation in myofibres by age, p62 and TDP-43 inclusion burden, rimmed vacuole appearance, and grip strength over 18-24 months.

<i class="fa-solid fa-microscope"></i> **4. Quantify nuclear versus cytoplasmic hnRNPA1 in patient muscle.** Apply the quantitative myonuclear-depletion approach used for sporadic inclusion body myositis ([PMID: 24857366](https://pubmed.ncbi.nlm.nih.gov/24857366/)) to MPD3 biopsy material, scoring the percentage of myonuclei depleted of hnRNPA1 alongside sarcoplasmic aggregate burden. This tests chain step 6 directly in the affected tissue.

<i class="fa-solid fa-pills"></i> **5. Test Kapβ2 augmentation against this allele.** Co-express the minimal Kapβ2 HEAT 8-20 construct ([PMID: 36529289](https://pubmed.ncbi.nlm.nih.gov/36529289/)) with the MPD3 mutant protein in a myotube model and measure nuclear-to-cytoplasmic ratio and inclusion burden. The outstanding question is whether a chaperone that engages clients through the PY-NLS can rescue a protein whose PY-NLS is damaged.

<i class="fa-solid fa-magnifying-glass"></i> **6. Screen for the MPD3 deletion in Finnish unsolved distal myopathy.** Apply CNV-aware reanalysis of existing exome data plus targeted PCR across chr12:54,284,194-54,284,353 to Finnish distal myopathy cases that remain genetically unsolved. This tests the founder hypothesis and would establish whether the allele recurs.

<i class="fa-solid fa-database"></i> **7. Record both isoform coordinates for every HNRNPA1 allele.** The 52-residue offset between A1-A (320 aa) and A1-B (372 aa, MANE) caused a real error in this investigation. Any knowledge base entry, variant report or publication should list both: D262V = D314, P288A = P340, p.Gly304Asnfs = p.Gly356Asnfs, \*321ext = \*373ext, N267 = N319.

<i class="fa-solid fa-arrow-right"></i> **8. Recommend SV-aware genome sequencing in diagnostic pathways.** The 17-year gap between linkage and gene identification in the index family was caused by a 160 bp deletion invisible to standard exome calling. Diagnostic laboratories evaluating unsolved distal myopathy should apply CNV and structural-variant calling to HNRNPA1, or use long-read sequencing.

<i class="fa-solid fa-chart-line"></i> **9. Establish a natural history cohort.** No longitudinal data exist. Even a small multinational HNRNPA1 myopathy registry capturing age at onset, muscle MRI pattern, hand function scores and respiratory and cardiac surveillance would supply the prognostic and outcome-measure groundwork that any future trial requires.


## Artifacts

- [OpenScientist final report](Distal_Myopathy_3-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Myopathy_3-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Myopathy_3-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 38 |
| On topic | 16 |
| Off topic | 4 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10769024` (8 mentions) - The MKK(3/6)-p38-signaling cascade alters the subcellular distribution of hnRNP A1 and modulates alternative splicing regulation.
  - shared terms: protein, gene
- `PMID:16847328` (6 mentions) - hnRNP A1 relocalization to the stress granules reflects a role in the stress response.
  - shared terms: protein, human
- `PMID:15738418` (1 mention) - Regulation of heterogenous nuclear ribonucleoprotein A1 transport by phosphorylation in cells stressed by osmotic shock.
  - shared terms: protein, mutant
- `PMID:22546510` (1 mention) - Expression profile and interactions of hnRNP A3 within hnRNP/mRNP complexes in mammals.
  - shared terms: protein, human

Weighed against this report's own most characteristic terms: `class`, `mpd3`, `hnrnpa1`, `fa-solid`, `disease`, `myopathy`, `muscle`, `distal`, `protein`, `exist`, `variant`, `allele`, `deletion`, `fa-circle-xmark`, `hand`, `inclusion`, `residue`, `gene`, `mutant`, `human`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 81 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 60 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012410` (6 mentions) - the report calls it "MONDO", "EBI OLS4"; MONDO calls it **Finnish upper limb-onset distal myopathy**
- `DOID:0111189` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **distal myopathy 3**
- `UBERON:0004264` (1 mention) - the report calls it "Musculature of lower leg"; UBERON calls it **lower leg skin**
- `UBERON:0004468` (1 mention) - the report calls it "Infraspinatus"; UBERON calls it **set of muscles of vertebral column**
- `CL:0000594` (1 mention) - the report calls it "involvement untested"; CL calls it **skeletal muscle satellite cell**
- `HP:0012722` (1 mention) - the report calls it "asymmetric involvement"; HP calls it **Heart block**
- `NCIT:C15630` (1 mention) - the report calls it "Supportive care"; NCIT calls it **Vegan Diet**
- `NCIT:C15682` (1 mention) - the report calls it "Physical therapy"; NCIT calls it **Dose-Rate**
- `NCIT:C15317` (1 mention) - the report calls it "Occupational therapy"; NCIT calls it **Second-Look Surgery**
- `NCIT:C50085` (1 mention) - the report calls it "Orthotic device (ankle-foot orthosis)"; NCIT calls it **Oxygen Monitor Subassembly Device**
- `NCIT:C15329` (2 mentions) - the report calls it "Genetic counseling"; NCIT calls it **Surgical Procedure**
- `NCIT:C16501` (1 mention) - the report calls it "Echocardiography (surveillance)"; NCIT calls it **Developmental Biology**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0010494` (3 mentions) - the report calls it "Cytoplasmic hnRNPA1 **is captured into** cytoplasmic stress granules", "Cytoplasmic stress granule"; GO calls it **cytoplasmic stress granule**
- `GO:0034063` (1 mention) - the report calls it "Stress granule assembly"; GO calls it **cytoplasmic stress granule assembly**, and lists "stress granule assembly" among its other names
- `CL:0000188` (2 mentions) - the report calls it "Skeletal muscle fibre"; CL calls it **cell of skeletal muscle**, and lists "skeletal muscle cell" among its other names
- `CL:0008002` (2 mentions) - the report calls it "Skeletal muscle myotube"; CL calls it **skeletal muscle fiber**
- `UBERON:0014892` (1 mention) - the report calls it "Skeletal muscle organ"; UBERON calls it **skeletal muscle organ, vertebrate**, and lists "skeletal muscle" among its other names
- `UBERON:0005451` (1 mention) - the report calls it "Musculature of hand"; UBERON calls it **segment of manus**, and lists "segment of hand" among its other names
- `UBERON:0001504` (1 mention) - the report calls it "Musculature of forearm"; UBERON calls it **lumbrical muscle of pes**, and lists "lumbrical muscle of foot" among its other names
- `UBERON:0001370` (1 mention) - the report calls it "Gluteus medius"; UBERON calls it **gluteus maximus**
- `UBERON:0001505` (1 mention) - the report calls it "Triceps brachii"; UBERON calls it **coracobrachialis muscle**, and lists "coracobrachialis" among its other names
- `GO:0005764` (1 mention) - the report calls it "Lysosome / autolysosome"; GO calls it **lysosome**
- `NCIT:C15316` (1 mention) - the report calls it "Rehabilitation therapy"; NCIT calls it **Relaxation Therapy**
- `NCIT:C38081` (1 mention) - the report calls it "Pulmonary function test (surveillance)"; NCIT calls it **Pulmonary Function Test**, and lists "Pulmonary Function Testing" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012410` - called "MONDO", "EBI OLS4"
- `ORPHA:399086` - called "Orphanet", "Orphanet api.orphacode.org"
- `GO:0010494` - called "Cytoplasmic hnRNPA1 **is captured into** cytoplasmic stress granules", "Cytoplasmic stress granule"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `UniProtKB`.