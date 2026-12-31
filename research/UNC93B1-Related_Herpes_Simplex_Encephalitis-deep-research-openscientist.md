---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T21:16:07.772742'
end_time: '2026-12-10T22:18:36.834363'
duration_seconds: 3749.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: UNC93B1-Related Herpes Simplex Encephalitis
  mondo_id: MONDO:0024563
  category: Mendelian
  causal_genes: UNC93B1
  omim_id: OMIM:610551
  synonyms: IIAE1; UNC93B1 herpes simplex encephalitis; herpes simplex encephalitis
    caused by mutation in UNC93B1; herpes simplex encephalitis, susceptibility to,
    1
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
provider_job_id: 44960645-ecb7-42c9-90ff-ca1106b777c0
provider_job_url: https://www.openscientist.io/job/44960645-ecb7-42c9-90ff-ca1106b777c0
run_metadata:
  job_id: 44960645-ecb7-42c9-90ff-ca1106b777c0
citation_count: 36
reference_validation:
  total_references: 62
  verified: 62
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23426999
  relevance_assessed: 62
  on_topic: 17
  off_topic: 1
  off_topic_references:
  - PMID:21966468
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 81
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 33
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0012302
    reported_labels:
    - Encephalitis caused by Herpesvirus
    ontology_label: HSV encephalitis
  labels_variant: 2
  not_configured: 39
  not_configured_terms:
  - OMIM:610551
  - MGI:1859307
  - MGI:3619211
  - MP:0020916
  - MP:0002412
  - MP:0008548
  - MP:0001836
  - MP:0005041
  - MP:0002455
  - MP:0008670
  - MP:0008706
  - MP:0002743
  - MP:0004794
  - MP:0004762
  - MP:0003725
  - MP:0008500
  - MP:0008501
  - MP:0011353
  - OMIA:001609
  - OMIM:613002
  - OMIM:614850
  - OMIM:614849
  - OMIM:617900
  - OMIM:616532
  - OMIM:619396
  - OMIM:619441
  - OMIM:618426
  - OMIM:620461
  - OMIM:614212
  - MEDGEN:413772
  - UMLS:C2750180
  - ORPHA:1930
  - MESH:D020803
  - GARD:0006649
  - ICD10CM:A85
  - ICD9:323
  - MESH:D004660
  - SCTID:45170000
  - MedDRA:10014581
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** UNC93B1-Related Herpes Simplex Encephalitis
- **MONDO ID:** MONDO:0024563 (if available)
- **Causal gene(s):** UNC93B1
- **OMIM:** OMIM:610551
- **Synonyms:** IIAE1; UNC93B1 herpes simplex encephalitis; herpes simplex encephalitis caused by mutation in UNC93B1; herpes simplex encephalitis, susceptibility to, 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **UNC93B1-Related Herpes Simplex Encephalitis** covering all of the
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

# UNC93B1-related herpes simplex encephalitis (MONDO:0024563, OMIM:610551, IIAE1)

## Summary

The causal gene is **UNC93B1** (HGNC:13481, 11q13.2, NCBI Gene 81622, gene MIM 608204, UniProt Q9H1C4). UNC93B1-related herpes simplex encephalitis, catalogued as `MONDO:0024563 (encephalopathy, acute, infection-induced (herpes-specific), susceptibility to, 1)` and as OMIM:610551 under the label IIAE1, is an autosomal recessive inborn error of immunity in which biallelic null alleles of UNC93B1 remove the endoplasmic reticulum chaperone that delivers TLR3, TLR7, TLR8 and TLR9 to the endolysosome. The clinical consequence is narrow: an otherwise healthy child develops herpes simplex virus 1 encephalitis, usually once, during primary infection, with no broader susceptibility to other infections. About ten patients have been reported worldwide.

Three results define the disease. The allelic series is one-directional: all 11 small variants classified pathogenic or likely pathogenic for IIAE1 in ClinVar are predicted nulls (nonsense, frameshift, splice), and no missense variant is P/LP for HSE, while the five missense alleles that cause lupus (I317M, G325C, L330R, R466S, R525P) raise TLR7 and TLR8 signalling instead. The same partition holds in mouse alleles (Fisher exact p = 5.2e-06) and in dogs, where UNC93B1 p.Pro480Thr causes exfoliative cutaneous lupus erythematosus and not encephalitis. Allele class, not the gene, picks the disease.

UNC93B1 carries four TLRs but only TLR3 is non-redundant for HSV-1 in the brain. IRAK4-deficient patients, who are unresponsive through TLR7, TLR8 and TLR9, are normally resistant to HSV-1, while isolated TLR3 deficiency and deficiency of the downstream-only components TICAM1, TRAF3, TBK1 and IRF3 all cause HSE. In iPSC-derived CNS cells the HSV-1 phenotype is restricted to neurons and oligodendrocytes, which fail to induce IFN-beta and IFN-lambda1, while neural stem cells and astrocytes are spared; exogenous IFN-alpha or IFN-beta rescues the phenotype, IFN-lambda1 does not. The pathology then runs in two stages: loss of cell-intrinsic type I interferon permits high HSV-1 replication in the brain, which enables NF-kappa-B-driven monocyte immunopathology (shown in the IRF3 R278Q mouse, where NF-kappa-B inhibition outperformed aciclovir), and in a subset of survivors a third, autoimmune phase follows as anti-NMDAR encephalitis. Treatment is generic HSE care. Aciclovir works, prolonged valaciclovir failed (85.7 versus 90.2 percent with no or mild impairment, p = 0.72), adjunct dexamethasone failed (adjusted difference 1.77, 95 percent CI -9.57 to 13.12, p = 0.76), and ClinicalTrials.gov returns zero UNC93B1 studies.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: every pathogenic HSE allele in ClinVar is a null, and zero are missense

ClinVar germline records for UNC93B1 retrieved through NCBI E-utilities (n = 500) partition into 219 likely benign, 217 of uncertain significance, 14 pathogenic, 14 benign, 14 benign/likely benign, 9 likely pathogenic, 4 conflicting and 1 risk factor. Filtering to the IIAE1 condition leaves 11 small sequence variants classified pathogenic or likely pathogenic, and every one of them destroys the protein: c.97-1G>A, c.223_224insCC (p.Tyr75fs), c.286G>T (p.Glu96Ter), c.341_351del (p.Gly114fs), c.668_671del (p.Ile223fs), c.702C>A (p.Cys234Ter), c.781+1G>A, c.800del (p.Ile267fs), c.1038_1041del (p.Phe346fs), c.1345_1363+52del and c.1364-2A>G. Four are frameshifts, two are nonsense, four affect canonical splice sites and one is an intragenic deletion spanning an exon-intron boundary. Not one missense substitution is classified P/LP for herpes simplex encephalitis.

The structural explanation is that UNC93B1 has no catalytic site to disable. UniProt Q9H1C4 describes a 597-residue protein with 12 helical transmembrane segments (residues 64-84, 110-130, 132-152, 160-180, 223-243, 285-305, 343-363, 378-398, 403-423, 428-448, 469-489, 491-511) and disordered termini at 1-29 and 522-597. Its function is structural, distributed across the whole fold, so disease requires removal of the protein rather than alteration of a pocket. This has a direct diagnostic consequence: a novel missense variant found in an HSE patient should be reported as a VUS until functional TLR3 responses are measured in patient cells, because the prior probability of a missense HSE allele is currently zero across the entire curated set.

The opposite direction of the same gene is populated entirely by missense alleles. [PMID: 38869500](https://pubmed.ncbi.nlm.nih.gov/38869500/) reports "five families harboring rare missense substitutions (I317M, G325C, L330R, R466S, and R525P) in UNC93B1 causing systemic lupus erythematosus (SLE) or chilblain lupus (CBL) as either autosomal dominant or autosomal recessive traits." These map to transmembrane helices 6-7 and 11-12. The review at [PMID: 42900002](https://pubmed.ncbi.nlm.nih.gov/42900002/) states both arms in one sentence pair: "Biallelic loss-of-function UNC93B1 mutations impair TLR3 signaling in central nervous system-resident cells, thereby conferring a predisposition to HSV-1 encephalitis," and "Conversely, monoallelic or biallelic UNC93B1 gain-of-function variants enhancing TLR7 and/or TLR8 signaling predispose patients to autoimmunity and inflammation, including early-onset systemic lupus erythematosus and chilblain lupus."

{{figure:plot_1.png|caption=The UNC93B1 allelic series. HSE-causing alleles are null (nonsense, frameshift, splice) and spread across the coding sequence; the five lupus-causing alleles are missense and cluster in transmembrane helices 6-7 and 11-12. The remaining panels show the ClinVar classification spectrum (n = 500) and the gnomAD-derived carrier frequency calculation.}}

### <i class="fa-solid fa-chart-column"></i> Finding 2: gnomAD constraint quantifies the penetrance gap at two to four orders of magnitude

Querying the gnomAD v4 GraphQL API for ENSG00000110057 (chr11:67,991,100-68,004,982) returned 5,748 variants, of which 238 are predicted loss of function (91 frameshift, 83 stop-gained, 25 splice-donor, 23 splice-acceptor, plus start-lost and stop-lost). The constraint metrics are pLI 2.8e-06, LOEUF 0.78, observed/expected LoF 33/56.8 = 0.58 and missense Z 2.18 (oe_mis 0.82). The cumulative pLoF allele frequency is q = 9.05e-04, giving an estimated carrier frequency of 2q = 1.81e-03, or 1 in 553, and a Hardy-Weinberg biallelic frequency of q² = 8.2e-07, or 1 in 1.22 million. No homozygous pLoF individual appears in gnomAD v4.

The estimate rests heavily on one variant. A single large splice-donor deletion (11-67993619-GGGGCTAAGG...-G, allele frequency 5.8e-04) contributes 64 percent of the cumulative pLoF frequency. Excluding it gives q = 3.24e-04, a carrier frequency of 1 in 1,543 and a biallelic frequency of 1 in 9.5 million.

Two conclusions follow. The pLI near zero with LOEUF 0.78 means heterozygous nulls are tolerated, which matches the autosomal recessive inheritance pattern and the healthy obligate-carrier parents. More informative is the arithmetic gap: against a predicted 1 in 1.2 million to 1 in 9.5 million biallelic frequency, roughly ten UNC93B1-deficient HSE patients have been reported in twenty years. Most people born with two null alleles never develop encephalitis. This is the population-genetic signature of incomplete penetrance, and it is consistent with the clinical statement in [PMID: 17979850](https://pubmed.ncbi.nlm.nih.gov/17979850/): "UNC-93B- and TLR3-deficient patients appear to be specifically prone to herpes simplex virus 1 (HSV-1) encephalitis, although clinical penetrance is incomplete". The missing ingredients are the virus reaching the CNS and the childhood window of primary infection.

### <i class="fa-solid fa-microscope"></i> Finding 3: the interferon failure is restricted to neurons and oligodendrocytes

The step that converts a general trafficking defect into a forebrain disease was resolved in iPSC-derived CNS cells from UNC93B1-deficient patients. [PMID: 23103873](https://pubmed.ncbi.nlm.nih.gov/23103873/) reports that "the induction of IFN-β and IFN-λ1 in response to HSV-1 infection was impaired selectively in UNC-93B-deficient neurons and oligodendrocytes. These cells were also much more susceptible to HSV-1 infection than control cells, whereas UNC-93B-deficient NSCs and astrocytes were not." Two of four CNS lineages fail and two do not.

The same study fixes two further points. The poly(I:C) response is TLR3- and UNC93B1-dependent in all four cell types, which places UNC93B1 epistatically upstream of TLR3 signalling generally, so the neuron and oligodendrocyte restriction is a property of the HSV-1 response rather than of TLR3 expression. And the effector limb is type I interferon specifically: "The viral infection phenotype was rescued further by treatment with exogenous IFN-α or IFN-β ( IFN-α/β) but not IFN-λ1." The rescue by IFN-alpha and IFN-beta, with IFN-lambda1 failing, means the protective cytokine acts through IFNAR on these cells.

Upstream of that, the chaperone defect has two separable components. [PMID: 29768176](https://pubmed.ncbi.nlm.nih.gov/29768176/) found that "UNC93B1 deficiency resulted in near-complete loss of TLR3 and TLR7 proteins in primary splenic mouse dendritic cells and macrophages, showing that UNC93B1 is critical for maintaining TLR expression," so the receptors are destabilized before trafficking is even attempted. [PMID: 18305481](https://pubmed.ncbi.nlm.nih.gov/18305481/) adds the trafficking block itself: "In dendritic cells of 3d mice, which express an UNC93B1 missense mutant (H412R) incapable of TLR binding, neither TLR7 nor TLR9 exits the ER." [PMID: 23426999](https://pubmed.ncbi.nlm.nih.gov/23426999/) identifies the vesicle step, with UNC93B1 controlling packaging of TLRs into COPII vesicles and remaining bound through post-Golgi sorting, and [PMID: 31546247](https://pubmed.ncbi.nlm.nih.gov/31546247/) adds a checkpoint beyond delivery, since release of TLR9 and TLR3 from UNC93B1 inside the endosome is itself required for signalling.

### <i class="fa-solid fa-scale-balanced"></i> Finding 4: mouse alleles partition by class into antiviral and autoimmune phenotype domains (p = 5.2e-06)

The Alliance of Genome Resources returns 70 distinct Mammalian Phenotype terms for mouse *Unc93b1* (MGI:1859307) across 20 alleles. Classifying the four best-annotated alleles by molecular direction gives loss of function (*Unc93b1^3d*, the ENU H412R allele MGI:3619211, and the KOMP null) with 18 annotations, and gain of function (*Unc93b1^tm1.1Kmiy*, the D34A knock-in, and *Unc93b1^em1Yuxz*) with 56 annotations.

The two sets barely overlap. Autoimmune plus organ-pathology terms account for 0 of 18 LOF annotations and 32 of 56 GOF annotations (Fisher exact p = 5.2e-06; Haldane-corrected odds ratio 0.02, 95 percent CI 0.00-0.35). Antiviral and innate-sensing terms run the other way, 7 of 18 LOF against 3 of 56 GOF (Fisher exact p = 0.0013, odds ratio 11.2). The LOF annotations are `MP:0020916` increased susceptibility to Herpesvirales infection, `MP:0002412` increased susceptibility to bacterial infection, `MP:0008548` abnormal circulating interferon level, `MP:0001836` and `MP:0005041` abnormal MHC class I and class II antigen presentation, `MP:0002455` abnormal dendritic cell antigen presentation, `MP:0008670` decreased IL-12b secretion and `MP:0008706` decreased IL-6 secretion. The GOF annotations are `MP:0002743` glomerulonephritis, `MP:0004794` increased anti-nuclear antigen antibody, `MP:0004762` increased anti-double-stranded DNA antibody, `MP:0003725` increased autoantibody level, `MP:0008500` and `MP:0008501` increased IgG2a and IgG2b, `MP:0011353` expanded mesangial matrix, with splenomegaly, liver failure, thrombocytopenia and premature death.

The same mouse demonstrates both directions in a single experiment. [PMID: 16415873](https://pubmed.ncbi.nlm.nih.gov/16415873/) describes the 3d allele as one "in which no signaling occurs via the intracellular Toll-like receptors 3, 7 and 9," with "hypersusceptibility to infection by mouse cytomegalovirus and other microbes," while [PMID: 19574451](https://pubmed.ncbi.nlm.nih.gov/19574451/) shows the same allele suppressing lupus: "Using the Unc93b1 3d mutation that selectively abolishes nucleic acid-binding Toll-like receptor (TLR) (TLR3, -7, -9) signaling, we show these endosomal TLRs are required for optimal production of IgG autoAbs, IgM rheumatoid factor, and other clinical parameters of disease in 2 lupus strains, B6-Fas(lpr) and BXSB." Removing the chaperone protects against autoimmunity and sensitizes to virus; the gain-of-function alleles do the reverse.

{{figure:plot_2.png|caption=Mouse Unc93b1 allele-class phenotype map. Loss-of-function alleles (3d H412R, KOMP null) carry only antiviral and innate-sensing MP annotations. Gain-of-function alleles (D34A, em1Yuxz) carry autoimmune and organ-pathology annotations.}}

{{figure:plot_3.png|caption=Fisher exact tests on the mouse Unc93b1 annotation set. Autoimmune plus organ-pathology terms: 0 of 18 LOF versus 32 of 56 GOF annotations, p = 5.2e-06, Haldane-corrected odds ratio 0.02 (95 percent CI 0.00-0.35). Antiviral and innate-sensing terms: 7 of 18 versus 3 of 56, p = 0.0013, odds ratio 11.2.}}

### <i class="fa-solid fa-virus"></i> Finding 5: the only natural UNC93B1 disease outside humans is canine lupus, and it models the opposite arm

A search of OMIA returns no UNC93B1 encephalitis phene in any species. The single curated entry is OMIA:001609-9615, exfoliative cutaneous lupus erythematosus in `NCBITaxon:9615 (Canis lupus familiaris)`, assigned to UNC93B1, first curated in 2020 and last modified 2025-07-08. The verification was done by stripping HTML from the OMIA search response and reading the surrounding text directly, which returned the phene identifier, the species, the gene and the dates, and no "no results" language.

The causal allele is UNC93B1 c.1438C>A, p.Pro480Thr, on dog chromosome 18. [PMID: 32028618](https://pubmed.ncbi.nlm.nih.gov/32028618/) mapped it by GWAS in 14 cases against 29 controls, refined it by autozygosity mapping to a 493 kb interval, and found it as the only private protein-changing variant after filtering two case genomes against 654 controls: "UNC93B1:c.1438C>A or p.Pro480Thr. The homozygous mutant genotype was exclusively observed in 23 ECLE affected German Shorthaired Pointers and an ECLE affected Vizsla, but absent from 845 controls." The canine disease extends to the kidney. [PMID: 37222157](https://pubmed.ncbi.nlm.nih.gov/37222157/) reports that "German Shorthaired Pointer (GSHP) dogs with a UNC93B1 gene mutation develop exfoliative cutaneous lupus erythematosus (ECLE) and kidney disease resembling lupus nephritis in humans," with immune-complex membranous glomerulonephropathy in seven dogs, proteinuria in 5 of 7, intermittent hypoalbuminaemia in 2 of 7 and granular subepithelial immunoglobulin and C3 deposits in 7 of 7, matching human class V lupus nephritis.

<i class="fa-solid fa-triangle-exclamation"></i> The consequence for translational work is that **there is no natural animal model of IIAE1**. The only spontaneous large-animal UNC93B1 disease sits on the gain-of-function arm. The loss-of-function arm is served only by the engineered mouse (which needs deliberate viral challenge, since HSV-1 is human-restricted) and by patient iPSC systems. UNC93B1 is nonetheless deeply conserved: NCBI Gene returns 40 vertebrate one-to-one orthologues, including *Mus musculus* 54445, *Rattus norvegicus* 361689, *Canis lupus familiaris* 483692, *Gallus gallus* 395244, *Danio rerio* 100000934 and *Xenopus tropicalis* 100101743, extending to the elephant shark `NCBITaxon:7868 (Callorhinchus milii)` and the lungfish `NCBITaxon:7888 (Protopterus annectens)`.

### <i class="fa-solid fa-brain"></i> Finding 6: TLR3 is the non-redundant cargo, established by human genetics rather than by biochemistry

UNC93B1 loss removes four TLRs simultaneously, which should make the responsible receptor unidentifiable in patients. Human genetics resolves it from two directions. Looking down the cargo list, IRAK4-deficient patients lack signalling through TLR7, TLR8 and TLR9 yet handle HSV-1 normally. [PMID: 17979850](https://pubmed.ncbi.nlm.nih.gov/17979850/) sets the two side by side: "patients with IL-1 receptor-associated kinase-4 (IRAK-4) deficiency, who do not respond to TLR7, TLR8 and TLR9 stimulation, are normally resistant to HSV-1." Looking down the pathway, every exclusively TLR3-branch component that has been found mutated in HSE patients reproduces the phenotype: TLR3 itself, TICAM1 (TRIF), TRAF3, TBK1 and IRF3. [PMID: 22105173](https://pubmed.ncbi.nlm.nih.gov/22105173/) states the series: "Autosomal recessive (AR) UNC-93B and TLR3 deficiencies and autosomal dominant (AD) TLR3 and TRAF3 deficiencies underlie HSE in some children."

Resolving the MedGen children of `MONDO:0800174` gives the full 11-gene series within which UNC93B1 sits: UNC93B1 (IIAE1, OMIM:610551), TLR3 (immunodeficiency 83, OMIM:613002), TICAM1 (IIAE6, OMIM:614850), TRAF3 (immunodeficiency 132A, OMIM:614849), TBK1 (IIAE8, OMIM:617900), IRF3 (IIAE7, OMIM:616532), SNORA31 (IIAE10, OMIM:619396), DBR1 (IIAE11, OMIM:619441), NUP214 (IIAE9, OMIM:618426), RNH1 (IIAE12, OMIM:620461) and CPT2 (IIAE4, OMIM:614212), plus `MONDO:1060314` (TMEFF1) which has no OMIM or MedGen cross-reference yet. This series is the differential diagnosis after a negative UNC93B1 result.

The identifier mapping exercise produced a second, practical result. `MONDO:0024563` cross-references only MEDGEN:413772, OMIM:610551 and UMLS:C2750180. It has no ICD-10, ICD-11, MeSH, Orphanet or NCIT code of its own. Those sit on the clinical parents: `MONDO:0012521` carries ORPHA:1930, MESH:D020803, `NCIT:C84762 (Herpes Simplex Encephalitis)`, GARD:0006649 and icd11.foundation:320069644, while `MONDO:0019956` carries ICD10CM:A85, ICD9:323.0, MESH:D004660, SCTID:45170000 and MedDRA:10014581. Coding falls back to the clinical diagnosis, so UNC93B1 cases are invisible in administrative data and no incidence for the genetic entity can be computed from coded records.

{{figure:plot_4.png|caption=HPO annotation depth across the 11-gene IIAE series, from 1 term (SNORA31) to 29 (NUP214). MONDO:0024563 carries two terms. The HSE phenotype vocabulary in this report is drawn from the TLR3, TBK1 and IRF3 entries and is pathway-inferred for UNC93B1.}}

### <i class="fa-solid fa-heart-pulse"></i> Finding 7: post-HSE anti-NMDAR autoimmunity is the modifiable determinant of cognitive recovery

Twelve of 49 prospectively followed HSE patients developed NMDA receptor antibodies, none in the initial stage, and 10 of the 12 were detectable only at 3 months. The cost was measured directly: [PMID: 27497810](https://pubmed.ncbi.nlm.nih.gov/27497810/) reports a median Mattis Dementia Rating Scale gain of "1.5 vs. 10 points" over 24 months between antibody-positive and antibody-negative patients (p = 0.018). The window for detection sits weeks to months after the acute illness, well after the antiviral course ends.

A pediatric series of 15 children aged 3 months to 15 years found the lag to autoimmune-encephalitis diagnosis significantly longer than the lag to HSE diagnosis (p < 0.01), and recorded the treatment response: [PMID: 36543183](https://pubmed.ncbi.nlm.nih.gov/36543183/) states that "All patients improved during immunosuppressive treatment, during which plasmapheresis or rituximab treatments were applied in 11 patients, irrespective of their age," with no HSE relapse despite immunotherapy. Two of the 15 were antibody-positive in CSF only, so paired serum and CSF testing is required. A meta-analysis of 78 studies and 225 patients gives the scale and the treatment signal: median age 7.25 years, 89.3 percent NMDAR antibody encephalitis, and rituximab independently predicting better outcomes ([PMID: 40780589](https://pubmed.ncbi.nlm.nih.gov/40780589/)). The pediatric Delphi consensus specifies first-line therapy: "Corticosteroids are recommended in all children with NMDARE (pulsed IV preferred), with additional IV immunoglobulin or plasma exchange in severe patients" ([PMID: 34301820](https://pubmed.ncbi.nlm.nih.gov/34301820/)).

### <i class="fa-solid fa-pills"></i> Finding 8: two interventions aimed at the post-viral phase failed, and the mechanism explains why

ClinicalTrials.gov v2 returns **0 studies** for UNC93B1 and 6 for herpes simplex encephalitis: NCT00031486 (phase 3, n = 91, valaciclovir versus placebo), NCT03084783 (phase 3, n = 30, dexamethasone), NCT05127395 (n = 50, aciclovir dosing), NCT04339127 (n = 12, anti-NMDAR after herpetic encephalitis), NCT06627010 (n = 30, HSE recurrence) and NCT00001648 (n = 60, HSV receptor structure). No therapy is genotype-specific, and knowing the genotype does not change acute management.

Prolonging antiviral therapy produced nothing. [PMID: 25956891](https://pubmed.ncbi.nlm.nih.gov/25956891/) reports that "At 12 months, there was no significant difference in the MDRS scoring for VACV-treated vs placebo recipients, with 85.7% and 90.2%, respectively, of patients demonstrating no or mild neuropsychological impairment (P = .72)." Adjunct corticosteroid failed twice. The DexEnceph phase 3 trial across 53 UK hospitals gave dexamethasone 10 mg/kg four times daily for 4 days alongside aciclovir and measured the WMS-IV auditory memory index at 26 weeks: 71 (SD 26) against 69 (SD 25), adjusted difference 1.77 (95 percent CI -9.57 to 13.12), p = 0.76 ([PMID: 41579900](https://pubmed.ncbi.nlm.nih.gov/41579900/)). A Japanese national cohort of 3,933 patients found in-hospital mortality of 4.2 percent with early corticosteroid against 3.2 percent without (difference 1.0 percent, 95 percent CI -0.6 to 2.1), with length of stay longer by 5.9 days and costs higher by $2,530 ([PMID: 42913452](https://pubmed.ncbi.nlm.nih.gov/42913452/)).

These negative results are informative rather than empty. They locate the residual damage outside the viral replication phase, and they show that untargeted corticosteroid is the wrong instrument for it. The DexEnceph authors reach the same conclusion: "Given the established role of corticosteroids in other inflammatory encephalitides, our findings suggest that their early use in suspected encephalitis is unlikely to be harmful. Future studies should assess more targeted immunomodulatory approaches in HSV encephalitis."

The mouse data name a target. [PMID: 41065760](https://pubmed.ncbi.nlm.nih.gov/41065760/) studied an IRF3 R278Q knock-in genocopying the human HSE-associated IRF3 R285Q variant and found that "Multiomics-based immune profiling revealed an inflammatory monocyte population in the infected IRF3 R278Q mouse brain, which was enriched for NF-κB activation. NF-κB inhibition improved disease outcomes, surpassing the effect of acyclovir." The authors state the two-stage model directly: "These findings suggest that IFN-I defects lead to elevated levels of HSV-1 replication in the brain, which subsequently enables NF-κB-driven immunopathology, offering insights with therapeutic potential."

{{figure:plot_5.png|caption=Prognosis of aciclovir-treated HSE (mortality 14-19 percent, sequelae 45-60 percent at 1 year), the negative long-term valaciclovir trial (85.7 versus 90.2 percent with no or mild impairment, p = 0.72), and the cost of post-HSE NMDAR autoimmunity (median Mattis DRS gain 1.5 versus 10 points at 24 months, p = 0.018).}}

### <i class="fa-solid fa-clock"></i> Finding 9: the actionable variable is time to aciclovir, and it is mishandled at scale

A Danish nationwide prospective cohort recorded 154 HSV-1 encephalitis patients, "yielding a mean annual incidence of 0.36/100.000" ([PMID: 41729763](https://pubmed.ncbi.nlm.nih.gov/41729763/)), within an all-cause infectious encephalitis incidence of 1.18 per 100,000 (95 percent CI 1.01-1.35, 495 patients, [PMID: 41974352](https://pubmed.ncbi.nlm.nih.gov/41974352/)). In that cohort, aciclovir delayed beyond 6 hours after lumbar puncture carried an adjusted relative risk of 1.85 (1.01-3.45) for 6-month mortality. In 66 Vietnamese patients, time from symptom onset to aciclovir longer than 4 days independently predicted severe outcome ([PMID: 38831304](https://pubmed.ncbi.nlm.nih.gov/38831304/)).

One avoidable cause of delay is the early false-negative CSF PCR. In 273 ICU patients with PCR-proven HSE, 11 (4 percent) had an initially negative result, "exclusively in lumbar punctures performed less than 4 days after symptoms onset," with lower CSF leucocytosis (4 versus 52 cells/mm³, p < 0.01); that false negative delayed aciclovir by a median of 3 days and carried an adjusted odds ratio of 9.89 (95 percent CI 1.18-82.78) for poor neurological outcome at discharge ([PMID: 35167501](https://pubmed.ncbi.nlm.nih.gov/35167501/)). Practice does not reflect this. In 241 adults with encephalitis, CSF HSV PCR was performed in 84 percent and repeated in only 14.2 percent of initial negatives ([PMID: 32315818](https://pubmed.ncbi.nlm.nih.gov/32315818/)). In 118 children, aciclovir was given to 56.9 percent of those with altered mental status and 53.1 percent of those without, which the authors call "suboptimal and poorly aligned with clinical criteria," while HSV carried the highest adverse-outcome rate of any pathogen at 75 percent ([PMID: 42870344](https://pubmed.ncbi.nlm.nih.gov/42870344/)).

---

## Mechanistic model and interpretation

### The ordered causal chain

Steps marked **(inferred)** are extrapolated from the adjacent IRF3 arm of the same cascade rather than demonstrated in UNC93B1-deficient patients.

1. A **biallelic null genotype at UNC93B1** (nonsense, frameshift or splice variant on both alleles) **leads to** absent or non-functional UNC93B1 protein in the endoplasmic reticulum membrane (`GO:0005789 (endoplasmic reticulum membrane)`).
2. Absence of the chaperone **results in** destabilization and near-complete loss of TLR3 and TLR7 protein and ER retention of TLR9.
3. Failure of TLR packaging into COPII vesicles (`GO:0030134 (COPII-coated ER to Golgi transport vesicle)`) **leads to** no TLR3 in the endolysosome (`GO:0005768 (endosome)`, `GO:0005764 (lysosome)`).
4. Absence of endolysosomal TLR3 **results in** failure to sense HSV-1 double-stranded RNA replication intermediates, abolishing `GO:0034138 (toll-like receptor 3 signaling pathway)`.
5. Loss of TLR3 engagement **leads to** no recruitment of TICAM1/TRIF, no TRAF3-TBK1 activation and no IRF3 dimerization or nuclear translocation.
6. Absent IRF3 activity **results in** failure to induce IFN-beta and IFN-lambda1 in CNS-resident cells.
7. The interferon failure is cell-type restricted and **leads to** loss of cell-intrinsic antiviral protection specifically in neurons (`CL:0000540 (neuron)`) and oligodendrocytes (`CL:0000128 (oligodendrocyte)`), while neural stem cells (`CL:0000047 (neural stem cell)`) and astrocytes (`CL:0000127 (astrocyte)`) stay protected.
8. Unrestrained HSV-1 replication in forebrain neurons and oligodendrocytes **results in** a high brain viral load.
9. **Branch 9a (direct cytopathic):** high viral load **leads to** lytic destruction of infected cells, which **results in** focal haemorrhagic necrosis of the temporal and frontal lobes, which **leads to** fever, seizures, altered consciousness, aphasia and focal deficits.
10. **Branch 9b (immunopathological, inferred):** high viral load **leads to** recruitment of an NF-kappa-B-enriched inflammatory monocyte population, which **results in** cytokine-driven tissue injury independent of direct viral cytopathy.
11. Tissue necrosis and gliosis **lead to** hippocampal sclerosis, refractory epilepsy and anterograde amnesia.
12. **Branch 12b (autoimmune, demonstrated in general HSE):** neuronal destruction and antigen release **lead to** priming of autoantibodies against neuronal cell-surface antigens, predominantly the NMDA receptor, which **results in** post-HSE autoimmune encephalitis weeks to months later, which **leads to** arrested cognitive recovery, chorea in children and neuropsychiatric symptoms in older patients.

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  A [label="Biallelic UNC93B1\nnull alleles"];
  B [label="No UNC93B1 in\nER membrane"];
  C [label="TLR3/TLR7 destabilized,\nTLR9 ER-retained"];
  D [label="No TLR3 in\nendolysosome"];
  E [label="HSV-1 dsRNA\nnot sensed"];
  F [label="No TRIF-TRAF3\n-TBK1-IRF3 signal"];
  G [label="No IFN-beta /\nIFN-lambda1"];
  H [label="Neurons and\noligodendrocytes\nunprotected"];
  I [label="High HSV-1\nbrain viral load"];
  J [label="Lytic\ncell death"];
  K [label="NF-kB monocyte\nimmunopathology"];
  L [label="Temporal and frontal\nhaemorrhagic necrosis"];
  M [label="Fever, seizures,\naphasia, coma"];
  N [label="Hippocampal sclerosis,\nepilepsy, amnesia"];
  O [label="Anti-NMDAR\nautoimmunity"];
  P [label="Arrested cognitive\nrecovery, chorea"];
  A -> B -> C -> D -> E -> F -> G -> H -> I;
  I -> J [label="9a"];
  I -> K [label="9b inferred", style=dashed];
  J -> L;
  K -> L [style=dashed];
  L -> M;
  L -> N;
  L -> O [label="12b"];
  O -> P;
}
```

{{figure:plot_6.png|caption=Verification of the OMIA canine UNC93B1 result and the final ordered causal chain with its two downstream branches, the direct cytopathic route and the inferred NF-kappa-B monocyte immunopathology.}}

### What the model explains

**One chaperone, no hot spot.** UNC93B1 has no enzymatic activity. Its function is to stabilize and traffic TLR3, TLR7, TLR8 and TLR9 (and to place TLR5 at the plasma membrane). Because that function is structural and distributed over 12 transmembrane helices, there is no pocket to disable, so every HSE-causing allele is a null anywhere in the sequence. Cryo-EM confirms the interaction surface is broad: "Both TLRs interact with the UNC93B1 amino-terminal six-helix bundle through their transmembrane and luminal juxtamembrane regions, but the complexes of TLR3 and TLR7 with UNC93B1 differ in their oligomerization state" ([PMID: 33432245](https://pubmed.ncbi.nlm.nih.gov/33432245/)).

**One cargo that matters.** The IRAK4 comparison and the TLR3-branch-only gene series together isolate TLR3 as the non-redundant cargo for HSV-1 in the CNS. That is why these children get isolated encephalitis and not broad viral susceptibility.

**One virus, one window.** The genotype is silent without HSV-1 and silent after the childhood primary-infection window closes. [PMID: 20236864](https://pubmed.ncbi.nlm.nih.gov/20236864/) describes the course: this disease "strikes only once in most patients, with almost no recorded cases of more than two bouts of this disease... the prognosis of patients with these three newly described PIDs tends to improve spontaneously with age."

**Two directions of the same gene.** Allele class picks the disease, confirmed independently in three species: human ClinVar plus the five lupus missense alleles, the mouse allele-class partition at p = 5.2e-06, and canine p.Pro480Thr causing lupus with nephritis. UNC93B1 sets a bidirectional rheostat on nucleic-acid sensing. Too little gives uncontrolled HSV-1 in the CNS; too much gives self-nucleic-acid-driven autoimmunity.

**Three stages of damage, three therapeutic answers.** The strongest practical inference the mechanism supports is that the stages have different drivers and need different drugs.

| Stage | Driver | Timing | Intervention that works | Evidence |
|---|---|---|---|---|
| 1. Viral | HSV-1 replication unopposed by IFN-I | Days | Aciclovir 10 mg/kg three times daily, 14-21 days | Mortality 14-19 percent on treatment, [PMID: 25956891](https://pubmed.ncbi.nlm.nih.gov/25956891/) |
| 2. Innate immunopathology | NF-kappa-B inflammatory monocytes | Days to weeks | NF-kappa-B inhibition (mouse only) | Surpassed aciclovir in IRF3 R278Q mouse, [PMID: 41065760](https://pubmed.ncbi.nlm.nih.gov/41065760/) |
| 3. Adaptive autoimmunity | Anti-NMDAR IgG | Weeks to months | Pulsed IV corticosteroid, IVIG or plasma exchange, then rituximab | Rituximab an independent predictor of better outcome, [PMID: 40780589](https://pubmed.ncbi.nlm.nih.gov/40780589/) |

<i class="fa-solid fa-lightbulb"></i> This table explains the treatment record. Aciclovir works because it addresses stage 1. Valaciclovir prolonged for 90 days failed (p = 0.72) because by the time it was given stage 1 was over. Dexamethasone failed (p = 0.76 in DexEnceph, no mortality benefit in 3,933 patients) because untargeted corticosteroid fits neither an NF-kappa-B monocyte program nor an antibody-mediated process. The agent that works on stage 3 is B-cell directed and given months later.

### Disease characteristics in brief

The template sections not covered above resolve as follows.

**Phenotypes.** `MONDO:0024563` carries exactly two HPO annotations in Monarch v3: `HP:0012302 (Encephalitis caused by Herpesvirus)` and `HP:0005353 (Recurrent herpes)`. Everything else is pathway-inferred from the TLR3, TBK1 and IRF3 entries and the case literature: `HP:0001250 (Seizure)`, `HP:0001289 (Confusional state)`, `HP:0001254 (Lethargy)`, `HP:0001269 (Hemiparesis)`, `HP:0001287 (Meningitis)`, `HP:0002353 (EEG abnormality)`, `HP:0200149 (Cerebrospinal fluid lymphocytosis)`, `HP:0002315 (Headache)`, `HP:0031179 (Nuchal rigidity)`, `HP:0001268 (Mental deterioration)`, `HP:0001249 (Intellectual disability)` and `HP:0002171 (Gliosis)`.

**Anatomy.** `UBERON:0000955 (brain)`, with `UBERON:0001871 (temporal lobe)`, `UBERON:0016525 (frontal lobe)`, `UBERON:0002421 (hippocampal formation)`, `UBERON:0002022 (insula)` and `UBERON:0000956 (cerebral cortex)`. In 66 HSE patients, MRI showed temporal lobe lesions in 93.8 percent, insula in 50 percent, frontal lobe in 34.4 percent, bilateral in 48.4 percent ([PMID: 38831304](https://pubmed.ncbi.nlm.nih.gov/38831304/)). Subcellular localization of the protein: `GO:0005783 (endoplasmic reticulum)`, `GO:0005789`, `GO:0005768`, `GO:0005764`, `GO:0000139 (Golgi membrane)` and `GO:0032009 (early phagosome)`.

**Temporal development.** Prodrome of days, acute encephalitis over days 1-21, early convalescence over weeks, an immune or autoimmune phase at weeks to months, and chronic sequelae lifelong. Recurrence of true viral HSE is uncommon in UNC93B1 deficiency and frequent in TLR3 deficiency, where 4 of 6 TLR3-deficient patients relapsed against 12 of 120 in the whole cohort ([PMID: 25339207](https://pubmed.ncbi.nlm.nih.gov/25339207/)).

**Diagnostics.** CSF HSV-1 PCR is confirmatory, with the 4-day false-negative window noted above. MRI shows T2/FLAIR hyperintensity in the medial temporal and inferior frontal lobes; an abnormal EEG independently predicted unfavourable outcome (OR 0.066, p < 0.001, [PMID: 42222536](https://pubmed.ncbi.nlm.nih.gov/42222536/)). A rapid flow-cytometric screen exists: [PMID: 17142536](https://pubmed.ncbi.nlm.nih.gov/17142536/) found "Impaired L-selectin shedding... with granulocytes from all of the UNC-93B-deficient patients on activation with agonists of Toll-like receptors 7 and 8." The NCBI Genetic Testing Registry lists 19 clinical tests covering UNC93B1, from single-gene sequencing through an 8-gene infection-induced encephalopathy panel, a 19-gene innate immunity panel, a 30-gene viral susceptibility panel, a 66-gene infection susceptibility panel, 275-857-gene inborn errors of immunity panels and exome-based tests of 652-4,054 targets. Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing do not apply.

**Prognosis.** Mortality 14-19 percent on aciclovir with sequelae in 45-60 percent of survivors at 1 year ([PMID: 25956891](https://pubmed.ncbi.nlm.nih.gov/25956891/)). In-hospital mortality for encephalitis rises with age: 3 percent under 65, 10 percent at 65-79, 18 percent at 80 and over (p < 0.001), with age 80 and over, coma on admission, CSF protein 0.8 g/L or higher and viral aetiology independently predicting 6-month mortality ([PMID: 36152225](https://pubmed.ncbi.nlm.nih.gov/36152225/)). Unfavourable outcome (mRS 3-6) at 3 months reached 175 of 236 ICU patients with HSV-1 ([PMID: 41826973](https://pubmed.ncbi.nlm.nih.gov/41826973/)).

**Prevention.** No HSV-1 vaccine is licensed, so primary prevention is unavailable; HSV-1 seroprevalence approaches universality (99.2 percent IgG in a 380-woman Ghanaian cohort, [PMID: 30086705](https://pubmed.ncbi.nlm.nih.gov/30086705/)). Secondary prevention is where the genotype earns its value: a known biallelic-null child should trigger a very low threshold for lumbar puncture and immediate empirical aciclovir. Cascade testing of siblings is appropriate at a 25 percent recurrence risk, with counselling stating the incomplete penetrance plainly. Population carrier screening is not justified at a predicted biallelic frequency of 1 in 1.2 million or lower with no available preventive intervention. No evidence supports long-term antiviral prophylaxis.

---

## Evidence base

### Human genetics and clinical description

| PMID | Contribution | Relation to findings |
|---|---|---|
| [16973841](https://pubmed.ncbi.nlm.nih.gov/16973841/) | Index report: "we elucidate a genetic etiology for HSE in two children with autosomal recessive deficiency in the intracellular protein UNC-93B, resulting in impaired cellular interferon-alpha/beta and -lambda antiviral responses" | Establishes the disease and the interferon mechanism, supports F1 and F3 |
| [17979850](https://pubmed.ncbi.nlm.nih.gov/17979850/) | The IRAK4 comparison; incomplete penetrance | Supports F6 (TLR3 non-redundancy) and F2 (penetrance gap) |
| [23622315](https://pubmed.ncbi.nlm.nih.gov/23622315/) | "The TLR3-UNC-93B-dependent production of IFN-α/β and IFN-λ is essential to confer protective immunity to HSV-1 in the central nervous system during the course of primary infection in childhood" | Supports the age window and the pathway requirement |
| [22105173](https://pubmed.ncbi.nlm.nih.gov/22105173/) | TRIF deficiency causes HSE; names the AR UNC-93B, AR/AD TLR3 and AD TRAF3 series | Supports F6, the 11-gene differential |
| [38869500](https://pubmed.ncbi.nlm.nih.gov/38869500/) | Five lupus-causing missense substitutions | The gain-of-function arm, supports F1 |
| [42900002](https://pubmed.ncbi.nlm.nih.gov/42900002/) | States both arms of the allelic series in one review | Direct support for F1 |
| [25339207](https://pubmed.ncbi.nlm.nih.gov/25339207/) | TLR3 deficiency in 6 of 120 HSE patients, relapse in 4 of 6 against 12 of 120 overall | Comparator for recurrence risk |
| [20236864](https://pubmed.ncbi.nlm.nih.gov/20236864/) | HSE in this class strikes once; prognosis improves with age | Supports the monophasic course and closing window |
| [21722947](https://pubmed.ncbi.nlm.nih.gov/21722947/) | NEMO hypomorph causes HSE through "impaired activation of both NF-κB and IRF-3" | Shows both TLR3 output branches contribute |

### Cell biology and mechanism

| PMID | Contribution | Relation to findings |
|---|---|---|
| [23103873](https://pubmed.ncbi.nlm.nih.gov/23103873/) | iPSC CNS cells: selective IFN failure in neurons and oligodendrocytes, rescue by IFN-alpha/beta and not IFN-lambda1, UNC93B1-TLR3 epistasis for poly(I:C) | The central mechanistic result, F3 |
| [29768176](https://pubmed.ncbi.nlm.nih.gov/29768176/) | Near-complete loss of TLR3 and TLR7 protein without UNC93B1 | Fixes step order: destabilization precedes trafficking failure |
| [18305481](https://pubmed.ncbi.nlm.nih.gov/18305481/) | In 3d dendritic cells neither TLR7 nor TLR9 exits the ER | The ER-exit step |
| [23426999](https://pubmed.ncbi.nlm.nih.gov/23426999/) | UNC93B1 controls COPII packaging and post-Golgi sorting; TLR9 needs AP-2, TLR7/11/12/13 use other routes | The vesicle step and cargo-specific routing |
| [31546247](https://pubmed.ncbi.nlm.nih.gov/31546247/) | Endosomal release of TLR9 and TLR3 from UNC93B1 is required for signalling | A checkpoint beyond delivery |
| [24778236](https://pubmed.ncbi.nlm.nih.gov/24778236/) | Trafficking "strictly depends on UNC93B1" and is abolished in 3d; UNC93B1 also required for TLR5 plasma-membrane localization | Establishes 3d as trafficking-dead, extends the cargo list |
| [33432245](https://pubmed.ncbi.nlm.nih.gov/33432245/) | Cryo-EM of TLR3-UNC93B1 and TLR7-UNC93B1 complexes | Structural basis for why nulls and not point mutants cause HSE |
| [41065760](https://pubmed.ncbi.nlm.nih.gov/41065760/) | IRF3 R278Q mouse: NF-kappa-B monocytes, NF-kappa-B inhibition surpassing aciclovir | Branch 9b of the causal chain, F8 |
| [34425410](https://pubmed.ncbi.nlm.nih.gov/34425410/) | "The study of human pluripotent stem cell (hPSC)-derived CNS-resident cells has unraveled known (i.e. TLR3-dependent IFN-α/β immunity) and new (i.e. snoRNA31-dependent or DBR1-dependent immunity) cell-intrinsic antiviral mechanisms operating in neurons" | Context for the iPSC approach |

### Mouse and canine genetics

| PMID | Contribution |
|---|---|
| [16415873](https://pubmed.ncbi.nlm.nih.gov/16415873/) | The 3d ENU allele: no TLR3/7/9 signalling, impaired cross-presentation, MCMV hypersusceptibility |
| [19574451](https://pubmed.ncbi.nlm.nih.gov/19574451/) | 3d suppresses IgG autoantibodies and rheumatoid factor in B6-Fas(lpr) and BXSB |
| [23589617](https://pubmed.ncbi.nlm.nih.gov/23589617/) | All pathogenic non-nuclear autoantibody specificities in Unc93b1-3d lupus-prone mice required nucleic-acid-sensing TLRs |
| [26457825](https://pubmed.ncbi.nlm.nih.gov/26457825/) | In the DNaseII model, RNA-reactive TLRs are required for autoantibody production and splenomegaly |
| [23290966](https://pubmed.ncbi.nlm.nih.gov/23290966/) | 3d susceptibility to *Toxoplasma gondii* runs through TLR11/TLR12, which humans lack |
| [31097594](https://pubmed.ncbi.nlm.nih.gov/31097594/) | Unc93b1 knockout reduces colitis severity in LRBA-deficient mice |
| [27458005](https://pubmed.ncbi.nlm.nih.gov/27458005/) | Unc93b1-3d or Tlr9 deficiency increases MYD88 L265P plasmablast accumulation in vivo |
| [23241879](https://pubmed.ncbi.nlm.nih.gov/23241879/) | TLR9-GFP mice: UNC93B1 expression level correlates tightly with TLR9 cleavage |
| [21966468](https://pubmed.ncbi.nlm.nih.gov/21966468/) | Ppargc1a/b activation in *S. aureus* sepsis is normal in 3d mice, so this metabolic arm is UNC93B1-independent |
| [32028618](https://pubmed.ncbi.nlm.nih.gov/32028618/) | Canine UNC93B1 c.1438C>A p.Pro480Thr causes ECLE; homozygous in 23 GSHPs and 1 Vizsla, absent from 845 controls |
| [37222157](https://pubmed.ncbi.nlm.nih.gov/37222157/) | ECLE dogs develop immune-complex membranous glomerulonephropathy resembling human class V lupus nephritis |

### Clinical outcomes, treatment and epidemiology

| PMID | Contribution |
|---|---|
| [25956891](https://pubmed.ncbi.nlm.nih.gov/25956891/) | Mortality 14-19 percent, sequelae 45-60 percent at 1 year; the negative valaciclovir result (p = 0.72) |
| [41579900](https://pubmed.ncbi.nlm.nih.gov/41579900/) | DexEnceph: adjusted difference 1.77 (95 percent CI -9.57 to 13.12) in WMS-IV auditory memory at 26 weeks |
| [42913452](https://pubmed.ncbi.nlm.nih.gov/42913452/) | 3,933 patients: early corticosteroid gave no mortality or functional benefit, longer stay, higher cost |
| [27497810](https://pubmed.ncbi.nlm.nih.gov/27497810/) | Post-HSE NMDAR autoimmunity costs cognitive recovery (median Mattis DRS gain 1.5 versus 10 points, p = 0.018) |
| [40780589](https://pubmed.ncbi.nlm.nih.gov/40780589/) | 78 studies, 225 patients: median age 7.25 years, 89.3 percent NMDAR-AbE, rituximab an independent predictor of better outcome, age-specific symptom profile |
| [36543183](https://pubmed.ncbi.nlm.nih.gov/36543183/) | 15 children, all improved on immunosuppression, no HSE relapse despite immunotherapy |
| [36087700](https://pubmed.ncbi.nlm.nih.gov/36087700/) | All AEaHSE patients positive for neuronal cell-surface or synaptic antibodies; earlier appearance carries greater risk |
| [34301820](https://pubmed.ncbi.nlm.nih.gov/34301820/) | Delphi consensus treatment for pediatric NMDAR encephalitis, including the rituximab and tocilizumab escalation |
| [28750305](https://pubmed.ncbi.nlm.nih.gov/28750305/) | Hippocampal sclerosis after viral encephalitis with NMDAR IgG, step-wise progression in 3 of 4 |
| [24014096](https://pubmed.ncbi.nlm.nih.gov/24014096/) | 7 of 20 pediatric HSVE patients relapsed; NMDAR antibodies common in those with chorea |
| [32132963](https://pubmed.ncbi.nlm.nih.gov/32132963/), [37091469](https://pubmed.ncbi.nlm.nih.gov/37091469/) | Individual cases of post-HSV anti-NMDAR encephalitis responding to immunotherapy |
| [41729763](https://pubmed.ncbi.nlm.nih.gov/41729763/) | HSV-1 encephalitis incidence 0.36 per 100,000 adults per year; aciclovir delay beyond 6 h adjusted RR 1.85 |
| [41974352](https://pubmed.ncbi.nlm.nih.gov/41974352/) | Infectious encephalitis 1.18 per 100,000 (95 percent CI 1.01-1.35); GCS below 12 adjusted RR 2.52, seizures 2.17 for ICU admission |
| [35167501](https://pubmed.ncbi.nlm.nih.gov/35167501/) | 4 percent early false-negative CSF PCR, adjusted OR 9.89 for poor outcome |
| [38831304](https://pubmed.ncbi.nlm.nih.gov/38831304/) | 66 patients: MRI distribution, 42.4 percent moderate-severe sequelae, aciclovir delay beyond 4 days predicts severe outcome |
| [38986001](https://pubmed.ncbi.nlm.nih.gov/38986001/) | 37 children: coma, hypotension and ventilation 48 h or longer predict disability; 14 versus 21 days of aciclovir not different in 22 children with negative day-14 PCR |
| [36152225](https://pubmed.ncbi.nlm.nih.gov/36152225/) | Age-stratified encephalitis mortality 3, 10 and 18 percent; CSF protein 0.8 g/L or higher predicts 6-month mortality |
| [42870344](https://pubmed.ncbi.nlm.nih.gov/42870344/), [32315818](https://pubmed.ncbi.nlm.nih.gov/32315818/) | Guideline non-compliance in children and adults: empirical aciclovir and repeat PCR both underused |
| [42222536](https://pubmed.ncbi.nlm.nih.gov/42222536/) | CSF mNGS phenotypes for HSV-1, HSV-2, VZV, EBV, HHV-7; abnormal EEG OR 0.066 |
| [41826973](https://pubmed.ncbi.nlm.nih.gov/41826973/) | HSV-2 is 6 percent of ICU HSE; unfavourable outcome 74.2 percent in HSV-1 |
| [17142536](https://pubmed.ncbi.nlm.nih.gov/17142536/) | L-selectin shedding flow assay detects UNC-93B deficiency through TLR7 and TLR8 agonists |
| [31654372](https://pubmed.ncbi.nlm.nih.gov/31654372/) | CSF mNGS as diagnostic and semi-quantitative treatment-response assay (HSV-1 reads 4,290 to zero) |
| [37379780](https://pubmed.ncbi.nlm.nih.gov/37379780/), [38678161](https://pubmed.ncbi.nlm.nih.gov/38678161/) | Neonatal HSV CNS disease incidence and transmission routes |
| [30086705](https://pubmed.ncbi.nlm.nih.gov/30086705/), [15115626](https://pubmed.ncbi.nlm.nih.gov/15115626/) | HSV-1 and HSV-2 seroprevalence, establishing near-universal exposure |
| [36929167](https://pubmed.ncbi.nlm.nih.gov/36929167/) | Viral meningitis incidence 4.7 per 100,000; early antivirals not associated with improved outcome in HSV-2 or VZV meningitis |
| [42797777](https://pubmed.ncbi.nlm.nih.gov/42797777/) | PDSTP plus aciclovir gave 100 percent survival in HSV-1-infected mice with reduced brain titres (p < 0.001) |
| [41287708](https://pubmed.ncbi.nlm.nih.gov/41287708/) | Decompressive craniectomy for refractory intracranial pressure in pediatric HSE, Glasgow Outcome Scale 5 at 3 months |
| [41953497](https://pubmed.ncbi.nlm.nih.gov/41953497/), [41163633](https://pubmed.ncbi.nlm.nih.gov/41163633/) | Imaging selection and differential diagnosis of encephalitis |

### <i class="fa-solid fa-scale-balanced"></i> Papers that complicate the findings

[PMID: 23290966](https://pubmed.ncbi.nlm.nih.gov/23290966/) limits the mouse model. The 3d susceptibility to *Toxoplasma gondii* runs through TLR11 and TLR12 heterodimers, and humans lack functional TLR11 and TLR12 genes. The mouse infection phenotype is therefore broader than the human one for reasons specific to the mouse TLR repertoire, so the 3d mouse cannot be used to argue about the breadth of human susceptibility.

[PMID: 17142536](https://pubmed.ncbi.nlm.nih.gov/17142536/) is the available rapid diagnostic assay for UNC93B1 deficiency, and it discriminates through TLR7 and TLR8 agonists. It detects the molecular lesion through the cargoes that the mechanism says are redundant for the disease, so a positive result confirms the chaperone defect while reporting nothing about the TLR3 limb that causes the encephalitis.

[PMID: 25339207](https://pubmed.ncbi.nlm.nih.gov/25339207/) and [PMID: 20236864](https://pubmed.ncbi.nlm.nih.gov/20236864/) appear to conflict on recurrence, with 4 of 6 TLR3-deficient patients relapsing against a general statement that this disease strikes once. They are reconciled by gene: TLR3 deficiency carries a high relapse risk; UNC93B1 deficiency has not been shown to.

---

## Supported and refuted hypotheses

### Supported

<i class="fa-solid fa-circle-check"></i> **H1. UNC93B1 carries two opposite allelic series, partitioned by allele class.** Human: 11 of 11 P/LP HSE alleles are nulls, 0 are missense, while all 5 lupus alleles are missense. Mouse: autoimmune plus organ-pathology terms 0 of 18 LOF against 32 of 56 GOF, Fisher exact p = 5.2e-06, odds ratio 0.02 (95 percent CI 0.00-0.35); antiviral terms 7 of 18 against 3 of 56, p = 0.0013, odds ratio 11.2. Dog: p.Pro480Thr causes lupus and nephritis, not encephalitis.

<i class="fa-solid fa-circle-check"></i> **H2. TLR3 is the non-redundant UNC93B1 cargo for HSV-1 in the CNS.** IRAK4-deficient patients, unresponsive through TLR7, TLR8 and TLR9, resist HSV-1 normally. Isolated TLR3 deficiency and deficiency of TICAM1, TRAF3, TBK1 and IRF3, all exclusively in the TLR3 branch, each cause HSE. UNC93B1 and TLR3 are epistatic for poly(I:C) responses in all four iPSC CNS lineages.

<i class="fa-solid fa-circle-check"></i> **H3. The disease is a cell-type-restricted failure of cell-intrinsic immunity.** Neurons and oligodendrocytes fail to induce IFN-beta and IFN-lambda1 and are much more susceptible to HSV-1; neural stem cells and astrocytes are not affected. Rescue by IFN-alpha or IFN-beta and not IFN-lambda1 identifies the effector cytokine.

<i class="fa-solid fa-circle-check"></i> **H4. Penetrance is incomplete, and the population-genetic arithmetic quantifies the gap.** Predicted biallelic null frequency 1 in 1.22 million (1 in 9.5 million excluding the dominant splice-donor deletion), zero homozygous pLoF individuals in gnomAD v4, roughly ten reported patients worldwide.

### Refuted

<i class="fa-solid fa-circle-xmark"></i> **H5. Prolonged antiviral therapy after the acute phase improves outcome.** Ninety days of oral valaciclovir after a standard IV aciclovir course gave 85.7 percent (34 of 40) against 90.2 percent (42 of 47) with no or mild impairment at 12 months, p = 0.72 (NCT00031486). The negative result localises the residual damage outside the viral replication phase.

<i class="fa-solid fa-circle-xmark"></i> **H6. Adjunct corticosteroid improves outcome in HSE.** Refuted twice. DexEnceph randomised phase 3: adjusted difference 1.77 (95 percent CI -9.57 to 13.12), p = 0.76. Japanese national cohort of 3,933 patients: in-hospital mortality 4.2 against 3.2 percent (difference 1.0 percent, 95 percent CI -0.6 to 2.1), with longer stay and higher cost.

<i class="fa-solid fa-circle-xmark"></i> **H7. A naturally occurring animal model of IIAE1 exists.** OMIA returns no UNC93B1 encephalitis phene in any species. The only natural UNC93B1 disease outside humans is canine exfoliative cutaneous lupus erythematosus, which models the opposite arm.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Patient numbers.** Roughly ten UNC93B1-deficient HSE patients have been reported worldwide. Every statement here about clinical course, sequelae, recurrence risk and treatment response for this genotype specifically is extrapolated from unselected HSE cohorts. No randomised evidence exists in genotyped patients, and at this frequency none can realistically be generated.

<i class="fa-solid fa-triangle-exclamation"></i> **The phenotype annotation is nearly empty.** `MONDO:0024563` carries two HPO terms. Every other phenotype in this report is pathway-inferred from the TLR3, TBK1 and IRF3 entries plus case reports. This blocks phenotype-driven computational methods for this disease, including semantic-similarity variant prioritisation and cross-species phenolog matching.

<i class="fa-solid fa-triangle-exclamation"></i> **The NF-kappa-B immunopathology branch is inferred.** The evidence is the IRF3 R278Q mouse with its matched patient iPSC CNS cells. UNC93B1 sits upstream of IRF3 in the same cascade, which makes the inference reasonable, but nobody has shown the inflammatory monocyte program in a UNC93B1-deficient brain.

<i class="fa-solid fa-triangle-exclamation"></i> **The carrier-frequency estimate depends on one unvalidated variant.** A single large splice-donor deletion contributes 64 percent of the cumulative pLoF frequency. If it is not a true null, the predicted biallelic frequency drops eightfold, from 1 in 1.22 million to 1 in 9.5 million. No functional validation of that allele has been published.

<i class="fa-solid fa-triangle-exclamation"></i> **No modifier, epigenetic or omics data exist.** There is no modifier locus, no methylation or chromatin study, no transcriptomic, proteomic, metabolomic or lipidomic profile of UNC93B1-deficient human CNS tissue, no spatial transcriptomics and no CRISPR or RNAi screen addressing this disease. Those template sections are empty because the studies have not been done.

<i class="fa-solid fa-circle-question"></i> **An open question with a testable answer.** UNC93B1 loss also removes TLR7 and TLR9 input into B cells, the same axis that drives anti-nucleic-acid autoantibody production in the gain-of-function alleles. Whether UNC93B1-null children have a different post-HSE anti-NMDAR autoimmunity risk from the general HSE population is unknown.

<i class="fa-solid fa-triangle-exclamation"></i> **Ontology coverage.** Where no identifier was looked up during this investigation, none is given, following the instruction to leave a concept unlabelled rather than guess. This applies to VBO breed terms and to several intervention concepts. The MP identifiers cited for the mouse analysis come from the Alliance query; MP sits outside the permitted ontology list and they are given as plain identifiers rather than as report CURIEs.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Test the NF-kappa-B branch directly in UNC93B1-deficient cells.** Infect patient iPSC-derived neurons, oligodendrocytes and microglia with HSV-1 and profile by single-cell RNA-seq, looking for the NF-kappa-B-enriched inflammatory signature reported in the IRF3 R278Q mouse. This converts step 9b from inferred to demonstrated, or refutes it. Patient iPSC lines already exist, so the experiment is immediately feasible.

<i class="fa-solid fa-flask"></i> **2. Challenge the *Unc93b1^3d* mouse with intranasal HSV-1 and test NF-kappa-B inhibition against aciclovir head to head.** The IRF3 experiment was done at one node of the cascade. Repeating it at the chaperone node tests whether the two-stage model generalises across the pathway or is specific to IRF3.

<i class="fa-solid fa-vial"></i> **3. Functionally validate the splice-donor deletion 11-67993619-GGGGCTAAGG...-G.** A minigene assay or RNA-seq of carrier cells would settle whether the carrier frequency is 1 in 553 or 1 in 1,543. This single allele determines whether the penetrance gap is eightfold larger or smaller than currently estimated.

<i class="fa-solid fa-dna"></i> **4. Deep-phenotype the reported patients and submit HPO annotations for MONDO:0024563.** Two terms cannot support any computational use of this disease entry. A coordinated retrospective phenotyping by the groups that described the ten patients would fix this at low cost and would make the entry usable for variant prioritisation.

<i class="fa-solid fa-microscope"></i> **5. Test NMDAR IgG retrospectively in genotyped HSE patients.** Ask whether TLR3-pathway-deficient patients differ from genetically unexplained HSE patients in post-HSE autoimmunity rate. The 120-patient HSE series that yielded the TLR3-deficient patients is the obvious cohort, and the question needs only stored serum.

<i class="fa-solid fa-pills"></i> **6. Trial targeted immunomodulation in HSE, not more corticosteroid.** The DexEnceph authors call for "more targeted immunomodulatory approaches in HSV encephalitis" and the mouse data name NF-kappa-B. A phase 2 trial of an NF-kappa-B-directed or monocyte-directed agent added to aciclovir, using the WMS-IV auditory memory index at 26 weeks and the existing DexEnceph trial infrastructure, is the concrete next clinical step. It would run in unselected HSE, because that is where the patients are.

<i class="fa-solid fa-arrow-right"></i> **7. Close two care gaps that need no new research.** Empirical aciclovir reaches only 53-57 percent of children meeting criteria and about two-thirds of adults, and an initially negative CSF HSV PCR is repeated in only 14.2 percent of cases despite a 4 percent early false-negative rate carrying an adjusted odds ratio of 9.89 for poor outcome. Fixing those two behaviours would improve outcomes for more patients than any experiment above.


## Artifacts

- [OpenScientist final report](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](UNC93B1-Related_Herpes_Simplex_Encephalitis-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 62 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 62 |
| On topic | 17 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23426999` *(abstract only)*: "In dendritic cells of 3d mice, which express an UNC93B1 missense mutant (H412R) incapable of TLR binding, neither TLR7 nor TLR9 exits the ER."
  - closest text in source: "TLR9 requires UNC93B1-mediated recruitment of adaptor protein complex 2 (AP-2) for delivery to endolysosomes while TLR7, TLR11, TLR12, and TLR13 utilize alternative trafficking pathways"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:21966468` (1 mention) - A toll-like receptor 2 pathway regulates the Ppargc1a/b metabolic co-activators in mice with Staphylococcal aureus sepsis.
  - shared terms: none

Weighed against this report's own most characteristic terms: `patient`, `unc93b1`, `class`, `hse`, `encephalitis`, `hsv-1`, `fa-solid`, `tlr3`, `percent`, `disease`, `mouse`, `allele`, `tlr7`, `human`, `cell`, `irf3`, `aciclovir`, `antiviral`, `clinical`, `deficiency`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 81 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 39 |
| Terms whose name was checked | 36 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0012302` (1 mention) - the report calls it "Encephalitis caused by Herpesvirus"; HP calls it **HSV encephalitis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001289` (1 mention) - the report calls it "Confusional state"; HP calls it **Confusion**
- `HP:0200149` (1 mention) - the report calls it "Cerebrospinal fluid lymphocytosis"; HP calls it **CSF lymphocytic pleiocytosis**, and lists "CSF lymphocytosis" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610551` (4 mentions)
- `MGI:1859307` (1 mention), reported as "Unc93b1"
- `MGI:3619211` (1 mention)
- `MP:0020916` (1 mention)
- `MP:0002412` (1 mention)
- `MP:0008548` (1 mention)
- `MP:0001836` (1 mention)
- `MP:0005041` (1 mention)
- `MP:0002455` (1 mention)
- `MP:0008670` (1 mention)
- `MP:0008706` (1 mention)
- `MP:0002743` (1 mention)
- `MP:0004794` (1 mention)
- `MP:0004762` (1 mention)
- `MP:0003725` (1 mention)
- `MP:0008500` (1 mention)
- `MP:0008501` (1 mention)
- `MP:0011353` (1 mention)
- `OMIA:001609` (1 mention)
- `OMIM:613002` (1 mention)
- `OMIM:614850` (1 mention)
- `OMIM:614849` (1 mention)
- `OMIM:617900` (1 mention)
- `OMIM:616532` (1 mention)
- `OMIM:619396` (1 mention)
- `OMIM:619441` (1 mention)
- `OMIM:618426` (1 mention)
- `OMIM:620461` (1 mention)
- `OMIM:614212` (1 mention)
- `MEDGEN:413772` (1 mention)
- `UMLS:C2750180` (1 mention)
- `ORPHA:1930` (1 mention)
- `MESH:D020803` (1 mention)
- `GARD:0006649` (1 mention)
- `ICD10CM:A85` (1 mention)
- `ICD9:323` (1 mention)
- `MESH:D004660` (1 mention)
- `SCTID:45170000` (1 mention)
- `MedDRA:10014581` (1 mention)