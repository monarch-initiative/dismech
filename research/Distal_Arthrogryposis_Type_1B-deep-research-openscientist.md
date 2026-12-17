---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T01:49:14.616246'
end_time: '2026-12-05T02:35:30.040324'
duration_seconds: 2775.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 1B
  mondo_id: MONDO:0013698
  category: Mendelian
  causal_genes: MYBPC1
  omim_id: OMIM:614335
  synonyms: DA1B; MYBPC1-related distal arthrogryposis type 1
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
provider_job_id: 75dc883e-95d0-4c2b-8b9b-d9d0eb207f71
provider_job_url: https://www.openscientist.io/job/75dc883e-95d0-4c2b-8b9b-d9d0eb207f71
run_metadata:
  job_id: 75dc883e-95d0-4c2b-8b9b-d9d0eb207f71
citation_count: 42
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 33
  quotes_valid: 32
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25679999
  relevance_assessed: 42
  on_topic: 17
  off_topic: 2
  off_topic_references:
  - PMID:42014259
  - PMID:42713086
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 73
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0013698
    reported_labels:
    - MONDO
    ontology_label: arthrogryposis, distal, type 1B
  - term_id: DOID:0111598
    reported_labels:
    - DOID
    ontology_label: distal arthrogryposis type 1B
  - term_id: NCIT:C15271
    reported_labels:
    - 'PMID: 41821200'
    - 'PMID: 42951736'
    - 'PMID: 42939945'
    ontology_label: Liver Transplantation
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - ORPHA
  - GARD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 20
artifact_sources:
  openscientist_artifacts_zip: 20
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_mybpc1_clinvar_missense.csv
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_clinvar_missense.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mybpc1 clinvar missense
- filename: provenance_mybpc1_gnomad_v4.csv
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_gnomad_v4.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mybpc1 gnomad v4
- filename: provenance_mybpc1_mmotif_conservation.csv
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_mmotif_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist mybpc1 mmotif conservation
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 1B
- **MONDO ID:** MONDO:0013698 (if available)
- **Causal gene(s):** MYBPC1
- **OMIM:** OMIM:614335
- **Synonyms:** DA1B; MYBPC1-related distal arthrogryposis type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 1B** covering all of the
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

# Distal arthrogryposis type 1B (MONDO:0013698, OMIM:614335, MYBPC1)

## Summary

Distal arthrogryposis type 1B is caused by heterozygous germline missense variants in **MYBPC1** (HGNC:7549, NCBIGene:4604, 12q23.2), the gene encoding slow skeletal myosin binding protein-C (sMyBP-C, UniProt Q00872). The disease is a congenital, non-progressive contracture disorder confined to the hands and feet, with no facial involvement, no weakness and normal creatine kinase. Gurnett and colleagues identified the gene by linkage in a five-generation family (multipoint LODmax 3.27) and reported the two established alleles, c.706T>C p.(Trp236Arg) and c.2566T>C p.(Tyr856His), with an MYBPC1 detection rate of 2 of 15 distal arthrogryposis families ([PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/)).

Five iterations of computational analysis over ClinVar, gnomAD v4, UniProt, HPO, GTEx v8, IMPC, MONDO and ClinicalTrials.gov produced 11 recorded findings. Three of them define the mechanism. Pathogenic missense alleles cluster in the N-terminal M-motif, the regulatory linker between Ig domains C1 and C2 that binds the myosin S2 subfragment: 8 of 12 ClinVar pathogenic or likely pathogenic missense alleles fall in residues 170 to 275, which is 9.1% of the 1171-residue protein (Fisher OR 30.9, p = 4.9e-07). That clustering is not explained by regional population constraint: gnomAD v4 missense density in the M-motif is 1.094 per residue against 1.274 per residue elsewhere, a 14% difference with Poisson rate test p = 0.095. It is explained by constraint at individual positions: 9 of the 10 disease residues are invariant across 10 vertebrate MYBPC1 orthologues and across the human paralogues MYBPC2 and MYBPC3, where only 10.4% of other M-motif columns are (Fisher OR 77.4, p = 2.6e-07).

The mechanism is a dominant negative or gain-of-myosin-binding effect of a mutant protein that is made and incorporated into the slow-twitch sarcomere. Haploinsufficiency is excluded on two independent lines: IMPC shows Mybpc1 homozygous nulls die before weaning with complete penetrance while heterozygous nulls have no phenotype, and gnomAD v4 carries 133 predicted loss-of-function alleles at a combined allele count of 329 with one homozygote. Only a heterozygous missense knock-in (E248K) reproduces disease in mouse ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)). In vitro, the two DA1B alleles abolish the actomyosin regulatory function of a protein that remains present ([PMID: 23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/)), and in zebrafish both act dominant-negatively ([PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/)).

---

## Key findings

### F001. Pathogenic MYBPC1 missense variants cluster in the N-terminal M-motif

<i class="fa-solid fa-dna"></i> Analysis of all 527 ClinVar MYBPC1 records (retrieved 2026-12-05 via NCBI E-utilities) gave 242 unique missense variants with an unambiguous NM_002465.4 protein position: 12 pathogenic or likely pathogenic (P/LP), 199 VUS, 16 benign or likely benign, 15 conflicting or unclassified. Domain boundaries came from UniProt Q00872 converted to NP_002456.2 numbering, with a verified offset of +25 residues up to UniProt position 780 and +7 beyond. W236, Y247, E248, L259, L263, L266-R268, K312, E359 and Y856 were each checked against the RefSeq sequence.

The M-motif (NP_002456.2 residues 170 to 275, 106 aa, 9.1% of the protein) contains 8 of 12 P/LP missense variants (67%) against 14 of 230 non-P/LP missense variants (6.1%). Fisher exact OR 30.9, p = 4.9e-07; binomial test against the 9.1% length expectation p = 1.6e-06. Narrowing to the 41-residue window 230 to 270 (3.5% of the protein) still captures the same 8 alleles, binomial p = 9.85e-10.

The eight M-motif P/LP alleles are W236R, Y247H, E248K, L259P, R260H, L263P, L263R and R265G. The four outside are K312R (C2 Ig), V418G (C3 Ig), V560L (C5 Ig) and Y856H (C8 Ig). Only 23 of 527 ClinVar MYBPC1 records are P/LP overall, and 6 of those are large chromosome 12 copy-number gains rather than MYBPC1-specific alleles.

{{figure:plot_1.png|caption=ClinVar MYBPC1 missense variants mapped onto the sMyBP-C domain architecture. Pathogenic and likely pathogenic alleles concentrate in the 106-residue M-motif (residues 170 to 275), which holds 8 of 12 P/LP missense variants in 9.1% of the protein (Fisher OR 30.9, p = 4.9e-07).}}

The two original DA1B alleles sit on opposite sides of this divide. W236R is inside the M-motif, while Y856H is in the C8 Ig domain, so a second C-terminal route to the DA1B phenotype exists through thick-filament anchoring. The high VUS fraction (199 of 242 missense = 82%) means a clinical MYBPC1 variant outside the M-motif usually cannot be classified on position alone.

<i class="fa-solid fa-book-open"></i> An independent review states the same conclusion from the literature side: "Advances in genetic sequencing have led to the identification of multiple pathogenic MYBPC1 variants, particularly within the N-terminal M-motif, highlighting this region as a functional hotspot" ([PMID: 42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/)).

### F006. The hotspot is not explained by regional missense constraint

<i class="fa-solid fa-circle-xmark"></i> A gnomAD v4 query of all 6,426 MYBPC1 variants tested the hypothesis that the M-motif is a regionally constrained segment. The hypothesis is rejected. Missense density in residues 170 to 275 is 1.094 per residue against 1.274 per residue in the rest of the protein, a 14% reduction that is not significant (Poisson rate test p = 0.095). For the 41-residue window 230 to 270 the figures are 1.049 against 1.265 per residue, p = 0.19. Rare missense variants accumulate in the M-motif at close to the gene-wide rate.

{{figure:plot_2.png|caption=gnomAD v4 missense variant density across MYBPC1. The M-motif shows 1.094 variants per residue against 1.274 per residue in the rest of the protein (Poisson rate test p = 0.095), so the pathogenic hotspot is not a region-wide intolerant segment.}}

{{figure:plot_3.png|caption=Per-domain gnomAD v4 missense density plotted against pathogenic variant load for each sMyBP-C domain. Population missense density spans 1.044 (C2) to 1.705 (C10) per residue with the M-motif unremarkable in that range, while pathogenic alleles concentrate in the M-motif alone.}}

The same query established the allele frequencies. Of 15 reported MYBPC1 disease alleles checked (W236R, Y856H, Y247H, E248K, L259P, L263R, L263P, R260H, R265G, K312R, P319L, E359K, E286K, V560L, V418G), only p.Trp236Arg (c.706T>C, 12-101642459-T-C) is present, at allele count 1 of 152,230 (AF 6.6e-06, 0 homozygotes). The other 14 are absent. 133 predicted loss-of-function variants are present with total allele count 329 and a single homozygote (maximum AF 8.8e-05), giving an approximate LCCS4 heterozygous carrier frequency on the order of 1 in 1,000 outside founder populations.

<i class="fa-solid fa-lightbulb"></i> The consequence for variant interpretation is that M-motif location alone is weak evidence, at most PM1 level, and must be combined with segregation, de novo status or a functional binding assay.

### F007. The hotspot residues are fixed since before the MyBP-C gene family triplicated

Smith-Waterman alignment of the human sMyBP-C M-motif (NP_002456.2 residues 170 to 275; UniProt Q00872 145 to 250) against MYBPC1 orthologues from 9 non-human vertebrates (mouse A0ACP0FB56, rat A0A0G2JUE5, cow A0AAA9S250, pig A0A8D1IV52, dog A0A8I3NJA2, opossum A0A5F8GEI4, anole A0A803SP25, Xenopus A0A6I8RTN4, zebrafish A0AC58J6F6) and against human MYBPC2 (Q14324) and MYBPC3 (Q14896). M-motif identity to human falls from 95.3% (mouse, rat) to 78.3% (zebrafish) and to 42.5% (MYBPC2) and 32.1% (MYBPC3).

All 10 interrogated disease positions (W236, Y247, E248, L259, R260, L263, R265, and the duplicated L266-K267-R268) carry the human residue in every one of the 10 MYBPC1 orthologues. 9 of 10 (all but R268) also carry it in both paralogues. Background invariance among the other 96 M-motif columns is 61.5% across orthologues and 10.4% across orthologues plus paralogues.

| Comparison | Hotspot invariant | Background invariant | Fisher OR | p |
|---|---|---|---|---|
| 10 MYBPC1 orthologues only | 10/10 | 59/96 (61.5%) | 5.64 | 0.068 |
| Orthologues plus MYBPC2 and MYBPC3 | 9/10 | 10/96 (10.4%) | 77.4 | 2.6e-07 |

{{figure:plot_5.png|caption=Conservation of MYBPC1 M-motif columns across 10 vertebrate orthologues and the MYBPC2 and MYBPC3 paralogues. Nine of ten disease positions remain invariant in the deep paralogue comparison, where only 10.4% of other M-motif columns do (Fisher OR 77.4, p = 2.6e-07).}}

The shallow orthologue comparison cannot separate hotspot from background because two thirds of the M-motif is already invariant across vertebrates. The deep paralogue comparison can: MYBPC1, MYBPC2 and MYBPC3 diverged before the vertebrate radiation and retain only 32-43% M-motif identity, so the columns still shared by all three are the ones under the strongest functional constraint. Nine of the ten disease positions sit in that 10% minority.

<i class="fa-solid fa-lightbulb"></i> F006 and F007 together give the shape of the mechanism. The M-motif is a small set of individually intolerant positions inside a segment of ordinary overall tolerance. That fits gain of binding or a dominant negative effect confined to specific substitutions and argues against regional haploinsufficiency.

### F002. MYBPC1 produces a dose- and position-dependent allelic series

| Phenotype | OMIM | MONDO | Inheritance | Variant class | Reference |
|---|---|---|---|---|---|
| Distal arthrogryposis 1B | 614335 | MONDO:0013698 | AD | missense W236R, Y856H | [PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/) |
| Congenital myopathy 16 with tremor (MYOTREM) | 618524 | MONDO:0032797 | AD | M-motif missense Y247H, E248K, L259P, L263R, L263P, R260H, R265G, and the duplication c.795_803dup p.(Leu266_Arg268dup) | [PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/), [PMID: 31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/), [PMID: 42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/) |
| Lethal congenital contracture syndrome 4 (LCCS4) | 614915 | MONDO:0013965 | AR | biallelic truncating, founder stop in Bedouin tribes | [PMID: 22610851](https://pubmed.ncbi.nlm.nih.gov/22610851/) |
| Milder recessive AMC | within the LCCS4 locus | - | AR | homozygous c.556G>A p.(Glu286Lys), Israeli-Druze | [PMID: 26661508](https://pubmed.ncbi.nlm.nih.gov/26661508/) |
| DA2-like Chinese pedigrees | - | - | AD | C2 Ig domain c.1075G>A p.(Glu359Lys), c.956C>T p.(Pro319Leu), one by germline mosaicism | [PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/) |

Markus and colleagues state the dose dependence directly: "A dominant missense mutation in MYBPC1 was previously shown to cause mild distal arthrogryposis. We now show that a recessive mutation abrogating all functional domains in the same gene leads to LCCS" ([PMID: 22610851](https://pubmed.ncbi.nlm.nih.gov/22610851/)). Shashi and colleagues separate the tremor phenotype from DA1B: "Collectively, our data substantiate that damaging variants in MYBPC1 are associated with a new form of an early-onset myopathy with tremor, which is a defining and consistent characteristic in all affected individuals, with no contractures" ([PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/)).

<i class="fa-solid fa-circle-question"></i> Which of DA1B and MYOTREM a given M-motif allele produces is not predictable from position. W236R, L259P and L263R lie within 30 residues of each other, and the first causes contractures while the latter two cause tremor without contractures. About 20 MYBPC1 tremor-myopathy cases are published as of 2026 ([PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)).

{{figure:plot_7.png|caption=The MYBPC1 allelic series mapped onto the sMyBP-C domain architecture. DA1B alleles (W236R, P319L, E359K, Y856H) are shown above the protein and MYOTREM alleles (Y247H, E248K, L259P, R260H, L263P, L263R, R265G, L266_R268dup) below it, with the M-motif marked in red.}}

### F009. The three MYBPC1 disorders have almost disjoint HPO profiles

HPO annotation sets retrieved from ontology.jax.org on 2026-12-05. Pairwise Jaccard similarity after removing inheritance terms: DA1B against MYOTREM 0.000 (0 of 22 terms shared), DA1B against LCCS4 0.083 (only HP:0005684 shared), MYOTREM against LCCS4 0.050 (only HP:0001371 shared).

{{figure:plot_6.png|caption=HPO phenotype profiles with frequencies for the three MYBPC1 OMIM phenotypes and the ORPHA:1146 parent entity. DA1B and MYOTREM share no annotated term (Jaccard 0.000) despite arising from missense variants in the same protein region.}}

The clinical boundary between the three disorders is sharp at the level of curated terms. DA1B is a structural-deformity phenotype: feet and hands fixed in abnormal position at birth, no annotated weakness, no tremor, no respiratory compromise, normal CK. MYOTREM adds a 10-11 Hz myogenic tremor and generalised weakness with axial involvement. LCCS4 adds respiratory insufficiency and muscle atrophy and is lethal.

<i class="fa-solid fa-triangle-exclamation"></i> The DA1B annotation rests on 8 terms from a single 12-member kindred, so the frequency estimates (talipes 75%, hand contracture 42%, rocker bottom foot 25%) are provisional.

### F004. MYBPC1 is skeletal-muscle restricted, which explains the absence of cardiac involvement

GTEx v8 median expression across 54 tissues (queried 2026-12-05): skeletal muscle 3635.5 TPM, prostate 54.5 TPM (67-fold lower), substantia nigra 28.0 TPM, remaining brain regions 12-19 TPM, median across all 54 tissues 0.83 TPM. Skeletal muscle accounts for 93.5% of the summed median TPM.

{{figure:plot_4.png|caption=MYBPC1 expression across 54 GTEx v8 tissues. Skeletal muscle at 3635.5 TPM accounts for 93.5% of the summed median expression, with the next tissue (prostate, 54.5 TPM) 67-fold lower.}}

gnomAD v4 gene-level constraint for ENSG00000196091: pLI 0.9999, LoF observed/expected 0.353 (52 observed against 147.1 expected, 90% CI 0.283-0.445, LOEUF 0.445, lof_z 6.65); missense o/e 0.853 (1228 against 1440.3, mis_z 2.39); syn_z -0.03, which confirms the model is calibrated. The gene is strongly loss-of-function constrained and only modestly missense constrained, which fits a protein whose total dose matters while most individual residues tolerate substitution.

sMyBP-C is confined to skeletal muscle, mainly slow (type I) fibres, while the cardiac paralogue MYBPC3 covers the heart. DA1B, MYOTREM and LCCS4 are therefore musculoskeletal and respiratory with no reported cardiomyopathy, in contrast to MYBPC3 disease.

### F010. The mouse dosage series rules out haploinsufficiency

IMPC data for Mybpc1-em1(IMPC)Bay queried 2026-12-05.

| Genotype | Readout | Result |
|---|---|---|
| Homozygous null | MP:0011100 preweaning lethality, Viability Primary Screen | complete penetrance, p = 0, effect size 1.0, male, female and combined |
| Homozygous null | Gross Morphology Embryo E18.5 (limb morphology, exencephaly, microcephaly, pallor, placenta size and development) | all p = 1.0 |
| Heterozygous null | Echocardiography LVAWs / LVPWs / LVIDd / LVAWd | p = 0.42 / 0.54 / 0.76 / 0.62 |
| Heterozygous null | E18.5 limb morphology | p = 1.0 |
| Heterozygous E248K knock-in | myopathy, tremor, skeletal deformity | reproduces human disease ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)) |

An independent gene-edited series agrees on the null: "Mybpc1 knockout mice exhibited early postnatal lethality and impaired skeletal muscle formation and structure, skeletal deformity, and respiratory failure" ([PMID: 38076858](https://pubmed.ncbi.nlm.nih.gov/38076858/)).

<i class="fa-solid fa-circle-check"></i> Complete loss of sMyBP-C is lethal in mouse after birth, mirroring human LCCS4. One functional null allele produces no mouse phenotype, and human heterozygous loss-of-function variants sit in gnomAD at a combined allele count of 329 with one homozygote. DA1B cannot be a haploinsufficiency disease. It requires a mutant protein that is made, incorporated into the sarcomere and misbehaves there.

The normal E18.5 limb morphology in null homozygotes also places the critical period after mid-gestation structural patterning. The lesion acts through reduced or disordered fetal muscle contraction in late gestation, not through a limb field defect.

ClinicalTrials.gov API v2 queried 2026-12-05 returns 0 registered studies for MYBPC1, 21 for arthrogryposis and 7 for distal arthrogryposis, all device, rehabilitation, imaging or quality-of-life studies. There is no disease-modifying pharmacological, gene or RNA therapy trial for any distal arthrogryposis.

---

## Mechanistic model

### Causal chain

1. A heterozygous germline missense variant arises in MYBPC1, in almost all cases within the M-motif (NP_002456.2 residues 170 to 275), for example c.706T>C p.(Trp236Arg). **Leads to** one allele encoding full-length sMyBP-C carrying a single substituted residue. Demonstrated, human clinical ([PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/)).
2. The mutant transcript escapes nonsense-mediated decay because it is missense, and the protein is translated and incorporated into the sarcomere alongside wild-type protein. **Results in** roughly half the sMyBP-C molecules in the C-zone of each A-band carrying the defect. Inferred for DA1B specifically; demonstrated for the E248K knock-in mouse ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)).
3. The substituted residue sits on the M-motif surface that contacts the myosin S2 subfragment. **Leads to** altered affinity of the N-terminus for myosin: markedly increased for Y247H and E248K ([PMID: 31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/)) and for the LKR duplication ([PMID: 42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/)), decreased for L259P and L263R ([PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/)). Demonstrated, in vitro.
4. Altered N-terminal myosin engagement **results in** loss of correct regulation of actomyosin crossbridge cycling. For the DA1B alleles this is complete: "the actomyosin regulatory properties of sMyBP-C are completely abolished by the presence of the DA-1 mutations" ([PMID: 23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/)). The C8 allele Y856H acts through C-terminal thick-filament anchoring instead of the N-terminal regulatory surface.
5. Loss of crossbridge regulation **leads to** failure to maintain thick-filament order. In the knock-in mouse the muscle shows "disordered and misaligned sarcomeres containing fragmented and out-of-register internal membranes" ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)). Demonstrated, model organism.

   **Branch A, DA1B.**

   6A. Sarcomeric disorder in slow-twitch fibres **results in** reduced force output of fetal skeletal muscle without overt postnatal weakness, which **leads to** reduced fetal limb movement in the second and third trimesters. Partly inferred: fetal movement has not been measured in a DA1B fetus, but it is the established common pathway for arthrogryposis ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)) and the zebrafish morphant shows the predicted slow-muscle-selective defect ([PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/)).

   7A. Reduced fetal limb movement **results in** failure of normal joint cavitation and periarticular remodelling, with shortening of muscle-tendon units and thickening of periarticular connective tissue, which **leads to** fixed joint positions. Demonstrated as a general principle: AMC is "caused by lack of movement in utero" ([PMID: 36307157](https://pubmed.ncbi.nlm.nih.gov/36307157/)).

   8A. Fixed joint positions at birth **are** the clinical phenotype: talipes equinovarus (HP:0001762), camptodactyly (HP:0012385), ulnar deviation of finger (HP:0009465), adducted thumb (HP:0001181), rocker bottom foot (HP:0001838). After birth the muscle lesion does not progress, so the contractures are static.

   **Branch B, MYOTREM, shown for contrast.**

   6B. The same sarcomeric disorder in slow fibres **results in** augmented myofilament stretch activation: "stretch activation was significantly increased in E248K soleus muscle fibers... a subpopulation of slow-twitch E248K fibers exhibited spontaneous pulsatile sarcomere oscillations... which often persisted on a timescale of minutes" ([PMID: 40508067](https://pubmed.ncbi.nlm.nih.gov/40508067/)).

   7B. Spontaneous oscillatory sarcomere activity **leads to** myogenic tremor at 10-11 Hz in the absence of neuropathy ([PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)), with generalised weakness and scoliosis. The branch point between A and B is set by the particular substitution, and its molecular determinant is not established.

6. Tissue-level consequence common to both branches: type 1 (slow) fibres are preferentially affected. The original DA1B family showed "type I (slow-twitch) fibers were smaller than type II fibers" ([PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/)); the Italian L263R case showed selective type 1 fibre hypotrophy ([PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)); in the knock-in mouse soleus is impaired while gastrocnemius is preserved ([PMID: 40569690](https://pubmed.ncbi.nlm.nih.gov/40569690/)). This follows from MYBPC1 being the slow skeletal isoform.

```dot
digraph mechanism {
  rankdir=TB;
  node [shape=box, fontsize=10];
  A [label="Heterozygous MYBPC1\nM-motif missense"];
  B [label="Mutant sMyBP-C made and\nincorporated into sarcomere"];
  C [label="Altered N-terminal\nmyosin S2 binding"];
  D [label="Loss of actomyosin\ncrossbridge regulation"];
  E [label="Disordered, misaligned\nslow-fibre sarcomeres"];
  F [label="Reduced fetal\nlimb movement"];
  G [label="Failed joint cavitation and\nperiarticular remodelling"];
  H [label="DA1B: talipes equinovarus,\ncamptodactyly, adducted thumb"];
  I [label="Augmented myofilament\nstretch activation"];
  J [label="MYOTREM: 10-11 Hz myogenic\ntremor, axial weakness"];
  K [label="Heterozygous MYBPC1 pLoF\n(329 alleles in gnomAD v4)"];
  L [label="No phenotype\n(het null mouse normal)"];
  M [label="Biallelic MYBPC1\ntruncation"];
  N [label="LCCS4: lethal contractures,\nrespiratory insufficiency"];
  A -> B -> C -> D -> E;
  E -> F [style=dashed];
  F -> G -> H;
  E -> I -> J;
  K -> L;
  M -> N;
}
```

### Why gain of binding and not loss of dose

| Observation | Source | What it excludes |
|---|---|---|
| Heterozygous Mybpc1 null mouse has no phenotype, including normal echocardiography | IMPC, this study | haploinsufficiency |
| 133 human pLoF alleles, AC 329, 1 homozygote in gnomAD v4 | gnomAD, this study | dominant loss of function |
| Heterozygous E248K knock-in reproduces myopathy, tremor and deformity | [PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/) | absence of protein as the cause |
| DA1B alleles W236R and Y856H abolish actomyosin regulation of a protein still present | [PMID: 23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/) | simple loss of the gene product |
| Both increased (Y247H, E248K) and decreased (L259P, L263R) myosin binding cause disease | [PMID: 31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/), [PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/) | a simple affinity gradient; the defect is loss of correct regulation |
| gnomAD missense density in the M-motif is ordinary (p = 0.095) while 9/10 disease residues are paralogue-invariant (p = 2.6e-07) | this study | region-wide intolerance as the explanation |

---

## Full disease characterisation

### 1. Disease information

Distal arthrogryposis type 1B is an autosomal dominant congenital contracture syndrome restricted to the distal limbs. Affected newborns have fixed flexion or positional deformity of the fingers and feet, present from birth, with no progression of the underlying muscle disease and no involvement of the face, spine or respiratory system. It is one molecular subtype of distal arthrogryposis type 1 (DA1, digitotalar dysmorphism), which Orphanet defines as "an autosomal dominant congenital anomaly characterized by contractures of the distal regions of the hands and feet with no facial involvement or any additional anomalies. It is the most common type of distal arthrogryposis" (MONDO:0015240, retrieved from EBI OLS4). The 1B designation means MYBPC1 as the cause; DA1A is the TPM2 form.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013698 |
| OMIM | 614335 (phenotype), 160794 (gene) |
| UMLS | C3280526 |
| MedGen | 482156 |
| DOID | DOID:0111598 |
| GARD | GARD:0015790 |
| Orphanet | 1146 (parent entity DA1) |
| MeSH | none at subtype level; MESH:C565097 on the parent MONDO:0015240 |
| ICD-11 | none at subtype level; icd11.foundation:1679749810 on the parent |
| ICD-10 | Q74.3 (arthrogryposis multiplex congenita), non-specific |

Synonyms: DA1B; MYBPC1-related distal arthrogryposis type 1; arthrogryposis, distal, type 1B. The parent term carries digitotalar dysmorphism, AMCD1 and distal arthrogryposis type 1.

All disease-level content comes from aggregated resources (OMIM, Orphanet, HPO, ClinVar, gnomAD) and published case series. No EHR or registry dataset exists for DA1B specifically. Finding F011 explains why: MONDO:0013698 carries no MeSH or ICD code of its own, so administrative coding cannot separate DA1B from DA1A and no claims-based prevalence estimate for the MYBPC1 form is possible.

{{figure:plot_7.png|caption=Summary of the MYBPC1 allelic series and the ontology cross-references for MONDO:0013698, showing that the DA1B subtype term maps only to DOID, GARD, MedGen, OMIM and UMLS, with MeSH and ICD-11 codes present only on the DA1 parent entity.}}

### 2. Etiology

The cause is a single heterozygous germline missense variant in MYBPC1. No infectious, toxic or multifactorial contribution to DA1B is documented.

**Genetic risk factors.** The causal variant is the entire genetic risk. No susceptibility locus, GWAS signal or modifier gene has been reported. gnomAD v4 constraint: pLI 0.9999, oe_lof 0.353, LOEUF 0.445, lof_z 6.65, oe_mis 0.853, mis_z 2.39, syn_z -0.03.

**Environmental risk factors.** None identified for DA1B. For arthrogryposis as a whole, extrinsic causes matter for differential diagnosis: "Their common pathophysiological mechanism is fetal akinesia, a sustained reduction of fetal movement that may arise from intrinsic disturbances... or from extrinsic factors including uterine constraint, maternal illness, infections, or toxic exposures" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). These produce phenocopies.

**Protective factors.** None known. gnomAD contains 133 pLoF alleles with combined AC 329 and one homozygote, so heterozygous loss of function is tolerated. That is tolerance, not protection.

**Gene-environment interactions.** Not demonstrated in humans. The one interaction with experimental support is with ageing and muscle use, in the knock-in mouse: "KI soleus muscle consistently exhibited contractile impairment across both sexes and ages, KI gastrocnemius muscle displayed preserved force production... TA muscle showed a sex- and age-specific effect with preserved function through 12 months in both sexes and a sharp decline at 24 months solely in males" ([PMID: 40569690](https://pubmed.ncbi.nlm.nih.gov/40569690/)). That result bears on the tremor allele E248K; transfer to DA1B alleles is inferred.

### 3. Phenotypes

HPO annotations for OMIM:614335 (ontology.jax.org, 2026-12-05). Frequencies derive from the single 12-member kindred of [PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/).

| HPO term | Name | Type | Frequency | Onset | Course |
|---|---|---|---|---|---|
| HP:0005684 | Distal arthrogryposis | physical manifestation | obligate (100%) | congenital | static |
| HP:0008366 | Foot joint contracture | physical manifestation | very frequent | congenital | static |
| HP:0001762 | Talipes equinovarus | physical manifestation | 9/12 (75%) | congenital | static, correctable |
| HP:0009473 | Joint contracture of the hand | physical manifestation | 5/12 (42%) | congenital | static |
| HP:0001838 | Rocker bottom foot | physical manifestation | 3/12 (25%) | congenital | static |
| HP:0012385 | Camptodactyly | physical manifestation | not stated | congenital | static or slowly fixed |
| HP:0002804 | Arthrogryposis multiplex congenita | clinical sign | not stated | congenital | static |
| HP:0000006 | Autosomal dominant inheritance | inheritance | - | - | - |

Terms from the DA1 parent entity (ORPHA:1146) that apply: HP:0001181 adducted thumb (very frequent), HP:0010557 overlapping fingers (very frequent), HP:0009465 ulnar deviation of finger (frequent), HP:0001387 joint stiffness (frequent), HP:0003272 abnormal hip bone morphology (occasional), HP:0000160 narrow mouth (occasional).

**Laboratory findings.** Creatine kinase is normal. In the Italian M-motif case: "Laboratory tests showed normal creatine kinase levels. Electromyography revealed diffuse mild myopathic changes. Muscle MRI was substantially normal" ([PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)). Muscle biopsy shows type I fibres smaller than type II ([PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/)).

**Severity and progression.** Variable within families. The muscle disease is non-progressive. What progresses is secondary musculoskeletal consequence: untreated or recurrent foot deformity, hand deformity limiting grip and pinch, and adult pain.

**Phenotypes that are absent.** DA1B carries no annotated muscle weakness, no tremor (HP:0002174, HP:0031947), no scoliosis, no respiratory insufficiency and no myopathic EMG. Finding any of these should move the diagnosis toward CMYO16 or a different gene even though the affected protein region is the same (F009).

**Quality of life.** No DA1B-specific data. The nearest evidence is 42 adults with arthrogryposis of mixed cause: "Participants were more likely than the general population to have graduate degrees and lower physical function, but rated their quality of life as similar. Despite high rates of musculoskeletal pain in the back (60%), hip (50%), shoulder-elbow (25%), and wrist (58%), only 2 participants reported regularly using pain medication" ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)). That cohort is weighted toward amyoplasia and more severe disease than DA1B, so the figures are an upper bound. A disease-specific upper-limb instrument, SHAPE-UP, has been validated by Rasch analysis in 92 children with upper limb involvement, reaching adequate content validity and excellent reliability after revision ([PMID: 42014259](https://pubmed.ncbi.nlm.nih.gov/42014259/)).

Per-phenotype impact, inferred from the deformity: talipes equinovarus affects standing, gait and shoe wear until corrected; camptodactyly and ulnar deviation reduce grip span and pinch, limiting handwriting, fastening and utensil use; adducted thumb removes opposition and is the deformity most often targeted surgically ([PMID: 40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/)).

### 4. Genetic and molecular information

MYBPC1, HGNC:7549, NCBIGene:4604, Ensembl ENSG00000196091, 12q23.2, OMIM 160794. Canonical transcript NM_002465.4, protein NP_002456.2 (1171 aa). UniProt Q00872. Eight RefSeq protein isoforms are annotated: "MYBPC1 undergoes extensive exon shuffling resulting in the generation of multiple slow variants, which are co-expressed in different combinations and amounts in both slow and fast skeletal muscles" ([PMID: 27683561](https://pubmed.ncbi.nlm.nih.gov/27683561/)).

Domain boundaries in NP_002456.2 numbering (this study, mapped from UniProt): N-terminal region 1-96, C1 Ig 97-169, M-motif 170-275, C2 Ig 276-365, C3 Ig 366-456, C4 Ig 457-545, C5 Ig 547-644, C6 Fn3 647-746, C7 Fn3 747-840, C8 Ig 844-938, C9 Fn3 941-1036, C10 Ig 1054-1148. Pfam PF00041 (fn3), PF07679 (I-set Ig), PF18362. PDB: 1X44, 2DAV, 2YUV, 2YUW, 2YUX, 2YUZ, 2YXM, 9PFE. AlphaFoldDB Q00872. Reactome R-HSA-390522.

**DA1B alleles.** p.Trp236Arg (c.706T>C, M-motif) and p.Tyr856His (c.2566T>C, C8 Ig), both from [PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/), with in vitro function from [PMID: 23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/) and zebrafish dominant-negative evidence from [PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/).

**Variant classification and distribution.** See F001. 527 ClinVar records, 242 unique missense with positions, 12 P/LP, 199 VUS (82% of missense), 16 B/LB, 15 conflicting.

**Allele frequency.** See F006. Only W236R appears in gnomAD v4, at AC 1 of 152,230 (AF 6.6e-06, 0 homozygotes).

**Germline versus somatic.** Germline. No somatic MYBPC1 variant is linked to any disease and the gene has no cancer role. Germline mosaicism is documented in an MYBPC1 arthrogryposis family: "we first identified two novel MYBPC1 mutations (c.1075G>A [p.E359K] and c.956C>T [p.P319L]) responsible for these Chinese DA2 families of which one introduced by germline mosacism" ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)).

**Functional consequence.** Gain of binding (Y247H, E248K, LKR duplication), loss of binding (L259P, L263R), and loss of regulatory capacity with retained expression (W236R, Y856H). The LKR duplication work pinpointed the interface: it "stabilizes local helicity but alters global domain dynamics, leading to increased myosin binding, while impairing myosin-ATPase activity and crossbridge cycling" and identified "the specific amino acid residues facilitating the M-domain/myosin interaction" ([PMID: 42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/)). No misfolding or aggregation phenotype is reported.

**Modifier genes.** None identified. Variable expressivity within families implies modifiers exist, but none has been mapped. Untested candidates: the splice-variant repertoire expressed in a given muscle, and the phosphorylation state of the M-motif, which is PKA- and PKC-regulated ([PMID: 27683561](https://pubmed.ncbi.nlm.nih.gov/27683561/), [PMID: 30705121](https://pubmed.ncbi.nlm.nih.gov/30705121/)).

**Epigenetic information.** <i class="fa-solid fa-triangle-exclamation"></i> No DNA methylation, histone modification or chromatin study of MYBPC1 in DA1B exists. Not applicable on current evidence.

**Chromosomal abnormalities.** Not a mechanism for DA1B. ClinVar contains 6 chromosome 12 copy-number gains encompassing MYBPC1 classified P/LP, but these are large events whose pathogenicity is attributed to the interval. Consistent with that, heterozygous Mybpc1 null mice are normal.

### 5. Environmental information

No environmental, lifestyle or infectious contribution to DA1B. Maternal smoking, alcohol, occupational exposure and radiation have no reported association. The relevant content is for the differential: extrinsic fetal akinesia from uterine constraint, oligohydramnios, maternal illness, infection and toxic exposure produce congenital contractures that mimic distal arthrogryposis ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). No CHEBI-coded chemical entity is implicated in DA1B pathogenesis or treatment.

### 6. Mechanism and pathophysiology

The ordered causal chain and the Graphviz diagram are given in the Mechanistic model section above. Supporting detail by category:

**Molecular pathways.** No canonical signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) is implicated. The relevant pathway is sarcomeric contraction itself, Reactome R-HSA-390522. The one regulatory input with evidence is PKA phosphorylation of the M-motif, which in rat slow fibres doubles the relative transient force overshoot at low Ca2+ and increases force development rates at all activation levels ([PMID: 30705121](https://pubmed.ncbi.nlm.nih.gov/30705121/)). Whether DA1B substitutions alter that response is untested.

**Cellular processes.** GO:0045214 sarcomere organization is the process disrupted, with GO:0006936 muscle contraction, GO:0030239 myofibril assembly and GO:0014706 striated muscle tissue development. No apoptosis, autophagy, inflammation or cell-cycle component is implicated. There is no fibrosis, necrosis, oxidative stress or immune involvement in DA1B muscle; biopsies show fibre size disproportion, not degeneration.

**Protein dysfunction.** GO molecular functions from UniProt Q00872: GO:0017022 myosin binding (IDA, the only experimentally supported function), GO:0031432 titin binding (ISS), GO:0008307 structural constituent of muscle (IBA). UniProt FUNCTION: "Thick filament-associated protein located in the crossbridge region of vertebrate striated muscle a bands. Slow skeletal protein that binds to both myosin and actin."

**Metabolic, immune and biochemical categories.** No altered energy, lipid or amino acid metabolism. No immune involvement. No enzyme deficiency, receptor defect or channelopathy. The one enzymatic readout affected is myosin ATPase activity, impaired by the LKR duplication ([PMID: 42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/)).

**Molecular profiling.** Transcriptomics: GTEx v8 as in F004. Proteomics, metabolomics, lipidomics, epigenomics, single-cell, spatial transcriptomics, multi-omics and CRISPR screens: <i class="fa-solid fa-triangle-exclamation"></i> no DA1B dataset exists in any of these modalities.

### 7. Anatomical structures affected

**Organ level.** Primary: skeletal musculature (UBERON:0001134 skeletal muscle tissue, UBERON:0001630 muscle organ), specifically the slow-twitch muscles of the distal limbs. Affected joints: UBERON:0001485 interphalangeal joint of manus, UBERON:0003695 metacarpophalangeal joint, UBERON:0007269 wrist joint, UBERON:0001514 ankle joint, UBERON:0008196 joint of foot. Regions: UBERON:0002398 manus, UBERON:0002387 pes, UBERON:0002544 digit. Secondary: tarsal and carpal bone deformity from abnormal position (UBERON:0001447, UBERON:0002374). Occasional hip involvement is annotated at the DA1 parent (HP:0003272).

Body systems: musculoskeletal only. Cardiovascular, respiratory, nervous, digestive and endocrine systems are not involved, which separates DA1B from LCCS4 (respiratory insufficiency, HP:0002093) and from AMC with CNS involvement. Lateralization: bilateral, frequently asymmetric in degree.

**Tissue and cell level.** Striated muscle, specifically the slow oxidative compartment; periarticular connective tissue is secondarily thickened and shortened. Cell Ontology terms: CL:0000189 slow muscle cell (the primary affected cell), CL:0008002 skeletal muscle myotube, CL:0000187 muscle cell, CL:0000680 muscle precursor cell, with CL:0000057 fibroblast involved secondarily. Motor neurons (CL:0000100) are not affected: the tremor in the allied disorder is myogenic "in the absence of neuropathy" ([PMID: 40508067](https://pubmed.ncbi.nlm.nih.gov/40508067/)).

**Subcellular level.** GO cellular component from UniProt Q00872: GO:0031430 M band (IBA), GO:0030016 myofibril (ISS), GO:0005829 cytosol (TAS). The functionally relevant compartment is the C-zone of the sarcomeric A-band, where MyBP-C isoforms "localize at the C-zone of the sarcomeric A-band where they interact with thick and thin filaments to regulate the cycling of actomyosin crossbridges" ([PMID: 27683561](https://pubmed.ncbi.nlm.nih.gov/27683561/)). Also applicable: GO:0030017 sarcomere, GO:0032982 myosin filament, GO:0005865 striated muscle thin filament. In the knock-in mouse the internal membrane system is secondarily disordered ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)).

### 8. Temporal development

**Onset.** Congenital (HP:0003577). The lesion operates prenatally and the deformity is complete at birth. Onset is insidious in the sense that it develops silently in utero, with no acute event.

**Critical period.** Fetal, from the second trimester onward. IMPC data (F010) show Mybpc1 homozygous null embryos are morphologically normal at E18.5 including limb morphology (p = 1.0), which places the critical window after mid-gestation structural patterning and locates the lesion in the movement-dependent phase of joint formation. Prenatal detection of reduced fetal movement and fixed limb posture by ultrasound is possible in the third trimester.

**Progression.** The primary muscle disease is static. Secondary change evolves: recurrence of corrected foot deformity, progressive fixity of finger contractures with growth, adult musculoskeletal pain. There are no disease stages. The course is lifelong and chronic with normal life expectancy.

**Remission.** No spontaneous remission of established contracture. Treatment-induced correction of talipes is achievable and is the main therapeutic opportunity, with the window in the first weeks to months of life.

**Intervention windows.** Serial casting and splinting from the neonatal period; surgical release of residual deformity in early childhood; thumb and finger reconstruction when functional demands are defined, usually preschool to early school age ([PMID: 42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/), [PMID: 40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/)).

### 9. Inheritance and population

**Prevalence and incidence.** No DA1B-specific figure exists. AMC as a whole affects approximately 1 in 3000 live births ([PMID: 36307157](https://pubmed.ncbi.nlm.nih.gov/36307157/)) or 1 in 3000-5000 ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). DA1 is the most common distal arthrogryposis subtype. MYBPC1 accounted for 2 of 15 distal arthrogryposis families in the discovery cohort (13%), which is small and ascertainment-biased and almost certainly too high for unselected cohorts. Taking DA as roughly a quarter to a third of AMC and MYBPC1 as a minority of DA gives a working order-of-magnitude estimate below 1 per 100,000. <i class="fa-solid fa-triangle-exclamation"></i> That is an inference, not a measurement.

**Inheritance.** Autosomal dominant (HP:0000006), confirmed by linkage with multipoint LODmax 3.27 ([PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/)). De novo occurrence is documented for the allied M-motif alleles p.Leu263Arg and p.Leu259Pro ([PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/)).

**Penetrance.** Reported as complete in the published kindreds, on a small evidence base. gnomAD provides a partial control: of 15 known disease alleles only W236R appears, once in 152,230 individuals, which is compatible with complete penetrance plus incomplete phenotyping or with a very mildly affected individual.

**Expressivity.** Variable within families, in which joints are involved and how severely.

**Genetic anticipation.** Not applicable. MYBPC1 contains no repeat expansion.

**Germline mosaicism.** Documented ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)). Recurrence risk for apparently unaffected parents of a de novo case is above background, conventionally quoted as approximately 1%.

**Founder effects.** None for DA1B. A founder effect exists for the recessive allelic disorder LCCS4, from a homozygous premature stop in Bedouin tribes ([PMID: 22610851](https://pubmed.ncbi.nlm.nih.gov/22610851/)), and a homozygous c.556G>A p.(Glu286Lys) causes milder recessive AMC in a consanguineous Israeli-Druze family ([PMID: 26661508](https://pubmed.ncbi.nlm.nih.gov/26661508/)).

**Consanguinity.** Irrelevant to DA1B, which is dominant. It is the main risk setting for LCCS4.

**Carrier frequency.** Not applicable to a dominant disorder. For LCCS4, gnomAD v4 shows 133 pLoF alleles at combined AC 329, suggesting a heterozygous LoF carrier frequency on the order of 1 in 1,000 to 1 in 2,000 outside founder populations.

**Population demographics.** Reported in European-ancestry and Chinese families. No ethnic predilection is established. Sex ratio 1:1. All affected individuals are affected from birth, so the age distribution is that of the general population.

### 10. Diagnostics

**Clinical tests.**

| Test | Finding in DA1B | Reference |
|---|---|---|
| Creatine kinase (LOINC 2157-6) | normal | [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) |
| Muscle MRI | substantially normal | [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) |
| EMG and nerve conduction | normal or minimally myopathic; myopathic EMG (HP:0003458) is annotated to CMYO16, not DA1B | [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) |
| Muscle biopsy | type I fibres smaller than type II; type 1 fibre hypotrophy | [PMID: 20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/), [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) |
| Foot and hand radiographs, Pirani score | deformity characterisation, surgical planning | [PMID: 42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/) |
| Prenatal ultrasound | fixed limb posture, reduced fetal movement in the third trimester | [PMID: 40947408](https://pubmed.ncbi.nlm.nih.gov/40947408/) |

<i class="fa-solid fa-triangle-exclamation"></i> No biomarker, blood, urine or metabolic test is diagnostic, and no omics-based diagnostic exists.

**Genetic testing.** The diagnosis is molecular.

1. Exome or genome sequencing with a broad arthrogryposis gene list is the appropriate first-line test, because the clinical picture does not distinguish DA1B from other distal arthrogryposes: "Variants in more than >400 genes are known to cause AMC, and it is increasingly recognized that variants in genes encoding critical components (including ventral horn cell, peripheral nerve, neuromuscular junction, skeletal muscle) of the extended motor unit underlie ∼40% of presentations" ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)). The same review notes that "Around 50% remain undiagnosed following comprehensive prenatal, diagnostic or research" screening, so a negative result does not exclude a genetic cause.
2. Targeted panels covering MYBPC1, TNNI2, TPM2, TNNT3, MYH3, MYH8, ECEL1, PIEZO2, NALCN and TTN are acceptable where exome access is limited.
3. Single gene MYBPC1 testing is reasonable only for cascade testing of a known familial variant.
4. Chromosomal microarray is appropriate when contractures occur with dysmorphism or developmental delay. It has no role in confirming DA1B.
5. Karyotype, FISH, mitochondrial DNA testing and repeat expansion testing have no role.

<i class="fa-solid fa-lightbulb"></i> Interpretation guidance from this study: 82% of MYBPC1 missense variants in ClinVar are VUS. A missense variant in residues 230 to 270 carries strong prior support for pathogenicity (8 of 12 P/LP alleles in 3.5% of the protein, binomial p = 9.85e-10), supporting PM1. A variant at a residue invariant across MYBPC1 orthologues and the MYBPC2 and MYBPC3 paralogues supports PP3. Absence from gnomAD is weak evidence here because MYBPC1 missense variation is common overall (1,228 observed missense alleles, oe 0.85).

**Clinical criteria.** No formal criterion set exists for DA1B. The applicable framework is the 2025 expert consensus, which defines AMC as "a non-progressive syndrome characterized by joint deformity and stiffness, muscle atrophy, reduction of skin folds and subcutaneous tissue, and contracture of periarticular tissue, and can affect children in whom there are at least 2 or more joint contractures in multiple areas", divided into amyoplasia, distal arthrogryposis, and central nervous system and neuromuscular forms ([PMID: 40947408](https://pubmed.ncbi.nlm.nih.gov/40947408/)).

Working clinical definition of DA1B: two or more congenital contractures confined to hands and feet, no facial involvement, no weakness, normal CK, normal cognition, autosomal dominant family history or de novo occurrence, with a heterozygous MYBPC1 missense variant.

**Differential diagnosis.**

| Condition | Gene | Distinguishing features | Reference |
|---|---|---|---|
| DA1A | TPM2 | clinically indistinguishable; molecular separation only | - |
| DA2A and DA2B | MYH3, TNNI2, TNNT3, TPM2 | whistling face, microstomia, triangular face, downslanting palpebral fissures | - |
| DA3, DA5, Marden-Walker | PIEZO2 | ptosis, ophthalmoplegia, cleft palate, craniofacial dysmorphism | [PMID: 41572728](https://pubmed.ncbi.nlm.nih.gov/41572728/) |
| DAIPT | PIEZO2 biallelic | neonatal respiratory distress, hypotonia, sensory ataxia, hyperlaxity, progressive scoliosis | [PMID: 41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/), [PMID: 40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/) |
| CLIFAHDD | NALCN gain of function | neurodevelopmental delay in all patients, episodic ataxia, paroxysmal dystonia, severe respiratory symptoms at birth | [PMID: 40048676](https://pubmed.ncbi.nlm.nih.gov/40048676/) |
| Spondylocarpotarsal synostosis | MYH3 | abnormal fetal spinal segmentation, vertebral, carpal and tarsal fusions | [PMID: 40600006](https://pubmed.ncbi.nlm.nih.gov/40600006/) |
| KINSSHIP syndrome | AFF3 | horseshoe kidney, mesomelic dysplasia, seizures, intellectual disability | [PMID: 42499216](https://pubmed.ncbi.nlm.nih.gov/42499216/) |
| AR titinopathy | TTN | the most frequent single genetic cause of AMC | [PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/) |
| Amyoplasia | sporadic | symmetrical internally rotated shoulders, extended elbows, midface haemangioma | [PMID: 41258731](https://pubmed.ncbi.nlm.nih.gov/41258731/) |
| LCCS4 | MYBPC1 biallelic | lethal, respiratory insufficiency, muscle atrophy | [PMID: 22610851](https://pubmed.ncbi.nlm.nih.gov/22610851/) |
| CMYO16 / MYOTREM | MYBPC1 M-motif AD | 10-11 Hz postural and tongue tremor, axial and generalised weakness, scoliosis | [PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/), [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) |
| Congenital infection phenocopy | none | Oropouche virus vertical transmission has been associated with arthrogryposis alongside CNS anomalies | [PMID: 41407507](https://pubmed.ncbi.nlm.nih.gov/41407507/) |

**Screening.** No newborn screening, no population carrier screening and no biochemical screen exists or is indicated. Cascade testing of at-risk first-degree relatives by targeted variant analysis is appropriate once a familial variant is known. Prenatal testing by chorionic villus sampling or amniocentesis and preimplantation genetic testing are technically available for families with a known variant.

### 11. Outcome and prognosis

**Survival and mortality.** Normal life expectancy. DA1B carries no disease-specific mortality, so 5-year and 10-year survival analyses are not applicable. This separates it from the lethal end of the AMC spectrum: "Prognosis is widely variable, ranging from lethal perinatal forms to non-progressive mild conditions" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)), and from the allelic recessive disorder LCCS4.

**Morbidity and function.** The burden is musculoskeletal. In 42 adults with arthrogryposis of mixed cause, pain was reported in the back (60%), wrist (58%), hip (50%) and shoulder or elbow (25%), and "Upper limb function was correlated with shoulder, elbow and wrist symptoms but also with hip, knee and foot symptoms" ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)). Participants who had spine surgery reported better upper-limb function than those who did not. DA1B sits at the mild end of that cohort.

**Complications.** Recurrence of corrected foot deformity; residual stiffness; thumb-in-palm deformity limiting grasp; secondary degenerative joint change and pain in adulthood. No cardiac, respiratory or cognitive complications.

**Recovery potential.** Contractures do not resolve spontaneously. Correction is achievable with casting and surgery and function improves, with anatomical normalisation often out of reach. The recommended framing is to "emphasize maximal functional capacity and societal participation rather than strict anatomical normalization" ([PMID: 41821200](https://pubmed.ncbi.nlm.nih.gov/41821200/)).

**Prognostic factors.** For clubfoot, a 4-year follow-up of 75 children (105 feet) comparing idiopathic with non-idiopathic clubfoot including AMC found: "Multivariable linear regression identified higher initial Pirani score, older age at presentation, rigid non-idiopathic foot type, and recurrent presentation as independent predictors of increased casting requirements" ([PMID: 42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/)). Non-idiopathic feet needed a median of 8 casts against 5 (p < 0.001), with comparable tenotomy rates (73.3% against 75.5%) and higher recurrence (21.4% against 7.9%, p = 0.042). Treatment success at final follow-up was 95.41% against 98.82%.

**Prognostic biomarkers.** <i class="fa-solid fa-triangle-exclamation"></i> None. No molecular marker predicts severity or treatment response. Genotype-phenotype prediction is limited to the allelic-series level.

**Pregnancy outcomes** for affected women, at the AMC level: in 43 women with 82 pregnancies, "74% (23/31) had a cesarean section delivery, of which 74% (17/23) were elective", with preterm birth in 22% and birth weight below the 10th percentile in 25% ([PMID: 40098141](https://pubmed.ncbi.nlm.nih.gov/40098141/)).

### 12. Treatment

<i class="fa-solid fa-triangle-exclamation"></i> There is no disease-modifying therapy. ClinicalTrials.gov API v2 returns 0 registered studies for MYBPC1, 21 for arthrogryposis and 7 for distal arthrogryposis, all device, rehabilitation, imaging or quality-of-life studies (NCT04798378 powered brace, NCT06192134 continuous passive motion, NCT02218593 WREX exoskeleton, NCT01959581 movement enhancing device, NCT05393375 muscle MRI correlation, NCT04789746 physical fitness intervention). Management is mechanical and supportive.

**Pharmacotherapy.** None specific to DA1B. Analgesia for adult musculoskeletal pain is used sparingly: only 2 of 42 adults reported regular pain medication ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)). NCIT:C15632 (analgesic therapy) is the applicable broad term. MYBPC1 appears on no CPIC or FDA pharmacogenomic biomarker table, so no pharmacogenomic consideration applies.

**Advanced therapeutics.** <i class="fa-solid fa-circle-xmark"></i> Gene therapy, gene editing, cell therapy, RNA-based therapy, targeted therapy and immunotherapy: none in development, none in trial. Mechanistically, an allele-selective approach (ASO or editing removing the mutant allele) is the rational strategy, because one functional null allele is fully tolerated in mouse and human while the mutant allele is the problem. The barrier is timing: the lesion acts prenatally, so postnatal correction would not reverse established contractures.

**Surgical and interventional.** A PRISMA-aligned systematic review of upper limb reconstruction in AMC covering 32 studies, 412 patients and 589 procedures found that "Posterior elbow release consistently improved passive elbow flexion and functional hand-to-mouth reach" and that "Thumb-in-palm deformity was most effectively addressed using first-web reconstruction and metacarpophalangeal stabilization, with emerging support for severity-based staged reconstruction" ([PMID: 42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/)). Shoulder and elbow procedures apply to amyoplasia and not to DA1B, which spares those joints; a long head of triceps transfer series in 17 amyoplasia patients (25 extremities) achieved average active elbow flexion of 78 degrees against gravity ([PMID: 41258731](https://pubmed.ncbi.nlm.nih.gov/41258731/)).

Procedures relevant to DA1B:

| Intervention | Indication | Evidence | NCIT |
|---|---|---|---|
| Ponseti serial casting | talipes equinovarus | [PMID: 42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/) | NCIT:C15271 orthopedic procedure |
| Percutaneous Achilles tenotomy | residual equinus (73.3% of non-idiopathic feet) | [PMID: 42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/) | NCIT:C51807 tenotomy |
| Foot soft-tissue release | rigid or recurrent clubfoot | [PMID: 41821200](https://pubmed.ncbi.nlm.nih.gov/41821200/) | NCIT:C15271 |
| Thumb-in-palm reconstruction (web release, FPL lengthening, adductor release, MCP stabilisation) | adducted thumb limiting grasp | [PMID: 40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/) | NCIT:C15329 reconstructive surgery |
| MCP chondrodesis with stiletto flap | rigid congenital clasped thumb | [PMID: 42978103](https://pubmed.ncbi.nlm.nih.gov/42978103/) | NCIT:C157777 arthrodesis |
| Finger PIP capsulotomy and tendon lengthening | fixed camptodactyly refractory to therapy | [PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/) | NCIT:C15271 |
| Hip surveillance and intervention | occasional hip involvement in DA1 | [PMID: 42939945](https://pubmed.ncbi.nlm.nih.gov/42939945/) | NCIT:C15271 |

Thumb reconstruction outcomes come from a severity-based scheme: "Mild cases were addressed conservatively, moderate cases underwent single-stage reconstructive surgery, and severe deformities required two-stage procedures... A preliminary clinical series involving 16 thumbs demonstrated promising results, with the majority achieving excellent functional outcomes" ([PMID: 40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/)).

**Supportive and rehabilitative.** Conservative management is first-line for hand deformity. In a retrospective cohort of 95 children, significant reduction in PIP joint contracture followed conservative treatment in camptodactyly, but the reduction was not significant in children with distal arthrogryposis, whose contractures had a higher association with skin and soft-tissue deficiency ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)). Splinting works for supple deformities: "Supple thumbs typically respond to serial splinting and stretching, whereas rigid deformities that are refractory to nonoperative treatment require surgical correction" ([PMID: 42978103](https://pubmed.ncbi.nlm.nih.gov/42978103/)).

Components: physical therapy (NCIT:C15316), occupational therapy (NCIT:C15312), orthotics and splints (NCIT:C50119), foot abduction bracing after Ponseti correction, assistive and powered devices.

**Treatment strategy.** Lifelong multidisciplinary care, staged by age, following a life-course model "extending from neonatal screening through to adult care" with "staged and minimally-invasive surgical correction" ([PMID: 41821200](https://pubmed.ncbi.nlm.nih.gov/41821200/)). Practical sequence: neonatal Ponseti casting with bracing; hand splinting and therapy through infancy; surgical release of residual foot deformity in the toddler years; thumb and finger reconstruction when functional demands are clear; adolescent and adult surveillance for pain and degenerative change. The 2025 consensus states the same goal: "The goal of treatment is to improve the self-care ability of children, and the methods mainly include rehabilitation therapy, splint support and orthotic fixation, as well as orthopedic surgery" ([PMID: 40947408](https://pubmed.ncbi.nlm.nih.gov/40947408/)). Measurement uses SHAPE-UP for upper extremity function ([PMID: 42014259](https://pubmed.ncbi.nlm.nih.gov/42014259/)).

**Adverse events.** No DA1B-specific data. The upper limb systematic review extracted complications and reoperations without reporting pooled rates ([PMID: 42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/)). Thumb reconstruction reported minimal complications in 16 thumbs ([PMID: 40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/)).

### 13. Prevention

**Primary prevention.** Not possible for a de novo dominant variant. The only route is reproductive: preimplantation genetic testing for monogenic disease, or prenatal diagnosis in families with a known MYBPC1 variant. No lifestyle, dietary, behavioural or environmental modification reduces risk, because no environmental contributor exists.

**Secondary prevention.** Detection of fixed limb posture and reduced fetal movement on third-trimester ultrasound allows delivery planning and immediate neonatal referral. Prompt casting in the first weeks of life is the intervention with the clearest effect on outcome, given that older age at presentation independently predicts increased casting requirement ([PMID: 42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/)).

**Tertiary prevention.** Brace compliance after clubfoot correction to prevent recurrence; maintenance splinting and stretching to prevent re-fixation of digital contractures; hip surveillance; scoliosis surveillance if any spinal sign appears, which would prompt reconsideration toward CMYO16; adult pain and function monitoring given the 58-60% prevalence of wrist and back pain in adults with arthrogryposis ([PMID: 40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/)).

**Immunization.** Not applicable.

**Screening programmes.** None exists or is justified for an ultra-rare dominant structural disorder with no presymptomatic window.

**Genetic counselling.** Core content: autosomal dominant inheritance with 50% transmission risk from an affected parent; complete penetrance as currently reported with variable expressivity, so an affected child may be more or less severely affected than the parent; for apparently de novo cases a recurrence risk above background because germline mosaicism is documented ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)), conventionally quoted as about 1%; availability of prenatal and preimplantation testing; and a clear statement that the condition does not shorten life, does not affect cognition and does not progress. Counselling should cover pregnancy management for affected women, where caesarean delivery is common ([PMID: 40098141](https://pubmed.ncbi.nlm.nih.gov/40098141/)).

**Public health and environmental interventions, prophylaxis.** Not applicable. No preventive medication exists.

### 14. Other species and natural disease

| Species | NCBI Taxon | Gene | NCBI Gene ID |
|---|---|---|---|
| Homo sapiens | 9606 | MYBPC1 | 4604 |
| Mus musculus | 10090 | Mybpc1 | 109272 |
| Rattus norvegicus | 10116 | Mybpc1 | 362867 |
| Danio rerio | 7955 | mybpc1 | 492356 |

Orthologue protein sequences were also confirmed in UniProt for Bos taurus (9913), Sus scrofa (9823), Canis lupus familiaris (9615), Monodelphis domestica (13616), Anolis carolinensis (28377) and Xenopus tropicalis (8364).

**Natural disease: none found.** A PubMed search for MYBPC1 variants in dog, cattle, horse, pig, sheep or cat returned three records, none describing a contracture or myopathy phenotype: [PMID: 41111882](https://pubmed.ncbi.nlm.nih.gov/41111882/) (MYBPC1 expression and variants associated with fatty acid composition in Sonid sheep longissimus thoracis), [PMID: 37792466](https://pubmed.ncbi.nlm.nih.gov/37792466/) (MYBPC1 inside a Wagyu cattle selection signature), [PMID: 40706858](https://pubmed.ncbi.nlm.nih.gov/40706858/) (unrelated dairy-cow mastitis splice-variant study). No OMIA entry for a naturally occurring MYBPC1 arthrogryposis in any species was found. **Breed:** no VBO-identified breed is affected. **Veterinary relevance:** none for disease; MYBPC1 appears in livestock genomics as a quantitative muscle-trait locus.

**Comparative biology.** The mechanism is deeply conserved. Zebrafish mybpc1 knockdown gives a slow-muscle-selective defect matching the human type 1 fibre involvement: "Myofibril organization is selectively impaired in slow skeletal muscle and sarcomere numbers are greatly reduced in mybpc1 knockdown embryos, although electron microscopy reveals normal sarcomere structure" ([PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/)). At the sequence level, all 10 hotspot residues are invariant across 10 vertebrate MYBPC1 orthologues and 9 of 10 survive the MYBPC1, MYBPC2 and MYBPC3 paralogue comparison (F007). The M-motif myosin-regulatory surface has been fixed since before the MyBP-C gene family triplicated.

**Transmission.** Not applicable. DA1B is a germline Mendelian disorder with no zoonotic potential and no cross-species transmission.

### 15. Model organisms

**Mouse (NCBITaxon:10090).** The E248K knock-in is the best disease model: "heterozygous E248K mice faithfully recapitulated the onset and progression of generalized myopathy, tremor occurrence, and skeletal deformities seen in human carriers", with the mechanism being "disordered and misaligned sarcomeres containing fragmented and out-of-register internal membranes that result in reduced force production and tremor initiation" ([PMID: 34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/)). Follow-up work on the same line covered ageing ([PMID: 40569690](https://pubmed.ncbi.nlm.nih.gov/40569690/)) and myofilament mechanics ([PMID: 40508067](https://pubmed.ncbi.nlm.nih.gov/40508067/)).

Constitutive and conditional knockouts: "Mybpc1 knockout mice exhibited early postnatal lethality and impaired skeletal muscle formation and structure, skeletal deformity, and respiratory failure. Moreover, a conditional knockout of Mybpc1 in perinatal, postnatal and adult stages demonstrates impaired postnatal muscle growth and function secondary to disrupted actomyosin interaction and sarcomere structural integrity" ([PMID: 38076858](https://pubmed.ncbi.nlm.nih.gov/38076858/)). The IMPC null allele data are in F010.

<i class="fa-solid fa-triangle-exclamation"></i> Limitations: no mouse carries a classical DA1B allele (W236R or Y856H). The E248K line models the tremor myopathy, which shares no annotated HPO term with DA1B (F009). Mice do not develop the fixed distal contractures that define the human disease. Conclusions about DA1B drawn from E248K mice are extrapolations across a phenotype boundary.

**Zebrafish (NCBITaxon:7955).** Morpholino knockdown gives slow-muscle-selective myofibril disorganisation, and both DA1B alleles act dominant-negatively in rescue: "Dominant-negative effects of these mutations were suggested by the resultant mild bent body curvature, decreased motor activity, as well as impaired overall survival compared with overexpression of wild-type RNA" ([PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/)). This is the only in vivo model that tests the actual DA1B alleles. Limitations: morpholino knockdown is transient with known off-target concerns, and no stable mybpc1 line carrying a DA1B knock-in allele is reported.

**In vitro systems.** Recombinant N-terminal and C-terminal sMyBP-C fragments in binding and motility assays ([PMID: 23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/), [PMID: 31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/), [PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/), [PMID: 42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/)). Skinned fibre mechanics from knock-in mouse soleus give the physiological readout ([PMID: 40508067](https://pubmed.ncbi.nlm.nih.gov/40508067/), [PMID: 30705121](https://pubmed.ncbi.nlm.nih.gov/30705121/)). Patient-derived iPSC myotubes and organoid models of DA1B have not been reported. A 2016 review anticipated the gap: "Currently, there is no mammalian animal model of sMyBP-C, but new technologies including CRISPR/Cas9 and xenografting of human biopsies into immunodeficient mice could provide unique ways to study the regulation and roles of sMyBP-C in health and disease" ([PMID: 27683561](https://pubmed.ncbi.nlm.nih.gov/27683561/)), and the knock-in and knockout lines published since have closed part of it.

**Resources.** MGI (Mybpc1), IMPC (Mybpc1-em1(IMPC)Bay viability and embryo data), RGD, ZFIN, Alliance of Genome Resources, IMSR and KOMP.

---

## Evidence base

| PMID | Evidence type | What it establishes | Relation to findings |
|---|---|---|---|
| [20045868](https://pubmed.ncbi.nlm.nih.gov/20045868/) | human clinical | gene discovery, LODmax 3.27, W236R and Y856H, 2/15 families, type I fibres smaller than type II | anchors F001, F002, F005 |
| [42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/) | review | M-motif is a functional hotspot | independent support for F001 |
| [22610851](https://pubmed.ncbi.nlm.nih.gov/22610851/) | human clinical | biallelic truncation gives LCCS, dominant missense gives mild DA | defines the dose dependence in F002 |
| [26661508](https://pubmed.ncbi.nlm.nih.gov/26661508/) | human clinical | homozygous p.E286K gives milder recessive AMC | extends the recessive end of F002 |
| [25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/) | human clinical | C2-domain alleles E359K and P319L, one by germline mosaicism | F002, counselling in section 13 |
| [31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/) | human clinical, in vitro | L263R and L259P de novo, M-motif location, tremor without contractures, decreased myosin binding | F001, F002, F003 |
| [31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/) | in vitro | Y247H and E248K markedly increase N-terminal myosin binding | F003 |
| [42224599](https://pubmed.ncbi.nlm.nih.gov/42224599/) | in vitro, computational | LKR duplication stabilises helicity, increases myosin binding, impairs ATPase; identifies the interface residues | F003, section 4 |
| [23657818](https://pubmed.ncbi.nlm.nih.gov/23657818/) | in vitro | DA1B alleles completely abolish actomyosin regulation of a protein still present | the dominant negative argument in F010 |
| [34437302](https://pubmed.ncbi.nlm.nih.gov/34437302/) | model organism | heterozygous E248K knock-in reproduces myopathy, tremor and deformity; disordered sarcomeres | F003, F010, section 15 |
| [38076858](https://pubmed.ncbi.nlm.nih.gov/38076858/) | model organism | knockout is postnatally lethal with respiratory failure; conditional KO impairs growth | F010 |
| [23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/) | model organism | zebrafish slow-muscle-selective defect; W236R and Y856H act dominant-negatively | F003, sections 14 and 15 |
| [40508067](https://pubmed.ncbi.nlm.nih.gov/40508067/) | model organism | increased stretch activation and spontaneous pulsatile sarcomere oscillations in E248K soleus | branch B of the causal chain |
| [40569690](https://pubmed.ncbi.nlm.nih.gov/40569690/) | model organism | muscle-, sex- and age-dependent progression; soleus impaired, gastrocnemius preserved | slow-fibre selectivity, gene-environment interaction |
| [30705121](https://pubmed.ncbi.nlm.nih.gov/30705121/) | in vitro | PKA phosphorylation of sMyBP-C alters force overshoot and loaded shortening in slow fibres | the untested regulatory input in section 4 |
| [27683561](https://pubmed.ncbi.nlm.nih.gov/27683561/) | review | C-zone localisation, exon shuffling, PKA and PKC phosphorylation, absence of models at the time | sections 4, 6, 7, 15 |
| [42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) | human clinical | 10-11 Hz postural tremor, normal CK, normal muscle MRI, type 1 fibre hypotrophy, about 20 published cases | F005, F009, section 10 |
| [36307157](https://pubmed.ncbi.nlm.nih.gov/36307157/) | human clinical | AMC affects 1 in 3000 live births, caused by lack of movement in utero | step 7A, section 9 |
| [42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/) | review | 1 in 3000-5000; fetal akinesia as the common pathway; intrinsic and extrinsic causes; variable prognosis | sections 2, 5, 9, 11 |
| [40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/) | review | >400 AMC genes, about 40% extended motor unit, AR titinopathy most frequent, about 50% undiagnosed | section 10 |
| [40947408](https://pubmed.ncbi.nlm.nih.gov/40947408/) | guideline | 2025 Chinese expert consensus definition and management goals | sections 10 and 12 |
| [41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/), [40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/), [41572728](https://pubmed.ncbi.nlm.nih.gov/41572728/) | human clinical | PIEZO2 DAIPT and Marden-Walker phenotypes | differential diagnosis |
| [40600006](https://pubmed.ncbi.nlm.nih.gov/40600006/), [42499216](https://pubmed.ncbi.nlm.nih.gov/42499216/), [40048676](https://pubmed.ncbi.nlm.nih.gov/40048676/) | human clinical | MYH3 spondylocarpotarsal synostosis, AFF3 KINSSHIP, NALCN CLIFAHDD | differential diagnosis |
| [42713086](https://pubmed.ncbi.nlm.nih.gov/42713086/) | human clinical | Ponseti outcomes, 75 children, 105 feet, median 5 against 8 casts, recurrence 7.9% against 21.4% | sections 11, 12, 13 |
| [42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/) | systematic review | 32 studies, 412 patients, 589 upper limb procedures | section 12 |
| [40894297](https://pubmed.ncbi.nlm.nih.gov/40894297/), [42978103](https://pubmed.ncbi.nlm.nih.gov/42978103/), [42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/), [41258731](https://pubmed.ncbi.nlm.nih.gov/41258731/), [41821200](https://pubmed.ncbi.nlm.nih.gov/41821200/), [42939945](https://pubmed.ncbi.nlm.nih.gov/42939945/) | human clinical | thumb, camptodactyly, triceps transfer, lower-extremity and hip management | section 12 |
| [40823691](https://pubmed.ncbi.nlm.nih.gov/40823691/), [42014259](https://pubmed.ncbi.nlm.nih.gov/42014259/), [40098141](https://pubmed.ncbi.nlm.nih.gov/40098141/) | human clinical | adult function and pain, SHAPE-UP psychometrics, pregnancy outcomes | sections 3, 11, 13 |
| [41111882](https://pubmed.ncbi.nlm.nih.gov/41111882/), [37792466](https://pubmed.ncbi.nlm.nih.gov/37792466/), [40706858](https://pubmed.ncbi.nlm.nih.gov/40706858/) | animal genomics | MYBPC1 as a livestock quantitative-trait and selection-signature locus, no contracture phenotype | section 14, F011 |

<i class="fa-solid fa-scale-balanced"></i> One point of apparent conflict in the literature resolves cleanly. Y247H and E248K increase N-terminal myosin binding ([PMID: 31025394](https://pubmed.ncbi.nlm.nih.gov/31025394/)) while L259P and L263R decrease it ([PMID: 31264822](https://pubmed.ncbi.nlm.nih.gov/31264822/)). Both directions cause disease, so the defect is loss of correct regulation of binding, with the direction of the affinity change secondary.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The DA1B evidence base is small. HPO frequencies (talipes 75%, hand contracture 42%, rocker bottom foot 25%) derive from a single 12-member kindred, so they carry wide uncertainty.

Only two variants are firmly established as DA1B alleles, and only 12 MYBPC1 missense variants are classified P/LP in ClinVar, so the clustering and conservation statistics rest on a dozen observations. The Fisher and binomial tests are exact and appropriate for those counts, and a single reclassification would still shift the odds ratios materially.

The conservation analysis used match and mismatch Smith-Waterman scoring in place of a BLOSUM matrix, which is adequate for sequences at 78-95% identity and coarse for the 32-43% identity paralogue comparison. The hotspot columns were unambiguous nonetheless.

The prevalence figure is an order-of-magnitude inference, not a measurement, because no registry separates DA1B from DA1A and MONDO:0013698 carries no MeSH or ICD code of its own (F011).

The mouse and zebrafish evidence models the tremor myopathy and the null phenotype. No mouse carries a classical DA1B allele, and the zebrafish work used transient morpholino knockdown.

No proteomic, metabolomic, epigenomic, single-cell or spatial dataset exists for this disease. No patient-derived iPSC or organoid model has been reported.

<i class="fa-solid fa-circle-question"></i> Three questions remain open. What molecular property decides whether an M-motif allele gives contractures (DA1B) or tremor (MYOTREM), given that W236R, L259P and L263R lie within 30 residues of each other. Whether DA1B substitutions alter PKA- or PKC-mediated M-motif phosphorylation, which would connect the structural lesion to a regulatable target. Whether the splice-variant composition expressed in a given muscle acts as a modifier of severity.

---

## Proposed follow-up

<i class="fa-solid fa-flask"></i> **Generate a knock-in mouse carrying a classical DA1B allele** (W236R or Y856H) and test whether the contracture phenotype, as opposed to the tremor phenotype, can be modelled. This is the largest single gap: every mammalian conclusion about DA1B currently crosses a phenotype boundary.

<i class="fa-solid fa-microscope"></i> **Measure fetal limb movement directly** in that model by ultrasound or ex vivo imaging across E14.5 to E18.5. Step 6A of the causal chain (reduced sarcomeric force leads to reduced fetal movement) is the weakest inferred link and is directly testable.

<i class="fa-solid fa-vial"></i> **Test PKA and PKC phosphorylation of the mutant M-motif.** Compare phosphorylation stoichiometry and the force overshoot response in skinned fibres carrying DA1B alleles against wild type, using the assay of [PMID: 30705121](https://pubmed.ncbi.nlm.nih.gov/30705121/). A positive result would identify a modifiable node.

<i class="fa-solid fa-dna"></i> **Apply the hotspot and paralogue-conservation criteria systematically to the 199 MYBPC1 VUS** in ClinVar to produce a ranked reclassification candidate list, combining PM1 from the 230-270 window with PP3 from paralogue invariance, then submit the list to ClinGen for curation.

<i class="fa-solid fa-chart-column"></i> **Map the DA1B against MYOTREM branch point.** Measure N-terminal myosin binding, stretch activation and sarcomere oscillation for all eight M-motif P/LP alleles side by side in one assay system. The existing measurements come from separate laboratories with different constructs, so the apparent direction split (increase for Y247H and E248K, decrease for L259P and L263R) has never been tested under one protocol.

<i class="fa-solid fa-database"></i> **Establish a DA1 registry that records the causal gene,** so DA1B-specific prevalence, penetrance and natural history can be measured instead of inferred. The existing multisite AMC registry protocol ([PMID: 36307157](https://pubmed.ncbi.nlm.nih.gov/36307157/)) provides the template and already links genotype to phenotype by whole genome sequencing.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist mybpc1 clinvar missense](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_clinvar_missense.csv)
- [OpenScientist mybpc1 gnomad v4](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_gnomad_v4.csv)
- [OpenScientist mybpc1 mmotif conservation](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_mybpc1_mmotif_conservation.csv)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_1B-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 33 |
| Quoted claims found in source | 32 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 42 |
| On topic | 17 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:25679999`: "we first identified two novel MYBPC1 mutations (c.1075G>A [p.E359K] and c.956C>T [p.P319L]) responsible for these Chinese DA2 families of which one introduced by germline mosacism"
  - closest text in source: "We performed follow-up DNA sequencing after linkage mapping and first identified two novel MYBPC1 mutations (c.1075G>A [p.E359K] and c.956C>T [p.P319L]) responsible for these Chinese DA2 families of which one introduced by germline mosacism"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42014259` (6 mentions) - Initial psychometric evaluation of an upper extremity arthrogryposis multiplex congenita-specific measure using Rasch analysis.
  - shared terms: arthrogryposis
- `PMID:42713086` (12 mentions) - Retrospective Comparative Analysis of Ponseti Method of Treatment for Idiopathic and Nonidiopathic Clubfoot: A 4 year follow-up study.
  - shared terms: arthrogryposis

Weighed against this report's own most characteristic terms: `mybpc1`, `da1b`, `muscle`, `allele`, `m-motif`, `contracture`, `disease`, `arthrogryposis`, `class`, `fa-solid`, `protein`, `gene`, `phenotype`, `variant`, `missense`, `residue`, `tremor`, `distal`, `e248k`, `normal`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 73 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 12 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013698` (6 mentions) - the report calls it "MONDO"; MONDO calls it **arthrogryposis, distal, type 1B**
- `DOID:0111598` (1 mention) - the report calls it "DOID"; DOID calls it **distal arthrogryposis type 1B**
- `NCIT:C15271` (4 mentions) - the report calls it "PMID: 41821200", "PMID: 42951736", "PMID: 42939945"; NCIT calls it **Liver Transplantation**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C15632` (1 mention) - the report calls it "analgesic therapy"; NCIT calls it **Chemotherapy**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C15271` - called "PMID: 41821200", "PMID: 42951736", "PMID: 42939945"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `ORPHA`, `GARD`.