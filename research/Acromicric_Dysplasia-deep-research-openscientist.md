---
provider: openscientist
model: openscientist-autonomous
cached: true
start_time: '2026-12-28T22:55:07.903906'
end_time: '2026-12-28T22:55:07.925625'
duration_seconds: 0.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Acromicric Dysplasia
  mondo_id: MONDO:0007055
  category: Mendelian
  causal_genes: FBN1
  omim_id: OMIM:102370
  synonyms: not recorded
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
provider_job_id: 280432d0-f21c-48bd-ad01-858006d44369
provider_job_url: https://www.openscientist.io/job/280432d0-f21c-48bd-ad01-858006d44369
run_metadata:
  job_id: 280432d0-f21c-48bd-ad01-858006d44369
citation_count: 19
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 19
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 128
  verified: 116
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 100
  labels_matching: 100
  not_configured: 4
  not_configured_terms:
  - OMIM:102370
  - ORPHA:969
  - DOID:0111243
  - MGI:95489
  service_unreachable: 7
  obsolescence_unchecked: 28
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 22
artifact_sources:
  openscientist_artifacts_zip: 22
artifacts:
- filename: final_report.html
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_fbn1_clinvar_plp.csv
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_fbn1_clinvar_plp.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist fbn1 clinvar plp
- filename: provenance_plot_1.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Acromicric Dysplasia
- **MONDO ID:** MONDO:0007055 (if available)
- **Causal gene(s):** FBN1
- **OMIM:** OMIM:102370
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Acromicric Dysplasia** covering all of the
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

# Acromicric dysplasia (MONDO:0007055): disease knowledge base research report

Prepared 2026-12-28 after 5 investigation iterations, 13 recorded findings and 37 papers reviewed.
All ontology identifiers in this report were resolved through the EBI Ontology Lookup Service
(OLS4), the HPO annotation API, HGNC REST, NCBI Gene, gnomAD or UniProt during this investigation.
None were written from memory. Where no term resolved, the concept is left unmapped and this is
stated.

---

## Summary

**Acromicric dysplasia is a rare autosomal dominant skeletal dysplasia caused by heterozygous
in-frame missense variants in FBN1** (HGNC:3603 (FBN1), NCBI GeneID 2200, Ensembl ENSG00000166147,
UniProt P35555, 2,871 aa, locus 15q21.1), restricted to exons 41-43 encoding the fifth
TGF-beta-binding protein-like domain (TB5) of fibrillin-1. It presents with severe disproportionate
short stature, small hands and feet, brachydactyly, mild joint limitation, a round face with a short
nose and long philtrum, and normal intelligence. It is allelic with geleophysic dysplasia type 2 and
Weill-Marchesani syndrome type 2, and it is the clinical mirror of Marfan syndrome, which arises
from FBN1 variants elsewhere in the same gene. The template supplied OMIM:102370, which is the
phenotype entry; the FBN1 gene entry is OMIM 134797, and the two must not be conflated in a
knowledge base record.

Three statistical results define the entry, and all three were re-derived from source in the final
iteration rather than taken from stored values. The mutational hotspot is real and quantifiable
independently of the papers that first described it: among 869 pathogenic or likely pathogenic FBN1
missense records in ClinVar with a parseable protein position, 8 of 38 (21%) acromelic-annotated
variants fall in residues 1689-1770 against 13 of 791 (1.6%) of marfanoid-only variants, Fisher
exact one-sided OR = 16.0, p = 1.21e-06. The hotspot is not explained by domain-wide evolutionary
constraint: of 2,783 gnomAD v4 FBN1 missense variants with a position, 68 fall in the window against
79.5 expected from its 2.86% share of the protein (obs/exp 0.86, binomial one-sided p = 0.104), a
negative result that reframes pathogenicity as residue-specific, with 16 of 24 pathogenic missense
in the window altering a cysteine. Acromicric dysplasia is separated from its allelic twin
geleophysic dysplasia by the complete absence of cardiorespiratory disease: heart valve disease 0 of
16 versus 15 of 22 (p = 1.96e-05) and upper airway obstruction 0 of 16 versus 6 of 22 (p = 0.0299)
in the Marzin 2021 cohort, which is why acromicric dysplasia carries a near-normal life expectancy.

Two practical cautions follow for anyone populating a knowledge base entry. A naive ClinVar query
for "acromicric dysplasia" returns 534 records, but most are panel submissions that paste the full
FBN1 disease list onto a cbEGF cysteine variant that actually causes Marfan syndrome; only three
records carry an acromelic-specific trait set. And UniProt annotates the TB domain at residues
1693-1748 while reported disease alleles run 1696-1768, so a curation rule written to the UniProt
boundary silently drops p.Asp1758Tyr, p.Gly1762Ser and p.Asp1768del. This report adopts the window
1689-1770 (exons 41-43) throughout.

{{figure:plot_8.png|caption=The three statistical results that define the acromicric dysplasia entry. A: ClinVar pathogenic FBN1 missense variants annotated to an acromelic disorder concentrate in residues 1689-1770 at 16 times the rate of marfanoid-only variants. B: the same window carries ordinary levels of standing missense variation in gnomAD v4, so the hotspot is residue-specific. C: in the Marzin 2021 cohort, heart valve disease and upper airway obstruction occur only in geleophysic dysplasia, never in acromicric dysplasia.}}

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: Causal variants are confined to one of 65 FBN1 domains

Le Goff et al. 2011 ([PMID: 21683322](https://pubmed.ncbi.nlm.nih.gov/21683322/)) established the
locus: *"We identified 16 heterozygous FBN1 mutations that are all located in exons 41 and 42 and
encode TGFβ-binding protein-like domain 5 (TB5) of FBN1 in 29 GD and AD cases."* The restriction has
held across every subsequent cohort. Arnaud et al. 2024
([PMID: 38458756](https://pubmed.ncbi.nlm.nih.gov/38458756/)) report that *"in GPHYSD/ACMICD, the 28
known heterozygous FBN1 pathogenic variants all affect exons 41-42 encoding TGFβ-binding
protein-like domain 5 (TB5)"*. Yu et al. 2024
([PMID: 38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/)) found 4 distinct heterozygous missense
variants in 6 Chinese acromicric dysplasia patients, all in exons 42-43: c.5183C>T (p.Ala1728Val),
c.5284G>A (p.Gly1762Ser), c.5156G>T (p.Cys1719Phe) and c.5272G>T (p.Asp1758Tyr). Zhang et al. 2026
([PMID: 42558297](https://pubmed.ncbi.nlm.nih.gov/42558297/)) state that *"All the variants were
heterozygous missense mutations clustered in the TB5 domain, including two novel de novo variants."*

No nonsense, frameshift or splice variant causes acromicric dysplasia. That absence is
mechanistically informative rather than an ascertainment gap, because FBN1 truncating alleles are
well documented and they cause Marfan syndrome.

### <i class="fa-solid fa-chart-column"></i> Finding 2: The hotspot is 16-fold enriched, confirmed by a database-wide test

Rather than cite the hotspot, this investigation tested it. All 2,649 pathogenic or likely
pathogenic FBN1 records were retrieved from ClinVar through NCBI E-utilities on 2026-12-28 (2,116
Pathogenic, 533 Pathogenic/Likely pathogenic), of which 869 are missense with a parseable protein
position.

| Group | In residues 1689-1770 | Outside | Proportion |
|---|---|---|---|
| Condition list mentions an acromelic disorder | 8 | 30 | 21.1% |
| Marfanoid conditions only | 13 | 778 | 1.6% |
| Uniform expectation over 2,871 aa | 1.09 of 38 | | 2.86% |

Fisher exact one-sided OR = 16.0, p = 1.21e-06. Against the uniform positional expectation, binomial
one-sided p = 1.01e-05. Within the window, 24 pathogenic missense variants exist in total and
**16 of them alter a cysteine**, which points at the eight-cysteine disulfide framework of the TB
fold as the structural target.

{{figure:plot_2.png|caption=Positional distribution of ClinVar pathogenic and likely pathogenic FBN1 missense variants along the 2,871-residue protein. Acromelic-annotated variants concentrate in the TB5 window while marfanoid variants are distributed along the whole gene.}}

{{figure:plot_3.png|caption=Positional enrichment test. Acromelic-annotated FBN1 missense variants fall in residues 1689-1770 at 21.1% versus 1.6% for marfanoid-only variants, Fisher exact one-sided OR = 16.0, p = 1.21e-06.}}

### <i class="fa-solid fa-circle-xmark"></i> Finding 3: The window shows no population constraint, a negative result that reframes the mechanism

FBN1 is severely loss-of-function intolerant in gnomAD v4: pLI = 1.0, LOEUF = 0.108, obs/exp LoF =
0.079 (29 observed versus 365 expected), LoF Z = 14.92, missense Z = 8.60, obs/exp missense = 0.669.
That constraint describes the Marfan mechanism and carries no information about acromicric
dysplasia, which needs an expressed in-frame allele.

Testing whether the TB5 window is itself missense-depleted returned a clean negative. Of 2,783
gnomAD v4 FBN1 missense variants with a parseable protein position, 68 fall in residues 1689-1770
against 79.5 expected from the window's 2.86% share of the protein: obs/exp = 0.86, binomial
one-sided p = 0.104. Restricting to rare alleles (AF < 1e-4) gives 68 of 2,733, obs/exp = 0.87. The
window is an ordinary stretch of fibrillin-1 by population-genetic standards.

Of the 10 literature-reported disease alleles, 8 are completely absent from roughly 800,000
sequenced individuals. c.5179C>T (p.Arg1727Trp) appears at maximum AF 4.79e-06 and c.5284G>A
(p.Gly1762Ser) at 6.57e-06, which is consistent with a condition compatible with normal lifespan and
reproduction, so purifying selection against these alleles is weak.

{{figure:plot_4.png|caption=gnomAD v4 constraint on FBN1, the absence of acromicric dysplasia alleles from the population, and missense variant density across the TB5 window. The window is not depleted of standing missense variation (obs/exp 0.86, p = 0.104).}}

### <i class="fa-solid fa-heart-pulse"></i> Finding 4: Organ involvement separates acromicric from geleophysic dysplasia

Marzin et al. 2021 ([PMID: 33082559](https://pubmed.ncbi.nlm.nih.gov/33082559/)) is the largest
natural history study: a monocentric retrospective series of 38 molecularly confirmed patients seen
2008-2018 (22 geleophysic dysplasia, of which 12 ADAMTSL2, 8 FBN1 and 2 LTBP3; 16 acromicric
dysplasia, of which 15 FBN1 and 1 LTBP3). The abstract states: *"Among GD patients, 68% presented
with heart valve disease and 25% developed upper airway obstruction. No AD patient developed
life-threatening cardiorespiratory issues."* and *"Early death occurred in eight GD and one AD."*

Recomputed from those counts:

| Outcome | Geleophysic (n = 22) | Acromicric (n = 16) | Test |
|---|---|---|---|
| Heart valve disease | 15 (68%) | 0 (0%) | Fisher p = 1.96e-05 |
| Upper airway obstruction | 6 (25%) | 0 (0%) | Fisher p = 0.0299 |
| Early death | 8 (36.4%) | 1 (6.3%) | Fisher p = 0.0525, Haldane OR = 6.06 (95% CI 0.93-39.61) |

The mortality comparison is directionally consistent and large in effect, with a confidence interval
spanning 0.93 to 39.61 that reflects how few patients exist worldwide. Zhang et al. 2026
([PMID: 42558297](https://pubmed.ncbi.nlm.nih.gov/42558297/)) replicate the dichotomy independently:
*"Multisystem involvement, including skeletal abnormalities, airway and otologic complications, skin
thickening, joint limitation, hepatomegaly, and cardiopulmonary disease (50.0%, exclusively on GD2),
was common."*

Within FBN1, Marzin et al. report that patients carrying a cysteine-substituting variant had a worse
outcome, which aligns with the ClinVar observation that 16 of 24 pathogenic missense in the window
alter a cysteine.

{{figure:plot_5.png|caption=Cardiorespiratory outcomes separate acromicric dysplasia from geleophysic dysplasia in the Marzin 2021 cohort of 38 patients, alongside reported height SDS and the response to recombinant human growth hormone.}}

### <i class="fa-solid fa-scale-balanced"></i> Finding 5: Genotype does not determine which branch a patient takes

Tian et al. 2024 ([PMID: 39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/)) report a family
carrying c.5179C>T (p.Arg1727Trp) in which *"The proband and her mother were diagnosed with AD, and
her elder sister with GD2."* One allele, two diagnoses, one of which is life-limiting and one of
which is not. A modifier gene, a stochastic developmental factor, or both must act downstream of the
shared molecular lesion. None has been identified. This is the largest open question in the
pathophysiology and the single most important caveat for prognostic counselling.

### <i class="fa-solid fa-microscope"></i> Finding 6: Radiology places the patient in the group but cannot name the gene

Melgarejo et al. 2026 ([PMID: 42262217](https://pubmed.ncbi.nlm.nih.gov/42262217/)) report that
*"Radiological findings were consistent in the hands (brachymetacarpal and brachyphalangeal
features, notches in the metacarpals, and delayed ossification of the carpus)."* The ceiling on what
imaging can achieve is set by Allali et al. 2011
([PMID: 21415077](https://pubmed.ncbi.nlm.nih.gov/21415077/)), who compared ADAMTSL2-positive and
ADAMTSL2-negative geleophysic dysplasia across 33 patients: *"No differences were found concerning
heart involvement, skin thickness, recurrent respiratory and ear infections, bronchopulmonary
insufficiency, laryngo-tracheal stenosis, deafness, and radiographic features."*

Radiographic features also change with age. Güneş et al. 2026
([PMID: 42151490](https://pubmed.ncbi.nlm.nih.gov/42151490/)) followed 12 Turkish patients from 9
families for a median 8.1 years and found that *"In all patients with geleophysic dysplasia, height
normalized during follow-up, and in two, initial acromelia and broad phalanges on hand radiographs
resolved over time."* A single film at one age can mislead.

### <i class="fa-solid fa-pills"></i> Finding 7: Zero registered clinical trials, and a growth hormone response that attenuates

The ClinicalTrials.gov API v2, queried on 2026-12-28, returned **0 studies for "acromicric
dysplasia", 0 for "geleophysic dysplasia" and 0 for "acromelic dysplasia"**. Every therapeutic claim
in this disease group rests on case reports and small retrospective series.

Recombinant human growth hormone is used off-label with a consistent pattern across independent
reports: an early gain of roughly 0.7-0.8 SDS that then attenuates, against a baseline mean height
of -5.28 SDS. Shen et al. 2023 ([PMID: 36998968](https://pubmed.ncbi.nlm.nih.gov/36998968/)),
followed over 5 years: *"The efficacy of rhGH was apparent in the first year of treatment; the
height increased from -3.64 standard deviation score (SDS) to -2.88 SDS, while the efficacy weakened
from the second year."* Tian et al. 2024: *"The proband was treated with recombinant human growth
hormone (rhGH) and had a body length gain of 0.72 SDS in half a year"*, with the explicit caveat
that *"The efficacy of rhGH therapy in patients with acromelic dysplasia is controversial."*

### <i class="fa-solid fa-table"></i> Finding 8: The full HPO annotation set, with two frequency bands that recent cohorts contradict

The HPO annotation API, queried for OMIM:102370 and ORPHA:969 on 2026-12-28, returned 43 annotation
rows over 29 unique HP terms, with Orphanet frequency bands on 22. The diagnostic weight sits in the
occasional band, not the very frequent band: severe short stature, a round face and a short nose
occur across the whole acromelic group and in pseudohypoparathyroidism, while HP:0005900 (Fifth
metacarpal with ulnar notch) is the sign that points at this disease.

{{figure:plot_7.png|caption=Acromicric dysplasia phenotypes grouped by Orphanet frequency band. The very frequent band is dominated by sensitive but non-specific growth and craniofacial terms; the discriminating radiographic sign sits in the occasional band.}}

{{figure:plot_1.png|caption=HPO phenotype profile of acromicric dysplasia with annotated frequencies from OMIM:102370 and ORPHA:969.}}

---

## Disease knowledge base entry

### 1. Disease information

Acromicric dysplasia is a member of MONDO:0019695 (acromelic dysplasia), characterised by severe
short stature with short extremities, short hands and feet, stiff joints, distinctive facial
features and normal cognition. Growth failure is postnatal and progressive through childhood. Hand
radiographs carry the diagnostic signature.

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0007055 (Acromicric dysplasia) |
| OMIM phenotype | 102370 |
| OMIM gene (FBN1) | 134797 |
| Orphanet | ORPHA:969 |
| MeSH | C535662 |
| DOID | DOID:0111243 |
| ICD-9 | 756.59 |
| ICD-11 foundation | 1006372687 |
| SNOMED CT | 254090007 |
| UMLS | C0265287 |
| GARD | 0000007 |
| MedGen | 78549 |
| NORD | 725 |

All cross-references were read from the OLS4 MONDO record for MONDO:0007055.

**Synonyms.** The research brief records none. Literature and MONDO use "acromicric dysplasia" and
the abbreviation AD, which in this field means acromicric dysplasia and not autosomal dominant.
<i class="fa-solid fa-triangle-exclamation"></i> Text mining on the abbreviation will produce false
positives.

**Information source.** Aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD)
plus individual case reports and small retrospective cohorts. There is no patient registry and no
EHR-derived cohort for this disease.

### 2. Etiology

**Causal factor.** Monogenic. Heterozygous missense variants, and one reported single-codon in-frame
deletion, in FBN1 exons 41-43.

**Genetic risk factors.** The causal variant is the entire genetic risk. No susceptibility locus,
GWAS signal or polygenic contribution is described, and none would be expected for a fully penetrant
Mendelian dominant. No modifier gene has been identified, yet one must exist or stochastic
developmental variation must act, because p.Arg1727Trp gives acromicric dysplasia in a proband and
her mother and geleophysic dysplasia 2 in her sister
([PMID: 39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/)).

**Environmental risk factors.** None identified. No toxin, occupational exposure, infection or
lifestyle factor has been linked to acromicric dysplasia. Advanced paternal age is the general
expectation for de novo dominant missense alleles but has not been measured here.

**Protective factors.** None known. The gnomAD analysis gives no support for a protective modifier
allele. Two recognised disease alleles appear as near-singletons (AF 4.79e-06 and 6.57e-06), which
reflects weak purifying selection against a condition compatible with normal reproduction.

**Gene-environment interactions.** Not applicable. None documented.

### 3. Phenotypes

Retrieved from the HPO annotation API on 2026-12-28 for OMIM:102370 and ORPHA:969.

**Very frequent (80-99%).** HP:0003510 (Severe short stature), HP:0001156 (Brachydactyly),
HP:0200055 (Small hand), HP:0004279 (Short palm), HP:0000311 (Round face), HP:0000343 (Long
philtrum), HP:0000463 (Anteverted nares), HP:0000527 (Long eyelashes), HP:0000534 (Abnormal eyebrow
morphology), HP:0003196 (Short nose).

**Frequent (30-79%).** HP:0000179 (Thick lower lip vermilion), HP:0000160 (Narrow mouth),
HP:0000414 (Bulbous nose), HP:0000762 (Decreased nerve conduction velocity).

**Occasional (5-29%).** HP:0005900 (Fifth metacarpal with ulnar notch), HP:0010049 (Short
metacarpal), HP:0002750 (Delayed skeletal maturation), HP:0001387 (Joint stiffness), HP:0003300
(Ovoid vertebral bodies), HP:0005930 (Abnormal epiphysis morphology), HP:0002823 (Abnormal femur
morphology), HP:0001609 (Hoarse voice).

**Annotated by OMIM without a frequency.** HP:0000006 (Autosomal dominant inheritance), HP:0001072
(Thickened skin), HP:0001773 (Short foot), HP:0002002 (Deep philtrum), HP:0003026 (Short long bone),
HP:0009803 (Short phalanx of finger), HP:0010579 (Cone-shaped epiphysis).

**Further terms seen in cohorts.** HP:0004322 (Short stature), HP:0001376 (Limitation of joint
mobility), HP:0012185 (Constrictive median neuropathy), HP:0002240 (Hepatomegaly), HP:0000403
(Recurrent otitis media), HP:0000405 (Conductive hearing impairment). In the allelic conditions and
not in acromicric dysplasia: HP:0001718 (Mitral stenosis), HP:0001650 (Aortic valve stenosis),
HP:0002777 (Tracheal stenosis), HP:0034375 (Spherophakia), HP:0000501 (Glaucoma).

<i class="fa-solid fa-scale-balanced"></i> **Two curated frequencies conflict with recent cohorts.**
Orphanet bands HP:0002750 (Delayed skeletal maturation) as occasional, but it was present in all 14
patients of Zhang et al. 2026: *"All patients exhibited severe short stature (mean height-SDS of
-5.28 ± 1.13) with brachydactyly and delayed bone age."* Joint stiffness is likewise banded
occasional although joint limitation is part of the defining description of the acromelic group. For
a knowledge base, the cohort number should take precedence over the legacy band.

**Phenotype type.** Almost all terms are physical manifestations and clinical signs. HP:0000762
(Decreased nerve conduction velocity) is the one laboratory or electrophysiological abnormality, and
it is the measurable counterpart of median nerve compression. There is no behavioural phenotype:
intelligence is normal, which separates this disease from pseudohypoparathyroidism type 1A and Myhre
syndrome.

**Onset, severity, progression.** Onset is postnatal, in infancy or early childhood, and insidious.
Growth failure is the presenting complaint, usually referred to paediatric endocrinology. Stature
severity is marked and consistent at a mean of -5.28 ± 1.13 SDS. Joint limitation progresses through
childhood but stays mild in acromicric dysplasia specifically: Güneş et al. 2026 report
*"Acromicric dysplasia showed mild joint limitation."* The course is chronic and lifelong with no
remission.

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data
exist for this disease. The functional burden described in case series is disproportionate short
stature, reduced hand function from brachydactyly plus joint limitation, and pain or sensory loss
from carpal tunnel compression. This is an evidence gap, not a negative finding.

### 4. Genetic and molecular information

**Causal gene.** FBN1, HGNC:3603 (FBN1), fibrillin 1, 15q21.1, NCBI GeneID 2200, Ensembl
ENSG00000166147, UniProt P35555 (2,871 aa), OMIM gene entry 134797.

**Variant location.** All reported causal alleles lie in exons 41-43 encoding TB5. UniProt annotates
the TB domain at residues 1693-1748, but reported disease alleles span 1696-1768, so the working
window for curation is **residues 1689-1770**.

**Reported alleles (literature).**

| Protein change | cDNA | Exon | Source |
|---|---|---|---|
| p.Tyr1696Cys | c.5087A>G | 41 | [PMID: 35660865](https://pubmed.ncbi.nlm.nih.gov/35660865/) (modelled in mouse) |
| p.Cys1719Phe | c.5156G>T | 42 | [PMID: 38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/), de novo |
| p.Ser1722Cys | c.5165C>G | 42 | [PMID: 37368377](https://pubmed.ncbi.nlm.nih.gov/37368377/) |
| p.Arg1727Trp | c.5179C>T | 42 | [PMID: 39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/) |
| p.Gly1726Asp | c.5177G>A | 42 | ClinVar, acromelic-specific trait list |
| p.Ala1728Thr | c.5182G>A | 42 | ClinVar, acromelic-specific trait list |
| p.Ala1728Val | c.5183C>T | 42 | [PMID: 38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/), [PMID: 36998968](https://pubmed.ncbi.nlm.nih.gov/36998968/) |
| p.Cys1748Phe | c.5243G>T | 42 | ClinVar, acromelic-specific trait list |
| p.Asp1758Tyr | c.5272G>T | 43 | [PMID: 38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/), de novo |
| p.Gly1762Ser | c.5284G>A | 43 | [PMID: 38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/) |
| p.Asp1768del | c.5304_5306del | 44 | [PMID: 37368377](https://pubmed.ncbi.nlm.nih.gov/37368377/) |

**Variant type and ACMG classification.** Missense dominates; one in-frame single-codon deletion is
reported. Recurrent TB5 alleles are classified Pathogenic or Likely pathogenic in ClinVar, supported
by PS1/PM1 (hotspot), PM2 (absent from population databases), PP1 (segregation in multigenerational
families) and PS2 for documented de novo events. Yu et al. 2024 give a worked example: FBN1
c.5156G>T was rated pathogenic on PS2+PM1+PM2_Supporting+PM5+PP3.

**Population allele frequency.** 8 of 10 literature alleles absent from gnomAD v4; p.Arg1727Trp at
maximum AF 4.79e-06, p.Gly1762Ser at 6.57e-06.

**Gene-level constraint.** pLI = 1.0, LOEUF = 0.108, obs/exp LoF = 0.079 (29 observed versus 365
expected), LoF Z = 14.92, missense Z = 8.60, obs/exp missense = 0.669.
<i class="fa-solid fa-circle-xmark"></i> These figures describe intolerance to loss of function,
which is the Marfan mechanism, and carry no information about acromicric dysplasia risk.

**Somatic versus germline.** Germline. No somatic acromicric dysplasia is described and the disease
has no neoplastic component, so COSMIC, ICGC and TCGA are not applicable.

**Functional consequence.** Dominant-negative or neomorphic. Evidence: FBN1 null alleles give Marfan
syndrome, and a single TB5 missense allele is sufficient for the growth phenotype in heterozygous
knock-in mice ([PMID: 35660865](https://pubmed.ncbi.nlm.nih.gov/35660865/)).

**Modifier genes.** None identified. ADAMTSL2 (GeneID 9719), ADAMTS10 (81794), ADAMTS17 (170691) and
LTBP3 (4053) are causal for the allied acromelic disorders, not modifiers of FBN1.

**Epigenetics.** <i class="fa-solid fa-triangle-exclamation"></i> No DNA methylation, histone
modification or chromatin study exists for acromicric dysplasia, and no episignature has been
reported. Gap, not a negative finding.

**Chromosomal abnormalities.** Not applicable. The disease is not caused by aneuploidy,
translocation, inversion or copy number change, so chromosomal microarray, karyotyping and FISH have
no diagnostic role.

<i class="fa-solid fa-triangle-exclamation"></i> **Curation hazard.** A naive ClinVar query for
"acromicric dysplasia" returns 534 records, most being panel submissions that paste every FBN1
disorder onto a cbEGF cysteine variant causing Marfan syndrome or ectopia lentis. Only three records
carry an acromelic-specific trait set. Curation must combine the exon 41-43 position filter with a
phenotype-specific assertion.

### 5. Environmental information

Not applicable. No environmental factor, lifestyle factor or infectious agent contributes to
acromicric dysplasia. The disease is fully explained by the germline FBN1 variant. Recording this
section as "not applicable" is itself the accurate knowledge base content.

### 6. Mechanism and pathophysiology

#### Causal chain

1. A **heterozygous in-frame missense variant arises in FBN1 exons 41-43** (TB5, residues
   approximately 1689-1770), most often substituting one of the eight framework cysteines (16 of 24
   pathogenic missense in the window). *Demonstrated: human genetics,
   [PMID: 21683322](https://pubmed.ncbi.nlm.nih.gov/21683322/); ClinVar OR = 16.0, p = 1.21e-06,
   computational, this work.*
2. This **leads to** an altered TB5 fold with a disrupted disulfide framework in secreted
   fibrillin-1. The allele is expressed and secreted rather than degraded. *Inferred from the
   cysteine bias and from the dominant-negative genetics; the mutant TB5 structure has not been
   solved.*
3. The altered domain **results in** loss of the direct FBN1-ADAMTSL2 interaction and
   disorganisation of the microfibrillar network. *Demonstrated in vitro in patient fibroblasts,
   [PMID: 21683322](https://pubmed.ncbi.nlm.nih.gov/21683322/).*
4. Loss of that interaction **results in** failure to assemble a dense fibrillin-1 plus LTBP-1
   microfibril scaffold around chondrocytes. *Demonstrated in model organisms: Fbn1(Y1698C) knock-in
   [PMID: 35660865](https://pubmed.ncbi.nlm.nih.gov/35660865/); Adamtsl2 knockout
   [PMID: 30303737](https://pubmed.ncbi.nlm.nih.gov/30303737/).*
5. The sparse scaffold **leads to** two concurrent downstream arms.
   - **5a, signalling arm:** loss of latent TGF-beta sequestration **leads to** enhanced TGF-beta
     receptor signalling with nuclear phospho-SMAD2. *Demonstrated in patient fibroblasts,
     [PMID: 21683322](https://pubmed.ncbi.nlm.nih.gov/21683322/), and quantified through the
     reciprocal ADAMTSL2 route, [PMID: 18677313](https://pubmed.ncbi.nlm.nih.gov/18677313/).*
   - **5b, proteolytic arm:** impaired secretion of ADAMTSL2, FBN1 and fibronectin **leads to**
     up-regulation of MMP-1 and MMP-14 with increased fibroblast migration. *Demonstrated in human
     FBN1-variant fibroblasts and in Adamtsl2 mouse lung and heart,
     [PMID: 40481143](https://pubmed.ncbi.nlm.nih.gov/40481143/). Its weight in cartilage
     specifically is inferred, since the measurements are in dermal fibroblasts.*
6. Both arms **result in** abnormal growth-plate chondrocyte proliferation and differentiation, with
   disturbed columnar and hypertrophic zones. *Demonstrated in mouse,
   [PMID: 35660865](https://pubmed.ncbi.nlm.nih.gov/35660865/); inferred for human cartilage, since
   human growth plate tissue has not been studied.*
7. Disturbed growth plate function **results in** shortened endochondral ossification of the tubular
   bones, which **results in** the clinical phenotype along three branches:
   - **Skeletal branch** (shared with geleophysic dysplasia): severe short stature at -5.3 SDS,
     brachydactyly, metacarpal notching, delayed bone age.
   - **Peri-articular branch:** joint limitation, thickened skin, median nerve compression in the
     carpal tunnel.
   - **Cardiorespiratory branch:** valve thickening and tracheal stenosis, present in 68% of
     geleophysic dysplasia and 0% of acromicric dysplasia (p = 1.96e-05).
     <i class="fa-solid fa-circle-question"></i> What routes a patient down this branch is not
     explained by genotype ([PMID: 39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/)).
     *Unexplained.*

```dot
digraph mechanism {
  rankdir=TB;
  "FBN1 TB5 missense\nexons 41-43" -> "Disrupted 8-Cys\ndisulfide framework" [style=dashed, label="inferred"];
  "Disrupted 8-Cys\ndisulfide framework" -> "Loss of FBN1-ADAMTSL2\ninteraction";
  "Loss of FBN1-ADAMTSL2\ninteraction" -> "Sparse FBN1/LTBP-1\nscaffold at chondrocyte";
  "Sparse FBN1/LTBP-1\nscaffold at chondrocyte" -> "5a: TGF-beta release\nnuclear pSMAD2";
  "Sparse FBN1/LTBP-1\nscaffold at chondrocyte" -> "5b: MMP-1 / MMP-14\nup-regulation";
  "5a: TGF-beta release\nnuclear pSMAD2" -> "Abnormal growth-plate\nchondrocyte differentiation";
  "5b: MMP-1 / MMP-14\nup-regulation" -> "Abnormal growth-plate\nchondrocyte differentiation";
  "Abnormal growth-plate\nchondrocyte differentiation" -> "Shortened endochondral\nossification";
  "Shortened endochondral\nossification" -> "Skeletal branch\nshort stature, brachydactyly";
  "Shortened endochondral\nossification" -> "Peri-articular branch\njoint stiffness, carpal tunnel";
  "Shortened endochondral\nossification" -> "Cardiorespiratory branch\n0% in acromicric dysplasia" [style=dashed, label="unexplained"];
}
```

{{figure:plot_6.png|caption=The ordered causal chain from an FBN1 TB5 missense allele to the clinical phenotype, with the branch point at step 5 into a TGF-beta arm and an MMP arm, and the three terminal phenotype branches. Steps marked inferred are not directly demonstrated.}}

#### The central paradox and its resolution

FBN1 loss of function gives tall stature with arachnodactyly in Marfan syndrome; FBN1 TB5 missense
gives severe short stature. Le Goff et al. state it directly: *"Although enhanced TGFβ signaling
caused by FBN1 mutations can trigger either Marfan syndrome or GD and AD, our findings support the
fact that TB5 mutations in FBN1 are responsible for short stature phenotypes."* The resolution is
architectural. Haploinsufficiency removes fibrillin-1 and releases TGF-beta diffusely across elastic
tissues. A TB5 missense allele is secreted and incorporated into microfibrils, where it blocks the
ADAMTSL2 interaction that organises the pericellular scaffold of the chondrocyte. The lesion sits in
scaffold architecture at the growth plate, which is why the gene-level gnomAD constraint carries no
information about this disease.

#### Supporting detail

**Molecular pathways.** GO:0007179 (transforming growth factor beta receptor signaling pathway),
with GO:0030511 (positive regulation of transforming growth factor beta receptor signaling pathway)
as the direction of change and GO:0030512 (negative regulation of transforming growth factor beta
receptor signaling pathway) as the function lost. GO:0030198 (extracellular matrix organization),
GO:0048251 (elastic fiber assembly). No Wnt, MAPK, mTOR or PI3K-AKT involvement has been
demonstrated.

**Cellular processes.** GO:0002062 (chondrocyte differentiation), GO:0003417 (growth plate cartilage
development), GO:0001958 (endochondral ossification), GO:0030282 (bone mineralization), GO:0001501
(skeletal system development), GO:0003170 (heart valve development) for the branch acromicric
dysplasia spares. Apoptosis, autophagy and inflammation are not implicated.

**Protein dysfunction.** Fibrillin-1 (P35555) is a 2,871-residue secreted glycoprotein with 47
cbEGF-like domains and 9 TB domains. GO:0005201 (extracellular matrix structural constituent),
GO:0050431 (transforming growth factor beta binding), GO:0005509 (calcium ion binding), with
CHEBI:29108 (calcium(2+)) as the ligand of the cbEGF domains. The lesion is a gain of abnormal
function in a secreted protein, not misfolding with intracellular retention.

**Biochemical abnormality.** GO:0004222 (metalloendopeptidase activity), the MMP-1/MMP-14 arm. No
enzyme deficiency, receptor defect or ion channel defect is involved.

**Metabolic, immune and epigenetic changes.** None documented. Not applicable.

**Tissue damage.** A developmental failure of matrix assembly, with secondary mechanical compression
of the median nerve in the carpal tunnel.

**Molecular profiling.** <i class="fa-solid fa-triangle-exclamation"></i> No transcriptomic,
proteomic, metabolomic or lipidomic dataset exists for acromicric dysplasia tissue. No single-cell,
spatial transcriptomic or CRISPR screen has been published. All functional work is targeted assay
based: secretion assays, immunofluorescence of microfibrils, migration assays, SMAD2 localisation.

### 7. Anatomical structures affected

**Primary organs and systems.** Skeletal system, with the growth plate as the primary site:
UBERON:0002516 (epiphyseal plate), UBERON:0001438 (metaphysis), UBERON:0001437 (epiphysis). The
acral skeleton is the distinctive site: UBERON:0002374 (metacarpal bone), UBERON:0003221 (phalanx),
UBERON:0001435 (carpal bone), UBERON:0002398 (manus), UBERON:0002387 (pes). Also UBERON:0006767
(head of femur) and UBERON:0001130 (vertebral column).

**Secondary involvement.** UBERON:0002097 (skin of body), thickened. UBERON:0001148 (median nerve),
compressed at the wrist. In the allelic geleophysic form and not in acromicric dysplasia:
UBERON:0000946 (cardiac valve), UBERON:0002135 (mitral valve), UBERON:0002137 (aortic valve),
UBERON:0003126 (trachea), UBERON:0003604 (trachea cartilage), UBERON:0001737 (larynx),
UBERON:0002107 (liver). In Weill-Marchesani syndrome 2 and not in acromicric dysplasia:
UBERON:0000965 (lens of camera-type eye).

**Tissue type.** Connective tissue throughout: cartilage, dermis, elastic tissue.

**Cell populations.** CL:0000138 (chondrocyte) is the primary cell. CL:0000744 (columnar
chondrocyte) and CL:0000743 (hypertrophic chondrocyte) are the growth plate zones disturbed in the
knock-in mouse. CL:0000057 (fibroblast), CL:0002551 (fibroblast of dermis) and CL:0002620 (skin
fibroblast) are the cells used for all human functional work. CL:0000062 (osteoblast) and
CL:1000147 (cardiac valve cell) are secondary.

**Subcellular.** GO:0005576 (extracellular region) and GO:0001527 (microfibril) are where the
pathology sits, which is unusual: this is an extracellular disease. GO:0071953 (elastic fiber) is
the related structure. GO:0005783 (endoplasmic reticulum) is relevant to the ADAMTSL2 secretion
defect and not to FBN1 itself.

**Lateralization.** Bilateral and symmetric throughout, including carpal tunnel involvement
([PMID: 23027497](https://pubmed.ncbi.nlm.nih.gov/23027497/)).

### 8. Temporal development

**Onset.** Postnatal, infancy to early childhood, insidious. Birth length is often normal or near
normal, and the disease declares itself as progressive growth failure. Congenital presentation is
not typical for acromicric dysplasia, in contrast to severe geleophysic dysplasia type 1, which can
be recognised neonatally ([PMID: 42017525](https://pubmed.ncbi.nlm.nih.gov/42017525/)).

**Progression.** Chronic, lifelong, slowly progressive during growth and then static. No formal
disease stages exist. Joint limitation accumulates through childhood. Short stature is established by
mid-childhood and does not recover.

**Remission.** None spontaneous. rhGH produces a partial, transient height gain and no remission.

**Critical period.** The growth plate window, from infancy to epiphyseal fusion, is the only period
in which any intervention on stature could act. After fusion the skeletal phenotype is fixed. This
is a mechanistic inference from the pathophysiology, not a tested clinical claim.

### 9. Inheritance and population

**Prevalence.** Under 1 per 1,000,000, that is under 0.1 per 100,000, with roughly 60 cases reported
worldwide. Shen et al. 2023: *"Its incidence is < 1/1000000, and only approximately 60 cases are
reported worldwide."* Incidence is not separately established.

**Inheritance.** Autosomal dominant, HP:0000006 (Autosomal dominant inheritance). Both familial
transmission and de novo occurrence are documented. Quitter et al. 2022
([PMID: 35942587](https://pubmed.ncbi.nlm.nih.gov/35942587/)) report *"a novel mutation in the
fibrillin 1 gene (FBN1) in six family members causing a mild phenotype of acromicric dysplasia"*.
Zhang et al. 2026 report *"two novel de novo variants"* among 14 patients. HP:0003745 (Sporadic)
applies to de novo cases.

**Penetrance.** Complete for the skeletal phenotype. Every reported carrier in the published
pedigrees is affected, and heterozygous Fbn1(Y1698C) mice show reduced stature. No unaffected
obligate carrier has been described, though with roughly 60 cases the power to detect reduced
penetrance is low.

**Expressivity.** Variable, and this is the central clinical genetics feature. The same allele gives
acromicric dysplasia and geleophysic dysplasia 2 in one family, and PMID 35942587 describes a mild
familial phenotype. Severity varies in both skeletal degree and organ involvement.

**Anticipation.** Not applicable. Not a repeat expansion disorder; no anticipation reported.

**Germline mosaicism.** Not documented in acromicric dysplasia. General recurrence-risk counselling
for apparently de novo dominant disorders applies, with no disease-specific estimate.

**Founder effects.** None identified. Reported cases come from France, Turkey, China, Korea,
Germany and Argentina, with recurrent alleles such as p.Ala1728Thr and p.Arg1727Trp arising
independently at mutable positions.

**Consanguinity.** Not relevant to a dominant disorder. Consanguinity matters for the recessive
differential diagnoses, geleophysic dysplasia type 1 (ADAMTSL2) and Weill-Marchesani syndrome
type 1 (ADAMTS10).

**Carrier frequency.** Not applicable to a dominant disorder. The relevant population figure is the
near-absence of causal alleles from gnomAD v4.

**Population demographics.** No ethnic group is over-represented; the geographic spread of case
reports tracks where skeletal dysplasia genetics services exist.
<i class="fa-solid fa-triangle-exclamation"></i> **Sex ratio is not established**: cohorts are too
small, and nothing in the mechanism predicts a sex difference. Age distribution is dominated by
paediatric ascertainment because growth failure brings patients to attention, which leaves adult
natural history under-described.

### 10. Diagnostics

**Diagnostic route.** Disproportionate short stature with normal intelligence and a normal endocrine
workup, plus characteristic hand radiographs, then targeted FBN1 sequencing.

**Laboratory tests.** All normal, and that is the diagnostic point. Shen et al. 2023 report that
*"no abnormalities were found after a series of laboratory tests, echocardiography, pituitary
magnetic resonance imaging, and ophthalmological examination"*. There is no biochemical marker, no
circulating biomarker and no enzyme assay for acromicric dysplasia.

**Imaging.** Hand radiographs carry the signature: brachymetacarpal and brachyphalangeal features,
notches in the metacarpals, delayed carpal ossification
([PMID: 42262217](https://pubmed.ncbi.nlm.nih.gov/42262217/)). The notch corresponds to HP:0005900
(Fifth metacarpal with ulnar notch). Bone age is delayed. NCIT:C38101 (X-Ray Imaging),
NCIT:C128940 (Radiographic Examination).

**Electrophysiology.** Nerve conduction studies detect median nerve compression, HP:0000762
(Decreased nerve conduction velocity) at frequent. Buluc et al. 2012 recommend early
electrophysiology in this group because the hand anomalies and a child's difficulty reporting
symptoms delay diagnosis.

**Other investigations.** NCIT:C16525 (Echocardiography Test) at baseline, justified because
acromicric and geleophysic dysplasia can be confused and the same allele can give either.
NCIT:C38036 (Audiometric Test) for conductive hearing loss. NCIT:C75583 (Slit-lamp Examination) to
exclude the lens abnormalities of Weill-Marchesani syndrome.

**Genetic testing.** Targeted FBN1 sequencing covering exons 41-43 is the highest-yield first test
once the radiographic pattern is recognised. A skeletal dysplasia or acromelic dysplasia panel
including FBN1, ADAMTSL2, ADAMTS10, ADAMTS17 and LTBP3 fits an uncertain subtype
(NCIT:C198412 (Multi-gene Panel Sequencing)). NCIT:C101295 (Whole Exome Sequencing) finds the allele
and was the discovery method in PMID 21683322, but adds nothing over targeted testing when the
phenotype is clear. <i class="fa-solid fa-circle-xmark"></i> **Chromosomal microarray, karyotyping,
FISH, mitochondrial DNA testing and repeat expansion testing have no role**, since no such lesion
causes this disease.

**Biopsy and pathology.** Not used diagnostically. Dermal fibroblast culture is a research tool for
microfibril immunofluorescence and secretion assays.

**Omics diagnostics.** None validated. No RNA-seq, proteomic, metabolomic or methylation signature
exists.

**Differential diagnosis.**

| Condition | Gene, inheritance | Distinguishing feature |
|---|---|---|
| MONDO:0013612 (geleophysic dysplasia 2) | FBN1, AD | Heart valve disease 68%, tracheal stenosis, early death; all absent in acromicric dysplasia |
| MONDO:0009269 (geleophysic dysplasia 1) | ADAMTSL2, AR | Recessive, facial dysmorphism and tiptoe walking nearly constant |
| MONDO:0054722 (geleophysic dysplasia 3) | LTBP3 | Third allelic locus of the geleophysic phenotype |
| MONDO:0012013 (Weill-Marchesani syndrome 2, dominant) | FBN1, AD | Microspherophakia, ectopia lentis, glaucoma |
| MONDO:0010194 (Weill-Marchesani syndrome 1) | ADAMTS10, AR | Recessive, ocular involvement |
| MONDO:0013176 (Weill-Marchesani 4 syndrome, recessive) | ADAMTS17 | Intellectual disability reported |
| MONDO:0007078 (pseudohypoparathyroidism type 1A) | GNAS | Heterotopic ossification, abnormal calcium and PTH, often cognitive involvement |
| MONDO:0007037 (achondroplasia) | FGFR3 | Rhizomelic rather than acromelic shortening, macrocephaly |
| MONDO:0007688 (Myhre syndrome) | SMAD4 | Intellectual disability, deafness, distinct facial appearance |
| MONDO:0007947 (Marfan syndrome) | FBN1 | The opposite stature phenotype from the same gene |

**Screening.** No newborn screening and no population carrier screening exists or is indicated.
Cascade testing of at-risk relatives is appropriate once the familial variant is known, and it
matters because mild familial cases go unrecognised.

### 11. Outcome and prognosis

**Life expectancy and mortality.** Near normal. Early death occurred in 1 of 16 acromicric patients
(6.3%) versus 8 of 22 geleophysic patients (36.4%), Fisher exact p = 0.0525, Haldane-corrected
OR = 6.06 (95% CI 0.93-39.61). The single acromicric death keeps the estimate from being exactly
zero.

**The defining prognostic statement.** Heart valve disease 15/22 versus 0/16 (p = 1.96e-05); upper
airway obstruction 6/22 versus 0/16 (p = 0.0299). Replicated independently by Zhang et al. 2026,
which found cardiopulmonary disease in 50.0% of a 14-patient cohort *"exclusively on GD2"*.

**Morbidity and disability.** The burden is disproportionate short stature, mild progressive joint
limitation, reduced hand function and carpal tunnel compression. Intelligence and education are
unaffected. <i class="fa-solid fa-triangle-exclamation"></i> No ICF-coded disability data and no
validated QoL measurement exist for this disease.

**Complications.** Carpal tunnel syndrome, which can present in childhood. Conductive hearing loss
and recurrent otitis media. Hepatomegaly is reported in cohorts. Progressive joint limitation.

**Prognostic factors.** The diagnosis itself (acromicric versus geleophysic) is the dominant
prognostic variable. Within FBN1, Marzin et al. report that *"A greater proportion of patients with
either a FBN1 cysteine variant or ADAMTSL2 variants had a poor outcome"*, which aligns with the
ClinVar observation that 16 of 24 pathogenic missense in the window alter a cysteine. A
cysteine-substituting TB5 allele is a candidate adverse prognostic marker that has not been
validated prospectively.

**Prognostic biomarkers.** None. No molecular marker predicts the disease course.

### 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> **No disease-modifying therapy exists.** The
ClinicalTrials.gov v2 API, queried 2026-12-28, returns 0 registered studies for "acromicric
dysplasia", 0 for "geleophysic dysplasia" and 0 for "acromelic dysplasia". There is no
interventional trial evidence of any kind for this disease group.

**Growth hormone.** NCIT:C837 (Somatropin). Used off-label because short stature is the presenting
complaint and the growth hormone axis tests normal.

| Report | Allele | Response | Duration |
|---|---|---|---|
| [PMID: 36998968](https://pubmed.ncbi.nlm.nih.gov/36998968/) | p.Ala1728Val | -3.64 to -2.88 SDS in year 1, weakening from year 2 | >5 y |
| [PMID: 39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/) | p.Arg1727Trp | +0.72 SDS | 0.5 y |
| [PMID: 42558297](https://pubmed.ncbi.nlm.nih.gov/42558297/) | TB5 cohort, n = 14 | Partial | Cohort |

The attenuation fits the mechanism: raising IGF-1 drive cannot correct a defective microfibril
scaffold at the growth plate beyond a transient effect. A knowledge base should record rhGH as
symptomatic with uncertain long-term benefit.

**Other pharmacotherapy.** None established. Losartan, NCIT:C66869 (Losartan), is used in Marfan
syndrome to reduce TGF-beta signalling and aortic growth; given the documented TGF-beta elevation in
acromicric dysplasia fibroblasts it is a mechanistically coherent candidate, but
<i class="fa-solid fa-triangle-exclamation"></i> **no trial or case series has tested it in this
disease** and no claim of benefit can be made.

**Pharmacogenomics.** No PharmGKB or CPIC entry applies. Not applicable.

**Advanced therapeutics.** No gene therapy, cell therapy, RNA therapy, targeted therapy or
immunotherapy exists or is in development. An allele-selective approach is mechanistically
attractive for a dominant-negative missense allele, but nothing has been attempted.

**Experimental lead.** <i class="fa-solid fa-lightbulb"></i> MMP inhibition is the only
mechanism-directed candidate. Morales et al. 2025: *"A pan MMP inhibitor, GM6001, inhibited the
migration of GD fibroblasts. Overall, our results suggest that MMP-1/-14 up-regulation play a role
in the development of GD and may be utilized as a treatment target."* This is an in vitro migration
result in dermal fibroblasts, with no animal efficacy study and no NCT identifier.

**Surgical.** Carpal tunnel release for median nerve compression. Buluc et al. 2012: *"This article
describes a 9-year old boy with bilateral carpal tunnel syndrome and acromicric dysplasia treated
operatively. No recurrences occurred during 1 year of postoperative follow-up."* No NCIT term
resolved for carpal tunnel release, so the intervention is left unmapped. NCIT:C99546 (Cardiac Valve
Procedure) and NCIT:C15341 (Tracheotomy) apply to geleophysic dysplasia and are not part of routine
acromicric management.

**Supportive and rehabilitative.** NCIT:C15302 (Physical Therapy) and NCIT:C121351 (Occupational
Therapy) for joint mobility and hand function. Audiology follow-up and otitis media management.

**Treatment algorithm.** Confirm the molecular diagnosis; distinguish acromicric from geleophysic
dysplasia because the surveillance burden differs; baseline echocardiography, audiometry and
ophthalmology; consider a time-limited rhGH trial with explicit review of growth velocity, because
the response attenuates; nerve conduction studies for hand symptoms with surgical release when
indicated; physiotherapy and occupational therapy throughout; genetic counselling. Marzin et al.
conclude *"A careful multidisciplinary follow-up is needed."*

**Adverse events.** No disease-specific safety data. The general rhGH caution applies, and carpal
tunnel syndrome is listed among growth-hormone-associated causes in PMID 23027497, which is relevant
since this disease already predisposes to it.

### 13. Prevention

**Primary prevention.** Not possible. The disease arises from a germline variant with no
environmental contribution, so there is no exposure to modify, no vaccine and no behavioural
intervention. Reproductive options after a diagnosis in a family are prenatal diagnosis and
preimplantation genetic testing for the known familial variant; no NCIT term resolved for
preimplantation genetic diagnosis, so it is left unmapped.

**Secondary prevention.** Earlier diagnosis is the achievable goal. The practical lever is
recognising the hand radiographic pattern in a child referred for short stature, which prevents a
prolonged and unrewarding endocrine workup. No population screening programme is warranted at a
prevalence under 1 per 1,000,000.

**Tertiary prevention.** Surveillance to prevent complications: nerve conduction studies and timely
carpal tunnel release before fixed nerve damage, audiology, physiotherapy to preserve joint range,
and baseline echocardiography to confirm the absence of the geleophysic phenotype.

**Genetic counselling.** NCIT:C15240 (Genetic Counseling). 50% recurrence risk for an affected
parent. Cascade testing of relatives matters because mild familial cases are missed. Counselling
must convey the variable expressivity honestly: PMID 39077065 shows one allele giving the benign
acromicric phenotype in two family members and the life-limiting geleophysic phenotype in a third,
so a familial variant does not guarantee a familial outcome.

**Public health and prophylaxis.** Not applicable.

### 14. Other species and natural disease

**Orthologues** (verified in NCBI Gene on 2026-12-28):

| Species | NCBITaxon | Gene symbol | NCBI GeneID |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | FBN1 | 2200 |
| Mus musculus | NCBITaxon:10090 | Fbn1 | 14118 |
| Rattus norvegicus | NCBITaxon:10116 | Fbn1 | 83727 |
| Canis lupus familiaris | NCBITaxon:9615 | FBN1 | 478293 |
| Bos taurus | NCBITaxon:9913 | FBN1 | 281154 |
| Gallus gallus | NCBITaxon:9031 | FBN1 | 373992 |
| Danio rerio | NCBITaxon:7955 | fbn1 | 100330961 |

**Naturally occurring disease.** <i class="fa-solid fa-circle-xmark"></i> No naturally occurring
FBN1 acromicric dysplasia is described in any non-human species. The one acromelic dysplasia term in
MONDO for an animal is MONDO:1012700 (geleophysic dysplasia, ADMATSL2-related, dog), which is
ADAMTSL2-related and is therefore the canine counterpart of the recessive human geleophysic
dysplasia type 1. Naturally occurring FBN1 disease in animals takes the Marfan-like form.

**Breed.** No VBO identifier is given here, because VBO is outside the permitted ontology list for
this report and no breed-specific acromicric dysplasia exists.

**Veterinary relevance.** Minimal. Acromicric dysplasia is not a recognised veterinary problem.

**Comparative biology.** The TB5 residue numbering differs by two between human and mouse: human
p.Tyr1696Cys corresponds to mouse Y1698C, and a knowledge base should link these as the same allele.
The mechanism is conserved: deleting the mouse partner gene Adamtsl2 reproduces the skeletal
phenotype and the microfibril assembly failure, showing the FBN1-ADAMTSL2 pair acts on one scaffold
in both species.

**Transmission.** Not applicable. There is no zoonotic or cross-species transmission for a monogenic
germline disorder.

### 15. Model organisms

**Fbn1(Y1698C) knock-in mouse, the only model of a TB5 patient allele.** Delhon et al. 2022: *"Herein,
we generated a knock-in mouse model, Fbn1Y1698C by introducing the p.Tyr1696Cys mutation from a
patient with GD into the TB5 domain of murine Fbn1 to elucidate the specific role of this domain in
endochondral ossification."* Phenotype recapitulation: *"We found that both Fbn1Y1698C/+ and
Fbn1Y1698C/Y1698C mice exhibited a reduced stature reminiscent of the human GD phenotype."* The
heterozygous phenotype matters most, since it matches the human dominant inheritance and excludes
haploinsufficiency. The cellular lesion is defined: *"mutant chondrocytes failed to establish a dense
microfibrillar network composed of FBN1."*

<i class="fa-solid fa-triangle-exclamation"></i> **Model limitations.** It carries a geleophysic
dysplasia allele, so it models the shared skeletal branch and cannot address why acromicric dysplasia
spares the heart and airway. Mouse stature is not a close proxy for human disproportionate short
stature. No carpal tunnel, skin or joint phenotype has been characterised in this line.

**Adamtsl2 knockout mouse, complementary and reciprocal.** Delhon et al. 2019 generated total and
chondrocyte-specific knockouts: *"Further investigations revealed that Adamtsl2 KO chondrocytes
failed to establish a microfibrillar network composed by fibrillin1 and latent TGF-β binding protein
1 fibrils."* Chondrocyte-specific deletion alone produced dwarfism, which localises the growth defect
to the chondrocyte and not to systemic matrix failure.

**ADAMTSL2 D167N knock-in mouse.** A severe geleophysic dysplasia type 1 model
([PMID: 41864337](https://pubmed.ncbi.nlm.nih.gov/41864337/)) with reduced postnatal survival, short
stature, shortened growth plate, dysplastic aortic valves and bronchial obstruction. It models the
cardiorespiratory branch that acromicric dysplasia spares.

**In vitro systems.** Primary human dermal fibroblasts from patients with FBN1 and ADAMTSL2 variants
are the workhorse (PMID 21683322, PMID 18677313, PMID 40481143), used for microfibril
immunofluorescence, secretion assays, TGF-beta and phospho-SMAD2 readouts and migration assays.
<i class="fa-solid fa-triangle-exclamation"></i> **No iPSC line, chondrocyte organoid or human growth
plate model has been reported.** This is the largest gap in the experimental toolkit, since all human
mechanistic data come from a cell type (CL:0002551 (fibroblast of dermis)) that is not the diseased
cell type (CL:0000138 (chondrocyte)).

**Other organisms.** No zebrafish, Drosophila or C. elegans model of TB5 disease exists, despite a
conserved zebrafish fbn1. No rat model.

**Resources.** Mouse Fbn1 is MGI:95489. The Alliance of Genome Resources query on 2026-12-28 returns
300 Fbn1 allele and variant records, of which 29 are classical alleles, 10 carry disease annotations
and 14 carry phenotype annotations. Most model Marfan syndrome.

---

## Mechanistic model

The disease is one lesion with one branch point that nobody can yet explain.

The lesion is architectural. A TB5 missense allele is transcribed, translated, secreted and
incorporated into microfibrils like a normal fibrillin-1 molecule. What it cannot do is bind
ADAMTSL2 and organise the pericellular scaffold around a growth-plate chondrocyte. Everything
downstream follows from that single failure: no scaffold means no latent TGF-beta sequestration and
no ordered matrix for the chondrocyte to build against, so TGF-beta/SMAD2 signalling rises while
MMP-1 and MMP-14 degrade what matrix there is. The chondrocyte cannot progress normally through the
columnar and hypertrophic zones, endochondral ossification shortens, and the tubular bones end up
short.

That model explains the paradox of the gene. Marfan syndrome removes fibrillin-1 and releases
TGF-beta diffusely across elastic tissues, giving tall stature and aortic disease. Acromicric
dysplasia keeps fibrillin-1 and breaks one interaction surface at the growth plate, giving the
mirror phenotype. It also explains why the gnomAD result had to be negative: if the TB5 window were
globally fragile it would be missense-depleted in the population, and it is not (obs/exp 0.86,
p = 0.104). Pathogenicity is a property of specific residues, chiefly the eight framework cysteines.

| Feature | Marfan syndrome | Acromicric dysplasia |
|---|---|---|
| FBN1 variant type | Any, including truncating | In-frame missense only |
| Position | Distributed across 2,871 aa | Confined to 1689-1770 |
| Mechanism | Haploinsufficiency | Dominant-negative / neomorphic |
| Stature | Tall | Severe short, -5.28 SDS |
| Digits | Arachnodactyly | Brachydactyly |
| Joints | Hypermobile | Stiff |
| gnomAD constraint informative | Yes (pLI 1.0, LOEUF 0.108) | No |

The branch point sits at step 7. Two patients can carry p.Arg1727Trp and one gets a survivable
skeletal disease while the other gets progressive valve disease and airway stenosis. Everything
upstream of that branch is shared, demonstrated and consistent across human cells, mouse knock-ins
and the reciprocal ADAMTSL2 models. Everything about the branch itself is unknown.

---

## Evidence base

| PMID | Evidence type | What it supports | Weight |
|---|---|---|---|
| [21683322](https://pubmed.ncbi.nlm.nih.gov/21683322/) | Human genetics + in vitro | TB5 restriction; FBN1-ADAMTSL2 interaction; microfibril disorganisation; enhanced TGF-beta | Landmark, defines the disease gene region |
| [33082559](https://pubmed.ncbi.nlm.nih.gov/33082559/) | Human clinical, n = 38 | The acromicric/geleophysic prognostic split; cysteine variants worse | Largest natural history study |
| [35660865](https://pubmed.ncbi.nlm.nih.gov/35660865/) | Model organism | Heterozygous TB5 knock-in reproduces short stature; growth plate chondrocyte lesion | Only TB5 patient-allele mouse |
| [30303737](https://pubmed.ncbi.nlm.nih.gov/30303737/) | Model organism | Adamtsl2 KO chondrocytes fail to assemble FBN1/LTBP-1 fibrils | Reciprocal confirmation of step 4 |
| [40481143](https://pubmed.ncbi.nlm.nih.gov/40481143/) | In vitro + model organism | MMP-1/MMP-14 arm; GM6001 blocks migration | Only therapeutic lead |
| [18677313](https://pubmed.ncbi.nlm.nih.gov/18677313/) | In vitro | Increased total and active TGF-beta, nuclear pSMAD2 | Quantifies the signalling arm |
| [42558297](https://pubmed.ncbi.nlm.nih.gov/42558297/) | Human clinical, n = 14 | Height -5.28 ± 1.13 SDS; cardiopulmonary disease exclusively GD2; partial rhGH response | Independent replication |
| [39077065](https://pubmed.ncbi.nlm.nih.gov/39077065/) | Human clinical | One allele, two diagnoses in one family; rhGH +0.72 SDS in 0.5 y | Refutes genotype determinism |
| [36998968](https://pubmed.ncbi.nlm.nih.gov/36998968/) | Human clinical | rhGH attenuation over 5 y; normal endocrine workup; prevalence <1/1,000,000 | Longest rhGH follow-up |
| [21415077](https://pubmed.ncbi.nlm.nih.gov/21415077/) | Human clinical, n = 33 | Radiographic features cannot assign the gene | Sets the ceiling on imaging |
| [42262217](https://pubmed.ncbi.nlm.nih.gov/42262217/) | Human clinical | Hand radiographic signs: metacarpal notches, delayed carpal ossification | Diagnostic criteria |
| [42151490](https://pubmed.ncbi.nlm.nih.gov/42151490/) | Human clinical, 8.1 y median | Acromicric shows mild joint limitation; radiographic features change with age | Longitudinal caution |
| [38458756](https://pubmed.ncbi.nlm.nih.gov/38458756/) | Human genetics | 28 known pathogenic variants all in exons 41-42 | National diagnostic cohort |
| [38448013](https://pubmed.ncbi.nlm.nih.gov/38448013/) | Human genetics, n = 6 | 4 variants in exons 42-43, two de novo, ACMG ratings | Chinese cohort |
| [35942587](https://pubmed.ncbi.nlm.nih.gov/35942587/) | Human genetics | Transmission to six family members; mild phenotype | Three-generation pedigree |
| [23027497](https://pubmed.ncbi.nlm.nih.gov/23027497/) | Human clinical | Bilateral carpal tunnel release at age 9, no recurrence at 1 y | Only surgical report |
| [41864337](https://pubmed.ncbi.nlm.nih.gov/41864337/) | Model organism | ADAMTSL2 D167N mouse: short stature, dysplastic valves, bronchial obstruction | Models the spared branch |
| [42017525](https://pubmed.ncbi.nlm.nih.gov/42017525/) | Human clinical | Neonatal recognisability of geleophysic dysplasia type 1 | Contrasts the onset timing |

**Computational evidence generated in this investigation.** ClinVar via NCBI E-utilities (2,649 P/LP
FBN1 records, 869 positioned missense); gnomAD v4 GraphQL (12,107 FBN1 variants, 2,783 positioned
missense); HPO annotation API (43 annotation rows, 29 HP terms); ClinicalTrials.gov API v2 (0
studies); HGNC REST; NCBI Gene (6 orthologues); Alliance of Genome Resources (300 Fbn1 allele
records); EBI OLS4 (all ontology terms). All accessed 2026-12-28.

**Where papers challenge rather than support.** Allali et al. 2011 challenges any attempt to build a
radiographic genotype rule: in 33 patients, ADAMTSL2-positive and ADAMTSL2-negative cases were
radiographically indistinguishable. Güneş et al. 2026 challenges single-timepoint diagnosis, since
acromelia and broad phalanges resolved on follow-up in two patients. Tian et al. 2024 challenges
genotype-based prognosis, since one allele gave both diagnoses in one family. Orphanet frequency
bands for delayed skeletal maturation and joint stiffness are challenged by two recent cohorts in
which both features were near-universal.

---

## Supported and refuted hypotheses

### Supported

<i class="fa-solid fa-circle-check"></i> **Pathogenic acromelic alleles concentrate in FBN1 TB5.**
Confirmed by a database-wide test independent of the reports that first described it: OR = 16.0,
p = 1.21e-06; binomial versus uniform p = 1.01e-05.

<i class="fa-solid fa-circle-check"></i> **The mechanism is dominant-negative or neomorphic, not
haploinsufficiency.** No truncating allele causes the disease, FBN1 null gives Marfan syndrome, and
heterozygous Fbn1(Y1698C) mice are affected.

<i class="fa-solid fa-circle-check"></i> **Cysteine substitution is the dominant structural lesion.**
16 of 24 pathogenic missense in the window alter a cysteine, and cysteine variants carry a worse
clinical outcome (PMID 33082559).

<i class="fa-solid fa-circle-check"></i> **Acromicric and geleophysic dysplasia are distinguished by
organ involvement.** Heart valve disease 0/16 versus 15/22, p = 1.96e-05, replicated independently.

### Refuted

<i class="fa-solid fa-circle-xmark"></i> **That the TB5 hotspot reflects unusual evolutionary
constraint on the domain.** gnomAD v4 shows no missense depletion there (68 observed, 79.5 expected,
obs/exp 0.86, p = 0.104). Rejected. The hotspot is residue-specific.

<i class="fa-solid fa-circle-xmark"></i> **That gene-level FBN1 constraint metrics inform acromicric
dysplasia risk.** pLI 1.0 and LOEUF 0.108 describe intolerance to loss of function, which is the
Marfan mechanism. Rejected as uninformative for this disease.

<i class="fa-solid fa-circle-xmark"></i> **That ClinVar condition annotations can be used directly to
curate this disease.** 534 records mention acromicric dysplasia, only 3 carry an acromelic-specific
trait list. Rejected.

<i class="fa-solid fa-circle-xmark"></i> **That radiographic features can assign the causal gene.**
No radiographic difference between ADAMTSL2-positive and ADAMTSL2-negative geleophysic dysplasia
across 33 patients (PMID 21415077). Rejected.

### Open

<i class="fa-solid fa-circle-question"></i> **What routes a patient to the cardiorespiratory
branch.** Genotype does not explain it. No modifier identified. This is the largest open question.

<i class="fa-solid fa-circle-question"></i> **The relative weight of the TGF-beta arm versus the MMP
arm in cartilage.** Both are documented, both in dermal fibroblasts, neither quantified in
chondrocytes.

<i class="fa-solid fa-circle-question"></i> **Whether a cysteine-substituting TB5 allele is a usable
prognostic marker.** The association is reported retrospectively in one 38-patient cohort and has
never been validated prospectively.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The epidemiology rests on roughly 60 reported cases
worldwide, so prevalence, sex ratio, penetrance and de novo rate are all weakly estimated. The
mortality comparison has a 95% confidence interval spanning 0.93 to 39.61.

The prognostic section reuses published counts from a single tertiary centre (PMID 33082559) rather
than patient-level data, so the recomputed p-values inherit whatever ascertainment bias that cohort
carries. A referral centre for acromelic dysplasia sees the severe end of both diseases.

The ClinVar analysis depends on free-text condition fields of variable quality, which is why the
enrichment was computed on the broad "acromelic mentioned anywhere" grouping (n = 38) rather than on
the three phenotype-specific records. The gnomAD positional test assumes uniform missense
opportunity across the protein and does not model trinucleotide context, which would shift the
expected count somewhat but not by enough to change a p of 0.104 into significance.

All human mechanistic data come from dermal fibroblasts, not chondrocytes. The two cell types differ
in matrix composition, mechanical environment and TGF-beta handling, so the MMP arm in particular may
carry different weight in cartilage.

Declared absent rather than invented: sex ratio, de novo mutation rate, germline mosaicism rate,
founder effects, carrier frequency, geographic distribution of specific variants, quality-of-life
instrument data (EQ-5D, SF-36, PROMIS), epigenetic and methylation data, chromosomal abnormalities,
transcriptomic, proteomic, metabolomic and lipidomic profiles, single-cell and spatial data, CRISPR
screens, naturally occurring FBN1 acromelic disease in other species, and VBO breed terms.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Build a human chondrocyte model.** Derive iPSC lines from a
patient carrying a TB5 allele, differentiate to chondrocytes or cartilage organoids, and repeat the
microfibril immunofluorescence, SMAD2 localisation and MMP expression assays in the diseased cell
type. This closes the single largest gap in the evidence, which is that every human mechanistic
measurement comes from skin.

<i class="fa-solid fa-pills"></i> **Test MMP inhibition in vivo.** Dose Fbn1(Y1698C) mice with
GM6001 or a selective MMP-1/MMP-14 inhibitor from weaning and measure long bone length, growth plate
zone heights and bone age. This moves the only mechanism-directed lead from an in vitro migration
assay to a skeletal efficacy endpoint.

<i class="fa-solid fa-dna"></i> **Build a mouse from an acromicric-specific allele.** Every existing
mouse carries a geleophysic allele or an Adamtsl2 lesion. A knock-in of p.Ala1728Thr or p.Gly1762Ser,
alleles seen in acromicric dysplasia with valve-free outcomes, would be the first model capable of
addressing why the cardiorespiratory branch is spared.

<i class="fa-solid fa-magnifying-glass"></i> **Sequence the discordant families.** The p.Arg1727Trp
family in PMID 39077065 is the natural experiment. Trio or quad whole-genome sequencing across the
handful of reported discordant pedigrees, looking at ADAMTSL2, LTBP1, LTBP3 and TGF-beta pathway
variation, is the most direct route to the modifier.

<i class="fa-solid fa-database"></i> **Establish an international registry.** Sex ratio, de novo
rate, adult natural history and a prospectively validated cysteine-allele prognostic rule all need
patient numbers that no single centre can reach. At roughly 60 reported cases, a registry is the
only realistic instrument.

<i class="fa-solid fa-book-open"></i> **Re-curate ClinVar for this disease.** Submit a phenotype-
specific reassertion for the TB5 alleles and flag the 531 records whose acromicric annotation comes
from a pasted gene-level trait list. This is a concrete, low-cost correction that would stop
downstream knowledge bases inheriting the error documented here.


## Artifacts

- [OpenScientist final report](Acromicric_Dysplasia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Acromicric_Dysplasia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist fbn1 clinvar plp](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_fbn1_clinvar_plp.csv)
- [OpenScientist plot 1](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Acromicric_Dysplasia-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 19 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 128 |
| Resolved | 116 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 100 |
| Terms named correctly | 100 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:102370` (4 mentions)
- `ORPHA:969` (4 mentions), reported as "Orphanet"
- `DOID:0111243` (1 mention), reported as "DOID"
- `MGI:95489` (1 mention)

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0007055` (3 mentions)
- `HP:0000534` (1 mention)
- `HP:0001609` (1 mention)
- `HP:0009803` (1 mention)
- `GO:0030198` (1 mention)
- `GO:0005201` (1 mention)
- `UBERON:0002374` (1 mention)

### Terms whose obsolescence could not be checked

28 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0005900` (3 mentions)
- `HP:0001156` (1 mention)
- `HP:0004279` (1 mention)
- `HP:0000311` (1 mention)
- `HP:0000463` (1 mention)
- `HP:0000414` (1 mention)
- `HP:0000762` (3 mentions)
- `HP:0001387` (1 mention)
- `HP:0004322` (1 mention)
- `HP:0001376` (1 mention)
- `HP:0012185` (1 mention)
- `HP:0000405` (1 mention)
- `HP:0001718` (1 mention)
- `HP:0001650` (1 mention)
- `GO:0030512` (1 mention)
- `GO:0005509` (1 mention)
- `GO:0004222` (1 mention)
- `UBERON:0001438` (1 mention)
- `UBERON:0001435` (1 mention)
- `UBERON:0002387` (1 mention)
- `UBERON:0006767` (1 mention)
- `UBERON:0000946` (1 mention)
- `UBERON:0002137` (1 mention)
- `UBERON:0003126` (1 mention)
- `UBERON:0000965` (1 mention)
- `CL:0002551` (2 mentions)
- `CL:0000062` (1 mention)
- `NCIT:C101295` (1 mention)

116 of 128 terms resolved to a current term; the rest could not be looked up either way.