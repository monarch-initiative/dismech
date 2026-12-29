---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T10:46:36.684065'
end_time: '2026-12-05T11:39:55.049981'
duration_seconds: 3198.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 11
  mondo_id: MONDO:0031045
  category: Mendelian
  causal_genes: MET
  omim_id: OMIM:620019
  synonyms: DA11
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
provider_job_id: 1ca7e213-790c-43f4-a971-c82685f156a2
provider_job_url: https://www.openscientist.io/job/1ca7e213-790c-43f4-a971-c82685f156a2
run_metadata:
  job_id: 1ca7e213-790c-43f4-a971-c82685f156a2
citation_count: 33
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 35
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 60
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 35
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0031045
    reported_labels:
    - MONDO
    ontology_label: arthrogryposis, distal, IIa 11
  labels_variant: 5
  unresolvable_prefixes:
  - OMIM
  - GARD
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 11
- **MONDO ID:** MONDO:0031045 (if available)
- **Causal gene(s):** MET
- **OMIM:** OMIM:620019
- **Synonyms:** DA11
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 11** covering all of the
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

# Distal arthrogryposis type 11 (MONDO:0031045, OMIM:620019): a disease knowledge base report

## Summary

Distal arthrogryposis type 11 (DA11) is caused by heterozygous missense variants in **MET** (HGNC:7029, NCBI Gene 4233, UniProt P08581), the hepatocyte growth factor receptor tyrosine kinase at 7q31.2. Two families have been published worldwide. Zhou et al. 2019 reported a four-generation Chinese pedigree carrying NM_000245.2:c.3701A>G p.(Tyr1234Cys) ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)), and Maffeo et al. 2024 reported a two-generation Italian family carrying NM_000245:c.3704A>G p.(Tyr1235Cys) ([PMID: 38429387](https://pubmed.ncbi.nlm.nih.gov/38429387/)). Both substitutions replace one of the two adjacent activation-loop autophosphorylation tyrosines of the MET kinase domain with cysteine. The disease name is a serial number that does not name the gene, and MET also carries three other disease entries (DFNB97 deafness, AUTS9 autism susceptibility, RCCP2 papillary renal cell carcinoma), so the identifiers above define the condition described here.

The mechanism is loss of MET kinase activation. FLAG-tagged MET p.Y1234C in 293T cells stimulated with 10 ng/ml recombinant human HGF for 1 hour showed no phosphorylation at Y1234/Y1235, at Y1349 or at Y1356, and sharply reduced in vitro kinase activity (n = 3, [PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)). Y1349 and Y1356 are the docking tyrosines that recruit GRB2, GAB1 and PI3K, so the variant cuts every downstream MET branch at once. The developmental consequence is failure of Pax3-positive migratory muscle precursors to delaminate from the dermomyotome and travel into the limb bud. Muscles that need a long migration are lost in proportion to that distance: in heterozygous Met p.Y1232C knock-in newborn mice, intrinsic hand muscle loses 93% of its myofibers, forelimb 55%, hindlimb 29%, paraspinal 14%, and intrinsic foot muscle shows no significant loss (n = 3 per group). The human phenotype matches: camptodactyly, absent proximal finger flexion creases, limited forearm supination, and MRI-documented absence of the thenar eminence, lumbricals, interossei and pronator quadratus.

Three results separate DA11 from its neighbours and from the oncology literature on the same gene. The two DA11 residues appear zero times among 255 somatic MET mutations in MSK-IMPACT and TCGA PanCancer Atlas, where recurrent events instead cluster at the exon 14 Tyr1003 degron (55 events) and at Tyr1230, so DA11 is a loss-of-function lesion and not a weak version of the cancer allele. Of 16 gene-solved distal arthrogryposis subtypes, 9 are sarcomeric, 3 are PIEZO2, 1 is ECEL1 and 2 are extracellular matrix; MET is the only subtype in which the muscle fails to be built, which predicts the MRI discriminator of absent muscle against present-but-dysfunctional muscle. The mouse allelic series defines two separate thresholds of MET signalling: a lower one below which placenta and liver fail and the embryo dies, and a higher one below which limb muscle is short of precursors while the animal survives. DA11 occupies the upper band.

---

## 1. Disease information

DA11 is an autosomal dominant congenital contracture disorder, non-progressive, dominated by camptodactyly of the fingers with absent proximal flexion creases and limited forearm pronation and supination. MedGen UID 1823978 defines it as "an autosomal dominant disorder characterized mainly by camptodactyly. Other features include absent flexion creases and limited forearm supination (Zhou et al., 2019)" and cites only that single paper.

<i class="fa-solid fa-table"></i> Identifiers resolved against EBI OLS4, NCBI and the NLM MeSH service.

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0031045 | arthrogryposis, distal, IIa 11 |
| OMIM | 620019 | Arthrogryposis, distal, type 11 |
| MedGen | C5774205 / UID 1823978 | Arthrogryposis, distal, IIa 11 |
| UMLS | C5774205 | |
| GARD | GARD:0025683 | |
| Orphanet | <i class="fa-solid fa-circle-xmark"></i> none | no ORPHA code exists |
| MeSH | <i class="fa-solid fa-circle-xmark"></i> none specific | indexes under Arthrogryposis D001176 |
| ICD-10 | Q74.3 (parent, arthrogryposis multiplex congenita) | no DA11-specific code |
| ICD-11 | LB98.2 (parent) | no DA11-specific code |
| HGNC (gene) | HGNC:7029 | MET |

Synonyms: DA11, distal arthrogryposis type 11, arthrogryposis distal IIa 11, MET-related distal arthrogryposis. The gene symbol MET carries the alias **DA11** in NCBI Gene 4233 alongside AUTS9, DFNB97, HGFR, RCCP2 and c-Met.

All human information comes from two published case series with clinical, imaging and segregation data, plus aggregated disease-level resources (OMIM, MedGen, HPO, ClinVar, gnomAD). <i class="fa-solid fa-triangle-exclamation"></i> No electronic health record cohort, patient registry or natural history study exists for DA11. Of 32 MONDO distal arthrogryposis descendants, 11 carry an Orphanet cross-reference; DA11 does not, which measures how recently and thinly the entity has been described.

---

## 2. Etiology

**Causal factor.** A single heterozygous germline missense variant in MET. The disease is monogenic. In family 1 the variant co-segregated with disease across four generations with complete penetrance. In family 2 it was present in the affected proband and his affected mother and absent in the healthy brother and both maternal grandparents, which makes it apparently de novo in the mother.

**Genetic risk factors.** The causal variants are the only genetic risk factors identified. Whole-exome sequencing of 4 affected and 1 unaffected member of family 1 produced 5,350 shared variants, filtered to 2 novel candidate SNVs (MET c.3701A>G and TCIRG1 c.2074G>A), and only MET co-segregated by Sanger sequencing. Clinical exome in family 2 found no variant in any other arthrogryposis gene, at read depths of 215x and 232x.

<i class="fa-solid fa-circle-xmark"></i> **Modifier genes: none identified.** No modifier locus, susceptibility allele or GWAS signal has been reported for DA11. The variable lower-limb involvement between the two families (absent in family 1, pes cavus and overriding toes in family 2) is the only phenotypic variation that would motivate a modifier search, and the authors of family 2 caution that the foot findings may have an independent cause.

<i class="fa-solid fa-circle-xmark"></i> **Environmental risk factors: none.** No toxin, radiation, maternal illness, drug exposure, occupational exposure or infectious agent has been associated with DA11. This is a true null for a fully penetrant receptor defect acting in the first trimester. The EUROCAT study of arthrogryposis multiplex congenita across 8.9 million births found that for the roughly one third of mothers with available data, "the vast majority reported no maternal illness or medication use" ([PMID: 22005589](https://pubmed.ncbi.nlm.nih.gov/22005589/)).

<i class="fa-solid fa-circle-xmark"></i> **Protective factors: none identified**, genetic or environmental.

<i class="fa-solid fa-circle-xmark"></i> **Gene-environment interactions: none reported.** CTD and PheGenI contain no DA11 entry.

---

## 3. Phenotypes

The constant triad is camptodactyly, absent proximal finger flexion creases and limited forearm supination. All features are congenital, structural and non-progressive.

<i class="fa-solid fa-table"></i> Phenotype table with HPO terms and per-family frequency.

| Phenotype | HPO | Type | Onset | Severity | Course | Frequency |
|---|---|---|---|---|---|---|
| Camptodactyly | HP:0012385 | physical manifestation | congenital | moderate to severe | stable | 100% both families |
| Absent proximal finger flexion creases | HP:0006077 | clinical sign | congenital | n/a | stable | 7/7 family 1, bilateral family 2 |
| Limited pronation/supination of forearm | HP:0006394 | clinical sign | congenital | moderate | stable | 7/7 family 1, present family 2 |
| Thenar and hypothenar hypotrophy or aplasia | no exact HPO term | physical manifestation | congenital | severe | stable | MRI in 1 of 2 imaged family 1 subjects; bilateral clinical family 2 |
| Absent lumbrical and interosseous muscles of hand | no exact HPO term | imaging finding | congenital | severe | stable | both imaged subjects family 1 |
| Pronator quadratus aplasia | no HPO or UBERON term | imaging finding | congenital | severe | stable | 1 imaged subject family 1 |
| Forearm muscular hypotrophy, distal two thirds | no exact HPO term | physical manifestation | congenital | moderate | stable | family 2 |
| Flexion contracture of interphalangeal joints rays II-V | HP:0005830 | clinical sign | congenital | moderate | stable | family 2 |
| Inability to oppose the thumb | HP:0009778 nearest | functional sign | congenital | moderate | stable | family 2 |
| Clinodactyly of rays II and V | HP:0030084 | physical manifestation | congenital | mild | stable | family 2 |
| Pes cavus | HP:0001761 | physical manifestation | congenital | mild | stable | family 2 only, uncertain attribution |
| Talipes equinovarus | HP:0001762 | physical manifestation | congenital | variable | stable | OMIM-curated, not described in either pedigree |
| Rocker bottom foot | HP:0001838 | physical manifestation | congenital | variable | stable | OMIM-curated, uncertain |
| Metatarsus adductus | HP:0001840 | physical manifestation | congenital | variable | stable | OMIM-curated, uncertain |
| Calcaneovalgus deformity | HP:0001848 | physical manifestation | congenital | variable | stable | OMIM-curated, uncertain |
| Congenital onset | HP:0003577 | modifier | n/a | n/a | n/a | 100% |
| Autosomal dominant inheritance | HP:0000006 | modifier | n/a | n/a | n/a | 100% |

<i class="fa-solid fa-triangle-exclamation"></i> The HPO annotation service returns exactly 9 terms for OMIM:620019, with no frequency or onset modifiers attached to any of them. Four of those nine are foot terms (HP:0001762, HP:0001838, HP:0001840, HP:0001848). These appear to be inherited from the generic distal arthrogryposis annotation template rather than derived from DA11 evidence. The mouse knock-in argues against them directly: intrinsic foot muscle is the one site with no significant myofiber loss in the heterozygote. Foot posture abnormality in DA11 is more plausibly secondary to intrauterine positioning than to local muscle absence.

The 9-term set is the smallest of any gene-solved distal arthrogryposis subtype, against 80 for DA2A (MYH3), 51 for DA9 (FBN2), 42 for DA5 (PIEZO2), 36 for DA3 (PIEZO2), 33 for DA1A (TPM2) and 29 for DA12 (ADAMTS15). That gap is a curation artifact of two published families, not evidence that DA11 is phenotypically simpler.

**Laboratory abnormalities.** <i class="fa-solid fa-circle-xmark"></i> None. Creatine kinase, electrolytes and routine chemistry are not reported as abnormal in either family. No biomarker exists.

**Behavioural phenotype.** <i class="fa-solid fa-circle-xmark"></i> None. Cognition, speech and behaviour are normal in both families. The AUTS9 autism susceptibility association at the MET locus arises from promoter-region common variants and is unrelated to the DA11 coding variants.

**Quality of life.** <i class="fa-solid fa-circle-xmark"></i> No EQ-5D, SF-36 or PROMIS data exist for DA11. Reasoning from the anatomy: absence of the thenar eminence, lumbricals and interossei removes thumb opposition, precision pinch and independent finger extension at the metacarpophalangeal joints, so the functional burden falls on fine manipulation, writing, buttoning and tool use. Limited forearm supination blocks palm-up tasks such as carrying and receiving objects. Gross strength, ambulation, respiratory function and lifespan are unaffected.

---

## 4. Genetic and molecular information

**Causal gene.** MET, HGNC:7029, NCBI Gene 4233, Ensembl ENSG00000105976, UniProt P08581, OMIM gene entry 164860, chromosome 7q31.2. Protein: a 1,390 aa receptor tyrosine kinase cleaved into a 50 kDa alpha chain and a 140 kDa beta chain, with hepatocyte growth factor (HGF) as its ligand.

**Pathogenic variants.**

| Feature | Variant 1 | Variant 2 |
|---|---|---|
| cDNA | NM_000245.2:c.3701A>G | NM_000245:c.3704A>G |
| Protein | p.(Tyr1234Cys) | p.(Tyr1235Cys) |
| Type | missense | missense |
| GRCh38 | chr7:116783372 A>G | chr7:116783375 A>G |
| GRCh37 | chr7:116423426 | |
| dbSNP | rs1554400286 | not assigned |
| ClinVar | VCV000446117, Pathogenic | VCV002902341, Uncertain significance |
| ClinVar trait | "Arthrogryposis, distal, type 1A" and "Arthrogryposis, distal, IIa 11" | filed under renal cell carcinoma |
| gnomAD v4 | AC = 1, AN = 1,461,814, AF = 6.84e-07 | absent |
| Family | Chinese, 4 generations ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)) | Italian, 2 generations ([PMID: 38429387](https://pubmed.ncbi.nlm.nih.gov/38429387/)) |
| Origin | germline, inherited | germline, apparently de novo in the mother |

<i class="fa-solid fa-triangle-exclamation"></i> The ClinVar discordance matters operationally. A laboratory reporting c.3704A>G today sees a single-submitter VUS logged against renal cell carcinoma, with no link to arthrogryposis. Interpreting a variant at this codon requires the phenotype.

**Gene constraint (gnomAD v4, computational evidence).** MET pLI = 0.999; LOEUF = 0.459 with 48 observed against 133.1 expected loss-of-function alleles (o/e 0.36); missense o/e = 0.85 with mis_z = 2.63. MET is strongly depleted of truncating variants in the population, yet heterozygous MET deletion carriers do not have arthrogryposis.

**Functional consequence: loss of function, probably dominant negative.** UniProt P08581 places Tyr1234 and Tyr1235 inside the protein kinase domain (residues 1078-1345), immediately C-terminal to the active site proton acceptor Asp1204, and records both as autocatalytic phosphorylation sites. The in vitro result establishes loss of activation. Dominance is best explained by trans-inhibition: MET signals as a ligand-induced dimer, and a kinase-dead monomer can occupy a dimer and prevent trans-autophosphorylation of its wild-type partner, pulling output below the 50% expected from simple haploinsufficiency. <i class="fa-solid fa-circle-question"></i> The trans-inhibition step is inferred from receptor biology and from the dominance itself, because no co-expression assay has been reported.

<i class="fa-solid fa-circle-xmark"></i> **Modifier genes, epigenetics, chromosomal abnormalities: no data.** No DNA methylation, histone modification or chromatin study exists for DA11. No copy number variant, translocation or inversion involving MET has been reported in an arthrogryposis patient. DECIPHER and dbVar contain no DA11 entry.

{{figure:plot_4.png|caption=MET domain map contrasting the somatic cancer mutation spectrum with the germline DA11 residues. Somatic events in MSK-IMPACT and TCGA cluster in the juxtamembrane exon 14 region around the Tyr1003 CBL degron (X1010_splice n=17, X963_splice n=11, D1010H/N/Y n=15 combined) and at Tyr1230 in the activation loop. Tyr1234 and Tyr1235, the two DA11 residues, carry zero somatic events among 255 mutations.}}

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> Not applicable to DA11 as a causal or modifying category.

- **Environmental factors.** No toxin, radiation, pollutant or occupational exposure is reported. CTD holds no DA11 entry.
- **Lifestyle factors.** None. Smoking, diet, exercise and alcohol have no reported relationship to DA11 risk or severity.
- **Infectious agents.** None for DA11. Infectious causes of arthrogryposis in general exist and belong to the differential diagnosis rather than the etiology of DA11: congenital Zika syndrome is associated with arthrogryposis and a 13-fold increased neonatal mortality in affected infants (risk ratio 13.11, 95% CI 3.74 to 45.92, [PMID: 32646676](https://pubmed.ncbi.nlm.nih.gov/32646676/)), Oropouche virus vertical transmission has been linked to congenital anomalies including arthrogryposis ([PMID: 41407507](https://pubmed.ncbi.nlm.nih.gov/41407507/)), and maternal myasthenia gravis causes fetal arthrogryposis through transplacental acetylcholine receptor antibodies ([PMID: 16637924](https://pubmed.ncbi.nlm.nih.gov/16637924/), [PMID: 34833495](https://pubmed.ncbi.nlm.nih.gov/34833495/)). None of these produces the DA11 pattern of selective intrinsic hand muscle aplasia with normal cognition and normal axial muscle.

---

## 6. Mechanism and pathophysiology

### The causal chain

Each step names what it causes next. Steps are marked **Demonstrated** where direct experimental evidence exists and **Inferred** where the step follows from the flanking evidence but has not been shown for DA11 itself.

1. A heterozygous A>G transition at MET c.3701 or c.3704 **substitutes** cysteine for tyrosine at residue 1234 or 1235 in the kinase activation loop. **Demonstrated** (Sanger-confirmed segregation in both families, [PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/), [PMID: 38429387](https://pubmed.ncbi.nlm.nih.gov/38429387/)).
2. Loss of the phosphoacceptor hydroxyl **prevents** trans-autophosphorylation of the activation loop when HGF binds and dimerises the receptor, so the kinase cannot adopt its active conformation. **Demonstrated** in vitro: no pY1234/1235 signal after 1 hour of 10 ng/ml rhHGF, n = 3.
3. An unstabilised activation loop **blocks** phosphorylation of the C-terminal docking tyrosines Tyr1349 and Tyr1356. **Demonstrated** in the same assay.
4. Unphosphorylated Y1349/Y1356 **fail to recruit** GRB2, GAB1 and PI3K, which **shuts down** the RAS, PI3K/AKT, PTK2, RAP1/RAC1, PTPN11 and STAT3 branches together. **Demonstrated** for the docking-site requirement in mouse ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)); **Inferred** for the specific branch assignment in DA11, which has not been profiled.
5. The mutant receptor, present in half of all HGF-induced dimers, **reduces** signalling output below 50% of normal by trans-inhibiting its wild-type partner. **Inferred** from receptor dimer biology and from the dominant inheritance.

   **<i class="fa-solid fa-scale-balanced"></i> Branch point.** The residual output determines which of two outcomes follows.

   - **Branch A, below the survival threshold** (biallelic mutant, Met null, or both docking tyrosines mutated): placenta and liver development fail and the embryo dies. Homozygous Met p.Y1232C mice fall from the expected ratio at E14.5 with no survivors past E16.5, matching Met-null mice; mutating both docking tyrosines "caused embryonal death, with placenta, liver, and limb muscle defects, mimicking the phenotype of met null mutants" ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)). **Demonstrated** in mouse. No human with biallelic MET activation-loop variants has been reported.
   - **Branch B, above the survival threshold and below normal** (one DA11 allele): placenta and liver are built normally and the phenotype is restricted to muscle. The GRB2-uncoupled mouse marks this band, since disrupting the GRB2 consensus "allowed development to proceed to term without affecting placenta and liver but caused a striking reduction in limb muscle coupled to a generalized deficit of secondary fibers" ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)). **Demonstrated** in mouse. Human DA11 follows this branch.

6. Reduced MET signalling in Pax3-positive cells at the lateral edge of the dermomyotome **prevents** the epithelial-to-mesenchymal transition that detaches them from the somite. **Demonstrated** in mouse by the converse experiment, in which ectopic HGF application causes "the lateral portions of the dermomyotomes deepithelialize and the basement membrane disintegrates" with emigration of Pax-3-positive cells ([PMID: 8873773](https://pubmed.ncbi.nlm.nih.gov/8873773/)).
7. Undetached precursors **fail to migrate** along the HGF gradient into the limb bud. **Demonstrated**: in situ hybridisation at E10.5 shows Pax3+ and Met+ cells accumulating in the dermomyotome and absent from homozygous limb buds, reduced in heterozygous limb buds ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)); "In c-met homozygous mutant (-/-) mouse embryos, the limb bud and diaphragm are not colonized by myogenic precursor cells" ([PMID: 7651534](https://pubmed.ncbi.nlm.nih.gov/7651534/)).
8. A precursor shortfall in the limb bud **reduces** the number of myoblasts available to fuse into primary myotubes. **Demonstrated** as a quantitative myofiber deficit. Proliferation and apoptosis at E14.5 are unchanged (Ki67 and TUNEL, n = 3, >150 cells each, chi-square), so primary myogenesis itself is intact.
9. The shortfall **is graded by migration distance**, so the most distal and earliest-forming targets are hit hardest. **Demonstrated**: 93% hand, 55% forelimb, 29% hindlimb, 14% paraspinal, foot not significant (n = 3 per group, two-tailed t-test). Forelimb buds form at E9.0-E9.5 and hindlimb buds at E9.5-E10, which places the forelimb at the point of greatest MET dependence.
10. A second, later deficit **reduces** proliferation of secondary myoblasts: Ki67 labelling falls at E16.5 (p < 0.01, chi-square), matching the "generalized deficit of secondary fibers" of the GRB2-uncoupled mouse. **Demonstrated**.
11. Absent or hypoplastic intrinsic hand muscles (thenar, lumbricals, interossei) and selected forearm muscles (pronator quadratus) **leave** the fingers with unopposed long flexor tone and no intrinsic extension at the metacarpophalangeal joints. **Demonstrated** by MRI in two family 1 subjects and by clinical examination in family 2. Myofibril ultrastructure is normal by transmission electron microscopy, so the muscle that does form is structurally sound.
12. Static finger posture in utero **prevents** formation of the proximal interphalangeal flexion creases, which form only where a joint is actively moved during the first trimester, and **produces** fixed flexion contractures. **Inferred** for the crease step from developmental skin biology; **Demonstrated** as the clinical finding.
13. The contractures **present** at birth as camptodactyly with absent flexion creases and limited forearm supination, stable thereafter. **Demonstrated**.

```dot
digraph DA11 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  v [label="MET c.3701A>G / c.3704A>G\np.Y1234C / p.Y1235C"];
  a [label="No activation-loop\nautophosphorylation"];
  d [label="Y1349 / Y1356\nunphosphorylated"];
  g [label="GRB2, GAB1, PI3K\nnot recruited"];
  t [label="Mutant monomer\ntrans-inhibits WT partner"];
  r [label="Residual MET output\nbelow normal"];
  A [label="Branch A: below\nsurvival threshold"];
  B [label="Branch B: above\nsurvival threshold"];
  L [label="Placenta and liver fail\nembryonic lethality"];
  e [label="Pax3+ precursors fail\nEMT at dermomyotome"];
  m [label="No migration into\nlimb bud"];
  s [label="Reduced secondary\nmyoblast proliferation"];
  f [label="Myofiber deficit graded\nby migration distance"];
  h [label="Absent thenar, lumbricals,\ninterossei, pronator quadratus"];
  p [label="Static finger posture\nin utero"];
  c [label="Camptodactyly, absent creases,\nlimited supination"];
  v -> a -> d -> g -> r;
  t -> r [style=dashed];
  r -> A;
  r -> B;
  A -> L;
  B -> e -> m -> f;
  s -> f;
  f -> h -> p -> c;
}
```

{{figure:plot_1.png|caption=Myofiber loss by anatomical site in heterozygous Met p.Y1232C knock-in newborn mice, the mouse model of DA11. Loss grades from 93% in intrinsic hand muscle through 55% forelimb, 29% hindlimb and 14% paraspinal to no significant loss in intrinsic foot muscle (n = 3 per group, two-tailed t-test).}}

### Molecular pathways

Reactome ContentService returns 19 human pathways containing P08581. The MET-specific set is MET Receptor Activation (R-HSA-6806942), Negative regulation of MET activity (R-HSA-6807004), MET activates RAS signaling (R-HSA-8851805), MET activates PI3K/AKT signaling (R-HSA-8851907), MET activates PTPN11 (R-HSA-8865999), MET activates PTK2 signaling (R-HSA-8874081), MET interacts with TNS proteins (R-HSA-8875513), MET activates RAP1 and RAC1 (R-HSA-8875555), MET receptor recycling (R-HSA-8875656), MET activates STAT3 (R-HSA-8875791) and Drug-mediated inhibition of MET activation (R-HSA-9734091). KEGG places MET in hsa04014 (Ras signaling), hsa04151 (PI3K-Akt) and hsa05200 (pathways in cancer). The DA11 lesion is upstream of the docking site, so all of these branches fall together.

The upstream patterning input is separate and intact in DA11. HGF expression in the forelimb bud is positioned by retinoic acid from Raldh2: "Raldh2(-/-) forelimb buds lack RA and display an anteroproximal shift in expression of Hgf such that its normally separate dorsal and ventral expression domains are joined into a single anterior-proximal domain" ([PMID: 14623241](https://pubmed.ncbi.nlm.nih.gov/14623241/)). Pax3 acts upstream of the migratory program and is not fully coextensive with MET: in splotch mice "lbx1 and c-met are differently affected by the lack of Pax-3", and c-met-positive cells still enter the limb, so "migration of cells from somites to limbs is not entirely dependent on Pax-3" ([PMID: 9622616](https://pubmed.ncbi.nlm.nih.gov/9622616/)).

### Cellular processes

Epithelial-to-mesenchymal transition (GO:0001837), myoblast migration (GO:0051451), muscle cell migration (GO:0014812), positive chemotaxis (GO:0050918), skeletal muscle tissue development (GO:0007519), hepatocyte growth factor receptor signaling pathway (GO:0048012), cell surface receptor protein tyrosine kinase signaling pathway (GO:0007169), peptidyl-tyrosine autophosphorylation (GO:0038083). Cell types: migratory muscle precursor (CL:0020044), myoblast (CL:0000056), somatic muscle myoblast (CL:0008018), myotube (CL:0002372), skeletal muscle fiber (CL:0008002), skeletal muscle satellite cell (CL:0000594).

Apoptosis is not part of the mechanism, since TUNEL labelling at E14.5 is unchanged between genotypes. Cell cycle involvement is restricted to the later secondary myogenesis step (reduced Ki67 at E16.5).

### Protein dysfunction

Loss of catalytic activation, with no evidence of misfolding or aggregation. The receptor reaches the plasma membrane (GO:0005886) and forms the signaling receptor complex (GO:0043235), while hepatocyte growth factor receptor activity (GO:0005008) and protein tyrosine kinase activity (GO:0004714) are lost. Replacing tyrosine with cysteine introduces a free thiol in the activation loop; whether that drives aberrant disulfide formation has not been tested.

### Metabolic, immune, inflammatory and tissue damage mechanisms

<i class="fa-solid fa-circle-xmark"></i> Not involved. DA11 has no metabolic abnormality, no immune component, no autoimmunity, no inflammation, no oxidative stress, no ischemia, no fibrosis and no necrosis. The lesion is a developmental shortfall of muscle tissue. Muscle biopsy of a family 1 lumbrical showed variable fiber size and increased central nuclei against an age- and sex-matched control, with no myofibrillar disorganisation and normal ultrastructure.

### Molecular profiling and advanced technologies

<i class="fa-solid fa-circle-xmark"></i> No transcriptomic, proteomic, metabolomic or lipidomic dataset exists for DA11. No single-cell or spatial transcriptomic study of DA11 tissue has been published. No CRISPR or RNAi screen has targeted the DA11 mechanism. The only genomic structural feature of relevance is the exon 20 location of the orthologous mouse variant and exon 18 of human MET; no structural variant has been implicated.

---

## 7. Anatomical structures affected

**Organ level.** The musculoskeletal system alone. Primary: intrinsic muscles of the hand and selected forearm muscles. Secondary: the interphalangeal joints of the hand, deformed by the resulting fixed posture. No cardiovascular, nervous, digestive, respiratory or endocrine involvement in humans. The diaphragm, anterior tongue and placenta are affected in mouse homozygotes but not in heterozygous mice or in human DA11 patients, which places them below the human threshold.

<i class="fa-solid fa-table"></i> Anatomy, cell and subcellular annotation set resolved against EBI OLS4.

| Level | Structure | Term |
|---|---|---|
| Organ/tissue | intrinsic muscle of manus | UBERON:0014375 |
| Organ/tissue | thenar eminence | UBERON:0017716 |
| Organ/tissue | lumbrical muscle of manus | UBERON:0001501 |
| Organ/tissue | interosseous muscle of manus | UBERON:0001502 |
| Organ/tissue | forelimb zeugopod muscle | UBERON:0004254 |
| Organ/tissue | interphalangeal joint of manus | UBERON:0007722 |
| Organ/tissue | skeletal muscle tissue | UBERON:0001134 |
| Developmental | dermomyotome | UBERON:0004290 |
| Developmental | somite | UBERON:0002329 |
| Developmental | limb bud | UBERON:0004347 |
| Model-organism only | diaphragm | UBERON:0001103 |
| Model-organism only | tongue muscle | UBERON:0000378 |
| Model-organism only | placenta | UBERON:0001987 |
| Cell | migratory muscle precursor | CL:0020044 |
| Cell | myoblast | CL:0000056 |
| Cell | somatic muscle myoblast | CL:0008018 |
| Cell | myotube | CL:0002372 |
| Cell | skeletal muscle fiber | CL:0008002 |
| Cell | skeletal muscle satellite cell | CL:0000594 |
| Subcellular | plasma membrane | GO:0005886 |
| Subcellular | signaling receptor complex | GO:0043235 |
| Subcellular | basolateral plasma membrane | GO:0016323 |

<i class="fa-solid fa-triangle-exclamation"></i> Two lexical gaps appeared during ontology mapping. Pronator quadratus has no specific UBERON term and falls under forelimb zeugopod muscle UBERON:0004254, because an OLS4 search for "pronator quadratus" returns UBERON:0001520 pronator teres, a different muscle. "Receptor complex" resolves ambiguously in OLS4, so GO:0043235 signaling receptor complex is the correct anchor.

**Subcellular localisation of the lesion.** The mutant receptor sits in the plasma membrane of the migratory muscle precursor. No intracellular organelle is involved: no mitochondrial, lysosomal, endoplasmic reticulum or nuclear compartment pathology is reported.

**Lateralization.** Bilateral and broadly symmetric. Family 2 describes bilateral absent flexion creases, bilateral thenar and hypothenar hypotrophy and bilateral forearm hypotrophy. Family 1 MRI in subject IV:7 describes findings on the more affected side, so mild asymmetry occurs within a bilateral pattern.

---

## 8. Temporal development

**Onset.** Congenital (HP:0003577). The lesion acts between approximately E9 and E16 in mouse, corresponding to roughly weeks 4 to 8 of human gestation, when migratory muscle precursors leave the dermomyotome and colonise the limb bud. All clinical features are present at birth.

**Progression.** None. DA11 is a static structural disorder with no disease stages, no progression rate and no end-stage. The course is stable and lifelong. Contractures may appear to worsen relative to a growing skeleton if soft tissue is not stretched, which is a mechanical consequence of growth. The 18-year-old proband of family 2 had the same feature set as at birth.

**Patterns.** No remission, spontaneous or treatment-induced. <i class="fa-solid fa-clock"></i> The critical period is the first trimester window of precursor migration, which closes before any diagnosis is possible. After birth there is no biological target for intervention on the muscle deficit, only orthopaedic and rehabilitative management of its consequences. A conservative rehabilitation cohort found significant improvement in proximal interphalangeal extension in isolated camptodactyly and no significant improvement in children with distal arthrogryposis, and reported that distal arthrogryposis contractures had a higher association with skin and soft tissue deficiency ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)), which is consistent with a fixed structural deficit.

---

## 9. Inheritance and population

**Epidemiology.** <i class="fa-solid fa-circle-xmark"></i> No DA11 prevalence or incidence figure exists. Two families, approximately 10 affected individuals, have been published since 2019. For context on the parent category, EUROCAT recorded 757 arthrogryposis multiplex congenita cases among 8.9 million births in 24 registries from 1980 to 2006, a prevalence of 8.5 per 100,000, or about 1 in 12,000 ([PMID: 22005589](https://pubmed.ncbi.nlm.nih.gov/22005589/)). DA11 is a vanishing fraction of that. Arthrogryposis multiplex congenita in general is estimated at 1 in 3,000 to 5,000 live births ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)).

**Inheritance pattern.** Autosomal dominant (HP:0000006). Family 1 shows transmission across four generations.

**Penetrance.** Complete in family 1, where the variant co-segregated in all affected members and was absent in the unaffected member tested. With two families, a penetrance estimate carries wide uncertainty.

**Expressivity.** Variable between families. The Italian family 2 has more extensive involvement (bilateral thenar and hypothenar hypotrophy, forearm hypotrophy, pterygium-associated camptodactyly in the mother, foot anomalies) than described for family 1, and the mother is more severely affected than her son.

**Genetic anticipation.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. DA11 is not a repeat expansion disorder, and the four-generation pedigree gives no indication of increasing severity.

**Germline mosaicism.** <i class="fa-solid fa-circle-xmark"></i> Not reported. The family 2 mother carries the variant with both her parents negative, which is consistent with a de novo event; parental germline mosaicism was not excluded by deep sequencing.

**Founder effects.** <i class="fa-solid fa-circle-xmark"></i> None. One Chinese family and one Italian family carry different variants at adjacent codons.

**Consanguinity.** <i class="fa-solid fa-circle-xmark"></i> Irrelevant to a dominant condition, and neither family is consanguineous.

**Carrier frequency.** Not a meaningful concept for a dominant disorder. The population frequency of the causal alleles is 6.84e-07 for Y1234C (1 allele in 1,461,814 in gnomAD v4) and zero for Y1235C, so these are effectively private variants.

**Population demographics.** Reported in Han Chinese and Italian families. Male and female affected individuals occur in both pedigrees with no evidence of sex bias, and the mechanism gives no reason to expect one. No geographic clustering. Age distribution is all ages, since the disorder is congenital and non-lethal.

---

## 10. Diagnostics

### Clinical examination

The diagnosis starts from the triad of camptodactyly, absent proximal finger flexion creases and limited forearm pronation and supination, together with palpable absence of the thenar and hypothenar eminences and inability to oppose the thumb.

### Imaging <i class="fa-solid fa-microscope"></i>

MRI of the hand and forearm is the discriminating test. In family 1, MRI showed pronator quadratus aplasia and loss of the fifth-finger lumbrical and interosseous in subject IV:7, and increased epimysial fat with complete bilateral loss of the thenar eminences and loss of the radial lumbricals and interossei in subject IV:8. Plain radiographs of hands and feet were normal, with no bone abnormality. The combination of normal bone with absent specific muscles separates DA11 from skeletal dysplasias and from sarcomeric distal arthrogryposes, where the muscle is present.

### Biopsy and pathology <i class="fa-solid fa-vial"></i>

Lumbrical biopsy in family 1 subject IV:8 showed variable fiber size and increased central nuclei against an age- and sex-matched control. Transmission electron microscopy of mouse gastrocnemius showed normal myofibril ultrastructure. There is no diagnostic histological signature, biopsy is not required, and the finding is non-specific.

### Laboratory tests and biomarkers

<i class="fa-solid fa-circle-xmark"></i> None. No blood, urine or enzyme assay supports the diagnosis. There is no circulating biomarker and no LOINC code specific to DA11. Creatine kinase is not reported as elevated.

### Electrophysiology

<i class="fa-solid fa-circle-xmark"></i> Not reported in either family. Electromyography of a muscle that is absent would be uninformative, and nerve conduction is normal by expectation since the lesion is myogenic and developmental. EMG retains a role in excluding neurogenic causes of distal contractures, where small-amplitude short-duration motor unit potentials can arise from neuromuscular junction disorders as well as myopathy ([PMID: 24862941](https://pubmed.ncbi.nlm.nih.gov/24862941/)).

### Genetic testing <i class="fa-solid fa-dna"></i>

Molecular confirmation is the only definitive test. Both published families were solved by exome sequencing: whole-exome in family 1 (4 affected, 1 unaffected; 5,350 shared variants filtered to 2 candidates) and clinical exome in family 2 (read depths 215x and 232x).

| Method | Utility for DA11 |
|---|---|
| Whole exome sequencing | <i class="fa-solid fa-circle-check"></i> First line. Both families solved this way. Covers the full distal arthrogryposis differential in one test |
| Whole genome sequencing | Second line. Short-read genome sequencing solved 65 of 286 previously undiagnosed neuromuscular cases (22.7%), with structural variants accounting for 11 of 65, including a large in-frame TTN deletion causing distal arthrogryposis ([PMID: 43019141](https://pubmed.ncbi.nlm.nih.gov/43019141/)) |
| Arthrogryposis gene panel | <i class="fa-solid fa-triangle-exclamation"></i> Only if MET is on the panel. MET is a 2019 addition and is absent from older panels, which is the main reason DA11 would be missed |
| Single gene MET testing | Appropriate for cascade testing of relatives once a familial variant is known |
| Chromosomal microarray | <i class="fa-solid fa-circle-xmark"></i> No role. No copy number variant causes DA11 |
| Karyotype, FISH | <i class="fa-solid fa-circle-xmark"></i> No role |
| Mitochondrial DNA testing | <i class="fa-solid fa-circle-xmark"></i> No role |
| Repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> No role |

Exome re-analysis has practical value given how recently MET was added. A MYL11 case remained unsolved on first exome and was resolved on re-analysis seven years later ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)).

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> No role established. RNA sequencing is useful for splice-altering variants and MET has no DA11 splice variant reported. No proteomic, metabolomic, epigenomic or liquid biopsy test applies.

### Clinical criteria and differential diagnosis

There are no society guidelines or standardised diagnostic criteria for DA11. The practical criteria are the clinical triad plus a pathogenic MET activation-loop variant.

{{figure:plot_3.png|caption=Functional classification of the 16 gene-solved distal arthrogryposis subtypes. Nine are sarcomeric, three are PIEZO2 mechanosensation, one is ECEL1 peripheral nerve, two are extracellular matrix, and MET (DA11, in red) is the only subtype in which the muscle fails to be built.}}

<i class="fa-solid fa-table"></i> Differential diagnosis across the gene-solved subtypes of MONDO:0019942.

| Functional class | Genes (subtypes) | Distinguishing feature from DA11 |
|---|---|---|
| Sarcomeric / contractile | TPM2 (DA1A, OMIM:108120), MYBPC1 (DA1B, 614335), MYL11 (DA1C, 619110), MYH3 (DA2A 193700, DA2B3 618436, DA8 178110), TNNI2 (DA2B1 601680), TNNT3 (DA2B2 618435), MYH8 (DA7 158300) | Muscle is present on MRI and contracts abnormally. Facial dysmorphism common in MYH3. MYBPC1 adds congenital tremor ([PMID: 42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/), [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)) |
| Mechanosensation / proprioception | PIEZO2 (DA3 Gordon 114300, DA5 108145, DAIPT 617146) | Impaired proprioception and touch, ophthalmoplegia and ptosis in DA5, scoliosis, hip dislocation, laryngomalacia and respiratory involvement in biallelic cases ([PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)) |
| Peripheral nerve / NMJ | ECEL1 (DA5D, 615065) | Neurogenic pattern, ptosis |
| Extracellular matrix | FBN2 (DA9 contractural arachnodactyly, 121050), ADAMTS15 (DA12, 620545) | Arachnodactyly, crumpled ears, tall habitus in FBN2 |
| Muscle precursor migration | <i class="fa-solid fa-circle-check"></i> MET (DA11, 620019) | Muscle is absent on MRI (thenar, lumbricals, interossei, pronator quadratus). Normal cognition, normal axial muscle, normal bone |

DA2E (OMIM:121070), DA4 (609128) and DA10 (187370) have no gene assigned in HPO. Beyond the distal arthrogryposes, exclusions include amyoplasia, fetal akinesia deformation sequence, congenital Zika syndrome, maternal myasthenia gravis, SYNE1-related motor neuron disease with distal contractures ([PMID: 42464213](https://pubmed.ncbi.nlm.nih.gov/42464213/)), AFF3 KINSSHIP syndrome where arthrogryposis accompanies CNS involvement ([PMID: 42499216](https://pubmed.ncbi.nlm.nih.gov/42499216/)), and prenatal-onset recessive titinopathy, where 45.8% of 96 prenatal cases had arthrogryposis with high perinatal mortality ([PMID: 42279589](https://pubmed.ncbi.nlm.nih.gov/42279589/)). Normal cognition, normal respiratory function, isolated upper-limb distribution and absent rather than dysfunctional muscle separate DA11 from all of these.

### Screening

<i class="fa-solid fa-circle-xmark"></i> No newborn screening and no carrier screening is applicable. Cascade testing of at-risk relatives by single-site Sanger sequencing is appropriate once a familial variant is identified. Prenatal detection of upper limb anomalies by ultrasound is possible and insensitive: of 426 patients with anomalies visible at birth whose mothers had at least one prenatal scan, the scan detected the anomaly in 49 (12%), with congenital contractures including distal arthrogryposis among the phenotypes with the highest detection rates ([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)).

---

## 11. Outcome and prognosis

**Survival and mortality.** Normal life expectancy. No DA11-attributable death has been reported. The four-generation Chinese pedigree includes affected adults across generations, and the Italian proband was 18 years old at report with an affected mother. Mortality and survival rates are not applicable. This separates DA11 sharply from arthrogryposis multiplex congenita in general, where perinatal mortality was 32% across 757 EUROCAT cases and 23% of liveborn infants with known first-week status died within the first week ([PMID: 22005589](https://pubmed.ncbi.nlm.nih.gov/22005589/)). That mortality is driven by the 51% of cases with other major malformations and the 12% with syndromes or chromosomal anomalies, categories to which DA11 does not belong.

**Morbidity and function.** Morbidity is confined to hand and forearm function: loss of thumb opposition, precision pinch and independent metacarpophalangeal extension, plus restricted supination. Gross strength, walking, breathing, feeding and cognition are unaffected. No ICF-coded disability data and no EQ-5D, SF-36 or PROMIS measurement exists for DA11.

**Complications.** <i class="fa-solid fa-triangle-exclamation"></i> Anaesthetic risk is relevant because affected individuals undergo repeated hand surgery. A review of 45 patients with arthrogryposis multiplex congenita (264 anaesthetics) and 16 patients with distal arthrogryposis syndromes (105 anaesthetics) found no increase in intraoperative hyperthermia or hypermetabolic events, with the AMC group showing greater difficulty with intravenous access ([PMID: 28099287](https://pubmed.ncbi.nlm.nih.gov/28099287/)). The distal arthrogryposis group, which is the relevant comparator for DA11, carried the lesser burden.

Scoliosis deserves monitoring on category grounds: across 146 patients at a single AMC clinic, scoliosis prevalence in the distal arthrogryposis subgroup was 47% in children and 78% in adults, with greater Cobb angles and more underlying spinal anomalies than in amyoplasia ([PMID: 42161899](https://pubmed.ncbi.nlm.nih.gov/42161899/)). <i class="fa-solid fa-circle-question"></i> Neither published DA11 family reports spinal involvement, and the mouse shows only 14% paraspinal myofiber loss in the heterozygote, so whether this generic distal arthrogryposis risk applies to DA11 is untested.

**Recovery potential.** The muscle deficit is permanent. Function improves only through surgical repositioning, tendon transfer from available donors and therapy. Conservative stretching alone gave no significant improvement in distal arthrogryposis in the one cohort that measured it ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)).

**Prognostic factors and biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None established. Reasoning from the mechanism, the amount of residual intrinsic hand muscle on MRI should predict both baseline function and the availability of donor muscle for transfer, which makes it the natural candidate prognostic measure. This has not been tested.

---

## 12. Treatment

Management is entirely orthopaedic and rehabilitative. <i class="fa-solid fa-circle-xmark"></i> There is no disease-modifying therapy and no realistic prospect of one, because the window during which MET signalling builds the muscle closes in the first trimester, long before any diagnosis.

<i class="fa-solid fa-table"></i> Interventions with NCIT terms.

| Intervention | NCIT | Evidence and notes |
|---|---|---|
| Occupational therapy, splinting, serial stretching | NCIT:C121351 | First line from birth. In 95 children with camptodactyly or distal arthrogryposis, conservative treatment significantly improved PIP extension in camptodactyly and not in distal arthrogryposis ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)) |
| Physical therapy | NCIT:C15302 | Maintains passive range and prevents secondary soft tissue shortening with growth |
| Hand surgery | NCIT:C105698 | Soft tissue release, first web deepening, volar resurfacing, tendon transfer, metacarpophalangeal stabilisation |
| Surgical procedure, general | NCIT:C15329 | |
| Genetic counselling | NCIT:C15240 | 50% recurrence risk per pregnancy |
| Botulinum toxin | NCIT:C163032 | <i class="fa-solid fa-circle-question"></i> No DA11 evidence. Mechanistically questionable, since the deformity comes from absent intrinsic muscle and chemodenervation of the long flexors has not been studied here |
| Pharmacotherapy | n/a | <i class="fa-solid fa-circle-xmark"></i> None exists |

**Upper limb surgical evidence.** A PRISMA systematic review of 32 studies covering 412 patients and 589 upper limb procedures in arthrogryposis multiplex congenita found that posterior elbow release improved passive elbow flexion and hand-to-mouth reach, muscle transfers (latissimus dorsi, pectoralis major, Steindler flexorplasty, selective triceps transfer) restored active elbow flexion in selected patients with adequate passive motion and donor strength, distal humeral external rotation osteotomy improved hand orientation, carpal wedge osteotomy corrected rigid wrist flexion, and thumb-in-palm deformity responded best to first web reconstruction with metacarpophalangeal stabilisation ([PMID: 42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/)). <i class="fa-solid fa-triangle-exclamation"></i> That evidence base is dominated by amyoplasia and is retrospective. The review's conclusion that outcomes depend heavily on donor muscle quality and reconstructive selection is the direct constraint in DA11, where the intrinsic donors are the muscles that are missing.

A technique applicable to the DA11 thumb pairs a radially-based index finger stiletto flap with growth-preserving metacarpophalangeal chondrodesis, with release of the adductor pollicis and first dorsal interosseous ([PMID: 42978103](https://pubmed.ncbi.nlm.nih.gov/42978103/)). Lower limb procedures reported for arthrogryposis (femoral anterior distal hemiepiphysiodesis for knee flexion contracture, [PMID: 42515838](https://pubmed.ncbi.nlm.nih.gov/42515838/); posterior knee release with femoral shortening after failed distal femoral extension osteotomy, [PMID: 42825524](https://pubmed.ncbi.nlm.nih.gov/42825524/)) do not apply to DA11, which has no knee involvement.

**Advanced therapeutics.** <i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy, RNA therapy, targeted therapy or immunotherapy exists or is in development for DA11.

**Pharmacogenomics.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. PharmGKB holds no DA11 entry.

<i class="fa-solid fa-circle-xmark"></i> **MET-targeted oncology drugs are contraindicated in concept.** Crizotinib, capmatinib, tepotinib and savolitinib inhibit MET. DA11 is a loss-of-function state, so a MET inhibitor would reduce the residual signal further, with no benefit possible once the developmental window has closed. The relevant Reactome pathway, Drug-mediated inhibition of MET activation (R-HSA-9734091), describes exactly the wrong direction of intervention here.

**Experimental treatments.** ClinicalTrials.gov API v2 returns 4 studies for the condition "distal arthrogryposis", of which the only interventional-adjacent one is NCT01144741, a terminated Freeman-Sheldon outcomes survey, and 0 studies for "arthrogryposis AND MET gene".

**Treatment algorithm.** Splinting and occupational therapy from birth. MRI of the hand and forearm to map which muscles exist, which confirms the diagnosis and identifies donor tendons. Staged hand surgery timed to growth: first web release and thumb stabilisation for thumb-in-palm, soft tissue release and tendon transfer for the interphalangeal contractures where a donor is available. Genetic counselling for the family. Lifelong therapy to maintain the surgical gain.

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-xmark"></i> Not possible. The cause is a germline variant acting in the first trimester. There is no modifiable risk factor, no vaccine, no behavioural intervention, no prophylactic medication and no environmental intervention.

**Secondary prevention.** Early detection has no effect on the muscle deficit, which is complete at birth. Early splinting and therapy limit secondary soft tissue shortening as the hand grows, which is the only sense in which early intervention changes outcome.

**Tertiary prevention.** Maintaining passive range to prevent fixed contracture worsening with growth, orthoses to hold surgical correction, and spinal examination with frontal and sagittal radiographs during childhood, which has been recommended across all arthrogryposis subgroups given 46% scoliosis prevalence in children and 78% in adults ([PMID: 42161899](https://pubmed.ncbi.nlm.nih.gov/42161899/)).

**Genetic screening and reproductive options.** Once a familial MET variant is known, preimplantation genetic testing for monogenic disorders and prenatal diagnosis by chorionic villus sampling or amniocentesis are technically straightforward single-site tests. <i class="fa-solid fa-circle-xmark"></i> Population carrier screening is not applicable to a dominant disorder with private variants.

**Counselling.** Autosomal dominant with 50% recurrence risk per pregnancy for an affected parent. Penetrance appears complete in the one multigenerational pedigree, so an at-risk individual who is clinically unaffected is unlikely to carry the variant, with the caveat that the evidence base for that statement is one family. Expressivity varies, so an affected child may be more or less severely affected than the parent, as in family 2 where the mother was more severely affected than her son. Prognosis counselling can be reassuring on lifespan, cognition, mobility and respiratory function.

**Public health interventions.** <i class="fa-solid fa-circle-xmark"></i> Not applicable.

---

## 14. Other species and natural disease

**Orthologues.** NCBI Datasets reports MET orthologues across 881 species.

| Species | NCBI Taxon | Gene ID |
|---|---|---|
| *Mus musculus* | 10090 | 17295 |
| *Rattus norvegicus* | 10116 | 24553 |
| *Danio rerio* | 7955 | 100150664 |
| *Gallus gallus* | 9031 | 396134 |
| *Canis lupus familiaris* | 9615 | 403438 |
| *Bos taurus* | 9913 | 280855 |
| *Sus scrofa* | 9823 | 654328 |
| *Ovis aries* | 9940 | 443076 |
| *Oryctolagus cuniculus* | 9986 | 100126565 |
| *Felis catus* | 9685 | 493669 |
| *Macaca mulatta* | 9544 | 704562 |
| *Pan troglodytes* | 9598 | 463671 |
| *Xenopus tropicalis* | 8364 | 100485823 |

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None. The OMIA API returns HTTP 404 for both MET phene and gene queries, and no naturally occurring MET-driven arthrogryposis has been described in any domestic or wild species. No VBO breed is associated. All MET animal disease models are engineered.

This negative result is informative in itself. Homozygous Met loss is embryonic lethal in mouse, and heterozygous MET activation-loop alleles impair limb and fin muscle in every species tested, so a naturally segregating allele of this class would be selected against in livestock and companion animals before reaching registry attention. DA11 is expected to remain a human condition arising from de novo events and small pedigrees.

**Veterinary relevance.** <i class="fa-solid fa-circle-xmark"></i> None.

**Comparative pathology and conservation.** The MET requirement in migratory muscle precursors is conserved from teleost fin to human hand. In zebrafish, CRISPR/Cas9 mutation of *met* produced severe loss of migratory-muscle-precursor-derived musculature of the paired appendages: "The mutation resulted in a reduced muscle fibre number, in particular in the pectoral abductor, and in a disturbed pectoral fin function", and the authors concluded that "the role of met in MMP function and appendicular myogenesis is conserved within vertebrates" ([PMID: 31287821](https://pubmed.ncbi.nlm.nih.gov/31287821/)). Head muscle and oesophageal striated muscle were scored normal in the same study. In mouse, "the limb bud and diaphragm are not colonized by myogenic precursor cells and, as a consequence, skeletal muscles of the limb and diaphragm do not form. In contrast, development of the axial skeletal muscles proceeds in the absence of c-met signalling" ([PMID: 7651534](https://pubmed.ncbi.nlm.nih.gov/7651534/)).

{{figure:plot_2.png|caption=Cross-species map of which muscle groups MET loss removes and which it spares. Muscles built by migratory precursors (limb and fin, intrinsic hand, diaphragm, anterior tongue) are absent or reduced in human DA11, mouse Met Y1232C and zebrafish met mutants. Muscles formed by direct dermomyotome outgrowth (axial, paraspinal, head, branchiomeric) are normal in all three species.}}

**Transmission.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. DA11 is a germline genetic condition with no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

### Mouse

<i class="fa-solid fa-dna"></i> **Knock-in model of the human variant.** Zhou et al. generated a CRISPR/Cas9 knock-in of Met c.3695A>G p.Y1232C in exon 20 on chromosome 6, orthologous to human p.Y1234C, using gRNA 5'-GCTTGGCACCCGTCTTGTTGTGG-3' ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)).

| Genotype | Outcome |
|---|---|
| Homozygous | Embryonic lethal. Ratio falls from E14.5, no embryo recovered past E16.5. Complete absence of muscle derived from migratory precursors (limb, anterior tongue, diaphragm); paraspinal and intercostal muscle unaffected |
| Heterozygous P0 | Viable, smaller than wild type (p < 0.05, WT n = 4 against het n = 5). Myofiber loss: hand 93%, forelimb 55%, hindlimb 29%, paraspinal 14%, foot not significant (n = 3 per group). Normal myofibril ultrastructure by TEM. Ki67 and TUNEL unchanged at E14.5; Ki67 reduced at E16.5 (p < 0.01) |

**Phenotype recapitulation.** <i class="fa-solid fa-circle-check"></i> The heterozygote recapitulates the human disease in the dimension that matters: a graded, distal-predominant, upper-limb-worst loss of myofibers in a structurally normal muscle, with intact primary myogenesis and a later secondary myogenesis deficit. <i class="fa-solid fa-triangle-exclamation"></i> Limitations: mice are quadrupedal and have no thumb opposition or supination to lose, so the characteristic human functional deficits have no mouse readout; flexion creases cannot be scored; the mouse was examined at P0 with no adult functional or behavioural assessment reported; the 93% hand loss is more severe than the partial human intrinsic muscle loss seen on MRI.

**Other mouse alleles.** Alliance of Genome Resources returns 73 phenotype annotations for mouse *Met* (MGI:96969), including abnormal muscle precursor cell migration ([PMID: 7651534](https://pubmed.ncbi.nlm.nih.gov/7651534/), [PMID: 12388344](https://pubmed.ncbi.nlm.nih.gov/12388344/)), abnormal myoblast migration ([PMID: 11430831](https://pubmed.ncbi.nlm.nih.gov/11430831/)), hypaxial muscle hypoplasia, abnormal intrinsic tongue muscle morphology and decreased tongue size, abnormal diaphragm development with thin diaphragm muscle and diaphragmatic hernia, decreased skeletal muscle mass, lethality throughout fetal growth with complete penetrance, and abnormal placenta development. <i class="fa-solid fa-circle-check"></i> No mouse annotation reports loss of axial or branchiomeric muscle, which matches the human sparing pattern.

The docking-site allelic series of Maina et al. defines the dose-response ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)). Mutating both C-terminal tyrosines phenocopies the null and kills the embryo. Disrupting only the GRB2 consensus allows development to term with normal placenta and liver and a striking limb muscle reduction with a generalised secondary fiber deficit.

{{figure:plot_5.png|caption=Dose-response ladder relating residual MET signalling to limb muscle loss and survival across genotypes. Below the lower threshold (Met null, Y1232C homozygote, docking double mutant) placenta and liver fail and the embryo dies. Above it (GRB2-uncoupled allele, Y1232C heterozygote, human DA11 heterozygote) the animal survives with limb muscle short of precursors and short of secondary fibers.}}

### Zebrafish

Alliance returns 77 phenotype annotations for zebrafish *met* (ZFIN:ZDB-GENE-041014-1). The CRISPR/Cas9 mutant shows migratory muscle precursor decreased amount, decreased pectoral fin abductor and adductor muscle, decreased fin bud *met* expression, and disturbed pectoral fin function, with head muscle and oesophageal striated muscle scored normal ([PMID: 31287821](https://pubmed.ncbi.nlm.nih.gov/31287821/)). The zebrafish model establishes conservation and gives a live-imaging platform for precursor migration that the mouse cannot match. It is a gene knockout, so it does not model a human kinase-dead missense allele.

### Other systems

- **In vitro.** FLAG-tagged MET p.Y1234C in 293T cells with 10 ng/ml rhHGF stimulation is the only cellular assay reported, and it establishes the biochemical loss of activation (n = 3, [PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)).
- **Rat.** <i class="fa-solid fa-circle-xmark"></i> No RGD arthrogryposis model for *Met*.
- **Invertebrates.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. *Drosophila* and *C. elegans* have no MET orthologue and no migratory limb muscle precursor equivalent.
- **IMPC.** No DA11-relevant *Met* line reported in the pipeline data reviewed.
- **iPSC, organoid, induced models.** <i class="fa-solid fa-circle-xmark"></i> None exists for DA11. A patient-derived iPSC line differentiated toward migratory muscle precursors is the missing system.

**Resources.** MGI:96969 (mouse *Met*), ZFIN:ZDB-GENE-041014-1 (zebrafish *met*), Alliance of Genome Resources, IMSR and MMRRC for strain availability. The Zhou knock-in line is not reported as deposited in a public repository.

---

## Mechanistic model and interpretation

The whole disease follows from one quantity: how much HGF-induced MET signal reaches a Pax3-positive cell at the lateral edge of the dermomyotome, and how far that cell then has to travel.

<i class="fa-solid fa-table"></i> Two thresholds of MET signalling, read across the allelic series.

| Genotype | Residual MET output | Placenta and liver | Limb muscle | Survival |
|---|---|---|---|---|
| Met null ([PMID: 7651534](https://pubmed.ncbi.nlm.nih.gov/7651534/)) | none | fail | absent | lethal |
| Met Y1232C homozygote ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)) | none | fail | absent | lethal from E14.5 |
| Docking double mutant Y1349/Y1356 ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)) | none through docking site | fail | absent | lethal |
| GRB2-uncoupled allele ([PMID: 8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/)) | partial | normal | strikingly reduced, secondary fiber deficit | survives to term |
| Met Y1232C heterozygote ([PMID: 30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/)) | partial | normal | 93% hand to 14% paraspinal loss | viable |
| Human MET Y1234C/Y1235C heterozygote | partial | normal | intrinsic hand and selected forearm muscle absent | normal lifespan |
| Wild type | full | normal | normal | normal |

Below the lower threshold the placenta and liver fail and the embryo dies, so no human with two such alleles would be born. Above it the placenta and liver are built and the deficit is restricted to muscle. The GRB2 experiment names which branch carries the muscle phenotype, since uncoupling GRB2 alone reproduces the muscle-only end of the series. Y1234C abolishes phosphorylation of Y1349 and Y1356, which cuts the GRB2 wire among others, so a single human allele lands in exactly that band.

Within the muscle-only band, the gradient of loss is a gradient of migration distance crossed with developmental timing. Intrinsic hand muscle precursors make the longest journey and arrive last, and forelimb buds form at E9.0-E9.5, half a day before hindlimb buds, placing them at the point of maximal MET dependence. That gives the ordering 93% hand, 55% forelimb, 29% hindlimb, 14% paraspinal, foot unaffected, and it gives the human picture of an upper-limb-predominant distal arthrogryposis with absent thenar eminence, lumbricals, interossei and pronator quadratus.

The absent flexion creases close the chain. Creases form where a joint is actively flexed in utero during the first trimester. A finger with no lumbricals and no interossei is held in static flexion by the long flexors, which produces camptodactyly and leaves no crease. Each clinical sign maps onto a specific missing muscle, which is why hand MRI is the discriminating investigation and why the DA11 differential separates on one question: is the muscle absent, or present and dysfunctional?

The cancer data provide the independent cross-check on direction of effect. If the DA11 variants raised MET activity, they would appear in tumours, where MET gain of function is strongly selected. They appear zero times in 255 somatic mutations, while 55 events cluster at the exon 14 Tyr1003 degron that controls CBL-mediated degradation and three sit at Tyr1230, the residue whose substitution confers resistance to type I MET inhibitors while preserving kinase activity. Tyr1234Cys and Tyr1235Cys are never selected because they destroy the activity a tumour needs. This predicts no increased cancer risk in DA11 carriers, consistent with no malignancy reported in a four-generation pedigree, and it rules out MET inhibitors as a therapeutic idea.

---

## Evidence base

<i class="fa-solid fa-book-open"></i> Core papers, with how each supports or constrains the model. Evidence type is marked as human clinical (HC), model organism (MO), in vitro (IV) or computational and database (CD).

| PMID | Paper | Type | Contribution |
|---|---|---|---|
| [30777867](https://pubmed.ncbi.nlm.nih.gov/30777867/) | *MET mutation causes muscular dysplasia and arthrogryposis* (Zhou et al. 2019, EMBO Mol Med 11:e9709) | HC, MO, IV | The index family, the knock-in mouse and the biochemistry. "By using whole-exome sequencing, we confirmed MET p.Y1234C mutation to be responsible for arthrogryposis in this pedigree." "MET p.Y1234C mutation caused the failure of activation of MET tyrosine kinase." "The phenotypes of homozygous mice included embryonic lethality and complete loss of muscles that originated from migratory precursors." "Defective migration of muscle progenitor cells and impaired proliferation of secondary myoblasts were proven to be responsible for the skeletal muscle dysplasia of mutant mice." |
| [38429387](https://pubmed.ncbi.nlm.nih.gov/38429387/) | *MET is a new confirmed gene responsible for familial distal arthrogryposis* (Maffeo et al. 2024, EMBO Mol Med 16:720-722) | HC | The second family, which establishes gene-disease validity. "F. Mari and colleagues report a second two-generation family with distal arthrogryposis caused by a mutation in MET tyrosine kinase." Extends the allelic series to the adjacent codon and adds the lower-limb findings of uncertain attribution |
| [7651534](https://pubmed.ncbi.nlm.nih.gov/7651534/) | *Essential role for the c-met receptor in the migration of myogenic precursor cells into the limb bud* (Bladt et al. 1995) | MO | The affected-against-spared split. "the limb bud and diaphragm are not colonized by myogenic precursor cells and, as a consequence, skeletal muscles of the limb and diaphragm do not form. In contrast, development of the axial skeletal muscles proceeds in the absence of c-met signalling" |
| [8898205](https://pubmed.ncbi.nlm.nih.gov/8898205/) | *Uncoupling of Grb2 from the Met receptor in vivo reveals complex roles in muscle development* (Maina et al. 1996) | MO | The two thresholds and the GRB2 branch. "Mutation of both residues in the mouse genome caused embryonal death, with placenta, liver, and limb muscle defects, mimicking the phenotype of met null mutants." "disrupting the consensus for Grb2 binding allowed development to proceed to term without affecting placenta and liver but caused a striking reduction in limb muscle coupled to a generalized deficit of secondary fibers." "the requirements for Met signaling vary depending on the tissue and reveal a novel role for HGF/ Met in late myogenesis" |
| [31287821](https://pubmed.ncbi.nlm.nih.gov/31287821/) | *The zebrafish HGF receptor met controls migration of myogenic progenitor cells in appendicular development* | MO | Cross-species conservation. "we used Crispr/Cas9 to mutate the zebrafish met gene and found that the MMP derived musculature of the paired appendages was severely affected. The mutation resulted in a reduced muscle fibre number, in particular in the pectoral abductor, and in a disturbed pectoral fin function." "This indicates that the role of met in MMP function and appendicular myogenesis is conserved within vertebrates" |
| [8873773](https://pubmed.ncbi.nlm.nih.gov/8873773/) | *Scatter factor/hepatocyte growth factor (SF/HGF) induces emigration of myogenic cells at interlimb level in vivo* | MO | The converse experiment establishing that HGF-MET drives delamination. "the lateral portions of the dermomyotomes deepithelialize and the basement membrane disintegrates" |
| [9622616](https://pubmed.ncbi.nlm.nih.gov/9622616/) | *Pax-3 is necessary but not sufficient for lbx1 expression in myogenic precursor cells of the limb* | MO | Places MET relative to Pax3. "lbx1 and c-met are differently affected by the lack of Pax-3"; "migration of cells from somites to limbs is not entirely dependent on Pax-3" |
| [14623241](https://pubmed.ncbi.nlm.nih.gov/14623241/) | *Patterning of forelimb bud myogenic precursor cells requires retinoic acid signaling initiated by Raldh2* | MO | The upstream patterning of the HGF gradient, intact in DA11. "Raldh2(-/-) forelimb buds lack RA and display an anteroproximal shift in expression of Hgf" |
| [8631159](https://pubmed.ncbi.nlm.nih.gov/8631159/) | *Co-expression of the HGF/SF and c-met genes during early mouse embryogenesis* | MO | Expression timing: "a second and distinct pattern of expression, characterized by the presence of the ligand in mesenchymal tissues and the receptor in the surrounding ectoderm, is seen in the bronchial arches and in the limb buds" |
| [12455628](https://pubmed.ncbi.nlm.nih.gov/12455628/) | *Limb muscle development* (review) | MO | Frames the step the DA11 variant blocks: "As a prerequisite for migration, precursor cells have to de-epithelialize as a result of interactions between SF/HGF and its receptor c-met" |
| [22005589](https://pubmed.ncbi.nlm.nih.gov/22005589/) | *Arthrogryposis multiplexa congenita: an epidemiologic study of nearly 9 million births in 24 EUROCAT registers* | HC | Category-level epidemiology: 757 cases, 8.5 per 100,000, perinatal mortality 32%, and no association with maternal illness or medication |
| [28099287](https://pubmed.ncbi.nlm.nih.gov/28099287/) | *Anesthetic Outcomes of Children With Arthrogryposis Syndromes: No Evidence of Hyperthermia* | HC | 45 AMC and 16 distal arthrogryposis patients, 369 anaesthetics. No increase in hyperthermia or hypermetabolic events |
| [42161899](https://pubmed.ncbi.nlm.nih.gov/42161899/) | *Spinal Involvement in a Pediatric and Adult Cohort of Patients With Arthrogryposis Multiplex Congenita* | HC | Scoliosis in the distal arthrogryposis subgroup: 47% of children, 78% of adults, 146 patients analysed |
| [42313045](https://pubmed.ncbi.nlm.nih.gov/42313045/) | *Upper Limb Reconstruction in Arthrogryposis Multiplex Congenita: A Systematic Review* | HC | 32 studies, 412 patients, 589 procedures. Donor muscle quality governs outcome, which is the constraint in DA11 |
| [42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/) | *Comparing outcomes of conservative rehabilitation protocols for camptodactyly in pediatric patients* | HC | 95 children. Conservative treatment improved PIP extension in camptodactyly and not in distal arthrogryposis, consistent with a fixed structural deficit |
| [42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/) | *Beyond distal arthrogryposis: refining the phenotypic landscape of PIEZO2-related disorders* | HC | 42 molecularly confirmed patients. Defines the PIEZO2 arm of the differential |
| [42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/) | *Time of diagnosis of congenital upper limb anomalies* | HC | 703 patients. Prenatal ultrasound detected 12% of anomalies visible at birth, with congenital contractures among the better-detected phenotypes |
| [43019141](https://pubmed.ncbi.nlm.nih.gov/43019141/) | *The hidden burden of structural variants in neurodegenerative and neuromuscular disorders* | HC | 65 of 286 undiagnosed cases solved by genome sequencing, structural variants in 11 of 65, supporting genome sequencing as second line |
| [42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/) | *Phenotypic Evolution in a Boy with MYL11-Related Distal Arthrogryposis Type 1C* | HC | Exome re-analysis after 7 years solved a previously negative case, relevant because MET post-dates older panels |
| [42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/) | *Arthrogryposis Multiplex Congenita: Comprehensive Review from a Neuromuscular Standpoint* | HC | Category framing: AMC affects 1 in 3,000-5,000 live births, with fetal akinesia as the shared final pathway |

Databases queried directly during the investigation: EBI OLS4 (MONDO, HPO, UBERON, CL, GO), the HPO annotation API, Alliance of Genome Resources (73 mouse and 77 zebrafish *Met*/*met* annotations), cBioPortal (255 somatic MET mutations across MSK-IMPACT 2017 and TCGA PanCancer Atlas 2018), gnomAD v4, ClinVar, MedGen, NCBI Gene and Datasets v2alpha (881 MET orthologues), Reactome ContentService (19 pathways for P08581), UniProt P08581, ClinicalTrials.gov API v2, NLM MeSH, and OMIA (HTTP 404). <i class="fa-solid fa-database"></i> These are CD-class evidence and are reported as queries with their returned counts.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Two families is the governing limitation.** Approximately 10 affected individuals across one Chinese and one Italian pedigree, published in 2019 and 2024, carry every human claim in this report. Penetrance, expressivity, sex ratio, prevalence, quality of life and prognosis are all stated from that base. A third family with a different variant could change the phenotypic definition.

<i class="fa-solid fa-triangle-exclamation"></i> **The dominant-negative step is inferred.** Trans-inhibition of wild-type MET by a kinase-dead partner within a ligand-induced dimer explains why a heterozygous missense allele produces disease while MET haploinsufficiency does not. No co-expression experiment has been reported, and the alternative explanations have not been excluded.

<i class="fa-solid fa-triangle-exclamation"></i> **Four of the nine curated HPO terms are suspect.** Talipes equinovarus, rocker bottom foot, metatarsus adductus and calcaneovalgus deformity appear to come from the generic distal arthrogryposis template. Family 1 reports no lower-limb involvement, family 2 reports pes cavus and overriding toes with the authors' own caution that these may have a separate cause, and the mouse knock-in shows no significant foot myofiber loss. Knowledge bases ingesting the HPO set uncritically will overstate foot involvement.

<i class="fa-solid fa-triangle-exclamation"></i> **The mouse heterozygote is more severe than the human.** 93% myofiber loss in intrinsic hand muscle exceeds the partial loss visible on human MRI. Mouse paw anatomy, strain background and the P0 timepoint all differ from the human comparison.

<i class="fa-solid fa-circle-xmark"></i> **Genuinely absent across all queried resources:** Orphanet code, DA11-specific MeSH descriptor, OMIA entry in any species, VBO breed, modifier gene, methylation or chromatin study, transcriptomic, proteomic, metabolomic or lipidomic profile, single-cell or spatial dataset, CRISPR screen, chromosomal abnormality, environmental or infectious risk factor, protective factor, gene-environment interaction, biomarker, prognostic model, quality of life measurement, natural history study, patient registry, clinical trial (0 for MET plus arthrogryposis, 4 for distal arthrogryposis overall), and any disease-modifying therapy.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Does the scoliosis risk observed across distal arthrogryposis subgroups (47% of children, 78% of adults) apply to DA11, given only 14% paraspinal myofiber loss in the mouse heterozygote? Does variant position within the activation loop grade severity, which would need a third family to test? Does the free thiol introduced by the tyrosine-to-cysteine substitution drive aberrant disulfide bonding on top of the loss of phosphoacceptor? Are there unsolved distal arthrogryposis patients carrying MET variants who were tested on panels predating 2019?

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Test trans-inhibition directly.** Co-express FLAG-tagged wild-type MET with HA-tagged MET Y1234C at defined ratios in 293T cells, stimulate with 10 ng/ml rhHGF, and measure phosphorylation of the wild-type receptor by tag-specific immunoprecipitation. A dose-dependent fall in wild-type pY1349/pY1356 as the mutant fraction rises would establish the dominant-negative step that the current model infers. Compare against a MET-null background reconstituted with wild-type alone to separate trans-inhibition from simple dosage.

<i class="fa-solid fa-dna"></i> **Targeted MET analysis in unsolved distal arthrogryposis cohorts.** MET was added to the arthrogryposis gene list in 2019 and is missing from older panels. Re-analyse exome and genome data from genetically unsolved distal arthrogryposis patients for MET coding variants, prioritising those with upper-limb-predominant disease, absent flexion creases and thenar hypoplasia. The MYL11 case solved on re-analysis seven years after a negative exome ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)) shows the yield available from re-interrogation.

<i class="fa-solid fa-microscope"></i> **Hand MRI as a prospective triage test.** Score intrinsic hand muscle presence (thenar, hypothenar, lumbricals, interossei) and pronator quadratus in a consecutive distal arthrogryposis cohort before genetic results are known, then test whether absent muscle predicts a MET result and present-but-abnormal muscle predicts a sarcomeric or PIEZO2 result. This converts the mechanistic partition in this report into a usable clinical discriminator and would quantify its sensitivity and specificity.

<i class="fa-solid fa-vial"></i> **Patient-derived iPSC differentiation to migratory muscle precursors.** Derive iPSC from a DA11 carrier and an isogenic corrected control, differentiate toward Pax3-positive precursors, and measure HGF-directed migration in a transwell or microfluidic gradient assay with single-cell RNA sequencing at the EMT transition. This is the only route to a human-cell readout of the migration defect and would fill the complete absence of molecular profiling data.

<i class="fa-solid fa-heart-pulse"></i> **Longitudinal assessment of the two known families.** Score spinal radiographs, hand function with a validated instrument, and quality of life with PROMIS upper extremity in all affected members. Ten individuals would not support statistics, and it would establish whether scoliosis occurs in DA11 and would create the first patient-reported outcome data for the condition.

<i class="fa-solid fa-arrow-right"></i> **Resolve the ClinVar discordance.** Submit the Maffeo family evidence to ClinVar against VCV002902341, which is currently a single-submitter VUS filed under renal cell carcinoma, so that a laboratory reporting c.3704A>G has a link from that record to arthrogryposis. Separately, correct the DA11 HPO annotation set to remove or flag the four foot terms and to add the muscle-aplasia findings (thenar, lumbrical, interosseous, pronator quadratus) that carry the diagnostic signal.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_11-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 35 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 60 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 41 |
| Terms named correctly | 35 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0031045` (2 mentions) - the report calls it "MONDO"; MONDO calls it **arthrogryposis, distal, IIa 11**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0005830` (1 mention) - the report calls it "Flexion contracture of interphalangeal joints rays II-V"; HP calls it **Flexion contracture of toe**
- `HP:0030084` (1 mention) - the report calls it "Clinodactyly of rays II and V"; HP calls it **Clinodactyly**
- `NCIT:C121351` (1 mention) - the report calls it "Occupational therapy, splinting, serial stretching"; NCIT calls it **Occupational Therapy**
- `NCIT:C15329` (1 mention) - the report calls it "Surgical procedure, general"; NCIT calls it **Surgical Procedure**
- `NCIT:C15240` (1 mention) - the report calls it "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:96969` - called "Met", "mouse *Met"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `MGI`.