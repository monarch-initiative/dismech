---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T23:07:51.348581'
end_time: '2026-12-04T23:09:23.625454'
duration_seconds: 92.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Welander Distal Myopathy
  mondo_id: MONDO:0011466
  category: Mendelian
  causal_genes: TIA1
  omim_id: OMIM:604454
  synonyms: WDM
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
provider_job_id: e606ff7e-6c9d-4d39-9fce-3340c4b958bd
provider_job_url: https://www.openscientist.io/job/e606ff7e-6c9d-4d39-9fce-3340c4b958bd
run_metadata:
  job_id: e606ff7e-6c9d-4d39-9fce-3340c4b958bd
citation_count: 42
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 42
  on_topic: 17
  off_topic: 3
  off_topic_references:
  - PMID:10921895
  - PMID:37347242
  - PMID:32406909
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 70
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011466
    reported_labels:
    - MONDO
    ontology_label: distal myopathy, Welander type
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Welander Distal Myopathy
- **MONDO ID:** MONDO:0011466 (if available)
- **Causal gene(s):** TIA1
- **OMIM:** OMIM:604454
- **Synonyms:** WDM
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Welander Distal Myopathy** covering all of the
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

# Welander distal myopathy: a single TIA1 founder allele, a charge change in an uncharged domain, and one undemonstrated step

## Summary

Welander distal myopathy (WDM, MONDO:0011466, OMIM:604454) is an adult-onset, slowly progressive, autosomal dominant distal myopathy caused by **TIA1** (HGNC:11802, NCBI Gene 7072, UniProt P31483). The causal allele is a single Scandinavian founder substitution, **NM_022173.4:c.1150G>A, NP_071505.2:p.(Glu384Lys)**, found heterozygous in 43 of 43 molecularly tested Swedish patients on a shared chromosome 2p13 haplotype dated to about 1,050 years before present [PMID: 23348830](https://pubmed.ncbi.nlm.nih.gov/23348830/). An independent group narrowed the same linked haplotype to under 806 kb and found the same single segregating coding mutation, reported on a longer reference transcript as c.1362G>A [PMID: 23401021](https://pubmed.ncbi.nlm.nih.gov/23401021/). Both designations name the identical protein change. Weakness starts in the long extensors of the index finger and thumb in 222 of 249 affected individuals (89.2%) at a mean age of 47 years, spreads to all fingers, wrist extensors and intrinsic hand muscles, then to tibialis anterior and the toe extensors with a steppage gait. Cardiac involvement has never been reported and life expectancy in heterozygotes is normal.

Five iterations of analysis added four quantitative results that the published literature does not state. First, the TIA1 prion-like low-complexity domain (residues 292-386, n = 95) contains **exactly two charged residues**, Arg379 and Glu384, five residues apart, so p.Glu384Lys removes the domain's only acidic residue and shifts its net charge from 0 to +2; the ALS variants p.Pro362Leu and p.Ala381Thr and the digenic modifier p.Asn357Ser each change the net charge by exactly 0. Second, a full enumeration of all 376 TIA1 ClinVar records shows **E384K is the only TIA1 sequence variant with a pathogenic classification**, no truncating allele is pathogenic, and the five disease-associated missense variants cluster in the prion-like domain 14-fold above the gnomAD missense background (Fisher one-sided OR = 14.22, p = 0.0102). Third, the founder allele in gnomAD v4 is 11-fold enriched in Finns over non-Finnish Europeans (10/53,408 against 19/1,110,168; Fisher p = 3.707e-07, OR = 10.9) and absent from African, American, South Asian, East Asian and Ashkenazi samples; the derived Finnish carrier frequency of 1 in 2,671 predicts a clinical prevalence of 1 in 6,314 once age-dependent penetrance is applied, within 1.6-fold of the reported 1 in 10,000. Fourth, the C-terminal nonapeptide **YRVAGYETQ** carrying residue 384 exists in human and mouse TIA1 and is absent from zebrafish, *Drosophila*, *C. elegans* and the paralogue TIAL1, so the mouse is the only species that can host an orthologous knock-in, and none has been made.

Two gaps define the state of the field. A **small-fibre sensory neuropathy is present in 11 of 11 WDM patients** on quantitative sensory testing [PMID: 3681336](https://pubmed.ncbi.nlm.nih.gov/3681336/), with selective loss of small-diameter A-delta fibres on sural nerve biopsy, yet none of the 9 HPO terms annotated to OMIM:604454 is a sensory term. And the causal chain has one undemonstrated link: the step from altered stress granule dynamics to muscle fibre loss in vivo has never been shown in muscle. Every granule measurement comes from HeLa, HEK293 or myoblast culture under acute oxidative stress, no animal carries E384K, and prime-edited homozygous E384K pancreatic beta cells show a clear phenotype with **no granule abnormality at all** [PMID: 41786146](https://pubmed.ncbi.nlm.nih.gov/41786146/). There is no disease-modifying treatment, no registered clinical trial on ClinicalTrials.gov or the EU CTR, and no animal model.

---

## Key findings

### <i class="fa-solid fa-dna"></i> One ancient founder allele, no allelic series

Genetic linkage to 2p13 was confirmed by microsatellite and SNP haplotyping, then the whole linked region was resequenced. The result is unusually clean for a Mendelian disease: *"Within the conserved haplotype, we identified a single heterozygous mutation c.1150G>A (p.E384K) in T-cell intracellular antigen-1 (TIA1) in all WDM patients investigated (n = 43)"* [PMID: 23348830](https://pubmed.ncbi.nlm.nih.gov/23348830/). The same paper dates the allele: *"the age of the TIA1 founder mutation was calculated to approximately 1,050 years, which coincides with the epoch of early seafaring across the Baltic Sea"*, and states that *"All WDM patients are of Swedish or Finnish descent and share a rare chromosome 2p13 haplotype."* The independent Finnish study narrowed the haplotype to under 806 kb and found *"only 1 segregating coding mutation, c.1362 G>A (p.E384K) in the RNA-binding protein TIA1, a key component of stress granules"* [PMID: 23401021](https://pubmed.ncbi.nlm.nih.gov/23401021/).

UniProt P31483-1 (386 aa) places residue 384 inside the C-terminal prion-like Q-rich low-complexity domain. The domain map is RRM1 7-83, RRM2 106-184, RRM3 214-286, and a disordered C-terminal region 354-386 within the 292-386 low-complexity domain. The transcript discrepancy matters for curation: c.1150G>A is the MANE Select NM_022173.4 numbering used by ClinVar (record 41480), c.1362G>A is the longer reference used in the Finnish and Spanish literature, and both encode p.Glu384Lys.

{{figure:plot_1.png|caption=TIA1 domain architecture (386 aa) showing the three RNA recognition motifs and the C-terminal prion-like low-complexity domain, with the WDM founder variant p.Glu384Lys, the ALS26 variants p.Pro362Leu and p.Ala381Thr and the digenic modifier p.Asn357Ser marked by position, alongside the phenotype frequencies reported for the 24-patient TIA1/SQSTM1 digenic cohort.}}

### <i class="fa-solid fa-chart-column"></i> Population genetics: 11-fold Finnish enrichment, zero homozygotes, no haploinsufficiency

gnomAD v4 exomes carry c.1150G>A (rs747068278, chr2:70212730 C>T, GRCh38) at 10/53,408 Finnish alleles (AF 1.872e-4, 95% CI 9.627e-5 to 3.321e-4) against 19/1,110,168 non-Finnish European alleles (AF 1.711e-5). Fisher exact two-sided p = 3.707e-07, odds ratio 10.9. The allele count is 0 in AFR, AMR, SAS, EAS and ASJ. Genomes add 3/152,222. There are **zero homozygotes in 1,461,720 exomes**, which is the Hardy-Weinberg expectation (0.19 expected in a 5.5M population) rather than evidence of lethality: homozygous WDM patients exist and have earlier onset with proximal involvement.

TIA1 is loss-of-function constrained (pLI 0.982, LOEUF 0.495, oe_lof 0.349 from 23 observed against 65.85 expected, LoF Z 4.48, missense Z 2.085, synonymous Z 0.115), so haploinsufficiency is not the disease mechanism. The constraint exists for reasons unrelated to WDM, since no truncating TIA1 allele has ever been classified pathogenic.

| Population | Allele count | Total alleles | Allele frequency |
|---|---|---|---|
| Finnish (FIN) | 10 | 53,408 | 1.872e-4 |
| Non-Finnish European (NFE) | 19 | 1,110,168 | 1.711e-5 |
| Remaining | 3 | 60,304 | 4.98e-5 |
| African, American, South Asian, East Asian, Ashkenazi | 0 | combined | 0 |

{{figure:plot_2.png|caption=Finnish and Scandinavian enrichment of the TIA1 p.Glu384Lys founder allele in gnomAD v4 exomes, with the derived carrier frequency compared against the Orphanet, NORD and OMIM prevalence figures reported for Sweden.}}

### <i class="fa-solid fa-scale-balanced"></i> Carrier burden reconciles with national prevalence; the Swedish figures are regional

The Finnish allele frequency gives a heterozygote frequency of 3.744e-4, or 1 in 2,671 (95% CI 1 in 1,506 to 1 in 5,194). Scaling by the fraction of the population at or above the mean onset age of 47 years (0.47) and assuming 90% penetrance in that stratum predicts a clinical point prevalence of 1.58e-4, or **1 in 6,314**. Orphanet and the 2026 review report 1 in 10,000 for Finland and mid-eastern Sweden, which is 0.63 times the predicted figure. The NORD Swedish figure of 1 in 1,000 is 6.3-fold higher and the OMIM note of 1 in 100 in some local Nordic areas is 63-fold higher. Those higher numbers describe parishes and districts where the founder haplotype concentrates, not national rates, and should be recorded as regional estimates.

Welander's 1957 homozygote pedigree [PMID: 13469174](https://pubmed.ncbi.nlm.nih.gov/13469174/) had both parents affected and 7 of 16 children with distal myopathy, against the 0.75 expected for a heterozygote by heterozygote cross (exact binomial two-sided p = 0.0075, observed proportion 0.44, 95% CI 0.22-0.67). The deficit is what age censoring produces: the children were examined decades before the mean onset age of 47, so unaffected status at examination does not mean non-carrier status. That pedigree remains the only primary description of the homozygous phenotype.

### <i class="fa-solid fa-microscope"></i> Natural history: finger extensors first in 89.2%, preclinical calf degeneration, no cardiac disease

Welander's founding series of 249 affected individuals in 72 Swedish pedigrees gave a mean onset of 47 years with a range of 20-77 years, and weakness or wasting of the small hand muscles as the first manifestation in **222/249 = 89.2%** (Jeffreys 95% CI 0.848-0.926) [PMID: 14894174](https://pubmed.ncbi.nlm.nih.gov/14894174/). The 1998 review states the spread pattern: *"The onset of symptoms is in the hands and gradually distal muscles of the lower extremities are involved. The most-affected muscles are the long extensors of the hands and feet"* [PMID: 9608565](https://pubmed.ncbi.nlm.nih.gov/9608565/). The same review records the cardiac result as an absolute: *"There is never any cardiac involvement in Welander distal myopathy."* That is the main reason life expectancy is normal in heterozygotes, and it separates WDM from the myofibrillar myopathies and from VCP multisystem proteinopathy.

Lower limb MRI in 7 Swedish patients [PMID: 8173352](https://pubmed.ncbi.nlm.nih.gov/8173352/) showed posterior calf compartment involvement in 7/7 (Jeffreys CI 0.71-1.00), anterior compartment in 3/7 (CI 0.14-0.77) and proximal leg involvement in 0/7 (CI 0.00-0.29). Vastus lateralis biopsy was normal in 7/7 while tibialis anterior and soleus were abnormal in 7/7. **Soleus degeneration is therefore present without clinical posterior compartment weakness**, which makes quantitative calf MRI a candidate preclinical progression marker. A Finnish MRI series of 11 patients added hamstring and hip adductor involvement that the Swedish series did not see [PMID: 15242415](https://pubmed.ncbi.nlm.nih.gov/15242415/); since both populations carry the same founder haplotype, the difference is most likely disease duration and imaging sensitivity.

Muscle pathology is rimmed vacuoles that correspond ultrastructurally to autophagic vacuoles, with 15-21 nm tubulofilamentous inclusions in sarcoplasm and in myonuclei: *"Histopathological findings in muscle biopsies are mainly of myopathic type and include rimmed vacuoles which correspond to autophagic vacuoles on the ultrastructural level"* [PMID: 9608565](https://pubmed.ncbi.nlm.nih.gov/9608565/), with supporting ultrastructure in [PMID: 1650819](https://pubmed.ncbi.nlm.nih.gov/1650819/) and [PMID: 1656692](https://pubmed.ncbi.nlm.nih.gov/1656692/). Inflammatory infiltrate was absent in 0/5 patients, which separates WDM from inclusion body myositis. CK is normal or mildly raised.

{{figure:plot_3.png|caption=Pooled WDM feature frequencies with Jeffreys 95% confidence intervals across six primary clinical series, the reconciliation of the gnomAD Finnish carrier burden against the reported prevalence figures, and segregation in the 1957 homozygote pedigree (7 of 16 children affected against 0.75 expected, exact binomial p = 0.0075).}}

### <i class="fa-solid fa-brain"></i> A sensory neuropathy in 11 of 11 patients, absent from every ontology annotation

Quantitative sensory testing in 11 WDM patients against age-matched post-polio paretic controls found impaired thermal sensibility in **11/11** (Jeffreys 95% CI 0.80-1.00) and impairment of at least one further modality in 9/11 (CI 0.53-0.96). The warm-cold difference limen in the feet was abnormal in 9/11 and the vibratory threshold raised in 6/11 (CI 0.27-0.80). The authors conclude: *"It is concluded that sensibility impairment is present in Welander's myopathy indicating a peripheral sensory neuropathy involving both unmyelinated (C-fibers) and myelinated fibers"* [PMID: 3681336](https://pubmed.ncbi.nlm.nih.gov/3681336/).

Sural nerve biopsy in 5 patients showed reduced myelinated fibre density with increased mean fibre area and diameter, from selective loss of small-diameter A-delta fibres [PMID: 2746292](https://pubmed.ncbi.nlm.nih.gov/2746292/). In 9 patients with early symptoms, distal sensory disturbance most prominent for temperature was present in 9/9 alongside myopathic EMG in tibialis anterior and extensor digitorum communis [PMID: 1652622](https://pubmed.ncbi.nlm.nih.gov/1652622/). Autonomic testing in 9 patients found normal vagal and sympathetic function [PMID: 3687377](https://pubmed.ncbi.nlm.nih.gov/3687377/), so the deficit is sensory and not autonomic. The 1998 review summarises the convergent evidence: *"A neurogenic component in Welander distal myopathy has been suggested, on the grounds of a sensory dysfunction, neuropathic findings on neurophysiology and muscle biopsy and a decrease of A-delta nerve fibres on sural nerve biopsy"* [PMID: 9608565](https://pubmed.ncbi.nlm.nih.gov/9608565/).

A 2025 review places TIA1 with the other myopathy-neuropathy overlap genes: *"More recently, genes involved in multisystemic proteinopathies, such as VCP, MATR3, SQTMS1 and TIA1, have also been associated with various combinations of nerve, brain, muscle, and bone diseases"* [PMID: 41313053](https://pubmed.ncbi.nlm.nih.gov/41313053/). The HPO annotation set for OMIM:604454 holds 9 terms and none of them is sensory. The terms that belong there are HP:0010829 impaired temperature sensation, HP:0002936 distal sensory impairment, HP:0002495 impaired vibratory sensation, HP:0003474 somatic sensory dysfunction, HP:0003380 decreased number of peripheral myelinated nerve fibers and HP:0007249 sensory neuropathy.

### <i class="fa-solid fa-flask"></i> The mechanism: a charge change, and a biophysical result that points the wrong way

In HeLa cells, mutant TIA1 produced a mild increase in stress granule abundance and slower average fluorescence recovery after photobleaching [PMID: 23401021](https://pubmed.ncbi.nlm.nih.gov/23401021/). Targeted mutagenesis across position 384 established that the identity of the substituted residue is what matters: *"the inclusion of a single lysine is necessary and sufficient to alter SGs dynamics"*, with granule formation taking about 1 h and disassembly about 3 h after removal of the oxidising agent [PMID: 35269506](https://pubmed.ncbi.nlm.nih.gov/35269506/). The defect is conditional on stress context: *"our findings reveal a distinct yet conserved pattern in the dynamics of TIA1-dependent SG formation and clearance, influenced by the specific type of stressor and modulated by eIF2α Ser35 phosphorylation"* [PMID: 41007432](https://pubmed.ncbi.nlm.nih.gov/41007432/). It extends to P-bodies under concurrent nucleolar stress [PMID: 40735695](https://pubmed.ncbi.nlm.nih.gov/40735695/).

The biophysics gives a result that rules out the simple aggregation model. NMR, molecular dynamics and three-dimensional electron crystallography found that *"the WDM mutation E384K attenuated the sticky properties, whereas the ALS mutations P362L and A381T enhanced the self-assembly by inducing β-sheet interactions and highly condensed assembly, respectively"* [PMID: 36112647](https://pubmed.ncbi.nlm.nih.gov/36112647/). The same paper reports that *"NMR analysis indicated that the dynamic structures of the PLD are synergistically determined by the physicochemical properties of amino acids in units of five residues."* **E384K makes the domain less sticky while the ALS variants make it more sticky.** WDM pathogenesis cannot be "more aggregation".

The sequence analysis performed in this investigation explains why. The prion-like domain, residues 292-386 (n = 95), is 31.6% Q+N, 36.8% G+S+P+A, 15.8% aromatic (F/W/Y) and contains exactly two charged residues: Arg379 and Glu384. Net charge is 0 and the fraction of charged residues is 0.021. Mouse Tia1 (P52912) carries the identical pair at the identical positions. The paralogue TIAL1 (Q01085) has two acidic residues in the corresponding region at unrelated positions, Asp289 and Asp334. p.Glu384Lys removes the single acidic residue and adds a positive one, shifting the domain net charge from 0 to +2 (NCPR 0 to +0.021) and leaving Lys384 immediately adjacent to Tyr383. Arg379 and Glu384 are **separated by exactly five residues**, which matches the five-residue physicochemical unit the NMR work identified, and they are the only charges available to that unit.

The three other prion-like-domain variants are charge-neutral: p.Asn357Ser, p.Pro362Leu and p.Ala381Thr each change the net charge by 0, the NCPR by 0 and the fraction of charged residues by 0. Kappa (Das-Pappu charge blockiness) is not reportable here: at a fraction of charged residues of 0.021 the maximally segregated reference sequence is degenerate and the computation returned 4.0 for wild type, outside the nominal 0-1 range. The explicit charged-residue inventory is reported instead.

Targeted mutagenesis at 384 with negative, positive and uncharged residues independently supports charge identity as the governing variable: *"Herein, we have analysed cellular and molecular aspects by targeting mutagenesis to position 384 to understand its molecular grammar in an amino acid/proteinogenic-dependent or -independent manner under oxidative stress"*, and *"The observations suggest differential, even opposing, behaviours between TIA1 and TIAR in the presence of specific amino acids with negative and positive charges, and also uncharged acids, at equivalent positions of TIA1 and TIAR, respectively"* [PMID: 39682710](https://pubmed.ncbi.nlm.nih.gov/39682710/). TIA1 and TIAR behaving in opposing ways with the same charge at equivalent positions is what the differing charged-residue inventories predict.

{{figure:plot_4.png|caption=Conservation of the TIA1 C-terminus across orthologues, with the charge, aromaticity and charge-patterning of the WDM founder variant p.Glu384Lys compared against the ALS variants p.Pro362Leu and p.Ala381Thr and the digenic modifier p.Asn357Ser. The founder variant is the only one of the four that changes the net charge of the prion-like domain.}}

{{figure:plot_5.png|caption=Charged-residue inventory of the TIA1 prion-like domain (residues 292-386) in human, mouse and the TIAL1 paralogue, with a residue-level map of the C-terminus before and after p.Glu384Lys. Human and mouse TIA1 carry exactly two charged residues, Arg379 and Glu384, five residues apart; TIAL1 carries Asp289 and Asp334 at unrelated positions.}}

### <i class="fa-solid fa-dna"></i> The mammal-specific motif, and why no model organism can host the mutation

The C-terminal nonapeptide Tyr378-Arg379-Val380-Ala381-Gly382-Tyr383-Glu384-Thr385-Gln386 (**YRVAGYETQ**) is present in human and mouse TIA1 and absent from zebrafish tia1 (Q6NY99), *Drosophila* Rox8 (Q9VXS8), *C. elegans* tiar-1 (Q9XVU8) and from the human paralogue TIAL1. **No invertebrate or fish can host an orthologous E384K knock-in.** This is the structural reason the model gap exists, and it is consistent with the registry searches: IMPC returns 0 genotype-phenotype records for Tia1, the Alliance of Genome Resources returns 0 models for HGNC:11802, Cellosaurus holds no E384K line, and OMIA has no TIA1 phene in any animal species. The available mouse is a null (MGI:107914, allele Tia1^tm1Andp MGI:3037091) with reduced postnatal survival and immune dysfunction, in which TIA-1 acts as a translational silencer of TNF-alpha [PMID: 10921895](https://pubmed.ncbi.nlm.nih.gov/10921895/). That models loss of function, which is not the WDM mechanism.

### <i class="fa-solid fa-database"></i> ClinVar: 376 records, one pathogenic sequence variant, 14-fold clustering in the prion-like domain

A full enumeration of ClinVar for TIA1 via NCBI E-utilities returned **376 records** (323 SNVs, 19 duplications, 17 deletions, 6 microsatellites, 9 copy-number calls). Germline classification totals: Uncertain significance 167, Likely benign 133, Benign 34, Benign/Likely benign 10, Conflicting 5, Pathogenic 5, Likely pathogenic 1, Pathogenic/Likely pathogenic 1, no classification 20.

Only one sequence-level variant reaches a pathogenic classification with assertion criteria and multiple concordant submitters: NM_022173.4(TIA1):c.1150G>A (p.Glu384Lys), classified Pathogenic/Likely pathogenic, review status "criteria provided, multiple submitters, no conflicts". The other 5 records labelled Pathogenic are multi-megabase chromosome 2 copy-number events that merely span TIA1 (GRCh37 2p25.3-q37.3; 2p25.1-q13 chr2:11,504,318-111,365,996 x1; 2p16.1-11.2 chr2:58,279,519-83,586,962 x3) and carry no TIA1-specific evidence. **Zero truncating TIA1 variants carry a pathogenic classification (0/376).** The five Conflicting records are c.474+15_474+17dup, c.283A>T p.Thr95Ser, c.1006G>A p.Gly336Ser, c.1085C>T p.Pro362Leu and c.1070A>G p.Asn357Ser.

The domain enrichment test used 132 ClinVar missense variants parsed to a residue position on NP_071505.2 (357 of 358 HGVS titles use MANE transcript NM_022173) against a background of 492 gnomAD v4 TIA1 missense variants retrieved by GraphQL and mapped to the same coordinates. The 5 disease-associated missense variants (P/LP plus Conflicting) fall 4 in the prion-like domain (N357S, P362L, G336S, E384K) and 1 elsewhere (T95S). The gnomAD background places 108/492 (22.0%) in the domain.

| Comparison | Disease-associated in PLD | Background in PLD | Test | Result |
|---|---|---|---|---|
| ClinVar P/LP + Conflicting vs gnomAD missense | 4/5 (80%) | 108/492 (22.0%) | Fisher exact, one-sided | OR = 14.22, p = 0.0102 |
| ClinVar P/LP + Conflicting vs protein length | 4/5 (80%) | 95/386 residues (24.6%) | Exact binomial | p = 0.0147 |

The prion-like domain is 24.6% of the protein and holds 80% of the clinically flagged missense variants while holding 22% of population missense variation. Clinical signal tracks the low-complexity domain, not the three RNA-recognition motifs where the conserved fold sits.

<i class="fa-solid fa-triangle-exclamation"></i> With only 5 disease-associated variants the confidence interval on the odds ratio is very wide, and ClinVar submission is ascertainment-biased toward residues the literature has already implicated. The test shows that clinical submissions concentrate in the prion-like domain. It does not independently prove that prion-like domain variants are more damaging.

The interpretive consequence is direct: 167 of 376 records are VUS against 177 benign or likely benign calls, so roughly half of all non-benign TIA1 calls returned by a multi-gene panel are uninterpretable. Three of the five Conflicting variants sit in the prion-like domain where functional prediction is weakest. A prion-like-domain missense call in a patient without the founder haplotype should not be reported as causal on position alone.

{{figure:plot_6.png|caption=Identity of all non-benign TIA1 ClinVar variants across 376 records, with a lollipop plot of the ClinVar missense spectrum mapped onto the TIA1 domain structure against the 492-variant gnomAD v4 missense background. Disease-associated missense variants cluster in the prion-like domain at Fisher one-sided OR = 14.22, p = 0.0102.}}

### <i class="fa-solid fa-scale-balanced"></i> A digenic phenocopy that reaches the same endpoint from a different genotype

Twenty-four patients carrying TIA1 p.Asn357Ser plus an SQSTM1 variant (p.Pro392Leu in 71%) form a separate condition with a closely matching clinical picture: *"These twenty-four patients (75% males) had late-onset (52,6 ± 10,1 years), mainly asymmetric, distal ankle and hand finger extension weakness (75%), mild CK elevation (82.4%) and myopathic EMG"* [PMID: 39142003](https://pubmed.ncbi.nlm.nih.gov/39142003/). Biopsy showed rimmed vacuoles in 44.4%, myofibrillar disorganisation in 16.7% and both in 38.9%, with p62/TDP-43 aggregates. The same paper reports N357S in 11 of 414 (2.7%) of a Pitié-Salpêtrière distal myopathy panel cohort and concludes: *"We confirm an increased burden of the TIA1 p.Asn357Ser variant in distal myopathy patients which could act as a genetic modifier."* Two unrelated Spanish patients with the same digenic genotype had sixth-decade onset, mildly elevated CK, distal leg fatty replacement on MRI and rimmed vacuoles [PMID: 38016875](https://pubmed.ncbi.nlm.nih.gov/38016875/), which states the distinction with the founder disease explicitly: *"Welander distal myopathy typically manifests in late adulthood and is caused by the founder TIA1 c.1150G>A (p.Glu384Lys) variant in families of Swedish and Finnish descent. Recently, a similar phenotype has been attributed to the digenic inheritance of TIA1 c.1070A>G (p.Asn357Ser) and SQSTM1 c.1175C>T (p.Pro392Leu) variants."*

Mechanistically the modifier works in the opposite direction from the founder allele: *"the TIA1-N357S variant significantly enhances liquid-liquid-phase separation in vitro and impairs SG dynamics in living cells"*, and *"Synergistic expression of the TIA1-N357S variant and a SQSTM1-A390X mutation in myoblasts leads to impaired SG clearance and myotoxicity relative to control myoblasts"* [PMID: 29457785](https://pubmed.ncbi.nlm.nih.gov/29457785/). Population data separate the two alleles sharply: N357S has gnomAD v4 exome AF 7.37e-3 with 70 homozygotes and a ClinVar classification of Conflicting, while E384K has AF 2.19e-5, no homozygotes and a Pathogenic/Likely pathogenic classification with no conflicts.

| Feature | WDM founder allele | TIA1/SQSTM1 digenic |
|---|---|---|
| TIA1 variant | p.Glu384Lys (c.1150G>A) | p.Asn357Ser (c.1070A>G) |
| Second gene required | none | SQSTM1 (p.Pro392Leu in 71%) |
| gnomAD v4 exome AF | 2.19e-5 | 7.37e-3 |
| gnomAD homozygotes | 0 | 70 |
| ClinVar classification | Pathogenic/Likely pathogenic | Conflicting |
| Effect on phase separation | attenuates PLD stickiness | enhances LLPS |
| Mean onset | 47 y (n = 249) | 52.6 ± 10.1 y (n = 24) |
| Sex ratio | never reported | 75% male |
| Ancestry | Swedish, Finnish | French, Spanish, unrestricted |

<i class="fa-solid fa-triangle-exclamation"></i> The 75% male figure belongs to the digenic cohort. No WDM cohort has ever reported a sex ratio (checked [PMID: 14894174](https://pubmed.ncbi.nlm.nih.gov/14894174/), 9608565, 10482271, 12117477, 23401021, 23348830, 42505411), so importing it into a WDM entry would be a misattribution.

### <i class="fa-solid fa-circle-question"></i> Pleiotropy: the same allele gives ALS in the same family, and no granule phenotype in beta cells

A two-generation family carrying the founder allele shows that tissue selection is not determined by the TIA1 genotype: *"We describe the first case of a two-generation family with the founder E384K TIA1 mutation demonstrating phenotypic variability; the mother manifested as Welander myopathy, whereas 2 daughters manifested as ALS"* [PMID: 39163160](https://pubmed.ncbi.nlm.nih.gov/39163160/). The same paper places the gene in context: *"Different pathogenic variants in the TIA1 gene, distinct from the founder 1, have recently been associated with frontotemporal dementia and amyotrophic lateral sclerosis (ALS), suggesting that TIA1-related disorders belong to the group of multisystem proteinopathies."* The precedent and the explanatory framework come from SQSTM1, where *"identical mutations in the autophagic adaptor SQSTM1 can cause varied penetrance of 4 distinct phenotypes: amyotrophic lateral sclerosis (ALS), frontotemporal dementia, Paget's disease of the bone, and distal myopathy"* [PMID: 29457785](https://pubmed.ncbi.nlm.nih.gov/29457785/).

Prime-edited homozygous E384K EndoC-betaH1 human beta cells give the single most informative negative result in the dataset. They show dedifferentiation with raised MYC, reduced GLP1R mRNA, a proinsulin-to-insulin processing defect and reduced insulin content and release, but *"The E384K TIA1 mutation did not affect high glucose + palmitate-induced stress granule formation and cell death. Instead, the mutated cells respired and proliferated faster than wild-type cells"* [PMID: 41786146](https://pubmed.ncbi.nlm.nih.gov/41786146/). **Granule dysfunction is therefore not the universal proximal effector of this allele.** The same paper reports the only pharmacological reversal of any E384K cellular phenotype: *"Long-term treatment of TIA1-mutated cells with the GLP-1R agonist liraglutide restored insulin production and reversed beta cell dedifferentiation."* The pathway rescued is not the granule pathway proposed to drive the myopathy, and glucose metabolism has never been assessed in a WDM cohort.

### <i class="fa-solid fa-circle-xmark"></i> The translational pipeline is empty at every stage

ClinicalTrials.gov API v2 returns 0 studies for the condition "Welander distal myopathy". Searching "Welander" alone returns only Kugelberg-Welander spinal muscular atrophy records (NCT02831296, NCT02941328), and "TIA1" returns only oncology and ALS-fibroblast studies. The EU Clinical Trials Register has no WDM entry. There is no published WDM functional outcome measure and no WDM quality-of-life instrument. The 2026 review names the binding constraint: *"the scarcity of reliable disease models not only limits the exploration of the molecular basis of the disease but also the development of effective treatments"*, and *"many aspects of the disease, such as the underlying molecular mechanisms and factors driving phenotypic variability, remain unknown"* [PMID: 42505411](https://pubmed.ncbi.nlm.nih.gov/42505411/). The comparator distal myopathy, GNE myopathy, has at least nine registered trials including completed phase 3 studies.

Management is symptomatic and every element of it is borrowed. The closest disease with a stated exercise position is sporadic inclusion body myositis, which shares rimmed vacuoles, asymmetric distal weakness and sixth-decade onset: *"the best therapeutic approach to slow down the rapidity of progression of the disease is to maintain muscle exercise with the help of the physiotherapists"*, with immunosuppression ineffective and one that *"even may worsen the handicap"* [PMID: 24128435](https://pubmed.ncbi.nlm.nih.gov/24128435/). The nearest outcome-measure precedent is the GNE myopathy prospective natural history study, 24 patients over 12 months: *"Summed manual muscle testing of 17 muscles, grip power, and percent force vital capacity (%FVC) were significantly reduced (p<0.05), and scores for 6-min walk test and gross motor function measure were decreased (p<0.1) after one year"* [PMID: 24656604](https://pubmed.ncbi.nlm.nih.gov/24656604/). Grip power is the measure most likely to transfer to WDM, where hand extensors are affected first in 222/249 patients.

The exercise question has bounds but no answer. The Cochrane review of strength and aerobic training in muscle disease covers 14 randomised trials and 428 participants, finds strength training alone may have little or no effect, rates certainty low to very low, and includes no distal myopathy or inclusion body myositis trial [PMID: 31808555](https://pubmed.ncbi.nlm.nih.gov/31808555/). In sporadic IBM a blood-flow-restriction randomised trial (n = 22) found controls losing 9.2% of leg strength against a 0.9% gain with the intervention (p = 0.026), with IBMFRS favouring the intervention (p = 0.018) [PMID: 29775118](https://pubmed.ncbi.nlm.nih.gov/29775118/). A harm signal exists in dysferlinopathy: higher teenage exercise associated with onset at 20.2-20.6 years against 24.8 years, hazard ratio about 1.55 [PMID: 29378789](https://pubmed.ncbi.nlm.nih.gov/29378789/). Arimoclomol failed its primary endpoint in sporadic IBM [PMID: 37739573](https://pubmed.ncbi.nlm.nih.gov/37739573/), which removes the nearest proteostasis-directed precedent. <i class="fa-solid fa-triangle-exclamation"></i> The WDM mechanism is stress-induced granule dysfunction, muscle contraction generates oxidative stress, and oxidative stress is what triggers the abnormal granule behaviour in every published E384K cell assay. Whether exercise is protective or aggravating in E384K muscle is untested in any system.

### <i class="fa-solid fa-magnifying-glass"></i> Diagnostics: 46 registered tests, 4 of them single-gene, and a correction

The NCBI Genetic Testing Registry holds **46 tests covering TIA1** across at least 14 laboratories, and 12 registered under the Welander distal myopathy condition (MedGen C1861456). By indication, "distal myopathy" returns 207 tests, GNE 169 and DMD 312, so WDM is roughly 6% of the distal myopathy testing market, consistent with a geographically restricted founder disease. All 46 are of test type "Clinical". Stated purposes: Diagnosis alone 33, Diagnosis plus Mutation Confirmation 8, Diagnosis plus Pre-symptomatic plus Therapeutic management 2, and one each of three further combinations.

<i class="fa-solid fa-triangle-exclamation"></i> **A correction to an earlier result in this investigation.** Finding 16 stated that all 46 tests are panels or exomes and that zero single-gene TIA1 tests are registered. That was wrong. The GTR esummary `genes` and `labname` fields returned empty, so the automated panel-size computation produced a count of 0 and the single-gene tests were missed. Four single-gene TIA1 tests exist: CeGaT single-gene TIA1 (GTR 524082), CGC Genetics/Unilabs TIA1 sequencing (608545), Intergen TIA1 postnatal sequencing (579765) and **Intergen TIA1 prenatal sequencing (579496)**. The error is recorded here rather than silently removed, because the corrected fact changes the diagnostic recommendation from aspirational to actionable: the targeted-first strategy that the founder genetics implies is in fact orderable, including prenatally.

Named panels containing TIA1 include Mayo Clinic Laboratories Distal Weakness (604100), Neuromuscular (603984), FTD and ALS (603728), Muscular Dystrophy (568263) and Motor Neuron Disease (568254); Labcorp Genetics Invitae Comprehensive Myopathy (551743) and Neuromuscular Disorders (551683); Athena Diagnostics Distal Myopathy Advanced Sequencing Evaluation (552483); PreventionGenetics Comprehensive Neuromuscular (552444); CeGaT Congenital and Distal Myopathies (522465, 522468); Johns Hopkins NeuromuscularZoom (570574); Centogene CentoNeuro (597616); Baylor Genetics Neuromuscular Disorders (613312); Amsterdam UMC NGS Muscle disorders (615155); Mendelics (604254, 604163); and CGPP-IBMC exome-based panels (619668, 619662, 619684). TIA1 appears on two distinct panel families, distal myopathy and muscular dystrophy on one side and motor neuron disease, ALS and FTD on the other, which matches the dual disease annotation and the multisystem proteinopathy classification. A patient tested on an ALS or FTD panel can receive the WDM founder allele as an incidental result in a different clinical context, which is a real scenario given the family in [PMID: 39163160](https://pubmed.ncbi.nlm.nih.gov/39163160/).

No GeneReviews chapter exists for WDM. The disease appears in the differential diagnosis tables of the GNE Myopathy (NBK1262), Laing Distal Myopathy (NBK1433) and Dysferlinopathy (NBK1303) chapters, all citing [PMID: 23401021](https://pubmed.ncbi.nlm.nih.gov/23401021/). The 165th ENMC International Workshop on distal myopathies published decision trees that place geographic origin at the first node, so founder-variant testing precedes broad sequencing in Finnish and Swedish patients [PMID: 19477645](https://pubmed.ncbi.nlm.nih.gov/19477645/). TIA1 is not on the ACMG secondary findings list v3.2 (81 genes) [PMID: 37347242](https://pubmed.ncbi.nlm.nih.gov/37347242/), so WDM is never returned as an incidental finding from exome sequencing done for another indication. LOINC codes: total creatine kinase in serum or plasma 2157-6 (CPT 82550); electromyography panel 98716-4; legacy electromyogram study 18749-2; nerve conduction study panel 29755-6.

{{figure:plot_7.png|caption=NCBI Genetic Testing Registry coverage of TIA1 and Welander distal myopathy: 46 registered clinical tests covering the gene against 12 registered under the Welander indication, 207 for distal myopathy generally, 169 for GNE and 312 for DMD, broken down by stated test purpose.}}

### <i class="fa-solid fa-circle-xmark"></i> No environmental factor, and 217 chemical interactions that all belong to the laboratory

The Comparative Toxicogenomics Database bulk file CTD_chem_gene_ixns (build 24 November 2026) holds **217 curated records for NCBI Gene 7072**, covering 144 unique chemicals and 138 PMIDs (*Homo sapiens* 109 records / 83 chemicals, mouse 42, rat 34, zebrafish 12). Top chemicals: sodium arsenite 15, bisphenol A 8, valproic acid 6, pentanoic acids 5, then acetaminophen, bisphenol S, cadmium chloride, cycloheximide, ozone, putrescine, trichostatin A and vinclozolin at 3 each. Interaction actions: decreases expression 106, affects cotreatment 49, increases expression 45, increases abundance 24, affects binding 16, affects localization 16, affects expression 14, decreases reaction 13, increases oxidation 11, increases reaction 10, affects splicing 3. Arsenite and arsenic account for 21 rows, including sodium arsenite affecting TIA1 protein localisation [PMID: 16951406](https://pubmed.ncbi.nlm.nih.gov/16951406/) and arsenite promoting G3BP1 binding to TIA1 [PMID: 32406909](https://pubmed.ncbi.nlm.nih.gov/32406909/). Air pollutants, ozone and acrolein increase oxidation of TIA1 messenger RNA [PMID: 32699268](https://pubmed.ncbi.nlm.nih.gov/32699268/). There is no statin record and no tobacco or nicotine record.

Every one of those 217 records describes a laboratory manipulation of the protein or its transcript. Sodium arsenite (CHEBI:29678) leads the list because it is the standard granule-inducing reagent in essentially every published TIA1 E384K experiment. A knowledge base that imports CTD associations into a disease entry would wrongly annotate WDM with bisphenol A and valproic acid. Three Europe PMC searches combining WDM with statin, exercise, exertion, rhabdomyolysis, alcohol, smoking, trauma, hyperthermia, risk factor, environmental and modifier terms (4, 64 and 178 hits) returned **zero clinical reports of any exposure modifying WDM onset, severity or progression**. The only related claim is in vitro speculation that repeated exposure to diverse stressors may accelerate the WDM phenotype, supported by *"Collectively, these observations support the idea that TIA1 E384K-associated SG dysregulation plays a role in WDM and ALS pathogenesis and underscores the importance of multiple stress contexts in disease progression"* [PMID: 41007432](https://pubmed.ncbi.nlm.nih.gov/41007432/), with no patient data behind it.

No de novo occurrence is reported and all patients carry the single founder haplotype: *"no evidence supports recurrent de novo mutation as an underlying mechanism"* [PMID: 42505411](https://pubmed.ncbi.nlm.nih.gov/42505411/). Germline mosaicism is not reported. Anticipation has never been addressed in any WDM paper. Consanguinity is not a factor in a dominant founder disease; the homozygotes that exist arise from affected by affected matings, documented in [PMID: 13469174](https://pubmed.ncbi.nlm.nih.gov/13469174/) and in a patient homozygous for the WDM core haplotype with hand weakness from about age 30 and marked distal and proximal leg weakness at 45 [PMID: 10482271](https://pubmed.ncbi.nlm.nih.gov/10482271/).

---

## Mechanistic model and interpretation

The causal chain runs from a germline substitution to foot drop in nine steps, with four branch points. Steps 1 to 3 are demonstrated biophysics. Steps 5 to 9 are demonstrated human pathology and clinical observation. The link from step 4 to step 5, from altered granule dynamics in culture to muscle fibre loss in vivo, has never been shown in muscle and is drawn dashed below.

```dot
digraph wdm {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "1. TIA1 c.1150G>A\np.Glu384Lys\n2p13 founder haplotype" -> "2. Lys384 removes the only\nacidic residue of the PLD\nnet charge 0 to +2";
  "2. Lys384 removes the only\nacidic residue of the PLD\nnet charge 0 to +2" -> "3. PLD self-association\nattenuated\n(opposite to ALS variants)";
  "3. PLD self-association\nattenuated\n(opposite to ALS variants)" -> "4. Abnormal stress granule\nassembly and clearance\n(HeLa, HEK293, myoblasts)";
  "4. Abnormal stress granule\nassembly and clearance\n(HeLa, HEK293, myoblasts)" -> "5. TIA1 and SG proteins\naccumulate beside\nintracellular inclusions" [style=dashed, label="never shown in muscle"];
  "5. TIA1 and SG proteins\naccumulate beside\nintracellular inclusions" -> "6. Autophagy-lysosome\nengagement: rimmed vacuoles,\n15-21 nm tubulofilaments";
  "6. Autophagy-lysosome\nengagement: rimmed vacuoles,\n15-21 nm tubulofilaments" -> "7. Myofibrillar disorganisation,\ntype I fibre change,\nembryonic myosin re-expression";
  "7. Myofibrillar disorganisation,\ntype I fibre change,\nembryonic myosin re-expression" -> "8. Index finger and thumb\nextensor weakness in 89.2%,\nthen TA and toe extensors";
  "8. Index finger and thumb\nextensor weakness in 89.2%,\nthen TA and toe extensors" -> "9. Loss of fine hand function\nand foot drop, no cardiac\nor respiratory involvement";
  "4. Abnormal stress granule\nassembly and clearance\n(HeLa, HEK293, myoblasts)" -> "4a. Altered splicing:\nSMN2 exon 7 inclusion up\n(mild in HEK293)" [style=dashed];
  "6. Autophagy-lysosome\nengagement: rimmed vacuoles,\n15-21 nm tubulofilaments" -> "6b. Digenic phenocopy:\nTIA1 N357S + SQSTM1 P392L\nimpaired granule clearance";
  "1. TIA1 c.1150G>A\np.Glu384Lys\n2p13 founder haplotype" -> "Branch: motor neuron\nALS in 2 daughters,\nmyopathy in the mother";
  "1. TIA1 c.1150G>A\np.Glu384Lys\n2p13 founder haplotype" -> "Branch: beta cell\ndedifferentiation, MYC up,\nNO granule phenotype";
  "1. TIA1 c.1150G>A\np.Glu384Lys\n2p13 founder haplotype" -> "Branch: sural nerve\nA-delta fibre loss,\nthermal deficit 11/11";
  "1. TIA1 c.1150G>A\np.Glu384Lys\n2p13 founder haplotype" -> "Dose branch: homozygotes,\nonset ~30 y, proximal\ninvolvement, faster course";
}
```

The chain reads as a chronic quality-control inefficiency rather than an acute toxicity, which is why the disease takes four to five decades to declare itself. A post-mitotic muscle fibre accumulates the consequences of imperfect granule turnover across a working lifetime. The index finger and thumb extensors are an unusual starting point among distal myopathies, which mostly begin in the anterior or posterior calf, and nothing in the current model explains that regional selectivity.

Three results constrain the model in ways that the published mechanism statements do not.

The **direction** is wrong for a simple aggregation story. E384K attenuates prion-like domain stickiness while P362L and A381T enhance it [PMID: 36112647](https://pubmed.ncbi.nlm.nih.gov/36112647/). A loss of normal condensate regulation, in either direction, is sufficient to derail proteostasis in a long-lived fibre. Two non-exclusive electrostatic consequences follow from the charge analysis, both inferred rather than demonstrated: a di-cationic C-terminal tip generates inter-chain electrostatic repulsion that lowers condensate avidity, and Lys384 placed beside Tyr383 competes for the aromatic contacts that normally drive assembly.

The **cell type** matters more than the allele. Homozygous E384K beta cells have a clear phenotype with no granule abnormality whatsoever [PMID: 41786146](https://pubmed.ncbi.nlm.nih.gov/41786146/), and one family splits into Welander myopathy and ALS on the identical allele [PMID: 39163160](https://pubmed.ncbi.nlm.nih.gov/39163160/). Penetrance is high but expressivity is not fixed, and what selects the tissue is not the TIA1 genotype. For counselling this means a family with the founder allele cannot be told with certainty which tissue will be affected, though myopathy remains by far the most common outcome.

The **endpoint converges** from two genotypes. The founder allele attenuates phase separation; the digenic modifier N357S enhances it; both arrive at persistent granules that are not cleared by selective autophagy [PMID: 29457785](https://pubmed.ncbi.nlm.nih.gov/29457785/). Granule clearance is the rate-limiting step in both conditions.

### Ontology terms for the knowledge base entry

| Ontology | Terms |
|---|---|
| **MONDO** | MONDO:0011466 |
| **HPO (annotated)** | HP:0003805 rimmed vacuoles; HP:0003736 autophagic vacuoles; HP:0100303 muscle fiber cytoplasmatic inclusion bodies; HP:0003458 EMG myopathic abnormalities; HP:0009077 weakness of long finger extensor muscles; HP:0009005 weakness of the intrinsic hand muscles; HP:0003376 steppage gait; HP:0008180 mildly elevated creatine kinase |
| **HPO (proposed additions)** | HP:0010829 impaired temperature sensation; HP:0002936 distal sensory impairment; HP:0002495 impaired vibratory sensation; HP:0003474 somatic sensory dysfunction; HP:0003380 decreased number of peripheral myelinated nerve fibers; HP:0007249 sensory neuropathy |
| **GO biological process** | GO:0010494 cytoplasmic stress granule; GO:0062028 regulation of cytoplasmic stress granule assembly; GO:1903608 protein localization to cytoplasmic stress granule; GO:0000932 P-body; GO:0003729 mRNA binding; GO:0000380 alternative mRNA splicing via spliceosome; GO:0006417 regulation of translation; GO:0016236 macroautophagy; GO:0032984 protein-containing complex disassembly; GO:0032055 negative regulation of translation in response to stress; GO:0006979 response to oxidative stress; GO:0045214 sarcomere organization; GO:0048741 skeletal muscle fiber development; GO:0035613 RNA stem-loop binding |
| **GO cellular component** | GO:0016528 sarcoplasm |
| **CL** | CL:0008002 skeletal muscle fiber; CL:0000189 slow muscle cell; CL:0000190 fast muscle cell; CL:0002212 type II muscle cell; CL:0002214 type IIa; CL:0002215 type IIb; CL:0000594 skeletal muscle satellite cell; CL:0000056 myoblast; CL:0000100 motor neuron; CL:0000101 sensory neuron; CL:2000032 peripheral nervous system neuron; CL:0000169 type B pancreatic cell |
| **UBERON** | UBERON:0001386 extensor digitorum longus; UBERON:0007612 extensor digitorum communis; UBERON:0001388 gastrocnemius; UBERON:0001389 soleus; UBERON:0001385 tibialis anterior; UBERON:0001379 vastus lateralis; UBERON:0002463 hamstring group; UBERON:0001381 semimembranosus; UBERON:0014376 thenar muscle; UBERON:0001502 interosseous muscle of manus; UBERON:0001503 dorsal interosseous of manus; UBERON:0001524 extensor carpi radialis longus; UBERON:0001525 extensor carpi radialis brevis; UBERON:0001667 tibialis posterior; UBERON:0015488 sural nerve; UBERON:0000010 peripheral nervous system; UBERON:0001134 skeletal muscle tissue |
| **NCIT** | C15302 Physical Therapy; C121351 Occupational Therapy; C93300 Assistive Device; C86054 Brace (synonym Orthosis); C15240 Genetic Counseling; C15747 Supportive Care; C154219 Resistance Training; C17708 Physical Activity; C16567 Exercise; C51895 Muscle Biopsy; C38056 Electromyography; C16809 Magnetic Resonance Imaging; C64489 Creatine Kinase Measurement; C1291 Antisense Oligonucleotides; C15238 Gene Therapy; C82239 Liraglutide; C180566 Wheelchair |
| **CHEBI (experimental reagents, not disease exposures)** | CHEBI:29678 sodium arsenite; CHEBI:29866 arsenite(3-); CHEBI:16240 hydrogen peroxide; CHEBI:17924 D-glucitol; CHEBI:9516 thapsigargin; CHEBI:17939 puromycin; CHEBI:27641 cycloheximide; CHEBI:43078 hexane-1,6-diol; CHEBI:15422 ATP; CHEBI:71193 liraglutide |
| **LOINC** | 2157-6 creatine kinase; 98716-4 electromyography panel; 18749-2 electromyogram study; 29755-6 nerve conduction study panel |

Two ontology gaps matter for the entry. UBERON cannot express "posterior compartment of the leg", so the finding that soleus and gastrocnemius degenerate while the patient has no posterior-compartment weakness has to be written muscle by muscle. NCIT has no term for an ankle-foot orthosis and no generic orthotic device class (queries return only the professions Orthotist C205454 and Orthotic Fitter C205500), so the most-used WDM intervention has to be coded as Assistive Device C93300 or Brace C86054. An entry that encodes treatment by NCIT alone would record this disease as having no intervention. There is no UBERON term for myonucleus; sarcoplasm resolves to GO:0016528.

---

## Evidence base

### Primary genetic and founder evidence

[PMID: 23348830](https://pubmed.ncbi.nlm.nih.gov/23348830/) (Klar et al., 2013) is the primary source for the causal variant, the complete segregation in 43 patients, the 2p13 haplotype, the 1,050-year founder age and the restriction to Swedish and Finnish descent. It also reports increased SMN2 exon 7 inclusion in patient muscle and TIA1 with stress granule proteins accumulating adjacent to intracellular inclusions. [PMID: 23401021](https://pubmed.ncbi.nlm.nih.gov/23401021/) (Hackman et al., 2013) independently narrowed the haplotype to under 806 kb, found the same single segregating coding change on alternative transcript numbering, and performed the HeLa FRAP and granule-abundance experiments. The two papers agree on the gene, the residue and the mechanism class, and disagree only on cDNA numbering, which this investigation resolved as a transcript artefact. [PMID: 39163160](https://pubmed.ncbi.nlm.nih.gov/39163160/) confirms the causal gene independently and supplies the within-family ALS/myopathy split.

### Biophysics and the mechanism

[PMID: 36112647](https://pubmed.ncbi.nlm.nih.gov/36112647/) (Sekiyama et al., 2022) is the paper that constrains the model hardest. Its NMR, molecular dynamics and 3D electron crystallography show E384K and the ALS variants acting in opposite directions, and its five-residue physicochemical unit result is what makes the Arg379/Glu384 spacing interpretable. [PMID: 35269506](https://pubmed.ncbi.nlm.nih.gov/35269506/) established that a single lysine at 384 is necessary and sufficient, with formation and disassembly kinetics of about 1 h and 3 h. [PMID: 39682710](https://pubmed.ncbi.nlm.nih.gov/39682710/) extends this to a mutagenesis series at 384 with negative, positive and uncharged residues and reports opposing behaviours between TIA1 and TIAR at equivalent positions, which is the experimental counterpart of the computed charge inventory. [PMID: 41007432](https://pubmed.ncbi.nlm.nih.gov/41007432/) shows the defect is stressor-dependent and modulated by eIF2-alpha Ser35 phosphorylation. [PMID: 40735695](https://pubmed.ncbi.nlm.nih.gov/40735695/) extends it to P-bodies under nucleolar stress. [PMID: 30348840](https://pubmed.ncbi.nlm.nih.gov/30348840/) ranks the downstream consequences in a HEK293 model: granule and proteostasis failure dominate, the SMN2 splicing effect is mild, and mitochondrial dysfunction and autophagy follow.

<i class="fa-solid fa-scale-balanced"></i> [PMID: 41786146](https://pubmed.ncbi.nlm.nih.gov/41786146/) **challenges** the granule-centric model more than any other paper. Homozygous E384K beta cells show dedifferentiation with no granule phenotype, which means granule dysfunction is a tissue-specific effector and not the obligatory proximal consequence of the allele.

### Clinical and natural history

[PMID: 14894174](https://pubmed.ncbi.nlm.nih.gov/14894174/) (Welander, 1951) supplies the 249-patient, 72-pedigree founding series with the mean onset of 47 years and the 89.2% hand-first figure. [PMID: 9608565](https://pubmed.ncbi.nlm.nih.gov/9608565/) (Åhlberg, 1998) is the review that states the spread pattern, the autophagic nature of the rimmed vacuoles and the absence of cardiac involvement. [PMID: 10482271](https://pubmed.ncbi.nlm.nih.gov/10482271/) describes the homozygous haplotype carrier. [PMID: 13469174](https://pubmed.ncbi.nlm.nih.gov/13469174/) is Welander's 1957 homozygote pedigree. [PMID: 8173352](https://pubmed.ncbi.nlm.nih.gov/8173352/) and [PMID: 15242415](https://pubmed.ncbi.nlm.nih.gov/15242415/) are the Swedish and Finnish MRI series. [PMID: 1650819](https://pubmed.ncbi.nlm.nih.gov/1650819/) and [PMID: 1656692](https://pubmed.ncbi.nlm.nih.gov/1656692/) give the ultrastructure and the absence of inflammatory infiltrate. <i class="fa-solid fa-triangle-exclamation"></i> The 1994 and 2004 MRI papers were not retrieved by the literature search tool, which is strongly recency-biased, and were enumerated instead through NCBI E-utilities. They are cited here from the enumeration and their abstracts were not stored, so their quotes are not reproduced.

### Sensory neuropathy

[PMID: 3681336](https://pubmed.ncbi.nlm.nih.gov/3681336/) is the quantitative sensory testing study with the 11/11 thermal result and the explicit conclusion of a peripheral sensory neuropathy involving both unmyelinated C-fibres and myelinated fibres. [PMID: 2746292](https://pubmed.ncbi.nlm.nih.gov/2746292/) is the sural nerve biopsy series showing A-delta fibre loss. [PMID: 1652622](https://pubmed.ncbi.nlm.nih.gov/1652622/) documents sensory disturbance in 9/9 early-symptom patients and argues the neurogenic lesion may precede the myopathic change. [PMID: 3687377](https://pubmed.ncbi.nlm.nih.gov/3687377/) rules out an autonomic component. [PMID: 41313053](https://pubmed.ncbi.nlm.nih.gov/41313053/) classifies TIA1 with VCP, MATR3 and SQSTM1 as a myopathy-neuropathy overlap gene, which is independent support for including the sensory features. <i class="fa-solid fa-triangle-exclamation"></i> All four sensory papers come from a single Stockholm group between 1987 and 1993, before the gene was known, so the patients were clinically rather than molecularly defined.

### Digenic phenocopy and multisystem proteinopathy

[PMID: 39142003](https://pubmed.ncbi.nlm.nih.gov/39142003/) defines the 24-patient digenic cohort with its frequencies and states the modifier interpretation of N357S. [PMID: 29457785](https://pubmed.ncbi.nlm.nih.gov/29457785/) supplies the biophysics (N357S enhances LLPS) and the myoblast co-expression experiment, and gives the SQSTM1 four-phenotype precedent that explains the pleiotropy. [PMID: 38016875](https://pubmed.ncbi.nlm.nih.gov/38016875/) is the two-patient Spanish series that states the monogenic/digenic distinction with exact nomenclature for both. [PMID: 33458580](https://pubmed.ncbi.nlm.nih.gov/33458580/) places TIA1 among the roughly 20 genes causing autosomal dominant distal myopathy and names the digenic TIA1/SQSTM1 mechanism.

### Treatment, models and negative results

[PMID: 42505411](https://pubmed.ncbi.nlm.nih.gov/42505411/) (2026 review) is the source for the model scarcity statement, the absence of a curative treatment, the first-line molecular diagnostic position and the absence of recurrent de novo mutation. [PMID: 10921895](https://pubmed.ncbi.nlm.nih.gov/10921895/) characterises the only available Tia1 mouse, a null in which TIA-1 silences TNF-alpha translation. [PMID: 24128435](https://pubmed.ncbi.nlm.nih.gov/24128435/) is the sporadic IBM exercise position. [PMID: 24656604](https://pubmed.ncbi.nlm.nih.gov/24656604/) supplies the GNE myopathy outcome-measure precedent. [PMID: 31808555](https://pubmed.ncbi.nlm.nih.gov/31808555/), [PMID: 29775118](https://pubmed.ncbi.nlm.nih.gov/29775118/), [PMID: 29378789](https://pubmed.ncbi.nlm.nih.gov/29378789/) and [PMID: 37739573](https://pubmed.ncbi.nlm.nih.gov/37739573/) bound the exercise and proteostasis-therapy questions. [PMID: 38944787](https://pubmed.ncbi.nlm.nih.gov/38944787/) (ASRM 2024) and [PMID: 32524036](https://pubmed.ncbi.nlm.nih.gov/32524036/) (ESHRE) govern preimplantation genetic testing for an adult-onset dominant condition; ASRM holds that testing for conditions that are most often fully penetrant or confer disease predisposition is ethically justifiable and that seriousness judgements are personal ones that differ among patients, and ESHRE excludes variants of uncertain significance and prefers exclusion testing over non-disclosure for late-onset disease.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The causal chain has one undemonstrated link.** Step 4 to step 5, from altered stress granule dynamics to muscle fibre loss in vivo, has never been shown in muscle. Every granule measurement comes from HeLa, HEK293 or myoblast culture under acute sodium arsenite stress, and no animal carries the allele. The beta-cell result is the strongest argument that the chain is incomplete.

<i class="fa-solid fa-triangle-exclamation"></i> **The prion-like domain enrichment rests on 5 variants.** The Fisher one-sided OR of 14.22 (p = 0.0102) comes from 4 of 5 disease-associated missense variants falling in the domain. The confidence interval on that odds ratio is very wide, and ClinVar submission is ascertainment-biased toward residues the literature has already implicated. The result shows where clinical submissions concentrate, not that domain variants are intrinsically more damaging.

<i class="fa-solid fa-triangle-exclamation"></i> **An automated miscount was made and corrected.** Finding 16 reported zero single-gene TIA1 tests because the GTR esummary `genes` and `labname` fields returned empty and the panel-size computation produced a count of 0. Four single-gene tests exist (GTR 524082, 608545, 579765, 579496). The error is recorded rather than removed.

<i class="fa-solid fa-triangle-exclamation"></i> **Two UBERON identifiers used in earlier iterations were wrong.** UBERON:0001388 is gastrocnemius, not soleus (soleus is UBERON:0001389), and UBERON:0001323 is tibial nerve, not sural nerve (sural nerve is UBERON:0015488). Both matter substantively: soleus is the muscle abnormal in 7/7 biopsies without clinical posterior-compartment weakness, and the sural nerve is the tissue with the demonstrated A-delta fibre loss. The corrected identifiers appear in the ontology table above.

<i class="fa-solid fa-triangle-exclamation"></i> **Kappa is not reportable for this domain.** At a fraction of charged residues of 0.021, two charged residues in 95, the maximally segregated reference sequence used by the Das-Pappu kappa calculation is degenerate and the computation returned 4.0 for wild type, outside the nominal 0-1 range. No claim in this report rests on kappa.

<i class="fa-solid fa-triangle-exclamation"></i> **The sensory evidence has a single-group provenance.** All quantitative sensory, sural nerve and autonomic data come from one Stockholm group between 1987 and 1993, with 11, 5 and 9 patients respectively, in clinically rather than molecularly defined cases. No molecularly confirmed WDM cohort has had quantitative sensory testing.

<i class="fa-solid fa-triangle-exclamation"></i> **No WDM cohort has ever reported a sex ratio**, in a disease described in 1951 with 249 affected individuals. The 75% male figure circulating in TIA1 literature belongs to the digenic cohort.

<i class="fa-solid fa-circle-question"></i> Further gaps with no current data: anticipation has never been addressed in any WDM paper; germline mosaicism is not reported; glucose metabolism has never been assessed in a WDM cohort despite the beta-cell result; no WDM quality-of-life instrument or functional outcome measure has been published; the Swedish allele frequency is not directly measured, since gnomAD v4 has no separate Swedish label, so the Finnish figure is a lower bound for the Swedish one; and nothing in the mechanism explains why the long finger extensors are affected first.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Generate a heterozygous Tia1 E384K knock-in mouse.** The YRVAGYETQ motif is present in mouse at the identical positions, so the mouse is the only tractable orthologous host. A plain knock-in may show no phenotype within a mouse lifespan given the four-to-five decade human latency, so the design should layer a stress paradigm on top: treadmill exercise, repeated oxidative challenge or chronic heat stress. The single most informative readout is whether sensory nerve pathology appears before any muscle fibre loss, which would settle whether the neuropathy documented in 11/11 patients is primary.

<i class="fa-solid fa-flask"></i> **Test the charge hypothesis directly with two constructs.** If the mechanism is electrostatic, the charge-neutral substitution p.Glu384Gln should produce a milder granule phenotype than p.Glu384Lys, and the charge-reversal pair p.Arg379Glu with p.Glu384Lys should partly restore wild-type behaviour by returning the domain net charge to 0. The published mutagenesis series at 384 [PMID: 39682710](https://pubmed.ncbi.nlm.nih.gov/39682710/) may already contain the Gln data point.

<i class="fa-solid fa-arrow-right"></i> **Add six sensory terms to the HPO annotation for OMIM:604454.** HP:0010829, HP:0002936, HP:0002495, HP:0003474, HP:0003380 and HP:0007249, with the 11/11 and 9/11 frequencies from [PMID: 3681336](https://pubmed.ncbi.nlm.nih.gov/3681336/) attached. A WDM entry that omits them describes a pure myopathy and will mislead differential diagnosis against the distal hereditary motor neuropathies.

<i class="fa-solid fa-heart-pulse"></i> **Run a prospective WDM natural history study.** Borrow the GNE myopathy design: summed manual muscle testing, grip power and %FVC at 12 months in molecularly confirmed carriers, with quantitative Dixon muscle MRI of the calf as the imaging endpoint. Grip power is the measure most likely to transfer, given finger-extensor onset in 89.2% of patients. Soleus degeneration in 7/7 patients without posterior-compartment weakness makes calf MRI a candidate preclinical marker, which a longitudinal study would validate or refute. The same study is the only way to produce the sex ratio that 75 years of literature has not reported.

<i class="fa-solid fa-circle-question"></i> **Determine what distinguishes the myopathy branch from the ALS branch.** Carriers of the identical allele within one family split into Welander myopathy and ALS [PMID: 39163160](https://pubmed.ncbi.nlm.nih.gov/39163160/). Exome or genome sequencing of discordant carriers in founder-haplotype families, looking for a second-gene burden of the kind SQSTM1 provides in the digenic condition, is the direct test.

<i class="fa-solid fa-pills"></i> **Settle the exercise question before recommending exercise.** The sporadic IBM position favours maintained exercise, the Cochrane evidence in muscle disease generally is low to very low certainty, and dysferlinopathy supplies one documented example of exercise associating with earlier onset (HR about 1.55). WDM biology gives a specific reason for caution that sporadic IBM does not: contraction generates oxidative stress, and oxidative stress is the trigger for abnormal granule behaviour in every published E384K assay. A knock-in mouse with and without a treadmill protocol answers this and nothing else currently can.

<i class="fa-solid fa-arrow-right"></i> **Do not import CTD chemical associations into the WDM disease entry.** All 217 curated TIA1 interactions describe laboratory manipulations, led by sodium arsenite at 15 records because it is the standard granule-inducing reagent. Importing them would annotate WDM with bisphenol A and valproic acid. They belong under mechanism and experimental methods, with the correct disease-level statement being that no environmental exposure is associated with WDM.


## Artifacts

- [OpenScientist final report](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Welander_Distal_Myopathy-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 42 |
| On topic | 17 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10921895` (5 mentions) - TIA-1 is a translational silencer that selectively regulates the expression of TNF-alpha.
  - shared terms: stress, gene
- `PMID:37347242` (3 mentions) - ACMG SF v3.2 list for reporting of secondary findings in clinical exome and genome sequencing: A policy statement of the American College of Medical Genetics and Genomics (ACMG).
  - shared terms: clinical
- `PMID:32406909` (3 mentions) - G3BP1-linked mRNA partitioning supports selective protein synthesis in response to oxidative stress.
  - shared terms: granule, stress

Weighed against this report's own most characteristic terms: `tia1`, `class`, `patient`, `fa-solid`, `wdm`, `myopathy`, `distal`, `disease`, `founder`, `allele`, `e384k`, `welander`, `granule`, `muscle`, `stress`, `variant`, `clinical`, `mechanism`, `finnish`, `gene`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011466` (2 mentions) - the report calls it "MONDO"; MONDO calls it **distal myopathy, Welander type**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.