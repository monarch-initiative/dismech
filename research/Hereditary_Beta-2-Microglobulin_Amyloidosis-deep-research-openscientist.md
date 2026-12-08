---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T15:04:59.955708'
end_time: '2026-12-07T16:03:59.436514'
duration_seconds: 3539.48
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Beta-2-Microglobulin Amyloidosis
  mondo_id: MONDO:0971010
  category: Mendelian
  causal_genes: B2M
  omim_id: OMIM:620659
  synonyms: AB2M amyloidosis; Hereditary systemic amyloidosis due to variant beta-2-microglobulin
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
provider_job_id: 17aa2b44-83ee-4cd8-bbc7-55b51028f725
provider_job_url: https://www.openscientist.io/job/17aa2b44-83ee-4cd8-bbc7-55b51028f725
run_metadata:
  job_id: 17aa2b44-83ee-4cd8-bbc7-55b51028f725
citation_count: 19
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 26
  quotes_valid: 26
  relevance_assessed: 25
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 123
  verified: 109
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 109
  labels_matching: 109
  not_configured: 13
  not_configured_terms:
  - OMIM:620659
  - OMIM:241600
  - GARD:0027103
  - UMLS:C5935573
  - DOID:0080929
  - GARD:0021382
  - Orphanet:314652
  - UMLS:C4302669
  - ORDO:314652
  - OMIM:105200
  - ORPHA:314652
  - ORPHA:85446
  - MGI:88127
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Beta-2-Microglobulin Amyloidosis
- **MONDO ID:** MONDO:0971010 (if available)
- **Causal gene(s):** B2M
- **OMIM:** OMIM:620659
- **Synonyms:** AB2M amyloidosis; Hereditary systemic amyloidosis due to variant beta-2-microglobulin
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Beta-2-Microglobulin Amyloidosis** covering all of the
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

# Hereditary beta-2-microglobulin amyloidosis (MONDO:0971010, OMIM:620659, gene B2M)

## Summary

Hereditary beta-2-microglobulin amyloidosis is an adult-onset, autosomal dominant systemic amyloidosis caused by heterozygous germline missense alleles in **B2M** (HGNC:914), the gene encoding beta-2-microglobulin, the invariant light chain of the MHC class I complex. Two causal alleles are published: NM_004048.4:c.286G>A, p.Asp96Asn in precursor numbering, universally written **D76N** in mature-protein numbering ([PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/)), and c.154_155delinsTT, p.Pro52Leu, written **P32L** ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/), [PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/)). The variant protein is secreted, circulates at normal or low concentration, retains its normal immunological function, and converts into cross-beta amyloid fibrils that deposit in the gut wall, heart, peripheral and autonomic nerves and salivary glands. Renal function is normal, which separates the disease from the far commoner dialysis-related amyloidosis caused by wild-type beta-2-microglobulin at sustained high plasma concentration.

The mechanism is a gain of amyloidogenic function with the native fold left intact. Direct computation on deposited coordinates shows that D76N changes the folded structure by only 0.323 Å Cα RMSD against wild type at matched temperature, abolishes the Asp76 to Lys41 charge pairing, and raises mobility by up to 2.4 standard deviations in the D strand, the DE loop and the C-terminal G strand. In the fibril (PDB 8A7T) the ordered core spans residues 6 to 90 of the mature chain with the Cys25-Cys80 disulfide intact and the native Lys41 to residue 76 contact displaced from 3.9 Å to 42.5 Å, so assembly requires near-complete refolding of the immunoglobulin fold inside a closed covalent loop. Position 76 is uniquely amyloidogenic: six other Asp-to-Asn substitutions fail to reproduce the phenotype ([PMID: 26625273](https://pubmed.ncbi.nlm.nih.gov/26625273/)), and saturation mutagenesis found that "residue 76 has a unique ability to drive β2m aggregation in vivo and in vitro" ([PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/)).

Five results from this investigation change how the disease should be curated and diagnosed. Asp76 is not evolutionarily conserved (87.8 % identity across 74 full-length orthologues, rank 54 of 99 positions) and rabbit B2M natively carries Asn76, so conservation-based missense prediction has no signal at this site. Both causal alleles are absent from gnomAD v4 at AN up to 1,461,888, in a gene that is loss-of-function constrained (pLI 0.948) but missense-tolerant (missense Z 1.21). The ClinVar record for D76N is Pathogenic but filed under "Non-Hodgkin lymphoma" and the legacy Ostertag entry, never under OMIM:620659, so a condition-based query returns only variants of uncertain significance. Bone scintigraphy is falsely positive in B2M cardiac amyloid, so the non-invasive transthyretin algorithm misdiagnoses the disease. Organ tropism does not track local B2M transcription (GTEx v8, affected median 950 TPM versus spared 725 TPM, Mann-Whitney p = 0.749, common-language effect size 0.55), which places the tropism determinant in the extracellular matrix and local shear. Fewer than 10 patients in 3 families are published, no clinical trial has ever been registered, and management is supportive with organ transplantation for end-stage failure.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. Disease identity and the numbering hazard

OMIM 620659 is "Amyloidosis, hereditary systemic 6" (AMYLD6), caused by B2M (HGNC:914), gene MIM 109700, NCBI Gene 567, ENSG00000166710 at chr15:44,711,477-44,718,877 (GRCh38). UniProt P61769 lists two distinct B2M diseases: IMD43 (MIM 241600), a recessive loss-of-function immunodeficiency, and AMYLD6 (MIM 620659), described as "mainly characterized by gastrointestinal and cardiac symptoms. Neurologic involvement, sicca syndrome, and carpal tunnel syndrome may also be present. Inheritance is autosomal dominant." UniProt annotates p.Asp96Asn as causal for AMYLD6 with "reduced stability; in contrast to the wild-type, the mutant aggregates into fibrils with classic amyloid-like properties under physiologic solvent conditions".

The B2M precursor carries a 20-residue signal peptide, and HGVS and UniProt number the precursor while the amyloid and structural literature number the mature 99-residue chain. Precursor 96 = mature 76, precursor 52 = mature 32, and the disulfide Cys45-Cys100 in precursor numbering is Cys25-Cys80 in mature numbering. A database search for "D76N" returns nothing; the record is under p.Asp96Asn. This single offset is the most common source of error when retrieving variant records for this disease.

Three entities must be kept apart: the hereditary visceral disease described here; MONDO:0019440 (wild type ABeta2M amyloidosis), the acquired dialysis-related osteoarticular disease with the same fibril protein and no mutation; and OMIM:241600 / IMD43, recessive B2M loss of function with absent MHC class I surface expression and no amyloid.

### <i class="fa-solid fa-chart-column"></i> F2. Both causal alleles are absent from 730,000 people, in a gene that tolerates missense change

A gnomAD v4 GraphQL query returned 570 B2M variants. Neither c.286G>A (D76N) nor c.154_155delinsTT (P32L) is present at a maximum allele number of 1,461,888 (about 730,944 individuals). By the rule of three the upper 95 % bound on allele frequency is 3/1,461,888 = 2.1e-6, fewer than about 1 in 240,000 people. The locus is well covered: p.Lys114Gln (AF 7.1e-5), p.Arg3Cys (2.3e-5) and p.Thr93Asn (1.4e-5) are all observed, so the absence is not a coverage artefact. This satisfies ACMG/AMP criterion PM2.

The constraint profile would not have flagged D76N. B2M has observed/expected loss of function 0.207 (90 % CI 0.094-0.534), pLI 0.948, with 3 observed against 14.5 expected loss-of-function variants, while missense observed/expected is 0.760 (90 % CI 0.650-0.892) with missense Z of only 1.21 and synonymous o/e 0.853. The gene is strongly constrained against truncation, consistent with the recessive MHC class I deficiency phenotype, and close to unconstrained against missense change. D76N cannot be explained as a generic destabilising missense in a missense-intolerant gene. Its pathogenicity is a specific gain of amyloidogenic function that standard constraint metrics miss.

### <i class="fa-solid fa-heart-pulse"></i> F3. Core clinical phenotype: visceral deposition at normal precursor concentration

The index kindred ([PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/)) is described as follows: "We describe a kindred with slowly progressive gastrointestinal symptoms and autonomic neuropathy caused by autosomal dominant, hereditary systemic amyloidosis." The discriminating negative is in the same abstract: "Unlike patients with dialysis-related amyloidosis caused by sustained high plasma concentrations of wild-type β(2)-microglobulin, the affected members of this kindred had normal renal function and normal circulating β(2)-microglobulin values."

The second allele broadens the organ spectrum. In the Portuguese P32L kindred ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)), "Three family members from a Portuguese kinship featured cardiomyopathy, requiring organ transplantation in one case, along with soft tissue involvement; other involvements included gastrointestinal, neuropathic and sicca syndrome." The same paper reports that "Amyloid disease featured lowered serum β2-microglobulin levels with near equal amounts of circulating P32L and wild-type proteins; amyloid deposits were composed exclusively of P32L variant protein."

Three consequences follow. Plasma beta-2-microglobulin is normal or low rather than 20 to 60-fold elevated. Deposition is visceral rather than osteoarticular. The variant alone, at normal plasma concentration, is sufficient to deposit, so pathogenicity is driven by the intrinsic amyloidogenicity of the mutant fold and not by substrate supply. The exclusive variant composition of deposits despite near-equal circulating wild type means mass-spectrometry typing of a biopsy should show the variant peptide.

### <i class="fa-solid fa-database"></i> F4. Two MONDO terms describe one disease

EBI OLS4 returns MONDO:0971010 (amyloidosis, hereditary systemic 6) with cross-references OMIM:620659, GARD:0027103, MedGen 1860723 and UMLS:C5935573, and with no definition and no synonyms. It also returns MONDO:0017810 (variant ABeta2M amyloidosis), synonym "autosomal dominant beta2-microglobulinic amyloidosis", definition "A rare form of amyloidosis characterized by accumulation and extensive visceral deposition of an amyloidogenic variant of beta 2 microglobulin leading to progressive gastrointestinal dysfunction, Sjogren syndrome and autonomic neuropathy", with cross-references DOID:0080929, GARD:0021382, Orphanet:314652, SNOMED CT 722292000, UMLS:C4302669 and ICD-11 foundation 1466418791. These are the same clinical entity. A query on either identifier alone misses half of the available annotation.

### <i class="fa-solid fa-microscope"></i> F5. D76N leaves the fold unchanged and moves the dynamics

Structural computation on deposited coordinates gives the following. For the temperature-matched pair from a single study, wild-type PDB 5CS7 against D76N PDB 5CSB, both at 293 K, the global Cα RMSD after Kabsch superposition over 100 common atoms is **0.323 Å**. For the cryo-pair, PDB 2YXF (wild type, 1.13 Å) against 4FXL (D76N, 1.40 Å, the index-kindred structure), the RMSD over 99 Cα is 0.586 Å and is dominated entirely by the C-terminal G-strand residues 96, 97 and 98, with Cα displacements of 2.31, 2.60 and 3.12 Å; excluding those three residues the folds are near-identical.

The residue-76 to Lys41 polar contact measures 3.98 Å (2YXF) and 3.88 Å (5CS7) in wild type, and 4.35 Å (4FXL) and 3.90 Å (5CSB) in D76N. Replacing the Asp carboxylate with the Asn amide removes a negative charge positioned about 3.9 Å from the Lys41 ammonium, turning a weak attractive ion pair into a donor-donor contact at the same geometry.

The energetic cost is paid remotely. The normalised Cα B-factor change (D76N minus wild type, in standard deviation units) is positive and largest in the D strand and DE loop: residues 47 (+1.71), 48 (+2.38), 50 (+1.40), 51 (+0.86), 58 (+0.87), 59 (+1.39) and 60 (+1.20) in the 100 K pair, and residues 17 to 19 (+1.14 to +1.85), 50 (+1.01) and 59 (+1.00) in the 293 K pair. The Cys25-Cys80 disulfide is intact and identical in both (SG-SG 2.04 Å). These are the segments that experiment and simulation independently nominate as aggregation hotspots, including the Trp60/Phe62 dimerisation site in the DE loop.

{{figure:plot_1.png|caption=Wild-type and D76N beta-2-microglobulin compared directly from deposited coordinates. The folds superpose at 0.323 Å Cα RMSD at matched temperature, the Asp76 to Lys41 ion pair is lost, and normalised B-factors rise by up to 2.4 standard deviations in the D strand, the DE loop and the C-terminal G strand.}}

Independent NMR and molecular dynamics work agrees: "The destabilization of the outer strands of D76N β2m accounts for the increased aggregation propensity", and "the computational modeling reveals a network of interactions with residue D76 as a keystone" ([PMID: 29695721](https://pubmed.ncbi.nlm.nih.gov/29695721/)). The index paper reports that "The Asp76Asn β(2)-microglobulin variant was thermodynamically unstable and remarkably fibrillogenic in vitro under physiological conditions" ([PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/)).

### <i class="fa-solid fa-microscope"></i> F6. The fibril core spans 85 of 99 residues with the disulfide retained

Analysis of the cryo-EM coordinates PDB 8A7T (D76N amyloid fibril, form 2PFa, 3.0 Å) shows two non-equivalent protofilament chains. Chain A is continuously ordered from residue 6 to residue 90, which is **85 of 99 residues with no gaps**; chain B spans residues 21 to 83. Stacking along the fibril axis, measured on the Cα of residue 50, gives A-to-C 5.11 Å and A-to-E 10.26 Å, consistent with parallel in-register cross-beta rungs. The Cys25-Cys80 disulfide is intact in the fibril (SG-SG 2.03 Å in both chains), numerically identical to the native state (2.04 Å). The native Lys41 to residue-76 contact, 3.88 to 4.35 Å in the folded monomer, measures **42.5 to 44.1 Å** in the fibril.

{{figure:plot_2.png|caption=Ordered core of the D76N amyloid fibril (PDB 8A7T) mapped against the native fold. Chain A is ordered from residue 6 to 90, the Cys25-Cys80 disulfide is retained at 2.03 Å, and the native Lys41 to residue 76 contact is displaced by more than 40 Å.}}

Three consequences follow from the coordinates. Fibril formation is not a docking of partly folded immunoglobulin domains: 85 % of the chain is rebuilt into cross-beta and the single tertiary contact defining the mutation site moves by more than 40 Å, so the native beta-sandwich must dissolve almost completely. This refolding happens with the disulfide closed, so the chain threads its new path while constrained by a 56-residue covalent loop, which explains why the ordered core of every polymorph starts near residue 6 to 22 and ends near residue 83 to 93, bracketing the disulfide. Comparison polymorphs share overlapping cores despite different lesions: 8A7O (delta-N6) is ordered 6 to 93, 8A7Q (V27M) 21 to 84, and 6GK3 22 to 85, supporting a single common amyloid fold reachable from a point mutation, an N-terminal truncation or a different point mutation. The retained disulfide means reduction is not required for fibrillogenesis, so redox-directed therapy is unlikely to help, while native-state stabilisation and fibril-end capping remain open.

The physical trigger is shear at an interface: "D76N β2m readily forms amyloid fibrils in vitro under physiological extracellular conditions" and "The globular native fold transition to the fibrillar state is primed by exposure to a hydrophobic-hydrophilic interface under physiological intensity shear flow" ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)).

### <i class="fa-solid fa-flask"></i> F7. Position 76 is uniquely amyloidogenic

An Asn-scan replaced every aspartate in human beta-2-microglobulin individually (D34N, D38N, D53N, D59N, D96N, D98N), with crystal structures of D38N, D53N, D59N and D98N solved at 1.24 to 1.70 Å ([PMID: 26625273](https://pubmed.ncbi.nlm.nih.gov/26625273/)). None reproduced the melting-temperature drop of D76N and none showed increased aggregation propensity, so neither removal of negative charge per se nor the change in isoelectric point explains the phenotype.

Independent saturation mutagenesis using a tripartite beta-lactamase assay at three sites (D53X, D76X, D98X) found that "we show that residue 76 has a unique ability to drive β2m aggregation in vivo and in vitro"; that "all of the mutations found to improve protein behavior involve residues in a single aggregation-prone region (APR) (residues 60 to 66)"; and that "no correlation was found between protein stability and protein aggregation rate or yield, with several mutations in the APR decreasing aggregation without affecting stability" ([PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/)). Seven further substitutions at position 76 have been crystallised (PDB 7NMO D76A, 7NMC D76E, 7NMT D76G, 7NN5 D76K, 7NMV D76Q, 7NMR D76S, 7NMY D76Y, plus 4RMW, 4RMU, 4RMV), so the site has been systematically scanned.

This is the strongest negative-control evidence in the disease. It rules out generic charge neutralisation, a shift in net charge or pI, and generic thermodynamic destabilisation. What remains is a position-specific effect that exposes the 60 to 66 aggregation-prone region, consistent with the coordinate analysis showing that substitution at residue 76 raises mobility in the D strand, the DE loop and the C-terminal G strand.

### <i class="fa-solid fa-dna"></i> F8. Asp76 is not conserved, and rabbit B2M natively carries Asn76

All 80 UniProt-reviewed B2M entries were retrieved, signal peptides trimmed using UniProt Signal features, and each mature sequence globally aligned by Needleman-Wunsch (match +2, mismatch -1, gap -6, extend -1) to human mature B2M. At human mature position 76 the residue is Asp in 69 of 80 orthologues, Asn in 1, Ser in 3, Gln, Glu, Ala, Val and Leu in 1 each, and a gap in 2. At position 32 it is Pro in 79 of 80, with the single exception a 54-residue fragment. Restricting to the 74 full-length orthologues, per-position identity to human is **87.8 % at position 76 (rank 54 of 99)** against **100.0 % at position 32**, with Cys25 at 98.6 %, Cys80 at 100.0 % and Lys41 at 95.9 %; the mean across the mature chain is 78.1 % and the median 86.5 %.

The single Asn76 orthologue is rabbit, NCBITaxon:9986 (Oryctolagus cuniculus), UniProt P01885, 72.7 % identical to human mature B2M with 27 substitutions including T73N, E74N and D76N relative to human. The aggregation-prone region at mature residues 60 to 66 averages 85.3 % conservation (per-position 0.99, 0.77, 0.97, 0.84, 0.89, 0.89, 0.62).

{{figure:plot_3.png|caption=Per-position conservation of mature B2M across vertebrate orthologues. Pro32 is invariant across all full-length orthologues while Asp76 sits mid-range at 87.8 % identity, and rabbit B2M natively carries Asn at position 76.}}

The two causal residues sit at opposite ends of the conservation scale. P32L removes a residue under complete purifying constraint. D76N does not, so conservation-based missense predictors have no signal at that site. Asn76 is compatible with a functional B2M in a natural sequence context differing from human at 27 other positions, so the amyloidogenicity of human D76N depends on the human sequence background rather than on the substituted residue alone. This is the evolutionary counterpart of the Asn-scan result. It predicts that rabbit B2M is not spontaneously amyloidogenic and makes rabbit-human chimaeras a direct test of context dependence. No rabbit model of spontaneous B2M amyloidosis has been reported.

### <i class="fa-solid fa-triangle-exclamation"></i> F9. The two reference phenotype profiles are near-disjoint

Orphanet ORDO:314652 records `present_in` = "Worldwide AND has_point_prevalence_range : <1 / 1 000 000" and "Worldwide AND has_cases/families_value : 5.0 (Case(s))", `has_age_of_onset` = Adult, `has_inheritance` = Autosomal dominant, with cross-references ICD-10 E85.1, ICD-11 5D00.3, MONDO:0017810, UMLS:C4302669 and a stale OMIM:105200.

HPO release 2026-09-02 (phenotype.hpoa, 286,651 annotation rows) carries three relevant sets. OMIM:620659 has 11 terms, all evidence code PCS from [PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/) with per-patient counts. ORPHA:314652 has 24 terms, all text-attributed (TAS), three at HP:0040282 (Frequent) and 21 at HP:0040283 (Occasional). ORPHA:85446 (the dialysis-related form) has 27 terms. Pairwise Jaccard similarity excluding the inheritance term: variant against wild type **0.062** (3 shared), variant against OMIM **0.097** (3 shared), OMIM against wild type **0.028** (1 shared).

{{figure:plot_4.png|caption=Three-way comparison of the HPO annotation sets for OMIM:620659, ORPHA:314652 and the dialysis-related ORPHA:85446. The two reference sets for the hereditary disease share 3 of 31 terms (Jaccard 0.097), and the Orphanet set imports renal and osteoarticular features of the dialysis-related form.}}

The seven OMIM terms absent from the Orphanet set are the ones defining the published kindreds: chronic diarrhoea, chronic constipation, orthostatic hypotension, polyneuropathy, weight loss, oedema and dyspnoea. The Orphanet set carries a renal and musculoskeletal profile, with renal amyloidosis and chronic kidney disease as "frequent" plus bone cysts, pathologic fracture, hip, wrist, knee and shoulder pain and spinal cord compression, which matches the dialysis-related form rather than the hereditary disease in which the index kindred had normal renal function. Correct practice is to take the union while flagging the renal and osteoarticular terms as uncertain. The prevalence figure of 5 cases is out of date: it predates both the Portuguese P32L kindred of 3 affected members and the independent US P32L patient.

### <i class="fa-solid fa-circle-xmark"></i> F10. No clinical trial has ever been registered

A ClinicalTrials.gov API v2 search on 2026-12-07 across "beta-2 microglobulin amyloidosis" (7 studies), "hereditary amyloidosis doxycycline" (6) and "dialysis-related amyloidosis" (13) returned no study listing the hereditary or variant form as a condition. The beta-2-microglobulin studies concern dialysis clearance (NCT03211676 medium cut-off dialyser, NCT07713680 post-haemodialysis rebound, NCT02374372 haemodiafiltration) or the dialysis-related disease (NCT04160351; NCT02952144, the Lixelle adsorption column, status suspended). Every registered doxycycline amyloidosis trial targets transthyretin or unspecified amyloidosis (NCT01677286, NCT02016365, NCT01171859, NCT01855360).

The pharmacological evidence for doxycycline in beta-2-microglobulin amyloidosis is in vitro plus an uncontrolled three-patient open series in the dialysis-related form. In vitro, "The NMR analysis showed that doxycycline inhibits β2-microglobulin self-association and stabilizes the native-like species through fast exchange interactions involving specific regions of the protein" ([PMID: 21068391](https://pubmed.ncbi.nlm.nih.gov/21068391/)). Clinically, three long-term dialysis patients given 100 mg daily reached plasma 1.1 to 2.3 microgram/ml, and "Treatment was associated with a significant reduction in articular pain and with a significant and measurable improvement in passive and active movements in all cases, despite the persistence of unchanged amyloid deposits measured by magnetic resonance imaging" ([PMID: 23734692](https://pubmed.ncbi.nlm.nih.gov/23734692/)), with one withdrawal at 5 months for oesophagitis.

The doxycycline rationale does not transfer. The dialysis-related form deposits in bone and joint where doxycycline concentrates, which was the explicit basis for that trial; the hereditary form deposits in viscera and nerve. The symptomatic benefit without MRI deposit reduction suggests matrix-metalloproteinase inhibition rather than amyloid clearance. The only intervention with a documented result in the hereditary disease is transplantation: "Three family members from a Portuguese kinship featured cardiomyopathy, requiring organ transplantation in one case" ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)).

### <i class="fa-solid fa-triangle-exclamation"></i> F11. The causal allele is Pathogenic in ClinVar but filed under lymphoma

All 121 ClinVar records for B2M[gene] were retrieved on 2026-12-07. Aggregate germline classifications: 43 uncertain significance, 34 likely benign, 14 pathogenic, 3 likely pathogenic, 2 benign/likely benign, 1 conflicting, 24 unclassified.

The causal allele c.286G>A (p.Asp96Asn = mature D76N), **VCV000031907**, rs398122820, is classified Pathogenic with two submitters (OMIM and Mendelics) and one cited reference, [PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/). Its classified conditions are "Familial visceral amyloidosis, Ostertag type" (MedGen C0268389, trait names "AMYLOIDOSIS, FAMILIAL VISCERAL (1 family)" and "AMYLD2") and "Non-Hodgkin lymphoma" (MedGen C0024305). It is **not** linked to "Amyloidosis, hereditary systemic 6".

The second causal allele c.154_155delinsTT (P32L), **VCV001048547**, rs2141288680, aggregates to Uncertain significance with conflicting classifications across three submitters: the Amyloidosis Center at Boston University School of Medicine, OMIM (Pathogenic, AMYLD6), and Labcorp Genetics/Invitae (uncertain, asserted against "Hypoproteinemia, hypercatabolic", the alias of the recessive loss-of-function disease IMD43). Cited PMIDs 28492532, 35575118, 37223323.

The 10 ClinVar records that do carry the condition "Amyloidosis, hereditary systemic 6" are 9 variants of uncertain significance (p.Thr91Asn, p.Pro92Leu, p.Ile55Thr, p.Arg23Cys, p.Leu13Phe, p.Ala11Val, p.Asp54Asn, p.Lys114Gln, p.Thr93Asn) plus one likely pathogenic start-loss, c.2T>C p.Met1Thr, which is a loss-of-function allele dual-annotated to hypoproteinemia hypercatabolic. Every other pathogenic or likely pathogenic small B2M variant is loss of function annotated to IMD43 (c.20T>A p.Leu7Ter, c.68-2A>C, c.67+1G>T); the remaining pathogenic records are large 15q copy-number changes.

{{figure:plot_5.png|caption=Identifier fragmentation across the canonical disease term, legacy OMIM and MONDO entries, the ClinVar alleles and the curated animal model. The causal D76N allele reaches the disease only through the gene and the rsID, never through the ClinVar condition field.}}

The explanation is chronological. OMIM filed the 2012 kindred under the pre-existing entry 105200 (AMYLD2, familial visceral amyloidosis, Ostertag type) and created 620659 only later, so the submission anchoring D76N still carries the old trait. The lymphoma label comes from a second submitter and reflects B2M's separate somatic role in lymphoma, where loss of beta-2-microglobulin abolishes MHC class I surface display. P32L is downgraded because one laboratory assessed it against a recessive loss-of-function disease for which a heterozygous missense allele correctly scores as uncertain, despite the deposition evidence: "The P32L variant was caused by the unique heterozygous dinucleotide mutation c.154_155delinsTT. Amyloid disease featured lowered serum β2-microglobulin levels with near equal amounts of circulating P32L and wild-type proteins; amyloid deposits were composed exclusively of P32L variant protein" ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)).

The legacy label propagates: Orphanet ORDO:314652 still cross-references OMIM:105200, and the WormBase model strain is annotated IS_MODEL_OF "hereditary systemic amyloidosis 2". MONDO:0007099 (familial visceral amyloidosis), which carries OMIM:105200, has synonyms "hereditary renal amyloidosis" and "familial amyloid nephropathy", describing a renal entity distinct from the B2M disease. Retrieve by gene and by rs398122820 / rs2141288680, not by the ClinVar condition field.

### <i class="fa-solid fa-heart-pulse"></i> F12. Bone scintigraphy is falsely positive, so the non-invasive ATTR algorithm misdiagnoses the disease

A 63-year-old man with a strong family history of cardiac amyloidosis had negative serum and urine immunofixation and a normal free light chain ratio, excluding AL amyloidosis. "Bone scintigraphy imaging showed diffuse radiotracer uptake in the myocardium, and genetic testing of the Transthyretin gene was negative for variants. This workup was consistent with wild-type transthyretin cardiac amyloidosis" ([PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/)). By the standard non-invasive algorithm that combination is diagnostic of wild-type ATTR without biopsy. Endomyocardial biopsy, performed only because of the young age and the family history, gave the correct answer: "This showed B2M-type amyloidosis, and genetic testing of the B2M gene showed a heterozygous Pro32Leu (p. P52L) mutation. The patient underwent heart transplantation with normal graft function 2 years post transplant."

Bone-avid tracer uptake in the myocardium is treated in current cardiology practice as near-specific for transthyretin amyloid once a monoclonal protein is excluded. It is also positive in B2M amyloid. Two features broke the algorithm here: an age too young for wild-type ATTR, and a family history of cardiac amyloidosis with no TTR variant. Either should trigger tissue diagnosis.

Typing must be done on tissue for a second reason. The circulating protein is uninformative: in the P32L kindred serum beta-2-microglobulin was low rather than high, variant and wild type circulated in near-equal amounts, and the deposit contained only variant protein, so neither the serum concentration nor the serum variant fraction predicts what is depositing. This case is also a second, geographically independent occurrence of the P32L allele, bringing the published total to at least 9 individuals: the index D76N kindred (5 affected members per Orphanet), the Portuguese P32L kindred (3), and this US patient.

### <i class="fa-solid fa-circle-xmark"></i> F13. No mouse model exists; the only curated model is a nematode rescued by doxycycline

Alliance of Genome Resources, queried 2026-12-07. Mouse B2m (MGI:88127) has 189 alleles and 54 curated genotypes. **None carries an amyloid phenotype or an amyloid disease-model annotation.** The disease-model annotations are hemochromatosis (1), inflammatory bowel disease (1), type 1 diabetes mellitus (1) and "does not model type 1 diabetes mellitus" (4). The recurring phenotypes are immunological: decreased CD8-positive alpha-beta T cell number (8 genotypes), decreased susceptibility to autoimmune diabetes (8), absent CD8-positive alpha-beta T cells (6), decreased level of surface class I molecules (3), plus increased liver iron level (2) and premature death (2). A search of all 54 genotypes for any amyloid-related phenotype or disease term returned 0.

Of 8 animal models annotated to human B2M, 6 are Drosophila genotypes expressing human B2M with HLA-B*27:04 or HLA-B*27:05 (annotated to ankylosing spondylitis and spondyloarthropathy), 1 is a NOD transgenic for HLA-A/H2-D/B2M (type 1 diabetes), and the single model annotated to the hereditary amyloidosis is WormBase strain **CPV27** (WB:WBStrain00047152, NCBITaxon:6239 (Caenorhabditis elegans)), curated IS_MODEL_OF "hereditary systemic amyloidosis 2" with the condition modifier "ameliorated_by chemical treatment: doxycycline".

The transgenic D76N mouse assembles the variant into MHC class I and secretes it but does not deposit visceral amyloid: "D76N β2m is normally assembled in the MHCI and circulates as free plasma species in a transgenic mouse model" ([PMID: 24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/)). Every curated mouse B2m genotype addresses the gene's immunological function, which is the loss-of-function axis producing IMD43 in humans.

The nematode reproduces proteotoxicity: "Nematodes expressing the D76N β2m and ΔN6 β2m variants exhibit increased age-dependent and cell nonautonomous proteotoxicity associated with reduced motility, delayed development and shortened lifespan", and "We show that expression of β2m reduces the capacity of C. elegans to cope with heat and endoplasmic reticulum (ER) stress, correlating with a deficiency to upregulate BiP/hsp-4 transcripts in response to ER stress in young adult animals" ([PMID: 34639093](https://pubmed.ncbi.nlm.nih.gov/34639093/)). A head-to-head comparison dissociates concentration from mutation: "Both strains exhibit behavioral defects, the severity of which correlates with β2-m levels rather than with the presence of mutations, being more pronounced in WT β2-m worms" ([PMID: 37936921](https://pubmed.ncbi.nlm.nih.gov/37936921/)). In vitro, D76N fibrils can seed wild-type protein: "The amyloidogenic variant of β2-microglobulin, D76N, can readily convert into genuine fibrils under physiological conditions and primes in vitro the fibrillogenesis of the wild-type β2-microglobulin" ([PMID: 26921323](https://pubmed.ncbi.nlm.nih.gov/26921323/)), though wild type is absent from deposits in vivo.

The gap that matters for therapy development is an animal that deposits variant beta-2-microglobulin amyloid in viscera. None exists.

### <i class="fa-solid fa-chart-column"></i> F14. Organ tropism does not track local B2M expression

GTEx v8 median gene expression for B2M (ENSG00000166710.17) across 54 tissues shows the gene expressed everywhere over a narrow **28.6-fold** range: minimum 154 TPM (cerebellum), median 935 TPM, maximum 4414 TPM (EBV-transformed lymphocytes). The Human Protein Atlas independently classifies B2M as "Low tissue specificity" and "Detected in all".

| Tissue group | Tissues | Median TPM |
|---|---|---|
| Organs that deposit amyloid | heart left ventricle 343 (26th pct), heart atrial appendage 562 (30th), terminal ileum 2274 (91st), transverse colon 1414 (69th), sigmoid colon 950 (50th), stomach 776 (43rd), oesophageal muscularis 775 (41st), minor salivary gland 1007 (52nd), tibial nerve 1447 (72nd) | 950 |
| Comparison tissues not reported to deposit | includes spleen 3470 (96th), lung 3282 (94th), whole blood 3025 (93rd), subcutaneous adipose 2116 (89th) | 725 |

Mann-Whitney U = 59.0, **p = 0.749**, common-language effect size 0.55. An affected organ is no more likely to be a high expresser than a spared one. The heart, the organ that forced transplantation in two of the reported patients, sits in the bottom third of the distribution.

{{figure:plot_6.png|caption=B2M expression across 54 GTEx v8 tissues, ranked, with organs that deposit amyloid marked. Affected organs span the full range and the four highest-expressing solid tissues are all spared (Mann-Whitney p = 0.749, common-language effect size 0.55).}}

Where the amyloid lands is not set by where the precursor is transcribed. This rules out a local-overproduction model, which matters because the alternative disease caused by the same protein is driven by a 30 to 60-fold rise in systemic concentration and still selects a completely different target tissue. Taken with normal circulating beta-2-microglobulin in D76N carriers and low levels in P32L carriers, both concentration and local expression are excluded as the tropism determinant. What remains is the local extracellular environment: the demonstrated requirement for a hydrophobic-hydrophilic interface under physiological shear ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)) and the elevated matrix affinity reported in [PMID: 34827190](https://pubmed.ncbi.nlm.nih.gov/34827190/): "the exceptional amyloidogenicity of the pathogenic D76N β2m variant is realized by the deleterious synergy of diverse effects of destabilized native structure, higher sensitivity to negatively charged amphiphilic molecules (e.g., lipids) and polyphosphate, more effective fibril nucleation, higher conformational stability of fibrils, and elevated affinity for extracellular components, including extracellular matrix proteins." Gut wall, myocardium, nerve and salivary gland share high collagen and glycosaminoglycan content and, for gut and heart, continuous mechanical shear.

---

## Mechanistic model

### Causal chain

1. A heterozygous germline missense allele in **B2M** (c.286G>A p.Asp96Asn = mature D76N, or c.154_155delinsTT p.Pro52Leu = mature P32L) **leads to** translation of a beta-2-microglobulin molecule carrying one amino acid substitution in the mature 99-residue chain.
2. The substituted chain is normally processed, folded, disulfide-bonded (Cys25-Cys80, SG-SG 2.04 Å in both wild-type and D76N crystal structures) and assembled into GO:0042612 (MHC class I protein complex), and **results in** a circulating free plasma pool indistinguishable in concentration from wild type. Demonstrated in a transgenic mouse ([PMID: 24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/)). This step is why no part of the chain involves loss of immune function.
3. The substitution **results in** loss of a specific intramolecular interaction network with the folded shape unchanged: 0.323 Å Cα RMSD at matched temperature, with the Lys41 NZ to residue 76 contact moving from 3.88-3.98 Å to 3.90-4.35 Å. Computational analysis "reveals a network of interactions with residue D76 as a keystone" ([PMID: 29695721](https://pubmed.ncbi.nlm.nih.gov/29695721/)).
4. Loss of that network **leads to** thermodynamic destabilisation and increased flexibility of the outer beta-strands, GO:0031648 (protein destabilization). Normalised Cα B-factors rise by up to +2.38 standard deviations at residues 47 to 51 and 58 to 60. "The destabilization of the outer strands of D76N β2m accounts for the increased aggregation propensity" ([PMID: 29695721](https://pubmed.ncbi.nlm.nih.gov/29695721/)). **Branch:** for P32L the equivalent step adds a proteolytic sub-step, "thermodynamic and chemical instability and enhanced susceptibility to proteolysis with rapid formation of pre-fibrillar oligomeric structures by N- and C-terminally truncated species under physiological conditions" ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)), which the D76N branch does not require.
5. The destabilised molecule, on encountering a hydrophobic-hydrophilic interface under physiological shear, **results in** nucleation of the amyloid state, GO:1990000 (amyloid fibril formation) ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)).
6. Nucleation **leads to** complete refolding of the native beta-sandwich into a cross-beta fibril: residues 6 to 90 ordered, 5.11 Å rung spacing, Cys25-Cys80 retained at 2.03 Å, Lys41 to residue 76 displaced to 42.5-44.1 Å.
7. **Branch on recruitment.** In vitro, D76N fibrils prime wild-type fibrillogenesis ([PMID: 26921323](https://pubmed.ncbi.nlm.nih.gov/26921323/)), but in patients the deposit contains only variant protein ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)), which caps the deposition rate at the variant's share of production.
8. Fibrils accumulate extracellularly in specific organs and **result in** disruption of tissue architecture. Organ selection is **not** set by local B2M transcription (p = 0.749) and **not** by circulating concentration (normal in D76N, low in P32L), leaving the extracellular matrix and local shear. **This step is inferred, not demonstrated in patient tissue.**
9. Deposition in gut wall and enteric autonomic plexus **leads to** chronic diarrhoea, constipation, weight loss and orthostatic hypotension; in myocardium **leads to** restrictive cardiomyopathy and heart failure; in peripheral nerve **leads to** sensorimotor polyneuropathy; in salivary gland **leads to** sicca symptoms.
10. In cells and whole organisms the aggregating protein also **results in** secondary proteostasis failure, demonstrated in C. elegans rather than in patients ([PMID: 34639093](https://pubmed.ncbi.nlm.nih.gov/34639093/)), GO:0034976 (response to endoplasmic reticulum stress). Its contribution to human organ damage is unknown.

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  "B2M allele\nD76N or P32L" -> "Variant chain\nfolded, S-S intact";
  "Variant chain\nfolded, S-S intact" -> "MHC class I assembly\nnormal plasma pool";
  "Variant chain\nfolded, S-S intact" -> "Lys41-Asp76\nion pair lost";
  "Lys41-Asp76\nion pair lost" -> "Outer strands destabilised\nB-factor +2.4 sd";
  "Outer strands destabilised\nB-factor +2.4 sd" -> "Shear-primed nucleation\nat matrix interface";
  "Outer strands destabilised\nB-factor +2.4 sd" -> "Proteolysis to\ntruncated oligomers" [label="P32L branch"];
  "Proteolysis to\ntruncated oligomers" -> "Shear-primed nucleation\nat matrix interface";
  "Shear-primed nucleation\nat matrix interface" -> "Cross-beta fibril\nres 6-90 ordered";
  "Cross-beta fibril\nres 6-90 ordered" -> "Wild-type recruitment" [style=dashed, label="in vitro only"];
  "Cross-beta fibril\nres 6-90 ordered" -> "Visceral deposition\ngut, heart, nerve, gland";
  "Visceral deposition\ngut, heart, nerve, gland" -> "Diarrhoea, weight loss\northostatic hypotension";
  "Visceral deposition\ngut, heart, nerve, gland" -> "Restrictive\ncardiomyopathy";
  "Visceral deposition\ngut, heart, nerve, gland" -> "Sensorimotor\npolyneuropathy";
  "Cross-beta fibril\nres 6-90 ordered" -> "Proteostasis failure\nblunted UPR" [style=dashed, label="C. elegans only"];
  "Local B2M expression" -> "Visceral deposition\ngut, heart, nerve, gland" [style=dashed, label="excluded p=0.749"];
  "Plasma concentration" -> "Visceral deposition\ngut, heart, nerve, gland" [style=dashed, label="excluded, normal/low"];
}
```

### What this mechanism rules out

| Candidate mechanism | Status | Evidence |
|---|---|---|
| Haploinsufficiency or loss of function | <i class="fa-solid fa-circle-xmark"></i> Refuted | LoF alleles cause IMD43; variant assembles into MHC class I and circulates ([PMID: 24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/)) |
| Generic charge neutralisation or pI shift | <i class="fa-solid fa-circle-xmark"></i> Refuted | Six other Asp-to-Asn substitutions fail to reproduce it ([PMID: 26625273](https://pubmed.ncbi.nlm.nih.gov/26625273/)) |
| Thermodynamic destabilisation alone | <i class="fa-solid fa-circle-xmark"></i> Refuted | "no correlation was found between protein stability and protein aggregation rate or yield" ([PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/)) |
| Change in native structure | <i class="fa-solid fa-circle-xmark"></i> Refuted | 0.323 Å Cα RMSD at matched temperature (this report) |
| Raised precursor concentration | <i class="fa-solid fa-circle-xmark"></i> Refuted | Normal in D76N, lowered in P32L ([PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/), [PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)) |
| Local overproduction setting tropism | <i class="fa-solid fa-circle-xmark"></i> Refuted | GTEx p = 0.749, CLES 0.55 (this report) |
| Disulfide reduction required | <i class="fa-solid fa-circle-xmark"></i> Refuted | Cys25-Cys80 intact at 2.03 Å in the fibril (this report) |
| Matrix affinity and local shear setting tropism | <i class="fa-solid fa-circle-question"></i> Inferred | [PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/), [PMID: 34827190](https://pubmed.ncbi.nlm.nih.gov/34827190/); not tested in patient tissue |
| Position-specific exposure of residues 60 to 66 | <i class="fa-solid fa-circle-check"></i> Supported | [PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/) |

---

## Disease knowledge base entry

### Disease information

The disease is an adult-onset, autosomal dominant systemic amyloidosis caused by heterozygous missense variants in B2M. Information comes from aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, PDB, GTEx, Alliance of Genome Resources) and from published individual case reports. No EHR or registry cohort exists. Every clinical statement traces to one of three publications describing a total of at least 9 patients.

| Resource | Identifier | Note |
|---|---|---|
| MONDO | MONDO:0971010 (amyloidosis, hereditary systemic 6) | OMIM-derived; no definition, no synonyms |
| MONDO | MONDO:0017810 (variant ABeta2M amyloidosis) | Orphanet-derived; carries the definition and HPO annotations |
| OMIM | 620659 (AMYLD6) | gene entry 109700 |
| OMIM, legacy | 105200 (AMYLD2, familial visceral amyloidosis, Ostertag type) | still the trait on the ClinVar record for D76N |
| Orphanet | ORPHA:314652 | "Variant ABeta2M amyloidosis" |
| ICD-10 / ICD-11 | E85.1 / 5D00.3 | from ORDO cross-references |
| UMLS | C4302669 (Orphanet route), C5935573 (OMIM route) | two concept IDs for one disease |
| GARD | 0021382, 0027103 | |
| MedGen | 928338, 1860723 | |
| SNOMED CT | 722292000 | |
| DOID | DOID:0080929 | |
| dbSNP | rs398122820 (D76N), rs2141288680 (P32L) | the most reliable retrieval keys |
| UniProt | P61769 (B2M_HUMAN), disease acronym AMYLD6 | |
| Gene | NCBI 567, ENSG00000166710, chr15:44,711,477-44,718,877 (GRCh38) | |

Synonyms: AB2M amyloidosis; hereditary systemic amyloidosis due to variant beta-2-microglobulin; variant ABeta2M amyloidosis; autosomal dominant beta2-microglobulinic amyloidosis; amyloidosis, hereditary systemic 6; AMYLD6.

Terms to exclude: MONDO:0019440 (wild type ABeta2M amyloidosis); OMIM:241600 / IMD43; MONDO:0007099 (familial visceral amyloidosis), whose synonyms describe a renal entity.

### Etiology

A single heterozygous germline missense allele in B2M is necessary and, so far as the published pedigrees show, sufficient. The functional consequence is gain of amyloidogenic function. The evidence is threefold: loss-of-function B2M alleles cause IMD43 instead; the variant protein retains its normal job ([PMID: 24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/)); and deposits contain only the variant ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/)).

Genetic risk: the two causal alleles are the entire known risk, both absent from gnomAD v4 (upper bound 2.1e-6, criterion PM2). The constraint profile would not have flagged D76N (missense Z 1.21), and conservation gives no help (position 76 at 87.8 % identity, rank 54 of 99; rabbit carries Asn76).

Modifier genes: none identified. Candidates implied by in vitro work and not tested in patients are chaperones (alpha-crystallin inhibits recruitment of wild-type protein into variant fibrils, [PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)), serum amyloid P component and matrix composition.

Protective factors: none known. Chaperone capacity is a candidate axis, not demonstrated in humans.

Gene-environment interaction: the one relation with experimental support is mechanical, since fibril formation is "primed by exposure to a hydrophobic-hydrophilic interface under physiological intensity shear flow" ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)), which makes haemodynamic and peristaltic shear a cofactor acting on the mutant protein. Renal failure is not a factor.

### Phenotypes

Core phenotype from patient observation (OMIM:620659, all PCS from [PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/)):

| HPO term | Count in kindred | Type |
|---|---|---|
| HP:0100292 (Amyloidosis of peripheral nerves) | 4/4 | pathological finding |
| HP:0002028 (Chronic diarrhea) | 3/3 | symptom |
| HP:0001824 (Weight loss) | 2/3 | sign |
| HP:0030843 (Cardiac amyloidosis) | 1/1 | pathological finding |
| HP:0001278 (Orthostatic hypotension) | 1/1 | sign, autonomic |
| HP:0001271 (Polyneuropathy) | 1/1 | clinical sign |
| HP:0012450 (Chronic constipation) | 1/1 | symptom |
| HP:0012280 (Hepatic amyloidosis) | 1/1 | pathological finding |
| HP:0000969 (Edema) | 0/1 | absent in the one assessed |
| HP:0002094 (Dyspnea) | 0/1 | absent in the one assessed |
| HP:0000006 (Autosomal dominant inheritance) | n/a | inheritance |

Additional phenotype from the P32L patients ([PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/), [PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/)): HP:0001723 (Restrictive cardiomyopathy), HP:0012664 (Reduced left ventricular ejection fraction), HP:0001635 (Congestive heart failure), HP:0001097 (Keratoconjunctivitis sicca), HP:0000217 (Xerostomia), HP:0010286 (Abnormal salivary gland morphology), HP:0007141 (Sensorimotor neuropathy), HP:0012332 (Abnormal autonomic nervous system physiology).

Orphanet-attributed terms (ORPHA:314652, all TAS). Frequent, HP:0040282: HP:0001917 (Renal amyloidosis), HP:0012185 (Constrictive median neuropathy), HP:0012622 (Chronic kidney disease). Occasional, HP:0040283: HP:0100292 (Amyloidosis of peripheral nerves), HP:0000157 (Abnormality of the tongue), HP:0002176 (Spinal cord compression), HP:0002756 (Pathologic fracture), HP:0003365 (Arthralgia of the hip), HP:0005244 (Gastrointestinal infarctions), HP:0007141 (Sensorimotor neuropathy), HP:0010286 (Abnormal salivary gland morphology), HP:0011805 (Abnormal skeletal muscle morphology), HP:0011915 (Cardiovascular calcification), HP:0012065 (Multiple bony cystic lesions), HP:0012280 (Hepatic amyloidosis), HP:0012309 (Cutaneous amyloidosis), HP:0012332 (Abnormal autonomic nervous system physiology), HP:0012664 (Reduced left ventricular ejection fraction), HP:0025015 (Abnormal vascular morphology), HP:0030834 (Shoulder pain), HP:0030836 (Wrist pain), HP:0030839 (Knee pain), HP:0030843 (Cardiac amyloidosis), HP:0031368 (Intestinal perforation).

<i class="fa-solid fa-triangle-exclamation"></i> The three "frequent" renal terms and the bone and joint terms are the signature of dialysis-related amyloidosis and should be treated as uncertain for MONDO:0971010.

Characteristics: onset adult and late (ORDO `has_age_of_onset: Adult`; the US P32L patient presented at 63); severity organ-threatening, with cardiac transplantation in 2 of 9 published patients; progression chronic and "slowly progressive"; no spontaneous remission. Percentages cannot be computed meaningfully from 9 patients, so the per-patient counts above are the honest representation. No EQ-5D, SF-36 or PROMIS data exist. The functional burden implied by the reported features is chronic diarrhoea with weight loss, orthostatic hypotension limiting standing and ambulation, sensorimotor neuropathy, sicca symptoms, and in the cardiac subset the full disability of restrictive cardiomyopathy.

### Genetic and molecular information

| Allele (HGVS, precursor) | Mature name | ClinVar | dbSNP | gnomAD v4 | Evidence |
|---|---|---|---|---|---|
| NM_004048.4:c.286G>A (p.Asp96Asn) | D76N | VCV000031907, Pathogenic | rs398122820 | absent (AN up to 1,461,888) | [PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/) |
| NM_004048.4:c.154_155delinsTT (p.Pro52Leu) | P32L | VCV001048547, Uncertain significance with conflicting classifications | rs2141288680 | absent | [PMID: 35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/), [PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/) |

Both are germline, heterozygous, missense (P32L is a dinucleotide substitution producing a single amino acid change), and both are gain of amyloidogenic function. The retrieval hazards are described in F11 above.

Related but distinct alleles: V27M, a naturally occurring variant in a 41-year-old haemodialysis patient "exhibiting macroglossia and swelling salivary glands, uncommon clinical manifestations for DRA", where extracted amyloid was predominantly variant protein and "the V27M and D76N variants show substantial differences in both clinical phenotypes and pathomechanical features" ([PMID: 32875920](https://pubmed.ncbi.nlm.nih.gov/32875920/)). P32G, P32A and delta-N6 are laboratory variants and dialysis-deposit species, not germline disease alleles.

B2M is separately a recurrent somatic loss-of-function target in lymphoma and in immunotherapy escape, which is unrelated to amyloid and is why the D76N ClinVar record carries a lymphoma trait.

No modifier gene is identified. No DNA methylation, histone modification or chromatin finding is reported. No chromosomal abnormality causes this disease; the large 15q copy-number changes in a B2M ClinVar query are contiguous-gene events.

### Environmental information

Nothing established. No toxic, occupational, radiation, dietary, smoking, alcohol or infectious contribution is reported. Two modifiers are supported by in vitro work only: mechanical shear at a hydrophobic-hydrophilic interface ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)), and negatively charged amphiphilic molecules including lipids and polyphosphate ([PMID: 34827190](https://pubmed.ncbi.nlm.nih.gov/34827190/)). The relevant negative is that renal failure and haemodialysis are neither required nor present.

### Mechanism and pathophysiology, supporting detail

The ordered causal chain and the branch structure are given in the "Mechanistic model" section above, with the Graphviz diagram. Supporting detail by category:

**Molecular pathways.** No canonical signalling cascade is implicated. The relevant biology is protein folding and quality control: GO:0006457 (protein folding), GO:0034975 (protein folding in endoplasmic reticulum), GO:0042026 (protein refolding), GO:0044183 (protein folding chaperone), GO:0051087 (protein-folding chaperone binding), GO:0140309 (unfolded protein holdase activity), GO:1903333 (negative regulation of protein folding), GO:0031648 (protein destabilization), GO:1990000 (amyloid fibril formation), GO:0097242 (amyloid-beta clearance) as the generic clearance process. The gene's normal pathway, GO:0019885 (antigen processing and presentation of endogenous peptide antigen via MHC class I), is preserved and is not part of the disease mechanism.

**Cellular processes.** Extracellular deposition with secondary cell stress. GO:0034976 (response to endoplasmic reticulum stress) is the one cellular process with direct experimental support, from the nematode. No apoptosis, autophagy or cell-cycle mechanism is established in patient tissue.

**Protein dysfunction.** Misfolding and aggregation with retained native function. Structures: native wild type PDB 2YXF (1.13 Å) and 5CS7; native D76N PDB 4FXL (1.40 Å) and 5CSB; D76N fibril PDB 8A7T; comparator fibrils 8A7O (delta-N6), 8A7Q (V27M), 6GK3; position-76 series 7NMO, 7NMC, 7NMT, 7NN5, 7NMV, 7NMR, 7NMY, 4RMW, 4RMU, 4RMV. GO:0106003 (amyloid-beta complex) is the nearest ontology term for the fibrillar end state, by analogy only.

**Metabolic changes.** None. CHEBI:3815 (Collagen) and CHEBI:24499 (heparan sulfate proteoglycan) are relevant as matrix cofactors in fibrillogenesis assays rather than as metabolites.

**Immune system involvement.** The protein is immunological and the disease is not. MHC class I assembly and CD8 T cell function are intact, which is the dividing line from IMD43. No autoimmunity. The sicca syndrome is attributable to salivary gland deposits rather than to a Sjogren-type process; MONDO:0010030 (Sjogren syndrome) is a differential diagnosis.

**Tissue damage.** Space-occupying extracellular deposition with architectural disruption and, for nerve, axonal loss. No oxidative-stress, ischaemic or fibrotic mechanism is documented in patient tissue for this disease.

**Biochemical abnormalities.** No enzyme deficiency, receptor dysfunction or channel defect. The lesion is thermodynamic: reduced native-state stability with unchanged native structure.

**Epigenetic changes.** None reported.

**Molecular profiling.** No transcriptomic, metabolomic, lipidomic or single-cell dataset exists for patient tissue. The proteomic data are diagnostic: mass-spectrometry typing established the fibril protein in the index kindred and the exclusive variant composition in the P32L kindred. No CRISPR or RNAi screen has been published; the closest functional-genomics experiment is the saturation mutagenesis of [PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/).

### Anatomical structures affected

Primary organs: UBERON:0002108 (small intestine), UBERON:0001155 (colon), UBERON:0000945 (stomach), UBERON:0000948 (heart), UBERON:0000010 (peripheral nervous system), UBERON:0002410 (autonomic nervous system), UBERON:0001830 (minor salivary gland), UBERON:0001837 (duct of salivary gland).

Secondary or occasional: UBERON:0002107 (liver) (HP:0012280, 1/1 in the index kindred), UBERON:0001723 (tongue), UBERON:0001981 (blood vessel), skin, skeletal muscle.

Relatively spared and diagnostically important: UBERON:0002113 (kidney), where normal function is a defining negative; UBERON:0002217 (synovial joint) and bone, the targets of the dialysis-related disease.

Body systems: digestive, cardiovascular, peripheral and autonomic nervous, exocrine glandular.

Tissue and cell level: deposition is extracellular, in connective tissue and in the interstitium of muscle and nerve. Cell types in contact with deposits, inferred from deposit location rather than from cell-resolved patient data: CL:0000057 (fibroblast), CL:0000192 (smooth muscle cell), CL:0002504 (enteric smooth muscle cell), CL:0000746 (cardiac muscle cell), CL:0007011 (enteric neuron), CL:0000235 (macrophage) as the clearing cell. No single-cell or spatial study of affected human tissue exists.

Subcellular level: the pathological species is extracellular. The compartments that matter are on the biosynthetic and clearance routes: GO:0005783 (endoplasmic reticulum), GO:0042612 (MHC class I protein complex), GO:0005764 (lysosome).

Localisation: systemic and bilateral, with no laterality reported. Deposits are distributed rather than focal within an affected organ.

### Temporal development

Onset is adult and late. ORDO records `has_age_of_onset: Adult`; HP:0003581 (Adult onset) applies; the disease is described as "late onset fatal hereditary systemic amyloidosis" ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)); the US P32L patient presented at 63. No paediatric case is reported. Onset is insidious, with chronic diarrhoea, constipation and postural symptoms accumulating over years.

Progression is chronic and "slowly progressive". No formal staging system exists. In practice the stages are a presymptomatic carrier period of several decades, a symptomatic deposition phase defined by the first organ involved, and an end-stage organ-failure phase meaning transplantation or death for the cardiac presentation. Duration is lifelong from symptom onset. No spontaneous or treatment-induced remission has been shown; the one intervention with a durable documented result is organ replacement, with "normal graft function 2 years post transplant" ([PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/)).

<i class="fa-solid fa-circle-question"></i> The presymptomatic adult decades are the only plausible intervention window, by analogy with transthyretin amyloidosis. There is no evidence for or against this in B2M amyloidosis and no agent to test.

### Inheritance and population

Orphanet records for ORPHA:314652 worldwide `has_point_prevalence_range: <1 / 1 000 000` and `has_cases/families_value: 5.0 (Case(s))`. That figure predates both the Portuguese P32L kindred and the US P32L patient. The published total is at least **9 individuals in at least 3 families on 2 distinct alleles**. Expressed per 100,000 the point prevalence is below 0.1. Incidence is not estimable.

Inheritance is autosomal dominant, HP:0000006 (Autosomal dominant inheritance), confirmed by segregation in the index kindred and in the Portuguese kindred. Each child of an affected person has a 50 % risk.

Penetrance is unknown and probably age-dependent. With adult-to-late onset and fewer than 10 reported patients, no estimate is possible. Expressivity is variable: the D76N kindred presented with a gastrointestinal and autonomic emphasis, the P32L patients with cardiomyopathy forcing transplantation in 2 of 4. Whether this reflects the allele or chance is not determinable at this sample size.

Anticipation is not reported and not expected, since this is not a repeat-expansion disorder. Germline mosaicism is not reported. No founder effect is demonstrated; the independent occurrence of P32L in Portugal and the US raises the possibility of a shared haplotype, but no haplotype analysis has been published and recurrent mutation is equally consistent. Consanguinity is not relevant to a dominant disease. Carrier frequency is below 2.1e-6 per allele, so there is no screening rationale.

Reported families are French, Portuguese and one US patient. No ethnic predilection is established and with 9 patients none could be. Sex ratio is not reported. All reported patients are adults, the one precisely stated age being 63 years at presentation.

### Diagnostics

<i class="fa-solid fa-triangle-exclamation"></i> **The documented failure mode.** The standard non-invasive cardiac amyloidosis algorithm misdiagnoses this disease, as set out in F12. Bone-avid tracer uptake in the myocardium is not specific to transthyretin amyloid. The two features that correctly triggered biopsy were a young age for wild-type ATTR and a family history of cardiac amyloidosis without a TTR variant.

**Laboratory tests.** Serum beta-2-microglobulin is uninformative and potentially misleading: normal in D76N carriers, lowered in the P32L kindred, with near-equal circulating variant and wild-type protein while deposits were exclusively variant. A normal or low value does not exclude the disease. Renal function is normal, which excludes the dialysis-related differential rather than supporting the diagnosis. Serum and urine immunofixation and the free light chain ratio are required to exclude MONDO:0019438 (AL amyloidosis). Generic organ-damage markers (natriuretic peptides, troponin, albumin, HP:0000093 (Proteinuria)) have no validated disease-specific role.

**Biopsy and typing.** Tissue diagnosis is mandatory. Congo red staining with apple-green birefringence establishes amyloid: NCIT:C154782 (Congo Red Staining Method), NCIT:C81102 (Congo Red), CHEBI:34653 (Congo Red), NCIT:C54019 (Apple Green Dichromism Present in Polarized Congo-Red Stained Sections). Typing must then be done on the deposit. NCIT:C17156 (Mass Spectrometry) is the method that established the fibril protein in the index kindred and the exclusive variant composition in the Portuguese kindred. Immunohistochemistry with anti-beta-2-microglobulin antibodies is the alternative. Sites used in practice: endomyocardium for the cardiac presentation (the only site that worked in [PMID: 37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/)), gastrointestinal mucosa, UBERON:0003427 (abdominal fat pad) aspirate, and UBERON:0001830 (minor salivary gland) for the sicca presentation.

**Imaging and functional testing.** NCIT:C16525 (Echocardiography Test) and cardiac MRI for the cardiac phenotype, with the explicit warning that bone scintigraphy cannot assign the fibril type. Nerve conduction studies and EMG document HP:0007141 (Sensorimotor neuropathy) and HP:0000762 (Decreased nerve conduction velocity). Tilt-table and orthostatic blood pressure testing document HP:0001278 (Orthostatic hypotension). Transit studies and endoscopy with biopsy address the digestive phenotype.

**Genetic testing.** Single-gene sequencing of all 4 B2M exons is definitive, by Sanger or targeted NGS. Whole exome and whole genome sequencing will detect both alleles but carry the interpretation hazard of F11: a pipeline filtering on ClinVar condition will not surface D76N under this disease and will report P32L as uncertain. Hereditary amyloidosis panels should include B2M alongside TTR, APOA1, APOA2, FGA, LYZ, GSN and CST3; whether a given panel does should be checked, since B2M is a late addition to this disease group. Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing have no role.

**Omics diagnostics.** Proteomics of the deposit is the typing method and the one omics modality with an established clinical role. RNA sequencing, metabolomics, epigenomics and liquid biopsy have none.

**Clinical criteria and differential diagnosis.** No society-specific criteria exist. The operative criterion is Congo-red-positive deposits typed as beta-2-microglobulin, plus a B2M germline variant, plus normal renal function.

| Condition | Distinguishing feature |
|---|---|
| MONDO:0019440 (wild type ABeta2M amyloidosis) | long-term haemodialysis, high plasma beta-2-microglobulin, bone and joint targets, no B2M variant |
| Transthyretin amyloidosis, wild type and variant | bone scintigraphy positive in both, so tissue typing is the only separator; TTR sequencing negative here |
| MONDO:0019438 (AL amyloidosis) | monoclonal protein on immunofixation, abnormal free light chain ratio |
| MONDO:0010030 (Sjogren syndrome) | the sicca component here is deposition, autoantibodies negative |
| MONDO:0007099 (familial visceral amyloidosis) and APOA1, FGA, LYZ, GSN amyloidoses | fibril protein typing and gene testing |
| OMIM:241600, IMD43 | recessive, loss of function, MHC class I deficiency, no amyloid, childhood infection |

**Screening.** Cascade predictive testing of adult at-risk relatives once a proband's variant is known. Newborn screening, population carrier screening and biochemical screening have no role.

### Outcome and prognosis

The evidence base is 9 published patients. No survival curve, life-expectancy estimate, mortality rate or quality-of-life measurement exists.

The disease is fatal without organ replacement in its reported form, described as "late onset fatal hereditary systemic amyloidosis" ([PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/)). Organ transplantation works at least in the short term: cardiac transplantation was required in one member of the Portuguese kindred, and the US patient had "normal graft function 2 years post transplant", NCIT:C15246 (Heart Transplantation).

Morbidity is dominated by chronic diarrhoea with weight loss (HP:0002028 in 3 of 3 assessed, HP:0001824 in 2 of 3), autonomic failure with orthostatic hypotension, sensorimotor neuropathy and restrictive cardiomyopathy. Complications reported or attributed: HP:0031368 (Intestinal perforation), HP:0005244 (Gastrointestinal infarctions), HP:0001635 (Congestive heart failure), HP:0012664 (Reduced left ventricular ejection fraction); the first two are Orphanet-attributed rather than counted in a kindred.

Recovery potential is nil for established deposits. No agent has been shown to clear beta-2-microglobulin amyloid in a patient; in the dialysis form a year of doxycycline improved symptoms "despite the persistence of unchanged amyloid deposits measured by magnetic resonance imaging" ([PMID: 23734692](https://pubmed.ncbi.nlm.nih.gov/23734692/)).

Prognostic factors have not been formally studied. By analogy with other systemic amyloidoses, cardiac involvement determines survival, and in this disease the cardiac presentation is the one that has forced transplantation. No prognostic biomarker is validated, and serum beta-2-microglobulin is specifically not usable.

### Treatment

<i class="fa-solid fa-circle-xmark"></i> There is no approved, trialled or disease-specific therapy, and no clinical trial has ever been registered, as documented in F10.

**Doxycycline**, CHEBI:50845 (doxycycline), NCIT:C457 (Doxycycline), is the only small molecule with any clinical experience in beta-2-microglobulin amyloidosis, and that experience is in the dialysis-related form. In vitro, tetracyclines inhibit fibrillogenesis of wild-type and of the amyloidogenic P32G variant under physiological conditions with heparin and collagen, and doxycycline "inhibits β2-microglobulin self-association and stabilizes the native-like species" ([PMID: 21068391](https://pubmed.ncbi.nlm.nih.gov/21068391/)). In the C. elegans model, strain CPV27 is curated as "ameliorated_by chemical treatment: doxycycline", which is the only in vivo efficacy evidence against this specific lesion. Tauroursodeoxycholic acid, CHEBI:80774 (tauroursodeoxycholic acid), appears only as the doxycycline partner in transthyretin trials and has no data here.

Pharmacogenomics: nothing applicable.

**Advanced therapeutics**, all candidate approaches with no human data in this disease. NCIT:C15490 (Monoclonal Antibody Therapy): the nanobody Nb24 abrogates D76N fibril formation in vitro more potently than doxycycline and reduces variant concentration in the heart of B2M knockout mice ([PMID: 28429761](https://pubmed.ncbi.nlm.nih.gov/28429761/)). Nanoparticles: citrate-coated gold nanoparticles inhibit D76N and delta-N6 dimer assembly and consequent fibril formation in simulation and experiment ([PMID: 29469914](https://pubmed.ncbi.nlm.nih.gov/29469914/)). NCIT:C1291 (Antisense Oligonucleotides) and siRNA are the obvious analogues of the transthyretin strategy, and RNAi rescued the nematode phenotype; the obstacle is that B2M is required for MHC class I surface display, so non-allele-selective knockdown risks the IMD43 phenotype, and allele-selective silencing or editing would be needed. No such programme is published. No gene editing, cell therapy or immunotherapy programme exists for this disease.

**Surgical.** Organ transplantation is the only intervention with a documented durable result, NCIT:C15246 (Heart Transplantation), used in 2 of the 4 known P32L individuals. NCIT:C15271 (Liver Transplantation), which removes the precursor source in transthyretin amyloidosis, has no rationale here, since beta-2-microglobulin is produced by all nucleated cells (expressed in all 54 GTEx tissues, 154 to 4414 TPM).

**Supportive care**, NCIT:C15747 (Supportive Care), is the mainstay: symptom-directed management of chronic diarrhoea and constipation, nutritional support, pressor and non-pharmacological measures for orthostatic hypotension, neuropathic pain control, artificial tears and saliva substitutes, standard heart-failure management, and physical and occupational therapy for neuropathic disability. None of this is disease-specific and none has been studied in this population.

**Outcomes and adverse events.** No response rates exist. The only adverse event recorded in any beta-2-microglobulin amyloidosis treatment series is doxycycline-associated oesophagitis in 1 of 3 patients ([PMID: 23734692](https://pubmed.ncbi.nlm.nih.gov/23734692/)). There is no treatment algorithm, no combination therapy and no genotype-guided approach. In practice: confirm the type on tissue, treat the failing organ symptomatically, transplant when an organ reaches end stage.

### Prevention

Primary prevention is not possible. The disease is caused by an inherited germline allele with no known environmental trigger, so there is no exposure to avoid and no behavioural modification with a rationale. Immunisation is not applicable.

Secondary prevention is cascade predictive genetic testing of adult at-risk first-degree relatives once the familial variant is known. Its value is limited by the absence of any intervention that alters the course in a presymptomatic carrier. It supports planned surveillance (echocardiography, autonomic and neurological assessment, symptom review) so that organ failure is recognised early enough for transplant assessment.

Tertiary prevention is heart-failure management, fall prevention in the context of orthostatic hypotension, nutritional support to prevent cachexia, and timely transplant referral.

Population screening is not indicated: late adult onset with no intervention rules out newborn screening, and an allele frequency below 2.1e-6 in a dominant disease rules out carrier screening.

Reproductive options: prenatal diagnosis and preimplantation genetic testing are technically available once the variant is known, with the standard considerations for a late-onset adult disease.

Genetic counselling, NCIT:C15240 (Genetic Counseling), is required and should cover the 50 % transmission risk per child, adult and probably late onset, unknown penetrance, variable organ emphasis across the published families, absence of disease-modifying therapy, and the interpretation hazards: the causal variant may be returned as uncertain (P32L) or reported under a lymphoma or legacy renal-amyloidosis label (D76N), and a normal serum beta-2-microglobulin does not exclude the disease.

Public health and environmental interventions are not applicable.

### Other species and natural disease

Naturally occurring hereditary beta-2-microglobulin amyloidosis is known only in NCBITaxon:9606 (Homo sapiens). No case is recorded in any other species, in OMIA, in veterinary literature or in wildlife, so no breed-specific term applies and there is no zoonotic potential.

B2M is broadly conserved, with 496 orthologues listed by NCBI Datasets. Representative gene IDs: NCBITaxon:10090 (Mus musculus) B2m GeneID 12010, NCBITaxon:10116 (Rattus norvegicus) B2m GeneID 24223, NCBITaxon:9615 (Canis lupus familiaris) B2M GeneID 100855741, NCBITaxon:9685 (Felis catus) B2M GeneID 494145, NCBITaxon:9823 (Sus scrofa) B2M GeneID 110255236, NCBITaxon:9031 (Gallus gallus) B2M GeneID 414830, NCBITaxon:9986 (Oryctolagus cuniculus) B2M (UniProt P01885).

<i class="fa-solid fa-lightbulb"></i> The comparative result that matters is the rabbit one, given in F8: the human pathogenic residue at position 76 is the wild-type residue in rabbit. Two consequences follow. Conservation-based missense prediction has no signal at position 76, which is one reason a variant of this consequence can be filed as uncertain. Asn76 is compatible with a functional B2M in a natural sequence context, so the amyloidogenicity of human D76N depends on the surrounding human sequence rather than on the substituted residue alone. This predicts that rabbit B2M is not spontaneously amyloidogenic and makes rabbit-human chimaeras a direct test. Neither experiment has been done.

The informative comparative pathology is within the human species: the hereditary visceral form described here; the wild-type dialysis-related form (MONDO:0019440), driven by sustained high plasma concentration and targeting bone, synovium and carpal tunnel; and the single reported variant-associated dialysis case V27M with macroglossia and salivary gland swelling, which shows "substantial differences in both clinical phenotypes and pathomechanical features" from D76N ([PMID: 32875920](https://pubmed.ncbi.nlm.nih.gov/32875920/)). One protein, three diseases, three target tissues.

### Model organisms

| System | Genotype | Recapitulation | Reference |
|---|---|---|---|
| NCBITaxon:6239 (Caenorhabditis elegans) | transgenic human D76N and delta-N6 beta-2-microglobulin in bodywall muscle; WormBase strain CPV27 (WB:WBStrain00047152) | reduced motility, delayed development, shortened lifespan, widespread endogenous protein aggregation, blunted heat and ER stress response; growth and motility rescued by RNAi and by doxycycline | [PMID: 34639093](https://pubmed.ncbi.nlm.nih.gov/34639093/) |
| NCBITaxon:10090 (Mus musculus) | transgenic human D76N | secretion and circulation reproduced; visceral amyloid deposition not reproduced | [PMID: 24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/) |
| In vitro | recombinant D76N, P32L, P32G, delta-N6, V27M; position-76 substitution series | fibrillogenesis under physiological conditions, structures, stability, kinetics | [PMID: 22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/), [PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/), [PMID: 35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/), [PMID: 34827190](https://pubmed.ncbi.nlm.nih.gov/34827190/) |

<i class="fa-solid fa-circle-xmark"></i> There is no mouse model of this disease, as documented in F13. The Alliance disease label on the C. elegans record is "hereditary systemic amyloidosis 2", the legacy AMYLD2 name, which is why the model is not retrievable by searching MONDO:0971010.

Model limitations: the mouse reproduces biosynthesis and circulation but not the disease. The nematode reproduces proteotoxicity but has no heart, no mammalian enteric autonomic nervous system and no circulating beta-2-microglobulin pool, so it reports cellular stress rather than organ-selective extracellular deposition. The nematode system itself provides the relevant dissociation: toxicity severity "correlates with β2-m levels rather than with the presence of mutations" ([PMID: 37936921](https://pubmed.ncbi.nlm.nih.gov/37936921/)), so concentration drives the proteotoxic readout while the mutation drives the human visceral tropism, and the available models capture the first.

Applications and resources: the nematode supports compound screening and proteostasis mechanism; the in vitro system supports structure, stability, kinetics and inhibitor work and is where every mechanistic advance in this disease has come from. Resources: WormBase (CPV27, WB:WBStrain00047152), MGI (B2m, MGI:88127), Alliance of Genome Resources, PDB (native 2YXF, 4FXL, 5CS7, 5CSB; fibril 8A7T, 8A7O, 8A7Q, 6GK3; position-76 series 7NMO, 7NMC, 7NMT, 7NN5, 7NMV, 7NMR, 7NMY, 4RMW, 4RMU, 4RMV).

---

## Evidence base

| PMID | Evidence type | What it establishes | Relation to findings |
|---|---|---|---|
| [22693999](https://pubmed.ncbi.nlm.nih.gov/22693999/) | Human clinical | Index D76N kindred, autosomal dominant, gastrointestinal and autonomic phenotype, normal renal function and normal circulating beta-2-microglobulin, thermodynamically unstable and fibrillogenic variant, 1.40 Å structure | Supports F1, F3, F5, F9, F11, F14 |
| [35575118](https://pubmed.ncbi.nlm.nih.gov/35575118/) | Human clinical | Portuguese P32L kindred of 3, cardiomyopathy with transplantation, lowered serum beta-2-microglobulin, deposits composed exclusively of variant protein | Supports F3, F10, F11, and the P32L branch of the causal chain |
| [37223323](https://pubmed.ncbi.nlm.nih.gov/37223323/) | Human clinical | US P32L patient, bone scintigraphy falsely consistent with wild-type ATTR, biopsy gave B2M-type amyloid, heart transplantation with normal graft function at 2 years | Supports F12; the only post-transplant outcome datum |
| [32875920](https://pubmed.ncbi.nlm.nih.gov/32875920/) | Human clinical | V27M variant in a haemodialysis patient with macroglossia and salivary gland swelling, predominantly variant amyloid, "substantial differences" from D76N | Supports the three-disease comparative framing |
| [23734692](https://pubmed.ncbi.nlm.nih.gov/23734692/) | Human clinical | Doxycycline 100 mg daily in 3 dialysis patients: reduced articular pain and improved movement with unchanged deposits on MRI, one withdrawal for oesophagitis | Supports F10; the only clinical treatment experience in any beta-2-microglobulin amyloidosis |
| [24338476](https://pubmed.ncbi.nlm.nih.gov/24338476/) | Model organism | D76N assembles into MHC class I and circulates as free plasma species in a transgenic mouse, with MHC class I reducing protease susceptibility | Supports step 2 of the causal chain and F13 |
| [34639093](https://pubmed.ncbi.nlm.nih.gov/34639093/) | Model organism | C. elegans proteotoxicity, reduced motility, delayed development, shortened lifespan, endogenous protein aggregation, failure to upregulate BiP/hsp-4 on ER stress | Supports step 10 and F13 |
| [37936921](https://pubmed.ncbi.nlm.nih.gov/37936921/) | Model organism | Behavioural defect severity tracks beta-2-microglobulin concentration rather than mutation, more pronounced in wild-type worms | Challenges a naive reading of the nematode as a model of the mutation's effect; supports the model-limitation argument in F13 |
| [24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/) | In vitro | D76N forms fibrils under physiological extracellular conditions; transition primed by a hydrophobic-hydrophilic interface under physiological shear; wild type recruited in vitro but absent from deposits in vivo; alpha-crystallin inhibits recruitment | Supports F6, F14 and steps 5 and 7 |
| [34827190](https://pubmed.ncbi.nlm.nih.gov/34827190/) | In vitro | Synergy of destabilised native structure, sensitivity to lipids and polyphosphate, more effective nucleation, higher fibril stability, elevated affinity for extracellular matrix proteins | Supports F14 and the tropism inference |
| [29695721](https://pubmed.ncbi.nlm.nih.gov/29695721/) | In vitro and computational | Outer-strand destabilisation accounts for aggregation propensity; residue D76 is an interaction-network keystone | Independently supports F5 |
| [26625273](https://pubmed.ncbi.nlm.nih.gov/26625273/) | In vitro | Asn-scan of all aspartates with four crystal structures: no other Asp-to-Asn substitution reproduces the D76N phenotype | Supports F7 and refutes generic charge and pI mechanisms |
| [35613051](https://pubmed.ncbi.nlm.nih.gov/35613051/) | In vitro and in vivo | Saturation mutagenesis: residue 76 uniquely drives aggregation; improving mutations map to residues 60 to 66; stability uncorrelated with aggregation | Supports F7; separates stability from amyloidogenicity |
| [21068391](https://pubmed.ncbi.nlm.nih.gov/21068391/) | In vitro | Doxycycline inhibits self-association and stabilises native-like species | Supports F10 |
| [26921323](https://pubmed.ncbi.nlm.nih.gov/26921323/) | In vitro | D76N fibrils prime wild-type fibrillogenesis under physiological conditions | Supports the in vitro side of the branch at step 7, which patient data contradict |
| [29469914](https://pubmed.ncbi.nlm.nih.gov/29469914/) | In vitro and computational | Citrate-coated gold nanoparticles interfere with D76N and delta-N6 dimer assembly and inhibit fibril formation | Supports the preclinical therapeutic options in the treatment section |
| [28429761](https://pubmed.ncbi.nlm.nih.gov/28429761/) | In vitro and model organism | Nanobody Nb24 abrogates D76N fibril formation more potently than doxycycline and reduces variant concentration in the heart of B2M knockout mice | Supports the nanobody option in the treatment section |
| [31416179](https://pubmed.ncbi.nlm.nih.gov/31416179/) | Computational | Dimerisation hotspots at Tyr10, Phe30, His31, Trp60, Phe62, Arg97, with Lys75 and Trp95 newly predicted; terminal regions dominate at acidic pH, BC, DE and EF loops at physiological pH | Consistent with the B-factor redistribution measured in F5 |
| [28745031](https://pubmed.ncbi.nlm.nih.gov/28745031/) | Computational | Two folding intermediates, with the two-unstructured-termini species populated exclusively by the mutant and identified as the aggregation-competent form | Offers a route from F5 dynamics to F6 assembly |
| [32661194](https://pubmed.ncbi.nlm.nih.gov/32661194/) | In vitro | NMR measurement of the I-T state population shows no increase in D76N, excluding the I-T state as the origin of its rapid aggregation | <i class="fa-solid fa-scale-balanced"></i> Refutes a widely assumed intermediate model, leaving other non-native states responsible |
| [31527472](https://pubmed.ncbi.nlm.nih.gov/31527472/) | In vitro | Pressure-NMR and MD show the mutation loosens inter-sheet packing while perturbing peripheral dynamics, with a network including C- and D-strand residues | Independently supports the dynamics interpretation in F5 |
| [26348154](https://pubmed.ncbi.nlm.nih.gov/26348154/) | Computational | Solvation thermodynamics of the amyloidogenic intermediate: disrupted edge D-strand, increased exposed hydrophobic interface, increased solvation free energy | Consistent with the D-strand destabilisation measured in F5 |
| [10792621](https://pubmed.ncbi.nlm.nih.gov/10792621/) | In vitro | Beta-2-microglobulin induces MMP-1 without TIMP-1 from synovial fibroblasts, and doxycycline inhibits that release | Explains the symptomatic doxycycline benefit without deposit reduction in F10 |
| [25750126](https://pubmed.ncbi.nlm.nih.gov/25750126/) | Review | Compares wild-type and D76N amyloidoses, which differ in tissue localisation and pathological features | Frames the three-disease comparison |
| [40325559](https://pubmed.ncbi.nlm.nih.gov/40325559/) | Review, no abstract | Titled on the elusive phenotypes of hereditary beta-2-microglobulin amyloidosis | Noted; no content extracted because no abstract is available |

Computational evidence generated in this investigation, not from the literature: orthologue alignment of 80 reviewed B2M sequences (F8); gnomAD v4 allele-frequency and constraint analysis (F2); structural superposition, ion-pair distance and B-factor comparison of native and fibril coordinates (F5, F6); GTEx expression against organ tropism (F14); HPO, ClinVar, Orphanet and Alliance annotation audits (F4, F9, F11, F13).

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Sample size.** The clinical evidence base is 9 patients in 3 families on 2 alleles, reported between 2012 and 2023. No prevalence estimate, survival curve, penetrance figure, sex ratio or quality-of-life measure can be derived from it. The HPO frequencies are counts out of 1, 3 or 4 rather than population frequencies, and presenting them as percentages would misrepresent them.

<i class="fa-solid fa-triangle-exclamation"></i> **Contaminated annotation.** Several statements in Orphanet-derived resources (renal amyloidosis and chronic kidney disease as "frequent", bone cysts, joint pains, carpal tunnel syndrome) conflict with the primary clinical descriptions and appear to be imported from the dialysis-related disease. A knowledge base that ingests ORPHA:314652 uncritically will record renal failure as a frequent feature of a disease defined in part by normal renal function.

<i class="fa-solid fa-triangle-exclamation"></i> **The tissue-level gap.** The mechanism is strong at the protein level and weak at the tissue level. The step from circulating variant protein to organ-selective deposition is inferred from in vitro matrix and shear experiments plus the exclusion of local expression and of plasma concentration. It has not been demonstrated in patient tissue, and no single-cell, spatial or proteomic study of affected human organs exists.

<i class="fa-solid fa-triangle-exclamation"></i> **No depositing animal.** No animal model deposits variant beta-2-microglobulin amyloid in viscera. Candidate therapies can be tested only on in vitro fibrillogenesis and on nematode proteotoxicity, neither of which measures deposit burden in gut wall, heart or nerve.

<i class="fa-solid fa-triangle-exclamation"></i> **Structural caveats.** The B-factor comparison in F5 uses normalised Cα B-factors from crystal structures solved in different space groups at different resolutions with different refinement protocols, so crystal packing contributes to the residue-level differences. The temperature-matched pair 5CS7 against 5CSB from a single study is the stronger comparison and is reported as such. The fibril analysis rests on a single polymorph, 8A7T, with 3 others used for comparison.

<i class="fa-solid fa-triangle-exclamation"></i> **Conflicting intermediate models.** [PMID: 32661194](https://pubmed.ncbi.nlm.nih.gov/32661194/) excludes the I-T state as the origin of rapid D76N aggregation while [PMID: 28745031](https://pubmed.ncbi.nlm.nih.gov/28745031/) proposes a mutant-specific two-unstructured-termini intermediate. The identity of the aggregation-competent species is unresolved, which is why step 5 of the causal chain names the physical trigger rather than a named conformer.

<i class="fa-solid fa-circle-question"></i> **Untested.** Penetrance, sex ratio, whether P32L in Portugal and the US share a haplotype, whether the D76N and P32L organ emphases reflect the allele or chance, whether the nematode proteostasis failure contributes to human organ damage, and whether rabbit B2M is non-amyloidogenic.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Three curation corrections, actionable now.** Link ClinVar VCV000031907 to OMIM:620659 so the causal allele is retrievable by condition. Merge or cross-reference MONDO:0971010 with MONDO:0017810 so the definition and the phenotype annotations reach the same term. Flag HP:0001917, HP:0012622, HP:0012065, HP:0002756, HP:0030834, HP:0030836, HP:0030839 and HP:0002176 in the ORPHA:314652 annotation set as uncertain for the hereditary form.

<i class="fa-solid fa-flask"></i> **Rabbit-human B2M chimaeras.** Rabbit B2M carries Asn76 natively at 72.7 % identity to human with 27 other substitutions. Express rabbit B2M, human D76N, and reciprocal chimaeras swapping the 73-76 segment and its structural neighbourhood, then measure melting temperature and fibrillogenesis under the physiological shear conditions of [PMID: 24014031](https://pubmed.ncbi.nlm.nih.gov/24014031/). This tests directly whether the human sequence background, rather than Asn76 itself, confers amyloidogenicity, and it is the one experiment the comparative result makes both specific and cheap.

<i class="fa-solid fa-flask"></i> **A depositing animal.** The limiting resource. Options in order of cost: a knock-in mouse carrying human D76N B2M on a B2m-null background, which at least removes competing mouse protein; a rabbit model, given that rabbit tolerates Asn76 and might be made amyloidogenic by humanising the surrounding residues; or extending the existing transgenic mouse with a shear or matrix challenge, since local shear and matrix affinity are the remaining candidate tropism determinants.

<i class="fa-solid fa-vial"></i> **Test the matrix hypothesis on tissue.** The tropism inference is the weakest link in the causal chain. Measure binding of recombinant D76N and wild-type beta-2-microglobulin to decellularised matrix from affected organs (ileum, myocardium, tibial nerve, minor salivary gland) and from spared high-expressing organs (spleen, lung), under static and shear conditions. A positive result converts step 8 from inferred to demonstrated.

<i class="fa-solid fa-dna"></i> **Allele-selective knockdown.** The therapeutic approach with the clearest rationale and the clearest obstacle. Total B2M knockdown reproduces IMD43, so the work needed is allele-selective siRNA or base editing against c.286G>A, with MHC class I surface expression as the safety readout and plasma variant fraction as the efficacy readout, first in patient-derived cells.

<i class="fa-solid fa-magnifying-glass"></i> **Case ascertainment.** Nine published patients is almost certainly an undercount given the F12 failure mode: a patient with B2M cardiac amyloid, a positive bone scan and no TTR variant is currently labelled wild-type ATTR. Re-typing archived endomyocardial and gastrointestinal biopsies from "wild-type ATTR" patients who were young at presentation or had a family history would test this directly and is the fastest route to a cohort large enough for penetrance and survival estimates.


## Artifacts

- [OpenScientist final report](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hereditary_Beta-2-Microglobulin_Amyloidosis-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 26 |
| Quoted claims found in source | 26 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 123 |
| Resolved | 109 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 13 |
| Terms whose name was checked | 109 |
| Terms named correctly | 109 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620659` (7 mentions)
- `OMIM:241600` (3 mentions)
- `GARD:0027103` (1 mention)
- `UMLS:C5935573` (1 mention)
- `DOID:0080929` (2 mentions), reported as "DOID"
- `GARD:0021382` (1 mention)
- `Orphanet:314652` (1 mention)
- `UMLS:C4302669` (2 mentions)
- `ORDO:314652` (2 mentions)
- `OMIM:105200` (3 mentions)
- `ORPHA:314652` (7 mentions), reported as "Orphanet"
- `ORPHA:85446` (2 mentions)
- `MGI:88127` (2 mentions)

109 of 123 terms resolved to a current term; the rest could not be looked up either way.