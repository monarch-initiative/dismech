---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T20:01:03.086822'
end_time: '2026-12-05T20:54:18.911174'
duration_seconds: 3195.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Megalencephalic Leukoencephalopathy With Subcortical Cysts 4
  mondo_id: MONDO:0957534
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:620448
  synonyms: MLC4; AQP4-related megalencephalic leukoencephalopathy with subcortical
    cysts; AQP4-related improving MLC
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
provider_job_id: d5df3040-97db-4cb8-8dd4-6ba624384620
provider_job_url: https://www.openscientist.io/job/d5df3040-97db-4cb8-8dd4-6ba624384620
run_metadata:
  job_id: d5df3040-97db-4cb8-8dd4-6ba624384620
citation_count: 32
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 42
  on_topic: 13
  off_topic: 1
  off_topic_references:
  - PMID:43131864
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 57
  not_found: 0
  obsolete: 1
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 17
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0957534
    reported_labels:
    - MONDO
    ontology_label: megalencephalic leukoencephalopathy with subcortical cysts 4,
      remitting
  - term_id: UBERON:0002702
    reported_labels:
    - Temporal lobe white matter
    ontology_label: middle frontal gyrus
  - term_id: UBERON:0005721
    reported_labels:
    - Glia limitans
    ontology_label: pronephric mesoderm
  labels_variant: 8
  obsolete_terms:
  - term_id: GO:0071804
    ontology_label: GO_0071804
    replaced_by: GO:0006813
  unresolvable_prefixes:
  - OMIM
  - NC_000018.10
  - MGI
  - UMLS
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Megalencephalic Leukoencephalopathy With Subcortical Cysts 4
- **MONDO ID:** MONDO:0957534 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:620448
- **Synonyms:** MLC4; AQP4-related megalencephalic leukoencephalopathy with subcortical cysts; AQP4-related improving MLC
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Megalencephalic Leukoencephalopathy With Subcortical Cysts 4** covering all of the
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

# Megalencephalic leukoencephalopathy with subcortical cysts 4 (MLC4, MONDO:0957534, OMIM:620448)

## Summary

**The causal gene is AQP4** (aquaporin-4, HGNC:637, NCBI Gene 361, Ensembl ENSG00000171885, UniProt P55087, 18q11.2, gene OMIM 600308). The knowledge base record lists the causal gene as "not recorded", and this report fills that field. MLC4 is defined by a single pathogenic allele, NM_001650.7(AQP4):c.643G>A p.(Ala215Thr) (rs148498248, ClinVar VCV002573132, OMIM allelic variant 600308.0001), reported homozygous in two siblings ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). The disease name is a serial number that does not name the gene, and the three sibling entities use different genes: MLC1 (*MLC1*, 22q13.33), MLC2A and MLC2B (*GLIALCAM*/*HEPACAM*), MLC3 (*GPRC5B*). A second trap sits on the gene side: AQP4 is far better known as the autoantibody target in neuromyelitis optica spectrum disorder, an acquired adult autoimmune astrocytopathy that shares the protein with MLC4 and nothing else.

Ala215 is the third residue of the NPA2 motif (Asn213-Pro214-Ala215), one of the two Asn-Pro-Ala signatures that define the aquaporin fold. The two NPA motifs sit at the tips of half-helices HB and HE where they meet at the pore axis and create the constriction that orients the single-file water wire and breaks proton hopping. Substituting a beta-branched, hydroxyl-bearing threonine at this position is incompatible with the fold, and the reported consequence is loss of plasma membrane localisation. The residue and its 11-mer context ASMNPARSFGP are byte-identical across all 8 reviewed AQP4 orthologues from *Botrytis cinerea* to human. Loss of AQP4 from the astrocyte perivascular endfoot disables the water arm of a multi-protein volume-regulation module (MLC1, GlialCAM, TRPV4, ATP1B1, GPRC5B, Kir4.1) and produces chronic white matter oedema with anterior temporal subcortical cysts and infantile macrocephaly. The course is remitting: the imaging abnormality normalises and patients do not clinically regress.

The entire human evidence base is two siblings. Against 247 genetically solved MLC patients, *AQP4* accounts for 2 (0.8%, Clopper-Pearson 95% CI 0.10 to 2.89%) and 1 of 183 unique MLC variants (0.55%). Expected homozygote prevalence under Hardy-Weinberg from gnomAD v4 (AF 1.57e-05, 0 homozygotes in 730,891 individuals) is 1 in 4.0 billion, so cases require identity by descent. There is no disease-modifying treatment, no interventional trial for any form of MLC, no ICD or Orphanet code for MLC4, and no animal model that reproduces the disease: *Aqp4*-null mice are protected from brain oedema and ischaemic injury, the opposite direction to the human phenotype. Two curation errors sit in the HPO annotation of OMIM:620448: the inheritance term is HP:0000006 (autosomal dominant) where every primary source says recessive, and the phenotype set includes status epilepticus, rigidity and dysphagia, which describe advanced classic MLC1-type disease and contradict the remitting course named in the record's own label.

---

## Key findings

### <i class="fa-dna"></i> F001: MLC4 is an AQP4 disease defined by one allele

ClinVar esearch over `AQP4[gene]` returned 97 records. Exactly one single-nucleotide variant is classified Pathogenic for the trait "Megalencephalic leukoencephalopathy with subcortical cysts 4, remitting": VCV002573132, NM_001650.7:c.643G>A p.(Ala215Thr), canonical SPDI NC_000018.10:26860821:C:T, GRCh38 chr18:26,860,822, last evaluated 2023-07-19. The ClinVar trait record cross-references MONDO:0957534, OMIM:620448 and MedGen C5830628, matching the target identifiers exactly. The remaining 35 Pathogenic *AQP4* ClinVar entries are whole-chromosome-18 copy number events (33 gains, 6 losses) that merely span the gene and are not MLC4. Of the 97 records, 42 are VUS, 11 benign or likely benign, and 2 likely pathogenic.

The founding paper states the discovery directly: *"We identified a novel homozygous variant in AQP4, encoding the water channel aquaporin-4, in two siblings, and two de novo heterozygous variants in GPRC5B, encoding the orphan G protein-coupled receptor GPRC5B, in three unrelated patients"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)).

A practical hazard for variant matching: the M1 and M23 isoform numbering differs by 22 residues, so the same variant appears in the literature as both p.Ala215Thr (M1, the RefSeq NM_001650.7 frame) and p.Ala193Thr (M23).

### <i class="fa-microscope"></i> F002: Ala215 is the third residue of the NPA2 water selectivity motif

UniProt P55087 feature mapping places residue 215 inside the annotated motif "NPA 2" spanning residues 213-215, within the discontinuously helical intramembrane segment 209-222 (half-helix HE), flanked by transmembrane helix 5 (185-205) and transmembrane helix 6 (232-252). Direct sequence check confirms `seq[213:216] == "NPA"` and `seq[214] == "A"`. The only other NPA motif is at residues 97-99 inside intramembrane segment 94-101 (half-helix HB).

Half-helices HB and HE meet at the pore centre. Their N-terminal helix dipoles reorient the single-file water wire and break the Grotthuss proton-hopping chain, which is how aquaporins conduct water at near-diffusion rates while excluding protons. The small alanine side chains at the third NPA position form part of that constriction. The reported functional consequence matches the structural prediction: *"The AQP4 variant disrupts membrane localization and thereby channel function"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). The mechanism is loss of function by failure to reach the astrocyte endfoot plasma membrane, with endoplasmic reticulum retention (GO:0005783) the inferred proximate defect.

{{figure:plot_2.png|caption=AQP4 topology showing the position of the MLC4 variant at the NPA2 motif (Asn213-Pro214-Ala215) in half-helix HE, beside gnomAD v4 constraint showing observed versus expected loss-of-function and missense counts. AQP4 tolerates heterozygous loss of function (pLI 0.00014, LOEUF 0.96) and has flat missense constraint (Z = -0.08), so the pathogenicity case for p.Ala215Thr comes from its position at the pore signature, not from gene-level intolerance.}}

### <i class="fa-chart-column"></i> F003: The allele is too rare for random mating, and AQP4 tolerates heterozygous loss of function

gnomAD v4 exomes (AN = 1,461,782 alleles, 730,891 individuals): AC = 23, AF = 1.57e-05, **homozygote count = 0**. gnomAD v4 genomes add 1 allele in 152,058.

| Ancestry group | AC / AN | Frequency |
|---|---|---|
| South Asian | 2 / 86,256 | 2.3e-05 |
| Admixed American | 1 / 44,724 | 2.2e-05 |
| Non-Finnish European | 18 / 1,111,926 | 1.6e-05 |
| Remaining | 2 / 60,394 | 3.3e-05 |
| African / African American | 0 / 33,478 | 0 |
| East Asian | 0 / 39,690 | 0 |
| Finnish | 0 / 53,412 | 0 |
| Ashkenazi Jewish | 0 / 26,134 | 0 |
| Middle Eastern | 0 / 5,768 | 0 |

Under Hardy-Weinberg, q² = 2.48e-10, that is **1 affected individual per 4.0 billion** (1 in 3.8 billion using the non-Finnish European frequency). Both figures sit far below the Orphanet 1-per-1,000,000 ultra-rare threshold, and both use the wrong model, because the observed cases arise through identity by descent. Carrier frequency for this specific allele is approximately 3.1e-05, about 1 in 32,000, highest in South Asians at about 1 in 22,000.

gnomAD v4 constraint for ENSG00000171885 / ENST00000383168:

| Metric | Observed | Expected | o/e | Score |
|---|---|---|---|---|
| Predicted loss of function | 18 | 27.8 | 0.65 | LOEUF 0.96, pLI 0.00014 |
| Missense | 412 | 408.2 | 1.01 | Z = -0.08 |

<i class="fa-circle-check"></i> pLI 0.00014 and LOEUF 0.96 show heterozygous *AQP4* loss of function is tolerated in the general population, which independently excludes a dominant loss-of-function mechanism and confirms strict recessive inheritance. The flat missense constraint (Z = -0.08, o/e = 1.01) means gene-level metrics would **not** have flagged *AQP4* missense variants, so an automated pipeline weighting constraint will underrate them.

{{figure:plot_1.png|caption=Population frequency of the MLC4 allele NM_001650.7:c.643G>A across gnomAD v4 ancestry groups, with the Hardy-Weinberg curve giving expected homozygote prevalence. At the observed allele frequency of 1.57e-05 with zero homozygotes in 730,891 individuals, random mating predicts 1 affected individual per 4.0 billion, so the reported sibship requires identity by descent.}}

### <i class="fa-arrow-trend-down"></i> F004: MLC4 has a remitting course, which separates it from classic MLC

The UniProt disease description (DI-06723, ECO:0000269 from [PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)) reads: "An autosomal recessive disorder characterized by macrocephaly apparent in infancy, developmental delay, delayed walking, variable cognitive decline, behavioral abnormalities, and early-onset seizures. Brain imaging shows swelling of the cerebral white matter and subcortical cysts in the anterior temporal region. The severity of neurologic dysfunction and brain abnormalities tends to improve with time, indicating a remitting disease course."

Classic MLC runs the other way: *"The leukodystrophy megalencephalic leukoencephalopathy with subcortical cysts (MLC) is characterized by infantile-onset macrocephaly and chronic edema of the brain white matter. With delayed onset, patients typically experience motor problems, epilepsy and slow cognitive decline. No treatment is available"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). The remitting phenotype was first characterised in the dominant *GLIALCAM* group: *"Heterozygous dominant pathogenic variants in GLIALCAM lead to remitting MLC, where patients show a similar phenotype in early life, followed by normalization of white matter edema and no clinical regression"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). MLC4 is the only **recessive** cause of remitting MLC currently known.

### <i class="fa-triangle-exclamation"></i> F005 and F014: Two curation errors in the HPO annotation of OMIM:620448

The HPO annotation retrieved from ontology.jax.org contains 17 terms. **None carries a frequency qualifier and none carries an onset qualifier**, which is the expected state for an annotation derived from a single sibship of two.

Two errors sit in the same record:

1. The single inheritance term is **HP:0000006 autosomal dominant inheritance**, contradicting OMIM, MedGen (C5830628, whose ModesOfInheritance field is empty), ClinVar, UniProt DI-06723 and the source publication. The correct term is **HP:0000007 autosomal recessive inheritance**. The likely source of the error is contamination from the neighbouring entities: MLC2B (*GLIALCAM*) and MLC3 (*GPRC5B*) are genuinely dominant, and the dominant *de novo* *GPRC5B* findings were published in the same 2023 paper as the recessive *AQP4* family.
2. The phenotype set includes **status epilepticus (HP:0002133), rigidity (HP:0002063), dysphagia (HP:0002015) and intellectual disability (HP:0001249)**, which describe advanced classic MLC1-type disease. The MONDO label itself is "megalencephalic leukoencephalopathy with subcortical cysts 4, **remitting**".

A knowledge base that ingests HPO without curation will describe MLC4 as a dominant disorder with status epilepticus and dysphagia, and will give the wrong recurrence risk at genetic counselling: 50% instead of 25% per pregnancy.

### <i class="fa-dna"></i> F006: Ala215 is invariant from fungi to human

All 8 UniProt reviewed entries named AQP4 carry alanine at the third position of the second NPA motif: human P55087 (215), mouse P55088 (215), rat P47863 (215), cow O77750 (215), kangaroo rat Q923J4 (215), hopping mouse Q5I4F9 (218), tardigrade G5CTG1 (283) and the fungus *Botrytis cinerea* A0A384JPP3 (496). The 11-residue window **ASMNPARSFGP** is byte-identical across all six mammals, including the two desert rodents whose AQP4 is under selection for urine concentration.

Across the 15 reviewed human MIP/aquaporin-family proteins, 10 (67%) carry the canonical tandem NPA pair: AQP1 (76, 192), AQP2 (68, 184), AQP3 (83, 215), AQP4 (97, 213), AQP5 (69, 185), AQP6 (82, 196), AQP8 (92, 210), AQP9 (84, 216), AQP10 (82, 214) and MIP (68, 184). The exceptions are the superaquaporins AQP11 (NPC at 99) and AQP12A/AQP12B (NPT at 81), and AQP7/AQP7B (NAA at 94/98). AQP4 is one of six entries with no degenerate NPx substitution anywhere.

Zero tolerance for substitution over roughly a billion years of divergence is what ACMG/AMP codes PM1 (mutational hot spot or well-studied functional domain) and PP3 are designed to capture. This supplies the pathogenicity argument that gene-level constraint cannot.

{{figure:plot_3.png|caption=Conservation of AQP4 Ala215 across orthologues from fungi to human, with the 11-mer ASMNPARSFGP byte-identical in all six mammals, alongside the mouse Aqp4 phenotype systems from MGI and the recapitulation checklist showing that 0 of 9 core MLC4 features appear among the 34 curated mouse annotations.}}

### <i class="fa-scale-balanced"></i> F007: Aqp4-null mice recapitulate 0 of 9 core MLC4 features and are protected from oedema

All 34 curated mouse *Aqp4* (MGI:107387) phenotype annotations from the Alliance of Genome Resources were screened against the 9 core MLC4 clinical features. **0 of 9 are recapitulated**: no macrocephaly, no subcortical cysts, no spontaneous white matter oedema, no leukoencephalopathy, no myelin vacuolation, no spontaneous seizure, no developmental delay, no spasticity or dystonia or ataxia, no dysphagia.

What the mouse does show, by system: auditory (deafness, unilateral deafness, impaired hearing, decreased auditory brainstem response wave amplitude, increased or absent ABR threshold), reproductive (reduced female fertility, decreased ovary weight, decreased corpora lutea number, impaired ovarian folliculogenesis, decreased litter size, small uterus, thin endometrium, decreased superovulation rate), renal (abnormal renal water transport, decreased urine osmolality), CNS cellular (abnormal astrocyte, glial and microglial physiology, abnormal blood-brain barrier function, increased dopamine, impaired behavioural response to cocaine) and challenge response (decreased susceptibility to ischemic brain injury).

<i class="fa-scale-balanced"></i> The direction of effect is opposite to the human disease. *"AQP4 deletion significantly reduced infarct volume as assessed 1 week after dMCAO, suggesting that the role of AQP4 in stroke goes beyond its effect on oedema formation and dissolution"* ([PMID: 38924526](https://pubmed.ncbi.nlm.nih.gov/38924526/)), and in the water intoxication model *"Suppression of brain edema by AQP4- was also confirmed"* ([PMID: 38688829](https://pubmed.ncbi.nlm.nih.gov/38688829/)).

**Consequence for the knowledge base: the constitutive *Aqp4* null mouse should not be annotated as a model of MLC4.**

### <i class="fa-flask"></i> F008: The four MLC genes converge on astrocytic VRAC modulation, but VRAC loss alone is insufficient

The convergence is stated directly: *"Genetic defects in astrocytic VRAC modulating proteins (MLC1, GlialCAM, Aquaporin-4, GPRC5B) cause the leukodystrophy Megalencephalic leukoencephalopathy with subcortical cysts (MLC), characterized by chronic white matter edema and myelin vacuolization"* ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)).

The simple version of that model is refuted by the same paper: *"In contrast to established MLC mouse models, astrocyte specific Lrrc8a knockout mice had normal brain water content, no myelin vacuolization, and preserved expression of MLC-related proteins"* ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)). Astrocytic VRAC loss alone is insufficient to cause MLC, so redundancy exists at the effector step. <i class="fa-lightbulb"></i> That redundancy is the most plausible explanation for why MLC4 remits.

The volume-regulation defect itself is measurable in MLC patient cells: *"We showed that regulatory volume decrease was hampered in lymphoblasts from patients with megalencephalic leucoencephalopathy"* ([PMID: 22006981](https://pubmed.ncbi.nlm.nih.gov/22006981/)). The cellular lesion is vacuolation: knockdown of MLC1 in primary rat astrocytes causes intracellular vacuolation reversed by human MLC1 co-expression, and vacuoles are *"consistently present in astrocytic processes"* in a re-examined human MLC biopsy ([PMID: 21440627](https://pubmed.ncbi.nlm.nih.gov/21440627/)).

### <i class="fa-chart-column"></i> F009: AQP4 is 0.8% of genetically solved MLC (95% CI 0.10 to 2.89%)

From a pooled census of 508 MRI-confirmed MLC patients ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)) and the genotyped cohorts within it:

| Gene | Entity | Unique variants | Share of variants | Patients | Share of patients |
|---|---|---|---|---|---|
| *MLC1* | MLC1 | 151 | 82.5% | 187 | 75.7% |
| *GLIALCAM/HEPACAM* | MLC2A (recessive) | 29 (combined) | 15.8% | 17 | 6.9% |
| *GLIALCAM/HEPACAM* | MLC2B (dominant, remitting) | (included above) | | 38 | 15.4% |
| *GPRC5B* | MLC3 (dominant) | 2 | 1.1% | 3 | 1.2% |
| ***AQP4*** | **MLC4 (recessive, remitting)** | **1** | **0.55%** | **2** | **0.8%** |
| | Total genotyped | 183 | 100% | 247 | 100% |

Clopper-Pearson 95% CI for the *AQP4* share of solved patients: **0.10% to 2.89%**. Remitting disease of any genotype accounts for 40 of 247 (16.2%).

The variant counts come directly from the source: *"We describe 151 unique MLC1 variants, 29 GLIALCAM variants, 2 GPRC5B variants and 1 AQP4 variant observed in these MLC patients"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). The per-gene patient counts come from the earlier variant-characterisation study: *"We included 204 patients with classic MLC, 187 of whom had recessive mutations in MLC1 (MLC1 variant) and 17 in GLIALCAM (MLC2A variant) and 38 patients with remitting MLC caused by dominant GLIALCAM mutations (MLC2B variant)"* ([PMID: 29661901](https://pubmed.ncbi.nlm.nih.gov/29661901/)). The *AQP4* patients are the two siblings: *"In addition, two siblings with bi-allelic recessive variants in AQP4 and remitting MLC have been identified"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)).

An independent 2026 Italian multicentre cohort of 33 genetically confirmed MLC patients found no *AQP4* cases: *"Twenty-seven harbored biallelic MLC1 variants (23 distinct mutations, including three novel variants), while six had three distinct heterozygous HEPACAM variants"* ([PMID: 41483250](https://pubmed.ncbi.nlm.nih.gov/41483250/)). This is consistent with an *AQP4* frequency below roughly 1 in 30 MLC diagnoses.

{{figure:plot_4.png|caption=MLC gene burden: unique variants per gene and patients per genotype across 508 MRI-confirmed MLC patients, with the AQP4 orthologue inventory and the OMIA search for a naturally occurring animal AQP4 disease. AQP4 accounts for 1 of 183 unique variants and 2 of 247 solved patients (0.8%, 95% CI 0.10 to 2.89%), making MLC4 the rarest of the four MLC entities.}}

### <i class="fa-pills"></i> F010: No treatment, no interventional trial, and a testing gap

A ClinicalTrials.gov API v2 search for "megalencephalic leukoencephalopathy" returned 2 studies, the same 2 for "MLC1", and **0 for "leukodystrophy aquaporin"**. Both are non-interventional:

| NCT | Title | Type | Status |
|---|---|---|---|
| NCT03047369 | The Myelin Disorders Biorepository Project | Observational, biorepository | Recruiting |
| NCT02699190 | LeukoSEQ: whole genome sequencing as a first-line diagnostic tool | Observational, diagnostic | Completed |

Two independent sources confirm the treatment position. *"There is no specific treatment for MLC. Management is based on physiotherapy procedures, psychomotor stimulation and treatment of seizures"* ([PMID: 26392452](https://pubmed.ncbi.nlm.nih.gov/26392452/)). *"No treatment is available"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)).

<i class="fa-triangle-exclamation"></i> **The actionable gap.** NCBI GTR lists **74 registered clinical tests** under the MLC disease name and only **4 tests that include *AQP4* as a target gene**. A patient with MLC imaging sent to a conventional MLC panel has a high chance of being tested for *MLC1*, *GLIALCAM* and possibly *GPRC5B* but not for *AQP4*. This is the most likely reason MLC4 diagnoses are missed, and the single most actionable finding in this report for diagnostic practice.

### <i class="fa-database"></i> F011: MONDO:0957534 has three cross-references and no administrative code

EBI OLS4 returns exactly three cross-references for MONDO:0957534, all typed `MONDO:equivalentTo`: MEDGEN:1841264, OMIM:620448 and UMLS:C5830628. Its single parent is MONDO:0000137 (leukoencephalopathy, megalencephalic). There is no textual definition and no synonym list. <i class="fa-circle-xmark"></i> No ICD-10, ICD-11, Orphanet or MeSH code exists for MLC4. The same gap applies across the whole series: none of MONDO:0011391, MONDO:0024555, MONDO:0013490, MONDO:0013491, MONDO:0957533 or MONDO:0957534 returned any cross-reference in the OLS4 search index.

The consequence is concrete: administrative health data cannot identify MLC4 cases, so no prevalence estimate from health records is possible for any MLC subtype.

### <i class="fa-brain"></i> F012: AQP4 sits in a brain-restricted co-expression module with the other MLC genes

GTEx v8 median expression for ENSG00000171885.13 across 54 tissues: AQP4 is 40.6 TPM across 13 brain regions versus 0.1 TPM across 41 non-brain tissues, a **396-fold brain enrichment**, tissue specificity index tau = 0.892. Highest regions: caudate 81.1, nucleus accumbens 65.0, amygdala 51.3, anterior cingulate cortex 44.8, cortex 42.8 TPM. Cerebellar hemisphere is lowest at 6.8 TPM. The only substantial non-brain site is lung at 29.8 TPM.

| Gene | tau | Highest tissue (median TPM) | Spearman rho vs AQP4 (54 tissues) | p |
|---|---|---|---|---|
| **AQP4** | 0.892 | Caudate 81.1 | 1.00 | n/a |
| **GPRC5B** | 0.832 | Cervical spinal cord 285 | **+0.742** | 1.4e-10 |
| **KCNJ10** | 0.917 | Cervical spinal cord 132 | **+0.734** | 2.7e-10 |
| **HEPACAM** | 0.842 | Cortex 58 | **+0.605** | 1.3e-06 |
| **MLC1** | 0.849 | Caudate 187 | **+0.536** | 3.0e-05 |
| **LRRC8A** | 0.672 | Aorta 126 | <i class="fa-circle-xmark"></i> -0.013 | 0.93 |

<i class="fa-circle-check"></i> All four MLC genes plus the astrocytic potassium channel *KCNJ10* form one brain-restricted co-expression module, with correlations above the r > 0.5 strong threshold. This explains why loss of any of them produces a brain-only phenotype with no systemic disease: expression outside the CNS is too low for loss to matter. *LRRC8A*, the obligate VRAC subunit, is uncorrelated and ubiquitous, which separates the module from the effector it modulates. Cerebellar AQP4 at 6.8 TPM, the lowest brain value, matches the clinical observation that cerebellar white matter is relatively spared early in MLC.

Bulk tissue correlation is not cell-type resolved. The protein-level colocalisation supports the reading: *"GPRC5B, like MLC1, GlialCAM and aquaporin-4, is expressed in astrocyte endfeet in human brain"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)).

{{figure:plot_5.png|caption=GTEx v8 median expression of AQP4 across 54 human tissues with the four MLC genes, KCNJ10 and LRRC8A. AQP4 is 396-fold brain-enriched (tau 0.892) and correlates strongly with GPRC5B, KCNJ10, HEPACAM and MLC1 (rho +0.54 to +0.74) but not with LRRC8A (rho -0.013, p 0.93), separating the brain-restricted endfoot module from the ubiquitous VRAC subunit it modulates.}}

### <i class="fa-virus"></i> F013: AQP4 causes two mechanistically opposite diseases

MLC4 is a recessive paediatric channel-trafficking disease with no immune component. NMOSD *"has traditionally been defined as an autoimmune astrocytopathy mediated by aquaporin-4 antibodies (AQP4-IgG)"* ([PMID: 43131864](https://pubmed.ncbi.nlm.nih.gov/43131864/)), an acquired adult relapsing disease with optic neuritis and longitudinally extensive transverse myelitis, treated with complement and B-cell directed drugs.

| Feature | MLC4 | AQP4-IgG NMOSD |
|---|---|---|
| Mechanism | Germline missense, AQP4 fails to reach the endfoot membrane | Autoantibody against surface AQP4 |
| Inheritance | Autosomal recessive | Not heritable |
| Age at onset | Infancy | Adult, female predominant |
| Imaging | Diffuse symmetrical white matter swelling, anterior temporal cysts | Inflammatory optic nerve and cord lesions |
| Course | Remitting | Relapsing |
| AQP4-IgG serology | Predicted negative | Positive by definition |
| Treatment | None | Eculizumab, inebilizumab |

Two consequences. First, serum AQP4-IgG is a cheap exclusion test when MLC imaging is ambiguous. Second, the contrast constrains the mechanism: acute antibody-mediated removal of astrocytic AQP4 in adults does not produce MLC-type chronic oedema, which argues that MLC4 requires AQP4 loss **during the developmental window of active myelination**. That is an inference from the two-disease contrast, not a demonstrated result.

---

## Mechanistic model

### Ordered causal chain

1. The germline homozygous substitution **NM_001650.7:c.643G>A** changes codon 215 from GCG (Ala) to ACG (Thr) in both *AQP4* alleles, which **results in** p.(Ala215Thr) in every AQP4 molecule the cell makes. *Demonstrated* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)).
2. The threonine side chain occupies the position of the invariant alanine of the **NPA2 motif** (Asn213-Pro214-Ala215) at the tip of half-helix HE, where HB and HE meet at the pore axis, which **leads to** a folding defect in the aquaporin barrel. *Inferred* from the UniProt structural annotation and the invariance of Ala215 across all 8 reviewed orthologues. No structure of the mutant exists.
3. The misfolded protein **fails to traffic** to the astrocyte plasma membrane and is retained intracellularly, which **results in** loss of AQP4 from the perivascular endfoot membrane. *Demonstrated* at the level of mislocalisation ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). The retention compartment (GO:0005783) is *inferred*.
4. Absence of AQP4 from the endfoot **removes the high-capacity water conductance pathway** (GO:0005372, GO:0015250) at the astrocyte-capillary interface and the subpial surface, which **leads to** loss of the water arm of the endfoot module containing MLC1, GlialCAM, TRPV4, ATP1B1 and GPRC5B. *Demonstrated* for module membership (UniProt P55087 complex annotation from [PMID: 22328087](https://pubmed.ncbi.nlm.nih.gov/22328087/); endfoot colocalisation from [PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)); *inferred* for the functional consequence in patient brain.
5. During neuronal activity astrocytes take up extracellular potassium through Kir4.1 (KCNJ10) with the osmotically obliged water. Without AQP4 the astrocyte **cannot shed that osmotic load** at the rate it acquires it, which **leads to** failure of regulatory volume decrease after potassium clearance. *Inferred*. The parallel is demonstrated for MLC1 ([PMID: 22006981](https://pubmed.ncbi.nlm.nih.gov/22006981/)) and the potassium-clearance arm for alpha-syntrophin ([PMID: 16609960](https://pubmed.ncbi.nlm.nih.gov/16609960/)).
6. Retained water accumulates in the **extracellular and intramyelinic space of the cerebral white matter**, which **results in** myelin vacuolation and diffuse symmetrical white matter swelling. *Demonstrated* as the MRI finding; the compartment assignment is *inferred* from MLC1 histopathology ([PMID: 21440627](https://pubmed.ncbi.nlm.nih.gov/21440627/)).
7. White matter swelling **increases total brain volume**, which **leads to** macrocephaly above the 98th percentile, apparent in the first year of life. *Demonstrated*.
8. Fluid preferentially collects in the subcortical white matter of the **anterior temporal lobe**, which **results in** the subcortical cysts that give the disease its name. *Demonstrated* as the imaging finding; the regional preference is *inferred* and unexplained.

The chain then branches:

- **9a. The MLC4 branch (taken).** Over childhood, alternative astrocytic volume-decrease routes mature: VRAC (LRRC8A-containing channels), TRPV4, Kir4.1 and the connexin GJA1/GJB6 gap junction syncytium that lets water and ions dissipate laterally through the astrocyte network. This compensation **leads to** normalisation of the white matter oedema and absence of clinical regression. **Inferred, not demonstrated.** It is the most parsimonious explanation for oedema from a water-channel loss that resolves, and the timing fits the end of active myelination.
- **9b. The classic MLC branch (not taken in MLC4).** With biallelic *MLC1* or *GLIALCAM* loss, the module defect persists, which **leads to** chronic oedema, progressive myelin vacuolation and the delayed sequence of motor problems, epilepsy and slow cognitive decline ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). The branch point between 9a and 9b is not understood.

```dot
digraph mlc4 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  v [label="AQP4 c.643G>A\nhomozygous"];
  p [label="p.(Ala215Thr)\nat NPA2 motif"];
  f [label="Aquaporin fold\ndestabilised"];
  t [label="Failure to traffic\nto plasma membrane"];
  e [label="No AQP4 at\nastrocyte endfoot"];
  m [label="Endfoot module water arm\n(MLC1, GlialCAM, TRPV4,\nGPRC5B, ATP1B1) disabled"];
  r [label="Regulatory volume decrease\nafter K+ clearance fails"];
  w [label="Water retained in extracellular\nand intramyelinic space"];
  s [label="Myelin vacuolation,\ndiffuse WM swelling"];
  mac [label="Macrocephaly"];
  cyst [label="Anterior temporal\nsubcortical cysts"];
  clin [label="Delayed walking, seizures,\nbehavioural abnormality"];
  comp [label="Compensation by VRAC, TRPV4,\nKir4.1, connexins"];
  rem [label="Remission: oedema normalises,\nno regression"];
  cls [label="No compensation\n(MLC1 / GLIALCAM branch)"];
  prog [label="Chronic oedema, motor decline,\nepilepsy, cognitive decline"];
  v -> p; p -> f [style=dashed]; f -> t; t -> e; e -> m;
  m -> r [style=dashed]; r -> w; w -> s;
  s -> mac; s -> cyst; s -> clin;
  s -> comp [style=dashed]; comp -> rem [style=dashed];
  s -> cls; cls -> prog;
}
```

{{figure:plot_6.png|caption=Causal chain from the AQP4 Ala215Thr allele to remitting white matter oedema in MLC4, with demonstrated steps separated from inferred steps and from the classic MLC branch that MLC4 does not take.}}

### <i class="fa-scale-balanced"></i> Resolving the mouse and human sign paradox

Loss of AQP4 causes oedema in humans and prevents it in mice. This is the central mechanistic puzzle of MLC4.

**Reconciliation (inferred, not demonstrated).** AQP4 is bidirectional, and the sign of the effect depends on the direction of the dominant flux in the condition being studied.

| Condition | Dominant flux through endfoot AQP4 | Effect of losing AQP4 |
|---|---|---|
| Acute osmotic or cytotoxic challenge (water intoxication, stroke) | Water **entering** the parenchyma from blood | <i class="fa-circle-check"></i> Protective: less oedema, smaller infarct |
| Clearance of accumulated fluid, glymphatic flow, hematoma resolution | Water **leaving** the parenchyma | <i class="fa-circle-xmark"></i> Harmful: impaired clearance |
| Routine potassium clearance during active myelination | Water **leaving** the astrocyte after K+ uptake | <i class="fa-circle-xmark"></i> Harmful: osmotic load trapped, chronic oedema |

MLC4 falls in the third row. Four results anchor the table. Selective removal of the perivascular AQP4 pool by alpha-syntrophin deletion delays oedema in acute hyponatraemia despite normal endothelial AQP4, indicating the perivascular domain controls the rate of osmotically driven water **entry** ([PMID: 14734638](https://pubmed.ncbi.nlm.nih.gov/14734638/)). In the clearance direction, *"Pharmacological inhibition and genetic knockout of AQP4 have opposing effects"* and AQP4 activation improves glymphatic hematoma clearance ([PMID: 39530196](https://pubmed.ncbi.nlm.nih.gov/39530196/)). AQP4ex knockouts show *"markedly impaired Aβ clearance"* because *"disrupted polarization forces reliance on slower, passive diffusion for solute clearance"* ([PMID: 39385254](https://pubmed.ncbi.nlm.nih.gov/39385254/)). And across the Alzheimer literature, *"AQP4 knockout consistently exacerbates Aβ pathology and cognitive deficits, with the abnormal distribution of AQP4 within the astrocyte being sufficient to impair clearance"* ([PMID: 42683218](https://pubmed.ncbi.nlm.nih.gov/42683218/)).

<i class="fa-lightbulb"></i> The repeated theme is that **polarised localisation matters more than bulk expression level**, which is exactly what p.Ala215Thr destroys. Removing the AQP4ex readthrough isoform *"did not cause a decrease in total AQP4 protein expression but completely suppressed the specific location of AQP4 at the astrocyte endfeet"* ([PMID: 30935410](https://pubmed.ncbi.nlm.nih.gov/30935410/)). This makes the AQP4ex knockout the closest available molecular phenocopy of MLC4.

### Where the compensation hypothesis comes from

Double knockout of alpha1- and beta1-syntrophin downregulates AQP4ex and **increases the number of astrocytic gap junctions** ([PMID: 33872576](https://pubmed.ncbi.nlm.nih.gov/33872576/)). That is direct mouse evidence that losing AQP4 polarisation upregulates the connexin route, which is the compensation proposed in step 9a. Combined with the sufficiency failure of astrocytic *Lrrc8a* deletion ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)), which shows effector redundancy exists, the remission hypothesis has indirect support from two independent mouse experiments and no direct test.

---

## Disease entry: the 15 template fields

### 1. Disease information

| Field | Value |
|---|---|
| Name | Megalencephalic leukoencephalopathy with subcortical cysts 4, remitting |
| MONDO | MONDO:0957534 |
| OMIM | 620448 (phenotype), 600308 (gene) |
| MedGen / UMLS | UID 1841264 / C5830628 |
| UniProt disease | DI-06723 |
| ClinVar trait | "Megalencephalic leukoencephalopathy with subcortical cysts 4, remitting" |
| Orphanet | <i class="fa-circle-xmark"></i> None specific. Parent MLC is ORPHA:2478 |
| ICD-10 / ICD-11 | <i class="fa-circle-xmark"></i> None specific. Nearest parents E75.2 / 8A44.0Y |
| MeSH | <i class="fa-circle-xmark"></i> No descriptor |
| Category | Mendelian, autosomal recessive leukodystrophy |
| Synonyms | MLC4; AQP4-related megalencephalic leukoencephalopathy with subcortical cysts; AQP4-related improving MLC; remitting MLC4 |

Source of information: aggregated disease-level resources and two published case-level patients. No electronic health record data and no patient-level dataset exist for MLC4. "MLC4" is also an official NCBI Gene alias of *AQP4*, a second source of search confusion.

### 2. Etiology

Monogenic. Biallelic loss-of-function missense variation in *AQP4*. No environmental, infectious or acquired contribution is established or suspected. No second hit, no somatic component, no chromosomal mechanism, no modifier gene identified, and no gene-environment interaction tested.

Consanguinity is the structural risk factor: the allele frequency makes random pairing of two independent carriers effectively impossible, so every observed case arises through identity by descent. Carrier status itself is not a risk factor (pLI 0.00014). <i class="fa-circle-xmark"></i> No protective factor is known.

One indirect observation worth recording as a trigger of acute deterioration rather than of causation: in classic MLC, minor head trauma can precipitate loss of consciousness, part of the clinical suspicion criteria in an 18-patient Iranian cohort ([PMID: 25497041](https://pubmed.ncbi.nlm.nih.gov/25497041/)). Untested in MLC4.

### 3. Phenotypes

Defensible core set, all supported by the primary report. <i class="fa-triangle-exclamation"></i> With n=2, no frequency qualifier can be computed, and the HPO annotation correctly carries none.

| HPO term | Label | Type | Onset | Progression |
|---|---|---|---|---|
| HP:0000256 | Macrocephaly | Physical | Infancy, first year | Stabilises |
| HP:0003593 | Infantile onset | Onset modifier | Infancy | n/a |
| HP:6000461 | Cerebral subcortical cyst | Imaging | Infancy | Improves |
| HP:0002500 | Abnormal cerebral white matter morphology | Imaging | Infancy | <i class="fa-arrow-trend-down"></i> Normalises |
| HP:0001263 | Global developmental delay | Clinical | Infancy | Improves |
| HP:0031936 | Delayed ability to walk | Clinical | Toddler | Improves |
| HP:0001250 | Seizure | Clinical | Early onset | Variable |
| HP:0000708 | Behavioral abnormality | Behavioural | Childhood | Variable |
| HP:0100543 | Cognitive impairment | Clinical | Childhood | Improves |
| HP:0000007 | Autosomal recessive inheritance | Inheritance | n/a | Correct term |

Terms in the HPO record that are extrapolated from classic MLC and were not observed in the *AQP4* patients: HP:0001249, HP:0002133, HP:0002066, HP:0001257, HP:0002063, HP:0001332, HP:0001260, HP:0002312, HP:0002015, HP:0000752, HP:0100710. The last two (hyperactivity, impulsivity) are plausible instantiations of "behavioral abnormalities" and can be retained with a lower confidence flag.

<i class="fa-circle-xmark"></i> No specific laboratory abnormality. Extensive metabolic assays are within normal range in comparable MLC presentations ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)). <i class="fa-circle-xmark"></i> No quality of life instrument has been applied to any MLC4 or MLC patient.

### 4. Genetic and molecular information

Covered in F001, F002, F003 and F006 above. Summary: *AQP4*, 18q11.2, canonical transcript ENST00000383168, RefSeq NM_001650.7, protein 323 aa (M1 isoform), MIP/aquaporin family with six transmembrane helices and two half-helices. One pathogenic allele, c.643G>A p.(Ala215Thr), homozygous, germline, loss of function by mislocalisation.

<i class="fa-circle-xmark"></i> No epigenetic study of MLC4 or of *AQP4* in MLC exists in ENCODE, Roadmap, MethBase or DiseaseMeth. <i class="fa-circle-xmark"></i> No chromosomal mechanism: the 39 ClinVar copy number variants spanning *AQP4* are whole-chromosome-18 events reported for other indications.

There is no evidence of a dominant negative effect. AQP4 tetramerises and assembles into orthogonal arrays of particles, so a dominant negative would be mechanistically available, but the obligate carrier parents are unaffected and gnomAD shows heterozygous loss of function is tolerated.

### 5. Environmental information

<i class="fa-circle-xmark"></i> Not applicable in every subfield. No toxin, radiation, pollutant or occupational exposure. No smoking, diet, exercise or alcohol factor (the patients are infants and children at disease expression). No infectious agent. CTD holds chemical-gene interaction records for *AQP4* in experimental systems, none bearing on MLC4.

The negative is worth stating for differential diagnosis: AQP4 is the target of an acquired autoimmune disease that **can** be triggered by infection, including HIV seroconversion ([PMID: 43099876](https://pubmed.ncbi.nlm.nih.gov/43099876/)), with infection and vaccination recurring as etiological themes in the demyelinating optic neuritis literature ([PMID: 43085113](https://pubmed.ncbi.nlm.nih.gov/43085113/)). None of this applies to MLC4.

### 6. Mechanism and pathophysiology

The numbered causal chain, the Graphviz diagram and the directional-flux reconciliation are in the Mechanistic model section above.

Pathway context: AQP4 does not sit in a canonical signalling cascade. No Wnt, MAPK, mTOR or PI3K-AKT involvement is established. KEGG and Reactome carry no MLC-specific pathway. The functional unit is the astrocyte endfoot protein complex, which UniProt P55087 annotates as containing MLC1, TRPV4, HEPACAM and ATP1B1 ([PMID: 22328087](https://pubmed.ncbi.nlm.nih.gov/22328087/)).

Membrane anchoring depends on alpha-syntrophin (SNTA1) through a PDZ interaction with the AQP4 C-terminal Ser-Ser-Val motif. Deleting alpha-syntrophin does not change total brain AQP4 but reverses its polarised localisation, reducing AQP4 at perivascular endfeet and increasing it at membranes facing neuropil ([PMID: 11717465](https://pubmed.ncbi.nlm.nih.gov/11717465/)). Alpha-syntrophin is required for recruiting gamma2-syntrophin, alpha-dystrobrevin-2 and dystrophin to glial endfeet ([PMID: 16609960](https://pubmed.ncbi.nlm.nih.gov/16609960/)).

GO terms for the entry. Biological process: GO:0006833 water transport, GO:0042044 fluid transport, GO:0071474 cellular hyperosmotic response, GO:0006884 cell volume homeostasis, GO:0030322 stabilization of membrane potential, GO:0071804 cellular potassium ion transport, GO:0150104 transport across blood-brain barrier. Molecular function: GO:0005372 water transmembrane transporter activity, GO:0015250 water channel activity. Cellular component: GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum (inferred), GO:0016010 dystrophin-associated protein complex, GO:0005921 gap junction.

<i class="fa-circle-xmark"></i> No apoptosis, autophagy, cell cycle, oxidative stress, fibrosis or primary inflammatory mechanism. The lesion is a transport failure with myelin vacuolation as the structural consequence. No primary metabolic defect, though alpha-syntrophin knockout shows a 17% side-to-side difference in [6-14C]glucose label retention during unilateral acoustic stimulation, suggesting AQP4-mediated water flow supports metabolite washout ([PMID: 23346911](https://pubmed.ncbi.nlm.nih.gov/23346911/)).

<i class="fa-triangle-exclamation"></i> A biochemical point with therapeutic direction. AQP4 is inhibited when Ser180 is phosphorylated, activated when Ser111 is phosphorylated, inhibited by metal ions at Cys178, and *"may be inhibited by arylsulfonamides, antiepileptic drugs and other related chemical compounds"* ([PMID: 19850109](https://pubmed.ncbi.nlm.nih.gov/19850109/)). For MLC4 an AQP4 inhibitor is the wrong direction. An activator or a trafficking corrector is what the mechanism calls for.

<i class="fa-circle-xmark"></i> No proteomics, metabolomics, lipidomics, single-cell, spatial or CRISPR screen dataset exists for MLC4 in PRIDE, ProteomeXchange, MetaboLights, LIPID MAPS or any screen repository. The transcriptomic evidence is F012.

### 7. Anatomical structures affected

| Level | Structure | Ontology ID | Involvement |
|---|---|---|---|
| Organ | Brain | UBERON:0000955 | The only organ affected |
| System | Central nervous system | UBERON:0001017 | Direct |
| Tissue | Cerebral white matter | UBERON:0002316 | Diffuse symmetrical swelling, the primary lesion |
| Tissue | Temporal lobe white matter | UBERON:0002702 | Subcortical cysts, the named feature |
| Tissue | Myelin sheath | UBERON:0000345 | Vacuolation (demonstrated in MLC1, inferred in MLC4) |
| Tissue | Cerebellar white matter | UBERON:0002317 | Relatively spared, matching lowest brain AQP4 (6.8 TPM) |
| Tissue | Blood-brain barrier | UBERON:0000120 | Perivascular astrocyte endfoot component |
| Tissue | Glia limitans | UBERON:0005721 | AQP4 is normally concentrated here |
| Cell | Astrocyte | CL:0000127 | The affected cell |
| Cell | Astrocyte of cerebral cortex | CL:0002605 | Carries the affected endfoot domain |
| Cell | Oligodendrocyte | CL:0000128 | Secondarily affected: its myelin is vacuolated |
| Cell | Endothelial cell of brain capillary | CL:1001567 | Expresses AQP4; the pathogenic pool is perivascular ([PMID: 14734638](https://pubmed.ncbi.nlm.nih.gov/14734638/)) |
| Cell | Brain pericyte | CL:2000043 | Not primarily affected; pericytic integrin-beta1 loss reduces AQP4 coverage in mouse ICH ([PMID: 42417043](https://pubmed.ncbi.nlm.nih.gov/42417043/)) |
| Subcellular | Astrocyte endfoot plasma membrane | GO:0005886 | The site AQP4 fails to reach |
| Subcellular | Orthogonal arrays of particles | no dedicated GO term | Polarisation requires AQP4ex ([PMID: 30935410](https://pubmed.ncbi.nlm.nih.gov/30935410/)) |

Lateralisation: **bilateral and symmetrical** (HP:0012832). The symmetry is one of the features distinguishing MLC from acquired and inflammatory leukoencephalopathies on imaging.

<i class="fa-circle-xmark"></i> No secondary organ involvement is established. One cautionary n=1: steroid-resistant focal segmental glomerulosclerosis in a classic MLC patient with an *MLC1* mutation, described by the authors as not previously reported ([PMID: 40836748](https://pubmed.ncbi.nlm.nih.gov/40836748/)). That is *MLC1*, not *AQP4*.

### 8. Temporal development

**Onset: congenital to infantile, insidious.** Macrocephaly is present at birth or starts in the first year ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)). HPO onset term: HP:0003593. The imaging lesion precedes clinical signs: MRI showed anomalies suggestive of MLC at 8 months while the neurological examination was normal ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)).

| Stage | Timing | Features |
|---|---|---|
| Presymptomatic | Birth to ~6 months | Head circumference crossing centiles; MRI already abnormal |
| Early | First year | Macrocephaly; white matter swelling and anterior temporal cysts; developmental delay |
| Intermediate | Toddler to school age | Seizures where present; behavioural abnormality |
| Remission | Childhood onwards | <i class="fa-arrow-trend-down"></i> Oedema normalises; dysfunction improves; no regression |
| Adult | Unknown | <i class="fa-circle-question"></i> No MLC4 patient has been followed into adulthood |

**Course pattern: remitting.** The critical period is inferred to be the span of active myelination in the first years of life, when the water-handling load per unit of white matter is maximal. Two indirect lines support this: the lesion appears and resolves within that window, and adult-onset antibody-mediated AQP4 removal does not produce the MLC phenotype. Any therapeutic window would be infancy, which is also when the diagnosis is typically made.

### 9. Inheritance and population

**Prevalence is not estimable as a population figure.** The correct statement is "reported in a single sibship". The Hardy-Weinberg figure of 1 in 4.0 billion is presented in F003 to demonstrate that panmixia is the wrong model, not as a prevalence estimate. The usable denominator is the MLC diagnostic group: 0.8% of solved cases, 95% CI 0.10 to 2.89%.

<i class="fa-circle-check"></i> **Inheritance: autosomal recessive (HP:0000007)**, on four independent lines: the homozygous genotype in two affected siblings, the concordant assertion in OMIM, MedGen, ClinVar and UniProt, the gnomAD constraint excluding a dominant loss-of-function mechanism, and the "bi-allelic recessive" assignment in the variant review ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)).

Penetrance is complete in the two homozygotes reported, but with n=2 the confidence interval spans essentially the full range. Expressivity is unassessable: both affected siblings share a genotype and a family environment. <i class="fa-circle-xmark"></i> Anticipation is not applicable (point substitution, not a repeat expansion). Germline mosaicism is neither reported nor needed to explain the sibship.

<i class="fa-circle-question"></i> A founder effect is possible but unestablished. The allele's distribution across 23 gnomAD alleles is compatible with a single old haplotype or with recurrent mutation; no haplotype analysis has been published.

<i class="fa-circle-check"></i> **Consanguinity is required in practice.** The MLC literature supports it as the dominant route to recessive MLC: *"All except two were born to consanguineous parents"* and *"MLC is relatively common in Iranian population, as expected for rare diseases with high inbreeding"* ([PMID: 25497041](https://pubmed.ncbi.nlm.nih.gov/25497041/)). Classic MLC occurs *"particularly in individuals from consanguineous populations"* ([PMID: 40836748](https://pubmed.ncbi.nlm.nih.gov/40836748/)).

<i class="fa-circle-xmark"></i> Sex ratio, geographic distribution and age distribution are not determinable from n=2. The gene is autosomal, so 1:1 is the expectation. *Aqp4*-null mice show female reproductive phenotypes, raising an untested question about reproductive function in human AQP4 deficiency.

### 10. Diagnostics

<i class="fa-microscope"></i> **Brain MRI is the gateway test.** The defining findings are *"diffuse with matter abnormalities with subcortical cysts in the tips of the temporal lobes and in frontoparietal subcortical areas"* with *"enlarged cranial circumference, present at birth or starting in the first year of life"* ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)). Sequences: T2 and FLAIR for the white matter abnormality and cysts; DWI with ADC mapping, where increased ADC shows the abnormality is increased water content; T1 for the cysts, which follow CSF signal. MRS is a supporting test with published reference data for MLC ([PMID: 16763970](https://pubmed.ncbi.nlm.nih.gov/16763970/)). NCIT C16809, RadLex RID10312. <i class="fa-clock"></i> Follow-up MRI matters more in MLC4 than in classic MLC: normalisation is itself supporting evidence for an *AQP4* or dominant *GLIALCAM* genotype.

<i class="fa-dna"></i> **Genetic testing.** A leukodystrophy panel including all four MLC genes, or exome sequencing.

| Modality | Utility |
|---|---|
| Gene panel including *MLC1*, *GLIALCAM*, *GPRC5B*, *AQP4* | <i class="fa-circle-check"></i> First line |
| Whole exome sequencing | <i class="fa-circle-check"></i> Effective. How the original siblings were found |
| Whole genome sequencing | <i class="fa-circle-check"></i> Effective, no advantage for this variant class |
| Single gene *AQP4* | <i class="fa-circle-check"></i> Appropriate when MLC imaging plus a negative three-gene panel, especially with consanguinity |
| Chromosomal microarray | <i class="fa-circle-xmark"></i> Will not detect the causal variant |
| Karyotype, FISH, mtDNA, repeat expansion | <i class="fa-circle-xmark"></i> Not applicable |

<i class="fa-circle-xmark"></i> **No biochemical biomarker exists.** Routine metabolic screening is performed to exclude differentials and is normal ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)).

<i class="fa-vial"></i> **One recommended exclusion test: serum AQP4-IgG**, predicted negative in MLC4 ([PMID: 43131864](https://pubmed.ncbi.nlm.nih.gov/43131864/)). A research-use functional assay exists in principle: regulatory volume decrease in patient lymphoblasts ([PMID: 22006981](https://pubmed.ncbi.nlm.nih.gov/22006981/)), untested in *AQP4* patients and limited by low lymphoblast AQP4 expression.

<i class="fa-lightbulb"></i> **Brainstem auditory evoked potentials deserve a specific mention.** BAEP documented *"alterations of signal conduction in right tracts"* in a comparable MLC case ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)), and the mouse *Aqp4* phenotype is dominated by auditory findings. This convergence makes audiometry and BAEP a specific test worth performing in any MLC4 patient. It is a hypothesis generated from the mouse data, not an observed human MLC4 finding.

<i class="fa-circle-xmark"></i> **Brain biopsy is not indicated.** MRI plus sequencing is sufficient. No MLC4 neuropathology exists, because both patients are alive.

Differential diagnosis: the other three MLC subtypes (separable only by genotype), Canavan disease (elevated NAA), Alexander disease (*GFAP*, frontal predominance), glutaric aciduria type 1 (frontotemporal atrophy, abnormal organic acids), GM1 and GM2 gangliosidosis (enzyme assay), merosin-deficient congenital muscular dystrophy (*LAMA2*, raised CK), vanishing white matter (*EIF2B1-5*, rarefaction to CSF signal), benign external hydrocephalus (no parenchymal signal change), and AQP4-IgG NMOSD.

<i class="fa-circle-xmark"></i> **No newborn screening**, which fails Wilson-Jungner on two counts: no treatment and no dried-blood-spot analyte. <i class="fa-circle-xmark"></i> **No population carrier screening** justified at a carrier frequency of 1 in 32,000 for the single known allele. <i class="fa-circle-check"></i> **Cascade testing within an affected family is appropriate and cheap.**

### 11. Outcome and prognosis

<i class="fa-circle-xmark"></i> **No deaths have been reported in MLC4.** Both patients are alive. No survival rate, life expectancy or mortality figure can be computed from n=2 with no deaths, and none should be asserted. By mechanism and course, MLC4 is not expected to shorten life. Classic MLC patients survive into adulthood, including a 26-year-old man with *MLC1* MLC ([PMID: 40836748](https://pubmed.ncbi.nlm.nih.gov/40836748/)).

| Domain | Early course | Later course |
|---|---|---|
| Gross motor | Delayed walking | Improves |
| Cognition | Variable cognitive decline | Improves |
| Behaviour | Abnormalities reported | <i class="fa-circle-question"></i> Unknown whether this remits |
| Seizures | Early onset | <i class="fa-circle-question"></i> Unknown whether these remit |
| Head size | Macrocephaly | Stabilises |

<i class="fa-circle-question"></i> **Residual deficit is the open prognostic question.** "Improves" does not mean "normalises", and neither the degree of residual impairment nor its stability into adult life has been measured. Families should be counselled with that uncertainty stated.

The prognostic factor is the genotype: a biallelic *AQP4* or heterozygous dominant *GLIALCAM* variant predicts the remitting course, while biallelic *MLC1* or *GLIALCAM* predicts the classic progressive course ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). <i class="fa-circle-xmark"></i> No molecular prognostic biomarker exists.

Complications to watch for by analogy with classic MLC: epilepsy and its management, acute deterioration after minor head trauma ([PMID: 25497041](https://pubmed.ncbi.nlm.nih.gov/25497041/)), and status dystonicus in patients who develop dystonia, which carries *"relevant morbidity and mortality"* ([PMID: 22244366](https://pubmed.ncbi.nlm.nih.gov/22244366/)). None is established for MLC4.

### 12. Treatment

<i class="fa-triangle-exclamation"></i> There is no disease-modifying treatment for any form of MLC, and no interventional clinical trial has been conducted (F010).

| Intervention | NCIT | Evidence level | Note |
|---|---|---|---|
| Antiseizure medication | C264 | Expert practice, no MLC trial | Chosen by seizure semiology |
| Physiotherapy | C15815 | Named in MLC management ([PMID: 26392452](https://pubmed.ncbi.nlm.nih.gov/26392452/)) | For delayed walking and motor delay |
| Psychomotor stimulation / early developmental intervention | C15329 | Named in MLC management ([PMID: 26392452](https://pubmed.ncbi.nlm.nih.gov/26392452/)) | For global developmental delay |
| Occupational therapy | C15214 | Expert practice | Fine motor and daily living |
| Speech and language therapy | C15192 | Expert practice | Where dysarthria or language delay is present |
| Behavioural intervention | C15311 | Expert practice | Hyperactivity, impulsivity |
| Serial MRI surveillance | C16809 | Expert practice | Documents remission |
| Genetic counselling | C15293 | Standard | 25% recurrence risk per pregnancy |
| <i class="fa-circle-xmark"></i> Acetazolamide, mannitol | C287, C62039 | Not studied in MLC | Mechanistically questionable: chronic intramyelinic fluid, not raised ICP |
| <i class="fa-circle-xmark"></i> Corticosteroids | C752 | Not indicated | No inflammatory component |
| <i class="fa-circle-xmark"></i> AQP4 inhibitors | n/a | Contraindicated by mechanism | ([PMID: 19850109](https://pubmed.ncbi.nlm.nih.gov/19850109/)) |

<i class="fa-circle-xmark"></i> No surgical or interventional procedure is indicated. The subcortical cysts are not mass lesions and are not drained. The macrocephaly is parenchymal, so there is no hydrocephalus requiring a shunt.

Advanced therapeutics, all hypothetical and none in development: a pharmacological chaperone or trafficking corrector (NCIT C1909) is the mechanistically matched approach, by analogy with CFTR correctors, but requires knowing the retention compartment; AAV gene replacement (C15271) is feasible on cargo size (323 aa) but limited by delivery to white matter astrocytes across a whole infant brain; adenine base editing (C17262) suits a G>A transition but faces the same delivery problem. <i class="fa-circle-xmark"></i> Cell therapy and immunotherapy have no mechanistic rationale here.

<i class="fa-triangle-exclamation"></i> **The remitting course removes most of the justification for disease-modifying therapy in MLC4.** The oedema normalises without intervention and patients do not regress, so the risk-benefit calculation for gene therapy in an infant is unfavourable. This is a different position from classic MLC, where progressive decline would justify intervention.

<i class="fa-lightbulb"></i> Trials in this disease class are feasible. A sibling leukodystrophy, vanishing white matter, completed a single-arm phase 1/2 trial of guanabenz in 33 children: *"The 33 patients treated with guanabenz had a significantly lower risk of losing the ability to walk with support than the 66 historical controls (HR 0·33 [95% CI 0·16-0·69]; log-rank p=0·0061)"* ([PMID: 42586097](https://pubmed.ncbi.nlm.nih.gov/42586097/)). That trial used matched historical controls from a disease registry, which is the design template an MLC trial would need. The result is for a different disease with a different mechanism (eIF2B and the integrated stress response) and does not transfer to MLC. MLC has not reached that stage because it has no candidate drug.

<i class="fa-circle-xmark"></i> No PharmGKB or CPIC pharmacogenomic guidance exists for *AQP4*.

### 13. Prevention

<i class="fa-circle-xmark"></i> **No primary prevention against the genotype.** MLC4 is determined at conception. No vaccination, no modifiable risk factor, no exposure to avoid. The one population-level modifiable factor is consanguinity, and the practical clinical substitute is pre-conception counselling and carrier testing within known consanguineous kindreds.

Reproductive options for a couple with a previous affected child: preimplantation genetic testing for monogenic disease (NCIT C168801), prenatal diagnosis by CVS or amniocentesis (C15282, C51958), gamete donation (C92738), or no intervention. <i class="fa-triangle-exclamation"></i> The counselling is difficult in a specific way: recurrence risk is 25% per pregnancy, but the disease remits. Whether that justifies PGT-M is a value judgement for the family, and the counsellor has to present a prognosis that is serious in infancy and improving thereafter, built on n=2.

Secondary prevention: early MRI in an infant with crossing head-circumference centiles shortens the diagnostic odyssey, starts physiotherapy sooner and establishes the prognosis, though it has no treatment to connect to. <i class="fa-circle-xmark"></i> Newborn screening and population carrier screening are not justified. <i class="fa-circle-check"></i> Cascade testing is.

Tertiary prevention: seizure control; head protection advice during the period of active white matter swelling, given the classic-MLC association between minor head trauma and acute deterioration ([PMID: 25497041](https://pubmed.ncbi.nlm.nih.gov/25497041/)); early mobilisation to prevent contracture; developmental and educational support; routine immunisation, for which there is no contraindication.

### 14. Other species and natural disease

AQP4 orthologues were confirmed in 6 of 9 species queried through MyGene.info (human 9606/Gene 361, mouse 10090/Gene 11829/MGI:107387, rat 10116/Gene 25293, zebrafish 7955, *Xenopus tropicalis* 8364, pig 9823), with cow (9913, UniProt O77750) confirmed separately in UniProt. Dog, cow and chicken returned no hit in that query, which reflects the query rather than the biology.

<i class="fa-circle-xmark"></i> **No breed association (VBO).** <i class="fa-circle-xmark"></i> **No naturally occurring AQP4 disease is known in any non-human species.** OMIA queries through NCBI eutils for "aquaporin", "leukoencephalopathy" and "spongiform leukoencephalomyelopathy" returned no result with a usable count field, which means the search could not be completed through that interface rather than that the database is empty. The conclusion stands with that caveat. <i class="fa-circle-xmark"></i> **No veterinary relevance and no zoonotic potential.**

Comparative biology: the *mechanism* is perfectly conserved (Ala215 and its 11-mer context identical across all six mammals), which makes a knock-in experiment directly transferable. The *disease consequence* is not conserved, which is F007 and the sign paradox.

### 15. Model organisms

<i class="fa-triangle-exclamation"></i> **No animal model of MLC4 exists.** The constitutive *Aqp4* knockout recapitulates 0 of 9 core features (F007).

| Model | Type | What it shows | Relevance to MLC4 |
|---|---|---|---|
| *Aqp4* constitutive knockout | Knockout | Auditory, reproductive, renal phenotypes; protection from induced oedema | <i class="fa-circle-xmark"></i> Does not model MLC4 |
| *Aqp4ex* knockout (CRISPR/Cas9) | Readthrough removal | Total AQP4 unchanged, endfoot localisation *"completely suppressed"*, OAP size reduced ([PMID: 30935410](https://pubmed.ncbi.nlm.nih.gov/30935410/)); impaired Aβ clearance ([PMID: 39385254](https://pubmed.ncbi.nlm.nih.gov/39385254/)) | <i class="fa-circle-check"></i> **The closest available proxy.** Phenocopies the molecular lesion of MLC4 |
| OAP-null (M23-deficient) | Knock-in | Delayed brain water accumulation in acute water intoxication ([PMID: 39385254](https://pubmed.ncbi.nlm.nih.gov/39385254/)) | Tests supramolecular assembly |
| *Snta1* knockout | Knockout | Reverses AQP4 polarisation without changing total AQP4 ([PMID: 11717465](https://pubmed.ncbi.nlm.nih.gov/11717465/)); delays oedema in acute hyponatraemia ([PMID: 14734638](https://pubmed.ncbi.nlm.nih.gov/14734638/)); reduced K+ clearance and increased seizure susceptibility ([PMID: 16609960](https://pubmed.ncbi.nlm.nih.gov/16609960/)) | <i class="fa-circle-check"></i> Second proxy. The seizure susceptibility aligns with human MLC4 |
| *Snta1*/*Sntb1* double knockout | Double knockout | Downregulates AQP4ex and increases astrocytic gap junctions ([PMID: 33872576](https://pubmed.ncbi.nlm.nih.gov/33872576/)) | <i class="fa-lightbulb"></i> Direct evidence for the connexin compensation hypothesis |
| *Mlc1* and *Glialcam* models | Knockout | Do show white matter oedema and myelin vacuolation ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)) | <i class="fa-circle-check"></i> Usable proxies for the MLC phenotype, wrong genotype |
| Astrocytic *Lrrc8a* knockout | Conditional | <i class="fa-circle-xmark"></i> Normal brain water, no vacuolation, preserved MLC protein expression ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)) | Refutes VRAC loss alone as sufficient |
| *Kidins220*-deficient hydrocephalus mouse | Knockout | Downregulates VPS35 and targets AQP4 to lysosomal degradation ([PMID: 39939990](https://pubmed.ncbi.nlm.nih.gov/39939990/)) | Tangential. Shows AQP4 trafficking is retromer-dependent |

Cellular models: primary astrocyte culture with gene knockdown is the established MLC cell model ([PMID: 21440627](https://pubmed.ncbi.nlm.nih.gov/21440627/)); heterologous expression with patch clamp established the MLC1 anion current result ([PMID: 22006981](https://pubmed.ncbi.nlm.nih.gov/22006981/)) and is presumably how the mislocalisation of p.Ala215Thr was shown. <i class="fa-circle-question"></i> No iPSC-derived astrocyte line and no organoid model from the MLC4 patients has been reported, and no Cellosaurus or ATCC line exists.

<i class="fa-triangle-exclamation"></i> **The largest model limitation is that no system reproduces remission**, which is the feature that most distinguishes MLC4 and the one whose mechanism would be most informative.

Model databases: MGI (MGI:107387), IMSR, Alliance of Genome Resources, IMPC, KOMP, EMMA, MMRRC for mouse; RGD (*Aqp4*, Gene 25293) for rat; ZFIN for zebrafish.

---

## Evidence base

### Primary sources for MLC4

| PMID | Paper | Type | How it supports or challenges the findings |
|---|---|---|---|
| [37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/) | *Aquaporin-4 and GPRC5B: old and new players in controlling brain oedema* | Human clinical and in vitro | **The founding paper.** Supplies the gene, the variant, the functional mechanism ("The AQP4 variant disrupts membrane localization and thereby channel function") and the anatomical compartment ("GPRC5B, like MLC1, GlialCAM and aquaporin-4, is expressed in astrocyte endfeet in human brain") |
| [38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/) | *MLC: a variant update and review of the literature* | Human clinical, 508 patients | Supplies the variant census, the MLC4 classification as bi-allelic recessive remitting, the remitting definition, and the treatment position |
| [29661901](https://pubmed.ncbi.nlm.nih.gov/29661901/) | *MLC: characterization of disease variants* | Human clinical, 242 patients | Supplies the per-gene patient counts for the 247-patient denominator |
| [41483250](https://pubmed.ncbi.nlm.nih.gov/41483250/) | *MLC: a multicenter Italian experience* | Human clinical, 33 patients | <i class="fa-circle-check"></i> Independent replication of the rarity: zero *AQP4* cases in 33 |

### Mechanism and the astrocyte endfoot module

| PMID | Paper | Type | Contribution |
|---|---|---|---|
| [41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/) | *Astrocyte-specific deletion of LRRC8A causes neurological dysfunction but not chronic white matter edema* | Model organism | Both supports and constrains. States the four-gene VRAC convergence, then refutes the simple model by showing astrocytic *Lrrc8a* loss is insufficient |
| [22006981](https://pubmed.ncbi.nlm.nih.gov/22006981/) | *MLC: defect in chloride currents and cell volume regulation* | In vitro and human cells | Establishes the volume-regulation mechanism: regulatory volume decrease is hampered in MLC patient lymphoblasts |
| [21440627](https://pubmed.ncbi.nlm.nih.gov/21440627/) | *Knockdown of MLC1 in primary astrocytes causes cell vacuolation* | In vitro and human pathology | Supplies the cellular lesion and the astrocytic location of the vacuoles |
| [11717465](https://pubmed.ncbi.nlm.nih.gov/11717465/) | *Syntrophin-dependent expression and localization of Aquaporin-4* | Model organism | AQP4 endfoot localisation requires alpha-syntrophin PDZ binding |
| [16609960](https://pubmed.ncbi.nlm.nih.gov/16609960/) | *Assembly of a perivascular astrocyte protein scaffold at the blood-brain barrier* | Model organism | Alpha-syntrophin nulls show reduced K+ clearance and increased seizure susceptibility, which is the step-5 mechanism |
| [30935410](https://pubmed.ncbi.nlm.nih.gov/30935410/) | *AQP4ex is crucial for the anchoring of AQP4 at the astrocyte end-feet* | Model organism | The closest molecular phenocopy: total AQP4 unchanged, endfoot localisation abolished |
| [33872576](https://pubmed.ncbi.nlm.nih.gov/33872576/) | *Orchestrating aquaporin-4 and connexin-43 expression in brain* | Model organism | <i class="fa-lightbulb"></i> Direct evidence for the connexin arm of the compensation hypothesis |
| [22328087](https://pubmed.ncbi.nlm.nih.gov/22328087/) | Endfoot complex composition (UniProt P55087 source) | In vitro | Supplies the MLC1, TRPV4, HEPACAM, ATP1B1 complex membership |
| [19850109](https://pubmed.ncbi.nlm.nih.gov/19850109/) | *Regulation of water permeability through aquaporin-4* | Review | AQP4 regulation by Ser180/Ser111 phosphorylation, Cys178 metal binding, and inhibition by arylsulfonamides and antiepileptic drugs |

### The mouse and human sign paradox

| PMID | Paper | Type | Contribution |
|---|---|---|---|
| [38924526](https://pubmed.ncbi.nlm.nih.gov/38924526/) | *AQP4 deletion leads to reduced infarct volume in a mouse model of cortical stroke* | Model organism | <i class="fa-scale-balanced"></i> **Challenges the naive model.** AQP4 deletion reduced infarct volume |
| [38688829](https://pubmed.ncbi.nlm.nih.gov/38688829/) | *Impacts of Age and Gender on Brain Edema in a Mouse Water Intoxication Model* | Model organism | <i class="fa-scale-balanced"></i> Suppression of brain oedema by AQP4 loss confirmed |
| [14734638](https://pubmed.ncbi.nlm.nih.gov/14734638/) | *Alpha-syntrophin deletion removes the perivascular but not endothelial pool of aquaporin-4* | Model organism | Localises the protective effect to the perivascular membrane domain, which controls osmotically driven water entry |
| [39530196](https://pubmed.ncbi.nlm.nih.gov/39530196/) | *AQP4 activation facilitates glymphatic system function and hematoma clearance post-ICH* | Model organism | The clearance arm: pharmacological inhibition and genetic knockout have opposing effects |
| [39385254](https://pubmed.ncbi.nlm.nih.gov/39385254/) | *Crucial role of AQP4 extended isoform in brain water homeostasis and Aβ clearance* | Model organism | Disrupted polarisation forces reliance on slower passive diffusion |
| [42683218](https://pubmed.ncbi.nlm.nih.gov/42683218/) | *Aquaporin dysfunction and impaired brain interstitial fluid clearance in Alzheimer's disease* | Review | Abnormal AQP4 distribution within the astrocyte is sufficient to impair clearance |
| [23346911](https://pubmed.ncbi.nlm.nih.gov/23346911/) | *Regional registration of [6-14C]glucose metabolism in α-syntrophin knockout mice* | Model organism | 17% side-to-side label retention difference, suggesting AQP4-mediated flow supports metabolite washout |

### Clinical, imaging and differential diagnosis

| PMID | Paper | Type | Contribution |
|---|---|---|---|
| [21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/) | *A child with macrocephaly: MLC with compound heterozygosity for two MLC1 mutations* | Human clinical | Imaging criteria, the differential list, the BAEP finding, normal metabolic assays, and MRI abnormal at 8 months with a normal examination |
| [26392452](https://pubmed.ncbi.nlm.nih.gov/26392452/) | *MLC: subcortical diffuse leucoencephalopathy with white matter cystic degeneration* | Human clinical | The management statement: no specific treatment, management is physiotherapy, psychomotor stimulation and seizure treatment |
| [25497041](https://pubmed.ncbi.nlm.nih.gov/25497041/) | *Eight novel mutations in MLC1 from 18 Iranian patients* | Human clinical | Consanguinity, the head-trauma trigger, and the inbreeding-prevalence relation |
| [16763970](https://pubmed.ncbi.nlm.nih.gov/16763970/) | *Identification of diffuse and focal brain lesions by clinical MRS* | Methods reference | MRS reference data for MLC alongside the leukodystrophy differential |
| [40836748](https://pubmed.ncbi.nlm.nih.gov/40836748/) | *Uncommon allies: Van der Knaap syndrome and focal segmental glomerulosclerosis* | Human clinical, n=1 | The classic MLC phenotype statement and a single unexplained renal association in *MLC1* |
| [22244366](https://pubmed.ncbi.nlm.nih.gov/22244366/) | *Management of status dystonicus in children* | Human clinical | The first MLC patient presenting with status dystonicus, a classic-MLC complication |
| [23485252](https://pubmed.ncbi.nlm.nih.gov/23485252/) | *An unusually mild presentation of MLC* | Human clinical | Documents phenotypic mildness within MLC. No abstract available, so no claim is attributed to it beyond its title |
| [42586097](https://pubmed.ncbi.nlm.nih.gov/42586097/) | *Safety and efficacy of guanabenz in early-childhood onset vanishing white matter* | Human clinical, phase 1/2 | Demonstrates that paediatric leukodystrophy trials with matched historical controls are feasible (HR 0.33, 95% CI 0.16-0.69, p=0.0061). Different disease, different mechanism |

### The other AQP4 disease

| PMID | Paper | Type | Contribution |
|---|---|---|---|
| [43131864](https://pubmed.ncbi.nlm.nih.gov/43131864/) | *Metabolic-immune interaction mechanisms and novel therapeutic strategies in NMOSD* | Review | Defines the contrast: NMOSD is an autoimmune astrocytopathy mediated by AQP4-IgG |
| [43085113](https://pubmed.ncbi.nlm.nih.gov/43085113/) | *Etiology, pathogenesis and pathophysiology of MS, AQP4-IgG and MOG-IgG associated optic neuritis* | Scoping review, 25 systematic reviews | Confirms the distinct nature of the AQP4-IgG disease and its infection and vaccination themes |
| [43099882](https://pubmed.ncbi.nlm.nih.gov/43099882/), [43105114](https://pubmed.ncbi.nlm.nih.gov/43105114/), [43082015](https://pubmed.ncbi.nlm.nih.gov/43082015/) | Eculizumab and inebilizumab in AQP4-IgG NMOSD | Human clinical | The treatment pathway for the AQP4 autoimmune disease has no application to MLC4 |
| [43099876](https://pubmed.ncbi.nlm.nih.gov/43099876/), [43079867](https://pubmed.ncbi.nlm.nih.gov/43079867/), [43112553](https://pubmed.ncbi.nlm.nih.gov/43112553/) | NMOSD case reports with infectious, mitochondrial and oncological confounders | Case reports | Documents the diagnostic confusion the "AQP4 disease" label generates |

### Peripheral and excluded

[42417043](https://pubmed.ncbi.nlm.nih.gov/42417043/) (pericytic integrin-beta1 and AQP4 coverage after intracerebral haemorrhage), [40631759](https://pubmed.ncbi.nlm.nih.gov/40631759/) (SUR1-TRPM4 regulation of AQP4 localisation after status epilepticus), [39939990](https://pubmed.ncbi.nlm.nih.gov/39939990/) (Kidins220 hydrocephalus and retromer-dependent AQP4 degradation), [39496572](https://pubmed.ncbi.nlm.nih.gov/39496572/) (CB1 receptor and AQP4 in excitotoxicity) and [38533927](https://pubmed.ncbi.nlm.nih.gov/38533927/) (altered gastric gland glycosylation in *Aqp4*-null mice) each contribute context on AQP4 regulation and non-neurological AQP4 biology without bearing directly on MLC4. [27378171](https://pubmed.ncbi.nlm.nih.gov/27378171/) appeared in the literature sweep only because *MLC1* is in a lung adenocarcinoma sequencing panel and has no relevance here.

---

## Limitations and knowledge gaps

### <i class="fa-triangle-exclamation"></i> The dominant limitation: n=2

The entire human evidence base is two siblings from one family in one publication. Every clinical generalisation here is provisional on that. No phenotype frequency can be computed, and the HPO annotation correctly carries none. Penetrance and expressivity are unassessable because the two affected siblings share a genotype and a family environment. Sex ratio, geographic distribution and age distribution are undeterminable. No MLC4 patient has been followed into adulthood. Residual deficit after remission is unmeasured.

### Mechanistic gaps

| Gap | Why it matters | Status |
|---|---|---|
| <i class="fa-circle-question"></i> Why does MLC4 remit? | The single most distinctive feature of the disease | Compensation by VRAC, TRPV4, Kir4.1 and connexins is the working hypothesis. Supported indirectly by [PMID: 33872576](https://pubmed.ncbi.nlm.nih.gov/33872576/) and [PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/). Never tested directly |
| <i class="fa-circle-question"></i> Where is the mutant protein retained? | A trafficking defect is correctable by a chaperone; a dead pore is not | ER retention is inferred from the reported mislocalisation. No colocalisation study published |
| <i class="fa-circle-question"></i> Does the retained mutant sequester its partners or act as a dominant negative? | Would explain why a knock-in should differ from the knockout | Untested. No knock-in exists |
| <i class="fa-scale-balanced"></i> Is the directional-flux reconciliation correct? | It is the bridge between all the mouse data and the human disease | Inferred from four results. Never tested as a hypothesis |
| <i class="fa-circle-question"></i> Is the developmental window real? | Determines whether any future therapy has a target window | Inferred from the MLC4 and NMOSD contrast. Not demonstrated |
| <i class="fa-circle-question"></i> Why the anterior temporal location of the cysts? | Unexplained in MLC generally | Open |

### Annotation and infrastructure gaps

HPO annotates OMIM:620448 with HP:0000006 (autosomal dominant) where HP:0000007 is correct, and attaches 11 classic-MLC phenotype terms to a remitting disease. MONDO:0957534 has no ICD-10, ICD-11, Orphanet or MeSH cross-reference and no textual definition, so administrative health data cannot identify MLC4 cases. Only 4 of 74 GTR clinical tests under the MLC disease name cover *AQP4*.

### Methodological limitations of this investigation

No primary data were analysed, because no patient-level dataset, imaging or omics data for MLC4 exists. All analyses are on public database content: gnomAD v4, GTEx v8, UniProt, ClinVar, MGI and Alliance, OLS4, HPO, GTR and ClinicalTrials.gov.

GTEx bulk tissue co-expression is not cell-type resolved, so the AQP4 module correlation cannot by itself exclude that the genes are co-enriched in brain for unrelated reasons, though the protein-level endfoot colocalisation supports the reading. The Hardy-Weinberg prevalence calculation assumes panmixia, which is the wrong model for this disease and is presented to demonstrate that. The MGI phenotype screening used keyword matching against 34 annotations, so a phenotype annotated with unexpected terminology could have been missed, though the complete absence of any macrocephaly, white matter or myelin term makes a false negative unlikely for the core features. OMIA could not be queried successfully through NCBI eutils. Literature coverage is 41 papers, and PubMed search for long multi-concept queries returns nothing, so searches were restricted to 3-5 word queries.

---

## Proposed follow-up experiments and actions

Ordered by information gained per unit of effort.

### <i class="fa-arrow-right"></i> Immediate, zero-cost corrections to curated resources

1. Submit a correction to HPO changing the OMIM:620448 inheritance annotation from HP:0000006 to HP:0000007. Evidence: OMIM, MedGen C5830628, ClinVar VCV002573132, UniProt DI-06723, the homozygous genotype in the source publication, and gnomAD constraint.
2. Flag the 11 extrapolated HPO terms so that status epilepticus, rigidity, dysphagia and intellectual disability carry an explicit "extrapolated from classic MLC, not observed in *AQP4* patients" note.
3. Submit MONDO cross-references linking MONDO:0957534 to an ICD-11 parent, request an Orphanet subtype under ORPHA:2478, and add a textual definition.
4. Petition the gene-panel providers that omit *AQP4* to add it. The number to quote is 4 of 74 GTR tests. This is the single change most likely to find the next MLC4 patient.

### <i class="fa-dna"></i> Case finding

5. Reanalyse existing unsolved MLC exomes and genomes for *AQP4* variants. Because *AQP4* missense constraint is flat (Z = -0.08), automated pipelines will have downweighted *AQP4* missense calls. Apply PM1 on NPA motif position and re-triage, prioritising positions in the two NPA motifs and half-helices HB (94-101) and HE (209-222).
6. Submit to GeneMatcher and Matchmaker Exchange for *AQP4* with the MLC phenotype.
7. Haplotype analysis around rs148498248 in the 23 gnomAD carriers and the original family, to determine whether p.(Ala215Thr) is a founder allele and which populations to screen.

### <i class="fa-flask"></i> The decisive experiment

8. **Generate an *Aqp4* p.Ala215Thr knock-in mouse.** The residue and 11-mer context are identical in mouse (P55088 position 215), so the edit transfers without redesign: a single G>A transition accessible to prime editing or HDR knock-in. Phenotype at P7, P14, P21, P30, P60 and P180 with T2 and diffusion MRI for white matter water content, head measurements, AQP4 immunogold electron microscopy at the endfoot, and electron microscopy for myelin vacuolation.
   - **Primary question:** does the knock-in produce white matter oedema that the knockout does not, which would indicate a dominant-negative or sequestering effect of the retained mutant protein?
   - **Secondary question:** if oedema appears, does it resolve after the myelination peak, giving the first model of remission?
   - **Falsifiable prediction:** if the knock-in phenocopies the knockout exactly, the human and mouse divergence is species-level rather than allele-level, and mouse is the wrong organism for this disease.

### <i class="fa-vial"></i> Cell-level work that can start now

9. **iPSC-derived astrocytes from the two siblings.** Measure AQP4 surface expression by surface biotinylation and immunofluorescence; colocalise the retained mutant with calnexin, GM130 and LAMP1 to establish the retention compartment; measure regulatory volume decrease after hypotonic challenge by calcein quenching; and localise MLC1, GlialCAM and GPRC5B to test whether the mutant sequesters its partners. Isogenic base-edited correction is the control.
10. **Pharmacological chaperone screen** on a heterologous AQP4 p.Ala215Thr expression system reading out plasma membrane delivery, starting with the 4-phenylbutyrate and glycerol chemical chaperone class and the CFTR corrector compound sets. <i class="fa-triangle-exclamation"></i> Gate this on experiment 9 confirming an ER retention mechanism; screening before knowing the compartment risks a null result that means nothing.
11. **Test the compensation hypothesis directly.** In *Aqp4*-null mouse brain, quantify LRRC8A, TRPV4, KCNJ10, GJA1 and GJB6 protein at P7, P21 and P60. Prediction: upregulation after the myelination peak. The syntrophin double knockout already shows increased gap junctions ([PMID: 33872576](https://pubmed.ncbi.nlm.nih.gov/33872576/)), so GJA1 and GJB6 are the first targets.

### <i class="fa-heart-pulse"></i> Clinical actions on the existing patients

12. <i class="fa-lightbulb"></i> **Audiometry and brainstem auditory evoked potentials in both siblings.** This is the highest-yield untried clinical test. The mouse *Aqp4* phenotype is dominated by auditory findings, and BAEP abnormality has been documented in an MLC patient ([PMID: 21487377](https://pubmed.ncbi.nlm.nih.gov/21487377/)). A positive result is a new clinical feature, a candidate quantitative outcome measure and a point of convergence between the human and mouse data. Cost: one clinic visit.
13. **Serum AQP4-IgG in both siblings**, predicted negative, establishing the exclusion test for future ambiguous cases.
14. **Serial MRI with ADC mapping and quantified white matter water content**, to turn "the oedema normalises" into a number and a time course. Without a quantitative natural history, no future trial has an endpoint.
15. **Renal concentrating capacity and reproductive endocrine assessment.** Neither has been looked for in a human AQP4-deficient patient, and both are prominent in the mouse. Low cost, potentially a new organ system.
16. **Formal neuropsychological and behavioural assessment** to quantify the residual deficit that "improves with time" leaves behind.

### <i class="fa-chart-line"></i> Longer-term

17. **Add MLC4 to a leukodystrophy natural history registry.** NCT03047369 is recruiting and is the obvious vehicle. The guanabenz trial used matched historical controls from a disease registry ([PMID: 42586097](https://pubmed.ncbi.nlm.nih.gov/42586097/)); MLC has no equivalent registry depth, and building it is the prerequisite for any future trial.
18. **Single-nucleus RNA sequencing of post-mortem MLC brain** from any genotype, to establish the astrocyte transcriptional state in chronic white matter oedema. No such dataset exists for any MLC subtype.
19. **Cryo-EM or crystallography of AQP4 p.Ala215Thr**, if a stably folded fraction can be purified. The structural argument here rests on sequence annotation and conservation, not on a structure.

---

## Consensus answer

Megalencephalic leukoencephalopathy with subcortical cysts 4 (MONDO:0957534, OMIM:620448) is caused by **AQP4** (aquaporin-4, HGNC:637, 18q11.2), specifically the homozygous missense allele NM_001650.7:c.643G>A p.(Ala215Thr), which strikes the invariant third residue of the NPA2 water selectivity motif and disrupts AQP4 trafficking to the astrocyte endfoot membrane, so that water taken up with potassium during myelination cannot leave, producing infantile macrocephaly with diffuse symmetrical white matter oedema and anterior temporal subcortical cysts. The course is remitting: the imaging abnormality normalises and patients do not regress, probably through maturation of alternative astrocytic volume-decrease routes, though that compensation step is inferred rather than demonstrated. The entire evidence base is two siblings (0.8% of 247 genetically solved MLC cases, 95% CI 0.10 to 2.89%), there is no treatment, no interventional trial and no animal model that reproduces the disease, since *Aqp4*-null mice are protected from brain oedema rather than harmed by AQP4 loss.


## Artifacts

- [OpenScientist final report](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_4-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 42 |
| On topic | 13 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:43131864` (6 mentions) - Metabolic-immune interaction mechanisms and novel therapeutic strategies in neuromyelitis optica spectrum disorders.
  - shared terms: astrocyte, mechanism

Weighed against this report's own most characteristic terms: `aqp4`, `class`, `mlc4`, `mlc`, `disease`, `patient`, `matter`, `white`, `human`, `brain`, `phenotype`, `fa-circle-xmark`, `astrocyte`, `mlc1`, `cyst`, `clinical`, `loss`, `water`, `gene`, `mechanism`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 6 |
| Terms whose name was checked | 28 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0957534` (9 mentions) - the report calls it "MONDO"; MONDO calls it **megalencephalic leukoencephalopathy with subcortical cysts 4, remitting**
- `UBERON:0002702` (1 mention) - the report calls it "Temporal lobe white matter"; UBERON calls it **middle frontal gyrus**
- `UBERON:0005721` (1 mention) - the report calls it "Glia limitans"; UBERON calls it **pronephric mesoderm**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0071804` (GO_0071804) (1 mention) - replaced by `GO:0006813`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000006` (4 mentions) - the report calls it "autosomal dominant"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names
- `GO:0005886` (2 mentions) - the report calls it "Astrocyte endfoot plasma membrane"; GO calls it **plasma membrane**, and lists "cytoplasmic membrane" among its other names
- `UBERON:0002316` (1 mention) - the report calls it "Cerebral white matter"; UBERON calls it **white matter**, and lists "neuronal white matter" among its other names
- `UBERON:0000345` (1 mention) - the report calls it "Myelin sheath"; UBERON calls it **myelin**
- `UBERON:0002317` (1 mention) - the report calls it "Cerebellar white matter"; UBERON calls it **white matter of cerebellum**, and lists "cerebellar white matter" among its other names
- `CL:0002605` (1 mention) - the report calls it "Astrocyte of cerebral cortex"; CL calls it **astrocyte of the cerebral cortex**
- `CL:1001567` (1 mention) - the report calls it "Endothelial cell of brain capillary"; CL calls it **lung endothelial cell**, and lists "endothelial cell of lung" among its other names
- `HP:0012832` (1 mention) - the report calls it "bilateral and symmetrical"; HP calls it **Bilateral**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NC_000018.10`, `MGI`, `UMLS`, `ORPHA`.