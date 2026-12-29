---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T20:01:03.053132'
end_time: '2026-12-05T20:41:39.210057'
duration_seconds: 2436.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Megalencephalic Leukoencephalopathy With Subcortical Cysts 3
  mondo_id: MONDO:0957533
  category: Mendelian
  causal_genes: GPRC5B
  omim_id: OMIM:620447
  synonyms: MLC3; GPRC5B-related megalencephalic leukoencephalopathy with subcortical
    cysts; GPRC5B-related classic MLC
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
provider_job_id: f885d0eb-2af1-460d-a3b7-1cba043e21b1
provider_job_url: https://www.openscientist.io/job/f885d0eb-2af1-460d-a3b7-1cba043e21b1
run_metadata:
  job_id: f885d0eb-2af1-460d-a3b7-1cba043e21b1
citation_count: 39
reference_validation:
  total_references: 39
  verified: 39
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 39
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 31
  labels_mismatched: 10
  mislabelled_terms:
  - term_id: MONDO:0957533
    reported_labels:
    - MONDO
    ontology_label: megalencephalic leukoencephalopathy with subcortical cysts 3
  - term_id: GO:0097450
    reported_labels:
    - perivascular astrocyte endfeet
    - Failed regulatory volume decrease in **perivascular astrocyte endfeet
    ontology_label: astrocyte end-foot
  - term_id: UBERON:0002702
    reported_labels:
    - temporal lobe
    ontology_label: middle frontal gyrus
  - term_id: UBERON:0022352
    reported_labels:
    - Subcortical white matter
    ontology_label: medial orbital frontal cortex
  - term_id: UBERON:0001872
    reported_labels:
    - Internal capsule
    ontology_label: parietal lobe
  - term_id: NCIT:C15415
    reported_labels:
    - <i class="fa-heart-pulse"></i> Physical therapy
    ontology_label: Hyperthermia Treatment
  - term_id: NCIT:C15349
    reported_labels:
    - Occupational therapy
    ontology_label: Nutrition Research, Water
  - term_id: NCIT:C15402
    reported_labels:
    - Speech and language therapy
    ontology_label: Conization
  - term_id: NCIT:C15277
    reported_labels:
    - Supportive care
    ontology_label: Mastectomy
  - term_id: NCIT:C15291
    reported_labels:
    - <i class="fa-dna"></i> Genetic counselling
    ontology_label: Oophorectomy
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Megalencephalic Leukoencephalopathy With Subcortical Cysts 3
- **MONDO ID:** MONDO:0957533 (if available)
- **Causal gene(s):** GPRC5B
- **OMIM:** OMIM:620447
- **Synonyms:** MLC3; GPRC5B-related megalencephalic leukoencephalopathy with subcortical cysts; GPRC5B-related classic MLC
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Megalencephalic Leukoencephalopathy With Subcortical Cysts 3** covering all of the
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

# Megalencephalic leukoencephalopathy with subcortical cysts 3 (MLC3, MONDO:0957533, OMIM:620447)

**Causal gene: GPRC5B** (HGNC:13308, 16p12.3), encoding the orphan class C G protein-coupled receptor GPRC5B (retinoic acid induced gene 2, RAIG-2; UniProt Q9NZH0).

### Note on identifiers

The disease name carries a serial number that does not name its gene, and three other numbered MLC entries exist with different causal genes (MLC1 at OMIM #604004, HEPACAM/GLIALCAM at #613925 and #613926, AQP4 at #620448). This report follows the identifiers supplied: **MONDO:0957533, OMIM:620447, GPRC5B**. All content below concerns the GPRC5B form. Where MLC1, HEPACAM or AQP4 appear, they are named explicitly and used for contrast or for mechanism shared across subtypes.

---

## Summary

MLC3 is an ultrarare autosomal dominant leukodystrophy caused by de novo heterozygous variants in **GPRC5B**. It was defined in 2023 by Passchier and colleagues, who identified *"two de novo heterozygous variants in GPRC5B, encoding the orphan G protein-coupled receptor GPRC5B, in three unrelated patients"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). Clinically it reproduces classic megalencephalic leukoencephalopathy in full: infantile macrocephaly, diffuse swollen T2/FLAIR-hyperintense cerebral white matter, bilateral anterior temporal subcortical cysts, seizures, progressive spasticity and ataxia, loss of ambulation, and adult-onset cognitive decline. It does not show the remitting course seen with heterozygous HEPACAM (MLC2B) or biallelic AQP4 (MLC4). GPRC5B accounts for under 1% of MLC: 2 of 183 unique MLC variants and 3 of 508 MRI-confirmed patients (0.59%, 95% Jeffreys CI 0.17% to 1.57%).

The entire known pathogenic allelic spectrum is two adjacent single-residue in-frame duplications inside transmembrane helix 4 (TM4, residues 163-183 of 403): **NM_016235.3:c.526_528dup p.Ile176dup** (patients P1, P2) and **c.528_530dup p.Ala177dup** (patient P3). Both are absent from 1,461,786 gnomAD v4 alleles. Under a uniform model of de novo placement, the probability that two independent events both land in the 21-residue TM4 is P = 0.0027. No missense, nonsense, frameshift or splice variant in GPRC5B has ever been shown pathogenic for MLC.

The direction of effect inverts the therapeutic logic that applies to the other MLC genes. gnomAD v4 constraint for GPRC5B is permissive of heterozygous loss (pLI 0.005, LOEUF 0.808, o/e LoF 0.532), and the mouse null is phenotypically silent (IMPC: 0 significant phenotypes across 21 of 24 tested systems, homozygous viable). Patient lymphoblasts carrying the TM4 duplications show increased GPRC5B protein with impaired regulatory volume decrease. The mutants *"show enhanced maturation and increased stability at the plasma membrane, retain normal constitutive activity and responsiveness to MLC1 and GlialCAM but display increased affinity for GlialCAM"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)). The lesion is a gain of mature receptor at the junctional membrane, with normal signalling per receptor. Downstream, GPRC5B binds the essential volume-regulated anion channel subunit LRRC8A and recruits Fyn, which phosphorylates LRRC8A Y362 and holds the channel shut ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)). The same end state is reached when MLC1 loss of function releases GPRC5B from oligomerisation-blocking sequestration, which makes GPRC5B the convergence point of all four MLC genes. Gene replacement, which reversed edema and motor deficits in Mlc1-null mice, is contraindicated for MLC3; allele-selective knockdown or blockade of the GPRC5B-Fyn interface is the rational strategy.

{{figure:plot_1.png|caption=Relative contribution of GPRC5B to megalencephalic leukoencephalopathy. GPRC5B accounts for 2 of 183 unique MLC variants and 3 of 508 MRI-confirmed patients, against MLC1 at about 76% and HEPACAM at about 22%.}}

---

## 1. Disease information

**Overview.** Megalencephalic leukoencephalopathy with subcortical cysts 3 is an infantile-onset leukodystrophy of astrocytic volume regulation. Brain water accumulates chronically in the white matter and within myelin lamellae, producing megalencephaly from the first months of life, diffuse symmetrical white matter swelling on MRI, and subcortical cysts that are characteristically bilateral and anterior temporal. Neurological deterioration is slow: motor function declines over years to decades, epilepsy is usual, and cognitive decline arrives late. Routine metabolic screening is normal, so the diagnosis rests on the MRI pattern followed by sequencing.

**Identifiers.**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0957533 |
| OMIM (disease) | 620447 |
| OMIM (gene) | 605948 (GPRC5B) |
| HGNC | HGNC:13308 |
| NCBI Gene | 51704 |
| Ensembl | ENSG00000167191 (MANE Select ENST00000300571) |
| UniProt | Q9NZH0 |
| RefSeq transcript | NM_016235.3 |
| MedGen | 1841261 |
| UMLS | C5830625 |
| MeSH | C536141 (megalencephalic leukoencephalopathy with subcortical cysts, all forms) |
| Orphanet | ORPHA:2478 (all MLC forms; no MLC3-specific code) |
| ICD-10 | E75.2 (used for leukodystrophy not otherwise specified) |
| ICD-11 | 8A44.3 (leukodystrophy) |
| GARD | 3445 |
| GeneReviews | NBK1535 |
| Cytoband | 16p12.3 |

<i class="fa-triangle-exclamation"></i> No MLC3-specific ORPHA, ICD-10 or ICD-11 code exists. The codes above apply to MLC as a whole or to leukodystrophy generically. A SNOMED CT concept (703536004, megalencephalic leukoencephalopathy with subcortical cysts) covers all subtypes and was not independently verified in this investigation.

**Synonyms.** MLC3; GPRC5B-related megalencephalic leukoencephalopathy with subcortical cysts; GPRC5B-related classic MLC. The broader disease family carries the historical names van der Knaap disease, vacuolating leukoencephalopathy with megalencephaly, and Agrawal disease (the last reflecting the high MLC1 carrier frequency in the Indian Agarwal community, which is not relevant to MLC3).

**Information provenance.** All MLC3 clinical content derives from aggregated case-level reporting of three individual patients in one primary publication ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)) plus the MLC variant database update covering 508 MRI-confirmed patients ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)). No EHR-derived cohort, registry series or population study of MLC3 exists. Every frequency given in section 3 has denominator n = 3.

---

## 2. Etiology

**Primary cause.** A de novo heterozygous in-frame duplication in GPRC5B. The disease is Mendelian and monogenic. No infectious, toxic or multifactorial contribution has been described.

**Genetic risk factors.** The two causal alleles are themselves the complete set of known genetic risk factors: c.526_528dup (p.Ile176dup) and c.528_530dup (p.Ala177dup). Both arose de novo in the probands; neither parent in any of the three families carried the variant. No susceptibility locus, modifier gene or polygenic background effect has been reported for MLC3. The sample size (n = 3) is far too small to detect modifiers even if they exist.

**Environmental risk factors.** <i class="fa-circle-xmark"></i> None identified. Because all three variants are de novo, no parental exposure has been linked to variant origin, and no study has examined advanced paternal age or any other de novo mutation risk factor specifically for GPRC5B. The general expectation that de novo point mutations and small indels correlate with paternal age applies, but it has not been tested here.

**Protective factors.** <i class="fa-circle-xmark"></i> No genetic protective variant or modifier allele is known. No dietary, lifestyle or pharmacological exposure has been shown to reduce risk or severity. One management point functions as a practical protective measure in established disease: minor head trauma can precipitate transient motor deterioration, seizures or rarely coma in MLC, so avoidance of contact sports is advised.

**Gene-environment interactions.** <i class="fa-circle-xmark"></i> Not described for MLC3. The disease is fully penetrant in the three reported patients with no evident environmental trigger.

---

## 3. Phenotypes

HPO annotations for OMIM:620447, retrieved from the Jackson Laboratory ontology API, give the following frequencies across the three reported patients. The denominator is noted because 3/3 indicates apparent complete penetrance in an extremely small series and is not a reliable population frequency.

| Phenotype | HPO term | Frequency | Type | Onset | Course |
|---|---|---|---|---|---|
| Infantile onset | HP:0003593 | 3/3 | clinical course | infantile | n/a |
| Macrocephaly | HP:0000256 | 3/3 | physical manifestation | infantile | established early, then stable |
| Cerebral subcortical cyst | HP:6000461 | 3/3 | imaging finding | infantile/childhood | stable or slowly enlarging |
| Seizure | HP:0001250 | 3/3 | clinical sign | childhood | episodic, usually drug-responsive |
| Dysarthria | HP:0001260 | 3/3 | clinical sign | childhood | progressive |
| Clumsiness | HP:0002312 | 3/3 | clinical sign | childhood | progressive |
| Motor deterioration | HP:0002333 | 3/3 | clinical course | childhood | progressive |
| Spasticity | HP:0001257 | 3/3 | clinical sign | childhood | progressive |
| Upper limb spasticity | HP:0006986 | 3/3 | clinical sign | childhood | progressive |
| Lower limb spasticity | HP:0002061 | 3/3 | clinical sign | childhood | progressive |
| Dementia | HP:0000726 | 3/3 | cognitive | adult | progressive |
| Motor delay | HP:0001270 | 2/3 | developmental | infantile | n/a |
| Limb ataxia | HP:0002070 | 2/3 | clinical sign | childhood | progressive |
| Delayed ability to walk | HP:0031936 | 2/3 | developmental | infantile | n/a |
| Loss of ambulation | HP:0002505 | 2/2 | clinical course | 1st-2nd decade | progressive |
| Rigidity | HP:0002063 | 1/3 | clinical sign | childhood | progressive |
| Depression | HP:0000716 | 1/3 | behavioural | adult | fluctuating |
| Dystonia | HP:0001332 | 1/3 | clinical sign | childhood | progressive |
| Dysphagia | HP:0002015 | 1/2 | clinical sign | late | progressive |
| Autosomal dominant inheritance | HP:0000006 | n/a | inheritance | n/a | n/a |

**Severity and expressivity.** Expressivity across the three cases is uniform for macrocephaly, cysts, spasticity, seizures and motor decline, and variable for dystonia, dysphagia and depression. OMIM 620447 records that affected individuals either never walk independently or lose independent ambulation in the first or second decade. GeneReviews (NBK1535, 2023) classifies the GPRC5B form as **classic MLC**. The variant update states it plainly: *"Rare patients with heterozygous dominant variants in GPRC5B and classic MLC were recently described"* ([PMID: 38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/)).

The contrast that defines this assignment is the improving phenotype described for heterozygous HEPACAM and biallelic AQP4, *"featuring milder or absent neurological signs and a remitting pattern on neuroimaging"* ([PMID: 41483250](https://pubmed.ncbi.nlm.nih.gov/41483250/)). MLC3 does not remit.

**Laboratory abnormalities.** <i class="fa-circle-xmark"></i> None specific. Routine blood and urine chemistry, plasma amino acids, urine organic acids, lysosomal enzymes and very-long-chain fatty acids are normal in MLC. The absence of a metabolic abnormality is itself a diagnostic feature, because it separates MLC from Canavan disease and L-2-hydroxyglutaric aciduria. No LOINC-coded test is diagnostic. The only laboratory-type abnormality demonstrated is a research assay: *"Cell volume regulation is disrupted in GPRC5B patient-derived lymphoblasts"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)).

**Quality of life impact.** No MLC3-specific QOL instrument data exist (n = 3). Data from the broader MLC population apply because MLC3 is classic MLC. In 85 surveys covering 83 MLC patients, *"Motor dysfunction was most frequently reported as most burdensome for both caregivers (74%) and patients (58%), followed by communication and activities of daily living (ADL)"* ([PMID: 42025183](https://pubmed.ncbi.nlm.nih.gov/42025183/)); motor function was ranked highest by 69% of respondents. This identifies motor function as the priority outcome measure for any MLC3 trial. <i class="fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data for MLC have been published.

---

## 4. Genetic and molecular information

**Causal gene.** GPRC5B (HGNC:13308, OMIM 605948, NCBI Gene 51704, ENSG00000167191), 16p12.3. The protein is 403 amino acids with seven transmembrane helices and a Pfam PF00003 (7tm_3, class C GPCR) domain. TM4 spans residues 163-183 per UniProt Q9NZH0.

**Pathogenic variants.** ClinVar holds exactly two intragenic pathogenic GPRC5B variants, both assigned to MLC3 and last evaluated 2023-07-19.

| Variant (NM_016235.3) | Protein | ClinVar | dbSNP | OMIM allele | Patients | gnomAD v4 |
|---|---|---|---|---|---|---|
| c.526_528dup | p.Ile176dup | 2573133 | rs2506973258 | 605948.0001 | P1, P2 | AC 0 / AN 1,461,786 |
| c.528_530dup | p.Ala177dup | 2573134 | rs2506973246 | 605948.0002 | P3 | AC 0 / AN 1,461,786 |

The remaining 14 pathogenic GPRC5B records in ClinVar are large 16p copy-number gains or maternal uniparental disomy of 16p that merely span the gene and are not MLC3. Of 106 total ClinVar GPRC5B records, 65 are VUS and 15 benign or likely benign. Two VUS are currently annotated to MLC3 without supporting functional evidence: c.535G>C (p.Glu179Gln) and c.1037G>C (p.Arg346Pro).

**Variant type and clustering.** Both pathogenic alleles are single-codon in-frame duplications, a class that adds one residue without shifting the reading frame. Both fall inside TM4. TM4 is 21 of 403 residues (5.2%), so under a uniform model P(both of two independent de novo events landing in TM4) = 0.0027, and P(two independent events on adjacent residues) = 0.0050. <i class="fa-circle-check"></i> The clustering is not chance.

An informative contrast sits at the same codon. gnomAD v4 contains 15 in-frame indels elsewhere in GPRC5B, including **c.526_528del (p.Ile176del) at allele count 1**. The deletion at the exact codon whose duplication causes disease is tolerated in the population. The pathogenic effect comes from the gain of helical length, not from the identity of residue Ile176.

{{figure:plot_2.png|caption=MLC3 variants mapped onto GPRC5B topology. Both pathogenic alleles are single-residue in-frame duplications inside transmembrane helix 4 (residues 163-183), while gnomAD v4 in-frame indels including a tolerated deletion at the same codon fall outside the disease-associated register shift.}}

**Classification of functional consequence.** Heterozygous loss of GPRC5B is tolerated. gnomAD v4 constraint for the MANE transcript:

| Metric | Value | Interpretation |
|---|---|---|
| pLI | 0.005 | far below the 0.9 haploinsufficiency threshold |
| LOEUF | 0.808 | far above the LOEUF < 0.35 band used to flag haploinsufficient genes |
| o/e LoF | 0.532 (16 observed / 30.07 expected), LoF Z 2.18 | mild depletion, short of haploinsufficiency |
| o/e missense | 0.786 (428 / 544.7), missense Z 2.13 | mild missense constraint |
| o/e synonymous | 1.006 | calibration check passes |

The mouse null agrees: IMPC reports 0 significant phenotypes for Gprc5b across 21 of 24 tested physiological systems, with Gprc5b-tm1a(EUCOMM)Wtsi scored homozygous viable (MGI:1927596). Against this, the biochemical characterisation of the mutants is explicit that they are stabilised: *"MLC-associated GPRC5B mutants show enhanced maturation and increased stability at the plasma membrane, retain normal constitutive activity and responsiveness to MLC1 and GlialCAM but display increased affinity for GlialCAM"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)).

The precise classification is **gain of mature receptor at the junctional membrane**. Constitutive activity and regulator responsiveness are normal per molecule. What changes is receptor abundance at the membrane and partitioning to cell-cell junctions. This explains why the recurrent lesion is a 3 bp in-frame duplication and not an activating missense change: one extra residue in TM4 shifts the helical register of everything C-terminal within the helix by roughly 100 degrees of rotation and 1.5 angstroms of rise, repacking TM4 against TM3 and TM5 without unfolding the receptor. That is a trafficking and stability perturbation, which is what the assays report.

**Somatic versus germline.** All three variants are constitutional and de novo. No somatic GPRC5B variant has been linked to MLC. GPRC5B appears in somatic cancer literature in unrelated contexts (osteosarcoma m5C hypermethylation, [PMID: 41846428](https://pubmed.ncbi.nlm.nih.gov/41846428/); promoter hypermethylation in oral squamous cell carcinoma, [PMID: 42749952](https://pubmed.ncbi.nlm.nih.gov/42749952/)), which has no bearing on MLC3.

**Modifier genes.** <i class="fa-circle-question"></i> None identified. Candidate modifiers by mechanism would be MLC1, HEPACAM, LRRC8A, FYN and AQP4, but no genotype-phenotype correlation has been tested in MLC3 because n = 3.

**Epigenetic information.** <i class="fa-circle-xmark"></i> No DNA methylation, histone modification or chromatin study of MLC3 exists. GPRC5B promoter methylation has been reported in oral squamous cell carcinoma ([PMID: 42749952](https://pubmed.ncbi.nlm.nih.gov/42749952/)) and m5C modification in osteosarcoma ([PMID: 41846428](https://pubmed.ncbi.nlm.nih.gov/41846428/)), neither relevant to leukodystrophy. No episignature exists for MLC3.

**Chromosomal abnormalities.** 16p copy-number gains spanning GPRC5B appear in ClinVar as pathogenic but are contiguous-gene events with different phenotypes. They are not MLC3 and should not be reported as such. <i class="fa-circle-question"></i> Whether a focal whole-gene GPRC5B duplication produces an MLC-like phenotype is an open question with direct mechanistic relevance, since the disease direction is gain of receptor; no such case has been documented.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> **Not applicable.** MLC3 is a monogenic de novo disorder with no established environmental component.

- **Environmental factors (toxins, radiation, pollution, occupational exposure):** none reported. CTD contains no GPRC5B-MLC chemical association.
- **Lifestyle factors:** none affecting risk. Avoidance of head trauma and contact sports is standard management in established MLC, because minor head injury can precipitate transient motor deterioration, seizures or rarely coma.
- **Infectious agents:** none. No pathogen causes or triggers MLC3. Congenital CMV is relevant only as an imaging mimic of the cystic pattern in the differential (see section 10), not as a cause.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A **de novo heterozygous 3 bp in-frame duplication** in GPRC5B (c.526_528dup or c.528_530dup) **inserts one extra residue into transmembrane helix 4**, shifting the helical register of the C-terminal part of TM4. *Demonstrated* (sequencing in 3 patients, [PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)); the structural consequence of the register shift is *inferred* from helical geometry, since no experimental GPRC5B structure exists.

2. The register shift **leads to** altered packing of TM4 against TM3 and TM5, which **results in** a receptor that traffics and matures more efficiently and persists longer at the plasma membrane. *Demonstrated* in vitro: the mutants *"show enhanced maturation and increased stability at the plasma membrane"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)).

3. Enhanced maturation and stability **result in** a larger pool of mature GPRC5B at the astrocyte membrane, with increased affinity for GlialCAM directing it to cell-cell junctions. The mutant *"retain[s] normal constitutive activity and responsiveness to MLC1 and GlialCAM but display[s] increased affinity for GlialCAM and localize[s] to cell-cell junctions in its presence"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)). *Demonstrated* in vitro. Note the boundary this sets: the mutant receptor has normal activity per molecule. The change is in how much receptor is present and where it sits.

4. Excess mature GPRC5B **leads to** increased physical engagement with LRRC8A, the obligatory subunit of the volume-regulated anion channel (VRAC). *Demonstrated*: *"the orphan G protein-coupled receptor GPRC5B binds LRRC8A and recruits the Src family kinase Fyn, which in turn suppresses hypotonicity-evoked VRAC activation"* ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)).

5. GPRC5B-bound Fyn **causes** phosphorylation of LRRC8A at Y362, which **results in** suppression of VRAC opening. *Demonstrated*: *"Disrupting Fyn binding to GPRC5B or substituting a predicted phosphorylation site on LRRC8A (Y362) abolishes this inhibition"* ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)).

6. Y362 phosphorylation **blocks** the intersubunit conformational rearrangement that gates VRAC open, without changing channel abundance: *"GPRC5B prevents the intersubunit conformational rearrangements associated with VRAC opening without altering basal channel expression"* ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)). *Demonstrated*. The defect is in gating, with the channel structurally intact.

7. Failure of VRAC gating **causes** reduced swelling-activated efflux of chloride and organic osmolytes (taurine CHEBI:15891, myo-inositol CHEBI:17268, glutamate CHEBI:29985), so the astrocyte **fails to complete regulatory volume decrease**. *Demonstrated in patient cells*: *"Cell volume regulation is disrupted in GPRC5B patient-derived lymphoblasts"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). Extension from lymphoblasts to astrocytes is *inferred*, supported by the demonstration that reducing GPRC5B in primary astrocytes *"downregulated MLC proteins, leading to an impaired activation of ClC-2 and VRAC"* ([PMID: 34100078](https://pubmed.ncbi.nlm.nih.gov/34100078/)).

8. Failed regulatory volume decrease in **perivascular astrocyte endfeet** (GO:0097450) **leads to** persistent endfoot swelling at the gliovascular unit, where the osmotic duty is highest. *Inferred* for MLC3 specifically; demonstrated in MLC1 models, where loss of MLC1 produces swelling of perivascular endfeet and impaired endfoot attachment to vessels.

9. Endfoot swelling and failure of water clearance **cause** water accumulation in the white matter extracellular space and inside myelin lamellae, producing **intramyelinic vacuolation and chronic white matter edema**. *Demonstrated as the shared MLC end state*: *"Genetic defects in astrocytic VRAC modulating proteins (MLC1, GlialCAM, Aquaporin-4, GPRC5B) cause the leukodystrophy Megalencephalic leukoencephalopathy with subcortical cysts (MLC), characterized by chronic white matter edema and myelin vacuolization"* ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)). *Inferred* for MLC3 individually, since no GPRC5B knock-in animal has been examined histologically.

10. Chronic white matter edema **branches** into three observable manifestations:
    - **10a.** Increased brain volume **leads to** macrocephaly from infancy (HP:0000256).
    - **10b.** Increased tissue water **leads to** diffuse symmetrical T2/FLAIR hyperintensity with raised apparent diffusion coefficient and no diffusion restriction, sparing central structures (corpus callosum, internal capsule, brainstem).
    - **10c.** Focal fluid accumulation **leads to** bilateral anterior temporal subcortical cysts (HP:6000461), by a mechanism of regional susceptibility that remains *inferred*.

11. Sustained disruption of the gliovascular unit and of myelin integrity **branches** into the clinical course:
    - **11a.** Loss of white matter tract integrity **causes** slowly progressive spasticity, ataxia, dysarthria and eventual loss of ambulation in the first or second decade.
    - **11b.** Disturbed astrocytic potassium and water buffering **causes** cortical hyperexcitability and seizures. *Inferred* from astrocyte physiology; patient iPSC-derived MLC astrocytes show *"abnormal expression of the critical astrocyte maturation markers EAAT1, GFAP, Cx43, AQP4, and Kir4.1, the latter causing impaired potassium currents in patient-derived cells"* ([PMID: 41371307](https://pubmed.ncbi.nlm.nih.gov/41371307/)), which gives a concrete mechanism for excitability in MLC1-related disease.
    - **11c.** Cumulative white matter damage **causes** adult-onset cognitive decline (HP:0000726).

```dot
digraph mlc3 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "GPRC5B TM4\n3 bp duplication" -> "Altered TM4\nhelical register";
  "Altered TM4\nhelical register" -> "Enhanced maturation,\nmembrane stability";
  "Enhanced maturation,\nmembrane stability" -> "Excess free GPRC5B";
  "MLC1 loss of function\n(~76% of MLC)" -> "Excess free GPRC5B";
  "GlialCAM loss of function\n(~22% of MLC)" -> "Excess free GPRC5B";
  "Excess free GPRC5B" -> "GPRC5B binds LRRC8A";
  "GPRC5B binds LRRC8A" -> "Fyn recruited";
  "Fyn recruited" -> "LRRC8A Y362\nphosphorylated";
  "LRRC8A Y362\nphosphorylated" -> "VRAC gating blocked\n(channel intact)";
  "VRAC gating blocked\n(channel intact)" -> "Regulatory volume\ndecrease fails";
  "Regulatory volume\ndecrease fails" -> "Astrocyte endfoot\nswelling" [style=dashed];
  "Astrocyte endfoot\nswelling" -> "Intramyelinic vacuolation,\nwhite matter edema" [style=dashed];
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Macrocephaly";
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Diffuse T2/FLAIR\nsignal change";
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Anterior temporal\nsubcortical cysts" [style=dashed];
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Spasticity, ataxia,\nloss of ambulation";
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Seizures" [style=dashed];
  "Intramyelinic vacuolation,\nwhite matter edema" -> "Adult-onset\ncognitive decline" [style=dashed];
}
```

Dashed edges mark steps inferred from MLC1 and GlialCAM models rather than demonstrated for GPRC5B.

### Convergence of all four MLC genes

The finding that unifies MLC genetics is that MLC1 restrains GPRC5B. In astrocytes, *"the MLC protein MLC1 partially sequesters GPRC5B, thereby reducing the GPRC5B-LRRC8A interaction, providing a mechanistic link to VRAC dysfunction in megalencephalic leukoencephalopathy"* ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)). The sequestration has a molecular form: *"GPRC5B exhibits constitutive activity, which is inhibited by MLC1, likely through interference with GPRC5B oligomerization"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)).

Both arms of MLC genetics therefore raise free, VRAC-inhibiting GPRC5B:

| Subtype | Gene | Inheritance | Direction of effect | Effect on free GPRC5B |
|---|---|---|---|---|
| MLC1 | MLC1 | AR, ~76% | loss of function | sequestration released, free GPRC5B rises |
| MLC2A | HEPACAM | AR, part of ~22% | loss of function | complex disrupted, free GPRC5B rises |
| MLC2B | HEPACAM | AD, remitting | dominant missense | altered trafficking of the complex |
| **MLC3** | **GPRC5B** | **AD de novo, <1%** | **gain of mature receptor** | **direct increase** |
| MLC4 | AQP4 | AR, remitting | loss of function | water flux lost at the same compartment |

GPRC5B is independently confirmed as a physical member of the MLC protein complex. The GlialCAM interactome study reports *"we could validate the interaction with several G protein-coupled receptors (GPCRs), including the orphan GPRC5B and the proposed prosaposin receptors GPR37L1 and GPR37"* ([PMID: 35628339](https://pubmed.ncbi.nlm.nih.gov/35628339/)).

{{figure:plot_3.png|caption=Left: null-model test showing that the zero STRING degree for GPRC5B is uninformative (P = 0.19 under an Erdos-Renyi model at the observed network density, and AQP4 also scores zero). Right: the convergent VRAC mechanism, where MLC1 loss of function and GPRC5B gain of function both raise the pool of free GPRC5B available to inhibit LRRC8A.}}

### A boundary condition that constrains the model

<i class="fa-scale-balanced"></i> Simple loss of astrocytic VRAC conductance does not reproduce MLC. *"Astrocyte specific Lrrc8a knockout mice had normal brain water content, no myelin vacuolization, and preserved expression of MLC-related proteins"* ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)). This matters for both mechanism and therapy. It says the lesion is aberrant gating of a structurally present channel within a dysregulated receptor-kinase arm, so LRRC8A itself is a poor therapeutic target while the GPRC5B-Fyn interface is a good one. It also means the causal chain above cannot be reduced to "VRAC conductance is lost".

### Checklist coverage within the chain

- **Molecular pathways.** Src-family kinase signalling (Fyn, step 5), class C GPCR constitutive signalling (GPRC5B, step 3), chloride and organic osmolyte transport (VRAC/LRRC8A, steps 6-7). GPRC5B signals through Gαs in adipocytes with MD-1 as an endogenous agonist ([PMID: 42302104](https://pubmed.ncbi.nlm.nih.gov/42302104/)), but no ligand-dependent step has been placed in the MLC3 chain. No Wnt, MAPK, mTOR or PI3K-AKT involvement has been demonstrated in MLC3; GPRC5B-p38 MAPK coupling is reported in endothelium in a cancer context ([PMID: 41734845](https://pubmed.ncbi.nlm.nih.gov/41734845/)) and is not established in astrocytes.
- **Cellular processes.** GO:0006884 cell volume homeostasis; regulatory volume decrease; GO:0034765 regulation of ion transmembrane transport; GO:0018108 peptidyl-tyrosine phosphorylation; GO:0007166 cell surface receptor signaling pathway.
- **Protein dysfunction.** Gain of mature receptor through enhanced folding and maturation and longer membrane residence, with normal per-molecule activity. No misfolding, aggregation or degradation phenotype is reported. No experimental structure of GPRC5B exists in the PDB; AlphaFold model AF-Q9NZH0 is available but was not used to make structural claims here beyond helical geometry.
- **Metabolic changes.** <i class="fa-circle-xmark"></i> No primary metabolic defect. Osmolyte handling is disturbed as a transport phenomenon and not an enzyme deficiency. Normal metabolic screening is a diagnostic feature.
- **Immune involvement.** Not primary. IL-1β-dependent inflammatory signalling is activated by MLC1 loss of function, and two MLC1 patients treated with anakinra showed reduced brain volume and improved cognition ([PMID: 37172460](https://pubmed.ncbi.nlm.nih.gov/37172460/)). Whether this applies to MLC3 is untested.
- **Tissue damage.** Osmotic, through chronic intramyelinic water accumulation and vacuolation. No evidence of ischemia, fibrosis, oxidative stress or necrosis as a primary mechanism.
- **Biochemical abnormality.** Ion channel gating defect (VRAC) driven by receptor dysfunction (GPRC5B) and kinase activity (Fyn).
- **Epigenetic changes.** <i class="fa-circle-xmark"></i> None described in MLC3.
- **Molecular profiling.** Patient lymphoblasts carrying the TM4 duplications show strongly increased GPRC5B protein with normal MLC1 and strongly decreased TRPV4, with impaired regulatory volume decrease. Proteomics of astrocyte-derived extracellular vesicles from mouse brain found that the ADEV proteome *"closely mirrored the recently characterized GlialCAM interactome from leukodystrophy research, encompassing GlialCAM/MLC1 and associated partners involved in ion and water homeostasis (EAAT1/2, AQP4, GJA1), together with GPCRs such as GPRC5B"* ([PMID: 42627292](https://pubmed.ncbi.nlm.nih.gov/42627292/)). <i class="fa-circle-xmark"></i> No MLC3 transcriptomics, metabolomics, lipidomics, single-cell, spatial or multi-omics dataset exists. No CRISPR or RNAi screen has been run against the MLC3 mechanism.

**Cell types (CL).** CL:0000127 astrocyte; CL:0002605 astrocyte of the cerebral cortex; CL:0000644 Bergmann glia; CL:0000128 oligodendrocyte (affected secondarily through myelin vacuolation); CL:0000542 lymphocyte (the patient-derived lymphoblast assay system).

---

## 7. Anatomical structures affected

**Organ level.** The brain (UBERON:0000955) is the only organ with demonstrated involvement. Within it, cerebral white matter (UBERON:0002316) carries the primary lesion. Body system: nervous system (UBERON:0001016), specifically central nervous system (UBERON:0001017). <i class="fa-circle-xmark"></i> No secondary organ involvement is established. One case report describes MLC1-related disease with focal segmental glomerulosclerosis ([PMID: 40836748](https://pubmed.ncbi.nlm.nih.gov/40836748/)), a single observation in a different subtype that does not establish renal involvement in MLC3. GPRC5B has documented functions in adipocytes, macrophages and glomeruli, but no extra-neural phenotype has been reported in MLC3 patients.

**Specific anatomical sites.**

| Site | UBERON | Involvement |
|---|---|---|
| Cerebral white matter | UBERON:0002316 | diffuse, symmetrical, swollen; primary lesion |
| Anterior temporal lobe, subcortical | UBERON:0002702 (temporal lobe) | bilateral subcortical cysts |
| Subcortical white matter | UBERON:0022352 | cyst location, swelling |
| Corpus callosum | UBERON:0002336 | relatively spared |
| Internal capsule | UBERON:0001872 | relatively spared |
| Brainstem | UBERON:0002298 | relatively spared |
| Cerebellum | UBERON:0002037 | white matter involvement, clinically evident as ataxia |
| Cerebral cortex | UBERON:0000956 | structurally spared; functionally affected (seizures, late cognitive decline) |

**Lateralization.** Bilateral and symmetrical, both for white matter signal change and for the anterior temporal cysts. Asymmetry argues against MLC.

**Tissue and cell level.** The affected tissue is CNS white matter: astrocytes and myelin. The targeted cell population is the astrocyte (CL:0000127), specifically its perivascular endfoot at the gliovascular unit. Oligodendrocytes (CL:0000128) and their myelin are affected through intramyelinic water accumulation. In MLC1 models, MLC1 loss alters astrocyte mechanical properties: Mlc1-null astrocytes are softer than wild type, with dysregulated cytoskeleton-related pathways and fewer focal adhesions ([PMID: 41331492](https://pubmed.ncbi.nlm.nih.gov/41331492/)).

**Subcellular level.** The decisive compartment is **GO:0097450 astrocyte end-foot**. The primary MLC3 report states it directly: *"GPRC5B, like MLC1, GlialCAM and aquaporin-4, is expressed in astrocyte endfeet in human brain"* ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). Other relevant GO cellular component terms: GO:0005886 plasma membrane; GO:0005911 cell-cell junction (where the mutant receptor concentrates in the presence of GlialCAM); GO:0043209 myelin sheath (site of vacuolation); GO:0016020 membrane.

### Two localisation caveats

<i class="fa-triangle-exclamation"></i> Human Protein Atlas brain single-cell data classify GPRC5B as *"low cell type specificity"*, with no astrocyte enrichment called, while MLC1, HEPACAM and AQP4 are all glia-restricted at the transcript level (MLC1 astrocytes 159.6 nCPM; HEPACAM Bergmann glia 275.0, astrocytes 271.3; AQP4 astrocytes 760.6). That is an RNA-level measure. It does not contradict protein localisation to the endfoot: broad transcript distribution and focal protein concentration coexist routinely. The corrected statement is that **GPRC5B transcript is broadly distributed while GPRC5B protein concentrates at the astrocyte endfoot**, the same compartment as MLC1, GlialCAM and AQP4. GPRC5B is brain enriched at the tissue level (213.2 nTPM).

<i class="fa-triangle-exclamation"></i> HPA also assigns GPRC5B a subcellular annotation of nucleoplasm, nucleoli and vesicles in cultured cell lines. The MLC-relevant localisation comes from human brain tissue, which is the appropriate evidence for a brain disease and takes precedence.

{{figure:plot_5.png|caption=Reconciling RNA-level cell-type specificity with protein-level localisation for GPRC5B. The HPA low-specificity call is a transcript measure and does not conflict with protein localisation to the astrocyte endfoot; protein-in-tissue and patient-cell function carry more weight for a claim about where the receptor acts.}}

---

## 8. Temporal development

**Onset.** Infantile (HP:0003593), with macrocephaly present at birth or developing within the first months. Onset is insidious: head circumference crosses centiles before any neurological sign, and the MRI abnormality is already established when first imaged. There is no acute presenting event.

**Course.** Chronic and lifelong, slowly progressive, with no remission.

| Stage | Age | Features |
|---|---|---|
| Early | birth to ~2 y | macrocephaly, mild motor delay or delayed walking, diffuse white matter signal change with cysts already present |
| Intermediate | ~2 y to 1st-2nd decade | clumsiness, ataxia, spasticity, dysarthria, seizures; slow motor decline |
| Advanced | 1st-2nd decade onward | loss of independent ambulation, wheelchair dependence, dysphagia in some |
| Late | adult | cognitive decline reaching dementia (HP:0000726); dystonia and rigidity in a minority |

The temporal separation between a structural lesion fixed from infancy and cognitive decline arriving decades later is characteristic. The MRI abnormality does not track the clinical course closely; clinico-radiological dissociation is documented in MLC, with one 12-year-old retaining independent ambulation despite extensive FLAIR hyperintensity and classic cysts ([PMID: 42602541](https://pubmed.ncbi.nlm.nih.gov/42602541/)).

**Remission patterns.** <i class="fa-circle-xmark"></i> None. MLC3 is classic MLC. Spontaneous improvement with normalisation of MRI occurs in MLC2B (heterozygous HEPACAM) and MLC4 (biallelic AQP4), not in MLC3.

**Critical periods.** The therapeutic window is wide, which is the most actionable prognostic fact in this disease. In Mlc1-null mice treated at 10 months of age, which is late-stage disease, *"Despite the late-stage intervention, in vivo magnetic resonance imaging revealed normalization of water accumulation. Notably, our therapy successfully reversed locomotor deficits in Mlc1-/- mice, as evidenced by improved performance in motor tests assessing cerebellar ataxia-like behaviors"* ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)). White matter vacuolation and motor impairment in MLC are a reversible physiological state and not fixed structural damage. <i class="fa-triangle-exclamation"></i> This was shown for the MLC1 loss-of-function model; whether reversibility extends to a gain-of-function GPRC5B lesion is untested and is the single most consequential open question for MLC3 therapy.

{{figure:plot_4.png|caption=GPRC5B orthologs across model species, and a natural history timeline for MLC3 showing the therapeutic window implied by the reversibility of edema and motor deficits after late-stage intervention in the Mlc1-null model.}}

---

## 9. Inheritance and population

**Epidemiology.** Orphanet ORPHA:2478, covering all MLC forms, gives a validated worldwide point prevalence of **under 1 per 1,000,000** with approximately 100 cases or families documented. MLC3 is a sub-fraction of that: 3 of 508 MRI-confirmed MLC patients (0.59%, 95% Jeffreys CI 0.17% to 1.57%). Combining these figures gives an MLC3 point prevalence on the order of **under 1 per 100,000,000**, which should be read as an order-of-magnitude statement given the uncertainty in both inputs. No incidence estimate exists. A 33-patient Italian MLC cohort found no GPRC5B cases (27 biallelic MLC1, 6 heterozygous HEPACAM) ([PMID: 41483250](https://pubmed.ncbi.nlm.nih.gov/41483250/)), consistent with MLC3 being the rarest subtype.

**Inheritance pattern.** Autosomal dominant (HP:0000006), de novo in all three reported patients. This inverts the counselling given for classic MLC1-related MLC, which is autosomal recessive.

| Parameter | MLC3 | Basis |
|---|---|---|
| Penetrance | complete in 3/3 reported patients | n = 3; cannot exclude reduced penetrance |
| Expressivity | uniform for core features, variable for dystonia, dysphagia, depression | n = 3 |
| Sibling recurrence risk | low, limited to germline mosaicism (conventionally quoted at about 1%) | all variants de novo |
| Offspring risk | 50% | autosomal dominant |
| Carrier frequency | not applicable | dominant, de novo; GPRC5B heterozygous LoF is tolerated (pLI 0.005) but is not the disease mechanism |
| Consanguinity | no role | de novo dominant |
| Founder effect | none | 2 variants, 3 unrelated patients |
| Genetic anticipation | not applicable | not a repeat expansion |
| Germline mosaicism | not reported, cannot be excluded | n = 3, no sibling recurrence observed |

**Population demographics.** <i class="fa-circle-xmark"></i> No ethnic or geographic predilection has been established, and with three unrelated patients none could be. This contrasts with MLC1-related disease, which is enriched in the Agarwal community of North India, among Libyan Jews, and in Turkish populations through founder alleles and consanguinity. Those enrichments do not apply to MLC3, because de novo dominant variants arise at a rate independent of population structure.

**Sex ratio.** Not determinable from n = 3. No sex bias is expected for an autosomal de novo mechanism.

**Age distribution.** All reported patients presented in infancy. The oldest annotated feature, dementia, is adult-onset, so the prevalent population spans infancy to adulthood.

---

## 10. Diagnostics

**Diagnostic strategy.** Two steps. The MRI pattern establishes MLC with high specificity. Sequencing then assigns the subtype, because the three classic-MLC genotypes (MLC1, HEPACAM, GPRC5B) are radiologically indistinguishable.

**Imaging.** Brain MRI is the diagnostic test. The triad is diffuse symmetrical swollen T2/FLAIR-hyperintense cerebral white matter, relative sparing of central structures (corpus callosum, internal capsule, brainstem, posterior fossa), and bilateral anterior temporal subcortical cysts. Apparent diffusion coefficient values are elevated without diffusion restriction, indicating vasogenic-type water accumulation ([PMID: 42602541](https://pubmed.ncbi.nlm.nih.gov/42602541/)). The disease entity was originally delineated on imaging pattern alone, as vacuolating leukoencephalopathy with megalencephaly and temporal cysts ([PMID: 11988888](https://pubmed.ncbi.nlm.nih.gov/11988888/)). <i class="fa-circle-xmark"></i> No imaging feature distinguishes MLC3 from MLC1-related or HEPACAM-related classic MLC.

**Laboratory tests and biomarkers.** <i class="fa-circle-xmark"></i> No diagnostic blood, urine or CSF test exists. Routine metabolic screening is normal, which is used to exclude mimics rather than to confirm MLC. No circulating biomarker, no FDA-listed biomarker, no prognostic molecular marker.

**Functional assay (research only).** Regulatory volume decrease measured in patient-derived lymphoblasts is disrupted in MLC3 ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). This is the only available functional test and is not a clinical service. It is the appropriate assay for reclassifying a GPRC5B VUS found in an MLC patient.

**Electrophysiology.** EEG is used for seizure characterisation and management, not for diagnosis. No MLC-specific EEG signature is described.

**Biopsy and pathology.** <i class="fa-circle-xmark"></i> Brain biopsy is not indicated. The expected finding, from MLC generally, is spongiform vacuolation of the outermost myelin lamellae without inflammation or demyelination. No MLC3 neuropathological material has been reported.

**Genetic testing.**

| Modality | Utility for MLC3 |
|---|---|
| <i class="fa-circle-check"></i> Exome or genome sequencing with indel-aware calling | preferred; resolves 3 bp in-frame duplications |
| Leukodystrophy or MLC gene panel | useful only if it covers GPRC5B and reports small insertions; panels tuned to SNVs will miss MLC3 |
| Single-gene GPRC5B sequencing | reasonable after MLC1 and HEPACAM are negative in an MRI-confirmed case |
| <i class="fa-circle-xmark"></i> Chromosomal microarray | will not detect either pathogenic allele; may detect unrelated 16p CNVs spanning the gene |
| <i class="fa-circle-xmark"></i> Karyotype, FISH | not applicable |
| <i class="fa-circle-xmark"></i> mtDNA testing | not applicable |
| <i class="fa-circle-xmark"></i> Repeat expansion testing | not applicable |

<i class="fa-lightbulb"></i> The testing recommendation follows directly from the variant spectrum. Because the only two pathogenic alleles are 3 bp insertions in a single exon, any pipeline tuned for single-nucleotide variants can miss MLC3 entirely. This is a plausible reason the subtype is underascertained, and re-analysis of unsolved MRI-confirmed MLC cohorts with indel-aware calling is a concrete next step.

**Omics-based diagnostics.** <i class="fa-circle-xmark"></i> None established. RNA sequencing is unlikely to be informative because the variants are in-frame and do not affect splicing. No proteomic, metabolomic, epigenomic or liquid biopsy approach applies.

**Clinical criteria.** No formal society diagnostic criteria exist for MLC. Diagnosis rests on the MRI pattern plus macrocephaly plus a confirmatory genotype, as applied in GeneReviews NBK1535.

**Differential diagnosis.** The differential for a leukodystrophy with macrocephaly reduces to three conditions separable on imaging and biochemistry: *"The main differential diagnosis of leukodystrophy associated with macrocephaly consists of Alexander disease, Canavan disease, and megalencephalic leukodystrophy with subcortical cysts. Distinguishing imaging characteristics of Alexander disease are an apicoposterior gradient of white matter involvement and a periventricular T2-hypointense rim"* ([PMID: 34723085](https://pubmed.ncbi.nlm.nih.gov/34723085/)).

| Condition | Gene | Distinguishing feature |
|---|---|---|
| Alexander disease | GFAP, AD | frontal-predominant (apicoposterior) gradient, periventricular T2-hypointense rim, basal ganglia and brainstem signal change with contrast enhancement, Rosenthal fibres on histology ([PMID: 34723085](https://pubmed.ncbi.nlm.nih.gov/34723085/), [PMID: 29191363](https://pubmed.ncbi.nlm.nih.gov/29191363/), [PMID: 38540409](https://pubmed.ncbi.nlm.nih.gov/38540409/)) |
| Canavan disease | ASPA, AR | elevated N-acetylaspartate on MR spectroscopy, N-acetylaspartic aciduria from aspartoacylase deficiency ([PMID: 17196380](https://pubmed.ncbi.nlm.nih.gov/17196380/)) |
| L-2-hydroxyglutaric aciduria | L2HGDH, AR | subcortical leukoencephalopathy with macrocephaly, ataxia, epilepsy, pyramidal and extrapyramidal signs; excluded by organic acids in urine, blood or CSF ([PMID: 19642038](https://pubmed.ncbi.nlm.nih.gov/19642038/)) |
| RNASET2-related cystic leukoencephalopathy | RNASET2, AR | bilateral anterior temporal subcortical cysts copying the MLC pattern, but *"without megalencephaly"* and with multifocal lobar white matter lesions; overlaps Aicardi-Goutieres syndrome and congenital CMV ([PMID: 27091087](https://pubmed.ncbi.nlm.nih.gov/27091087/)) |
| Vanishing white matter | EIF2B1-5, AR | white matter rarefaction toward CSF signal, episodic deterioration after febrile illness or head trauma, no temporal cysts |

<i class="fa-triangle-exclamation"></i> A diagnostic pitfall is documented: a preschool girl with the classic MLC imaging pattern had no pathogenic variant in known MLC genes on exome sequencing, and instead carried a heterozygous SMARCA2 splice-site variant classified as likely pathogenic by the testing laboratory. Two-year follow-up supported classic MLC despite the discordant molecular finding ([PMID: 42587552](https://pubmed.ncbi.nlm.nih.gov/42587552/)). When imaging is pathognomonic, a discordant variant should not override it.

**Screening.** <i class="fa-circle-xmark"></i> No newborn screening. No carrier screening (the mechanism is de novo dominant, so parental carrier testing is uninformative). Cascade testing is appropriate only in the offspring of an affected adult.

---

## 11. Outcome and prognosis

**Survival and mortality.** <i class="fa-circle-xmark"></i> No survival rate, life expectancy figure or mortality rate has been published for MLC3 or for MLC generally. With n = 3 and the oldest annotated feature being adult-onset dementia, the available data indicate survival into adulthood. No disease-specific mortality statistic exists. This is a genuine gap: no MLC registry has published survival analysis.

**Morbidity and disability.** The dominant burden is motor. Patients either never achieve independent ambulation or lose it during the first or second decade (HP:0002505, 2/2 in the annotated series). Spasticity affects both upper and lower limbs (3/3 each). Dysarthria (3/3) limits communication. Dysphagia appears late in some. Epilepsy requires ongoing management. Cognitive function is preserved into childhood and declines in adulthood, reaching dementia (3/3, adult onset).

Patient and caregiver priorities map onto this: motor dysfunction was most burdensome for 74% of caregivers and 58% of patients, followed by communication and activities of daily living ([PMID: 42025183](https://pubmed.ncbi.nlm.nih.gov/42025183/)).

**Quality of life measures.** <i class="fa-circle-xmark"></i> No EQ-5D, SF-36 or PROMIS data for MLC. The inventory of patient and family perspectives ([PMID: 42025183](https://pubmed.ncbi.nlm.nih.gov/42025183/)) is the only systematic patient-reported dataset and should anchor outcome selection in any future trial.

**Complications.** Epilepsy, with the usual risks of status epilepticus and injury. Transient deterioration after minor head trauma, which can present as acute motor decline, seizures or rarely coma. Loss of ambulation with its secondary consequences (contractures, reduced bone density, respiratory complications in advanced disease). Dysphagia with aspiration risk. Psychiatric manifestations are documented in MLC: a psychotic episode in an 11-year-old with homozygous MLC1 mutation responded to risperidone added to valproic acid ([PMID: 39039223](https://pubmed.ncbi.nlm.nih.gov/39039223/)), and depression is annotated at 1/3 in MLC3.

**Recovery potential.** <i class="fa-circle-check"></i> This is the most hopeful result in the field. The Mlc1-null gene therapy experiment shows that edema and motor deficits are a reversible physiological state after symptom onset: *"Despite the late-stage intervention, in vivo magnetic resonance imaging revealed normalization of water accumulation"* and motor deficits were reversed ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)). The therapeutic window does not close at diagnosis. <i class="fa-triangle-exclamation"></i> Demonstrated in the MLC1 loss-of-function model, not in MLC3.

**Prognostic factors.** <i class="fa-circle-xmark"></i> None validated. Clinico-radiological dissociation ([PMID: 42602541](https://pubmed.ncbi.nlm.nih.gov/42602541/)) means MRI severity is a poor predictor of functional status, so imaging should not be used prognostically. No prognostic biomarker exists.

---

## 12. Treatment

<i class="fa-circle-xmark"></i> **There is no approved disease-modifying treatment for any form of MLC**, including MLC3. The statement is explicit in the literature: MLC *"is an ultrarare, infantile-onset leukodystrophy characterized by white matter edema for which there is no treatment"* ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)). A ClinicalTrials.gov query for MLC returns two observational studies only (NCT03047369 Myelin Disorders Biorepository, NCT02699190 LeukoSEQ). A query for GPRC5B returns zero records.

**Current management is supportive and identical across MLC subtypes.**

| Intervention | NCIT | Role in MLC3 |
|---|---|---|
| <i class="fa-pills"></i> Antiseizure medication (valproic acid, levetiracetam) | NCIT:C264 (anticonvulsant agent) | standard seizure management; no MLC-specific agent |
| <i class="fa-heart-pulse"></i> Physical therapy | NCIT:C15415 | motor function, contracture prevention; priority outcome domain |
| Occupational therapy | NCIT:C15349 | activities of daily living |
| Speech and language therapy | NCIT:C15402 | dysarthria, dysphagia management |
| Supportive care | NCIT:C15277 | nutrition, mobility aids, respiratory care |
| <i class="fa-dna"></i> Genetic counselling | NCIT:C15291 | 50% offspring risk, low sibling recurrence risk |
| Periodic brain MRI (about every 5 years) | NCIT:C16809 (magnetic resonance imaging) | monitoring; not prognostic |
| Avoidance of contact sports and head trauma | n/a | prevents trauma-precipitated deterioration |

**Pharmacogenomics.** <i class="fa-circle-xmark"></i> No PharmGKB or CPIC entry relates GPRC5B genotype to drug response. Standard antiseizure medication pharmacogenomics (for example HLA-B*15:02 and carbamazepine) applies as it would to any patient, with no MLC3-specific consideration.

### Why the therapeutic modality inverts for MLC3

<i class="fa-lightbulb"></i> This is the most consequential translational point in the report. AAV-delivered MLC1 cDNA under an astrocyte-specific promoter rescued brain edema and motor function in Mlc1-null mice ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)), with astrocyte-driven expression sustained up to one year. That works because MLC1 disease is loss of function: *"More than 75% of diagnosed cases result from biallelic loss-of-function mutations in the astrocyte-specific gene MLC1"* ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)).

MLC3 runs the other way. Adding GPRC5B would add to the pool of mature receptor that is already in excess, worsening VRAC inhibition. **Gene replacement is contraindicated for MLC3.** The rational strategies follow from the mechanism:

| Strategy | Rationale | Status |
|---|---|---|
| Allele-selective knockdown (ASO or siRNA against the duplicated allele) | directly lowers the excess mature receptor; the Gprc5b null mouse is phenotypically silent, which is encouraging tolerability data | <i class="fa-circle-question"></i> not attempted |
| GPRC5B-Fyn interface blockade | disrupting Fyn binding to GPRC5B abolishes VRAC inhibition ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/)) | <i class="fa-circle-question"></i> no compound |
| Fyn kinase inhibition | removes the kinase arm; broad-spectrum Src inhibition carries off-target risk | <i class="fa-circle-question"></i> untested in MLC |
| GPRC5B dimerisation blockade | a small molecule exists: *"we identified a small molecule inhibitor of both GPRC5B and GPRC5C dimerization, K303MP20"* ([PMID: 42544579](https://pubmed.ncbi.nlm.nih.gov/42544579/)); MLC1 inhibits GPRC5B *"likely through interference with GPRC5B oligomerization"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)), so a dimerisation blocker mimics the physiological brake | <i class="fa-lightbulb"></i> repurposing candidate, untested in brain |
| LRRC8A-directed therapy | <i class="fa-circle-xmark"></i> poor target: astrocyte-specific Lrrc8a knockout mice have normal brain water content and no myelin vacuolization ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)), and the channel is structurally intact in disease | ruled out on mechanism |
| IL-1 antagonism (anakinra, canakinumab) | two MLC1 patients showed decreased brain volume and improved cognition on anakinra with no adverse effects ([PMID: 37172460](https://pubmed.ncbi.nlm.nih.gov/37172460/)); n = 2, uncontrolled | <i class="fa-scale-balanced"></i> weak evidence, untested in MLC3 |

<i class="fa-triangle-exclamation"></i> Blocking GPRC5B signalling output may be insufficient, because the mutants *"retain normal constitutive activity"* ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)). The pathogenic quantity is receptor abundance at the junctional membrane. This argues for abundance-lowering (knockdown) or interaction-blocking (Fyn interface, dimerisation) approaches over signalling antagonism.

**Treatment outcomes and adverse events.** <i class="fa-circle-xmark"></i> No response rate or adverse event data for MLC3, since no treatment has been given. For context on the feasibility of trials in rare leukodystrophy, the guanabenz trial in vanishing white matter enrolled 33 patients, reported 63 serious adverse events in 25 patients with hallucinations in 18 of 33, and showed a reduced risk of losing walking ability against matched historical controls (HR 0.33, 95% CI 0.16-0.69, log-rank p = 0.0061) ([PMID: 42586097](https://pubmed.ncbi.nlm.nih.gov/42586097/)). That design, a single-arm trial matched to registry controls, is the realistic template for an ultrarare disease. For MLC3 specifically, with three known patients worldwide, even that design is not currently feasible, and any intervention would be n-of-1.

---

## 13. Prevention

**Primary prevention.** <i class="fa-circle-xmark"></i> Not possible. De novo variants cannot be prevented by any known intervention. No modifiable risk factor exists.

**Secondary prevention (early detection).** <i class="fa-circle-xmark"></i> No population screening is justified at a prevalence below 1 per 100,000,000. MLC3 is not on any newborn screening panel and should not be: the condition has no treatment, no biochemical marker, and no demonstrated benefit from presymptomatic detection. The practical form of early detection is prompt brain MRI in any infant with macrocephaly and developmental delay, followed by indel-aware sequencing when the MLC pattern is seen.

**Tertiary prevention.** This is where prevention actually operates in MLC3:

- Avoidance of contact sports and situations with head injury risk, because minor head trauma can precipitate transient motor deterioration, seizures or rarely coma.
- Adherence to antiseizure medication to prevent status epilepticus.
- Physical therapy to delay contracture and preserve ambulation.
- Swallowing assessment to prevent aspiration once dysphagia appears.
- Periodic brain MRI (about every 5 years) for monitoring.

**Genetic screening and reproductive options.** For an affected adult with MLC3, offspring risk is 50%, so prenatal diagnosis and preimplantation genetic testing (PGT-M) are both technically available once the familial variant is known. For the parents of an affected child, recurrence risk is low (germline mosaicism only), and prenatal testing in a subsequent pregnancy is a reasonable option for reassurance. <i class="fa-triangle-exclamation"></i> Carrier screening is not applicable and parental testing for carrier status is uninformative, a counselling point that differs from classic MLC1-related MLC.

**Immunization.** <i class="fa-circle-xmark"></i> Not applicable. No vaccine strategy relates to MLC3. Routine childhood immunisation proceeds normally.

**Public health and environmental interventions.** <i class="fa-circle-xmark"></i> Not applicable.

**Prophylaxis.** <i class="fa-circle-xmark"></i> No preventive medication exists.

---

## 14. Other species and natural disease

**Orthologous genes.** GPRC5B belongs to the GPRC5/RAIG family, which is **vertebrate-restricted**. No ortholog exists in Drosophila melanogaster, Caenorhabditis elegans or Saccharomyces cerevisiae, which removes invertebrate genetics from the available toolkit for this gene.

| Species | NCBI Taxon | Gene symbol | NCBI Gene ID | Database |
|---|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | GPRC5B | 51704 | reference |
| Mus musculus | NCBITaxon:10090 | Gprc5b | 64297 | MGI:1927596 |
| Rattus norvegicus | NCBITaxon:10116 | Gprc5b | 140929 | RGD |
| Danio rerio | NCBITaxon:7955 | gprc5bb | 558229 | ZFIN |
| Bos taurus | NCBITaxon:9913 | GPRC5B | 538881 | NCBI Gene |
| Canis lupus familiaris | NCBITaxon:9615 | GPRC5B | 489289 | NCBI Gene |

**Natural disease in other species.** <i class="fa-circle-xmark"></i> **None.** OMIA records no naturally occurring GPRC5B-related leukodystrophy in any species. No breed-associated condition exists, so no VBO identifier applies. There is no veterinary relevance.

**Comparative pathology.** No cross-species comparison is possible for MLC3 itself, because no animal carries the TM4 duplication naturally or experimentally. Comparative pathology within MLC generally is informative: Glialcam knock-in mice carrying patient variants (GlialcamArg92Trp/+ dominant and GlialcamLys68Met/Thr132Asn recessive) show vacuolization in anterior commissural white matter at 1 month and cerebellar white matter at 3 to 6 months, with the recessive model more severely affected at 9 months, matching the human genotype-phenotype relationship ([PMID: 31372844](https://pubmed.ncbi.nlm.nih.gov/31372844/)). This establishes that mouse white matter can reproduce the human MLC vacuolation phenotype when the correct allele is modelled, which supports the feasibility of a GPRC5B knock-in.

**Evolutionary conservation of the mechanism.** The downstream machinery is more broadly conserved than the receptor. LRRC8-family channels and the regulatory volume decrease response are present across vertebrates and beyond. The receptor-level brake (GPRC5B-Fyn) appears to be a vertebrate innovation layered onto an older volume-regulation system, which is consistent with the gene family's distribution. This is an inference from the ortholog distribution and not a tested phylogenetic claim.

**Transmission.** <i class="fa-circle-xmark"></i> Not applicable. MLC3 has no zoonotic potential and no cross-species susceptibility. It is a constitutional genetic disorder.

---

## 15. Model organisms

**Existing models of GPRC5B.**

| Model | Allele | Phenotype | Relevance to MLC3 |
|---|---|---|---|
| Mouse knockout | Gprc5b-tm1a(EUCOMM)Wtsi (MGI:1927596) | homozygous viable; IMPC reports 0 significant phenotypes across 21 of 24 tested systems; no white matter phenotype | <i class="fa-circle-xmark"></i> wrong direction of effect; models the therapeutic goal |
| Mouse knockout | Gprc5b-tm1Yhir | partial neonatal and postnatal lethality, decreased locomotor activity; no white matter phenotype reported | <i class="fa-circle-xmark"></i> wrong direction of effect |
| Mouse knockout (behavioural) | Gprc5b KO | resilient to retinoic acid-induced depressive-like behaviour; larger pool of proliferative neuronal stem cells; GPRC5B mediates RA-induced inhibition of adult hippocampal neurogenesis ([PMID: 41204039](https://pubmed.ncbi.nlm.nih.gov/41204039/)) | informative about GPRC5B biology, not about MLC3 |
| Mouse transgenic (overexpression) | heterozygous GPRC5B-transgenic C57BL/6, bone marrow transplant into Ldlr-/- | increased macrophage infiltration in atherosclerotic plaque ([PMID: 41043569](https://pubmed.ncbi.nlm.nih.gov/41043569/)) | the only gain-of-expression GPRC5B mouse, studied in vasculature with no brain phenotype assessed |
| Knock-in of p.Ile176dup or p.Ala177dup | <i class="fa-circle-xmark"></i> does not exist | n/a | **the single most actionable missing resource** |
| Patient-derived lymphoblasts | from all three MLC3 patients | increased GPRC5B protein, normal MLC1, strongly decreased TRPV4, impaired regulatory volume decrease ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)) | <i class="fa-circle-check"></i> the only patient-derived MLC3 model; directly usable for VUS reclassification |
| Primary astrocyte GPRC5B knockdown | rat and mouse primary astrocytes | *"a reduction of GPRC5B levels in primary astrocytes downregulated MLC proteins, leading to an impaired activation of ClC-2 and VRAC"* ([PMID: 34100078](https://pubmed.ncbi.nlm.nih.gov/34100078/)) | informative about GPRC5B dosage in the right cell type |
| Heterologous expression (HeLa, HEK) | mutant GPRC5B constructs | enhanced maturation, increased plasma membrane stability, increased GlialCAM affinity, junctional localisation ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)) | <i class="fa-circle-check"></i> the system that defined the molecular lesion |

<i class="fa-triangle-exclamation"></i> **The central modelling problem for MLC3 is that every available genetic mouse model has the wrong direction of effect.** The Gprc5b nulls remove the protein; the disease adds it. Reading the null positively, its phenotypic silence (homozygous viable, 0 significant IMPC phenotypes) is encouraging safety data for a knockdown therapeutic, since substantial loss of GPRC5B appears tolerated in mammals.

**Models of MLC usable for mechanism and therapy, from other subtypes.**

- **Mlc1-null mouse**: the workhorse for MLC pathophysiology and the vehicle for the gene therapy result ([PMID: 40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/)). Also shows altered astrocyte mechanics (softer cells, fewer focal adhesions, dysregulated cytoskeletal pathways, [PMID: 41331492](https://pubmed.ncbi.nlm.nih.gov/41331492/)) and altered swelling-induced calcium signalling with an increased baseline calcium level and slower response to large hypotonic shocks ([PMID: 42661719](https://pubmed.ncbi.nlm.nih.gov/42661719/)).
- **Glialcam knock-in mice**: dominant (Arg92Trp/+) and recessive (Lys68Met/Thr132Asn) alleles reproduce the human inheritance-dependent severity difference, with white matter vacuolization appearing at 1 month and progressing ([PMID: 31372844](https://pubmed.ncbi.nlm.nih.gov/31372844/)). This is the template a GPRC5B knock-in should follow.
- **Astrocyte-specific Lrrc8a knockout mouse**: the informative negative. Normal brain water content, no myelin vacuolization, preserved MLC protein expression ([PMID: 41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/)).
- **Patient iPSC-derived astrocytes (MLC1)**: show impaired volume regulation, cytoplasmic vacuolation, altered EGF receptor expression, endosomal alterations, increased proliferation, and abnormal EAAT1, GFAP, Cx43, AQP4 and Kir4.1 with impaired potassium currents ([PMID: 41371307](https://pubmed.ncbi.nlm.nih.gov/41371307/)). A second iPSC study found MLC-characteristic vacuoles in MLC1-altered iPSC-derived astrocytes absent from controls ([PMID: 41888865](https://pubmed.ncbi.nlm.nih.gov/41888865/)). <i class="fa-lightbulb"></i> This platform transfers directly to MLC3: reprogramming patient fibroblasts to astrocytes would give the first human astrocytic MLC3 model.
- **In utero electroporation of mutant hepaCAM into mouse cortical astrocytes**: used to show altered subcellular distribution, loss of association with Connexin 43 and CLC-2, and reduced association with KCNQ2 ([PMID: 42649352](https://pubmed.ncbi.nlm.nih.gov/42649352/), [PMID: 40894676](https://pubmed.ncbi.nlm.nih.gov/40894676/)), with small but significant increases in astrocyte morphological complexity distinct from the knockout phenotype, suggesting a gain-of-function mechanism for dominant HEPACAM variants ([PMID: 42922687](https://pubmed.ncbi.nlm.nih.gov/42922687/)). The same viral and proteomic approach applied to GPRC5B TM4-duplication constructs would test the mechanism in vivo in months rather than the years a knock-in line requires.

**Research applications.** With a GPRC5B knock-in mouse, the testable questions are whether the TM4 duplication produces white matter vacuolation and macrocephaly, whether VRAC gating is suppressed in situ in astrocytes, whether allele-selective knockdown reverses the phenotype, and whether reversibility holds for a gain-of-function lesion as it does for the MLC1 loss-of-function model. None of these can be addressed with current resources.

**Model databases.** MGI (Gprc5b, MGI:1927596), IMPC, IMSR, RGD, ZFIN, Alliance of Genome Resources, Cellosaurus. <i class="fa-triangle-exclamation"></i> The Alliance of Genome Resources ortholog API returned null field values for all seven results during this investigation, so the ortholog table in section 14 was assembled from NCBI Gene records.

---

## Mechanistic model and interpretation

The coherent story is that MLC is a disease of one astrocytic signalling node, and the four genes are four ways to break it.

GPRC5B sits at the astrocyte endfoot and applies a brake to VRAC. It binds LRRC8A and recruits Fyn, which phosphorylates LRRC8A Y362 and prevents the intersubunit rearrangement that opens the channel. MLC1 restrains GPRC5B by interfering with its oligomerisation. GlialCAM organises the complex at cell-cell junctions. AQP4 handles the water flux at the same compartment. In health these components balance: the astrocyte swells with an osmotic load, VRAC opens, chloride and organic osmolytes leave, and the cell recovers its volume.

Each MLC genotype pushes free, VRAC-inhibiting GPRC5B upward or removes the water pathway downstream. Biallelic MLC1 loss of function (76% of MLC) releases GPRC5B from its oligomerisation brake. GlialCAM loss of function (22%) disorganises the complex. GPRC5B TM4 duplication (under 1%) adds mature receptor directly through enhanced folding, longer membrane residence and tighter GlialCAM binding. All three end in the same place: VRAC that will not gate open, failed regulatory volume decrease at the perivascular endfoot, water accumulating in myelin lamellae, and a brain that is large, white-matter-bright on MRI, and cystic in the anterior temporal lobes.

Two results constrain this model rather than supporting it, and both make it sharper. The astrocyte-specific Lrrc8a knockout has normal brain water and no vacuolization, so the lesion is bad gating of a present channel and not channel absence. The MLC3 mutants have normal constitutive activity per molecule, so the lesion is receptor abundance and placement and not receptor overactivity. Together they locate the therapeutic target precisely: the GPRC5B-Fyn interaction and the size of the mature GPRC5B pool, with LRRC8A and GPRC5B signalling output both ruled out.

| Claim | Evidence type | Strength |
|---|---|---|
| GPRC5B causes MLC3 | human clinical, 3 unrelated de novo patients | <i class="fa-circle-check"></i> established |
| Allelic spectrum is two TM4 duplications | human clinical + ClinVar + gnomAD; P = 0.0027 clustering | <i class="fa-circle-check"></i> established |
| Mechanism is not haploinsufficiency | population genetics (pLI 0.005, LOEUF 0.808) + mouse null | <i class="fa-circle-check"></i> established |
| Gain of mature receptor at the membrane | in vitro, heterologous expression | <i class="fa-circle-check"></i> established |
| GPRC5B-Fyn-LRRC8A axis gates VRAC | in vitro + primary astrocytes | <i class="fa-circle-check"></i> established |
| GPRC5B protein at the astrocyte endfoot | human brain tissue | <i class="fa-circle-check"></i> established |
| Endfoot swelling causes the MRI phenotype in MLC3 | inferred from MLC1 and GlialCAM models | <i class="fa-circle-question"></i> inferred |
| Reversibility applies to MLC3 | demonstrated only for Mlc1-null | <i class="fa-circle-question"></i> untested |
| Knockdown is therapeutic for MLC3 | inferred from direction of effect and null mouse tolerability | <i class="fa-circle-question"></i> untested |

### Supported hypotheses

1. **GPRC5B TM4 duplications cause MLC3 through a mechanism other than haploinsufficiency.** Supported by gnomAD constraint (pLI 0.005, LOEUF 0.808), the silent mouse null, and the demonstration of increased GPRC5B protein in patient lymphoblasts.
2. **The two pathogenic alleles cluster in TM4 beyond chance.** Supported at P = 0.0027 for TM4 co-localization and P = 0.0050 for adjacency, with both alleles absent from 1,461,786 gnomAD alleles.
3. **GPRC5B is the convergence point of MLC genetics.** Supported by the demonstration that MLC1 sequesters GPRC5B and that GPRC5B-Fyn phosphorylation of LRRC8A Y362 blocks VRAC gating.
4. **MLC3 is classic, non-remitting MLC.** Supported by 11 HPO features at 3/3, the GeneReviews classification, and the explicit contrast with the remitting MLC2B and MLC4 phenotypes.

### Refuted hypotheses

1. <i class="fa-circle-xmark"></i> **GPRC5B is functionally separate from the MLC1/GlialCAM complex.** This was suggested by a STRING network query in which GPRC5B had degree 0. The result is uninformative: under an Erdős-Rényi null at the observed density (14 genes, 18 edges, p_edge = 0.198), the expected number of zero-degree nodes is 0.80 and the observed 2 gives P = 0.19. AQP4 also scored zero. Direct experiment refutes the hypothesis outright ([PMID: 42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/), [PMID: 35628339](https://pubmed.ncbi.nlm.nih.gov/35628339/)).
2. <i class="fa-circle-xmark"></i> **GPRC5B is not astrocyte-associated, so MLC3 white matter selectivity must come from context.** This rested on the HPA RNA-level "low cell type specificity" call. The primary source states that GPRC5B protein is expressed in astrocyte endfeet in human brain ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)). Transcript-level specificity metrics are weak evidence about protein localisation.

---

## Evidence base

| PMID | What it establishes | Role |
|---|---|---|
| [37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/) *Aquaporin-4 and GPRC5B: old and new players in controlling brain oedema* | Primary MLC3 description: two de novo heterozygous GPRC5B variants in three unrelated patients; GPRC5B protein at astrocyte endfeet in human brain; disrupted cell volume regulation in patient lymphoblasts | foundation for sections 1, 3, 4, 7 |
| [41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/) *Regulation of the orphan G-protein-coupled receptor GPRC5B by MLC1 and GlialCAM* | Mutants show enhanced maturation, increased plasma membrane stability, normal constitutive activity, increased GlialCAM affinity, junctional localisation; MLC1 inhibits GPRC5B constitutive activity via oligomerisation interference | defines the molecular lesion (chain steps 2-3) |
| [42879478](https://pubmed.ncbi.nlm.nih.gov/42879478/) *A GPRC5B-Fyn signaling axis regulates VRAC activity by targeting LRRC8A* | GPRC5B binds LRRC8A, recruits Fyn, suppresses hypotonicity-evoked VRAC activation via Y362; blocks intersubunit rearrangement without changing channel expression; MLC1 partially sequesters GPRC5B | closes the mechanism (steps 4-6) and establishes convergence |
| [38487253](https://pubmed.ncbi.nlm.nih.gov/38487253/) *MLC: a variant update and review of the literature* | 151 MLC1, 29 GLIALCAM, 2 GPRC5B, 1 AQP4 unique variants across 508 MRI-confirmed patients; GPRC5B form is classic MLC | quantifies rarity and assigns phenotype class |
| [40051162](https://pubmed.ncbi.nlm.nih.gov/40051162/) *Gene therapy rescues brain edema and motor function in a mouse model of MLC* | Late-stage AAV MLC1 replacement normalised water accumulation and reversed locomotor deficits in Mlc1-/- mice; no treatment exists for MLC; more than 75% of cases are biallelic MLC1 LoF | establishes reversibility and the modality contrast |
| [41654199](https://pubmed.ncbi.nlm.nih.gov/41654199/) *Astrocyte-specific deletion of LRRC8A causes neurological dysfunction but not chronic white matter edema* | Astrocyte-specific Lrrc8a KO has normal brain water, no myelin vacuolization, preserved MLC proteins; names all four MLC genes as VRAC-modulating | the boundary condition that rules out LRRC8A as a target |
| [34100078](https://pubmed.ncbi.nlm.nih.gov/34100078/) *Identification of the GlialCAM interactome* | Reducing GPRC5B in primary astrocytes downregulates MLC proteins and impairs ClC-2 and VRAC activation | GPRC5B dosage controls the relevant channels in the right cell type |
| [35628339](https://pubmed.ncbi.nlm.nih.gov/35628339/) *GPR37 receptors and MLC* | Validated GPRC5B as a GlialCAM interactor | physical evidence of complex membership; refutes the STRING zero-degree reading |
| [42025183](https://pubmed.ncbi.nlm.nih.gov/42025183/) *Patient and family perspectives on clinical outcomes in therapy trials in MLC* | Motor dysfunction most burdensome for 74% of caregivers and 58% of patients across 83 patients | sets the priority outcome for trials |
| [41483250](https://pubmed.ncbi.nlm.nih.gov/41483250/) *MLC: a multicenter Italian experience* | 33-patient cohort, 27 MLC1, 6 HEPACAM, 0 GPRC5B; defines the improving phenotype MLC3 does not have | independent rarity check and phenotype contrast |
| [34723085](https://pubmed.ncbi.nlm.nih.gov/34723085/) *Alexander disease* | Macrocephalic leukodystrophy differential is Alexander, Canavan, MLC; Alexander has an apicoposterior gradient and periventricular T2-hypointense rim | anchors the differential diagnosis |
| [27091087](https://pubmed.ncbi.nlm.nih.gov/27091087/) | RNASET2 cystic leukoencephalopathy copies the cyst pattern without megalencephaly | the closest imaging mimic |
| [17196380](https://pubmed.ncbi.nlm.nih.gov/17196380/) | Canavan disease is aspartoacylase deficiency with N-acetylaspartic aciduria | biochemical exclusion |
| [19642038](https://pubmed.ncbi.nlm.nih.gov/19642038/) | L-2-hydroxyglutaric aciduria phenotype overlaps MLC; excluded by organic acids | biochemical exclusion |
| [42544579](https://pubmed.ncbi.nlm.nih.gov/42544579/) | K303MP20 inhibits GPRC5B and GPRC5C dimerisation | proves pharmacological tractability of the target |
| [31372844](https://pubmed.ncbi.nlm.nih.gov/31372844/) | Dominant and recessive Glialcam knock-in mice reproduce human severity differences with white matter vacuolization from 1 month | template for a GPRC5B knock-in |
| [41371307](https://pubmed.ncbi.nlm.nih.gov/41371307/) | MLC1 patient iPSC astrocytes show impaired volume regulation, vacuolation, and Kir4.1 dysfunction with impaired potassium currents | human astrocyte platform; mechanism for seizures |
| [37172460](https://pubmed.ncbi.nlm.nih.gov/37172460/) | Anakinra in two MLC1 patients reduced brain volume and improved cognition | weak, uncontrolled evidence for an anti-inflammatory arm |
| [42587552](https://pubmed.ncbi.nlm.nih.gov/42587552/) | Discordant SMARCA2 finding in a patient with classic MLC imaging | the diagnostic pitfall |
| [42602541](https://pubmed.ncbi.nlm.nih.gov/42602541/) | Clinico-radiological dissociation: severe imaging with retained ambulation at 12 y | imaging is a poor prognostic marker |
| [42627292](https://pubmed.ncbi.nlm.nih.gov/42627292/) | Astrocyte-derived EV proteome mirrors the GlialCAM interactome including GPRC5B | independent proteomic support for the complex |
| [42586097](https://pubmed.ncbi.nlm.nih.gov/42586097/) | Guanabenz trial in vanishing white matter: 33 patients, HR 0.33 (95% CI 0.16-0.69) for loss of walking against historical controls | realistic trial design template for an ultrarare leukodystrophy |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **n = 3.** Every clinical statement about MLC3 derives from three patients in one publication. All HPO frequencies have denominator 3. Apparent complete penetrance for 11 features is what three patients can show, which is not the same as population penetrance. Milder or atypical presentations are likely to exist and have not been ascertained.

<i class="fa-triangle-exclamation"></i> **Most of the causal chain downstream of VRAC is inferred for MLC3.** Steps 1 to 7 are demonstrated (in patient cells, heterologous systems and primary astrocytes). Steps 8 to 11, from endfoot swelling to the clinical phenotype, are inferred by analogy with MLC1 and GlialCAM models. No GPRC5B knock-in animal has been examined histologically, so no step of the chain has been demonstrated in vivo for this gene.

<i class="fa-triangle-exclamation"></i> **No MLC3 disease model exists.** The two available Gprc5b mouse alleles are nulls, which model the intended direction of treatment rather than the disease. The one gain-of-expression GPRC5B mouse was studied in atherosclerosis with no brain assessment.

<i class="fa-triangle-exclamation"></i> **No experimental GPRC5B structure.** The structural interpretation of the TM4 duplication (helical register shift, repacking against TM3 and TM5) is geometric inference. No PDB entry exists for GPRC5B, and no structure of the GPRC5B-LRRC8A complex exists.

<i class="fa-triangle-exclamation"></i> **No survival, mortality or validated quality-of-life data** for MLC3 or for MLC generally. Section 11 reports this as absent rather than estimating it.

<i class="fa-triangle-exclamation"></i> **Database access failures during this investigation,** recorded for transparency: OMIM returned HTTP 403, so OMIM content was obtained through the MedGen 1841261 mirror and is paraphrased rather than quoted verbatim; orpha.net HTML was bot-blocked and api.orphadata.com was used instead; the WHO ICD-11 API returned 401 without OAuth credentials; the SNOMED CT concept 703536004 was not independently verified; the Alliance of Genome Resources ortholog API returned null field values for all results, so the ortholog table was built from NCBI Gene.

<i class="fa-triangle-exclamation"></i> **One conclusion in this report was corrected during verification.** An intermediate finding concluded from Human Protein Atlas RNA data that GPRC5B is not astrocyte-associated, and inferred that MLC3's white matter selectivity must come from context rather than from where the protein sits. The primary source states that GPRC5B protein is at astrocyte endfeet in human brain. The original claim rested on a transcript-level cell-type specificity metric, which is weak evidence about protein localisation. The corrected statement is in section 7. The methodological point generalises: RNA-level specificity calls should not be used to argue against protein-level localisation determined in tissue.

<i class="fa-circle-xmark"></i> **Confirmed absent for MLC3:** environmental or infectious contribution; epigenetic mechanism or episignature; metabolic or lipidomic signature; transcriptomic, proteomic, single-cell, spatial or multi-omics dataset; functional genomics screen; naturally occurring disease in any other species; any interventional clinical trial; any approved treatment; any prognostic biomarker; any newborn or population screening program.

---

## Proposed follow-up experiments

1. <i class="fa-flask"></i> **Build a p.Ile176dup knock-in mouse.** This is the rate-limiting resource. The Glialcam knock-in work ([PMID: 31372844](https://pubmed.ncbi.nlm.nih.gov/31372844/)) gives the template, including the timepoints at which to expect white matter vacuolization (1 month anterior commissure, 3 to 6 months cerebellum). Read out brain water by in vivo MRI, myelin vacuolization histologically, and astrocytic VRAC currents electrophysiologically. Primary question: does the gain-of-function lesion reproduce the human phenotype, and is it reversible as the MLC1 loss-of-function lesion is?

2. <i class="fa-flask"></i> **Short-cut the knock-in with in utero electroporation.** Express mutant GPRC5B in mouse cortical astrocytes using the viral and proximity-proteomic approach applied to hepaCAM ([PMID: 42649352](https://pubmed.ncbi.nlm.nih.gov/42649352/), [PMID: 40894676](https://pubmed.ncbi.nlm.nih.gov/40894676/)). This tests whether the mutant receptor mislocalises and recruits Fyn in vivo within months rather than years.

3. <i class="fa-vial"></i> **Reclassify the two MLC3-annotated VUS** (c.535G>C p.Glu179Gln, c.1037G>C p.Arg346Pro) using the patient-lymphoblast regulatory volume decrease assay ([PMID: 37143309](https://pubmed.ncbi.nlm.nih.gov/37143309/)) together with the maturation and membrane-stability readouts ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)). Both VUS sit in ClinVar with no functional evidence, and Glu179 is inside TM4.

4. <i class="fa-dna"></i> **Re-analyse unsolved MRI-confirmed MLC cohorts with indel-aware calling.** Both pathogenic alleles are 3 bp insertions in a single exon, a class that SNV-tuned pipelines miss. If MLC3 is underascertained, this is where the missing patients are. The 508-patient variant database and the unsolved fraction of national leukodystrophy cohorts are the places to look.

5. <i class="fa-pills"></i> **Test allele-selective knockdown in patient-derived cells.** Design ASOs or siRNAs against the duplicated allele and measure restoration of regulatory volume decrease in patient lymphoblasts. The Gprc5b null mouse's phenotypic silence (0 significant IMPC phenotypes, homozygous viable) is supporting tolerability data for a knockdown strategy.

6. <i class="fa-pills"></i> **Test K303MP20 against the MLC3 mechanism.** The GPRC5B/GPRC5C dimerisation inhibitor ([PMID: 42544579](https://pubmed.ncbi.nlm.nih.gov/42544579/)) mimics the physiological brake that MLC1 applies through oligomerisation interference ([PMID: 41314544](https://pubmed.ncbi.nlm.nih.gov/41314544/)). Measure whether it restores VRAC gating in astrocytes expressing mutant GPRC5B, and whether it crosses the blood-brain barrier.

7. <i class="fa-microscope"></i> **Resolve the GPRC5B-LRRC8A complex structurally.** Cryo-EM of the complex with and without the TM4 duplication would convert the geometric inference about helical register into a structural fact and would define the Fyn-recruitment interface as a drug target.

8. <i class="fa-vial"></i> **Reprogram MLC3 patient fibroblasts to iPSC-derived astrocytes.** Two groups have established the platform for MLC1 ([PMID: 41371307](https://pubmed.ncbi.nlm.nih.gov/41371307/), [PMID: 41888865](https://pubmed.ncbi.nlm.nih.gov/41888865/)), with vacuolation, volume dysregulation and Kir4.1 dysfunction as readouts. This would give the first human astrocytic MLC3 model and a drug screening substrate, without waiting for a mouse.

9. <i class="fa-circle-question"></i> **Ask whether focal whole-gene GPRC5B duplication produces an MLC-like phenotype.** 16p copy-number gains spanning GPRC5B exist in ClinVar as contiguous-gene events. If the disease mechanism is gain of receptor, a focal GPRC5B duplication should be phenotypically relevant. Searching DECIPHER and dbVar for small 16p12.3 gains with neurological phenotypes is a cheap test of the model.


## Artifacts

- [OpenScientist final report](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Megalencephalic_Leukoencephalopathy_With_Subcortical_Cysts_3-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 39 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 43 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 10 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0957533` (3 mentions) - the report calls it "MONDO"; MONDO calls it **megalencephalic leukoencephalopathy with subcortical cysts 3**
- `GO:0097450` (2 mentions) - the report calls it "perivascular astrocyte endfeet", "Failed regulatory volume decrease in **perivascular astrocyte endfeet"; GO calls it **astrocyte end-foot**
- `UBERON:0002702` (1 mention) - the report calls it "temporal lobe"; UBERON calls it **middle frontal gyrus**
- `UBERON:0022352` (1 mention) - the report calls it "Subcortical white matter"; UBERON calls it **medial orbital frontal cortex**
- `UBERON:0001872` (1 mention) - the report calls it "Internal capsule"; UBERON calls it **parietal lobe**
- `NCIT:C15415` (1 mention) - the report calls it "<i class="fa-heart-pulse"></i> Physical therapy"; NCIT calls it **Hyperthermia Treatment**
- `NCIT:C15349` (1 mention) - the report calls it "Occupational therapy"; NCIT calls it **Nutrition Research, Water**
- `NCIT:C15402` (1 mention) - the report calls it "Speech and language therapy"; NCIT calls it **Conization**
- `NCIT:C15277` (1 mention) - the report calls it "Supportive care"; NCIT calls it **Mastectomy**
- `NCIT:C15291` (1 mention) - the report calls it "<i class="fa-dna"></i> Genetic counselling"; NCIT calls it **Oophorectomy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000726` (3 mentions) - the report calls it "Dementia", "cognitive decline reaching dementia"; HP calls it **Dementia**, and lists "Progressive dementia" among its other names
- `UBERON:0002316` (2 mentions) - the report calls it "Cerebral white matter"; UBERON calls it **white matter**, and lists "neuronal white matter" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000726` - called "Dementia", "cognitive decline reaching dementia"
- `GO:0097450` - called "perivascular astrocyte endfeet", "Failed regulatory volume decrease in **perivascular astrocyte endfeet"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.