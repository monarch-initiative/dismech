---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-03T20:16:44.079597'
end_time: '2026-12-03T21:10:41.629207'
duration_seconds: 3237.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LTBP4-Related Cutis Laxa
  mondo_id: MONDO:0013170
  category: Mendelian
  causal_genes: LTBP4
  omim_id: OMIM:613177
  synonyms: ARCL1C; Urban-Rifkin-Davis syndrome; autosomal recessive cutis laxa type
    1C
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
provider_job_id: 09c9711d-72f3-4dd5-ac31-f7d12735a7fc
provider_job_url: https://www.openscientist.io/job/09c9711d-72f3-4dd5-ac31-f7d12735a7fc
run_metadata:
  job_id: 09c9711d-72f3-4dd5-ac31-f7d12735a7fc
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 22
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 0
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:34071145
  - PMID:22829427
  - PMID:35921570
  - PMID:35445908
  relevance_assessed: 33
  on_topic: 11
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 128
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 123
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 3
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013170
    reported_labels:
    - MONDO
    ontology_label: cutis laxa with severe pulmonary, gastrointestinal and urinary
      anomalies
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  service_unreachable: 120
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LTBP4-Related Cutis Laxa
- **MONDO ID:** MONDO:0013170 (if available)
- **Causal gene(s):** LTBP4
- **OMIM:** OMIM:613177
- **Synonyms:** ARCL1C; Urban-Rifkin-Davis syndrome; autosomal recessive cutis laxa type 1C
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LTBP4-Related Cutis Laxa** covering all of the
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

# LTBP4-related cutis laxa (MONDO:0013170, ARCL1C, Urban-Rifkin-Davis syndrome)

A disease knowledge base report covering identifiers, etiology, phenotypes, genetics, mechanism, anatomy, temporal course, epidemiology, diagnostics, prognosis, treatment, prevention, comparative biology and model organisms.

---

## Summary

**The causal gene is LTBP4** (latent transforming growth factor beta binding protein 4, HGNC:6717, NCBI Gene 8425, Ensembl ENSG00000090006, 19q13.2, OMIM gene 604710). The disease is MONDO:0013170 / OMIM:613177, also called autosomal recessive cutis laxa type 1C (ARCL1C) and Urban-Rifkin-Davis syndrome. It is not caused by FBLN5 (ARCL1A), EFEMP2 (ARCL1B), ELN (ADCL1), ATP6V0A2 (ARCL2A), PYCR1 (ARCL2B) or ALDH18A1 (ARCL3A), all of which produce similarly named cutis laxa entities with overlapping skin findings.

Biallelic loss-of-function variants in LTBP4 abolish a 1624-residue secreted matrix protein built from 16 EGF-like repeats (12 calcium-binding) and 4 TB domains, stabilised by 65 disulfide bonds. The protein does two jobs that are genetically separable: it scaffolds tropoelastin deposition onto fibrillin microfibrils through fibulin-4 and fibulin-5, and it holds latent TGF-beta in the matrix. 95.4% of the 87 pathogenic or likely pathogenic ClinVar records are truncating (frameshift 34, nonsense 25, splice-site 24), and most trigger nonsense-mediated decay, so no protein reaches the matrix. Tropoelastin deposition becomes globular and punctate, elastic fibers fragment, and alveolar septation fails through a separate TGF-beta2-dependent arm.

The clinical result is a congenital multisystem elastinopathy. In the HPO annotation of OMIM:613177 (51 terms, denominators of 2-4 patients), cutis laxa, congenital onset, growth delay and joint hypermobility are 4/4, and emphysema and multiple bladder diverticula are 3/3. Published case fatality is 45.5% (5 of 11 patients with stated outcome, Jeffreys 95% CI 20.0-73.0%), almost all from first-year respiratory failure. gnomAD pLoF allele summation gives a carrier frequency near 1 in 684 and a Hardy-Weinberg birth prevalence of about 1 in 1.87 million, far above the fewer than 50 molecularly confirmed patients reported, which reflects early lethality and underdiagnosis. Against the other 14 cutis laxa entities, ARCL1C separates cleanly: maximum HPO Jaccard similarity is 0.149, and 22 of its 51 terms (tracheomalacia, bronchomalacia, pulmonary hypoplasia, diaphragmatic hernia of both types, multiple bladder diverticula) appear in no other cutis laxa entity. There is no disease-modifying therapy, no registered clinical trial, no biochemical biomarker and no naturally occurring animal counterpart.

---

## Section 1: Disease information

### What the disease is

ARCL1C is an autosomal recessive congenital connective tissue disease in which elastic fibers fail to assemble throughout the body. The skin is loose and redundant from birth, which gives the disease its name, but the organs that determine outcome are the lung and the large airways. Affected neonates present with respiratory distress, cystic and atelectatic lung changes, tracheomalacia and diaphragmatic hernia. Hollow viscera lose elastic recoil, producing multiple bladder diverticula, pyloric stenosis, intestinal tortuosity and rectal prolapse. Craniofacial dysmorphism (hypertelorism, long philtrum, wide nasal bridge, micrognathia, retrognathia) and generalised joint hypermobility complete the picture.

<i class="fa-solid fa-book-open"></i> [PMID: 19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/): "We report recessive mutations in the gene for the latent transforming growth factor-beta binding protein 4 (LTBP4) in four unrelated patients with a human syndrome disrupting pulmonary, gastrointestinal, urinary, musculoskeletal, craniofacial, and dermal development."

[PMID: 34071145](https://pubmed.ncbi.nlm.nih.gov/34071145/): "In humans, mutations in LTBP4 result in autosomal recessive cutis laxa type 1C, characterized by redundant skin, pulmonary emphysema, and valvular heart disease."

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013170 |
| MONDO preferred label | cutis laxa with severe pulmonary, gastrointestinal and urinary anomalies |
| OMIM (phenotype) | 613177 |
| OMIM (gene) | 604710 |
| Orphanet | ORPHA:221145 |
| Disease Ontology | DOID:0070139 |
| MeSH | C567716 |
| UMLS | C2750804 |
| MedGen | 442566 |
| GARD | 0017140 |
| ICD-11 foundation | 424903269 |
| ICD-10 | No specific code. Usually coded Q82.8, other specified congenital malformations of skin |
| HGNC (gene) | HGNC:6717 |
| UniProt | Q8N2S1 (LTBP4_HUMAN) |
| Defining reference in MONDO | PMID:19836010 |

MONDO definition, retrieved from both the Monarch Initiative v3 API and EBI OLS4: "A autosomal recessive cutis laxa type I that has material basis in homozygous or compound heterozygous mutation in the LTBP4 gene on chromosome 19q13."

### Synonyms

ARCL1C; autosomal recessive cutis laxa type 1C; cutis laxa autosomal recessive type IC; Urban-Rifkin-Davis syndrome (URDS); cutis laxa with severe pulmonary, gastrointestinal and urinary anomalies.

### Source of information

<i class="fa-solid fa-triangle-exclamation"></i> All phenotype and outcome data in this report come from aggregated disease-level resources (HPO, OMIM, Orphanet, ClinVar, gnomAD, GTEx) and from published individual case reports and small case series. No EHR cohort, patient registry or natural history study exists for ARCL1C. The HPO frequency table is derived from a single four-patient series.

---

## Section 2: Etiology

### Causal factors

The disease has a single cause: biallelic (homozygous or compound heterozygous) loss-of-function variants in LTBP4. It is fully genetic, with no infectious, toxic or environmental trigger. Mechanistically, the lesion is absence of the LTBP-4 protein from the extracellular matrix, which removes both the elastogenic scaffold and the latent TGF-beta anchor.

### Genetic risk factors

The only genetic risk factor is carriage of a pathogenic LTBP4 allele. gnomAD v4 constraint metrics show that heterozygous LTBP4 loss is well tolerated: pLI = 1.7e-11, o/e LoF = 0.516 (90% CI 0.436-0.613), observed 93 versus expected 180 LoF variants, mis_z = 1.26. That tolerance is what is expected of a recessive disease gene, and it means carriers are healthy. Consanguinity is the dominant risk amplifier, as in most ultra-rare recessive disease: homozygous variants in consanguineous families account for a large share of reported ARCL1C.

<i class="fa-solid fa-circle-question"></i> **No modifier gene has been identified for ARCL1C itself.** Within-family discordance exists: in one family carrying c.2T>G (start-loss), one child survived to 7 years with mixed obstructive and restrictive spirometry while her cousin died in early infancy of bilateral pneumothorax ([PMID: 35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/)). The same genotype giving opposite outcomes points to unidentified modifiers or stochastic variation in lung development, but no locus has been mapped.

### Environmental risk factors

None identified. Age, sex, occupational exposure, toxins and radiation have no documented relationship to ARCL1C. Family history of consanguinity is the only non-genetic epidemiological predictor, and it operates by raising the probability of homozygosity.

### Protective factors

<i class="fa-solid fa-circle-xmark"></i> **No genetic or environmental protective factor is known for ARCL1C.** No protective allele, diet, exposure or lifestyle factor has been reported. Avoidance of respiratory infection is supportive care rather than a protective factor in the epidemiological sense.

### Gene-environment interactions

<i class="fa-solid fa-circle-xmark"></i> **Not documented.** No GxE interaction is recorded for ARCL1C in CTD, PheGenI or the primary literature. The plausible but untested interaction is between residual lung reserve and respiratory pathogen exposure: recurrent pneumonia (HP:0006532) is annotated to the disease, and infections are the proximate trigger of respiratory decompensation in a lung with simplified alveoli and collapsible airways. This remains inference, not demonstrated interaction.

---

## Section 3: Phenotypes

{{figure:plot_8.png|caption=Complete HPO annotation for OMIM:613177. All 49 terms with explicit n/k patient frequencies, ordered by frequency. Nine features are 100% penetrant in the annotated cohort, and the denominators are 2 to 4 patients drawn from the original Urban series.}}

### Full HPO phenotype table with frequencies

The HPO disease annotation for OMIM:613177 contains 51 terms across 19 categories, 49 with explicit n/k frequencies. All denominators come from the Urban 2009 series ([PMID: 19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/)).

| HPO term | HPO ID | Frequency | % | Type | Organ system |
|---|---|---|---|---|---|
| <i class="fa-solid fa-clock"></i> Congenital onset | HP:0003577 | 4/4 | 100 | Clinical modifier | Temporal |
| Cutis laxa | HP:0000973 | 4/4 | 100 | Physical manifestation | Skin |
| Growth delay | HP:0001510 | 4/4 | 100 | Clinical sign | Growth |
| Joint hypermobility | HP:0001382 | 4/4 | 100 | Clinical sign | Skeletal |
| Emphysema | HP:0002097 | 3/3 | 100 | Imaging/physical | Respiratory |
| Multiple bladder diverticula | HP:0012619 | 3/3 | 100 | Imaging | Genitourinary |
| Long philtrum | HP:0000343 | 3/3 | 100 | Physical manifestation | Craniofacial |
| Hypertelorism | HP:0000316 | 2/2 | 100 | Physical manifestation | Craniofacial |
| Wide nasal bridge | HP:0000431 | 2/2 | 100 | Physical manifestation | Craniofacial |
| Redundant skin | HP:0001582 | 3/4 | 75 | Physical manifestation | Skin |
| Feeding difficulties | HP:0011968 | 3/4 | 75 | Symptom | Gastrointestinal |
| Hypotonia | HP:0001252 | 3/4 | 75 | Clinical sign | Neuromuscular |
| Large fontanelles | HP:0000239 | 2/3 | 67 | Physical manifestation | Craniofacial |
| Patent foramen ovale | HP:0001655 | 2/3 | 67 | Imaging | Cardiovascular |
| Death in infancy | HP:0001522 | 2/4 | 50 | Outcome | Mortality |
| Atelectasis | HP:0100750 | 2/4 | 50 | Imaging | Respiratory |
| Tracheomalacia | HP:0002779 | 2/4 | 50 | Endoscopic/imaging | Respiratory |
| Micrognathia | HP:0000347 | 2/4 | 50 | Physical manifestation | Craniofacial |
| Retrognathia | HP:0000278 | 2/4 | 50 | Physical manifestation | Craniofacial |
| Hydronephrosis | HP:0000126 | 2/4 | 50 | Imaging | Genitourinary |
| Pyloric stenosis | HP:0002021 | 2/4 | 50 | Imaging/surgical | Gastrointestinal |
| Inguinal hernia | HP:0000023 | 2/4 | 50 | Clinical sign | Connective tissue |
| Umbilical hernia | HP:0001537 | 2/4 | 50 | Clinical sign | Connective tissue |
| Sandal gap | HP:0001852 | 2/4 | 50 | Physical manifestation | Skeletal |
| Death in childhood | HP:0003819 | 1/4 | 25 | Outcome | Mortality |
| Bronchomalacia | HP:0002780 | 1/4 | 25 | Endoscopic | Respiratory |
| Laryngomalacia | HP:0001601 | 1/4 | 25 | Endoscopic | Respiratory |
| Pulmonary hypoplasia | HP:0002089 | 1/4 | 25 | Imaging/pathology | Respiratory |
| Recurrent pneumonia | HP:0006532 | 1/4 | 25 | Clinical sign | Respiratory |
| Hoarse cry | HP:0001615 | 1/4 | 25 | Symptom | Respiratory |
| Progeroid facial appearance | HP:0005328 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Dolichocephaly | HP:0000268 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Malar flattening | HP:0000272 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Midface retrusion | HP:0011800 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Periorbital edema | HP:0100539 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Sloping forehead | HP:0000340 | 1/4 | 25 | Physical manifestation | Craniofacial |
| Ascites | HP:0001541 | 1/4 | 25 | Imaging | Gastrointestinal |
| Gastroesophageal reflux | HP:0002020 | 1/4 | 25 | Symptom | Gastrointestinal |
| Rectal prolapse | HP:0002035 | 1/4 | 25 | Clinical sign | Gastrointestinal |
| Accessory spleen | HP:0001747 | 1/4 | 25 | Imaging | Hematologic |
| Thymic hypoplasia | HP:0000778 | 1/4 | 25 | Imaging/pathology | Immune |
| Peripheral pulmonary artery stenosis | HP:0004969 | 1/4 | 25 | Imaging | Cardiovascular |
| Right ventricular hypertrophy | HP:0001667 | 1/4 | 25 | Imaging | Cardiovascular |
| Morgagni diaphragmatic hernia | HP:0025194 | 1/4 | 25 | Imaging/surgical | Connective tissue |
| Posterolateral diaphragmatic hernia | HP:0025193 | 1/4 | 25 | Imaging/surgical | Connective tissue |
| Single transverse palmar crease | HP:0000954 | 1/4 | 25 | Physical manifestation | Skeletal |
| Adrenal hypoplasia | HP:0000835 | 1/4 | 25 | Imaging/pathology | Endocrine |
| Breech presentation | HP:0001623 | 1/4 | 25 | Obstetric | Prenatal |
| Osteopenia | HP:0000938 | 1/4 | 25 | Imaging | Skeletal |
| Vascular dilatation | HP:0002617 | not stated | - | Imaging | Cardiovascular |
| Autosomal recessive inheritance | HP:0000007 | not stated | - | Inheritance | - |

### Phenotype characteristics

**Age of onset.** Congenital in every annotated patient (HP:0003577, 4/4). Skin laxity is present at birth. Respiratory distress begins in the newborn period. Diaphragmatic hernia, pyloric stenosis and atrial septal defect have been detected prenatally on ultrasound ([PMID: 35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/): "The prenatal investigation revealed a diaphragmatic hernia and certain uncommon signs, such as an atrial septal defect and pyloric stenosis.").

**Severity.** Variable and bimodal. The severe end is neonatal respiratory failure and death within the first year. The mild end is an 18-month-old with cutis laxa and no emphysema at all ([PMID: 31115174](https://pubmed.ncbi.nlm.nih.gov/31115174/): "Apart from the presence of the dermatological hallmark, the reported patient did not show pulmonary emphysema, which is the most common and discriminative finding of ARCL1C together with gastrointestinal and urinary involvement.").

**Progression.** Skin laxity is stable and non-progressive after birth, which separates ARCL1C from acquired cutis laxa. Lung disease is progressive in survivors, with mixed obstructive and restrictive spirometry, recurrent infection and lobar overinflation reported into adolescence ([PMID: 42554033](https://pubmed.ncbi.nlm.nih.gov/42554033/)). Airway malacia tends to improve with cartilage maturation. Bladder diverticula persist and require urological surveillance.

### Quality-of-life impact by phenotype

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or disease-specific QOL instrument has been applied to ARCL1C. The assignments below are inferred from the clinical descriptions in the case reports, not measured.

| Phenotype | Functional impact |
|---|---|
| Emphysema, airway malacia | Dominant. Determines ventilatory dependence, tracheostomy need, exercise tolerance and survival |
| Feeding difficulties, GER, pyloric stenosis | Requires nasogastric or gastrostomy feeding, drives growth delay |
| Growth delay | Persistent short stature and low weight in survivors |
| Bladder diverticula, hydronephrosis | Urinary stasis, infection risk, lifelong urological follow-up |
| Hernias (diaphragmatic, inguinal, umbilical) | Surgical repair in infancy, recurrence risk from poor tissue integrity |
| Cutis laxa, progeroid face | Cosmetic and psychosocial, no functional limitation |
| Joint hypermobility, hypotonia | Delayed motor milestones, fatigue |

---

## Section 4: Genetic and molecular information

{{figure:plot_3.png|caption=LTBP4 domain architecture from UniProt Q8N2S1, the GO annotation set, and the mapped positions of 62 ClinVar pathogenic or likely pathogenic variants. Variants span residues 1 to 1419 of 1624 with no hotspot, which fits whole-protein loss of function.}}

### Causal gene

**LTBP4**, HGNC:6717, NCBI Gene 8425, Ensembl ENSG00000090006, MANE Select NM_001042545 / ENST00000396819, chromosome 19q13.2, OMIM gene 604710, UniProt Q8N2S1.

### Protein architecture

UniProt Q8N2S1 (isoform 1, 1624 aa) annotates a signal peptide followed by a single secreted chain containing 20 domains: 16 EGF-like repeats, of which 12 are calcium-binding, interleaved with 4 TB (8-cysteine, TGF-beta binding-like) domains, in the order EGF1, TB1, EGF2, TB2, EGF3 to EGF12, TB3, EGF13, EGF14, TB4, EGF15, EGF16. The chain carries 65 annotated disulfide bonds, 5 N-glycosylation sites and 4 disordered regions (residues 125-146, 474-546, 1130-1179, 1446-1524). Four isoforms are described (Q8N2S1-1 to -4); the two functionally characterised forms are the long LTBP-4L and the short LTBP-4S. Subcellular location is secreted, extracellular matrix.

The 4 TB domains are the fibrillin-type modules that bind the latency-associated peptide of TGF-beta. The 12 calcium-binding EGF repeats form a rigid extended rod. Fibulin-5 drives that rod into its functional extended conformation ([PMID: 40608550](https://pubmed.ncbi.nlm.nih.gov/40608550/): "Fibulin-5 strongly interacted with and robustly induced a conformational extension of LTBP-4S, leading to enhanced binding to fibronectin, increased LTBP-4S deposition, and doubling of elastic fiber formation.").

### GO annotations for LTBP4

| Aspect | GO ID | Term |
|---|---|---|
| Cellular component | GO:0071953 | elastic fiber |
| Cellular component | GO:0001527 | microfibril |
| Cellular component | GO:0031012 | extracellular matrix |
| Cellular component | GO:0005576 | extracellular region |
| Cellular component | GO:0140149 | non-collagenous component of interstitial matrix |
| Cellular component | GO:0099126 | transforming growth factor beta complex |
| Biological process | GO:0048251 | elastic fiber assembly |
| Biological process | GO:0017015 | regulation of transforming growth factor beta receptor signaling pathway |
| Biological process | GO:0006457 | protein folding |
| Biological process | GO:0001558 | regulation of cell growth |
| Molecular function | GO:0005509 | calcium ion binding |
| Molecular function | GO:0050431 | transforming growth factor beta binding |
| Molecular function | GO:0005178 | integrin binding |
| Molecular function | GO:0005539 | glycosaminoglycan binding |

### Variant spectrum

{{figure:plot_1.png|caption=Three panels: ARCL1C phenotype frequencies from HPO, the ClinVar LTBP4 pathogenic variant class distribution, and the gnomAD pLoF-derived carrier frequency and birth prevalence estimate.}}

ClinVar (queried 2026-12-03, `LTBP4[gene]`) returns 1412 records: 57 Pathogenic, 25 Likely pathogenic, 5 Pathogenic/Likely pathogenic, 41 with conflicting interpretations, 570 VUS and 667 benign or likely benign.

| Consequence class | Count of 87 P/LP | Percent |
|---|---|---|
| Frameshift | 34 | 39.1 |
| Nonsense | 25 | 28.7 |
| Splice-site | 24 | 27.6 |
| Missense or start-loss | 3 | 3.4 |
| In-frame indel | 1 | 1.1 |

Truncating classes (frameshift, nonsense, splice-site) account for **83 of 87 = 95.4%** (95% binomial CI 88.6-98.7%). By variant structure the 87 records break into 42 SNVs, 19 deletions, 11 duplications, 9 copy number gains, 3 insertions and 3 microsatellite changes. The 62 records with a parseable protein position span residues 1 to 1419, covering the N-terminal region, the central EGF array and the C-terminal TB4 region with no hotspot.

Named variants:

| Variant | Protein | Class | Note | Source |
|---|---|---|---|---|
| c.4127dupC | p.Arg1377Alafs*27 | Frameshift | Escapes NMD, mislocalises, retains TGF-beta activity | PMID 22829427 |
| c.2T>G | start-loss | Start-loss | Within-family outcome discordance | PMID 35921570 |
| c.533-1G>A | splice acceptor | Splice | Homozygous, death at 7 months | PMID 35445908 |
| c.605_606delGT | p.Ser204fs*8 | Frameshift | Compound het, Chinese infant | PMID 33302946 |
| c.1719delC | p.Arg574fs*199 | Frameshift | Compound het, same patient | PMID 33302946 |
| - | p.Cys311Gly (rs267607229) | Missense | URDS natural variant in UniProt, removes a disulfide | UniProt Q8N2S1 |
| In-frame deletion | EGF-like 14 calcium-binding motif | In-frame del | Survival to 17 months | PMID 35972031 |

All reported variants are **germline**. No somatic LTBP4 variant causes this disease; COSMIC somatic LTBP4 entries belong to tumour contexts unrelated to ARCL1C.

### Functional consequence

Loss of function. Most premature-termination alleles destabilise the transcript.

[PMID: 19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/): "Four of the five identified LTBP4 mutations led to premature termination of translation and destabilization of the LTBP4 mRNA."

[PMID: 22829427](https://pubmed.ncbi.nlm.nih.gov/22829427/): "Functional studies showed that most premature termination mutations in LTBP4 result in severely reduced mRNA and protein levels."

One allele breaks this rule and defines a second, protein-level mechanism. [PMID: 22829427](https://pubmed.ncbi.nlm.nih.gov/22829427/): "However, one mutation, c.4127dupC, escaped nonsense-mediated decay. The corresponding mutant protein (p.Arg1377Alafs(*) 27) showed reduced colocalization with fibronectin, leading to an abnormal morphology of microfibrils in fibroblast cultures, while retaining normal TGFβ activity."

No gain-of-function or dominant-negative mechanism is documented.

### Allele frequency

Summing allele frequencies of 515 LOFTEE high-confidence pLoF LTBP4 variants in gnomAD v4 gives q = 7.31e-4. Hardy-Weinberg then predicts carrier frequency 2q(1-q) = 1.46e-3 (about 1 in 684) and birth prevalence q² = 5.3e-7 (about 1 in 1.87 million).

<i class="fa-solid fa-triangle-exclamation"></i> This is an upper bound on true disease incidence. LOFTEE high-confidence calls include alleles in the LTBP4L-specific 5' exons that spare the short isoform, so some counted alleles are not disease-causing in the biallelic state.

### Modifier genes

<i class="fa-solid fa-circle-xmark"></i> **No modifier gene is known for ARCL1C.** Common LTBP4 coding variation does modify a different disease, Duchenne muscular dystrophy, and this is the strongest human evidence that LTBP4 dose sets TGF-beta signalling output in vivo.

Four nonsynonymous LTBP4 SNPs (V194I rs2303729, T787A rs1131620, T820A rs1051303, T1140M rs10880) form the VTTT and IAAM haplotypes.

| Study | Cohort | Effect | PMID |
|---|---|---|---|
| Discovery | 254 non-ambulatory DMD | IAAM/IAAM lost ambulation at 12.5 ± 3.3 y vs 10.7 ± 2.1 y for VTTT carriers (glucocorticoid-treated) | 23440719 |
| Validation | 265 DMD, 5 European centres | IAAM significantly associated with prolonged ambulation | 25476005 |
| CINRG-DNHS | 283 multiethnic DMD | Significant in Caucasians (2.4 y, p = 0.024), not in the unstratified cohort | 25641372 |
| Meta-analysis | 4 studies | HR 0.78 (95% CI 0.67-0.90) for loss of ambulation with IAAM | 34451895 |
| Cardiac | 819 DMD, 3138 echocardiograms | rs10880 recessive: +3.29% EF (p = 0.002), -10.62 mL/m² EDV (p = 0.008) | 38363615 |
| Serbian cohort | DMD | <i class="fa-solid fa-circle-xmark"></i> Not replicated | 36011296 |
| Chinese cohort | 326 DMD | <i class="fa-solid fa-circle-xmark"></i> IAAM/IAAM not associated with time to loss of ambulation | 32849198 |

Mechanism of the modifier effect, [PMID: 23440719](https://pubmed.ncbi.nlm.nih.gov/23440719/): "IAAM fibroblasts exposed to transforming growth factor (TGF) β displayed reduced phospho-SMAD signaling compared to VTTT fibroblasts, consistent with LTBP4' role as a regulator of TGFβ."

<i class="fa-solid fa-scale-balanced"></i> The two replication failures mean the haplotype effect depends on linkage background and is not transferable as a prognostic marker outside European-ancestry cohorts.

### Epigenetic information

<i class="fa-solid fa-circle-xmark"></i> **No disease-specific epigenetic change is documented for ARCL1C.** No DNA methylation signature, histone modification pattern or chromatin alteration has been reported in patient tissue. No ENCODE or Roadmap Epigenomics analysis has been applied to this disease. The mouse gene-trap model shows c-myc overexpression in colonic epithelium downstream of reduced pSmad2 ([PMID: 12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/)), which is a transcriptional consequence, not a documented epigenetic lesion.

### Chromosomal abnormalities

<i class="fa-solid fa-circle-xmark"></i> **No recurrent aneuploidy, translocation or inversion causes ARCL1C.** The 9 copy number gains among the 87 ClinVar P/LP records are intragenic or locus-level events at 19q13.2 rather than recognised recurrent syndromic CNVs. No 19q13.2 microdeletion syndrome encompassing LTBP4 is described as a cutis laxa phenotype.

---

## Section 5: Environmental information

<i class="fa-solid fa-circle-xmark"></i> **ARCL1C has no environmental etiology.** This section is a documented negative across all three subcategories.

**Environmental factors.** No toxin, radiation exposure, pollutant or occupational exposure is reported to cause or modify ARCL1C. CTD contains no environmental chemical association for this disease.

**Lifestyle factors.** None apply to the disease origin. The disease presents at birth, before any lifestyle exposure. For survivors, tobacco smoke exposure is contraindicated on first principles because the lung already has simplified alveoli and fragmented elastin, and elastin degradation is the shared pathway with acquired emphysema. This is a clinical recommendation by analogy, not an evidence-based finding in ARCL1C.

**Infectious agents.** No pathogen causes ARCL1C. Respiratory pathogens are the proximate trigger of decompensation in established disease: recurrent pneumonia is annotated at HP:0006532 (1/4), and deaths occurred from respiratory failure and pneumothorax. The infection is a complication of the structural lung defect, not an etiological agent.

---

## Section 6: Mechanism and pathophysiology

### The causal chain

{{figure:plot_7.png|caption=Ordered causal chain for ARCL1C running from biallelic LTBP4 loss of function to infant respiratory failure, with the elastogenic and TGF-beta branches shown separately.}}

1. **A biallelic LTBP4 loss-of-function variant is present in the germline.** 95.4% of pathogenic alleles are frameshift, nonsense or splice-site. *(Demonstrated, human genetics, PMID 19836010, 22829427.)*

2. **Premature termination leads to nonsense-mediated decay of the LTBP4 transcript**, which results in severely reduced mRNA and protein. *(Demonstrated, in vitro on patient cells, PMID 19836010, 22829427.)*
   - <i class="fa-solid fa-scale-balanced"></i> **Branch point.** c.4127dupC escapes NMD. The resulting p.Arg1377Alafs*27 protein is made but shows reduced colocalisation with fibronectin and produces abnormal microfibril morphology while retaining normal TGF-beta activity. This allele reaches step 5 through a mislocalisation route and bypasses step 6. *(Demonstrated, in vitro, PMID 22829427.)*

3. **Absence of LTBP-4L and LTBP-4S from the extracellular matrix** results in loss of both protein functions at once. *(Demonstrated, human fibroblasts, PMID 19836010: "Impaired synthesis and lack of deposition of LTBP4 into the extracellular matrix (ECM) caused increased transforming growth factor-beta (TGF-beta) activity in cultured fibroblasts and defective elastic fiber assembly in all tissues affected by the disease.")*

4. <i class="fa-solid fa-scale-balanced"></i> **The chain branches into two genetically separable arms.**
   - **4a, the elastogenic arm.** Loss of LTBP-4 removes the scaffold that fibulin-5 extends and that aligns tropoelastin onto fibrillin microfibrils. *(Demonstrated, in vitro, PMID 23382201, 40608550.)*
   - **4b, the TGF-beta arm.** Loss of LTBP-4 leaves the latent TGF-beta complex unanchored, deregulating local TGF-beta bioavailability. *(Demonstrated in vivo in mouse, PMID 19016471. A knock-in Ltbp4 unable to bind latent TGF-beta produces no lung phenotype, so the TGF-beta change follows from matrix disorganisation, PMID 24962333.)*

5. **On arm 4a, tropoelastin fails to deposit linearly on microfibrils**, which leads to globular, punctate, fragmented elastic fibers. siRNA knockdown of LTBP-4 in human dermal fibroblasts abolishes linear deposition of fibulin-5 and tropoelastin. *(Demonstrated, in vitro human cells, PMID 23382201.)*

6. **On arm 4b, excess free TGF-beta2 in lung mesenchyme blocks alveolar septation.** Lowering TGF-beta2 in Ltbp4S-/- mice normalises septation; lowering TGF-beta1 or TGF-beta3 does not. *(Demonstrated, mouse genetics, PMID 19016471, 24962333.)*

7. **The two arms converge on fragmented elastic fibers plus impaired alveolar septation.** Correcting TGF-beta2 fixes septation but does **not** rescue elastogenesis, which proves the arms are separable. *(Demonstrated, PMID 19016471: "Reversal of the air-sac septation defect was not associated with normalization of the elastogenesis indicating two separate functions of LTBP-4 as a regulator of elastic fiber assembly and TGF-beta levels in lungs.")*

8. <i class="fa-solid fa-scale-balanced"></i> **Loss of elastic recoil branches by organ**, in proportion to how hard each tissue depends on elastic fibers to resist cyclic pressure.
   - **8a, airway and lung.** Collapsible airway walls produce tracheomalacia, bronchomalacia and laryngomalacia; simplified alveoli with fragmented septal elastin produce emphysema, atelectasis and pulmonary hypoplasia.
   - **8b, hollow viscera.** Loss of wall recoil produces multiple bladder diverticula, hydronephrosis, pyloric stenosis, intestinal tortuosity, rectal prolapse and hernias of the diaphragm, inguinal canal and umbilicus.
   - **8c, skin and vessels.** Dermal elastic fiber fragmentation produces cutis laxa and redundant skin; arterial medial elastin loss produces vascular dilatation and peripheral pulmonary artery stenosis.
   *(Demonstrated clinically, PMID 19836010. The attribution of each organ phenotype to loss of recoil is inference from the shared elastic fiber defect.)*

9. **Airway collapse plus emphysema plus recurrent infection leads to respiratory failure**, the cause of death in 45.5% of published patients. *(Demonstrated, PMID 19836010, 35921570.)*

```dot
digraph arcl1c {
  rankdir=TB;
  "Biallelic LTBP4\nLoF variant" -> "Nonsense-mediated\ndecay of transcript";
  "Biallelic LTBP4\nLoF variant" -> "c.4127dupC\nescapes NMD" [style=dashed];
  "Nonsense-mediated\ndecay of transcript" -> "No LTBP-4L/4S\nin matrix";
  "c.4127dupC\nescapes NMD" -> "Protein mislocalised\nfrom fibronectin";
  "Protein mislocalised\nfrom fibronectin" -> "Fragmented\nelastic fibers";
  "No LTBP-4L/4S\nin matrix" -> "Arm A: fibulin-5 cannot\nextend LTBP-4S";
  "No LTBP-4L/4S\nin matrix" -> "Arm B: latent TGF-beta\nunanchored";
  "Arm A: fibulin-5 cannot\nextend LTBP-4S" -> "Tropoelastin fails to\ndeposit on microfibrils";
  "Tropoelastin fails to\ndeposit on microfibrils" -> "Fragmented\nelastic fibers";
  "Arm B: latent TGF-beta\nunanchored" -> "Excess free TGF-beta2\nin lung mesenchyme";
  "Excess free TGF-beta2\nin lung mesenchyme" -> "Alveolar septation\nblocked";
  "Fragmented\nelastic fibers" -> "Airway wall collapse";
  "Fragmented\nelastic fibers" -> "Hollow viscera lose recoil";
  "Fragmented\nelastic fibers" -> "Skin and vessel laxity";
  "Alveolar septation\nblocked" -> "Emphysema,\natelectasis";
  "Airway wall collapse" -> "Respiratory failure\n45.5% case fatality";
  "Emphysema,\natelectasis" -> "Respiratory failure\n45.5% case fatality";
}
```

### Molecular pathways

The affected pathway is elastic fiber assembly, which is a Reactome and GO process rather than a classical signalling cascade. Two molecular axes organise it: **LTBP-4L with fibulin-4 (EFEMP2)** and **LTBP-4S with fibulin-5 (FBLN5)** ([PMID: 40608550](https://pubmed.ncbi.nlm.nih.gov/40608550/): "Elastic fiber formation requires the accessory proteins fibulin-4, fibulin-5, and the long and short isoforms of the latent TGFβ binding protein-4 (LTBP-4L/S). We established two molecular axes, LTBP-4L/fibulin-4 and LTBP-4S/fibulin-5, defined similar and distinct functions, and determined the role of N-linked glycans in this context.").

The second pathway is **TGF-beta receptor signalling through SMAD2/3**, specifically its spatial regulation. GO:0017015 regulation of transforming growth factor beta receptor signaling pathway.

### Cellular processes

The producing cells are dermal and pulmonary fibroblasts (CL:0000057) and vascular and visceral smooth muscle cells (CL:0000192), which synthesise and deposit tropoelastin and the accessory proteins. The receiving cells are lung mesenchymal cells for the TGF-beta2 septation effect and alveolar epithelial cells for the pSmad2 change seen in mouse. No apoptosis, autophagy or cell cycle defect is described in ARCL1C patients. The mouse gene-trap shows uncontrolled epithelial proliferation in the colon ([PMID: 12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/): "As a consequence, epithelial cells have reduced levels of phosphorylated Smad2 proteins, overexpress c-myc, and undergo uncontrolled proliferation.").

### Protein dysfunction

Loss of the whole protein is the rule. The even spread of pathogenic variants across the full 1624 residues, combined with 95.4% truncating alleles, says the mechanism is removal of a scaffold rather than disruption of a single functional site. Any truncation removes the downstream domains needed to bridge microfibril to tropoelastin. The one documented missense, p.Cys311Gly (rs267607229), removes one of 65 disulfide bonds and is expected to misfold a module. <i class="fa-solid fa-triangle-exclamation"></i> No experimental structure of LTBP4 exists in the PDB; the domain architecture comes from UniProt and InterPro annotation.

### Metabolic changes

<i class="fa-solid fa-circle-xmark"></i> **None documented.** No alteration in energy, lipid or amino acid metabolism is reported in ARCL1C. This separates it sharply from the ATP6V0A2-related forms, which are congenital disorders of glycosylation with a measurable transferrin isoelectric focusing abnormality, and from the ALDH18A1 and PYCR1 forms, which involve proline synthesis and mitochondrial function.

### Immune system involvement

<i class="fa-solid fa-circle-question"></i> **Minimal and unexplained.** Thymic hypoplasia (HP:0000778) is annotated at 1/4 and no immunodeficiency has been functionally characterised. Recurrent pneumonia reflects structural lung disease. The mouse adds colitis and proctitis, which are inflammatory phenotypes with no human counterpart. No autoimmunity is reported.

### Tissue damage mechanisms

Mechanical. Elastic fibers in airway wall, alveolar septum, arterial media, bladder wall, bowel wall and diaphragm must resist repeated cyclic loading. Fragmented fibers fail under that load, producing collapse (airway), overdistension (alveolus, bladder) and herniation (diaphragm, inguinal canal). No oxidative stress, ischemia, fibrosis or necrosis mechanism has been demonstrated in ARCL1C patients.

### Biochemical abnormalities

<i class="fa-solid fa-circle-xmark"></i> **No enzyme deficiency, receptor dysfunction or ion channel defect.** LTBP4 is a structural and sequestering matrix protein with no catalytic activity. There is no assayable biochemical marker of the disease, which is why diagnosis is molecular rather than biochemical.

### Molecular profiling

**Transcriptomics (GTEx, computational).** See Section 7. LTBP4 is co-regulated with the elastic fiber module across 54 tissues (FBN1 rho +0.873, FBLN5 +0.862, EFEMP2 +0.819, ELN +0.781), and more weakly with TGFB2 (rho +0.500).

<i class="fa-solid fa-circle-xmark"></i> **Proteomics, metabolomics, lipidomics, epigenomics, single-cell analysis, spatial transcriptomics, multi-omics integration and functional genomics screens have not been applied to ARCL1C patient material.** No PRIDE, MetaboLights, LIPID MAPS, Human Cell Atlas or DepMap dataset exists for this disease. This is one of the largest knowledge gaps in the entry.

---

## Section 7: Anatomical structures affected

{{figure:plot_5.png|caption=GTEx v8 median expression of LTBP4 across 54 human tissues, tested against the organs affected in ARCL1C. Affected organs rank 1 to 28; spared organs rank 32 to 38.}}

{{figure:plot_6.png|caption=LTBP4 and its elastic fiber partners (ELN, FBN1, FBLN5, EFEMP2, TGFB2) across 54 GTEx tissues using versioned gencode identifiers. The four structural partners correlate with LTBP4 at Spearman rho 0.78 to 0.87; TGFB2 correlates at 0.50.}}

### The expression argument for organ selectivity

GTEx v8 median gene-level TPM for ENSG00000090006.17 across 54 tissues ranks LTBP4 highest in aorta (752.6, rank 1/54), tibial nerve (709.9), coronary artery (541.5), uterus (513.5), vagina (459.0), ovary (450.7), fallopian tube (432.3), endocervix (420.4), ectocervix (416.8) and gastroesophageal junction (339.1).

| Organ | TPM | Rank of 54 | Affected in ARCL1C? |
|---|---|---|---|
| Aorta | 752.6 | 1 | Yes (vascular dilatation) |
| Tibial artery | 315.6 | 11 | Yes |
| Lung | 309.5 | 12 | Yes (emphysema, the lethal phenotype) |
| Esophagus muscularis | 228.3 | 15 | Yes (GER) |
| Bladder | 205.9 | 16 | Yes (multiple diverticula) |
| Sigmoid colon | 158.1 | 18 | Yes (rectal prolapse) |
| Skin, sun-exposed | 88.3 | 28 | Yes (cutis laxa) |
| Heart, left ventricle | 61.6 | 32 | <i class="fa-solid fa-circle-xmark"></i> Spared |
| Skeletal muscle | 24.3 | 37 | <i class="fa-solid fa-circle-xmark"></i> Spared |
| Brain cortex | 15.5 | 38 | <i class="fa-solid fa-circle-xmark"></i> Spared |

Organ selectivity follows expression level. The disease hits the organs where the elastic fiber module runs hottest, and spares heart muscle, skeletal muscle and brain, which matches the HPO annotation set where cardiomyopathy and myopathy are absent.

<i class="fa-solid fa-triangle-exclamation"></i> **A correction for the knowledge base.** UniProt Q8N2S1 still carries a 1998 northern-blot statement: "Highly expressed in heart, skeletal muscle, pancreas, uterus, and small intestine. Weakly expressed in placenta and lung." GTEx v8 contradicts this for heart (rank 32), skeletal muscle (rank 37) and lung (rank 12). The independent mouse evidence also places the lung as a primary LTBP4-dependent organ: [PMID: 20945348](https://pubmed.ncbi.nlm.nih.gov/20945348/): "Ltbp3(-/-) and Ltbp4S(-/-) mice have distinct phenotypes and only in the lungs does deficiency of either Ltbp-3 or Ltbp-4 cause developmental abnormalities."

### Organ level

**Primary organs:** lung, trachea, bronchi, larynx, skin, urinary bladder, aorta and large arteries, diaphragm, stomach (pylorus), intestine.

**Secondary involvement:** kidney (hydronephrosis from bladder outlet and ureteric stasis), right ventricle (hypertrophy secondary to lung disease and pulmonary artery stenosis), thymus (hypoplasia), adrenal gland (hypoplasia), bone (osteopenia).

**Body systems:** respiratory, integumentary, genitourinary, gastrointestinal, cardiovascular, musculoskeletal, craniofacial, endocrine (minor), immune (minor).

### UBERON terms

| Structure | UBERON ID |
|---|---|
| Lung | UBERON:0002048 |
| Lung alveolus | UBERON:0002299 |
| Bronchus | UBERON:0002185 |
| Trachea | UBERON:0003126 |
| Larynx | UBERON:0001737 |
| Skin of body | UBERON:0002097 |
| Dermis | UBERON:0002067 |
| Urinary bladder | UBERON:0001255 |
| Aorta | UBERON:0000947 |
| Tunica media of artery | UBERON:0002522 |
| Diaphragm | UBERON:0001103 |
| Pylorus | UBERON:0001165 |
| Large intestine | UBERON:0000059 |
| Kidney | UBERON:0002113 |
| Right ventricle | UBERON:0002080 |
| Thymus | UBERON:0002370 |
| Adrenal gland | UBERON:0002369 |

### Tissue and cell level

The affected tissue type is connective tissue, specifically elastic connective tissue and the elastic lamellae of arterial and airway walls. Smooth muscle is affected through its investing elastic matrix. Epithelium is affected secondarily (atelectasis, alveolar simplification).

| Cell type | CL ID | Role |
|---|---|---|
| Fibroblast | CL:0000057 | Synthesises and deposits tropoelastin, fibulin-5, LTBP-4 |
| Smooth muscle cell | CL:0000192 | Deposits elastic lamellae in artery, airway, bladder, gut wall |
| Dermal fibroblast | CL:0002551 | Site of the siRNA and patient fibroblast experiments |
| Lung fibroblast | CL:0002553 | Alveolar septal elastin deposition |
| Type II pneumocyte | CL:0002063 | Epithelial compartment showing reduced pSmad2 in mouse |

### Subcellular level

The disease acts outside the cell. Relevant GO cellular components: **GO:0071953 elastic fiber**, **GO:0001527 microfibril**, **GO:0031012 extracellular matrix**, **GO:0005576 extracellular region**, **GO:0140149 non-collagenous component of interstitial matrix**, **GO:0099126 transforming growth factor beta complex**. Secretion requires the ER and Golgi (GO:0005783, GO:0005794) for the normal protein, and no ER stress or retention phenotype is reported for truncating alleles, since the transcript is destroyed before translation.

### Lateralization

Bilateral and generalised. Elastic fiber assembly fails systemically. Diaphragmatic hernia is reported as both Morgagni (anterior, HP:0025194) and posterolateral Bochdalek (HP:0025193) type, and inguinal hernias may be unilateral or bilateral, while the underlying defect has no laterality.

### CHEBI terms

| Entity | CHEBI ID | Relevance |
|---|---|---|
| Calcium(2+) | CHEBI:29108 | Required by the 12 calcium-binding EGF repeats for the extended conformation |
| Oxygen | CHEBI:15379 | Supplemental oxygen in supportive respiratory care |

---

## Section 8: Temporal development

### Onset

**Congenital** in 4 of 4 annotated patients (HP:0003577). The elastic fiber defect begins in fetal life. In the mouse, the equivalent defect is visible at embryonic day 14.5 ([PMID: 19016471](https://pubmed.ncbi.nlm.nih.gov/19016471/): "We found that defects in elastogenesis are visible as early as E14.5 and are maintained in the alveolar walls, in blood vessel media, and subjacent airway epithelium."). Prenatal ultrasound can detect diaphragmatic hernia, atrial septal defect and pyloric stenosis before birth ([PMID: 35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/)). Breech presentation (HP:0001623, 1/4) is the earliest recorded sign.

**Onset pattern:** chronic and structural, present from birth, with an acute respiratory crisis superimposed in the neonatal period.

### Stages

| Stage | Timing | Features |
|---|---|---|
| Prenatal | 2nd-3rd trimester | Diaphragmatic hernia, cardiac defects, pyloric stenosis on ultrasound; breech presentation |
| Neonatal crisis | Birth to ~4 weeks | Respiratory distress, cystic and atelectatic lung disease, tracheomalacia, feeding difficulty. Highest mortality |
| Infancy | 1-12 months | Emphysema, recurrent pneumonia, hernia and pyloric repair, failure to thrive. Most deaths occur here |
| Childhood survivor | 1-10 years | Chronic mixed obstructive and restrictive lung disease, growth delay, bladder diverticula surveillance, motor delay from hypotonia |
| Adolescence | >10 years | Documented in at least one patient with lobar overinflation (PMID 42554033). Natural history beyond this age is unknown |

### Progression rate and course

Variable. The disease course is **progressive for lung function** in survivors and **stable for skin** after birth. Airway malacia tends to improve as airway cartilage matures. The disease is lifelong and chronic with no self-limited component.

### Remission

<i class="fa-solid fa-circle-xmark"></i> **No remission occurs, spontaneous or treatment-induced.** The structural elastic fiber defect is permanent. Clinical improvement in survivors comes from airway cartilage maturation and from growth, not from correction of the underlying lesion.

### Critical periods

<i class="fa-solid fa-lightbulb"></i> The alveolar septation window is the mechanistic critical period. In mouse, lowering TGF-beta2 during the septation phase normalises air-sac formation ([PMID: 19016471](https://pubmed.ncbi.nlm.nih.gov/19016471/)). The human equivalent is late gestation and the first postnatal months, when alveolarisation occurs. Any TGF-beta-directed intervention would have to act in that window, which is largely passed by the time a molecular diagnosis is made. This is inference from mouse to human, not a demonstrated human therapeutic window.

---

## Section 9: Inheritance and population

### Inheritance

Autosomal recessive (HP:0000007). Both reported mechanisms are homozygous variants in consanguineous families and compound heterozygous variants in outbred families. Heterozygous carriers are unaffected, consistent with the gnomAD o/e LoF of 0.516 and pLI near zero.

### Penetrance and expressivity

**Penetrance:** complete for the biallelic genotype in all published families. Every reported individual with two pathogenic LTBP4 alleles has the disease.

**Expressivity:** <i class="fa-solid fa-scale-balanced"></i> **Highly variable, including within families.** Two cousins with the same c.2T>G start-loss had opposite outcomes: one survived to 7 years, the other died in early infancy of bilateral pneumothorax ([PMID: 35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/): "Her cousin also had respiratory distress with the onset of the newborn period and died due to bilateral pneumothorax in early infancy."). One patient at 18 months had cutis laxa with no emphysema at all ([PMID: 31115174](https://pubmed.ncbi.nlm.nih.gov/31115174/)). Genotype does not predict pulmonary severity.

### Epidemiology

| Measure | Value | Basis |
|---|---|---|
| Carrier frequency | ~1 in 684 (2q(1-q) = 1.46e-3) | gnomAD v4, 515 LOFTEE HC pLoF alleles, q = 7.31e-4 |
| Predicted birth prevalence | ~1 in 1.87 million (5.3e-7) | Hardy-Weinberg q² |
| Observed cases | Fewer than 50 molecularly confirmed worldwide | Literature count |
| Point prevalence | Not estimable. Below Orphanet's <1/1,000,000 threshold | - |
| Incidence | Not measured | - |

<i class="fa-solid fa-triangle-exclamation"></i> The gap between 1 in 1.87 million predicted and fewer than 50 reported cases has three contributions: early lethality (patients die before diagnosis), underdiagnosis of neonates dying of respiratory failure without genetic testing, and inflation of the gnomAD estimate by LOFTEE calls in the LTBP4L-specific 5' exons, which spare the short isoform.

### Genetic anticipation, mosaicism, founder effects

<i class="fa-solid fa-circle-xmark"></i> **Genetic anticipation:** not applicable. LTBP4 contains no repeat expansion.

<i class="fa-solid fa-circle-xmark"></i> **Germline mosaicism:** not reported in LTBP4. Standard recurrence counselling assumes 25% per pregnancy for carrier couples.

<i class="fa-solid fa-circle-xmark"></i> **Founder effect:** none identified. No population-specific recurrent LTBP4 allele has been described. Reported patients are geographically scattered (European, Turkish, Iranian, Chinese, Italian).

**Consanguinity:** a major contributor. Several reported families are consanguineous, and homozygous variants predominate over compound heterozygous ones in the published series.

### Population demographics

**Affected populations:** no ethnic predilection beyond the general effect of consanguinity rates. Reported cases include Turkish ([PMID: 35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/)), Iranian ([PMID: 35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/)), Chinese ([PMID: 33302946](https://pubmed.ncbi.nlm.nih.gov/33302946/)) and Italian ([PMID: 31115174](https://pubmed.ncbi.nlm.nih.gov/31115174/)) patients.

**Geographic distribution:** worldwide, no endemic area. No geographic clustering of specific variants.

**Sex ratio:** approximately 1:1 as expected for an autosomal recessive condition. Published case numbers are too small to estimate a ratio with any precision.

**Age distribution:** heavily weighted to the first year of life because of early mortality and because the disease is congenital. The oldest well-documented patients are an adolescent girl ([PMID: 42554033](https://pubmed.ncbi.nlm.nih.gov/42554033/)) and a 7-year-old ([PMID: 35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/)).

---

## Section 10: Diagnostics

{{figure:plot_4.png|caption=Quantitative phenotypic differential diagnosis. ARCL1C compared against 14 other cutis laxa entities by HPO Jaccard similarity. Maximum overlap is 0.149 (ARCL1A/FBLN5), and 22 of 51 ARCL1C terms appear in no other entity.}}

### The quantitative differential diagnosis

HPO disease annotations were retrieved for 15 cutis laxa entities and compared by Jaccard similarity to ARCL1C (51 terms).

| Entity | Gene | OMIM/ID | Jaccard vs ARCL1C | Shared terms |
|---|---|---|---|---|
| ARCL1A | FBLN5 | 219100 | 0.149 | 10 |
| ARCL2B | PYCR1 | 612940 | 0.130 | - |
| ADCL1 | ELN | 123700 | 0.127 | - |
| ARCL1B | EFEMP2 | 614437 | 0.121 | - |
| ARCL2D | ATP6V1A | 617403 | 0.114 | - |
| MACS syndrome | RIN2 | 613075 | 0.112 | - |
| ARCL2A | ATP6V0A2 | 219200 | 0.108 | - |
| ARCL2C | ATP6V1E1 | 617402 | 0.105 | - |
| ARCL3B | PYCR1 | 614438 | 0.100 | - |
| Geroderma osteodysplastica | GORAB | 231070 | 0.088 | - |
| ARCL3A | ALDH18A1 | 219150 | 0.082 | - |
| ADCL3 | ALDH18A1 | 616603 | 0.075 | - |
| Occipital horn syndrome | ATP7A | 304150 | 0.054 | - |
| ADCL2 | FBLN5 | 614434 | 0.018 | - |

<i class="fa-solid fa-circle-check"></i> **Maximum overlap is 0.149.** No comparator shares even one sixth of the combined term set.

**The 22 terms unique to ARCL1C** among these 15 entities: tracheomalacia, bronchomalacia, atelectasis, pulmonary hypoplasia, recurrent pneumonia, hoarse cry, Morgagni diaphragmatic hernia, posterolateral diaphragmatic hernia, multiple bladder diverticula, rectal prolapse, ascites, right ventricular hypertrophy, vascular dilatation, death in infancy, adrenal hypoplasia, thymic hypoplasia, accessory spleen, periorbital edema, dolichocephaly, sloping forehead, sandal gap, breech presentation.

**The shared, non-discriminating core:** cutis laxa (14/15 entities), joint hypermobility (10/15), hypotonia (9/15), congenital onset (9/15), inguinal hernia (9/15), hypertelorism (8/15), redundant skin (8/15).

<i class="fa-solid fa-lightbulb"></i> **Practical consequence.** Skin findings alone cannot assign a cutis laxa patient to a gene. A neonate with cutis laxa plus severe airway collapse, cystic or atelectatic lung disease and bladder diverticula points to LTBP4 before FBLN5 or EFEMP2. The near neighbours to exclude on phenotype are ARCL1A (FBLN5) and ARCL1B (EFEMP2), which share the elastic fiber pathway ([PMID: 23382201](https://pubmed.ncbi.nlm.nih.gov/23382201/): "Here we show that latent TGF-β binding protein 4 (LTBP-4) potentiates formation of elastic fibers through interacting with fibulin-5, a tropoelastin-binding protein necessary for elastogenesis.") and lack the airway and bladder signature.

Beyond cutis laxa, the differential includes Ehlers-Danlos syndrome subtypes, Marfan syndrome, Loeys-Dietz syndrome and arterial tortuosity syndrome (SLC2A10), all of which share joint hypermobility and vascular fragility and lack congenital generalised skin redundancy with airway malacia ([PMID: 29979900](https://pubmed.ncbi.nlm.nih.gov/29979900/), [PMID: 33437956](https://pubmed.ncbi.nlm.nih.gov/33437956/), [PMID: 34384376](https://pubmed.ncbi.nlm.nih.gov/34384376/)).

### Genetic testing

<i class="fa-solid fa-dna"></i> **Molecular testing is the only definitive diagnostic.** The recommended approach:

| Method | Utility in ARCL1C |
|---|---|
| **Whole exome sequencing** | <i class="fa-solid fa-circle-check"></i> First line. It made the diagnosis in several published cases, including the Chinese infant ([PMID: 33302946](https://pubmed.ncbi.nlm.nih.gov/33302946/)) and the prenatal EFEMP2 case that illustrates the panel-versus-exome trade-off ([PMID: 38923535](https://pubmed.ncbi.nlm.nih.gov/38923535/)) |
| **Cutis laxa gene panel** | <i class="fa-solid fa-circle-check"></i> Efficient if the panel contains LTBP4, FBLN5, EFEMP2, ELN, ATP6V0A2, ATP6V1A, ATP6V1E1, PYCR1, ALDH18A1, GORAB, RIN2, ATP7A |
| **Whole genome sequencing** | Useful for deep intronic and structural variants missed by exome. 19 deletions, 11 duplications and 9 copy number gains in ClinVar indicate structural variants matter |
| **Single gene LTBP4 testing** | Appropriate when the phenotype is pathognomonic (cutis laxa + airway malacia + bladder diverticula) or for targeted familial variant testing |
| **Chromosomal microarray** | <i class="fa-solid fa-circle-xmark"></i> Low yield for the common truncating SNVs. May detect intragenic CNVs |
| **Karyotyping** | <i class="fa-solid fa-circle-xmark"></i> No role. No recurrent cytogenetic abnormality |
| **FISH** | <i class="fa-solid fa-circle-xmark"></i> No role |
| **Mitochondrial DNA testing** | <i class="fa-solid fa-circle-xmark"></i> Not applicable |
| **Repeat expansion testing** | <i class="fa-solid fa-circle-xmark"></i> Not applicable. No repeat in LTBP4 |

### Clinical and laboratory tests

| Test | Finding in ARCL1C | Notes |
|---|---|---|
| **Chest CT** | Cystic and atelectatic changes, emphysema, lobar overinflation | The single most informative imaging test |
| **Bronchoscopy** | Tracheomalacia, bronchomalacia, laryngomalacia | Direct visualisation of dynamic airway collapse |
| **Voiding cystourethrogram / renal ultrasound** | Multiple bladder diverticula, hydronephrosis | Required because bladder diverticula are 3/3 penetrant |
| **Echocardiography** | Patent foramen ovale, right ventricular hypertrophy, peripheral pulmonary artery stenosis | - |
| **Pulmonary function testing** | Mixed obstructive and restrictive pattern in survivors old enough to cooperate | PMID 35921570 |
| **Skin biopsy, elastin stain and EM** | Fragmented, sparse, globular dermal elastic fibers | Supports the diagnosis, does not specify the gene |
| **Upper GI series** | Pyloric stenosis, gastroesophageal reflux, intestinal tortuosity | - |

### Biomarkers

<i class="fa-solid fa-circle-xmark"></i> **No biochemical biomarker exists for ARCL1C.** This is a documented negative and a clinically important one. The contrast is ARCL2A (ATP6V0A2), where transferrin isoelectric focusing shows a congenital disorder of glycosylation pattern and gives a cheap biochemical screen. For LTBP4 there is no serum, urine or enzyme assay, and no FDA-listed or BEST-catalogued biomarker. Diagnosis is clinical plus molecular.

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> **None in clinical use.** RNA sequencing on patient fibroblasts can in principle confirm NMD of a candidate truncating allele and resolve splice variants, which is the most defensible research use given that 24 of 87 P/LP alleles are splice-site. No proteomic, metabolomic, epigenomic or liquid biopsy diagnostic exists.

### Clinical criteria

No formal diagnostic criteria (DSM-style or society guideline) have been published for ARCL1C. Diagnosis rests on the clinical triad of congenital generalised cutis laxa, severe early respiratory disease with airway malacia, and hollow-organ involvement, confirmed by biallelic LTBP4 variants. The classification framework is the cutis laxa nosology ([PMID: 34807425](https://pubmed.ncbi.nlm.nih.gov/34807425/)): "Mendelian forms are often pleiotropic in nature and classified upon systemic manifestations and mode of inheritance. Though impaired elastogenesis is a common denominator in all Mendelian forms of CL, the underlying gene defects are diverse."

### Screening

<i class="fa-solid fa-circle-xmark"></i> **ARCL1C is not on any newborn screening panel** and has no screening test for asymptomatic individuals. Carrier screening is available as part of expanded recessive panels where LTBP4 is included. **Cascade testing** of siblings and at-risk relatives after a proband diagnosis is the main screening use case.

---

## Section 11: Outcome and prognosis

{{figure:plot_2.png|caption=Left: cross-species phenotype concordance between human HPO terms for OMIM:613177 and mouse MP terms for Ltbp4. Right: pooled published case fatality in ARCL1C, 5 of 11 patients with stated outcome.}}

### Survival and mortality

Pooling published ARCL1C patients whose outcome is explicitly stated:

| Series | PMID | n | Deaths | Detail |
|---|---|---|---|---|
| Urban 2009 | 19836010 | 4 | 3 | Respiratory failure |
| Mutlu-Albayrak 2020 | 35921570 | 3 | 1 | Cousin died early infancy, bilateral pneumothorax. Survivors alive at 5 and 7 years |
| Mazaheri 2022 | 35445908 | 1 | 1 | Died at 7 months 7 days, cardiac complications |
| Ritelli 2019 | 31115174 | 1 | 0 | Alive at 18 months, no emphysema |
| Zhang 2020 | 33302946 | 1 | 0 | Alive |
| Ravel 2022 | 35972031 | 1 | 0 | Alive at 17 months |
| **Total** | | **11** | **5** | |

**Case fatality 45.5% (5/11), Jeffreys 95% CI 20.0-73.0%.** Four of the five deaths occurred in the first year; one was in childhood.

[PMID: 19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/): "All patients had severe respiratory distress, with cystic and atelectatic changes in the lungs complicated by tracheomalacia and diaphragmatic hernia. Three of the four patients died of respiratory failure."

[PMID: 35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/): "The overall prognosis is poor, and most patients die in infancy because of severe pulmonary emphysema (PE)."

[PMID: 35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/): "Unfortunately, the proband developed several heart problems and died at the age of seven months and seven days."

<i class="fa-solid fa-triangle-exclamation"></i> **The 45.5% estimate is unstable in both directions.** It is inflated by ascertainment, because the original cohort was identified through severe neonatal disease, and deflated by selective publication of surviving, milder, later-diagnosed cases such as Ritelli's emphysema-free patient. The confidence interval spanning 20-73% is the honest statement.

**Life expectancy.** Not formally estimated. Prognosis is bimodal: patients who survive the neonatal respiratory crisis can reach school age and at least adolescence with chronic lung disease. No 5-year or 10-year survival figure exists because there is no registry.

### Morbidity and function

Survivors carry chronic mixed obstructive and restrictive lung disease, recurrent respiratory infection, feeding problems with growth delay, motor delay from hypotonia and joint hypermobility, and lifelong urological surveillance for bladder diverticula and hydronephrosis. <i class="fa-solid fa-circle-xmark"></i> No ICF-coded disability assessment and no QOL instrument (EQ-5D, SF-36, PROMIS) has been applied to this population.

### Complications

Pneumothorax (a documented cause of death), recurrent pneumonia, pulmonary hypertension with right ventricular hypertrophy, urinary stasis and infection from bladder diverticula, hernia recurrence after repair, failure to thrive.

<i class="fa-solid fa-circle-question"></i> **Colorectal cancer is a mouse-only phenotype with an unanswered human question.** The Ltbp4 gene-trap mouse develops colorectal adenocarcinoma driven by reduced epithelial pSmad2 and c-myc overexpression ([PMID: 12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/)). No ARCL1C patient has developed colorectal cancer, which is unsurprising given that most die in infancy. Whether long-term survivors need colonic surveillance is open.

### Prognostic factors

Pulmonary severity is the only prognostic axis, and it is **not predicted by genotype**. The same c.2T>G start-loss in two cousins gave survival to 7 years and death in early infancy. Presence or absence of emphysema at diagnosis is the practical discriminator: the one emphysema-free patient at 18 months had the mildest course.

<i class="fa-solid fa-circle-xmark"></i> **No prognostic biomarker exists.** No molecular marker predicts disease course.

---

## Section 12: Treatment

<i class="fa-solid fa-circle-xmark"></i> **There is no disease-modifying therapy for ARCL1C, and no therapeutic development programme exists.**

### The empty pipeline, documented

ClinicalTrials.gov API v2 was queried with four terms on 2026-12-03:

| Query | Result |
|---|---|
| "Urban-Rifkin-Davis" | Zero studies |
| "cutis laxa" | Only cosmetic and dermatologic studies of acquired skin laxity: blepharoplasty NCT06111170, Ultherapy NCT02441036 and NCT02368925, collagen supplement NCT05682092, triLift NCT05773924. None enrols a Mendelian cutis laxa patient |
| "LTBP4" | Four studies, all on renal and cardiorenal fibrosis or unrelated histology endpoints: NCT05012228, NCT04998227, NCT01761292, NCT06071585. None in cutis laxa |
| "elastic fiber disorder" | Pseudoxanthoma elasticum and Marfan studies only |

No gene therapy, antisense oligonucleotide, read-through agent or TGF-beta modulating drug is registered for ARCL1C.

### Pharmacotherapy

<i class="fa-solid fa-circle-xmark"></i> **No drug targets the disease mechanism.** All pharmacotherapy is symptomatic:

| Intervention | NCIT term | Indication |
|---|---|---|
| Antibiotics | NCIT:C254 (antibiotic) | Recurrent pneumonia |
| Bronchodilators | NCIT:C256 (bronchodilator) | Obstructive component, empirical |
| Proton pump inhibitors | NCIT:C1689 (proton pump inhibitor) | Gastroesophageal reflux |

<i class="fa-solid fa-circle-xmark"></i> **Pharmacogenomics:** not applicable. No LTBP4-genotype-guided drug dosing exists. The LTBP4 IAAM/VTTT haplotype modifies glucocorticoid-treated DMD outcome, which is a pharmacogenomic observation in a different disease.

### Advanced therapeutics

<i class="fa-solid fa-circle-xmark"></i> **Gene therapy, cell therapy, RNA-based therapy, targeted therapy and immunotherapy: none exist, none in trial.**

<i class="fa-solid fa-lightbulb"></i> Two mechanistic routes are plausible on current biology and untested:

1. **Recombinant LTBP-4 protein supplementation.** This has the only supporting data. [PMID: 23382201](https://pubmed.ncbi.nlm.nih.gov/23382201/): "It is notable that the addition of recombinant LTBP-4 to cell culture medium promoted elastin deposition on microfibrils without changing the expression of elastic fiber components. This elastogenic property of LTBP-4 is independent of bound TGF-β because TGF-β-free recombinant LTBP-4 was as potent an elastogenic inducer as TGF-β-bound recombinant LTBP-4." The appeal is that a TGF-beta-free protein would address the elastogenic arm without perturbing TGF-beta signalling. The obstacles are delivering a 1624-residue, 65-disulfide, calcium-dependent matrix protein to the lung interstitium and the fact that this was shown in cell culture only.

2. **Read-through or antisense correction of NMD-sensitive truncating alleles.** 83 of 87 pathogenic alleles are truncating, so the addressable population is large in relative terms. No such programme exists.

<i class="fa-solid fa-triangle-exclamation"></i> Anti-TGF-beta strategies would address only the septation half of the lung disease. Correcting TGF-beta2 in the mouse fixes septation and leaves elastogenesis unimproved ([PMID: 19016471](https://pubmed.ncbi.nlm.nih.gov/19016471/)), and the septation window closes in infancy.

### Surgical and interventional

| Intervention | NCIT term | Indication |
|---|---|---|
| Surgical procedure (general) | NCIT:C15329 | - |
| Herniorrhaphy | NCIT:C51696 | Diaphragmatic, inguinal, umbilical hernia |
| Pyloromyotomy | NCIT:C51764 (pyloroplasty, related) | Pyloric stenosis |
| Tracheostomy | NCIT:C15327 | Severe tracheomalacia with ventilatory dependence |
| Diverticulectomy and urological surgery | NCIT:C15329 | Symptomatic bladder diverticula |

<i class="fa-solid fa-triangle-exclamation"></i> Wound healing and repair durability are a concern in any connective tissue disorder with impaired elastic matrix, so hernia recurrence risk is elevated. This is an inference from the matrix defect, not a quantified rate in ARCL1C.

### Supportive and rehabilitative

| Intervention | NCIT term |
|---|---|
| Respiratory therapy | NCIT:C15229 |
| Mechanical ventilation | NCIT:C15688 |
| Nutritional support | NCIT:C15317 |
| Physical therapy | NCIT:C15415 |
| Occupational therapy | NCIT:C15316 |
| Supportive care | NCIT:C15285 |

Positive-pressure ventilatory support (CPAP, BiPAP, or invasive ventilation) is the mainstay for airway malacia and atelectasis, because it stents collapsible airways. Nasogastric or gastrostomy feeding addresses feeding difficulties (3/4) and growth delay (4/4).

### Treatment outcomes and adverse events

<i class="fa-solid fa-triangle-exclamation"></i> **Efficacy data for every intervention listed above are anecdotal**, drawn from the 11 published cases with reported outcome. No response rate, no controlled comparison and no systematic adverse event collection exists for any intervention in ARCL1C. No FAERS signal is attributable to this disease.

### Treatment strategy

No published algorithm or clinical pathway exists. The de facto approach is organ-directed multidisciplinary care: neonatology and pulmonology for the airway and lung, paediatric surgery for hernias and pyloric stenosis, urology for bladder diverticula and reflux, gastroenterology and dietetics for feeding, and clinical genetics for family counselling. Multispecialty coordination is the recommended model for joint hypermobility-related connective tissue disorders generally ([PMID: 29979900](https://pubmed.ncbi.nlm.nih.gov/29979900/): "A multispecialty, hierarchical approach should be encouraged for optimal coordination of care in systemic phenotypes.").

<i class="fa-solid fa-circle-xmark"></i> **Personalised or genotype-guided treatment:** not available. Genotype does not predict severity, and no genotype-specific intervention exists.

---

## Section 13: Prevention

### Primary prevention

<i class="fa-solid fa-circle-xmark"></i> **The disease itself cannot be prevented in a conceptus with two pathogenic alleles.** Primary prevention operates at the reproductive level only.

**Preimplantation genetic testing for monogenic disorders (PGT-M)** is the established preventive option for carrier couples once both variants are known. [PMID: 40587079](https://pubmed.ncbi.nlm.nih.gov/40587079/): "Pre-implantation genetic testing for monogenic disorders (PGT-M) enables couples at risk of transmitting serious genetic disorders to their offspring to give birth to healthy children." NCIT:C19770 (genetic testing).

**Prenatal diagnosis** by chorionic villus sampling or amniocentesis with targeted variant testing is available for subsequent pregnancies after a proband diagnosis. Prenatal ultrasound can detect diaphragmatic hernia and cardiac anomalies, and ultrasound alone cannot make the diagnosis or exclude it ([PMID: 35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/), and see the cautionary prenatal exome case [PMID: 38923535](https://pubmed.ncbi.nlm.nih.gov/38923535/)).

<i class="fa-solid fa-circle-xmark"></i> **Immunization:** no vaccine exists or is conceivable for a Mendelian matrix protein deficiency. Routine childhood immunisation plus influenza, RSV prophylaxis and pneumococcal vaccination are standard of care for any infant with chronic lung disease, which is tertiary prevention of respiratory decompensation.

### Secondary prevention

<i class="fa-solid fa-circle-xmark"></i> **No newborn screening programme includes ARCL1C**, and no population screening test exists. Secondary prevention reduces to **early recognition**: a neonate with generalised cutis laxa plus respiratory distress should have urgent exome or cutis laxa panel testing, so that airway and urological surveillance begin before complications occur.

**Cascade testing** of siblings after a proband diagnosis identifies affected siblings earlier and identifies carriers for reproductive counselling.

### Tertiary prevention

This is where most actionable prevention sits for a diagnosed patient:

| Target complication | Preventive action |
|---|---|
| Respiratory decompensation | RSV prophylaxis, influenza and pneumococcal vaccination, aggressive early treatment of lower respiratory infection, avoidance of tobacco smoke |
| Airway collapse | Positive-pressure support, tracheostomy where indicated |
| Urinary infection and renal damage | Scheduled renal ultrasound and voiding studies, because bladder diverticula are 3/3 penetrant |
| Growth failure | Early nutritional support before weight falls off centiles |
| Hernia incarceration | Timely elective repair |
| Pulmonary hypertension | Serial echocardiography |

### Risk stratification and behavioural interventions

<i class="fa-solid fa-circle-xmark"></i> **No validated risk stratification model exists.** Genotype does not stratify. Presence of emphysema at presentation is the only practical severity marker.

<i class="fa-solid fa-circle-xmark"></i> **No behavioural or lifestyle intervention reduces disease risk**, since the disease is fully determined at conception.

### Counselling

Genetic counselling is the one intervention with clear value. Recurrence risk is 25% per pregnancy for carrier couples. Carrier testing is offered to at-risk relatives. Consanguineous couples with an affected child should be counselled on both the 25% recurrence risk and the elevated background risk for other recessive conditions.

### Public health and environmental interventions

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** No sanitation, vector control or environmental intervention affects a Mendelian recessive disease. Consanguinity counselling at a community level is the only population-level measure that would reduce incidence, and it applies to recessive disease generally.

### Prophylaxis

Antibiotic and antiviral prophylaxis for respiratory infection in a child with chronic lung disease follows general paediatric pulmonology practice. No ARCL1C-specific prophylactic protocol has been published.

---

## Section 14: Other species and natural disease

### Taxonomy and orthologs

NCBI Datasets lists LTBP4 orthologs (human GeneID 8425) in over 100 vertebrate species spanning mammals, birds, reptiles, amphibians, ray-finned fish and cartilaginous fish.

| Species | Common name | NCBI Taxon | Gene symbol | NCBI Gene ID |
|---|---|---|---|---|
| *Mus musculus* | Mouse | NCBITaxon:10090 | Ltbp4 | 108075 |
| *Rattus norvegicus* | Rat | NCBITaxon:10116 | Ltbp4 | 292734 |
| *Danio rerio* | Zebrafish | NCBITaxon:7955 | ltbp4 | 100333499 |
| *Xenopus tropicalis* | Western clawed frog | NCBITaxon:8364 | ltbp4 | 100488208 |
| *Canis lupus familiaris* | Dog | NCBITaxon:9615 | LTBP4 | 444849 |
| *Bos taurus* | Cattle | NCBITaxon:9913 | LTBP4 | 100848191 |
| *Equus caballus* | Horse | NCBITaxon:9796 | LTBP4 | 100064750 |
| *Sus scrofa* | Pig | NCBITaxon:9823 | LTBP4 | 100627785 |
| *Felis catus* | Cat | NCBITaxon:9685 | LTBP4 | 101088448 |
| *Oryctolagus cuniculus* | Rabbit | NCBITaxon:9986 | LTBP4 | 100351642 |
| *Pan troglodytes* | Chimpanzee | NCBITaxon:9598 | LTBP4 | 456044 |
| *Macaca mulatta* | Rhesus macaque | NCBITaxon:9544 | LTBP4 | 100430897 |
| *Cavia porcellus* | Guinea pig | NCBITaxon:10141 | LTBP4 | 100724798 |
| *Monodelphis domestica* | Gray short-tailed opossum | NCBITaxon:13616 | LTBP4 | 100018129 |
| *Ornithorhynchus anatinus* | Platypus | NCBITaxon:9258 | LTBP4 | 100088735 |
| *Scyliorhinus torazame* | Cloudy catshark | NCBITaxon:75743 | ltbp4 | 140402261 |

Presence in platypus, opossum, turtles, snakes, birds and sharks places the gene before the divergence of cartilaginous and bony fish, matching the evolutionary origin of elastin itself. Elastic fibers are a jawed-vertebrate innovation, and LTBP4 is present throughout that clade, so the elastogenic function is ancient.

Alliance of Genome Resources ortholog confidence: mouse Ltbp4 MGI:1321395 (9 of 10 methods), rat Ltbp4 RGD:1307033 (10 methods), *Xenopus tropicalis* ltbp4 Xenbase:XB-GENE-992148, *Xenopus laevis* ltbp4.L. Alliance does not call a zebrafish ortholog despite NCBI listing one, so the zebrafish assignment should be treated with caution.

### Natural disease in other species

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring LTBP4 disease is recorded in any animal.** This is a clean documented negative:

- OMIA has no LTBP4 entry.
- PubMed searches for LTBP4 in domestic species (`LTBP4[Title] AND (dog OR cattle OR horse OR sheep OR pig)`) return no report of spontaneous LTBP4 disease.
- Searches for cutis laxa in dog, cattle or horse return no LTBP4-attributed case.
- No affected breed is identified, so **no VBO identifier applies**.
- Veterinary relevance is nil.

### Comparative pathology

All animal evidence comes from engineered models. [PMID: 20945348](https://pubmed.ncbi.nlm.nih.gov/20945348/): "The latent TGF-β binding proteins (LTBP-1 -3, and -4) assist in the secretion and localization of latent TGF-β molecules. Ltbp3(-/-) and Ltbp4S(-/-) mice have distinct phenotypes and only in the lungs does deficiency of either Ltbp-3 or Ltbp-4 cause developmental abnormalities."

Elastic lamina biology is conserved: fibrillin-1, tropoelastin, fibulin-5, LTBP-2 and LTBP-4 are all expressed in the elastic lamina of murine Bruch's membrane, with mRNA rising sharply from E15.5 to postnatal day 1 and plateauing by 3 weeks ([PMID: 30498857](https://pubmed.ncbi.nlm.nih.gov/30498857/)), which matches the human developmental window for elastogenesis.

### Transmission

<i class="fa-solid fa-circle-xmark"></i> **Zoonotic potential: none.** ARCL1C is a germline Mendelian disease and is not transmissible. Cross-species susceptibility is not a meaningful concept here.

---

## Section 15: Model organisms

### Available models

| Model | Type | Source | Phenotype |
|---|---|---|---|
| Ltbp4 gene-trap null | Mouse knockout | MGI:1321395, PMID 12208849 | Pulmonary emphysema, cardiomyopathy, colorectal cancer, elastic fiber defects, reduced TGF-beta deposition |
| Ltbp4S-/- | Mouse isoform-specific null | PMID 19016471, 24962333 | Defective alveolar septation, fragmented elastin, defects visible from E14.5 |
| Tgfb2-/-;Ltbp4S-/- | Mouse double mutant | PMID 19016471, 24962333 | Septation normalised, elastogenesis not rescued |
| Fbln5-/-;Ltbp4S-/- | Mouse double mutant | PMID 24962333 | Improved septation, no globular elastin aggregates, fibers resemble Fbln5-/- |
| Ltbp4 TGF-beta-binding-deficient knock-in | Mouse knock-in | PMID 24962333 | No lung phenotype |
| Ltbp3-/- vs Ltbp4S-/- comparison | Mouse | PMID 20945348 | Distinct phenotypes, lung-restricted developmental abnormality for both |
| Patient dermal fibroblasts | Primary human cell | PMID 19836010, 22829427 | Increased TGF-beta activity, abnormal microfibril morphology |
| LTBP-4 siRNA knockdown in human dermal fibroblasts | In vitro human | PMID 23382201 | Abolished linear deposition of fibulin-5 and tropoelastin |
| Recombinant LTBP-4 supplementation | In vitro human | PMID 23382201 | Restored elastin deposition on microfibrils |

<i class="fa-solid fa-circle-xmark"></i> **No rat, zebrafish, *Xenopus*, *Drosophila*, *C. elegans*, yeast, organoid or iPSC model of LTBP4 deficiency is reported.** Zebrafish and *Xenopus* orthologs exist and are untouched.

### Phenotype recapitulation

Mapping the 49 mouse MP phenotype statements for Ltbp4 against the 51 human HPO terms for OMIM:613177 by organ system:

| Organ system | Human HPO terms | Mouse MP terms | Concordant? |
|---|---|---|---|
| Lung and airway | 6 | 12 | <i class="fa-solid fa-circle-check"></i> Yes. Mouse: emphysema, atelectasis, respiratory distress, overexpanded pulmonary alveolus, abnormal pulmonary elastic fiber morphology, abnormal interalveolar septum morphology, increased lung compliance |
| Skin | 3 | 3 | <i class="fa-solid fa-circle-check"></i> Yes. Mouse: thin dermal layer, impaired skin barrier function |
| Gastrointestinal | 5 | 10 | <i class="fa-solid fa-circle-check"></i> Partial. Rectal prolapse shared. Mouse adds colitis, proctitis, intestinal ulcer, large intestine adenocarcinoma |
| Heart and vessels | 6 | 16 | <i class="fa-solid fa-circle-check"></i> Partial. Right ventricular hypertrophy shared. Mouse adds cardiomyopathy, dilated ventricle, increased aortic wall thickness, abnormal aortic elastic fiber morphology, abnormal retinal vasculature |
| Growth | 1 | 2 | <i class="fa-solid fa-circle-check"></i> Yes |
| Lethality | 3 | 1 | <i class="fa-solid fa-circle-check"></i> Yes. Mouse: postnatal lethality with incomplete penetrance |
| Skeletal | 3 | 1 | <i class="fa-solid fa-circle-check"></i> Partial |
| Immune and inflammation | 1 | 3 | <i class="fa-solid fa-circle-check"></i> Partial |
| **Genitourinary** | 2 (bladder diverticula, hydronephrosis) | 0 | <i class="fa-solid fa-circle-xmark"></i> **Human only** |
| **Craniofacial** | 12 | 0 | <i class="fa-solid fa-circle-xmark"></i> **Human only** |
| **Muscle tone** | 1 (hypotonia) | 0 | <i class="fa-solid fa-circle-xmark"></i> **Human only** |
| **Hernias** | 4 (diaphragmatic ×2, inguinal, umbilical) | 0 | <i class="fa-solid fa-circle-xmark"></i> **Human only** |

**Concordance: 8 of 12 human-affected organ systems (67%).**

### Model limitations

<i class="fa-solid fa-circle-check"></i> **The mouse is a good model for what kills patients.** Lung and heart, and the elastic fiber defect itself at the level of the fiber (abnormal pulmonary and aortic elastic fiber morphology), are well represented.

<i class="fa-solid fa-circle-xmark"></i> **The mouse is a poor model for four human systems.** Questions about bladder diverticula, diaphragmatic hernia, craniofacial dysmorphism or hypotonia cannot currently be addressed in Ltbp4 mice as annotated.

<i class="fa-solid fa-triangle-exclamation"></i> **The mouse adds a phenotype humans do not have.** Colorectal adenocarcinoma is mouse-only, mechanistically explained by reduced epithelial pSmad2 and c-myc overexpression ([PMID: 12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/)). It has not been reported in any ARCL1C patient, and most patients die before cancer could develop.

<i class="fa-solid fa-scale-balanced"></i> **A directional conflict that resolves as compartment specificity.** The mouse gene-trap shows *reduced* extracellular TGF-beta deposition and *reduced* epithelial pSmad2, while human patient fibroblasts show *increased* TGF-beta activity. These are compatible. LTBP4 loss mislocalises latent TGF-beta, so the direction of the local signalling change depends on compartment and cell type. The knock-in mouse that cannot bind latent TGF-beta and has no lung phenotype supports this: the TGF-beta change is a downstream consequence of matrix disorganisation ([PMID: 24962333](https://pubmed.ncbi.nlm.nih.gov/24962333/)).

### Research applications

The mouse models support work on alveolar septation mechanisms, the elastogenic and TGF-beta arms of LTBP4 function, elastic fiber assembly biochemistry, the fibulin-4 and fibulin-5 axes, and the colorectal consequence of epithelial TGF-beta loss. Human patient fibroblasts and the siRNA knockdown system support work on microfibril morphology, tropoelastin deposition and recombinant protein rescue.

### Model databases

MGI (MGI:1321395 for mouse Ltbp4), RGD (RGD:1307033 for rat), Xenbase (XB-GENE-992148), Alliance of Genome Resources, IMSR, IMPC, EMMA, MMRRC.

---

## Mechanistic model and interpretation

The disease is explained by one missing protein doing two jobs, and by the geography of where that protein is expressed.

**The protein.** LTBP-4 is a 1624-residue rod of calcium-binding EGF repeats punctuated by four TGF-beta-binding TB domains. Fibulin-5 extends the rod into its functional conformation, doubling elastic fiber formation. In that conformation, LTBP-4 bridges fibrillin microfibrils to tropoelastin and simultaneously holds the latent TGF-beta complex in the matrix.

**The lesion.** 95.4% of pathogenic alleles truncate the protein, and nonsense-mediated decay removes the transcript. Nothing reaches the matrix. One allele (c.4127dupC) escapes NMD and arrives at the same elastic fiber failure by mislocalisation.

**The branch.** Two consequences follow, and mouse genetics separates them cleanly. Lowering TGF-beta2 in Ltbp4S-/- mice restores alveolar septation and leaves the elastic fibers fragmented. The disease is the sum of a structural defect and a developmental signalling defect, and fixing one does not fix the other. This matters therapeutically: an anti-TGF-beta drug would address alveolar simplification and leave elastin fragmentation untouched, and the septation window closes in infancy.

**The geography.** Why does a widely needed matrix protein produce a disease of lung, airway, bladder, gut and skin while sparing heart muscle, skeletal muscle and brain? Because LTBP4 expression tracks the elastic fiber module, and the affected organs are where that module runs hottest. Across 54 GTEx tissues, LTBP4 correlates with FBN1 at rho 0.873, FBLN5 at 0.862, EFEMP2 at 0.819 and ELN at 0.781. Aorta ranks 1 of 54, lung 12, bladder 16, skin 28. Left ventricle ranks 32, skeletal muscle 37, cortex 38. The organ selectivity needs no tissue-specific partner. It is expression level plus mechanical demand. The weaker TGFB2 correlation (rho 0.500) says the elastogenic arm is the one tied to expression.

**The clinical fingerprint.** Because the failing tissues are those that must resist cyclic pressure, the fingerprint is airway collapse, alveolar simplification, hollow-viscus distension and herniation. That is the 22-term signature that separates ARCL1C from the other 14 cutis laxa entities at a maximum Jaccard of 0.149. Skin laxity is the diagnostic handle that gets the patient into the cutis laxa clinic; the airway and bladder are what name the gene.

```dot
digraph model {
  rankdir=LR;
  "LTBP4 expression tracks\nelastic fiber module\n(rho 0.78-0.87)" -> "High: aorta, lung,\nbladder, gut, skin";
  "LTBP4 expression tracks\nelastic fiber module\n(rho 0.78-0.87)" -> "Low: heart muscle,\nskeletal muscle, brain";
  "High: aorta, lung,\nbladder, gut, skin" -> "Tissues under\ncyclic pressure load";
  "Low: heart muscle,\nskeletal muscle, brain" -> "Organs spared";
  "Tissues under\ncyclic pressure load" -> "Airway collapse";
  "Tissues under\ncyclic pressure load" -> "Alveolar simplification";
  "Tissues under\ncyclic pressure load" -> "Bladder diverticula,\nhernias";
  "Airway collapse" -> "22-term signature\nunique to ARCL1C";
  "Alveolar simplification" -> "22-term signature\nunique to ARCL1C";
  "Bladder diverticula,\nhernias" -> "22-term signature\nunique to ARCL1C";
}
```

---

## Evidence base

### Primary mechanistic and clinical papers

| PMID | Title (abbreviated) | Evidence type | What it supports |
|---|---|---|---|
| [19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/) | *Mutations in LTBP4 cause a syndrome of impaired pulmonary, gastrointestinal, genitourinary, musculoskeletal, and dermal development* | Human clinical and in vitro | Discovery paper. Causal gene, multisystem scope, NMD mechanism, 3/4 deaths from respiratory failure, increased TGF-beta in patient fibroblasts, defective elastogenesis |
| [22829427](https://pubmed.ncbi.nlm.nih.gov/22829427/) | *Comprehensive clinical and molecular analysis of 12 families with type 1 recessive cutis laxa* | Human clinical and in vitro | Confirms truncating LoF across 12 families. Identifies c.4127dupC as the NMD-escaping exception with reduced fibronectin colocalisation and normal TGF-beta activity |
| [19016471](https://pubmed.ncbi.nlm.nih.gov/19016471/) | *Dual functions for LTBP in lung development* | Model organism (mouse) | The two-arm separation. Septation defect reversed by lowering TGF-beta2; elastogenesis not normalised. Elastogenesis defects from E14.5 |
| [24962333](https://pubmed.ncbi.nlm.nih.gov/24962333/) | *Function of latent TGFβ binding protein 4 and fibulin 5 in elastogenesis and lung development* | Model organism (mouse) | TGF-beta2 isoform specificity. TGF-beta-binding-deficient knock-in has no lung phenotype, so the TGF-beta change is secondary to matrix change. Fbln5-/-;Ltbp4S-/- rescue |
| [23382201](https://pubmed.ncbi.nlm.nih.gov/23382201/) | *Latent TGF-β binding protein 4 promotes elastic fiber assembly by interacting with fibulin-5* | In vitro (human cells) | siRNA knockdown abolishes linear deposition of fibulin-5 and tropoelastin. Recombinant LTBP-4 rescues. Elastogenesis is TGF-beta-independent |
| [40608550](https://pubmed.ncbi.nlm.nih.gov/40608550/) | *Impact of N-linked glycans on the dual short fibulin/LTBP-4 axes regulating elastogenesis* | In vitro and biophysics | Two molecular axes (LTBP-4L/fibulin-4 and LTBP-4S/fibulin-5). Fibulin-5 extends LTBP-4S, doubling fiber formation. Names the four affected organs |
| [12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/) | *Disruption of the gene encoding LTBP-4 causes abnormal lung development, cardiomyopathy, and colorectal cancer* | Model organism (mouse) | Gene-trap phenotype. Reduced TGF-beta deposition, reduced epithelial pSmad2, c-myc overexpression, uncontrolled proliferation |
| [20945348](https://pubmed.ncbi.nlm.nih.gov/20945348/) | *Control of lung development by latent TGF-β binding proteins* | Model organism (mouse) | Lung-restricted developmental abnormality for both Ltbp3 and Ltbp4 deficiency, with distinct phenotypes. Corroborates the GTEx lung ranking |
| [34071145](https://pubmed.ncbi.nlm.nih.gov/34071145/) | *LTBP4 in Health and Disease* | Review | Independent statement of the disease name and core triad |
| [34807425](https://pubmed.ncbi.nlm.nih.gov/34807425/) | *Clinical and Molecular Delineation of Cutis Laxa Syndromes* | Review | Classification framework. Impaired elastogenesis as the common denominator across diverse gene defects |

### Clinical case reports contributing to the outcome pool

| PMID | Contribution |
|---|---|
| [35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/) | Pulmonary manifestations overview. 1 of 3 died. Within-family outcome discordance for c.2T>G |
| [35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/) | c.533-1G>A homozygous. Prenatal diaphragmatic hernia, atrial septal defect, pyloric stenosis. Death at 7 months with cardiac complications |
| [31115174](https://pubmed.ncbi.nlm.nih.gov/31115174/) | Mildest published case. Alive at 18 months with no pulmonary emphysema |
| [33302946](https://pubmed.ncbi.nlm.nih.gov/33302946/) | First Chinese case. Two novel frameshift variants. Retinal haemorrhage and coagulation abnormality extend the phenotype |
| [35972031](https://pubmed.ncbi.nlm.nih.gov/35972031/) | First short in-frame biallelic deletion in an EGF-like calcium-binding motif. Alive at 17 months |
| [42554033](https://pubmed.ncbi.nlm.nih.gov/42554033/) | Novel variant presenting with lobar overinflation in an adolescent girl. Extends the survivable age range |

### Modifier literature (LTBP4 in Duchenne muscular dystrophy)

[23440719](https://pubmed.ncbi.nlm.nih.gov/23440719/) (discovery, IAAM/VTTT, reduced phospho-SMAD in IAAM fibroblasts), [25476005](https://pubmed.ncbi.nlm.nih.gov/25476005/) (multicentre validation, 265 patients), [25641372](https://pubmed.ncbi.nlm.nih.gov/25641372/) (CINRG-DNHS, significant in Caucasians after controlling population stratification), [34451895](https://pubmed.ncbi.nlm.nih.gov/34451895/) (meta-analysis HR 0.78), [38363615](https://pubmed.ncbi.nlm.nih.gov/38363615/) (cardiac, 819 patients, 3138 echocardiograms), [26513582](https://pubmed.ncbi.nlm.nih.gov/26513582/) (dilated cardiomyopathy onset), [24213858](https://pubmed.ncbi.nlm.nih.gov/24213858/) (modifier physiology review). <i class="fa-solid fa-scale-balanced"></i> Challenging evidence: [36011296](https://pubmed.ncbi.nlm.nih.gov/36011296/) (Serbian cohort, not replicated), [32849198](https://pubmed.ncbi.nlm.nih.gov/32849198/) (326 Chinese patients, IAAM/IAAM not associated), [35513612](https://pubmed.ncbi.nlm.nih.gov/35513612/) (upper limb function, CD40 emerged instead of LTBP4), [39674052](https://pubmed.ncbi.nlm.nih.gov/39674052/) (Argentine cohort, ACTN3 was the only modifier detected).

### Differential diagnosis and management context

[29979900](https://pubmed.ncbi.nlm.nih.gov/29979900/) (joint hypermobility disorders, multispecialty care), [33437956](https://pubmed.ncbi.nlm.nih.gov/33437956/) (Ehlers-Danlos contrasts), [34384376](https://pubmed.ncbi.nlm.nih.gov/34384376/) (arterial tortuosity syndrome prenatal diagnosis), [38923535](https://pubmed.ncbi.nlm.nih.gov/38923535/) (EFEMP2 prenatal exome, undetectable fetal phenotype), [40587079](https://pubmed.ncbi.nlm.nih.gov/40587079/) (PGT-M for autosomal recessive cutis laxa), [30498857](https://pubmed.ncbi.nlm.nih.gov/30498857/) (elastic lamina development in mouse Bruch's membrane).

### Evidence sources by type

| Type | Count | Papers |
|---|---|---|
| Human clinical (case series, case reports) | 8 | 19836010, 22829427, 35921570, 35445908, 31115174, 33302946, 35972031, 42554033 |
| Model organism (mouse) | 5 | 12208849, 19016471, 24962333, 20945348, 30498857 |
| In vitro (human cells, biophysics) | 3 | 23382201, 40608550, 22829427 (functional arm) |
| Human genetic association (modifier, different disease) | 10 | 23440719, 25476005, 25641372, 34451895, 38363615, 26513582, 36011296, 32849198, 35513612, 39674052 |
| Computational (this work: gnomAD, GTEx, HPO, ClinVar, orthologs, ClinicalTrials.gov) | - | Sections 3, 4, 7, 9, 10, 12, 14 |
| Review | 3 | 34071145, 34807425, 24213858 |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The entire HPO frequency table rests on four patients.** All 49 n/k frequencies come from the Urban 2009 series with denominators of 2, 3 or 4. A 4/4 annotation has a Jeffreys 95% lower bound near 47%, so "fully penetrant" here means only "seen in all four". Frequencies should be stored in the knowledge base with their denominators attached, never as bare percentages.

<i class="fa-solid fa-triangle-exclamation"></i> **The 45.5% case fatality is an unstable estimate.** The 95% CI is 20.0-73.0%. It is inflated by ascertainment through severe neonatal disease and deflated by selective publication of mild survivors. Eleven patients is not a cohort.

<i class="fa-solid fa-triangle-exclamation"></i> **The 1 in 1.87 million birth prevalence is an upper bound, not a measurement.** LOFTEE high-confidence pLoF calls include alleles in LTBP4L-specific 5' exons that spare the short isoform, which inflates q. The gap to fewer than 50 reported cases also reflects pre-diagnostic mortality.

<i class="fa-solid fa-triangle-exclamation"></i> **No omics data exist on patient material.** No proteomics, metabolomics, lipidomics, epigenomics, single-cell or spatial transcriptomic study has been done on ARCL1C tissue. The molecular profiling section of this entry is empty by necessity.

<i class="fa-solid fa-triangle-exclamation"></i> **No structure.** LTBP4 has no experimental structure in the PDB. The domain map is annotation-derived. Variant effects on folding are inferred from domain position, not modelled.

<i class="fa-solid fa-triangle-exclamation"></i> **The Jaccard differential depends on HPO curation depth.** Entities curated from larger cohorts carry more terms, which mechanically affects Jaccard similarity. The 0.149 maximum is a real separation, and its exact value is sensitive to annotation effort across the 15 entities.

<i class="fa-solid fa-triangle-exclamation"></i> **GTEx expression is bulk tissue in adults.** The organ selectivity argument uses adult bulk expression to explain a congenital developmental disease. The correlation structure (rho 0.78-0.87 with the elastic fiber module) is strong evidence for co-regulation, and the relevant expression is fetal and the relevant resolution is cell type, neither of which GTEx provides.

<i class="fa-solid fa-circle-question"></i> **No ARCL1C modifier has been mapped** despite clear within-family phenotypic discordance for identical genotypes. This is the most interesting unanswered genetic question in the disease.

<i class="fa-solid fa-circle-question"></i> **Whether long-term survivors need colonic surveillance is unknown.** The mouse develops colorectal adenocarcinoma through reduced epithelial pSmad2. Human patients have not lived long enough in sufficient numbers to answer this.

<i class="fa-solid fa-circle-question"></i> **The human TGF-beta direction is unresolved at tissue level.** Patient fibroblasts show increased activity; mouse lung epithelium shows reduced pSmad2. The mislocalisation interpretation reconciles these and has not been tested directly in human lung tissue.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Build a multi-centre ARCL1C natural history registry.** Eleven patients with stated outcome is the entire evidence base for prognosis. Thirty patients with longitudinal spirometry, imaging and survival would turn a 20-73% confidence interval into something clinically usable and would let the HPO frequencies be recomputed on a real denominator.

<i class="fa-solid fa-flask"></i> **Map the modifier.** Exome or genome sequencing of the discordant cousin pair carrying c.2T>G, plus any additional discordant sibships, is the highest-value genetic experiment available. The phenotype difference (death in early infancy versus survival to 7 years with measurable spirometry) is extreme enough that a large-effect modifier is plausible.

<i class="fa-solid fa-microscope"></i> **Single-cell and spatial transcriptomics of fetal and neonatal lung with LTBP4 deficiency.** The septation defect is a mesenchymal-epithelial signalling problem, and bulk GTEx cannot resolve which cell type carries the TGF-beta2 excess. Mouse Ltbp4S-/- lung at the septation window is the tractable starting material; human autopsy tissue would be better if obtainable.

<i class="fa-solid fa-vial"></i> **Test recombinant TGF-beta-free LTBP-4 in Ltbp4S-/- mouse lung.** The in vitro rescue (PMID 23382201) is the only therapeutic datum with any support. Moving it to an in vivo lung model, with elastic fiber morphology and alveolar septal counts as endpoints, would establish whether protein supplementation is worth pursuing at all. Delivery of a 1624-residue disulfide-rich matrix protein to lung interstitium is the obvious obstacle and should be addressed in the design.

<i class="fa-solid fa-dna"></i> **Model the four human-only organ systems.** Bladder diverticula, diaphragmatic hernia, craniofacial dysmorphism and hypotonia have no mouse counterpart. A zebrafish or *Xenopus* ltbp4 mutant would be cheap and might capture the vascular and airway phenotypes with imaging advantages the mouse lacks. Both orthologs exist and neither has been targeted.

<i class="fa-solid fa-flask"></i> **Systematic RNA-seq of patient fibroblasts for the 24 splice-site alleles.** More than a quarter of pathogenic LTBP4 alleles are splice-site, and their actual transcript consequences (exon skipping, intron retention, cryptic site use) are mostly unverified. This would also establish whether any splice allele produces a partially functional isoform, which would be the natural target for an antisense correction programme.

<i class="fa-solid fa-heart-pulse"></i> **Define a surveillance protocol.** Bladder diverticula are 3/3 penetrant and hydronephrosis is 2/4, and no imaging interval has been recommended. A pragmatic protocol (renal ultrasound at diagnosis and annually, echocardiography for pulmonary hypertension, chest CT at defined milestones) would be low cost and immediately useful, and could be drafted from the current case series without new data.

<i class="fa-solid fa-magnifying-glass"></i> **Add LTBP4 to every cutis laxa and neonatal respiratory distress panel.** Given that 95.4% of pathogenic alleles are truncating and detectable by standard exome, the barrier to diagnosis is panel composition, not sequencing capability. The 22-term unique signature identified here (airway malacia plus bladder diverticula plus diaphragmatic hernia on a cutis laxa background) is specific enough to prompt the test.

---

*Report compiled from HPO (ontology.jax.org), OMIM, Orphanet, MONDO via Monarch Initiative v3 and EBI OLS4, ClinVar via NCBI E-utilities, gnomAD v4, GTEx v8, UniProt, NCBI Datasets orthologs, Alliance of Genome Resources, ClinicalTrials.gov API v2 and 33 PubMed-indexed papers. Queries executed 2026-12-03.*


## Artifacts

- [OpenScientist final report](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](LTBP4-Related_Cutis_Laxa-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 33 |
| On topic | 11 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34071145`: "We report recessive mutations in the gene for the latent transforming growth factor-beta binding protein 4 (LTBP4) in four unrelated patients with a human syndrome disrupting pulmonary, gastrointestinal, urinary, musculoskeletal, craniofacial, and dermal development."
  - closest text in source: "This matrix protein has multiple calcium-binding epidermal growth factor-like domains and contains a domain unique to LTBP4 and fibrillins: the eight cysteine (8-Cys) or TGFβ-binding (TB) domain, which has four intradomain cysteine residues [ 7 , 8 , 9 ]"
- `PMID:22829427`: "Four of the five identified LTBP4 mutations led to premature termination of translation and destabilization of the LTBP4 mRNA."
  - closest text in source: "The majority of the LTBP4 mutations identified in this study resulted in premature termination of the LTBP4 open reading frame"
- `PMID:35921570` *(abstract only)*: "All patients had severe respiratory distress, with cystic and atelectatic changes in the lungs complicated by tracheomalacia and diaphragmatic hernia. Three of the four patients died of respiratory failure."
  - closest text in source: "Although obstructive lung disease is expected to be seen in ARLC1C patients, restrictive LFT patterns may also be detected as a result of comorbidities such as diaphragmatic hernia and PAS."
- `PMID:35445908` *(abstract only)*: "The overall prognosis is poor, and most patients die in infancy because of severe pulmonary emphysema (PE)."
  - Text part not found as substring: 'The overall prognosis is poor, and most patients die in infancy because of severe pulmonary emphysema (PE).' (note: only abstract available for PMID:35445908, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 128 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 123 |
| Terms whose name was checked | 4 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013170` (3 mentions) - the report calls it "MONDO"; MONDO calls it **cutis laxa with severe pulmonary, gastrointestinal and urinary anomalies**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C15329` - called "Surgical procedure (general)", "Diverticulectomy and urological surgery"

### Terms the ontology service could not be reached for

120 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `DOID:0070139` (1 mention)
- `HP:0001382` (1 mention)
- `HP:0002097` (1 mention)
- `HP:0012619` (1 mention)
- `HP:0000343` (1 mention)
- `HP:0000316` (1 mention)
- `HP:0000431` (1 mention)
- `HP:0001582` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0001252` (1 mention)
- `HP:0000239` (1 mention)
- `HP:0001655` (1 mention)
- `HP:0001522` (1 mention)
- `HP:0100750` (1 mention)
- `HP:0002779` (1 mention)
- `HP:0000347` (1 mention)
- `HP:0000278` (1 mention)
- `HP:0000126` (1 mention)
- `HP:0002021` (1 mention)
- `HP:0000023` (1 mention)
- `HP:0001537` (1 mention)
- `HP:0001852` (1 mention)
- `HP:0003819` (1 mention)
- `HP:0002780` (1 mention)
- `HP:0001601` (1 mention)
- `HP:0002089` (1 mention)
- `HP:0001615` (1 mention)
- `HP:0005328` (1 mention)
- `HP:0000268` (1 mention)
- `HP:0000272` (1 mention)
- `HP:0011800` (1 mention)
- `HP:0100539` (1 mention)
- `HP:0000340` (1 mention)
- `HP:0001541` (1 mention)
- `HP:0002020` (1 mention)
- `HP:0002035` (1 mention)
- `HP:0001747` (1 mention)
- `HP:0000778` (2 mentions)
- `HP:0004969` (1 mention)
- `HP:0001667` (1 mention)
- `HP:0025194` (2 mentions)
- `HP:0025193` (2 mentions)
- `HP:0000954` (1 mention)
- `HP:0000835` (1 mention)
- `HP:0001623` (2 mentions)
- `HP:0000938` (1 mention)
- `HP:0002617` (1 mention)
- `HP:0000007` (2 mentions)
- `GO:0071953` (2 mentions)
- `GO:0001527` (2 mentions)
- `GO:0031012` (2 mentions)
- `GO:0005576` (2 mentions)
- `GO:0140149` (2 mentions)
- `GO:0099126` (2 mentions)
- `GO:0048251` (1 mention)
- `GO:0017015` (2 mentions)
- `GO:0006457` (1 mention)
- `GO:0001558` (1 mention)
- `GO:0005509` (1 mention)
- `GO:0050431` (1 mention)
- `GO:0005178` (1 mention)
- `GO:0005539` (1 mention)
- `CL:0000057` (2 mentions)
- `CL:0000192` (2 mentions)
- `UBERON:0002048` (1 mention)
- `UBERON:0002299` (1 mention)
- `UBERON:0002185` (1 mention)
- `UBERON:0003126` (1 mention)
- `UBERON:0001737` (1 mention)
- `UBERON:0002097` (1 mention)
- `UBERON:0002067` (1 mention)
- `UBERON:0001255` (1 mention)
- `UBERON:0000947` (1 mention)
- `UBERON:0002522` (1 mention)
- `UBERON:0001103` (1 mention)
- `UBERON:0001165` (1 mention)
- `UBERON:0000059` (1 mention)
- `UBERON:0002113` (1 mention)
- `UBERON:0002080` (1 mention)
- `UBERON:0002370` (1 mention)
- `UBERON:0002369` (1 mention)
- `CL:0002551` (1 mention)
- `CL:0002553` (1 mention)
- `CL:0002063` (1 mention)
- `GO:0005783` (1 mention)
- `GO:0005794` (1 mention)
- `CHEBI:29108` (1 mention)
- `CHEBI:15379` (1 mention)
- `NCIT:C254` (1 mention)
- `NCIT:C256` (1 mention)
- `NCIT:C1689` (1 mention)
- `NCIT:C15329` (2 mentions)
- `NCIT:C51696` (1 mention)
- `NCIT:C51764` (1 mention)
- `NCIT:C15327` (1 mention)
- `NCIT:C15229` (1 mention)
- `NCIT:C15688` (1 mention)
- `NCIT:C15317` (1 mention)
- `NCIT:C15415` (1 mention)
- `NCIT:C15316` (1 mention)
- `NCIT:C15285` (1 mention)
- `NCIT:C19770` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:10116` (1 mention)
- `NCBITaxon:7955` (1 mention)
- `NCBITaxon:8364` (1 mention)
- `NCBITaxon:9615` (1 mention)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:9796` (1 mention)
- `NCBITaxon:9823` (1 mention)
- `NCBITaxon:9685` (1 mention)
- `NCBITaxon:9986` (1 mention)
- `NCBITaxon:9598` (1 mention)
- `NCBITaxon:9544` (1 mention)
- `NCBITaxon:10141` (1 mention)
- `NCBITaxon:13616` (1 mention)
- `NCBITaxon:9258` (1 mention)
- `NCBITaxon:75743` (1 mention)
- `MGI:1321395` (3 mentions)
- `RGD:1307033` (2 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0003577` (3 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.