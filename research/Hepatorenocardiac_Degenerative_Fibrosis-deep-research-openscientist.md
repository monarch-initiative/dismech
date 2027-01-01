---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-26T19:48:16.363469'
end_time: '2026-12-26T20:46:54.758187'
duration_seconds: 3518.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hepatorenocardiac Degenerative Fibrosis
  mondo_id: MONDO:0859254
  category: Mendelian
  causal_genes: TULP3
  omim_id: OMIM:619902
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
provider_job_id: d6fb5ad1-2fdb-40c1-b315-382d7ed94d05
provider_job_url: https://www.openscientist.io/job/d6fb5ad1-2fdb-40c1-b315-382d7ed94d05
run_metadata:
  job_id: d6fb5ad1-2fdb-40c1-b315-382d7ed94d05
citation_count: 15
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 18
  relevance_assessed: 15
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 106
  verified: 102
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 101
  labels_matching: 101
  not_configured: 3
  not_configured_terms:
  - OMIM:619902
  - MEDGEN:1808950
  - UMLS:C5676996
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 16
artifact_sources:
  openscientist_artifacts_zip: 16
artifacts:
- filename: final_report.html
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_gtex_panel.csv
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_gtex_panel.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtex panel
- filename: provenance_plot_1.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hepatorenocardiac Degenerative Fibrosis
- **MONDO ID:** MONDO:0859254 (if available)
- **Causal gene(s):** TULP3
- **OMIM:** OMIM:619902
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hepatorenocardiac Degenerative Fibrosis** covering all of the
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

# Hepatorenocardiac degenerative fibrosis (MONDO:0859254, OMIM:619902, TULP3)

## Summary

Hepatorenocardiac degenerative fibrosis is an autosomal recessive ciliopathy caused by biallelic loss-of-function variants in **TULP3** (HGNC:12425, tubby-like protein 3), the adaptor that loads membrane cargo onto intraflagellar transport complex A for delivery into the primary cilium. Loss of that adaptor strips ARL13B, INPP5E, GPR161, polycystin-1 and polycystin-2 from the ciliary membrane while leaving the cilium structurally intact, which releases a profibrotic transcriptional programme (WNT, TGF-beta, MAPK/ERK, mTOR, JAK/STAT) in three organs. The result is progressive degenerative liver fibrosis with portal hypertension, fibrocystic kidney disease progressing to kidney failure, and hypertrophic cardiomyopathy with atypical fibrotic patterns on histopathology. The disease was defined in 2022 in 15 mostly adult individuals from eight unrelated families ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)).

Five iterations of database analysis and literature work produced ten recorded findings. The disease is ultra-rare: summing curated pathogenic and likely pathogenic TULP3 alleles in gnomAD v4 gives a disease allele frequency q = 3.87e-4, so the expected birth prevalence is 1.50e-7, about 1 in 6.7 million births globally and 1 in 1.07 million in South Asian ancestry, driven by the splice-donor allele c.492+1G>A. TULP3 is tolerant of heterozygous loss of function (LOEUF 0.98, pLI 2.8e-10), which fits strictly recessive inheritance with healthy carriers. Two explanations for why liver, kidney and heart fail while other ciliated tissues are spared were tested and refuted: the target organs sit in the **low** tail of TULP3 expression across 54 GTEx tissues (median 15.2 against 27.2 TPM, Mann-Whitney U = 54, p = 0.020), and tubby-family paralogs do not buffer the spared organs (p = 0.73).

Two structural results shape clinical use. Across 26 fibrocystic, ciliopathy and sarcomeric genes in the Human Phenotype Ontology, TULP3 is the only gene annotated with renal cyst, portal hypertension and hypertrophic cardiomyopathy together; the nearest phenotypic neighbour is PKHD1 at Jaccard 0.133. All four reported missense alleles fall between residues 382 and 431, the final 61 residues of the 442-residue protein (13.8% of the coding sequence, p = 3.6e-4 under uniform placement), while seven truncating and four canonical splice alleles are spread across 90% of the gene. The practical gap is clinical: 116 ontology terms were verified for this report against only 13 primary papers, and 43 template items had to be recorded as not available, including every survival, life-expectancy, quality-of-life and treatment-response figure. MONDO:0859254 has no ICD-10, ICD-11, MeSH or Orphanet code, which blocks administrative epidemiology.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. The disease is a biallelic TULP3 ciliopathy with a liver-kidney-heart fibrotic triad

The index cohort comprised 15 mostly adult individuals from 8 unrelated families, ascertained by sequencing cohorts of genetically unsolved individuals with unexplained liver and kidney failure. The report states: "We detected bi-allelic deleterious variants in TULP3, encoding a critical adaptor protein for ciliary trafficking, in a total of 15 mostly adult individuals, originating from eight unrelated families, with progressive degenerative liver fibrosis, fibrocystic kidney disease, and hypertrophic cardiomyopathy with atypical fibrotic patterns on histopathology" ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)) **[human clinical]**.

Three independent reports confirm the gene-disease relationship. Two sisters from consanguineous parents are homozygous for c.1144C>T p.Arg382Trp with fibrocystic renal and hepatic disease ([PMID: 36276950](https://pubmed.ncbi.nlm.nih.gov/36276950/)). Two unrelated Chinese children with biallelic TULP3 variants presented as neonatal cholestasis, one progressing to liver transplant at age 2 and the other to liver fibrosis with portal hypertension at 7.5 years; that paper names the disease and its age ordering: "Biallelic pathogenic TULP3 variants have been associated with a novel ciliopathy named hepatorenocardiac degenerative fibrosis, which is characterised by hepatic fibrosis in childhood or early adulthood, fibrocystic kidney disease later in life and hypertrophic cardiomyopathy in the elderly" ([PMID: 40579123](https://pubmed.ncbi.nlm.nih.gov/40579123/)). A further case report adds an independent patient ([PMID: 40066670](https://pubmed.ncbi.nlm.nih.gov/40066670/)). ClinVar lists 10 TULP3 small variants annotated to the condition name "Hepatorenocardiac degenerative fibrosis".

### <i class="fa-solid fa-chart-column"></i> F2. TULP3 is loss-of-function tolerant in heterozygotes, and the predicted birth prevalence is 1 in 6.7 million

gnomAD v4 constraint for TULP3 (ENSG00000078246, chr12:2,877,223-2,941,138, GRCh38) shows observed/expected pLoF = 0.749 (90% CI 0.578 to 0.982, LOEUF 0.98), pLI = 2.8e-10, missense Z = 0.32, with 38 observed pLoF alleles against 50.7 expected **[computational]**. ClinVar holds 211 TULP3 records; of 138 small variants, 7 are pathogenic, 5 likely pathogenic, 74 VUS and 27 benign or likely benign.

| Ancestry group | Disease allele frequency q | q² | Expected births |
|---|---|---|---|
| Global | 3.87e-4 | 1.50e-7 | 1 in 6.7 million |
| South Asian | 9.66e-4 | 9.33e-7 | 1 in 1.07 million |
| Non-Finnish European | 4.17e-4 | 1.74e-7 | 1 in 5.8 million |
| East Asian | 1.56e-4 | 2.43e-8 | 1 in 41 million |
| African / African-American | 1.47e-4 | 2.16e-8 | 1 in 46 million |
| Admixed American | 1.17e-4 | 1.37e-8 | 1 in 73 million |
| Ashkenazi Jewish, Finnish, Middle Eastern | 0 observed | not estimable | no P/LP allele in the subset |

The single most frequent P/LP allele is the splice-donor c.492+1G>A (AC 266, global AF 1.66e-4, South Asian AF 8.4e-4), which has one homozygote in gnomAD v4; p.Arg408His is next at AF 1.05e-4. The presence of a homozygote in a database that depletes severe paediatric disease but not adult-onset disease points to incomplete or age-dependent penetrance for the milder hypomorphic alleles. The Hardy-Weinberg estimate exceeds the roughly 20 published cases by two orders of magnitude, so the condition is substantially underdiagnosed, which is expected for an adult-onset fibrotic phenotype that mimics cryptogenic cirrhosis, nephronophthisis-like kidney disease and sarcomeric hypertrophic cardiomyopathy.

{{figure:plot_1.png|caption=Reported TULP3 disease variants mapped onto the 442-residue protein, with gnomAD v4 derived birth prevalence by ancestry. The South Asian burden is driven almost entirely by the splice-donor allele c.492+1G>A.}}

### <i class="fa-solid fa-microscope"></i> F3. Disease variants break cargo delivery into the cilium while leaving the cilium intact

All five reported C-terminal changes (p.Arg382Trp, p.Met404Arg, p.Arg408His, p.Gly431Arg, plus the p.Tyr420fs frameshift) sit in the C-terminal tubby beta-barrel of TULP3 (UniProt O75386, 442 aa), while the UniProt-annotated IFT-A binding region is residues 23-68 **[computational]**.

Functional work establishes the consequence. IMCD3 cells expressing p.Arg382Trp lose ciliary cargo: "We show that inner medullary collecting duct-3 cells expressing the TULP3 R382W patient variant have a severely reduced ability to localize the membrane-associated proteins ARL13b, INPP5E, and GPR161 to the cilium, consistent with a loss of TULP3 function" ([PMID: 36276950](https://pubmed.ncbi.nlm.nih.gov/36276950/)) **[in vitro]**. The same paper places the residue in the lipid-binding fold: "The R382W patient mutation resides within the C-terminal Tubby domain, a conserved domain required for TULP3 to associate with phosphoinositides." Proximity-biotinylation plus structural screening maps the cargo-recognition surface: "The TULP3 residues we identified 1) were located on one side of the β-barrel of the tubby domain away from the phosphoinositide binding site, 2) mediated ciliary trafficking of lipidated and transmembrane cargoes" ([PMID: 39565681](https://pubmed.ncbi.nlm.nih.gov/39565681/)) **[in vitro]**. p.Met404Arg abolishes TULP3 expression and p.Gly431Arg reduces ciliary TULP3 localisation ([PMID: 40579123](https://pubmed.ncbi.nlm.nih.gov/40579123/)).

Downstream signalling in kidney is defined in mouse: "Cystic kidneys showed increased mitogen-activated protein kinase (MAPK)/extracellular signal-regulated kinase (ERK), mTOR, and persistently high cyclic AMP (cAMP) signaling, suggesting contribution of multiple factors to cystogenesis" ([PMID: 30799239](https://pubmed.ncbi.nlm.nih.gov/30799239/)) **[model organism]**. In patient material the transcriptional endpoint is explicit: "Transcriptomic studies demonstrated upregulation of profibrotic pathways with gene clusters for hypertrophic cardiomyopathy and WNT and TGF-β signaling" ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)) **[human clinical]**. The same study reports increased DNA damage ex vivo and a TULP3-SIRT1 interaction.

### <i class="fa-solid fa-heart-pulse"></i> F4. Phenotype frequencies: liver dominates, kidney is intermediate, cardiomyopathy affects a fifth

HPO annotations for OMIM:619902 (retrieved 2026-12-26, all sourced to the n = 15 cohort of [PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)) **[computational on human clinical data]**:

| Phenotype | HPO term | Frequency | Type |
|---|---|---|---|
| Portal hypertension | HP:0001409 (Portal hypertension) | 10/15 (67%) | clinical sign |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | 10/15 (67%) | laboratory |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | 9/15 (60%) | physical finding |
| Renal cyst | HP:0000107 (Renal cyst) | 7/14 (50%) | imaging |
| Cirrhosis | HP:0001394 (Cirrhosis) | 7/15 (47%) | pathology |
| Hyperechogenic kidneys | HP:0004719 (Hyperechogenic kidneys) | 6/14 (43%) | imaging |
| Hepatic bridging fibrosis | HP:0012852 (Hepatic bridging fibrosis) | 5/15 (33%) | histopathology |
| Enlarged kidney | HP:0000105 (Enlarged kidney) | 4/14 (29%) | imaging |
| Reduced corticomedullary differentiation | HP:0005565 (Reduced renal corticomedullary differentiation) | 3/14 (21%) | imaging |
| Hypertrophic cardiomyopathy | HP:0001639 (Hypertrophic cardiomyopathy) | 3/15 (20%), onset HP:0003581 (Adult onset) | imaging, histopathology |
| Hepatic encephalopathy | HP:0002480 (Hepatic encephalopathy) | 2/15 (13%) | complication |
| Hypersplenism | HP:0001971 (Hypersplenism) | 2/15 (13%) | clinical sign |
| Hepatocellular carcinoma | HP:0001402 (Hepatocellular carcinoma) | 1/15 (7%), onset HP:0011462 (Young adult onset) | neoplasm |
| Tubular luminal dilatation | HP:0032622 (Tubular luminal dilatation) | 1/1 biopsied | histopathology |
| Renal interstitial fibrosis | HP:0032948 (Renal interstitial fibrosis) | 1/1 biopsied | histopathology |
| Jaundice | HP:0000952 (Jaundice) | reported, no frequency | clinical sign |

Onset: HP:0011462 (Young adult onset) 7/15 (47%), HP:0011463 (Childhood onset) 5/15 (33%), HP:0003621 (Juvenile onset) 2/15 (13%), HP:0003593 (Infantile onset) 1/15 (7%). Inheritance HP:0000007 (Autosomal recessive inheritance).

### <i class="fa-solid fa-circle-xmark"></i> F5. Organ selectivity is not explained by high TULP3 expression or by paralog buffering

GTEx v8 median expression across 54 tissues shows TULP3 everywhere (median 24.7 TPM, 1.3 TPM in whole blood to 86.8 TPM in ectocervix, CV 0.73) **[computational]**. The affected organs rank low: Heart_Left_Ventricle 4.06 TPM (rank 53/54), Liver 5.36 TPM (52/54), Heart_Atrial_Appendage 15.18 TPM (36/54), Kidney_Cortex 15.94 TPM (34/54), Kidney_Medulla 20.71 TPM (31/54). Target organs against the other 49 tissues: median 15.2 against 27.2 TPM, Mann-Whitney U = 54, one-sided p = 0.020, rank-biserial r = +0.56. <i class="fa-solid fa-circle-xmark"></i> The hypothesis that target organs are high expressors is refuted, and the direction is opposite to the prediction.

The second hypothesis fails too. The (TUB + TULP1 + TULP2 + TULP4)/TULP3 expression ratio is 0.73 in target organs against 0.71 elsewhere (U = 110, p = 0.73). Paralog buffering does not mark the spared organs. TULP1 and TULP2 are essentially absent outside retina and testis (TULP1 ≤ 0.37 TPM, TULP2 ≤ 1.1 TPM outside testis at 65.2 TPM), so no tissue has meaningful paralog cover.

<i class="fa-solid fa-lightbulb"></i> What remains is a dosage-threshold model: tissues with the smallest baseline TULP3 reserve cross the functional threshold first when biallelic hypomorphic alleles cut residual activity. This fits the mouse quantitative allelic series, which "shows distinct dose-response effects on viability, brain overgrowth, weight gain, and cystic kidney disease" ([PMID: 41000950](https://pubmed.ncbi.nlm.nih.gov/41000950/)) **[model organism]**. <i class="fa-solid fa-triangle-exclamation"></i> GTEx is bulk tissue, and the ciliated cells that matter (cholangiocytes in liver, collecting duct and tubular epithelium in kidney) are a minority of cells in these organs, so bulk TPM understates cell-type-specific expression. The test refutes "high expression predicts vulnerability" without by itself establishing the threshold model.

{{figure:plot_2.png|caption=Two refuted explanations for organ selectivity. TULP3 expression across 54 GTEx tissues places the affected organs in the low tail (U = 54, p = 0.020), and the tubby-paralog to TULP3 ratio shows no difference between target and spared organs (p = 0.73), plotted beside the HPO phenotype frequencies.}}

### <i class="fa-solid fa-magnifying-glass"></i> F6. Only TULP3 carries renal cyst, portal hypertension and hypertrophic cardiomyopathy together

HPO gene-to-disease annotations were pulled for 26 genes (TULP3, PKHD1, PKD1, PKD2, DNAJB11, GANAB, ALG8, PRKCSH, SEC63, IFT140, IFT172, WDR19, WDR35, IFT122, TTC21B, TMEM67, NPHP3, NPHP1, INVS, CC2D2A, CEP290, HNF1B, ALMS1, BBS1, MYBPC3, MYH7) **[computational]**.

| Pattern | Genes | Count |
|---|---|---|
| Renal cyst + portal hypertension + hypertrophic cardiomyopathy | TULP3 | 1/26 |
| Renal cyst + portal hypertension, no cardiomyopathy | PKHD1, TMEM67, NPHP3, CC2D2A | 4/26 |
| Hypertrophic cardiomyopathy, no hepatorenal features | MYBPC3, MYH7 | 2/26 |

Jaccard similarity of the full HPO term set to TULP3: PKHD1 0.133, NPHP3 0.087, PKD2 0.083, GANAB 0.080, MYBPC3 0.062, all others below 0.062, with IFT172 and IFT122 lowest at 0.010. TULP3 has the narrowest annotation in the panel (21 terms, 7 organ-system categories excluding inheritance) against IFT140 at 245 terms / 22 categories and ALMS1 at 187 terms / 22 categories. TULP3 lacks HP:0000556 (Retinal dystrophy), HP:0010442 (Polydactyly), HP:0001249 (Intellectual disability) and HP:0000090 (Nephronophthisis), each annotated to 3 or more of the five core IFT-A genes.

The cardiac component is what separates this disease at the bedside: ductal plate malformation physiology plus fibrocystic kidney disease plus an unexplained hypertrophic cardiomyopathy is the pattern that should trigger TULP3 testing. Sparing of the retinal, skeletal and neurodevelopmental features that define core IFT-A subunit disease fits TULP3 acting as a peripheral cargo adaptor: removing the adaptor removes a cargo subset while the core complex still runs. A review places the gene in that group: "Classical loci (PKHD1, PKD1, PKD2) more commonly associated with cystic kidney disease remain central to aetiology, while ER/glycosylation protein homeostasis genes (GANAB, ALG8, PRKCSH, SEC63, DNAJB11), trafficking/IFT-A and WDR/dynein-2 components (TULP3, WDR family) are increasingly recognised" ([PMID: 42855640](https://pubmed.ncbi.nlm.nih.gov/42855640/)). <i class="fa-solid fa-triangle-exclamation"></i> The breadth comparison is confounded by study effort: TULP3 has one disease entry from one cohort of 15 while IFT140 and CEP290 have 8 to 10 entries accumulated over two decades.

{{figure:plot_3.png|caption=Phenotype-based differential diagnosis across 26 fibrocystic, ciliopathy and sarcomeric genes. The heatmap shows discriminating HPO terms, the bars show Jaccard similarity to TULP3 with PKHD1 nearest at 0.133, and the right panel shows annotation breadth per gene.}}

### <i class="fa-solid fa-dna"></i> F7. Missense alleles cluster in the final 61 residues while truncating alleles span 90% of the gene

Fifteen reported disease alleles on NM_003324.5 split into 7 truncating (p.Arg24Ter, p.Gln25Ter, p.Ser102Ter, p.Leu182fs, p.Tyr222Ter, p.Lys268fs, p.Tyr420fs), 4 canonical splice (c.492+1G>A, c.809+2T>C, c.810-1G>C, c.1023+1G>A) and 4 missense (p.Arg382Trp, p.Met404Arg, p.Arg408His, p.Gly431Arg), plus one multi-exon deletion c.(41+1_42-1)_(696+1_697-1)del. Truncating alleles span residues 24 to 420, covering 90% of the protein. All four missense alleles lie between residues 382 and 431, inside the final 61 residues, which are 13.8% of the coding sequence; under uniform placement the probability of all four landing there is 0.138^4 = 3.6e-4 **[computational]**.

Two allele classes converge on one outcome. Truncating and splice alleles anywhere remove the protein; every missense allele sits in the C-terminal lipid-binding fold where p.Arg382Trp abolishes ciliary delivery of ARL13B, INPP5E and GPR161 without destroying the protein. <i class="fa-solid fa-triangle-exclamation"></i> Missense tolerance across the rest of TULP3, including the IFT-A association region at residues 23-68, has not been tested, so the clustering marks where loss of function is achievable by a single residue change without proving the N-terminus is dispensable.

{{figure:plot_4.png|caption=TULP3 allele lollipop on the 442-residue protein with the IFT-A association region at residues 23-68 marked, beside HPO phenotype frequencies with exact denominators from the n = 15 cohort.}}

### <i class="fa-solid fa-flask"></i> F8. Adult zebrafish reproduce the hepatorenal phenotype; no model reproduces the cardiomyopathy

Orthologs (NCBI Gene): human TULP3 GeneID 7289, NCBITaxon:9606 (Homo sapiens); mouse Tulp3 22158, NCBITaxon:10090 (Mus musculus); rat Tulp3 688749, NCBITaxon:10116 (Rattus norvegicus); zebrafish tulp3 566221, NCBITaxon:7955 (Danio rerio); Xenopus tropicalis tulp3 100144732; dog TULP3 611832; cow TULP3 516380; rhesus TULP3 709100.

Zebrafish: "In line with these findings, adult Tulp3 knockout zebrafish displayed liver fibrosis and kidney cyst phenotypes" ([PMID: 40940409](https://pubmed.ncbi.nlm.nih.gov/40940409/)) **[model organism]**. Embryos show "well-known ciliopathy-associated phenotypes including pronephric cysts, body curvature and altered left-right asymmetry", with reduced urp1 expression, adult scoliosis, reduced cilia number and length, and upregulated profibrotic Wnt and Jak/Stat signalling.

Mouse: the constitutive knockout is embryonic lethal with multi-organ developmental abnormalities, while tissue-specific knockouts and viable missense alleles cause polycystic kidney disease ([PMID: 41000950](https://pubmed.ncbi.nlm.nih.gov/41000950/)). A forward-genetics hypomorph parallels the human missense class: "Mice homozygous for a hypomorphic missense mutation within the conserved Tubby domain of Tulp3 develop cysts at late embryonic stages, leading to severe postnatal loss of kidney function" ([PMID: 30799240](https://pubmed.ncbi.nlm.nih.gov/30799240/)).

| Human feature | Adult zebrafish | Mouse | In vitro |
|---|---|---|---|
| Liver fibrosis | <i class="fa-solid fa-circle-check"></i> reproduced | not reported | not applicable |
| Fibrocystic kidney disease | <i class="fa-solid fa-circle-check"></i> reproduced | <i class="fa-solid fa-circle-check"></i> reproduced | cargo defect modelled |
| Hypertrophic cardiomyopathy | <i class="fa-solid fa-circle-xmark"></i> not reported | <i class="fa-solid fa-circle-xmark"></i> not reported | not applicable |
| Hepatocellular carcinoma | not reported | not reported | not applicable |
| Adult, slow progression | partly, in adult fish | no, embryonic or early postnatal | not applicable |

### <i class="fa-solid fa-pills"></i> F9. No TULP3-directed therapy or trial exists

ClinicalTrials.gov API v2, queried 2026-12-26 for "TULP3": **0 studies** **[computational]**. The nearest records are observational, NCT00068224 (Clinical and Molecular Investigations Into Ciliopathies, completed) and NCT01401998 (ARPKD Database Study, recruiting). The state of the field for this disease group is stated directly: "Currently, clinical management focuses primarily on the surveillance and treatment of portal hypertensive complications, with a conspicuous absence of targeted therapies addressing the underlying disease processes" ([PMID: 42755537](https://pubmed.ncbi.nlm.nih.gov/42755537/)) **[human clinical review]**.

### <i class="fa-solid fa-database"></i> F10. The knowledge base is ontology-rich and literature-poor

116 ontology terms were verified by live query for this report (HP 37, NCIT 23, GO 21, CHEBI 12, CL 9, UBERON 9, NCBITaxon 4, MONDO 1), none recalled from memory. Against these, 13 distinct primary PMIDs support the entire disease and 43 template items were recorded as not available. Section 5 (environmental) has zero disease-specific literature. Every percentage in the phenotype table has a 95% Wilson interval wider than 25 percentage points (hypertrophic cardiomyopathy 3/15 = 20%, 95% CI 7.0% to 45.2%).

{{figure:plot_6.png|caption=Evidence coverage per template section: ontology terms verified in blue, distinct primary PMIDs cited in green and documented evidence gaps in red, with the ontology term count by source on the right.}}

---

## Mechanistic model

### Ordered causal chain

1. **Biallelic loss-of-function variants in TULP3** (truncating, canonical splice or C-terminal missense) **lead to** absent or non-functional tubby-like protein 3 in every ciliated cell. **[human clinical, in vitro; demonstrated]**
2. Loss of functional TULP3 **results in** failure of the IFT-A adaptor function: the N-terminal IFT-A association region (residues 23-68) and the C-terminal tubby fold, which binds CHEBI:18348 (1-phosphatidyl-1D-myo-inositol 4,5-bisphosphate) through GO:0005546 (phosphatidylinositol-4,5-bisphosphate binding), can no longer bridge membrane cargo to the transport machinery. **[in vitro; demonstrated]**
3. Adaptor failure **leads to** selective depletion of cargo from GO:0060170 (ciliary membrane): ARL13B, INPP5E, GPR161, polycystin-1 and polycystin-2, with GO:0061512 (protein localization to cilium) impaired while GO:1905515 (non-motile cilium assembly) stays largely intact. In mouse kidney, cysts arise with structurally intact cilia. **[in vitro, model organism; demonstrated]**
4. The chain branches:
   - **4a.** Loss of ciliary GPR161 **results in** altered ciliary CHEBI:17489 (3',5'-cyclic AMP) and PKA tone and derepression of GO:0007224 (smoothened signaling pathway) through altered GLI processing. **[model organism, in vitro; demonstrated for GPR161 biology, inferred for its contribution to human liver and heart fibrosis]**
   - **4b.** Loss of ciliary polycystin-1 and polycystin-2 **leads to** cilia-dependent cyst activation, the effector route of polycystic kidney disease; the nephron-specific Tulp3 knockout gives a cystic severity between polycystin-1 loss and complete cilia loss. **[model organism; demonstrated in kidney, inferred for liver]**
   - **4c.** TULP3 interacts with SIRT1 in GO:0005634 (nucleus), and patient-derived cells show increased DNA damage ex vivo, engaging GO:0006974 (DNA damage response). **[in vitro; interaction and damage demonstrated, the link to organ fibrosis inferred]**
5. The branches converge and **result in** a profibrotic transcriptional programme: GO:0016055 (Wnt signaling pathway), GO:0060070 (canonical Wnt signaling pathway), GO:0007179 (transforming growth factor beta receptor signaling pathway), GO:0070371 (ERK1 and ERK2 cascade), mTOR and JAK/STAT signalling, with gene clusters for hypertrophic cardiomyopathy. **[human clinical, model organism; demonstrated]**
6. The programme acts in each organ and **leads to** GO:0050673 (epithelial cell proliferation), GO:0030198 (extracellular matrix organization) and GO:0030199 (collagen fibril organization):
   - **6a. Liver:** failed ductal plate remodelling in CL:1000488 (cholangiocyte) **results in** ductal plate malformation, aberrant biliary branching and periportal then bridging fibrosis driven by activated CL:0000632 (hepatic stellate cell). **[human clinical; demonstrated for the ciliopathy class, inferred in detail for TULP3]**
   - **6b. Kidney:** cargo loss in CL:1000454 (kidney collecting duct epithelial cell) and CL:1000449 (epithelial cell of nephron) **leads to** tubular luminal dilatation, cysts and interstitial fibrosis. **[model organism, human clinical; demonstrated]**
   - **6c. Heart:** the same programme in CL:0000746 (cardiac muscle cell) and CL:0002548 (fibroblast of cardiac tissue) **results in** myocyte hypertrophy with an atypical fibrotic pattern. **[human clinical; demonstrated histologically, cell-autonomous mechanism inferred]**
7. Organ fibrosis **leads to** the clinical endpoints: portal hypertension, hypersplenism, varices, hepatic encephalopathy and in one individual hepatocellular carcinoma; chronic kidney disease progressing to kidney failure; adult-onset hypertrophic cardiomyopathy. **[human clinical; demonstrated]**

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  A [label="Biallelic TULP3\nloss of function"];
  B [label="IFT-A cargo\nadaptor fails"];
  C [label="Ciliary membrane\ncargo depleted"];
  D1 [label="GPR161 loss:\ncAMP/PKA, Hedgehog"];
  D2 [label="Polycystin loss:\ncyst activation"];
  D3 [label="TULP3-SIRT1:\nDNA damage"];
  E [label="Profibrotic programme\nWNT, TGF-beta, ERK,\nmTOR, JAK/STAT"];
  F1 [label="Liver: ductal plate\nmalformation, fibrosis"];
  F2 [label="Kidney: tubular dilatation,\ncysts, interstitial fibrosis"];
  F3 [label="Heart: hypertrophy,\natypical fibrosis"];
  G1 [label="Portal hypertension,\nencephalopathy, HCC"];
  G2 [label="Chronic kidney disease,\nkidney failure"];
  G3 [label="Hypertrophic\ncardiomyopathy"];
  A -> B -> C;
  C -> D1;
  C -> D2;
  C -> D3 [style=dashed];
  D1 -> E;
  D2 -> E;
  D3 -> E [style=dashed];
  E -> F1;
  E -> F2;
  E -> F3 [style=dashed];
  F1 -> G1;
  F2 -> G2;
  F3 -> G3;
}
```

{{figure:plot_5.png|caption=Mechanism schematic for hepatorenocardiac degenerative fibrosis: the seven-step causal chain from biallelic TULP3 loss through ciliary cargo depletion and the three-way branch to the hepatic, renal and cardiac endpoints.}}

---

## Disease knowledge base entry

### 1. Disease information

A progressive degenerative fibrosis of liver, kidney and heart caused by biallelic TULP3 variants. Most individuals present in late childhood or young adulthood with signs of portal hypertension or with incidentally found hepatosplenomegaly and raised transaminases. Kidney disease is fibrocystic and may be silent until chronic kidney disease declares itself. Cardiac involvement is a hypertrophic cardiomyopathy of adult onset. Liver histology shows the ductal plate malformation spectrum.

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0859254 (hepatorenocardiac degenerative fibrosis) |
| OMIM | 619902 |
| MedGen | 1808950 |
| UMLS | C5676996 |
| Orphanet | none cross-referenced |
| ICD-10 | none assigned |
| ICD-11 | none assigned |
| MeSH | none assigned |
| Causal gene | TULP3, HGNC:12425, NCBI GeneID 7289, Ensembl ENSG00000078246, UniProt O75386, OMIM 604730 |

MONDO:0859254 carries exactly three cross-references (MEDGEN:1808950, OMIM:619902, UMLS:C5676996), no synonyms and no text definition. OMIM uses the abbreviation HRCDF. The literature also describes patients under the descriptive phrase "TULP3-related fibrocystic renal and hepatic disease".

All information is from disease-level aggregated resources (OMIM, Mondo, HPO, ClinVar, gnomAD) built on individual-patient case series. No EHR cohort, registry or administrative dataset exists. The absent ICD and MeSH codes mean the disease cannot be counted in administrative health data.

### 2. Etiology

Biallelic (homozygous or compound heterozygous) loss-of-function variants in TULP3 cause the disease. It is monogenic. No environmental, infectious or toxic trigger has been reported.

Carrier status is not a risk factor: TULP3 is tolerant of heterozygous loss of function (LOEUF 0.98, pLI 2.8e-10) and no heterozygous phenotype has been reported. Consanguinity is a family-level risk factor, as in the two sisters homozygous for p.Arg382Trp ([PMID: 36276950](https://pubmed.ncbi.nlm.nih.gov/36276950/)).

No modifier gene is identified. Variable organ involvement within the cohort (liver-only disease in some, kidney failure in others, 3 of 15 with cardiomyopathy) is unexplained. Residual TULP3 function, modifier alleles and stochastic fibrotic progression have not been distinguished. No protective allele is described. The mouse dose-response series implies any factor raising residual TULP3 output would be protective, and no such factor is identified in humans. No gene-environment interaction has been studied, so avoidance of hepatotoxins and nephrotoxins rests on general hepatology grounds.

### 3. Phenotypes

Frequencies, HPO terms and onset modifiers are in finding F4. All organ phenotypes are progressive, none episodic or relapsing. The liver phenotype runs from asymptomatic transaminase elevation to decompensated portal hypertension with variceal bleeding and encephalopathy. The kidney phenotype runs from hyperechogenic kidneys with preserved function to kidney failure requiring replacement therapy. The cardiac phenotype is late and affects a minority.

Phenotypes specifically absent: HP:0000556 (Retinal dystrophy), HP:0010442 (Polydactyly), HP:0001249 (Intellectual disability) and HP:0000090 (Nephronophthisis), each annotated to 3 or more of the five core IFT-A genes. Their absence is a positive bedside discriminator, with the caveat that only 15 individuals have been reported.

Quality of life: no EQ-5D, SF-36 or PROMIS data exist for this disease. Per-phenotype impact can be inferred only from congenital hepatic fibrosis, where "the long-term disease burden is profound, adversely affecting both quality of life and prognosis" ([PMID: 42755537](https://pubmed.ncbi.nlm.nih.gov/42755537/)) **[human clinical, related disease]**.

### 4. Genetic and molecular information

TULP3, HGNC:12425, chromosome 12p13.33 (GRCh38 chr12:2,877,223-2,941,138), RefSeq transcript NM_003324.5, canonical Ensembl transcript ENST00000448120, protein UniProt O75386, 442 amino acids. No aneuploidy, translocation or inversion causes this disease. One intragenic multi-exon deletion is reported.

Protein architecture (UniProt O75386): residues 23-68 are annotated "Required for association with the IFT complex A (IFT-A)"; residues 101-177 are disordered; the C-terminal half carries the tubby fold, represented by Pfam PF01167 (Tub) and InterPro IPR000007, IPR025659, IPR018066, with the N-terminal module as Pfam PF16322 (Tub_N) / InterPro IPR005398. <i class="fa-solid fa-triangle-exclamation"></i> InterPro match coordinates were not retrievable because of repeated API timeouts, so domain boundaries are left unquantified.

Reported disease alleles on NM_003324.5 and their distribution are in finding F7. ClinVar germline classifications for these alleles are pathogenic or likely pathogenic by ACMG/AMP criteria (PVS1 for null variants in a gene with an established loss-of-function mechanism, PS3 functional evidence for missense alleles, plus segregation and rarity). VUS dominate the remaining small variants (74 of 138), as expected for a gene with 15 reported patients.

All reported disease alleles are germline. No somatic TULP3 variant is implicated. Functional consequence is loss of function in both allele classes, with no gain-of-function or dominant-negative mechanism reported.

Epigenetics: no DNA methylation, histone or chromatin study of this disease exists. The one epigenetic-adjacent observation is the TULP3 interaction with the NAD-dependent deacetylase SIRT1 with increased DNA damage ex vivo ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)). Whether SIRT1 deacetylation targets are altered in patient tissue is untested. Relevant chemical entities: CHEBI:15846 (NAD(+)), CHEBI:18348 (1-phosphatidyl-1D-myo-inositol 4,5-bisphosphate), CHEBI:17489 (3',5'-cyclic AMP).

### 5. Environmental information

No environmental, occupational, toxic or radiation exposure has been linked to this disease. No lifestyle factor (smoking, alcohol, diet, exercise) has been studied in TULP3 patients. No infectious agent causes or triggers it. These sections are empty for want of study, not from negative results.

### 6. Mechanism and pathophysiology

The ordered causal chain and diagram are above under Mechanistic model. Supporting detail:

**Molecular pathways.** WNT and TGF-beta from patient transcriptomics ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)); MAPK/ERK, mTOR and cAMP from the mouse nephron knockout ([PMID: 30799239](https://pubmed.ncbi.nlm.nih.gov/30799239/)); JAK/STAT and WNT in zebrafish ([PMID: 40940409](https://pubmed.ncbi.nlm.nih.gov/40940409/)); Hedgehog through ciliary GPR161 and SMO.

**Cellular processes.** GO:0042073 (intraciliary transport), GO:0061512 (protein localization to cilium), GO:0050673 (epithelial cell proliferation), GO:0030198 (extracellular matrix organization), GO:0030199 (collagen fibril organization), GO:0006974 (DNA damage response), GO:0007368 (determination of left/right symmetry), which is altered in zebrafish embryos.

**Protein dysfunction.** Loss of adaptor function, with no misfolding or aggregation. The tubby fold binds PI(4,5)P2 in the ciliary membrane while the N-terminal region binds IFT-A. Disease alleles break one or both ends of that bridge. GO:0120160 (intraciliary transport particle A binding), GO:0005546 (phosphatidylinositol-4,5-bisphosphate binding).

**Metabolic changes.** No metabolomic or lipidomic study of this disease exists. The relevant lipid is the ciliary phosphoinositide pool, where INPP5E normally keeps PI(4,5)P2 low. Its loss from cilia alters the lipid environment TULP3 itself reads, a feed-forward element expected on mechanism and untested in patient tissue.

**Immune involvement.** No autoimmune or immunodeficiency component. Inflammation in the fibrotic liver and kidney is secondary to tissue injury.

**Tissue damage.** Fibrosis is the shared endpoint: "Organ fibrosis is a shared endpoint of many diseases, yet underlying mechanisms are not well understood" ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)). Oxidative stress and ischaemia have not been implicated directly. DNA damage has.

**Biochemical abnormalities.** No enzyme deficiency, receptor defect or ion channel defect in the classical sense. The defect is a failed protein-lipid-cargo bridge. The receptor abnormality is mislocalisation of GPR161 and the polycystin complex with preserved expression.

**Molecular profiling.** Transcriptomics in patient material and in zebrafish, as above. Proteomics: proximity-biotinylation mapping of TULP3-dependent ciliary cargo ([PMID: 39565681](https://pubmed.ncbi.nlm.nih.gov/39565681/)) **[in vitro]**. No metabolomics, lipidomics, spatial transcriptomics or patient single-cell data exist. Human Protein Atlas assigns TULP3 to single-cell expression cluster 89, mesenchymal cell types with ECM organization, with "Low cell type specificity" and detection in many cell types **[computational]**.

**Functional genomics.** No published CRISPR or RNAi screen targets this disease. TULP3 appears in ciliary trafficking screens as an IFT-A adaptor.

### 7. Anatomical structures affected

Primary organs: UBERON:0002107 (liver), UBERON:0002113 (kidney), UBERON:0000948 (heart). Body systems: digestive, genitourinary, cardiovascular.

Secondary involvement: spleen, through hepatosplenomegaly and hypersplenism from portal hypertension; UBERON:0001043 (esophagus) through varices; the nervous system through hepatic encephalopathy, which is a metabolic consequence of liver failure.

Tissue and cell level: biliary epithelium of UBERON:0002394 (bile duct) and UBERON:0001279 (portal triad), CL:1000488 (cholangiocyte), with CL:0000632 (hepatic stellate cell) as the matrix-producing effector and CL:0000182 (hepatocyte) secondarily injured. Renal tubular epithelium of UBERON:0001231 (nephron tubule), CL:1000454 (kidney collecting duct epithelial cell), CL:1000449 (epithelial cell of nephron), CL:0002518 (kidney epithelial cell), with CL:0000057 (fibroblast) driving interstitial fibrosis. Myocardium of UBERON:0002084 (heart left ventricle), CL:0000746 (cardiac muscle cell) and CL:0002548 (fibroblast of cardiac tissue).

Subcellular: GO:0005929 (cilium), GO:0060170 (ciliary membrane), GO:0036064 (ciliary basal body), GO:0005930 (axoneme), GO:0005886 (plasma membrane), GO:0005634 (nucleus).

Lateralization: bilateral and symmetric in the kidneys, diffuse in liver and heart. Left-right asymmetry determination is disturbed in zebrafish embryos lacking tulp3, with no laterality defect reported in affected humans.

### 8. Temporal development

Onset annotations are in finding F4: young adult 47%, childhood 33%, juvenile 13%, infantile 7%. The pattern is insidious and chronic with no acute presentation. The cardiomyopathy annotation carries HP:0003581 (Adult onset) and hepatocellular carcinoma HP:0011462 (Young adult onset), so cardiac and neoplastic complications arrive after the hepatic and renal ones.

No formal staging system exists. A practical description, by analogy with congenital hepatic fibrosis: an early stage of raised transaminases and hyperechogenic kidneys with preserved organ function; an intermediate stage of established hepatic fibrosis with hepatosplenomegaly and declining glomerular filtration; an advanced stage of portal hypertension with varices, hypersplenism and encephalopathy, and of kidney failure; a terminal stage requiring transplantation, with hepatocellular carcinoma and cardiomyopathy as late events.

Progression is lifelong with no remission, spontaneous or treatment-induced. Rate is variable: the same genetic lesion produced childhood presentations and adult diagnoses in one cohort. The ductal plate forms in fetal life, so the biliary malformation component is developmental and set at birth while fibrosis accumulates afterwards. The intervention window is postnatal and long, though no intervention exists. This inference comes from ciliopathy liver biology ([PMID: 42855640](https://pubmed.ncbi.nlm.nih.gov/42855640/)), not from TULP3-specific data.

### 9. Inheritance and population

Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Affected individuals are homozygous or compound heterozygous. Parents are unaffected heterozygotes. Prevalence estimates by ancestry are in finding F2. Implied carrier frequency is roughly 1 in 1,300 globally. <i class="fa-solid fa-triangle-exclamation"></i> The estimate assumes complete penetrance, no missed alleles and no population structure beyond gnomAD groupings, and will be biased downward because ultra-rare private alleles are absent from population databases.

Penetrance of the hepatorenal phenotype appears complete in reported biallelic individuals, though ascertainment through liver and kidney failure guarantees this. Expressivity is variable: 67% portal hypertension, 50% renal cysts, 20% cardiomyopathy within one cohort of comparable loss-of-function genotypes. Anticipation is not applicable, since no repeat expansion mechanism exists. Germline mosaicism is not reported.

No founder effect is established. The recurrent allele c.492+1G>A (global AF 1.66e-4, one homozygote) with an elevated South Asian carrier burden is the candidate, and no haplotype study has been done. Consanguinity contributes, as in all ultra-rare recessive disease. No sex bias is reported and none is expected for an autosomal gene. The age distribution of reported cases is skewed to adolescents and adults. The eight index families came from several countries across Europe and the Middle East, with further cases from Iran and China. No endemic focus exists.

### 10. Diagnostics

**Laboratory.** NCIT:C74954 (Liver Function Test) and NCIT:C74972 (Renal Function Test). Expected abnormalities: raised transaminases (67%), raised alkaline phosphatase in a cholestatic pattern, rising CHEBI:16737 (creatinine), thrombocytopenia and anaemia from hypersplenism, raised CHEBI:16990 (bilirubin IXalpha) in decompensated disease. No disease-specific biochemical marker exists, and no circulating protein, metabolite or imaging biomarker is validated. The genetic variant is the only specific marker.

**Imaging.** NCIT:C17230 (Ultrasound Imaging) for hepatosplenomegaly, hyperechogenic kidneys, renal cysts and portal flow. NCIT:C113775 (Magnetic Resonance Cholangiopancreatography) for biliary anatomy, which in the fibropolycystic liver differential shows "hypertrophy of the left and caudate lobes, small hepatic cysts, mild non-obstructive dilatation of the intrahepatic and extrahepatic bile ducts, and splenomegaly with portosystemic collaterals" ([PMID: 43180787](https://pubmed.ncbi.nlm.nih.gov/43180787/)) **[human clinical, related disease]**. NCIT:C16525 (Echocardiography Test) is required because cardiomyopathy affects a fifth of patients and is adult-onset. NCIT:C137915 (Magnetic Resonance Imaging of the Heart) characterises the fibrotic pattern. Upper endoscopy screens for varices.

**Biopsy and pathology.** NCIT:C51677 (Liver Biopsy) is central: "Liver biopsy demonstrated ductal plate malformation with periportal fibrosis and cytokeratin 7-positive malformed ducts, consistent with CHF" ([PMID: 43180787](https://pubmed.ncbi.nlm.nih.gov/43180787/)), progressing to HP:0012852 (Hepatic bridging fibrosis) and cirrhosis. Kidney biopsy shows tubular luminal dilatation and interstitial fibrosis. Cardiac histopathology shows hypertrophy "with atypical fibrotic patterns" ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)), which distinguishes it from the classic myocyte disarray of sarcomeric hypertrophic cardiomyopathy.

**Genetic testing.** The route that identified this disease was broad sequencing of unsolved cases: "We performed massively parallel sequencing by using cohorts of genetically unsolved individuals with unexplained liver and kidney failure and correlated this with clinical, imaging, and histopathological analyses" ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)). Recommended approach: NCIT:C101295 (Whole Exome Sequencing) or NCIT:C101294 (Whole Genome Sequencing) first-line in unexplained combined hepatic and renal fibrocystic disease, with WGS adding deep intronic and structural allele detection, relevant because one multi-exon deletion is reported. Ciliopathy, polycystic kidney and cholestasis panels that include TULP3 are an alternative; panels predating 2022 do not contain the gene, which is a practical pitfall. NCIT:C15709 (Genetic Testing) single-gene TULP3 testing applies only to familial variant confirmation and cascade testing. Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat expansion testing have no role, since none of these mechanisms causes the disease.

**Omics diagnostics.** RNA sequencing can confirm the consequence of canonical splice alleles, which are 4 of 15 reported alleles. No proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists.

**Clinical criteria.** No society guideline or formal diagnostic criteria exist. Diagnosis rests on biallelic pathogenic TULP3 variants with compatible hepatic, renal or cardiac fibrocystic disease.

**Differential diagnosis**, quantified in finding F6:

| Condition to exclude | Distinguishing feature |
|---|---|
| ARPKD (PKHD1) | Earlier, often perinatal presentation; same hepatorenal pattern, no cardiomyopathy |
| Caroli syndrome, isolated congenital hepatic fibrosis | Liver-dominant, usually PKHD1: "CHF was represented solely by PKHD1 variants" in a 55-patient isolated ductal plate malformation cohort ([PMID: 42365546](https://pubmed.ncbi.nlm.nih.gov/42365546/)) |
| ADPKD and ADPLD (PKD1, PKD2, GANAB, PRKCSH, SEC63, ALG8, DNAJB11) | Dominant inheritance, adult cyst burden dominates, liver fibrosis rare |
| Nephronophthisis-related ciliopathies (NPHP3, TMEM67, CC2D2A) | Nephronophthisis, retinal and CNS involvement |
| Core IFT-A skeletal ciliopathies (IFT140, IFT172, WDR19, WDR35, IFT122) | Skeletal dysplasia, retinal dystrophy, polydactyly |
| Sarcomeric hypertrophic cardiomyopathy (MYBPC3, MYH7) | Isolated cardiac disease, dominant inheritance, no hepatorenal involvement |
| Cryptogenic cirrhosis, non-cirrhotic portal hypertension | No renal cystic disease, no recessive family history |

**Screening.** No newborn or population screening programme covers this disease and none is justified at 1 in 6.7 million births. Cascade testing of siblings of an affected individual is appropriate, as is NCIT:C62694 (Mutation Carrier Screening) for reproductive partners of known carriers in consanguineous families.

### 11. Outcome and prognosis

<i class="fa-solid fa-triangle-exclamation"></i> No survival curve, life-expectancy figure or mortality rate has been published. The cohort of 15 is too small and too recently described. Deaths in the cohort relate to liver and kidney failure. Prognosis must be inferred from complications rather than measured.

Morbidity is cumulative: portal hypertension with variceal bleeding, hypersplenism, hepatic encephalopathy (13%), chronic kidney disease progressing to kidney failure with dialysis or transplantation, and hypertrophic cardiomyopathy (20%). Hepatocellular carcinoma occurred in 1 of 15 at young-adult age, a serious risk in a non-viral, non-alcoholic fibrotic liver. No ICF-coded disability data or validated QoL instrument has been applied.

Complications: variceal haemorrhage, ascites, spontaneous bacterial peritonitis, encephalopathy, hepatocellular carcinoma, kidney failure, dialysis- and transplant-related complications, arrhythmia and heart failure. No spontaneous recovery occurs. Fibrosis in this disease has not been observed to regress. Transplantation of the failed organ is the only route to restored function and does not correct the genetic defect in the remaining organs.

Prognostic factors have not been formally studied. On biological grounds residual TULP3 function should set severity, since the mouse allelic series shows graded dose-response of viability, brain overgrowth, weight gain and cystic kidney disease ([PMID: 41000950](https://pubmed.ncbi.nlm.nih.gov/41000950/)). Clinically the standard determinants apply: fibrosis stage at diagnosis, presence of varices, glomerular filtration trajectory, and whether cardiomyopathy is present before transplantation. No prognostic biomarker is identified.

### 12. Treatment

No disease-modifying therapy exists and no trial is registered, as in finding F9.

**Pharmacotherapy**, symptomatic and borrowed from congenital hepatic fibrosis and ARPKD practice: NCIT:C1818 (Ursodiol), CHEBI:9907 (ursodeoxycholic acid) for cholestasis; NCIT:C29576 (Beta-Adrenergic Antagonist), CHEBI:3441 (carvedilol) or CHEBI:8499 (propranolol) for portal pressure. Reported use: "Treatment with ursodeoxycholic acid and carvedilol was started, and the patient remains clinically stable" ([PMID: 43180787](https://pubmed.ncbi.nlm.nih.gov/43180787/)). Diuretics for ascites, lactulose and rifaximin for encephalopathy, antihypertensives for kidney-related hypertension. CHEBI:32246 (tolvaptan), CHEBI:9168 (sirolimus) and CHEBI:7726 (octreotide) are used or trialled in polycystic kidney and liver disease, not in TULP3 disease, and extrapolation is untested.

**Pharmacogenomics.** No TULP3-specific interaction is known. Dosing in hepatic and renal impairment dominates.

**Advanced therapeutics.** NCIT:C15238 (Gene Therapy): no programme exists. The mechanism makes gene replacement or dose restoration the coherent target, because the defect is loss of a cargo adaptor without a toxic gain of function, and because mouse dose-response data suggest partial restoration may suffice. NCIT:C1291 (Antisense Oligonucleotides) is a plausible route for splice alleles, untested. No cell therapy, targeted small molecule or immunotherapy is in development.

**Surgical and interventional.** NCIT:C126288 (Transjugular Intrahepatic Portosystemic Shunt) for refractory portal hypertension; endoscopic variceal band ligation; NCIT:C15328 (Splenectomy) or splenic artery embolisation for severe hypersplenism; NCIT:C15248 (Hemodialysis) for kidney failure; NCIT:C15271 (Liver Transplantation) and NCIT:C15265 (Kidney Transplantation), with combined liver-kidney transplantation the logical option when both organs fail. No TULP3-specific transplant series has been published.

**Supportive care.** NCIT:C15747 (Supportive Care): nutrition, fat-soluble vitamin supplementation in cholestasis, management of anaemia and thrombocytopenia, infection prophylaxis around procedures. No rehabilitation-specific need arises, since there is no neuromuscular or cognitive component.

**Treatment outcomes.** No response rates or adverse-event data exist for this disease. The profiles of beta blockers, ursodeoxycholic acid, TIPSS and transplantation are those established in general hepatology.

**Algorithm.** Confirm the genetic diagnosis, then run three surveillance streams in parallel. Hepatic: liver function tests, ultrasound, variceal screening endoscopy, hepatocellular carcinoma surveillance imaging. Renal: creatinine and eGFR, ultrasound, blood pressure. Cardiac: echocardiography at diagnosis and periodically, with a low threshold before any transplant because unrecognised cardiomyopathy changes perioperative risk. Treat complications as they arise and transplant the organ that fails. Genotype-guided treatment does not exist. Genotype is used for diagnosis, counselling and cascade testing.

### 13. Prevention

Primary prevention of the disease is not possible, since it is determined at conception. Reproductive prevention is the only route: NCIT:C15240 (Genetic Counseling) for carrier couples with a 25% recurrence risk per pregnancy, with prenatal or preimplantation genetic testing where available and acceptable. No NCIT term was found for preimplantation genetic testing.

Secondary prevention is cascade genetic testing of siblings of a proband, then early surveillance in those found biallelic but asymptomatic. No population screening programme exists and none would be justified at this prevalence. NCIT:C62694 (Mutation Carrier Screening) applies to consanguineous families with a known variant.

Tertiary prevention carries most of the clinical value: variceal screening with beta blockers or band ligation for primary prophylaxis, hepatocellular carcinoma surveillance imaging justified by HP:0001402 at 1/15 with young-adult onset, blood pressure control to slow kidney decline, avoidance of nephrotoxins and hepatotoxins, echocardiographic follow-up, and hepatitis A and B vaccination in chronic liver disease, which is standard hepatology practice rather than disease-specific evidence. No vaccine prevents the disease itself. Alcohol avoidance and weight management are reasonable to reduce additive liver injury, untested in this disease.

### 14. Other species and natural disease

| Species | Gene | NCBI GeneID |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | TULP3 | 7289 |
| NCBITaxon:10090 (Mus musculus) | Tulp3 | 22158 |
| NCBITaxon:10116 (Rattus norvegicus) | Tulp3 | 688749 |
| NCBITaxon:7955 (Danio rerio) | tulp3 | 566221 |
| Xenopus tropicalis | tulp3 | 100144732 |
| Canis lupus familiaris | TULP3 | 611832 |
| Bos taurus | TULP3 | 516380 |
| Macaca mulatta | TULP3 | 709100 |

No naturally occurring TULP3 disease is recorded in OMIA for any species, and no breed-associated TULP3 condition was identified, so no VBO term applies. Ductal plate malformation does occur naturally in dogs, including as a cause of hepatic abscess ([PMID: 41998686](https://pubmed.ncbi.nlm.nih.gov/41998686/)) and within the spectrum of canine and feline congenital intrahepatic disease ([PMID: 40368649](https://pubmed.ncbi.nlm.nih.gov/40368649/)) **[veterinary clinical]**. These cases are not attributed to TULP3 and are not a natural animal model of this disease.

The tubby fold and the IFT-A adaptor function are conserved across vertebrates, and the zebrafish knockout reproduces the hepatic and renal halves of the human phenotype, which shows mechanistic conservation of the fibrotic outcome. Mouse and zebrafish both show developmental phenotypes absent in humans (embryonic lethality, body curvature, laterality defects), so conservation of gene function is stronger than conservation of disease presentation. Zoonotic potential is not applicable: this is a germline Mendelian disease with no transmissible component.

### 15. Model organisms

Model systems and phenotype recapitulation are in finding F8. In vitro systems: IMCD3 mouse inner medullary collecting duct cells expressing patient variants, used to show loss of ciliary ARL13B, INPP5E and GPR161 ([PMID: 36276950](https://pubmed.ncbi.nlm.nih.gov/36276950/)); patient-derived primary cell lines, used to confirm disrupted ciliary cargo composition and increased DNA damage ([PMID: 35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/)); proximity-biotinylation proteomics in ciliated cell lines to map TULP3-dependent cargo ([PMID: 39565681](https://pubmed.ncbi.nlm.nih.gov/39565681/)).

Databases: ZFIN for zebrafish, MGI, IMPC and IMSR for mouse, RGD for rat.

<i class="fa-solid fa-triangle-exclamation"></i> The gap that matters is cardiac: no model reproduces the hypertrophic cardiomyopathy, so step 6c of the causal chain rests on human histopathology and transcriptomics alone. Mouse models are dominated by developmental lethality and early kidney disease, which mismatches a human disease that mostly declares in young adulthood. No organoid or iPSC model of this disease has been published.

Applications: the adult zebrafish knockout suits studies of hepatic fibrogenesis and candidate antifibrotic intervention; the mouse allelic series suits dose-response questions and tests of whether partial TULP3 restoration rescues established disease; IMCD3 and patient-derived cells suit classification of new variants by ciliary cargo assay, the most immediately useful application given 74 TULP3 VUS in ClinVar.

---

## Evidence base

| PMID | Contribution | Evidence type | Relation to findings |
|---|---|---|---|
| [35397207](https://pubmed.ncbi.nlm.nih.gov/35397207/) | Index description, 15 individuals from 8 families, zebrafish model, SIRT1 interaction, patient transcriptomics | human clinical, model organism, in vitro | Supports F1, F3, F4, F7, F10. Sole source of every human phenotype frequency |
| [36276950](https://pubmed.ncbi.nlm.nih.gov/36276950/) | p.Arg382Trp homozygous sisters, IMCD3 cargo assays, tubby domain lipid binding | human clinical, in vitro | Supports F1, F3, F6, F7 |
| [30799239](https://pubmed.ncbi.nlm.nih.gov/30799239/) | Nephron-specific Tulp3 knockout, cyst severity, MAPK/ERK, mTOR, cAMP | model organism | Supports F3, F8 |
| [30799240](https://pubmed.ncbi.nlm.nih.gov/30799240/) | Hypomorphic tubby-domain missense allele, ARL13B trafficking failure without loss of ciliogenesis | model organism | Supports F3, F8 |
| [39565681](https://pubmed.ncbi.nlm.nih.gov/39565681/) | Proximity-biotinylation mapping of the cargo-recognition surface on the tubby barrel | in vitro | Supports F3, F7 |
| [41000950](https://pubmed.ncbi.nlm.nih.gov/41000950/) | Quantitative Tulp3 allelic series, dose-response on viability, brain overgrowth, cystic kidney disease | model organism | Supports the dosage-threshold reading of F5, and F8 |
| [40940409](https://pubmed.ncbi.nlm.nih.gov/40940409/) | Adult zebrafish liver fibrosis and kidney cysts, embryonic ciliopathy phenotypes, Wnt and Jak/Stat | model organism | Supports F8 and the profibrotic programme in F3 |
| [40579123](https://pubmed.ncbi.nlm.nih.gov/40579123/) | Two children, neonatal cholestasis to liver transplant, disease name and age ordering, p.Met404Arg and p.Gly431Arg function | human clinical, in vitro | Supports F1, F3, F4, and extends the spectrum downward in age |
| [40066670](https://pubmed.ncbi.nlm.nih.gov/40066670/) | Independent case report of TULP3 ciliopathy as hepatorenocardiac fibrosis | human clinical | Supports F1 |
| [42855640](https://pubmed.ncbi.nlm.nih.gov/42855640/) | Hepatic ciliopathy review placing TULP3 in the trafficking and IFT-A group | human clinical review | Supports F6 and the liver mechanism in step 6a |
| [42755537](https://pubmed.ncbi.nlm.nih.gov/42755537/) | Congenital hepatic fibrosis management and burden, absence of targeted therapy | human clinical review | Supports F9, F10 |
| [43180787](https://pubmed.ncbi.nlm.nih.gov/43180787/) | Fibropolycystic liver in an adult: MRCP, biopsy, ursodeoxycholic acid and carvedilol | human clinical case | Supports the diagnostic and treatment content of sections 10 and 12 |
| [42365546](https://pubmed.ncbi.nlm.nih.gov/42365546/) | Genetics of isolated ductal plate malformation, 55 patients, CHF solely PKHD1 | human clinical | Supports the differential diagnosis in section 10 |
| [41998686](https://pubmed.ncbi.nlm.nih.gov/41998686/), [40368649](https://pubmed.ncbi.nlm.nih.gov/40368649/) | Naturally occurring ductal plate malformation in dogs and cats, not TULP3-attributed | veterinary clinical | Bounds section 14: no natural animal disease is attributed to TULP3 |

Papers that constrain rather than support: [PMID: 41000950](https://pubmed.ncbi.nlm.nih.gov/41000950/) reports limited evidence for genetic interaction between Tulp3 and Zfp423, which removes one candidate modifier axis. [PMID: 30799239](https://pubmed.ncbi.nlm.nih.gov/30799239/) shows cysts form with structurally intact cilia, which rules out loss of ciliogenesis as the proximate lesion and forces the mechanism through cargo mislocalisation.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Every clinical percentage rests on one cohort of 15.** The 95% Wilson interval for each frequency is wider than 25 percentage points: hypertrophic cardiomyopathy 3/15 = 20% has a 95% CI of 7.0% to 45.2%. The phenotype profile is provisional.

<i class="fa-solid fa-triangle-exclamation"></i> **Prognosis, survival and quality of life have never been measured.** No survival curve, life expectancy, mortality rate, ICF disability coding or validated QoL instrument exists for this disease. Sections 11 to 13 are carried almost entirely by extrapolation from congenital hepatic fibrosis and ARPKD.

<i class="fa-solid fa-triangle-exclamation"></i> **The prevalence figure is a Hardy-Weinberg estimate, not an observation.** The absent ICD-10, ICD-11 and MeSH codes mean the disease cannot be counted in administrative health data. The estimate assumes complete penetrance and no missed alleles, and the gnomAD homozygote for c.492+1G>A argues penetrance is not complete for the milder alleles.

<i class="fa-solid fa-triangle-exclamation"></i> **The cardiac branch is the weakest link in the mechanism.** Step 6c has human histopathology and a transcriptomic association, with no model organism, no cell-autonomous demonstration and no cardiac-specific conditional animal.

<i class="fa-solid fa-triangle-exclamation"></i> **The dosage-threshold model is supported by elimination, not by direct measurement.** The GTEx test used bulk tissue, where cholangiocytes and tubular epithelium are a minority of cells, so the low-expression result constrains the interpretation without proving it. Attempts to obtain cell-type-resolved TULP3 expression from the Human Protein Atlas failed: the gene JSON carries 10 nTPM keys, none cell-type resolved, and `search_download.php` returned null for all cell-type columns.

<i class="fa-solid fa-triangle-exclamation"></i> **Tubby domain boundaries are unquantified.** Repeated InterPro API failures (KeyError, HTTP 408, then a 60-second timeout on the Pfam PF01167 to UniProt O75386 match endpoint) left the domain coordinates unresolved, so the variant map shows the IFT-A association region without a tubby domain box.

<i class="fa-solid fa-triangle-exclamation"></i> **Missense tolerance outside the C-terminus is untested.** All four missense alleles cluster in the final 61 residues, which marks where single residue changes achieve loss of function without establishing that the N-terminal half is dispensable.

<i class="fa-solid fa-triangle-exclamation"></i> **The differential diagnosis comparison is confounded by study effort.** TULP3 has one disease entry from one cohort; IFT140 and CEP290 have 8 to 10 entries accumulated over two decades, so the narrow HPO profile is partly an artefact of recency.

<i class="fa-solid fa-circle-question"></i> **No environmental, lifestyle or gene-environment data exist at all.** Section 5 has zero disease-specific literature.

---

## Proposed follow-up

<i class="fa-solid fa-arrow-right"></i> **Measure TULP3 expression at cell-type resolution in liver, kidney and heart.** Human Cell Atlas or CELLxGENE single-cell data for cholangiocytes against hepatocytes, and for collecting duct epithelium against the rest of the nephron, would test the dosage-threshold model properly. The prediction is that the vulnerable cell types carry TULP3 at the low end of the ciliated-cell distribution. This is the single most informative next analysis, and it needs no new patients.

<i class="fa-solid fa-dna"></i> **Haplotype analysis of c.492+1G>A.** A shared haplotype across South Asian carriers would establish a founder effect and would redirect carrier screening toward a single-allele assay in that population.

<i class="fa-solid fa-flask"></i> **Build a cardiac-specific conditional Tulp3 mouse.** Nothing currently tests whether the hypertrophic cardiomyopathy is cell-autonomous in cardiomyocytes, secondary to cardiac fibroblast activation, or secondary to the hepatorenal disease. A myocyte-restricted and a fibroblast-restricted knockout, read out by echocardiography at 6 and 12 months, would separate these.

<i class="fa-solid fa-flask"></i> **Test whether partial TULP3 restoration rescues established disease.** The quantitative allelic series shows severity tracks dose, so an inducible restoration experiment in an adult animal with established cysts and fibrosis would say whether the fibrosis is reversible and what fraction of normal dose is sufficient. This determines whether gene therapy is worth pursuing.

<i class="fa-solid fa-vial"></i> **Turn the IMCD3 cargo assay into a VUS classification pipeline.** 74 TULP3 variants of uncertain significance sit in ClinVar. Ciliary ARL13B, INPP5E and GPR161 localisation gives a quantitative functional readout that would reclassify many of them, and it should be applied systematically to the N-terminal half, where no missense allele has yet been reported.

<i class="fa-solid fa-magnifying-glass"></i> **Query biobank cohorts for subclinical phenotypes in heterozygotes.** A carrier frequency near 1 in 1,300 means UK Biobank and All of Us hold thousands of TULP3 carriers. Testing their liver enzymes, eGFR and echocardiographic parameters against non-carriers would say whether the gene is strictly recessive or has a measurable heterozygous effect, which a LOEUF of 0.98 does not rule out at the population level.

<i class="fa-solid fa-book-open"></i> **Request ICD-11 and MeSH assignment.** Without codes the disease cannot be counted, and the prevalence figure will remain a genetic estimate. This is administrative work, and it blocks every epidemiological question in section 9.

<i class="fa-solid fa-database"></i> **Establish an international registry with a minimum dataset.** Fifteen individuals cannot support a survival curve. A registry capturing age at diagnosis, fibrosis stage, eGFR trajectory, echocardiographic parameters, transplant events and death would fill sections 11 to 13, which are the emptiest parts of this knowledge base.


## Artifacts

- [OpenScientist final report](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist gtex panel](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_gtex_panel.csv)
- [OpenScientist plot 1](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hepatorenocardiac_Degenerative_Fibrosis-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 106 |
| Resolved | 102 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 101 |
| Terms named correctly | 101 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619902` (3 mentions)
- `MEDGEN:1808950` (1 mention)
- `UMLS:C5676996` (1 mention)

102 of 106 terms resolved to a current term; the rest could not be looked up either way.