---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T08:23:43.234868'
end_time: '2026-12-05T09:03:19.998164'
duration_seconds: 2376.76
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 6
  mondo_id: MONDO:0007159
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:108200
  synonyms: DA6; arthrogryposis, distal, type 6; arthrogryposis-like hand anomaly
    and sensorineural deafness; familial hand abnormality and sensori-neural deafness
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
provider_job_id: 973ada83-d2ca-4ddb-9017-66f67ed14a5d
provider_job_url: https://www.openscientist.io/job/973ada83-d2ca-4ddb-9017-66f67ed14a5d
run_metadata:
  job_id: 973ada83-d2ca-4ddb-9017-66f67ed14a5d
citation_count: 34
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 27
  quotes_valid: 27
  relevance_assessed: 35
  on_topic: 16
  off_topic: 3
  off_topic_references:
  - PMID:31347265
  - PMID:25974120
  - PMID:31479584
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 31
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 5
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: NCIT:C51807
    reported_labels:
    - 'Performed bilaterally alongside casting in a documented AMC infant (PMID: 25974120)'
    ontology_label: Central Reviewer
  - term_id: NCIT:C15329
    reported_labels:
    - '6/13 flexed-knee patients became community walkers despite release, against
      8/9 extended-knee patients (PMID: 9260647)'
    ontology_label: Surgical Procedure
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  service_unreachable: 18
  obsolescence_unchecked: 24
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 6
- **MONDO ID:** MONDO:0007159 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:108200
- **Synonyms:** DA6; arthrogryposis, distal, type 6; arthrogryposis-like hand anomaly and sensorineural deafness; familial hand abnormality and sensori-neural deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 6** covering all of the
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

# Distal arthrogryposis type 6 (MONDO:0007159, OMIM:108200): a disease knowledge base entry for a gene-orphan Mendelian syndrome

## Summary

**Distal arthrogryposis type 6 has no causal gene.** The template field "Causal gene(s): not recorded" is accurate, and it is the single most important fact about this entity. Five independent curated resources agree, queried 2026-12-05: the HPO/JAX disease annotation endpoint for OMIM:108200 returns `"genes": []`, the Monarch Initiative record for MONDO:0007159 returns `has_gene: null`, ClinVar holds no variant records for this condition, MedGen UID 350677 has no gene link, and the NCBI Genetic Testing Registry lists **0 registered clinical tests** for OMIM:108200. For comparison, GTR lists 24 tests for DA1A, 24 for DA2A (Freeman-Sheldon), 11 for DA5, 33 for DA2B (Sheldon-Hall), 27 for Schwartz-Jampel syndrome and 72 for FBN2-related congenital contractural arachnodactyly. DA6 is one of only 3 of 17 named distal arthrogryposis subtypes still molecularly unsolved, alongside DA4 (OMIM:609128) and DA10 (OMIM:187370). The other 14 (82.4%) have an established gene.

The entire disease rests on one pedigree. Orphanet ORPHA:1144 records `PrevalenceType: Cases/families`, `ValMoy = 1.0`, geographic scope worldwide, with a single source: Stewart JM and Bergstrom L, *Familial hand abnormality and sensori-neural deafness: a new syndrome*, J Pediatr 1971;78:102-10 ([PMID: 5539065](https://pubmed.ncbi.nlm.nih.gov/5539065/)). That report predates molecular genetics by a decade, and no second family has been published in the 55 years since. Everything downstream follows: no HPO frequency or onset modifiers from the primary literature, no `medicalActions`, no natural history study, no ClinVar submission, no clinical trial, no animal model. Orphanet assigns the point prevalence class `<1/1,000,000`, which is a classification floor rather than a measured rate. Both ICD mappings (ICD-10 Q68.8, ICD-11 LD26.4Y) are "ORPHAcode narrower than target" relations to unspecific codes, so DA6 has no code of its own and cannot be counted in administrative health data.

Because the gene is unknown, the mechanistic content of this entry is inference from the wider distal arthrogryposis framework, which is itself well established. All arthrogryposis converges on **fetal akinesia**, a sustained reduction of fetal movement that produces the fetal akinesia deformation sequence. Two upstream branches feed into it: a myogenic branch running through fast-twitch sarcomere genes (MYH3, MYH8, TNNI2, TNNT3, TPM2, MYBPC1) and a neurogenic branch running through mechanosensory and neuronal genes (PIEZO2, ECEL1). The neurogenic branch is demonstrated, not assumed: Ma et al. 2023 in *Science* showed that a gain-of-function PIEZO2 mutation expressed only in proprioceptive sensory neurons is sufficient to produce DA5-like contractures in mice ([PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/)). Three computational analyses run here constrain the candidate space for the unknown DA6 gene. A Fisher test across 4,983 OMIM disease genes **refutes** the idea that contractures and sensorineural deafness share a general molecular program (61 genes carry both, OR 1.26, p = 0.118). A gene-level phenotype match ranks **TRPV4** 18th of 4,983 after adjusting for annotation burden. A Resnik semantic-similarity ranking of all 12,866 HPO-annotated diseases places Schwartz-Jampel syndrome (HSPG2), Marden-Walker syndrome (PIEZO2) and congenital contractural arachnodactyly (FBN2) as the three closest phenotypic neighbours. These are computational predictions with no variant-level support in any DA6 patient.

---

## Key findings

### <i class="fa-circle-xmark"></i> Finding 1: DA6 is a gene-orphan entity, confirmed across five independent resources

The absence of a causal gene for DA6 is a positive, verified result rather than a gap in searching. Each of five resources was queried independently on 2026-12-05 and each returns an explicit negative. The HPO/JAX disease annotation API for OMIM:108200 returns `"genes": []` and `"medicalActions": []` in the same payload. The Monarch Initiative v3 entity record for MONDO:0007159 returns `has_gene: null`. A ClinVar esearch returns zero submitted variant records. An elink traversal from MedGen UID 350677 to the Gene database returns no links. The NCBI Genetic Testing Registry returns 0 registered tests.

| Resource | Query | Result |
|---|---|---|
| HPO / JAX annotation API | OMIM:108200 | `"genes": []`, `"medicalActions": []` |
| Monarch Initiative v3 | MONDO:0007159 | `has_gene: null` |
| ClinVar (esearch) | condition OMIM:108200 | 0 records |
| MedGen → Gene (elink) | UID 350677 | no links |
| NCBI GTR (esearch) | `108200[MIM]` | 0 registered tests |

The gap is specific to DA6 and its two unsolved siblings. Stevenson et al. 2006 describe the discovery wave that the subtype missed: the Bamshad revision "has facilitated the identification of five genes (i.e., TNNI2, TNNT3, MYH3, MYH8, and TPM2) that encode components of the contractile apparatus of fast-twitch myofibers and cause DA syndromes" ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)). DA6 escaped that wave for a structural reason: the sole kindred was reported in 1971, no further family has been ascertained, and no cohort has ever existed for linkage, exome or trio analysis.

{{figure:plot_1.png|caption=Causal genes across the distal arthrogryposis nosology. 14 of 17 named subtypes (82.4%) have an established gene, clustering on fast-twitch sarcomere components (MYH3, MYH8, TNNI2, TNNT3, TPM2, MYBPC1) and on mechanosensory or neuronal genes (PIEZO2, ECEL1), plus FBN2 for DA9. DA4 (609128), DA6 (108200) and DA10 (187370) have none.}}

### <i class="fa-circle-check"></i> Finding 2: the entire disease is one family, reported once in 1971

Orphanet's epidemiology record for ORPHA:1144 (API release 2026-06-23) carries two validated entries. The first is `PrevalenceType: Cases/families`, `PrevalenceQualification: Family(ies)`, `ValMoy = 1.0`, geographic scope worldwide, with the source field containing a single value, `5539065[PMID]`. The second is `PrevalenceType: Point prevalence`, `PrevalenceClass: <1/1,000,000`. The Orphanet definition states the position without hedging: "A rare syndrome characterized by an arthrogryposis-like hand anomaly and sensorineural deafness. It has been described in only one family. Male-to-male transmission was observed."

One family is the explanation for almost every other negative in this report. It explains why no penetrance, expressivity, sex ratio or de novo rate has ever been measured, why no natural history exists, why no treatment has been studied, and why no gene has been found. It also sets the correct reading of the Orphanet frequency classes in the phenotype table below: "Very frequent (99-80%)" and "Frequent (79-30%)" are curator judgements applied to the affected members of one pedigree, and they carry no population meaning.

Cross-references were verified exact for MONDO:0007159, OMIM:108200, MeSH C535386, UMLS C1862471, MedGen UID 350677, GARD 784, DOID:0111609 and SNOMED CT 720515009. ICD-10 Q68.8 and ICD-11 LD26.4Y are both recorded by Orphanet as "ORPHAcode narrower than target", so DA6 is subsumed within unspecific congenital-deformity codes and cannot be retrieved from claims or hospital data as a distinct entity.

### <i class="fa-circle-xmark"></i> Finding 3 (refuted hypothesis): contractures and sensorineural deafness do not share a molecular program

The most obvious hypothesis for a contracture-plus-deafness syndrome is that the two features arise from a shared developmental program, which would make the DA6 gene findable by searching that program. This was tested directly and rejected.

The current HPO release was used (`genes_to_phenotype.txt`, restricted to OMIM-linked annotations, 4,983 genes), with true ontology descendant sets computed from the `is_a` ancestor closure of `hp.json`: 18 terms fall under HP:0000407 (sensorineural hearing impairment), and 45 terms under the contracture set (HP:0001371, HP:0002803, plus HP:0002804 and HP:0005612). Across the 4,983 genes, 559 carry a sensorineural hearing phenotype and 453 carry a contracture or arthrogryposis phenotype. **61 genes carry both, 1.2% of all disease genes.** Expected under independence is 51. Observed/expected = 1.20, Fisher exact OR = 1.26, **p = 0.118**.

Applying the result-interpretation checklist: p > 0.05, and the effect size is small (OR 1.26 sits well below any threshold at which a shared program would be a useful search strategy). The honest reading is that chance cannot be ruled out as the explanation for the slight excess, and that no general contracture-deafness gene class exists to search.

The negative result is directional and useful. It means the DA6 gene has a specific dual function in both limb development and the inner ear, and it is not a member of a broad class. It also explains why the solved fast-twitch sarcomere DA genes never produced a deafness syndrome: those proteins have no cochlear expression program that would predict it. Restricting the contracture side to distal-limb terms (HP:0100490 camptodactyly, HP:0009465 ulnar deviation of the hand, HP:0001762 talipes equinovarus, HP:0002987 elbow flexion contracture) leaves 90 genes with both features, of which **42 also carry an autosomal dominant inheritance annotation (HP:0000006)**. That 42-gene set is the defensible candidate space, and it is small enough to reanalyse existing negative exomes against.

{{figure:plot_2.png|caption=Candidate gene coverage of the seven DA6 phenotype terms. Each row is a candidate gene and each column a DA6 HPO term, shaded where the gene is annotated to that term or one of its descendants. DA1A (TNNI2/TPM2/MYBPC1) already carries a "Very rare, 4-1%" sensorineural hearing impairment annotation, which places a DA6-like phenotype inside the tail of the DA1 spectrum.}}

### <i class="fa-arrow-trend-up"></i> Finding 4: TRPV4 ranks 18th of 4,983 disease genes against the DA6 phenotype profile

All 4,983 OMIM-linked HPO disease genes were scored against the seven DA6 terms. Annotation breadth confounds raw scores, because a gene annotated to 300 terms hits any query set by chance more often than a gene annotated to 5 (Spearman rho between number of annotated terms and raw score = 0.434, p = 3.9e-228, a moderate correlation by the |r| = 0.3-0.5 band and overwhelmingly significant at this sample size). Each gene was therefore adjusted against the mean score of genes in its annotation-breadth ventile before ranking.

{{figure:plot_3.png|caption=Annotation burden confounds raw phenotype-match scores (Spearman rho = 0.434, p = 3.9e-228), so raw scores were adjusted against the mean of each annotation-breadth ventile before ranking all 4,983 OMIM disease genes against the seven DA6 terms.}}

**TRPV4 ranks 18th of 4,983, in the top 0.36%**, with a raw score of 3/7 from OMIM annotations and 5/7 when Orphanet annotations are included (which add joint stiffness HP:0001387 and camptodactyly HP:0100490). TRPV4 is annotated to 10 OMIM diseases spanning congenital spinal muscular atrophy with arthrogryposis (OMIM:600175, HP:0002804 at 15/20), scapuloperoneal SMA (OMIM:181405), CMT2C with sensorineural hearing impairment (OMIM:606071) and skeletal dysplasia with short stature (OMIM:184095, HP:0004322 at 7/7).

The patient-level evidence matches. Echaniz-Laguna et al. screened 169 patients and reported, in the 17 with TRPV4 mutations, "foot deformities (100% of cases), kyphoscoliosis (100%), elevated serum creatine kinase levels (100%), vocal cord paralysis (94%), scapular winging (53%), respiratory insufficiency (29%), **hearing loss (24%), skeletal dysplasia (18%), and arthrogryposis (12%)**" ([PMID: 24789864](https://pubmed.ncbi.nlm.nih.gov/24789864/)). A second source states the combination directly: "Associated features may include arthrogryposis, skeletal dysplasia, vocal cord paresis, sensorineural hearing loss and respiratory weakness" ([PMID: 27751652](https://pubmed.ncbi.nlm.nih.gov/27751652/)). One gene therefore accounts for arthrogryposis, hearing loss, skeletal dysplasia and denervation wasting within a single dominant allele series, which is exactly the dual-function profile that Finding 3 demands.

Two genes outrank TRPV4 on adjusted excess and both are eliminated on clinical grounds:

| Gene | Adjusted excess | Status | Reason |
|---|---|---|---|
| FLNA | 2.85 | <i class="fa-circle-xmark"></i> Excluded | X-linked; the DA6 pedigree shows male-to-male transmission |
| COL2A1 | 2.85 | <i class="fa-circle-xmark"></i> Excluded | Stickler syndrome requires ocular findings absent from DA6 |
| TRPV4 | rank 18/4,983 | <i class="fa-circle-question"></i> Open | Not excluded by any available evidence; untested in DA6 |

The proposed mechanism if TRPV4 proves correct, marked as a computational prediction: gain of function in a Ca2+-permeable mechanosensitive TRP channel (GO:0005262 calcium channel activity, GO:0050982 detection of mechanical stimulus), producing calcium overload in motor neurons, chondrocytes and cochlear hair cells, which would unify arthrogryposis, short stature, denervation wasting (recorded by Orphanet as cachexia) and sensorineural deafness in one allele.

### <i class="fa-chart-column"></i> Finding 5: the nearest phenotypic neighbours of DA6 are mechanotransduction and matrix diseases, and DA5 outranks DA1A

All 12,866 HPO-annotated diseases in `phenotype.hpoa` were ranked by Resnik best-match-average semantic similarity to the seven DA6 terms, with information content computed from the ancestor closure of `hp.json`.

{{figure:plot_4.png|caption=The Mendelian diseases most similar to the DA6 phenotype profile by Resnik best-match-average semantic similarity across all 12,866 HPO-annotated diseases. Schwartz-Jampel syndrome (HSPG2), Marden-Walker syndrome (PIEZO2) and congenital contractural arachnodactyly (FBN2) lead. DA5 (PIEZO2) is the nearest distal arthrogryposis subtype, ahead of DA1A.}}

| Rank | Disease | Gene | Score | Terms | Feature distinguishing it from DA6 |
|---|---|---|---|---|---|
| 1 | Schwartz-Jampel syndrome (ORPHA:800) | HSPG2 | 3.183 | 111 | Myotonia, blepharophimosis, characteristic facies |
| 2 | Marden-Walker syndrome (ORPHA:2461) | PIEZO2 | 3.116 | 61 | Blepharophimosis, intellectual disability, cerebellar anomaly |
| 3 | Congenital contractural arachnodactyly (ORPHA:115) | FBN2 | 3.104 | 21 | Crumpled ears, marfanoid habitus, no deafness |
| 4 | **Distal arthrogryposis type 5 (OMIM:108145)** | **PIEZO2** | **3.043** | 40 | Ophthalmoplegia, ptosis, restrictive lung disease |
| 5 | Familial hypertrophic cardiomyopathy 27 (OMIM:618052) | - | 3.040 | 80 | Cardiac phenotype absent from DA6 |
| 6 | Congenital contractural arachnodactyly (OMIM:121050) | FBN2 | 3.031 | 49 | As rank 3 |
| 7 | Cockayne syndrome (ORPHA:191) | ERCC6/ERCC8 | 2.945 | 118 | Progressive course, photosensitivity, neurodegeneration |
| 8 | MED13L deficiency (ORPHA:369891) | MED13L | 2.906 | 66 | Intellectual disability |
| 9 | 17q23.1q23.2 microdeletion (ORPHA:261279) | CNV | 2.873 | 46 | Detectable by chromosomal microarray |
| 10 | Hypotonia-speech impairment-cognitive delay (ORPHA:371364) | - | 2.865 | 55 | Cognitive involvement |
| 13 | **Distal arthrogryposis type 1A (OMIM:108120)** | **TNNI2/TPM2/MYBPC1** | **2.813** | - | Deafness annotated only as "Very rare, 4-1%" |

Two results carry clinical weight. **DA5 (PIEZO2) outranks DA1A**, so the nearest named distal arthrogryposis neighbour of DA6 is the mechanotransduction subtype rather than a sarcomere subtype, which argues for testing PIEZO2 in any DA6-like presentation. **FBN2-related congenital contractural arachnodactyly appears at ranks 3 and 6 and has 72 registered GTR tests**, the highest count in the comparison, which makes excluding FBN2 the most clinically available first step for a patient with arachnodactyly plus congenital contractures.

The ranking favours densely annotated diseases, so the 21-term congenital contractural arachnodactyly entry scoring 3.104 is more informative per annotation than the 111-term Schwartz-Jampel entry at 3.183.

### <i class="fa-microscope"></i> Finding 6: the neurogenic branch is demonstrated in mouse, and constitutive knockouts are the wrong model class

Ma et al. 2023 built a conditional gain-of-function PIEZO2 mouse with expression restricted to proprioceptive sensory neurons and reported three results that carry directly into the DA6 causal chain. Sufficiency: "We show that expression of a gain-of-function PIEZO2 mutation in proprioceptive sensory neurons that mainly innervate muscle spindles and tendons is sufficient to induce DA5-like phenotypes in mice." Mechanism and timing: "Overactive PIEZO2 causes anatomical defects through increased activity within the peripheral nervous system during postnatal development." Reversibility: "Furthermore, botulinum toxin (Botox) and a dietary fatty acid that modulates PIEZO2 activity reduce DA5-like deficits" ([PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/)). A sensory channel acting in neurons, with no manipulation of muscle or joint tissue, produces a structural joint deformity. That removes the main objection to a channel gene as a DA6 candidate.

The IMPC knockout data for the candidate genes show why null alleles do not model these diseases:

| Gene | Significant IMPC phenotype calls | Viability | Relevance to DA6 |
|---|---|---|---|
| Fbn2 | 152, including abnormal autopod, digit, gait, clavicle and bone structure | Viable | The only candidate whose null gives a skeletal phenotype |
| Trpv4 | 15, all haematological, pigmentary or glycaemic | Viable | <i class="fa-circle-xmark"></i> No skeletal or contracture phenotype in the null |
| Hspg2 | 10, with exencephaly and abnormal embryo development | Preweaning lethal, complete penetrance | Null uninformative for joint phenotype |
| Piezo2 | 6 | Preweaning lethal, complete penetrance | Null uninformative for joint phenotype |
| Myh3 | no IMPC calls | - | - |
| Tnnt3 | no IMPC calls | - | - |

Alliance of Genome Resources model counts are Trpv4 17, Hspg2 14, Fbn2 27, Piezo2 23, so models of these genes exist in quantity. None of them is a DA6 model. The human dominant DA diseases are gain-of-function or dominant-negative, so a null allele does not reproduce them, and the *Piezo2* and *Hspg2* nulls die before weaning and cannot be phenotyped for adult joint contracture at all. A DA6 model requires a knock-in of the specific human allele, which cannot be built until the gene is found.

{{figure:plot_5.png|caption=Left: mouse knockout phenotype burden and viability for the DA6 candidate genes from IMPC. Right: the same genes positioned by the HPO similarity of their human diseases to DA6. Fbn2 nulls are viable with 152 phenotype calls; Piezo2 and Hspg2 nulls are preweaning lethal at complete penetrance; the Trpv4 null has 15 calls, none skeletal.}}

### <i class="fa-triangle-exclamation"></i> Finding 7: no genetic test, no treatment study and no trial exists for DA6

The missing gene has a measurable clinical cost. A laboratory can register a test only against a disease with a known locus, so GTR lists 0 tests for OMIM:108200 while every comparator subtype has between 11 and 72.

{{figure:plot_6.png|caption=Registered genetic tests for DA6 compared with other distal arthrogryposis subtypes and its nearest phenotypic differentials, queried from the NCBI Genetic Testing Registry by OMIM identifier. DA6 is the only entity in the comparison with zero.}}

| Disease | OMIM | Gene(s) | GTR registered tests |
|---|---|---|---|
| **DA6** | **108200** | **none** | **0** |
| DA5 | 108145 | PIEZO2 | 11 |
| DA1A | 108120 | TNNI2, TPM2, MYBPC1 | 24 |
| DA2A Freeman-Sheldon | 193700 | MYH3 | 24 |
| Schwartz-Jampel | 255800 | HSPG2 | 27 |
| DA2B Sheldon-Hall | 601680 | MYH3, TNNI2, TNNT3, TPM2 | 33 |
| DA9 / congenital contractural arachnodactyly | 121050 | FBN2 | 72 |

HPO/JAX returns `medicalActions: []` for OMIM:108200. The ClinicalTrials.gov API v2 returns 4 studies for "distal arthrogryposis" and 7 for "arthrogryposis multiplex congenita", none of them DA6-specific. The most concrete harm falls on families: carrier testing, preimplantation genetic diagnosis and prenatal molecular testing are all unavailable for DA6, because each requires a known familial variant.

---

## Mechanistic model and interpretation

### The causal chain

The chain branches at step 2, because the DA6 gene is unknown and the distal arthrogryposis group has two established upstream routes to the same endpoint. Each step is marked **demonstrated** or **inferred**.

1. An unidentified heterozygous germline variant in an unidentified autosomal gene is transmitted through the Stewart and Bergstrom kindred. **(Inferred from pedigree segregation; the variant has never been identified.)**
2. The variant alters the function of its protein during fetal development. The chain then takes one of two routes.

**Branch A, myogenic route** (taken by 6 of the 14 solved DA genes)

3A. The altered protein is a component of the fast-twitch sarcomere (the class containing MYH3, MYH8, TNNI2, TNNT3, TPM2, MYBPC1), which **leads to** disordered thin-filament calcium sensitivity or thick-filament cross-bridge cycling. **(Demonstrated for the solved subtypes; inferred as a possibility for DA6.)**

4A. Disordered cross-bridge cycling **results in** impaired contractility of fetal fast-twitch myofibers. **(Demonstrated for the solved subtypes.)**

**Branch B, neurogenic route** (taken by PIEZO2 and ECEL1)

3B. The altered protein is a mechanosensitive ion channel or a neuronal protein, which **leads to** excessive mechanotransduction current in proprioceptive sensory neurons innervating muscle spindles and tendons. **(Demonstrated in mouse, [PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/).)**

4B. Excessive sensory firing **results in** abnormal reflex drive to the limb within a defined developmental window: "Overactive PIEZO2 causes anatomical defects through increased activity within the peripheral nervous system during postnatal development." **(Demonstrated in mouse.)**

**Reconvergence**

5. Either route **results in** reduced or abnormal fetal limb movement, that is, fetal akinesia. "Their common pathophysiological mechanism is fetal akinesia, a sustained reduction of fetal movement that may arise from intrinsic disturbances-such as central nervous system malformations, motor neuronopathies, neuropathies, neuromuscular junction defects, congenital myopathies, muscular dystrophies, or metabolic diseases-or from extrinsic factors including uterine constraint, maternal illness, infections, or toxic exposures" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). **(Demonstrated as the shared mechanism of the group.)**

6. Fetal akinesia **leads to** absence of the cyclical joint loading required for normal periarticular tissue development, which **results in** fibrosis and shortening of joint capsule, tendon and periarticular connective tissue. **(Demonstrated for arthrogryposis generally.)**

7. Periarticular fibrosis **results in** fixed congenital contractures with a distal, hand-predominant distribution: camptodactyly, ulnar deviation, joint stiffness (HP:0001387), arthrogryposis-like hand anomaly (HP:0005612). **(Observed in the DA6 kindred.)**

8. The same reduced fetal movement **leads to** the wider fetal akinesia deformation sequence where severity permits: "Reduced fetal motion leads to relatively uniform clinical manifestations, known as the fetal akinesia deformation sequence (FADS), which is characterized by craniofacial anomalies, pulmonary hypoplasia, growth restriction, and contractures" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). In DA6 this is attenuated: growth restriction appears as short stature (HP:0004322, Frequent 79-30%), with no reported pulmonary hypoplasia. **(Inferred for DA6 from the absence of lethal features in the kindred.)**

9. **In parallel**, the same variant acts in the inner ear, which **leads to** cochlear or cochlear-nerve dysfunction and **results in** sensorineural hearing impairment (HP:0000407, Very frequent 99-80%). **(Observed in the kindred; the molecular step is entirely inferred. This is the only step with no mechanistic support of any kind, and it is the step that discriminates DA6 from every solved subtype.)**

10. Fixed contractures plus congenital deafness **result in** the lifelong functional burden: limited hand function, delayed language acquisition without audiological intervention, and adult pain after repeated corrective surgery ([PMID: 31347265](https://pubmed.ncbi.nlm.nih.gov/31347265/)). **(Extrapolated from AMC cohorts; no DA6 outcome data exist.)**

```dot
digraph DA6_mechanism {
  rankdir=LR;
  node [shape=box, fontsize=10];

  "Unknown AD variant\n(DA6 locus)" -> "Fast-twitch sarcomere\nprotein altered\n(branch A)" [style=dashed];
  "Unknown AD variant\n(DA6 locus)" -> "Mechanosensitive channel\nin sensory neuron\n(branch B)" [style=dashed];
  "Unknown AD variant\n(DA6 locus)" -> "Cochlear hair cell\ndysfunction" [style=dashed];

  "Fast-twitch sarcomere\nprotein altered\n(branch A)" -> "Disordered cross-bridge\ncycling";
  "Disordered cross-bridge\ncycling" -> "Impaired fetal\nmyofiber contractility";
  "Impaired fetal\nmyofiber contractility" -> "Fetal akinesia";

  "Mechanosensitive channel\nin sensory neuron\n(branch B)" -> "Excess mechanotransduction\ncurrent";
  "Excess mechanotransduction\ncurrent" -> "Abnormal reflex drive\nin development";
  "Abnormal reflex drive\nin development" -> "Fetal akinesia";

  "Fetal akinesia" -> "Loss of cyclical\njoint loading";
  "Loss of cyclical\njoint loading" -> "Periarticular fibrosis\nand tendon shortening";
  "Periarticular fibrosis\nand tendon shortening" -> "Fixed distal contractures\nHP:0005612, HP:0001387";
  "Fetal akinesia" -> "FADS features:\ngrowth restriction\nHP:0004322";

  "Cochlear hair cell\ndysfunction" -> "Sensorineural hearing loss\nHP:0000407" [style=dashed];

  "Fixed distal contractures\nHP:0005612, HP:0001387" -> "Lifelong functional\nburden";
  "Sensorineural hearing loss\nHP:0000407" -> "Lifelong functional\nburden";
}
```

Dashed arrows mark steps that are inferred because the gene is unknown. Solid arrows are demonstrated either in the solved DA subtypes or in the arthrogryposis group as a whole.

### What the evidence supports, and where it stops

The coherent account of DA6 is a statement about where the disease sits, not about what causes it.

DA6 is one of three unsolved nodes in a nosology that is otherwise 82.4% solved, and its unsolved status has a specific non-biological cause: the disease was described once, in 1971, and never again. The 55-year gap is not a sign that this disease is harder than its neighbours. It is a sign that nobody has had a second family to work with.

Within the group framework, the mechanism is partly determined. Every arthrogryposis converges on fetal akinesia, and fetal akinesia converges on the deformation sequence. What remains undetermined for DA6 is which branch feeds into the akinesia, and that is a binary question with a cheap answer.

Three computational results constrain it. The Fisher test is the most informative of the three because it is negative: 61 of 4,983 genes carry both features, OR 1.26, p = 0.118, so the DA6 gene is not a member of a general contracture-plus-deafness class and must have a specific dual function. Within that constraint, two independent rankings converge on mechanosensation. The gene-level ranking puts TRPV4 at 18 of 4,983, a single gene accounting for arthrogryposis (12%), hearing loss (24%), skeletal dysplasia (18%) and denervation wasting in one dominant allele series ([PMID: 24789864](https://pubmed.ncbi.nlm.nih.gov/24789864/)). The disease-level ranking puts PIEZO2 diseases at ranks 2 and 4, with DA5 ahead of DA1A. TRPV4 and PIEZO2 are both Ca2+-permeable mechanosensitive channels expressed in sensory neurons and in the inner ear, which is the dual-function profile the Fisher result requires. The mouse work removes the remaining objection by showing that a sensory channel acting in neurons alone produces a structural joint deformity.

| Claim | Status | Evidence |
|---|---|---|
| DA6 has no causal gene | <i class="fa-circle-check"></i> Confirmed | 5 resources agree; GTR 0 tests |
| DA6 rests on one family | <i class="fa-circle-check"></i> Confirmed | Orphanet ValMoy 1.0, sole source PMID 5539065 |
| 14 of 17 DA subtypes are solved | <i class="fa-circle-check"></i> Confirmed | OMIM phenotypic series, 82.4% |
| Contractures and deafness share a molecular program | <i class="fa-circle-xmark"></i> Refuted | 61/4,983 genes, OR 1.26, p = 0.118 |
| FLNA is the DA6 gene | <i class="fa-circle-xmark"></i> Excluded | X-linked versus male-to-male transmission |
| COL2A1 is the DA6 gene | <i class="fa-circle-xmark"></i> Excluded | Stickler requires ocular findings DA6 lacks |
| TRPV4 is the DA6 gene | <i class="fa-circle-question"></i> Open, computationally favoured | Rank 18/4,983; no DA6 variant data |
| PIEZO2, HSPG2 or FBN2 is the DA6 gene | <i class="fa-circle-question"></i> Open | Disease-similarity ranks 1-4 |
| DA6 is neurogenic | <i class="fa-circle-question"></i> Open, testable by NCS and EMG | Branch B demonstrated in mouse for DA5 |
| DA6 is myogenic | <i class="fa-circle-question"></i> Open | MYH3 lead is recessive, inheritance mismatch |

---

## Disease characteristics

### Disease information

Distal arthrogryposis type 6 is a rare autosomal dominant malformation syndrome combining a congenital arthrogryposis-like hand anomaly with sensorineural deafness. MedGen's definition: "Distal arthrogryposis type 6 (DA6) is distinguished by the additional feature of sensorineural deafness (summary by Bamshad et al., 2009)." The entity is a numbered member of the series created by the Bamshad, Jorde and Carey classification of 1996: "We propose a strict definition of DA and diagnostic criteria for DA disorders" ([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)).

Orphanet typology: "Malformation syndrome". DisorderGroup: "Disorder". Synonyms: DA6; arthrogryposis, distal, type 6; arthrogryposis-like hand anomaly and sensorineural deafness; arthrogryposis-like hand anomaly-sensorineural hearing loss syndrome; familial hand abnormality and sensori-neural deafness.

Data provenance for this entry is disease-level and aggregated from curated resources (OMIM, Orphanet, HPO, MedGen, Monarch). No EHR, registry or cohort data for DA6 exists. The single source of primary observation is one 1971 case report of one kindred.

### Phenotypes

| HPO term | Label | Type | Frequency | Source | Onset | Progression |
|---|---|---|---|---|---|---|
| HP:0000407 | Sensorineural hearing impairment | Sensory sign | Very frequent (99-80%) | Orphanet | Congenital or early childhood (inferred) | Not recorded |
| HP:0001166 | Arachnodactyly | Physical manifestation | Very frequent (99-80%) | Orphanet | Congenital | Stable (inferred) |
| HP:0001387 | Joint stiffness | Musculoskeletal sign | Very frequent (99-80%) | Orphanet | Congenital | Non-progressive (inferred) |
| HP:0004322 | Short stature | Physical manifestation | Frequent (79-30%) | Orphanet | Childhood (inferred) | Not recorded |
| HP:0004326 | Cachexia | Physical manifestation | Frequent (79-30%) | Orphanet | Not recorded | Not recorded |
| HP:0002804 | Arthrogryposis multiplex congenita | Clinical sign | Not annotated | HPO/JAX | Congenital | Non-progressive |
| HP:0005612 | Arthrogryposis-like hand anomaly | Clinical sign | Not annotated | HPO/JAX | Congenital | Non-progressive |
| HP:0000006 | Autosomal dominant inheritance | Inheritance modifier | n/a | HPO/JAX | n/a | n/a |

No HPO annotation for OMIM:108200 carries an onset modifier, a severity modifier or a PCS (published clinical study) evidence code. Behavioural phenotypes are absent, and intellectual disability is not part of the DA6 description; in the DA1A reference series intellectual disability is documented at 0/15 ([PMID: 8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/)). No laboratory abnormality has been published, so no LOINC-codable finding exists.

The closest quantified distal contracture pattern comes from the DA1A series, with denominators: overlapping fingers 14/15, absent distal interphalangeal creases 11/15, talipes equinovarus 9/15, ulnar deviation of the hand or fingers 8/15, camptodactyly 6/15.

No DA6-specific EQ-5D, SF-36 or PROMIS data exist. The AMC cohort baselines are "the majority of adults with arthrogryposis are ambulatory but less than half are fully independent" ([PMID: 31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/)) and "Pain appears to be more commonly experienced in adults with AMC compared with children with AMC, with individuals having undergone multiple corrective procedures self-reporting pain more often" ([PMID: 31347265](https://pubmed.ncbi.nlm.nih.gov/31347265/)).

### Etiology, environment and genetic detail

DA6 is genetic, Mendelian, autosomal dominant, with the inheritance mode inferred from male-to-male transmission in one kindred. No locus, no linkage interval and no candidate variant has been published. No modifier gene can be identified until the causal locus is known. No protective factor is known.

The only molecular lead in the literature is indirect. Donato et al. 2026 report biallelic MYH3 variants in siblings, one with moderate-to-severe sensorineural hearing loss, and propose "potential involvement in atypical DA phenotypes resembling DA4 (scoliosis) and DA6 (hearing loss)" ([PMID: 42510802](https://pubmed.ncbi.nlm.nih.gov/42510802/)). This is a phenotype resemblance claim rather than a gene-disease association, and the inheritance modes conflict: the MYH3 lead is recessive while the DA6 pedigree is dominant with male-to-male transmission.

<i class="fa-circle-xmark"></i> **Environmental factors do not apply.** No toxin, radiation, pollutant, occupational exposure, lifestyle factor or infectious agent has been associated with DA6, and CTD holds no entry. The general arthrogryposis literature lists "uterine constraint, maternal illness, infections, or toxic exposures" among extrinsic causes of fetal akinesia ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)), which is a reason to exclude acquired causes before invoking a Mendelian diagnosis. No gene-environment interaction and no epigenetic, chromosomal or CNV association has been reported for DA6. DECIPHER holds no DA6 entry; ENCODE, Roadmap Epigenomics and DiseaseMeth hold no DA6 data.

Variant classes in the solved comparator subtypes give the expected shape of a future DA6 allele. Dominant missense gain-of-function and dominant-negative alleles predominate (PIEZO2 p.R2686H in Gordon syndrome, p.W2746* in Marden-Walker, [PMID: 36588752](https://pubmed.ncbi.nlm.nih.gov/36588752/)), while biallelic loss of function produces the distinct recessive DAIPT phenotype ([PMID: 40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/), [PMID: 41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/)). The MYBPC1 literature shows position dependence: pathogenic variants concentrate "within the N-terminal M-motif, highlighting this region as a functional hotspot", with phenotypes "ranging from mild to lethal depending on the location of the mutation within the MyBP-C functional regions" ([PMID: 42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/)).

<i class="fa-circle-xmark"></i> **No molecular profiling data exist for DA6** in GEO, ArrayExpress, PRIDE, MetaboLights or the Human Cell Atlas. No patient tissue, fibroblast line or iPSC line has been banked, and no CRISPR or RNAi screen addresses this disease.

### Anatomical structures affected

The primary sites are the hands and distal upper limbs, and the inner ear. Secondary involvement covers stature (HP:0004322) and soft tissue mass (HP:0004326). No cardiovascular, renal, hepatic, gastrointestinal, endocrine or central nervous system involvement is reported. The hand anomaly and the deafness are both bilateral in the kindred; HPO carries no laterality modifier on any DA6 annotation.

| Level | Terms |
|---|---|
| Organ (UBERON) | UBERON:0002398 manus, UBERON:0002544 digit, UBERON:0001485 hand joint, UBERON:0001690 ear, UBERON:0001844 cochlea, UBERON:0011695 embryonic skeletal joint, UBERON:0001134 skeletal muscle tissue, UBERON:0000044 dorsal root ganglion |
| Cell (CL) | CL:0000190 fast muscle cell, CL:0002248 proprioceptive sensory neuron, CL:0000101 sensory neuron, CL:0000100 motor neuron, CL:0000057 fibroblast, CL:0000138 chondrocyte, CL:0000589 cochlear inner hair cell, CL:0000601 cochlear outer hair cell |
| Subcellular (GO CC) | GO:0030017 sarcomere, GO:0032982 myosin filament, GO:0005865 striated muscle thin filament, GO:0005886 plasma membrane, GO:0098590 plasma membrane region, GO:0005578 proteinaceous extracellular matrix |
| Process (GO BP) | GO:0006936 muscle contraction, GO:0003009 skeletal muscle contraction, GO:0050982 detection of mechanical stimulus, GO:0070588 calcium ion transmembrane transport, GO:0060538 skeletal muscle organ development, GO:0048675 axon extension |
| Pathway | KEGG hsa04260 cardiac muscle contraction, Reactome R-HSA-390522 striated muscle contraction |

No mitochondrial, lysosomal, nuclear or ER compartment defect has been implicated. No metabolic or immune involvement has been described; fibrosis of periarticular connective tissue secondary to immobility is the operative tissue damage mechanism.

### Temporal development

Onset is congenital for both defining features. The contracture is present at birth by definition. The hearing loss was identified in childhood in the kindred, and whether it is present at birth is not recorded. The course is chronic and static from birth, with no staging system for DA6 or for distal arthrogryposis generally, and no spontaneous remission.

<i class="fa-triangle-exclamation"></i> No natural history study of DA6 exists. By analogy with other distal arthrogryposes the contractures are non-progressive in that no new joints become involved, while established contractures recur after correction and worsen functionally with growth. The quantified marker of treatment resistance is the casting burden: distal arthrogryposis clubfoot required "a mean of 6.9 +/- 2.1 casts (95% confidence interval, 5.6 to 8.3 casts), which was significantly greater than the mean of 4.5 +/- 1.2 casts (95% confidence interval, 4.3 to 4.7 casts) needed in a cohort of 219 idiopathic clubfeet" ([PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/)). Long-term splintage "is recommended but does not always prevent recurrence of deformity" ([PMID: 9260647](https://pubmed.ncbi.nlm.nih.gov/9260647/)).

Three critical periods matter. The fetal window of limb movement, during which the contracture forms, closes before birth and is inaccessible to postnatal treatment. Infancy is the rehabilitation window: "Early rehabilitation is essential to minimize joint contractures and maximize autonomy and participation among individuals with AMC" ([PMID: 40205440](https://pubmed.ncbi.nlm.nih.gov/40205440/)). The mouse PIEZO2 work defines a third, mechanistic window in which the defects "arise through increased activity within the peripheral nervous system during postnatal development", which means part of the phenotype in that model is postnatally generated and therefore postnatally treatable. Whether that transfers to DA6 depends on whether DA6 is neurogenic.

### Inheritance and population

Orphanet point prevalence class is `<1/1,000,000`, the lowest category Orphanet assigns, and it should be recorded with the explicit caveat that it reflects one family and not a measured rate. For scale, the parent group is common by comparison: arthrogryposis disorders "are estimated to affect 1 in 3000-5000 live births" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)).

| Parameter | Status |
|---|---|
| Inheritance | Autosomal dominant (HP:0000006), from male-to-male transmission in one kindred |
| Penetrance | <i class="fa-circle-question"></i> Unmeasured; apparently complete within the kindred, no denominator |
| Expressivity | <i class="fa-circle-question"></i> Unmeasured; variable short stature and cachexia frequencies within one family suggest variability |
| Anticipation | Not reported; no repeat expansion mechanism proposed |
| Germline mosaicism | Not assessable without the gene |
| Founder effect | Not applicable, one family |
| Carrier frequency | Not applicable (dominant) and not estimable (no variant) |
| De novo rate | <i class="fa-circle-question"></i> Unknown; all reported cases are familial |
| Sex ratio | Unmeasured; both sexes affected, consistent with autosomal inheritance |
| Ethnic or geographic predilection | <i class="fa-circle-xmark"></i> Not statable from one family |

### Diagnostics

<i class="fa-circle-xmark"></i> **No diagnostic laboratory test, biomarker or genetic test exists for DA6.** Diagnosis uses the Bamshad distal arthrogryposis criteria ([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)) plus documented sensorineural hearing loss plus a compatible autosomal dominant pedigree, with other causes excluded. No society guideline and no ICD code specific to DA6 exists.

Plain radiographs of hands and feet define the skeletal deformity and exclude bony fusions, which would point instead to spondylocarpotarsal synostosis ([PMID: 40600006](https://pubmed.ncbi.nlm.nih.gov/40600006/)). Temporal bone CT or MRI assesses inner ear structure. Whole-body MRI distinguishes some arthrogryposis entities by muscle involvement pattern: in CHRNG-related multiple pterygium syndrome, "A marked muscle bulk reduction is the predominant finding, mostly affecting the spinal erector muscles and gluteus maximus" ([PMID: 30868735](https://pubmed.ncbi.nlm.nih.gov/30868735/)). Audiometry, or auditory brainstem response in infants, establishes the sensorineural pattern. Goniometry quantifies the contractures, with virtual goniometry validated at ICC 0.985 (95% CI 0.980-0.989) ([PMID: 34255680](https://pubmed.ncbi.nlm.nih.gov/34255680/)).

<i class="fa-lightbulb"></i> **Nerve conduction studies and EMG are the single most informative untested investigation in DA6.** They would assign the disease to the myogenic or the neurogenic branch of the causal chain. A neurogenic or sensory-neuropathic pattern points to the PIEZO2 and TRPV4 candidate class; a myopathic pattern points to the sarcomere class. The test is cheap and non-invasive, and it has never been performed in a DA6 patient because no DA6 patient has been examined since 1971. Serum creatine kinase is worth pairing with it, since CK was elevated in 100% of TRPV4-mutated patients ([PMID: 24789864](https://pubmed.ncbi.nlm.nih.gov/24789864/)).

Muscle biopsy is available but non-specific. In CHRNG-related multiple pterygium syndrome, "Postnatal abnormalities at the neuromuscular junction were observed in the muscle biopsy of these patients" ([PMID: 30868735](https://pubmed.ncbi.nlm.nih.gov/30868735/)), which shows biopsy can localise the lesion when it is at the junction. The fetal akinesia autopsy literature shows the variability: of three FADS fetuses, one had "anterior horn cell loss and lateral corticospinal tract degeneration in spinal cord, with marked muscular atrophy", one had Dandy-Walker malformation with "unremarkable spinal cord and skeletal muscle", and in the third "the etiology of akinesia was undetermined" ([PMID: 11810649](https://pubmed.ncbi.nlm.nih.gov/11810649/)).

For genetic testing there is no targeted test to order. The practical path is a distal arthrogryposis or broad arthrogryposis panel, then trio exome sequencing, then genome sequencing with periodic reanalysis. Expected yield in an isolated case is negative or a variant of uncertain significance. The parent-group figures set the expectation: "Variants in more than >400 genes are known to cause AMC", "variants in genes encoding critical components (including ventral horn cell, peripheral nerve, neuromuscular junction, skeletal muscle) of the extended motor unit underlie ~40% of presentations", and "Around 50% remain undiagnosed following comprehensive prenatal, diagnostic or research screening" ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)). That paper's recommendation applies directly: "Comprehensive phenotyping and periodic reanalysis with appropriate genomic tools are valuable strategies when faced with initial inconclusive results."

Exome sequencing has repeatedly resolved arthrogryposis entities, including a DAIPT case via trio exome plus minigene and NMD-inhibitor assays ([PMID: 40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/)) and a lethal congenital contracture syndrome 11 fetus with a normal microarray, in which "Exome sequencing revealed two novel compound heterozygous variants in the GLDN associated with LCCS11" ([PMID: 35806855](https://pubmed.ncbi.nlm.nih.gov/35806855/)). Genome sequencing adds non-coding and structural variant detection, which matters because one DAIPT patient carried "a large homozygous copy number variant (CNV)" ([PMID: 41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/)). A panel addressing a DA6-like presentation should cover MYH3, MYH8, TNNI2, TNNT3, TPM2, MYBPC1, PIEZO2, ECEL1 and FBN2, plus TRPV4 and HSPG2 on the strength of the rankings in Findings 4 and 5.

The broader differential includes multiple pterygium syndrome (CHRNG, MYH3; [PMID: 34440395](https://pubmed.ncbi.nlm.nih.gov/34440395/), [PMID: 30868735](https://pubmed.ncbi.nlm.nih.gov/30868735/)), ARC syndrome (VPS33B/VIPAS39, distinguished by low-GGT cholestasis and renal tubular dysfunction; [PMID: 42667187](https://pubmed.ncbi.nlm.nih.gov/42667187/)), lethal congenital contracture syndrome 11 (GLDN), autosomal recessive titinopathy, which "is the most frequent genetic cause of AMC" ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)), and amyoplasia, which differs by proximal joint involvement.

<i class="fa-circle-xmark"></i> **No newborn, carrier or cascade genetic screening is possible for DA6**, because there is no variant to screen for. Universal newborn hearing screening detects the auditory component of a DA6 infant through the general programme. At-risk relatives in a known family can be screened only by hand examination and audiometry.

### Outcome and prognosis

<i class="fa-circle-check"></i> **DA6 is not a lethal condition.** No death attributable to DA6 has been reported, and the kindred includes adults. The features that make arthrogryposis lethal (pulmonary hypoplasia within FADS) are absent from the DA6 description. Life expectancy is presumed normal, and no disease-specific mortality figure exists or would be meaningful.

| Measure | Value | Source |
|---|---|---|
| Adults with arthrogryposis who are ambulatory | majority | [PMID: 31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/) |
| Adults with arthrogryposis who are fully independent | fewer than half | [PMID: 31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/) |
| Distal arthrogryposis share of a 114-child AMC cohort | 49/114 (43.0%) | [PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) |
| Amyoplasia share of the same cohort | 47/114 (41.2%) | [PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) |
| Proximal joint involvement in DA versus other groups | less in DA | [PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) |
| Ponseti casts, distal arthrogryposis clubfoot | 6.9 +/- 2.1 (95% CI 5.6-8.3) | [PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/) |
| Ponseti casts, idiopathic clubfoot (n = 219) | 4.5 +/- 1.2 (95% CI 4.3-4.7) | [PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/) |

Hansen-Jaumard et al. make the point that bears on DA6 prognosis: "Children with DA had less involvement of the proximal joints than those in the two other groups" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)). A DA6 patient should therefore have a better ambulation profile than a child with amyoplasia, with the functional burden concentrated in hand use and hearing. Complications are contracture recurrence after correction, adult pain tracking with the number of corrective procedures, and language delay if the hearing loss is not managed early. Recovery is partial and treatment-dependent: range of motion improves with stretching, splinting and serial casting, documented in one infant from 11 days to 9 months of age with improved passive range of motion and reduced pain scores ([PMID: 25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/)), while the structural deformity does not resolve. No prognostic biomarker exists, and no prognostic factor has been validated for DA6.

### Treatment

<i class="fa-circle-xmark"></i> **HPO/JAX returns `medicalActions: []` for OMIM:108200, and no treatment has ever been studied in DA6.** Everything below is extrapolated from AMC cohorts and from standard audiological care. No disease-modifying drug exists; analgesia is symptomatic (NCIT:C15632). Gene therapy, cell therapy, RNA-based therapy and targeted therapy are all inapplicable, because the target gene is unknown.

| Intervention | Evidence | Code |
|---|---|---|
| Serial casting (Ponseti) for foot deformity | Initial correction achieved in all DA clubfeet at 6.9 +/- 2.1 casts ([PMID: 18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/)) | NCIT:C92781 |
| Achilles tenotomy | Performed bilaterally alongside casting in a documented AMC infant ([PMID: 25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/)) | NCIT:C51807 |
| Posterior knee release | 6/13 flexed-knee patients became community walkers despite release, against 8/9 extended-knee patients ([PMID: 9260647](https://pubmed.ncbi.nlm.nih.gov/9260647/)) | NCIT:C15329 |
| Anterior distal femoral guided growth | 18 patients, 29 deformities, 1.3 degrees per month mean correction (range 0.0-4.8), minimal complications ([PMID: 18724198](https://pubmed.ncbi.nlm.nih.gov/18724198/)) | NCIT:C15329 |
| Open hip reduction | Indicated for unilateral dislocation; risk of stiffness, avascular necrosis and redislocation; bilateral indications contested ([PMID: 22278604](https://pubmed.ncbi.nlm.nih.gov/22278604/)) | NCIT:C15329 |
| Physical and occupational therapy | "Early rehabilitation is essential to minimize joint contractures and maximize autonomy and participation among individuals with AMC. However, there is little robust scientific evidence to inform best practice" ([PMID: 40205440](https://pubmed.ncbi.nlm.nih.gov/40205440/)) | NCIT:C15360, NCIT:C15316 |
| Telerehabilitation home exercise | 7 youths, median age 16.9 years, 12/15 individualised goals achieved, PAQ-A median 1.62 to 2.32 (p = 0.046), pain and comfort median 71 to 85 (p = 0.08, not significant) ([PMID: 34255680](https://pubmed.ncbi.nlm.nih.gov/34255680/)) | NCIT:C15719 |
| Hearing aids, cochlear implantation, speech therapy | Standard congenital sensorineural hearing loss care; no DA6-specific study | NCIT:C50064, NCIT:C15451 |

<i class="fa-triangle-exclamation"></i> Most of this surgical evidence comes from amyoplasia and from lower-limb deformity. DA6 is hand-predominant, so hand and upper-limb surgery (soft tissue release, tendon transfer, thumb-in-palm correction) is the more relevant operative category, and it is where the arthrogryposis literature is thinnest.

DA6 care is necessarily two-track, orthopaedic plus audiological, coordinated through a multidisciplinary team ([PMID: 31479584](https://pubmed.ncbi.nlm.nih.gov/31479584/)). The audiological track has no counterpart in the AMC rehabilitation literature at all.

<i class="fa-lightbulb"></i> One mechanism-directed experimental lead exists anywhere in the distal arthrogryposis group: "botulinum toxin (Botox) and a dietary fatty acid that modulates PIEZO2 activity reduce DA5-like deficits" in the mouse PIEZO2 gain-of-function model ([PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/)). This is a model-organism result. It would apply to DA6 only if DA6 proves neurogenic, which gives nerve conduction studies a therapeutic as well as a diagnostic rationale. The lipid dependence behind the fatty acid arm is characterised computationally: Piezo2 "alters its local membrane composition such that it becomes enriched with specific lipids, such as phosphoinositides, and forms specific, long-term interactions with a variety of lipids at functionally relevant sites" ([PMID: 35861699](https://pubmed.ncbi.nlm.nih.gov/35861699/)).

### Prevention

<i class="fa-circle-xmark"></i> **Primary prevention is not possible.** DA6 is caused by a germline variant transmitted in a dominant pedigree, with no modifiable risk factor and no exposure to avoid. Immunization, behavioural intervention, public health and environmental measures do not apply.

Secondary prevention is early detection of the two components in an at-risk infant: clinical hand examination at birth and newborn hearing screening. Early identification matters because early rehabilitation is the main lever on contractures and early amplification is the main lever on language outcome.

Tertiary prevention carries almost all the practical weight: sustained stretching, splinting and positioning against contracture recurrence; staged surgery timed to growth; hearing aids or implants against language deprivation; proactive pain management, given that pain is more common in adults with AMC than in children and tracks with the number of corrective procedures ([PMID: 31347265](https://pubmed.ncbi.nlm.nih.gov/31347265/)).

<i class="fa-triangle-exclamation"></i> Genetic prevention is unavailable. Carrier screening, preimplantation genetic diagnosis and prenatal molecular testing all require a known familial variant. Prenatal ultrasound can detect reduced fetal movement and fixed joints in an at-risk pregnancy, which is late and non-specific information. Genetic counselling for a DA6 family rests on pedigree alone: 50% recurrence risk per pregnancy for an affected parent, autosomal dominant transmission, with unmeasured penetrance and expressivity, and with an explicit statement that no confirmatory or predictive molecular test exists. The general principle applies: "Accurate genetic diagnosis is critical to genetic counseling and informing family planning" ([PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/)).

### Other species and natural disease

<i class="fa-triangle-exclamation"></i> No naturally occurring animal homologue of DA6 has been identified. The OMIA API returned HTTP 404 with an HTML error page when queried in this investigation, so this subsection is written from established veterinary literature rather than from a structured OMIA extraction and should be verified against OMIA directly before entry into a knowledge base.

Arthrogryposis as a general entity occurs naturally and is veterinary important in cattle (*Bos taurus*, NCBITaxon:9913), sheep (*Ovis aries*, NCBITaxon:9940) and pigs (*Sus scrofa*, NCBITaxon:9823), arising both genetically and from teratogenic or infectious causes of fetal akinesia. Arthrogryposis multiplex congenita is a recognised inherited defect in several cattle breeds, with curly calf syndrome in Angus cattle the best characterised. Teratogenic arthrogryposis from *Lupinus* alkaloid exposure (crooked calf disease) and viral arthrogryposis from Akabane, Schmallenberg and Cache Valley virus infection of pregnant ruminants are the main acquired forms. None involves sensorineural deafness, and none models DA6.

The feature shared across species is the deformation mechanism rather than the molecular lesion: any cause of reduced fetal movement in a quadruped produces limb contracture through the same loss-of-joint-loading route in step 6 of the causal chain. PIEZO2-mediated mechanotransduction and the fast-twitch sarcomere are both deeply conserved, which is why fruit fly, zebrafish and mouse models have been informative for this disease group ([PMID: 34203046](https://pubmed.ncbi.nlm.nih.gov/34203046/)). <i class="fa-circle-xmark"></i> DA6 has no zoonotic potential and is not transmissible.

### Model organisms

<i class="fa-circle-xmark"></i> **No model organism exists for DA6**, because a model requires a gene. Finding 6 gives the knockout data for the candidate genes and the reason nulls are the wrong model class. The disease group as a whole is modelled across three systems: "In this review, we discuss the important insights gained into these human genetic diseases resulting from in vitro molecular studies and in vivo models in fruit fly, zebrafish, and mice" ([PMID: 34203046](https://pubmed.ncbi.nlm.nih.gov/34203046/)). That review also validates non-sarcomere candidates: "While skeletal muscle sarcomeric genes comprise many of the first genes identified for Distal Arthrogyposis, other mechanisms of disease have been demonstrated, including key effects on peripheral nerve function."

No DA6 patient fibroblast line, iPSC line or organoid exists, and Cellosaurus holds no DA6 entry. For the candidate genes, the available in vitro toolkit is well developed: patient-derived fibroblasts with NMD inhibition reclassified a PIEZO2 variant of uncertain significance, and HEK-293 minigene assays demonstrated splice disruption in the same study ([PMID: 40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/)). A VPS33B CRISPR knockout in RPTEC-TERT1 proximal tubular cells, characterised by brightfield imaging, immunostaining, RNA sequencing and cell detachment assays, shows the standard workflow for a newly implicated arthrogryposis gene ([PMID: 41686830](https://pubmed.ncbi.nlm.nih.gov/41686830/)). MGI, IMPC, IMSR, EMMA, MMRRC, ZFIN, FlyBase and the Alliance of Genome Resources are all searchable for the candidate genes; none holds a DA6 entry.

---

## Evidence base

| PMID | Paper | How it bears on this report |
|---|---|---|
| [5539065](https://pubmed.ncbi.nlm.nih.gov/5539065/) | *Familial hand abnormality and sensori-neural deafness: a new syndrome* (1971) | The sole primary source for the entire disease. No abstract is available in PubMed. |
| [8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/) | *A revised and extended classification of the distal arthrogryposes* | Defines DA6 as a numbered subtype: "We propose a strict definition of DA and diagnostic criteria for DA disorders." |
| [8923936](https://pubmed.ncbi.nlm.nih.gov/8923936/) | DA1 clinical series | Source of the PCS-evidence denominators used as the DA1A reference pattern (14/15, 11/15, 9/15, 8/15, 6/15, 0/15). |
| [17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) | *A new distal arthrogryposis syndrome characterized by plantar flexion contractures* | Documents the gene discovery wave DA6 missed: the classification "facilitated the identification of five genes (i.e., TNNI2, TNNT3, MYH3, MYH8, and TPM2) that encode components of the contractile apparatus of fast-twitch myofibers". |
| [42510802](https://pubmed.ncbi.nlm.nih.gov/42510802/) | *Clinical and molecular heterogeneity of MYH3-related arthrogryposis* | The only published molecular lead, and a weak one: "suggesting potential involvement in atypical DA phenotypes resembling DA4 (scoliosis) and DA6 (hearing loss)". Recessive, so it conflicts with the DA6 pedigree. |
| [36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/) | *Excessive mechanotransduction in sensory neurons causes joint contractures* | Supplies the demonstrated neurogenic branch and the only therapeutic lead: sufficiency in proprioceptive neurons, postnatal PNS mechanism, Botox and fatty acid rescue. |
| [42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/) | *Arthrogryposis multiplex congenita: review from a neuromuscular standpoint* | Supplies the shared upstream mechanism (fetal akinesia), the downstream convergence (FADS) and the group frequency of 1 in 3000-5000 live births. |
| [24789864](https://pubmed.ncbi.nlm.nih.gov/24789864/) | *Phenotypic spectrum and incidence of TRPV4 mutations in patients with inherited axonal neuropathy* | Quantifies the DA6-defining combination inside one gene: hearing loss 24%, skeletal dysplasia 18%, arthrogryposis 12% among 17 TRPV4-mutated patients from 169 screened. |
| [27751652](https://pubmed.ncbi.nlm.nih.gov/27751652/) | *Congenital spinal muscular atrophy with pain due to a TRPV4 mutation* | States the association directly: "Associated features may include arthrogryposis, skeletal dysplasia, vocal cord paresis, sensorineural hearing loss and respiratory weakness." |
| [36588752](https://pubmed.ncbi.nlm.nih.gov/36588752/) | *Further evidence of a continuum in dominant PIEZO2-related disorders* | Shows the dominant PIEZO2 allele series as a continuum (Gordon, Marden-Walker, DA5) with specific variants named. |
| [40772608](https://pubmed.ncbi.nlm.nih.gov/40772608/) | *Functional characterization of a novel intronic PIEZO2 variant (DAIPT)* | The in vitro workflow (trio exome, minigene, NMD inhibition in patient fibroblasts) that would apply to a DA6 candidate variant. |
| [41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/) | *Distal arthrogryposis with impaired proprioception and touch: 9 additional cases* | Shows the variant classes in this gene family, including a large homozygous CNV, which argues for genome over exome sequencing. |
| [34203046](https://pubmed.ncbi.nlm.nih.gov/34203046/) | *Models of distal arthrogryposis and lethal congenital contracture syndrome* | Establishes that non-sarcomere mechanisms are demonstrated in this group and lists the available model systems. |
| [35861699](https://pubmed.ncbi.nlm.nih.gov/35861699/) | *Characterizing the lipid fingerprint of the mechanosensitive channel Piezo2* | Computational basis for the dietary fatty acid intervention: Piezo2 "becomes enriched with specific lipids, such as phosphoinositides". |
| [40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/) | *The evolving genetic landscape of neuromuscular fetal akinesias* | Sets diagnostic expectations: >400 AMC genes, ~40% explained by extended motor unit genes, ~50% undiagnosed after full screening, periodic reanalysis recommended. |
| [18594099](https://pubmed.ncbi.nlm.nih.gov/18594099/) | *Early results of the Ponseti method for clubfoot in distal arthrogryposis* | The one quantified treatment contrast applicable to DA6: 6.9 +/- 2.1 casts against 4.5 +/- 1.2 in 219 idiopathic clubfeet. |
| [33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) | *Orthopedic interventions and functional outcomes in 114 children with AMC* | Sizes the DA subgroup (49/114, 43.0%) and supports the better DA prognosis: "Children with DA had less involvement of the proximal joints than those in the two other groups." |
| [31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/) | *Orthopaedic care of the child with arthrogryposis: a 2020 overview* | Sets the adult functional baseline: "the majority of adults with arthrogryposis are ambulatory but less than half are fully independent". |
| [40205440](https://pubmed.ncbi.nlm.nih.gov/40205440/) | *Consensus-based recommendations for the rehabilitation of children with AMC* | Gives the management principle and names the evidence weakness DA6 inherits: "there is little robust scientific evidence to inform best practice". |
| [31347265](https://pubmed.ncbi.nlm.nih.gov/31347265/) | *Pain among children and adults living with AMC: a scoping review* | Establishes adult pain as the main late outcome, tracking with repeated surgery. |
| [34255680](https://pubmed.ncbi.nlm.nih.gov/34255680/) | *Telerehabilitation home exercise program for youth with arthrogryposis* | Remote delivery feasibility: 12/15 goals achieved, PAQ-A p = 0.046, virtual goniometry ICC 0.985. |
| [25974120](https://pubmed.ncbi.nlm.nih.gov/25974120/) | *A case report of an infant with arthrogryposis* | Documents the early-intervention package in one infant from 11 days to 9 months of age. |
| [9260647](https://pubmed.ncbi.nlm.nih.gov/9260647/) | *Management of knee deformity in classical arthrogryposis* | Quantifies the limits of correction: 6/13 against 8/9 community walkers; splintage "does not always prevent recurrence". |
| [18724198](https://pubmed.ncbi.nlm.nih.gov/18724198/) | *Guided growth for fixed knee flexion deformity* | 18 patients, 29 deformities, 1.3 degrees per month mean correction, minimal complications. |
| [22278604](https://pubmed.ncbi.nlm.nih.gov/22278604/) | *Management of hip contractures and dislocations in arthrogryposis* | Surgical indications and the risks of stiffness, avascular necrosis and redislocation. |
| [31479584](https://pubmed.ncbi.nlm.nih.gov/31479584/) | Multidisciplinary arthrogryposis care | Basis for the two-track (orthopaedic plus audiological) care model. |
| [11810649](https://pubmed.ncbi.nlm.nih.gov/11810649/) | *Heterogeneity in FADS: autopsy confirmation in three 20-21-week fetuses* | Shows that identical deformation follows from anterior horn cell loss, from a CNS malformation, or from no identifiable lesion. |
| [30868735](https://pubmed.ncbi.nlm.nih.gov/30868735/) | *CHRNG-related nonlethal multiple pterygium syndrome* | Differential diagnosis, plus the use of whole-body MRI and muscle biopsy to localise the lesion. |
| [34440395](https://pubmed.ncbi.nlm.nih.gov/34440395/) | Multiple pterygium syndrome genetics | Differential diagnosis. |
| [35806855](https://pubmed.ncbi.nlm.nih.gov/35806855/) | *Lethal congenital contracture syndrome 11: a case report* | Exome sequencing resolving an arthrogryposis entity after a normal chromosomal microarray. |
| [42667187](https://pubmed.ncbi.nlm.nih.gov/42667187/) | ARC syndrome (VPS33B/VIPAS39) | Differential diagnosis via low-GGT cholestasis and renal tubular dysfunction. |
| [41686830](https://pubmed.ncbi.nlm.nih.gov/41686830/) | VPS33B CRISPR knockout in RPTEC-TERT1 cells | The standard in vitro characterisation workflow for a newly implicated arthrogryposis gene. |
| [42321174](https://pubmed.ncbi.nlm.nih.gov/42321174/) | *In vivo lentiviral gene therapy in pre-clinical ARC syndrome models* | What becomes possible once an arthrogryposis-associated gene is known: "improved survival, growth and liver function, reduced fibrosis and bile canaliculi restoration". |
| [42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/) | *MYBPC1 mutations in distal arthrogryposis and congenital tremor* | Position dependence of sarcomeric DA severity, "ranging from mild to lethal depending on the location of the mutation". |
| [40600006](https://pubmed.ncbi.nlm.nih.gov/40600006/) | Spondylocarpotarsal synostosis / MYH3 | Radiographic differential: bony fusions point away from DA6. |

**Evidence source types used in this report:**

| Source type | Where it appears |
|---|---|
| Human clinical | DA6 phenotype (1971 kindred), AMC cohort outcomes, Ponseti casting series, TRPV4 patient series, surgical series |
| Model organism | PIEZO2 gain-of-function mouse (PMID 36634173), IMPC knockout data, ARC gene therapy mouse (PMID 42321174) |
| In vitro | PIEZO2 minigene and NMD-inhibitor assays (PMID 40772608), VPS33B CRISPR knockout (PMID 41686830) |
| Computational, this work | Fisher co-occurrence test, gene-level phenotype ranking, Resnik disease similarity, database availability counts |
| Computational, literature | Piezo2 lipid molecular dynamics (PMID 35861699) |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The disease is one family.** Every statement about DA6 phenotype, frequency, severity, penetrance and inheritance traces to a single 1971 case report that has no abstract in PubMed. The Orphanet frequency classes are curator judgements applied to that one pedigree. The primary report could not be retrieved in full text during this investigation, so the phenotype description here depends on the curated abstractions in OMIM, Orphanet, MedGen and HPO rather than on primary clinical detail.

<i class="fa-triangle-exclamation"></i> **No primary data were analysed.** This investigation ran entirely on curated databases and literature. No patient DNA, tissue, imaging or clinical record for DA6 exists in any accessible form, and database mining cannot produce one.

<i class="fa-triangle-exclamation"></i> **The candidate genes are computational predictions.** TRPV4, PIEZO2, HSPG2 and FBN2 are nominated by phenotype-matching algorithms operating on HPO annotations. No variant in any of them has been reported in a DA6 patient. Phenotype-driven gene prioritisation has a high false-positive rate and depends on annotation completeness, which is uneven across genes. The rankings inherit the biases of their inputs: the disease-level similarity favours densely annotated diseases, and the gene-level score required ventile-based adjustment precisely because annotation breadth confounds it (rho = 0.434).

<i class="fa-triangle-exclamation"></i> **Some negative database results are artefacts, and were handled as such.** A ClinVar query by `[MIM]` field returned 0 records for every OMIM identifier tested, including solved diseases, because the field is not indexed that way; that column was dropped from the diagnostic comparison and only GTR counts were used. The OMIM web entry returned HTTP 403 (Cloudflare) throughout, so OMIM content was accessed indirectly through MedGen, Monarch, OLS4, HPO/JAX and Orphanet. The OMIA API returned 404, so the other-species section is written from general veterinary literature and should be verified.

<i class="fa-triangle-exclamation"></i> **Treatment and prognosis are extrapolated.** Every management and outcome statement comes from AMC cohorts in which DA6 patients are not represented, and the DA subgroup within those cohorts is itself heterogeneous. The hearing loss component has no counterpart in that literature at all.

<i class="fa-circle-question"></i> **Open questions.** Is DA6 neurogenic or myogenic? Is the hand anomaly and the deafness one pleiotropic allele, or two alleles segregating together in one family? Is DA6 a distinct entity, or the deafness tail of the DA1 spectrum, given that DA1A already carries a sensorineural hearing impairment annotation at "Very rare, 4-1%"? Does the 1971 kindred still exist, and is DNA obtainable? Each is answerable. None is answerable from public data.

---

## Proposed follow-up experiments and actions

<i class="fa-arrow-right"></i> **1. Re-ascertain the Stewart and Bergstrom kindred.** This is the highest-value action by a wide margin and the only one that can solve DA6 definitively. The 1971 family was reported from a US institution, and descendants of the affected individuals would now be in the third or fourth generation. Tracing them through the originating institution's records and offering trio or multiplex genome sequencing would resolve the locus in a single study. If the family cannot be traced, the alternative is a GeneMatcher and MatchMaker Exchange posting for the phenotype combination (distal hand contracture, congenital sensorineural deafness, arachnodactyly, autosomal dominant), which is how second families are now found.

<i class="fa-flask"></i> **2. Perform nerve conduction studies and EMG in any DA6 or DA6-like patient.** Cheap, non-invasive, never done. A neurogenic or sensory-neuropathic pattern assigns DA6 to branch B and makes PIEZO2 and TRPV4 the priority candidates, which would also make the Botox and dietary fatty acid lead from [PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/) directly relevant. A myopathic pattern assigns DA6 to branch A and redirects to the sarcomere genes. Pair it with serum creatine kinase, elevated in 100% of TRPV4-mutated patients.

<i class="fa-dna"></i> **3. Reanalyse existing negative arthrogryposis exomes against the 42-gene candidate set.** Finding 3 defines that set precisely: genes annotated to both distal-limb contracture and sensorineural hearing impairment with an autosomal dominant inheritance annotation, with TRPV4, PIEZO2, HSPG2 and FBN2 at the top. This requires no new sequencing, and [PMID: 40356365](https://pubmed.ncbi.nlm.nih.gov/40356365/) recommends exactly this periodic reanalysis strategy.

<i class="fa-dna"></i> **4. Exclude FBN2 first in any new DA6-like presentation.** FBN2-related congenital contractural arachnodactyly ranks 3rd and 6th on disease similarity, shares the arachnodactyly plus contracture axis, and has 72 registered GTR tests, the highest count in the comparison. It is the most clinically available action available today.

<i class="fa-vial"></i> **5. Phenotype the hearing lesion if a family is found.** Pure tone audiometry, auditory brainstem response, otoacoustic emissions and temporal bone imaging would localise the lesion to hair cell, synapse or nerve. That localisation is the discriminating piece of information between candidate mechanisms, and it addresses step 9 of the causal chain, the only step with no mechanistic support of any kind.

<i class="fa-microscope"></i> **6. Build an allele-specific knock-in model once the gene is known, not a knockout.** The IMPC data show why: the *Trpv4* null has no skeletal phenotype, and the *Piezo2* and *Hspg2* nulls are preweaning lethal. The template is the conditional gain-of-function PIEZO2 mouse with cell-type-restricted expression, followed by pharmacological rescue ([PMID: 36634173](https://pubmed.ncbi.nlm.nih.gov/36634173/)).

<i class="fa-book-open"></i> **7. Curation actions for this knowledge base entry.** Record DA6 with an explicit `causal gene: none` assertion rather than a blank field, so the absence is machine-readable. Record the prevalence as the Orphanet class with the one-family caveat attached. Flag both ICD mappings as "narrower than" so the entry is not used for administrative case counting. Record the seven HPO terms with their source (Orphanet or HPO/JAX) and note that none carries an onset or evidence modifier. Verify the other-species section against OMIA directly, since the API was unreachable here.

<i class="fa-magnifying-glass"></i> **8. Reconsider whether DA6 should remain a separate entity.** DA1A (OMIM:108120, TNNI2/TPM2/MYBPC1) already carries a sensorineural hearing impairment annotation at "Very rare, 4-1%", and shares short stature and arthrogryposis multiplex congenita with the DA6 term set. If the 1971 kindred carries a TNNI2, TPM2 or MYBPC1 variant, DA6 is the deafness-associated presentation of DA1 and the OMIM entry should be merged rather than maintained as a separate numbered subtype. Resolving that requires the kindred, which returns to action 1.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_6-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 27 |
| Quoted claims found in source | 27 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 35 |
| On topic | 16 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:31347265` (8 mentions) - Pain among children and adults living with arthrogryposis multiplex congenita: A scoping review.
  - shared terms: arthrogryposis
- `PMID:25974120` (6 mentions) - A Case Report of an Infant With Arthrogryposis.
  - shared terms: arthrogryposis
- `PMID:31479584` (4 mentions) - Treatment and outcomes of arthrogryposis in the lower extremity.
  - shared terms: arthrogryposis

Weighed against this report's own most characteristic terms: `da6`, `class`, `arthrogryposis`, `gene`, `disease`, `distal`, `piezo2`, `contracture`, `hearing`, `exist`, `sensorineural`, `hand`, `variant`, `syndrome`, `phenotype`, `deafness`, `congenital`, `hpo`, `joint`, `dominant`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 31 |
| Terms whose name was checked | 7 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C51807` (1 mention) - the report calls it "Performed bilaterally alongside casting in a documented AMC infant (PMID: 25974120)"; NCIT calls it **Central Reviewer**
- `NCIT:C15329` (3 mentions) - the report calls it "6/13 flexed-knee patients became community walkers despite release, against 8/9 extended-knee patients (PMID: 9260647)"; NCIT calls it **Surgical Procedure**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000407` - called "sensorineural hearing impairment", "Sensorineural hearing impairment"
- `HP:0000006` - called "Autosomal dominant inheritance", "Autosomal dominant"

### Terms the ontology service could not be reached for

18 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0007159` (5 mentions)
- `OMIM:108200` (11 mentions)
- `HP:0005612` (3 mentions)
- `GO:0005262` (1 mention)
- `GO:0050982` (2 mentions)
- `ORPHA:115` (1 mention)
- `OMIM:108145` (1 mention)
- `OMIM:121050` (1 mention)
- `ORPHA:191` (1 mention)
- `ORPHA:371364` (1 mention)
- `HP:0004326` (2 mentions)
- `UBERON:0001844` (1 mention)
- `UBERON:0000044` (1 mention)
- `GO:0060538` (1 mention)
- `NCIT:C92781` (1 mention)
- `NCIT:C15360` (1 mention)
- `NCIT:C15719` (1 mention)
- `NCIT:C50064` (1 mention)

### Terms whose obsolescence could not be checked

24 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002804` (3 mentions)
- `HP:0100490` (2 mentions)
- `HP:0009465` (1 mention)
- `HP:0000006` (3 mentions)
- `HP:0001387` (5 mentions)
- `HP:0004322` (4 mentions)
- `HP:0001166` (1 mention)
- `UBERON:0002398` (1 mention)
- `UBERON:0002544` (1 mention)
- `UBERON:0011695` (1 mention)
- `UBERON:0001134` (1 mention)
- `CL:0000190` (1 mention)
- `CL:0002248` (1 mention)
- `CL:0000101` (1 mention)
- `CL:0000601` (1 mention)
- `GO:0005865` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0098590` (1 mention)
- `GO:0005578` (1 mention)
- `NCIT:C51807` (1 mention)
- `NCIT:C15316` (1 mention)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:9940` (1 mention)
- `NCBITaxon:9823` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.