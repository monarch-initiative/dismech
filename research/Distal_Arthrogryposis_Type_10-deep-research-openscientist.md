---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T09:49:17.967520'
end_time: '2026-12-05T10:44:07.842152'
duration_seconds: 3289.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 10
  mondo_id: MONDO:0016675
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:187370
  synonyms: DA10; plantar flexion contracture; short Achilles tendon; short tendo
    calcaneus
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
provider_job_id: 2d98094a-4269-4ccd-8753-e1b18a21fd6c
provider_job_url: https://www.openscientist.io/job/2d98094a-4269-4ccd-8753-e1b18a21fd6c
run_metadata:
  job_id: 2d98094a-4269-4ccd-8753-e1b18a21fd6c
citation_count: 50
reference_validation:
  total_references: 50
  verified: 50
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 17
  relevance_assessed: 50
  on_topic: 14
  off_topic: 8
  off_topic_references:
  - PMID:28826497
  - PMID:27370652
  - PMID:37091313
  - PMID:41132621
  - PMID:26499455
  - PMID:11851748
  - PMID:17148202
  - PMID:11675556
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 47
  labels_matching: 24
  labels_mismatched: 14
  mislabelled_terms:
  - term_id: MONDO:0016675
    reported_labels:
    - <i class="fa-database"></i> MONDO
    ontology_label: distal arthrogryposis type 10
  - term_id: DOID:0111593
    reported_labels:
    - DOID
    ontology_label: distal arthrogryposis type 10
  - term_id: UBERON:0001514
    reported_labels:
    - Calcaneal (Achilles) tendon
    ontology_label: descending aorta
  - term_id: UBERON:0008188
    reported_labels:
    - Hamstring muscle group
    ontology_label: tendon of biceps brachii
  - term_id: UBERON:0001424
    reported_labels:
    - Wrist joint
    ontology_label: ulna
  - term_id: UBERON:0001465
    reported_labels:
    - Elbow joint
    ontology_label: knee
  - term_id: CL:0002372
    reported_labels:
    - Slow type I skeletal muscle fibre
    ontology_label: myotube
  - term_id: CL:0000057
    reported_labels:
    - Fibroblast of connective tissue
    ontology_label: fibroblast
  - term_id: NCIT:C15682
    reported_labels:
    - Stretching and physiotherapy
    ontology_label: Dose-Rate
  - term_id: NCIT:C92875
    reported_labels:
    - Serial casting
    ontology_label: Second Stage of Labor
  - term_id: NCIT:C50074
    reported_labels:
    - Pyramidal insoles and orthoses
    ontology_label: Monitor Device
  - term_id: NCIT:C51764
    reported_labels:
    - Achilles tendon lengthening, open
    - Achilles tendon lengthening, percutaneous
    - Percutaneous vs open Z-plasty
    ontology_label: Needle Biopsy of Kidney
  - term_id: NCIT:C157325
    reported_labels:
    - Gastrocnemius recession
    ontology_label: Feel Left Out When with a Group of Friends Due to Hearing Problem
      Question
  - term_id: NCIT:C15329
    reported_labels:
    - Selective percutaneous myofasciotomy
    ontology_label: Surgical Procedure
  labels_variant: 9
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_da10_region_gtex.csv
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_da10_region_gtex.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist da10 region gtex
- filename: provenance_da10_region_prioritization.csv
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_da10_region_prioritization.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist da10 region prioritization
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 10
- **MONDO ID:** MONDO:0016675 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:187370
- **Synonyms:** DA10; plantar flexion contracture; short Achilles tendon; short tendo calcaneus
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 10** covering all of the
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

# Distal arthrogryposis type 10 (MONDO:0016675, OMIM 187370)

## Summary

**The causal gene of distal arthrogryposis type 10 is not identified.** OMIM 187370 is recorded in NCBI's `mim2gene_medgen` as a phenotype with the GeneID field set to `-`. The Monarch Initiative entity record for MONDO:0016675 returns `causal_gene = []`, the HPO annotation API for OMIM:187370 returns `genes = []`, and a ClinVar search returns zero variants for the disease under any of its names. One gene has ever been proposed in print, *TTN*, and that proposal is a computational protein-protein-interaction exercise ([PMID: 35951140](https://pubmed.ncbi.nlm.nih.gov/35951140/)) with no variant, no segregation data and no functional work. This report tests that proposal and finds it rests on a coordinate error: the interval the authors searched, GRCh38 chr2:179,700,000-188,500,000, excludes *TTN* by 869,198 bp, and that interval is not gene-poor but contains 23 protein-coding genes. Any knowledge base built from this entry should carry gene = unknown, with *TTN* flagged as a refuted computational hypothesis.

The disease itself is one pedigree. Stevenson, Swoboda, Sanders and Bamshad described *"a novel DA disorder characterized primarily by plantar flexion contractures in a large five-generation Utah family"* ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)) and applied the DA10 label tentatively. Transmission through five generations with both sexes affected establishes autosomal dominant inheritance (HP:0000006). The HPO frequency annotations all derive from that family: plantar flexion contracture (HP:0008112) in 17/17, distal arthrogryposis (HP:0005684) in 7/7, tip-toe gait (HP:0030051) in 7/7, childhood onset (HP:0011463) in 7/7. Two annotations are recorded as explicit absences at 0/7: elevated circulating creatine kinase (HP:0003236) and talipes (HP:0001883). Those zeros are the two most informative pieces of clinical data in the entry, and both the Monarch and HPO web APIs strip the denominator, so a pipeline built on those APIs asserts the opposite of what the data say.

Three analyses done here constrain where the gene is likely to be. A phenotype matrix across all 17 "Arthrogryposis, distal" OMIM entries in `phenotype.hpoa` shows DA10 is near-disjoint from every other subtype (maximum Jaccard 0.086, median 0.028, four subtypes sharing zero terms), so a distal arthrogryposis gene panel keyed to the six contractile genes is unlikely to explain it. A gnomAD v4.0 constraint comparison of nine dominant distal arthrogryposis and contracture genes against 17,310 MANE-select genes shows they are missense-depleted (length-adjusted missense Z median at the 84.0th percentile, Mann-Whitney p = 0.0004, rank-biserial r = +0.682) while tolerating heterozygous loss (LOEUF median at the 22.2nd percentile), the population-genetic footprint of dominant negative or gain-of-function alleles; *TTN* fails that signature on both counts. Re-running the published expression criterion across the correct cytogenetic region 2q31.1-q32.1 ranks *KLHL41* first at 4,718.5 nTPM in skeletal muscle, 5.47-fold above *TTN* at 861.9. The practical route to the gene is genome sequencing of the original Utah pedigree, or of multiplex, family-positive, non-neurological toe-walking families, in which an autosomal dominant short tendo calcaneus is almost certainly hiding under an orthopaedic label.

---

## 1. Disease information

### Overview

Distal arthrogryposis type 10 is a rare autosomal dominant congenital contracture syndrome whose defining feature is fixed plantar flexion of the ankle, giving toe-walking from the time the child begins to walk. Contractures of hips, elbows, wrists and fingers occur but are "much milder though they varied in severity among affected individuals" ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)). Neurological examination, electromyography and creatine kinase are normal. There are no ocular abnormalities. The disease is non-progressive and does not shorten life.

The Orphanet definition, retrieved from the API record dated 2026-07-02, reads in full: *"A rare, genetic, distal arthrogryposis syndrome characterized by plantar flexion contractures, typically presenting with toe-walking in infancy, variably associated with milder contractures of the hip, elbow, wrist and finger joints. No ocular or neurological abnormalities are associated and serum creatine phosphokinase levels are normal."*

### Identifiers

| Resource | Identifier | Notes |
|---|---|---|
| <i class="fa-database"></i> MONDO | MONDO:0016675 | `causal_gene = []` in Monarch v3 |
| OMIM | 187370 | phenotype entry, no gene relationship, no allelic variants |
| Orphanet | ORPHA:251515 | status Active, typology "Malformation syndrome", level "Disorder" |
| Orphanet parent | ORPHA:93890 | "Rare developmental defect during embryogenesis" |
| DOID | DOID:0111593 | |
| MeSH supplementary | C566069 | |
| UMLS | C1861238 | |
| SNOMED CT | 275336002 | MedGen also lists 1208482007 |
| MedGen | 349990 | |
| GARD | 0017212 | |
| GTR | GTRT000004620 | concept registered, no test targets a DA10 gene |
| ICD-10 | Q74.3 (arthrogryposis multiplex congenita) | no DA10-specific code exists |
| ICD-11 | LB98.2 (arthrogryposis multiplex congenita) | no DA10-specific code exists |

<i class="fa-triangle-exclamation"></i> No ICD-10 or ICD-11 code is specific to DA10. Coding falls back to the generic arthrogryposis multiplex congenita category, which groups it with conditions of entirely different severity and mechanism.

### Synonyms

DA10; plantar flexion contracture; short Achilles tendon; short tendo calcaneus; congenital plantar contractures. Orphanet lists "Short Achilles tendon", "Short tendo calcaneus", "DA10" and "Plantar flexion contracture".

### Provenance of the information

All of it is disease-level and derived from aggregated resources (OMIM, Orphanet, HPO, Monarch, MedGen) which in turn derive from a single primary clinical report of one family. There is no registry, no EHR cohort, no case series beyond that pedigree. PubMed indexes exactly two DA10-specific papers: the clinical delineation ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)) and the in silico gene prioritisation ([PMID: 35951140](https://pubmed.ncbi.nlm.nih.gov/35951140/)).

---

## 2. Etiology

### Causal factors

Genetic, Mendelian, autosomal dominant, gene unknown. Five generations of affected individuals with male and female transmission in the founding family is the whole of the evidence for the inheritance mode, and it is sufficient for the mode while saying nothing about the locus.

No environmental, infectious, toxic or metabolic cause has been proposed or excluded for DA10. The generic mechanism for congenital contractures is fetal akinesia: reduced fetal movement leads to periarticular connective tissue fixation. A 2025 review states that arthrogryposis conditions "are estimated to affect 1 in 3000-5000 live births" and that their "common pathophysiological mechanism is fetal akinesia, a sustained reduction of fetal movement" arising from intrinsic neuromuscular disturbances or from extrinsic factors including uterine constraint, maternal illness, infections and toxic exposures ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). Whether DA10 operates through akinesia at all is open, because affected individuals have normal strength and normal neurological examinations and the contracture is confined to one muscle-tendon unit.

### Genetic risk factors

<i class="fa-dna"></i> The causal variant is unknown. No susceptibility locus, no GWAS signal and no modifier gene has been reported. The only published candidate, *TTN*, is addressed and refuted in section 4.

### Environmental risk factors

None identified. No toxin, occupational exposure, maternal illness or lifestyle factor has been associated with DA10. The only known risk factor is family history: a first-degree relative of an affected person has a 50% prior risk under autosomal dominant transmission.

### Protective factors

<i class="fa-circle-xmark"></i> None known, genetic or environmental. No protective allele has been reported, and gnomAD cannot be interrogated for one without a causal gene.

### Gene-environment interactions

Not reported. The Comparative Toxicogenomics Database holds no DA10 entry. Mechanical loading of the triceps surae during growth is the one environmental variable with an obvious route to the phenotype, since serial sarcomere number and tendon length adapt to habitual range of motion, but no study has tested whether early stretching alters the natural history of a genetically determined short tendo calcaneus.

---

## 3. Phenotypes

All frequencies below are read directly from the raw HPO annotation file `phenotype.hpoa` (version 2026-09-02, hp release 2026-09-01), rows keyed to OMIM:187370. The denominators are the Utah family.

| HPO term | Label | Type | Frequency | Evidence | Onset | Course |
|---|---|---|---|---|---|---|
| HP:0008112 | Plantar flexion contracture | physical manifestation | 17/17 (100%) | PCS, PMID:17103435 | congenital, infancy | stable |
| HP:0005684 | Distal arthrogryposis | clinical sign | 7/7 (100%) | PMID:17103435 | congenital | stable |
| HP:0030051 | Tip-toe gait | clinical sign | 7/7 (100%) | PMID:17103435 | onset of walking | stable |
| HP:0011463 | Childhood onset | onset modifier | 7/7 (100%) | PMID:17103435 | n/a | n/a |
| HP:0003089 | Hamstring contractures | physical manifestation | not stated | TAS, OMIM | childhood | stable |
| HP:0100490 | Camptodactyly of finger | physical manifestation | not stated | TAS, OMIM | congenital | stable |
| HP:0001239 | Wrist flexion contracture | physical manifestation | not stated | TAS, OMIM | congenital | stable |
| HP:0002987 | Elbow flexion contracture | physical manifestation | not stated | TAS, OMIM | congenital | stable |
| HP:0000006 | Autosomal dominant inheritance | inheritance | n/a | TAS | n/a | n/a |
| <i class="fa-circle-xmark"></i> HP:0003236 | Elevated circulating creatine kinase activity | laboratory abnormality | **0/7 (absent)** | PMID:17103435 | n/a | n/a |
| <i class="fa-circle-xmark"></i> HP:0001883 | Talipes | physical manifestation | **0/7 (absent)** | PMID:17103435 | n/a | n/a |

### The two recorded absences

Frequency 0/7 means the feature was sought in seven affected individuals and found in none. This is evidence of absence and it is diagnostically discriminating. The primary paper states it directly: *"All affected individuals had normal neurological examinations; electromyography and creatinine kinase levels were normal on selected individuals."* ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)).

Normal creatine kinase (LOINC 2157-6, serum creatine kinase total) excludes a myopathy with ongoing fibre degeneration. Absent talipes separates DA10 from DA1 and DA2, where clubfoot is common. Both features are exposed by the Monarch entity endpoint as `has_phenotype` members with no frequency qualifier, and the ontology.jax.org `/network/annotation` endpoint returns `frequency = None` for every DA10 term. Automated ingestion from either API therefore asserts that DA10 causes raised creatine kinase and clubfoot, the reverse of the primary data. Rare-disease knowledge bases should parse `phenotype.hpoa` frequencies directly.

### Severity, progression and quality of life

Severity is mild to moderate and the course is stable. The disease does not progress, does not involve other organ systems and does not reduce life expectancy. The functional burden is gait: forefoot-only weight bearing, loss of heel strike, limited ankle dorsiflexion, and over time fixed equinus with compensatory proximal joint adaptation. A review of persistent toe-walking describes the untreated consequences as "inefficient gait mechanics, increased energy expenditure, compensatory proximal joint adaptations, musculoskeletal pain, and limitations in physical activity" ([PMID: 42835530](https://pubmed.ncbi.nlm.nih.gov/42835530/)).

<i class="fa-triangle-exclamation"></i> No quality-of-life instrument has been applied to DA10. EQ-5D, SF-36 and PROMIS data exist for arthrogryposis multiplex congenita as a whole ([PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/), 205 children, mean PROMIS Upper Extremity T-score 33.0 and Mobility 37.2), but that cohort is dominated by amyoplasia and generalised AMC with upper-limb involvement and wheelchair use. DA10 has normal upper-limb function and independent ambulation, so those numbers do not transfer. Any QoL figure attached to DA10 would be an extrapolation.

{{figure:plot_4.png|caption=DA10 against the other distal arthrogryposis subtypes. Left: Jaccard similarity of the DA10 HPO term set with each of the 16 other "Arthrogryposis, distal" OMIM entries in phenotype.hpoa, maximum 0.086 (DA1C), median 0.028, four subtypes at zero. Right: the DA10 phenotype profile, with terms recorded as present in green and the two terms recorded as absent at 0/7 (elevated creatine kinase, talipes) in red.}}

---

## 4. Genetic and molecular information

### Causal genes

<i class="fa-circle-xmark"></i> **None.** The NCBI file `mim2gene_medgen` contains exactly one row for this MIM number:

```
187370	-	phenotype	-	C1861238	-
```

The GeneID field is `-`. The entry carries no gene relationship and no allelic variants. Monarch returns `causal_gene = []` and `has_gene = null`. The HPO annotation API returns `genes = []` and `medicalActions = []`. ClinVar E-utilities `esearch` returns `count = 0` for `"Distal arthrogryposis type 10"[dis]`, for `"Distal arthrogryposis type 10"` as free text, and for `"arthrogryposis, distal, type 10"`.

For contrast, the other ten distal arthrogryposis types collectively involve six genes. A 2020 report states: *"Ten types of DAs, which collectively involve six genes, have been reported."* ([PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)). Those genes are *TNNI2*, *TNNT3*, *TPM2*, *MYH3*, *MYH8* and *MYBPC1*, with *ECEL1* (DA5D), *PIEZO2* (DA3, DA5) and *MYL11*/*MYLPF* (DA1C) added since. None is assigned to DA10.

### <i class="fa-circle-xmark"></i> The *TTN* candidacy is refuted by its own coordinates

Biswas et al. 2022 wrote: *"Among the genes that reside within the previously reported genomic coordinates (human chromosome assembly 38 or GRCh38 coordinates 2:179,700,000-188,500,000) of the causative agent of DA10, only TTN (the gene that codes for the protein Titin or TTN) follows the expression pattern similar to the other known DA associated genes and its expression is predominant in the skeletal and heart muscles"* ([PMID: 35951140](https://pubmed.ncbi.nlm.nih.gov/35951140/)). Both premises of that sentence fail.

| Claim | Check | Result |
|---|---|---|
| *TTN* is inside chr2:179,700,000-188,500,000 (GRCh38) | Ensembl REST, ENSG00000155657 | *TTN* = chr2:178,525,989-178,830,802. Outside by **869,198 bp** |
| ... or on GRCh37 | Ensembl GRCh37 REST | *TTN* = chr2:179,390,716-179,695,529. Outside by **4,471 bp** |
| "only *TTN*" resides in the interval | Ensembl `/overlap/region`, biotype protein_coding | **23 protein-coding genes** |
| The interval is a mapping result | Ensembl cytoband query | The interval is exactly 2q31.3 (179,700,001-182,100,000) plus 2q32.1 (182,100,001-188,500,000). *TTN* is in 2q31.2 |

The 23 genes in the quoted window are *ZNF385B, CWC22, UBE2E3, ITGA4, CERKL, NEUROD1, ITPRID2, PPP1R1C, PDE1A, DNAJC10, FRZB, NCKAP1, DUSP19, NUP35, ZNF804A, FSIP2, ZC3H15, ITGAV, FAM171B, ZSWIM2, CALCRL, TFPI, GULP1*.

The interval is a cytogenetic band boundary converted to base pairs, not a fine-mapped linkage interval, and *TTN* falls in the band next door. The founding abstract reports no mapping interval at all; the 2022 paper attributes the coordinates to "previously reported genomic coordinates" without a primary citation. The coordinates cannot be treated as a mapping result, and *TTN* should not be propagated into disease knowledge bases as the DA10 gene.

{{figure:plot_5.png|caption=Position of TTN relative to the interval quoted for DA10. TTN is drawn on both genome builds against the orange bar showing GRCh38 chr2:179,700,000-188,500,000. The gene lies 869,198 bp proximal to the window on GRCh38 and 4,471 bp proximal on GRCh37, and the window is exactly the union of cytobands 2q31.3 and 2q32.1 while TTN sits in 2q31.2.}}

### Re-prioritising the correct region by the published criterion

Taking the DA10 locus as the cytogenetic region 2q31.1-q32.1 and applying the same skeletal-muscle expression criterion, Ensembl returns 95 named protein-coding genes in chr2:168,900,001-188,500,000 and Human Protein Atlas consensus tissue nTPM values rank them:

| Gene | Skeletal muscle nTPM | Rank | Heart nTPM | Muscle:heart ratio | HPA disease link |
|---|---|---|---|---|---|
| *KLHL41* | 4,718.5 | 1 | | | nemaline myopathy |
| *TTN* | 861.9 | 2 | 151.7 | 5.7 | cardiomyopathy, LGMD, myofibrillar myopathy |
| *ATP5MC3* | 728.4 | 3 | | | |
| *MAP3K20* | 245.3 | 4 | | | |
| *UBE2E3* | 164.2 | 5 | | | |
| *CHRNA1* | 160.2 | 6 | 0.3 | **534** | congenital myasthenic syndrome |

*KLHL41* exceeds *TTN* by 5.47-fold. *CHRNA1* is the most skeletal-muscle-restricted gene in the region by a factor of nearly 100 over *TTN*. All three of *KLHL41*, *MAP3K20* and *CHRNA1* lie in 2q31.1, outside the window quoted in 2022.

*KLHL41* encodes a BTB-Kelch adaptor that stabilises sarcomeres: *"Mutations in Kelch-like protein 41 (KLHL41) cause nemaline myopathy, a fatal muscle disorder associated with sarcomere disarray."* ([PMID: 28826497](https://pubmed.ncbi.nlm.nih.gov/28826497/)), and *"KLHL41 binds to the thin filament chaperone NRAP and promotes ubiquitination and subsequent degradation of NRAP, a process that is critical for the formation of mature myofibrils."* ([PMID: 30986853](https://pubmed.ncbi.nlm.nih.gov/30986853/)).

<i class="fa-triangle-exclamation"></i> This is a prioritisation, not a gene assignment. DA10 is dominant and mild; *KLHL41* disease is recessive and severe, so only a dominant missense or gain-of-function allele would fit. The point the analysis establishes is narrower and firm: the published candidate is not the gene its own stated criteria select.

{{figure:plot_1.png|caption=Gene map of the DA10 region. Skeletal muscle expression (Human Protein Atlas consensus nTPM) against genomic position for the named protein-coding genes of chr2:168,900,001-188,500,000, with the interval quoted in PMID 35951140 overlaid. KLHL41 is the highest-expressed gene of the region at 4,718.5 nTPM, 5.47-fold above TTN, and lies outside the quoted window.}}

### Constraint signature of dominant distal arthrogryposis genes

<i class="fa-chart-column"></i> gnomAD v4.0 constraint metrics across 17,310 MANE-select genes, comparing nine dominant distal arthrogryposis and contracture genes (*TNNI2, TNNT3, TPM2, MYH3, MYH8, MYBPC1, PIEZO2, FBN2, NALCN*) against the genome-wide background:

| Metric | DA gene median percentile | Mann-Whitney p | Rank-biserial r | Direction |
|---|---|---|---|---|
| Missense observed/expected depletion (length-free) | 74.8 | 0.0046 | +0.546 | missense-depleted |
| Missense Z, length-adjusted | 84.0 | **0.0004** | +0.682 | missense-depleted |
| LOEUF (`lof.oe_ci.upper`) | 22.2 | 0.0139 | -0.474 | LoF-tolerant |

The missense effect is larger than the loss-of-function effect. Heterozygous null alleles of these genes are tolerated in the population while missense alleles are selected against, which is the population-genetic footprint of dominant negative or gain-of-function alleles. Functional work matches. A *Drosophila* model of *MYH3* distal arthrogryposis found that *"Mechanical studies of indirect flight muscle fibers from DA1 heterozygotes revealed reduced power output along with increased stiffness and force production, compared to wild-type controls."* ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). A zebrafish DA2A model is rescued by reducing actin-myosin affinity: *"Treatment of smyhc1R673H/R673H embryos with the myosin ATPase inhibitor, para-aminoblebbistatin, which decreases actin-myosin affinity, normalized the notochord phenotype."* ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)).

Length correction matters. Regressing missense Z on log10(expected missense count) across all MANE genes gives slope 1.284 and r = 0.273, so raw missense Z rewards long genes. *TTN* has a raw missense Z of 6.98 (99.7th percentile) but a missense observed/expected of 0.91, only the 48.8th percentile, on 44,267 expected missense variants. *TTN* also carries 1,525 observed high-confidence loss-of-function alleles in gnomAD. It fails the DA signature on both axes. Among the 2q31.1-q32.1 muscle candidates, *CHRNA1* reaches the 73.9th and *MAP3K20* the 70.4th percentile of length-free missense depletion, *KLHL41* only the 59.1st.

{{figure:plot_2.png|caption=Dominant distal arthrogryposis genes against the gnomAD v4 genome-wide background. Nine dominant DA and contracture genes are depleted of missense variation (median 74.8th percentile of observed/expected depletion, p = 0.0046) while tolerating heterozygous loss of function (LOEUF median 22.2nd percentile, p = 0.0139), the signature of dominant negative or gain-of-function alleles.}}

{{figure:plot_3.png|caption=Length-corrected constraint. Raw missense Z scales with gene length (slope 1.284 on log10 expected missense count across 17,310 MANE genes), so the TTN raw Z of 6.98 is a size artefact: its missense observed/expected of 0.91 sits at the 48.8th percentile. The nine dominant DA genes reach a median 84.0th percentile on length-adjusted missense Z (p = 0.0004, r = +0.682).}}

### Variant classification, allele frequency, somatic versus germline

Not applicable in the absence of a gene. No variant is classified for DA10 in ClinVar, VarSome or any ClinGen panel. No allele frequency can be quoted. The disease is germline by definition: it segregates through five generations. No somatic contribution has been proposed and none is plausible for a congenital symmetrical contracture.

### Modifier genes, epigenetics, chromosomal abnormalities

<i class="fa-circle-question"></i> No modifier gene is known. No DNA methylation, histone modification or chromatin study has been performed in DA10; ENCODE, Roadmap Epigenomics and DiseaseMeth hold no entry. No chromosomal abnormality, copy number variant, translocation or inversion has been reported; DECIPHER and dbVar hold no DA10 record. The variable expressivity of the milder proximal contractures within the Utah family is documented ("much milder though they varied in severity among affected individuals") and has no identified genetic or environmental explanation.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> No environmental factor, lifestyle factor or infectious agent is associated with distal arthrogryposis type 10. The Comparative Toxicogenomics Database, TOXNET and EPA resources hold no entry. NHANES and CDC hold no data on the condition. No pathogen is implicated.

The entry is strictly Mendelian. The one place where environment could matter is secondary: congenital contractures in general can arise from extrinsic constraint, and a review of arthrogryposis from the neuromuscular side lists uterine constraint, maternal illness, infections and toxic exposures among extrinsic causes ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)). None of these applies to a trait transmitted through five generations in one family. For differential diagnosis they matter: an isolated plantar flexion contracture in a sporadic case has extrinsic and neurological causes that must be excluded before a Mendelian diagnosis is entertained.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

Each step is marked **[demonstrated]** where direct experimental or clinical evidence exists, and **[inferred]** where the step is a reasoned link that has not been tested in DA10.

1. An unidentified heterozygous variant, predicted from the constraint signature of dominant distal arthrogryposis genes to be a missense allele acting by dominant negative or gain of function rather than haploinsufficiency, is present from conception. **[inferred for DA10, demonstrated as a class property for the nine dominant DA genes, p = 0.0004]**
2. The variant alters the passive mechanical properties of the triceps surae muscle-tendon unit, either by raising titin-based passive tension per sarcomere or by altering the set-point at which serial sarcomere number and tendon length are regulated during growth. **[inferred]**
3. Raised passive tension at a given sarcomere length gives a shorter resting length of the muscle-tendon unit for the same joint position. Titin spring shortening in mouse raises passive tension at 3.0 um sarcomere length by 53 ± 11% in soleus and 62 ± 4% in extensor digitorum longus. **[demonstrated in mouse, PMID 32547410]**
4. The shortened soleus and gastrocnemius complex gives fixed limitation of ankle dorsiflexion, i.e. plantar flexion contracture, present from birth. **[demonstrated clinically, HP:0008112, 17/17]**
5. Fixed equinus gives forefoot-only initial contact and loss of heel strike, i.e. tip-toe gait. **[demonstrated clinically, HP:0030051, 7/7]**
6. Because the lesion is passive-mechanical, the chain does **not** pass through motor neuron loss, neuromuscular transmission failure or fibre necrosis: neurological examination, electromyography and creatine kinase are normal. **[demonstrated, PMID 17103435, HP:0003236 at 0/7]**
7. Branch A, downstream and secondary: sustained tip-toe gait over years gives increased energy expenditure, compensatory proximal joint adaptation, lumbar hyperlordosis and musculoskeletal pain. **[demonstrated in persistent toe-walking cohorts, PMID 42835530]**
8. Branch B, downstream and parallel: the same passive-mechanical defect, expressed more weakly in other muscle-tendon units, gives the milder hamstring, wrist, elbow and finger contractures recorded as variable in the Utah family. **[inferred]**

```dot
digraph DA10 {
  rankdir=TB;
  "Unidentified heterozygous\nvariant (missense,\ndominant negative or GoF)" -> "Altered passive mechanics\nof triceps surae\nmuscle-tendon unit" [style=dashed];
  "Altered passive mechanics\nof triceps surae\nmuscle-tendon unit" -> "Raised passive tension\nper sarcomere,\nshorter resting MTU length" [style=dashed];
  "Raised passive tension\nper sarcomere,\nshorter resting MTU length" -> "Fixed plantar flexion\ncontracture\nHP:0008112 17/17";
  "Fixed plantar flexion\ncontracture\nHP:0008112 17/17" -> "Tip-toe gait\nHP:0030051 7/7";
  "Tip-toe gait\nHP:0030051 7/7" -> "Compensatory proximal\nadaptation, lumbar\nhyperlordosis, pain";
  "Altered passive mechanics\nof triceps surae\nmuscle-tendon unit" -> "Milder hamstring, wrist,\nelbow, finger contractures" [style=dashed];
  "Unidentified heterozygous\nvariant (missense,\ndominant negative or GoF)" -> "No denervation:\nnormal EMG" [style=dashed];
  "Unidentified heterozygous\nvariant (missense,\ndominant negative or GoF)" -> "No fibre degeneration:\nCK elevated 0/7" [style=dashed];
}
```

### Why the chain is passive-mechanical

The two normal investigations in the founding family do most of the mechanistic work. Normal electromyography excludes a denervating lesion, which rules out the motor-neuron and peripheral-nerve routes to contracture that account for solved animal arthrogryposis. Normal creatine kinase excludes ongoing sarcolemmal leak from degenerating fibres, which rules out a dystrophic or necrotising myopathy. Normal strength and normal neurological examination exclude the fetal akinesia route in its usual form, since movement is preserved. What is left is the resting length and stiffness of a muscle-tendon unit, set during development and growth without cell death.

### Titin spring biomechanics as the mechanism class

Two mouse alleles that shorten the titin I-band spring supply the physiology. *Ttn*Δ112-158 deletes 47 spring exons; *"Mechanical studies with this novel mouse model support that titin is the main determinant of skeletal muscle passive stiffness."* ([PMID: 30565562](https://pubmed.ncbi.nlm.nih.gov/30565562/)), with a 30% increase in serial sarcomere number (longitudinal hypertrophy) and compensatory thin filament shortening. *Ttn*Δ219-225 (MGI allele *Ttn*-tm2.1Mgot) deletes PEVK exons 219-225; *"In contrast, measured passive tension (sarcomere length 3.0 μm) in both soleus and EDL muscles was increased 53 ± 11% and 62 ± 4%, respectively."* ([PMID: 32547410](https://pubmed.ncbi.nlm.nih.gov/32547410/)), roughly three times the 17% predicted from the deletion size, through co-expression of a shorter N2A2 isoform. Isoform choice is the normal mechanism by which muscles set stiffness: longer N2A gives lower, shorter N2A gives higher titin-derived stiffness ([PMID: 14609029](https://pubmed.ncbi.nlm.nih.gov/14609029/)).

<i class="fa-scale-balanced"></i> This gives a testable mechanism for any DA10 candidate gene that controls passive tension. Applied to *TTN* specifically it fails twice: the published interval excludes *TTN*, and neither spring-deletion mouse develops joint contractures, their phenotype being longitudinal hypertrophy and fibre-type shift. The mechanism class survives; the gene assignment does not.

### Molecular pathways, cellular processes, metabolism, immunity

No pathway has been demonstrated in DA10. Pathways implicated in the solved distal arthrogryposis subtypes, which provide the prior for where the DA10 lesion sits, are sarcomere assembly and cross-bridge cycling (*MYH3*, *TNNI2*, *TNNT3*, *TPM2*, *MYBPC1*, *MYL11*), mechanotransduction (*PIEZO2*) and TGF-beta signalling. *MYH3* monoallelic variants give "significantly decreased SMAD3 phosphorylation, which is consistent with the previously proposed pathogenic mechanism of impaired canonical TGF-β signaling" ([PMID: 35169139](https://pubmed.ncbi.nlm.nih.gov/35169139/)).

Suggested GO biological process terms for the inferred mechanism: GO:0030049 muscle filament sliding, GO:0055001 muscle cell development, GO:0014706 striated muscle tissue development, GO:0006936 muscle contraction, GO:0003009 skeletal muscle contraction, GO:0030239 myofibril assembly, GO:0035995 detection of muscle stretch, GO:0071688 striated muscle myosin thick filament assembly, GO:0048630 skeletal muscle tissue growth.

No metabolic abnormality is reported. No immune involvement, autoimmunity or inflammation is reported or expected. No tissue damage mechanism operates: there is no oxidative stress, ischaemia, fibrosis or necrosis evidence, and the normal creatine kinase argues against fibre injury of any kind. No enzyme deficiency, receptor dysfunction or ion channel defect has been demonstrated, though an ion channel or receptor lesion remains possible given that *PIEZO2* gain of function causes distal arthrogryposis types 3 and 5 and *CHRNA1* slow-channel alleles are dominant.

### Molecular profiling

<i class="fa-circle-xmark"></i> No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or multi-omic dataset exists for DA10. GEO, ArrayExpress, PRIDE, MetaboLights and the Human Cell Atlas hold no DA10 sample. No CRISPR or RNAi screen has targeted the condition. The only omics evidence used in this report is reference-level: GTEx and Human Protein Atlas tissue expression used to rank regional candidates, and gnomAD population allele counts used to derive the constraint signature. Both are computational evidence applied to a disease with no patient-derived molecular data.

---

## 7. Anatomical structures affected

### Organ level

The primary affected organ is skeletal muscle of the posterior calf with its tendon, specifically the triceps surae complex and the tendo calcaneus. The primary affected joint is the talocrural (ankle) joint. Involvement is bilateral and symmetric.

| Structure | UBERON | Role |
|---|---|---|
| Gastrocnemius muscle | UBERON:0001383 | primary, shortened |
| Soleus muscle | UBERON:0001389 | primary, shortened |
| Calcaneal (Achilles) tendon | UBERON:0001514 | primary, short tendo calcaneus |
| Ankle joint | UBERON:0001485 | primary, fixed in plantar flexion |
| Hindlimb musculature | UBERON:0004252 | regional |
| Hamstring muscle group | UBERON:0008188 | secondary, mild |
| Wrist joint | UBERON:0001424 | secondary, mild |
| Elbow joint | UBERON:0001465 | secondary, mild |
| Interphalangeal joint of manus | UBERON:0003695 | secondary, camptodactyly |
| Hip joint | UBERON:0001464 | secondary, mild |
| Lumbar vertebral region | UBERON:0006448 | tertiary, compensatory hyperlordosis |

Secondary organ involvement is mechanical and confined to the musculoskeletal system. There is no cardiovascular, respiratory, digestive, endocrine, renal or ocular involvement. Central and peripheral nervous system are normal by examination and electromyography.

### Tissue and cell level

Affected tissues are striated skeletal muscle (UBERON:0001134) and dense regular connective tissue of tendon (UBERON:0011907). The implicated cell types:

| Cell type | CL term | Relevance |
|---|---|---|
| Skeletal muscle fibre | CL:0000188 | the contractile and passive-elastic unit |
| Slow type I skeletal muscle fibre | CL:0002372 | soleus is slow-fibre dominant and is the muscle whose shortening gives fixed equinus with the knee both flexed and extended |
| Fast type II skeletal muscle fibre | CL:0000190 | the fibre type in which *TNNI2*, *TNNT3* and *MYL11* act |
| Tendon cell (tenocyte) | CL:0000388 | sets tendon length and compliance |
| Skeletal muscle satellite cell | CL:0000594 | mediates serial sarcomere addition during growth |
| Fibroblast of connective tissue | CL:0000057 | periarticular capsule fixation |

<i class="fa-triangle-exclamation"></i> No histology, biopsy or immunohistochemistry has ever been reported from a DA10 patient. The cell-type assignment is inference from the anatomy of the contracture, not observation.

### Subcellular level

| Compartment | GO cellular component | Relevance |
|---|---|---|
| Sarcomere | GO:0030017 | the unit where passive tension is generated |
| I band | GO:0031674 | location of the titin spring |
| A band | GO:0031672 | thick filament |
| M band | GO:0031430 | titin C-terminus anchoring |
| Myofibril | GO:0030016 | |
| Z disc | GO:0030018 | titin N-terminus anchoring |
| Striated muscle thin filament | GO:0005865 | *TNNI2*, *TNNT3*, *TPM2* |
| Myosin filament | GO:0032982 | *MYH3*, *MYH8*, *MYBPC1* |
| Extracellular matrix | GO:0031012 | the non-titin contributor to passive stiffness |

### Localisation and lateralisation

Bilateral and symmetric, distal-predominant, lower limb far more than upper limb. The contracture is maximal at the ankle and declines proximally, the opposite gradient from amyoplasia and the generalised arthrogryposes.

---

## 8. Temporal development

### Onset

Congenital. The structural shortening is present at birth. The clinical presentation is at the onset of independent walking, typically in the second year, which is why HPO annotates HP:0011463 childhood onset at 7/7 rather than a congenital-onset term. Plantar flexion contracture itself is recorded at 17/17, a larger denominator than the walking-related terms, consistent with it being detectable on examination before gait is established. Onset is insidious and non-episodic: there is no acute event, no trigger and no fluctuation.

### Progression

<i class="fa-clock"></i> The disease is stable and non-progressive at the level of the primary lesion. There are no stages. What changes with time is the secondary consequence: untreated fixed equinus with continued growth gives progressive loss of passive dorsiflexion and compensatory changes proximally. In the idiopathic toe-walking literature, which is the closest comparator, the proportion with a fixed contracture rises with age; in one series of patients older than 10 years treated surgically, "Seventeen patients (89%) had an Achilles tendon contracture pre-operatively" ([PMID: 40433254](https://pubmed.ncbi.nlm.nih.gov/40433254/)). Duration is lifelong.

### Patterns

<i class="fa-circle-xmark"></i> No spontaneous remission is documented in DA10. In idiopathic toe-walking, spontaneous resolution is common in young children, with about 2% of normally developing children still toe-walking at age 5.5 years ([PMID: 26709689](https://pubmed.ncbi.nlm.nih.gov/26709689/)), but a Mendelian structural shortening is unlikely to behave the same way. Treatment-induced correction is achievable and is discussed in section 12.

The critical period for intervention is childhood, while the muscle-tendon unit is still growing and before the contracture is fixed. Conservative treatment of toe-walking works better when started early: in a series of 193 children treated with pyramidal insoles, "In cases of failure, patients were older at diagnosis and at the beginning of the treatment" ([PMID: 29580094](https://pubmed.ncbi.nlm.nih.gov/29580094/)). A second window exists in adolescence for surgical lengthening, which remains safe and effective in older children ([PMID: 40433254](https://pubmed.ncbi.nlm.nih.gov/40433254/)).

---

## 9. Inheritance and population

### Epidemiology

<i class="fa-circle-xmark"></i> **No prevalence or incidence estimate exists for DA10 anywhere.** The Orphanet API entity endpoint for ORPHA:251515 returns HTTP 200 with the full disorder record, while every epidemiology endpoint (EpidemiologicalData, Prevalences, NaturalHistory, ClinicalSigns, Genes, AverageAgeOfOnset) returns HTTP 404 across three route variants. The absence is a genuine data gap in Orphanet, not a failed query. GBD, WHO, CDC and national rare-disease registries hold no DA10 entry.

The disease rests on one family. Any frequency figure would be invented. For context, arthrogryposis conditions as a class "are estimated to affect 1 in 3000-5000 live births" ([PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/)), distal arthrogryposis is a minority of that, and DA10 is one or two families within that minority.

### Inheritance

Autosomal dominant (HP:0000006), established by transmission through five generations of the Utah family with affected males and females.

| Parameter | Status |
|---|---|
| Penetrance | Not formally estimated. Apparently high in the reported family, but the discrepancy between the 17/17 denominator for plantar flexion contracture and the 7/7 denominator for the gait and onset terms means not all affected individuals were examined to the same depth. Reduced penetrance cannot be excluded and would be expected if DA10 alleles are hiding in the familial idiopathic toe-walking population. |
| Expressivity | Variable for the proximal contractures, documented in the founding report as "much milder though they varied in severity among affected individuals". Consistent for the plantar flexion contracture itself (17/17). |
| Anticipation | Not reported. No repeat expansion has been looked for or implicated. |
| Germline mosaicism | Not reported in DA10. It is documented elsewhere in the DA family: one of two novel *MYBPC1* variants causing DA2 in Chinese families was "introduced by germline mosacism" ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)), so it should be considered in counselling for apparently sporadic distal arthrogryposis generally. |
| Founder effect | Not assessable without a variant. The Utah origin of the single family raises the question of whether other Utah or Intermountain West families carry the same allele, answerable only once the variant is known. |
| Consanguinity | Not relevant. The condition is dominant and the pedigree is non-consanguineous. |
| Carrier frequency | Not applicable to a dominant condition, and not computable without a variant. |

### Population demographics

<i class="fa-circle-question"></i> Unknown. One family of European descent in Utah is the entire described population. No ethnic or geographic predilection can be inferred from one pedigree, and none should be asserted. No sex ratio can be given; autosomal dominant inheritance predicts 1:1 and the family shows both sexes affected. Age distribution of affected individuals spans the full lifespan, since the condition is congenital, stable and not lethal.

One demographic observation is worth carrying forward. In 836 children with idiopathic toe walking, "Of the 836 toe-walkers, 64% were boys and 42% had a positive family history (PF-TW)" ([PMID: 27370652](https://pubmed.ncbi.nlm.nih.gov/27370652/)), with roughly 60% of the family-positive group having an affected father. A 64% male excess is not what a simple autosomal dominant trait predicts, so the toe-walking population is heterogeneous and only part of it can be Mendelian in the DA10 sense.

---

## 10. Diagnostics

### Clinical tests

Diagnosis is clinical. The examination findings are fixed limitation of passive ankle dorsiflexion with the knee both extended and flexed (distinguishing gastrocnemius-only from whole triceps surae shortening), absent heel strike in gait, normal muscle bulk and strength, normal tone, normal reflexes, no ptosis, no ophthalmoplegia, no facial dysmorphism, no cleft palate, no scoliosis, and mild variable contractures of hamstrings, wrists, elbows and fingers.

| Test | Modality or LOINC | Expected result in DA10 | Purpose |
|---|---|---|---|
| Serum creatine kinase, total | LOINC 2157-6 | **Normal** (HP:0003236 at 0/7) | excludes dystrophic and necrotising myopathy |
| Electromyography | needle EMG | **Normal** | excludes neurogenic and myopathic patterns |
| Nerve conduction studies | motor and sensory | Normal, implied by normal neurological examination | excludes hereditary neuropathy, in particular *PMP22*-related disease |
| Neurological examination | clinical | **Normal** | excludes cerebral palsy, spinal cord lesion, hereditary spastic paraplegia |
| Ankle range of motion, Silfverskiöld test | goniometry | Fixed equinus with knee flexed and extended | localises the shortening |
| 3D instrumented gait analysis | kinematics, kinetics | Forefoot initial contact, reduced stance-phase dorsiflexion | quantifies baseline and surgical outcome |
| Spine and foot radiographs | plain film | Normal bony anatomy, no talipes deformity | excludes structural clubfoot |
| Muscle MRI | T1, STIR | Not reported in DA10; expected normal or short muscle belly | excludes fatty infiltration of a myopathy |
| Muscle biopsy | histopathology, IHC | **Never performed in DA10** | would test the passive-mechanical hypothesis directly |

<i class="fa-circle-xmark"></i> There is no biomarker for DA10. No protein, metabolite or circulating marker is diagnostic or prognostic.

### Genetic testing

<i class="fa-dna"></i> **No molecular test for DA10 exists.** There is no gene panel for it, no single-gene test, no carrier screening and no variant-level annotation. GTR registers the concept as GTRT000004620 but no test targets a DA10 gene. Genetic testing in a suspected case has one legitimate use: excluding the conditions that mimic DA10.

| Approach | Utility in DA10 |
|---|---|
| <i class="fa-arrow-right"></i> Whole genome sequencing | The correct research tool. Only WGS covers non-coding and structural variation across the whole genome in a pedigree with no mapped locus. This is the recommended approach for gene discovery in the Utah family. |
| Whole exome sequencing | Useful for excluding coding variants in known contracture genes. One cautionary case: exome sequencing in a child with distal arthrogryposis "failed to detect any candidate variants", and re-analysis after 7 years identified the causal homozygous *MYL11* variant ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)). Periodic re-analysis of negative exomes is warranted. |
| Gene panels | Distal arthrogryposis panels cover *TNNI2, TNNT3, TPM2, MYH3, MYH8, MYBPC1, ECEL1, PIEZO2, MYL11, FBN2*. None contains a DA10 gene. A 49-gene toe-walking panel is more relevant to the differential and found pathogenic or likely pathogenic variants in 15/89 children (16.9%) ([PMID: 37091313](https://pubmed.ncbi.nlm.nih.gov/37091313/)). |
| Single gene testing | Not applicable. |
| Chromosomal microarray | Appropriate as a first-tier exclusion in a sporadic case. |
| Karyotype, FISH | No role. No chromosomal abnormality is associated. |
| mtDNA testing | No role. Transmission is autosomal dominant, not maternal. |
| Repeat expansion testing | No role. No repeat expansion is implicated and no anticipation is described. |

### Omics-based diagnostics

Not applicable. No RNA sequencing, proteomic, metabolomic, epigenomic or liquid-biopsy test has diagnostic value in DA10, and none has been attempted. RNA sequencing of muscle would become useful once a candidate variant is in hand, to test for splicing effects.

### Clinical criteria

The operative standard is the Bamshad classification. That paper states: *"We propose a strict definition of DA and diagnostic criteria for DA disorders."* ([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)). DA10 is diagnosed by: congenital contracture predominantly of the ankle in plantar flexion, affecting distal more than proximal joints; normal neurological examination, EMG and creatine kinase; autosomal dominant family history; and exclusion of the differentials below. There is no society guideline specific to DA10.

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| Familial idiopathic toe walking | Clinically the hardest to separate. See below. |
| Cerebral palsy, spastic diplegia | Spasticity, hyperreflexia, clonus, often preterm birth or perinatal event; DA10 has normal tone and reflexes |
| Duchenne and other muscular dystrophies | Elevated creatine kinase, proximal weakness, Gowers sign; DA10 has normal CK (0/7) |
| *PMP22*-related neuropathy | In 22 children with *PMP22* variants and persistent toe-walking, "Persistent tip-toe gait was universal, accompanied by pes cavus, lumbar hyperlordosis, tremor, and hyporeflexia" ([PMID: 41551139](https://pubmed.ncbi.nlm.nih.gov/41551139/)). Pes cavus, hyporeflexia and abnormal nerve conduction separate it from DA10 |
| Congenital talipes equinovarus | Structural deformity with varus, adductus and cavus in addition to equinus; HP:0001883 talipes is recorded 0/7 in DA10 |
| DA1, DA2A, DA2B | Hand and face predominance: camptodactyly, ulnar deviation, clubfoot, whistling face; Jaccard overlap with DA10 at most 0.086 |
| DA3 and DA5 (*PIEZO2*) | Cleft palate in DA3, ptosis and ophthalmoplegia in DA5, short stature, respiratory involvement ([PMID: 35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/), [PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)) |
| *MYBPC1* congenital myopathy with tremor | High-frequency postural tremor of limbs and tongue with axial weakness ([PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/)) |
| Intramuscular haemangioma of gastrocnemius | Unilateral, palpable swelling, calf asymmetry, diagnosed on MRI ([PMID: 41132621](https://pubmed.ncbi.nlm.nih.gov/41132621/)) |
| Hereditary spastic paraplegia, tethered cord | Upper motor neuron signs, bladder involvement, spinal MRI findings |

<i class="fa-lightbulb"></i> **Familial idiopathic toe walking is both the main differential and the likely reservoir of unrecognised DA10.** Idiopathic toe walking "describes a condition affecting approximately 4.5% of children" ([PMID: 37091313](https://pubmed.ncbi.nlm.nih.gov/37091313/)). In 836 toe walkers, 42% had a positive family history, with about 60% of those having an affected father, and family-positive children were significantly more affected than children without family predisposition on every clinical test ([PMID: 27370652](https://pubmed.ncbi.nlm.nih.gov/27370652/), [PMID: 26872463](https://pubmed.ncbi.nlm.nih.gov/26872463/)). A dominantly transmitted, lower-limb-restricted short Achilles tendon with normal CK and normal neurological examination is what severe familial idiopathic toe walking looks like. The 42% family-positive rate and the father-to-child pattern are what an autosomal dominant trait with reduced penetrance looks like when collected under an orthopaedic label.

A referral-bias caveat applies in the other direction: "Sixty-two percent (108/174) of patients were found to have a neurological etiology for TW" among toe walkers referred from orthopaedic surgeons to neurology ([PMID: 29309384](https://pubmed.ncbi.nlm.nih.gov/29309384/)). Most toe walkers seen in neurology are not idiopathic, so neurological evaluation remains mandatory before a Mendelian diagnosis.

### Screening

<i class="fa-circle-xmark"></i> There is no newborn screening, carrier screening or population screening for DA10, and none is possible without a gene. Cascade screening within a known family is clinical: examine at-risk relatives for fixed equinus and ask about toe walking. Prenatal ultrasound detection is not established; the contracture is mild and would not produce the fetal akinesia deformation sequence appearance that identifies severe arthrogryposis in utero.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-heart-pulse"></i> Life expectancy is normal. No death has been attributed to DA10. There is no respiratory, cardiac or bulbar involvement, which are the causes of mortality in the severe arthrogryposes. Disease-specific mortality is zero as far as the single reported family documents. Five-year and ten-year survival figures are not meaningful for this condition and no registry reports them.

### Morbidity and function

Morbidity is confined to gait and the musculoskeletal consequences of equinus: inefficient gait mechanics, increased energy expenditure, compensatory proximal joint adaptation, musculoskeletal pain and limitation of physical activity when untreated ([PMID: 42835530](https://pubmed.ncbi.nlm.nih.gov/42835530/)). Ambulation is independent. Upper limb function is essentially normal, which matters because in long-term follow-up of 65 adults with arthrogryposis multiplex congenita, "52 patients had more or less severe involvement of the upper limbs which was considered by the majority of the patients to be the most disabling, more than the absence of walking" ([PMID: 26499455](https://pubmed.ncbi.nlm.nih.gov/26499455/)). DA10 lacks the feature that drives disability in generalised arthrogryposis.

<i class="fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for DA10 specifically. The AMC registry figures ([PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/)) describe a far more severely affected population and should not be applied.

### Disease course and recovery

The primary contracture does not resolve spontaneously. It responds well to mechanical treatment. After Achilles tendon lengthening in children with isolated toe walking, "Passive dorsiflexion improved from a mean plantarflexion contracture of 8 degrees to dorsiflexion of 12 degrees after surgery" ([PMID: 16670545](https://pubmed.ncbi.nlm.nih.gov/16670545/)), a 20-degree arc of correction, with stance-phase kinematics normalising from -8 to 12 degrees and no clinically relevant triceps surae weakness. Recovery of a plantigrade, functional gait is the expected outcome of adequate treatment.

Complications are those of treatment. Over-lengthening causing calcaneal gait and residual weakness is the principal surgical risk. In 60 children compared by technique, complications occurred in 4/35 (11.4%) after open Z-plasty and 1/25 (4%) after percutaneous lengthening ([PMID: 42652612](https://pubmed.ncbi.nlm.nih.gov/42652612/)). Recurrence occurs: at a mean 30.3 months after percutaneous lengthening in patients older than 10 years, 14/19 reported no involuntary toe walking and 5/19 reported occasional involuntary toe walking ([PMID: 40433254](https://pubmed.ncbi.nlm.nih.gov/40433254/)).

### Prognostic factors

Age at presentation and at start of treatment is the one documented prognostic factor. In 193 conservatively treated children, "In cases of failure, patients were older at diagnosis and at the beginning of the treatment" and "In cases of failure, ROM decreased from the first to the second examination" ([PMID: 29580094](https://pubmed.ncbi.nlm.nih.gov/29580094/)). A falling range of motion under conservative treatment predicts failure and should prompt escalation.

<i class="fa-circle-xmark"></i> No prognostic biomarker exists.

---

## 12. Treatment

### <i class="fa-circle-xmark"></i> Pharmacotherapy

**No drug treats DA10.** No pharmacological agent targets the condition, no pharmacogenomic consideration applies, and PharmGKB and CPIC hold no entry. DrugBank contains no DA10 indication.

Botulinum toxin type A deserves an explicit negative. It is standard for equinus from calf spasticity in cerebral palsy, where there is "equivalent efficacy of BTX-A and serial casting" with a longer-lasting effect ([PMID: 11851748](https://pubmed.ncbi.nlm.nih.gov/11851748/)). The DA10 deficit is a short tendo calcaneus present from birth with normal tone, so chemodenervation has no target. The idiopathic toe-walking evidence agrees: a systematic review found that botulinum toxin added to casting gave no benefit over casting alone ([PMID: 26709689](https://pubmed.ncbi.nlm.nih.gov/26709689/)). NCIT:C1551 botulinum toxin type A is therefore listed as not indicated.

### <i class="fa-circle-xmark"></i> Advanced therapeutics

No gene therapy, cell therapy, RNA-based therapy, targeted therapy or immunotherapy exists or is in development for DA10, and none can be designed without a causal gene. ClinicalTrials.gov, the EU Clinical Trials Register and WHO ICTRP return no interventional study naming distal arthrogryposis type 10.

### Surgical and interventional treatment

<i class="fa-pills"></i> Treatment is mechanical. No DA10-specific trial exists, so the evidence is borrowed from isolated equinus and idiopathic toe walking. Those series mix aetiologies, which is the main caveat on every number below.

| Intervention | NCIT | Evidence | Outcome |
|---|---|---|---|
| Stretching and physiotherapy | NCIT:C15682 | systematic review ([PMID: 26709689](https://pubmed.ncbi.nlm.nih.gov/26709689/)) | first line, limited long-term effect alone |
| Serial casting | NCIT:C92875 | systematic review ([PMID: 26709689](https://pubmed.ncbi.nlm.nih.gov/26709689/)) | "good evidence for casting and surgery in the treatment of idiopathic toe walking, with only surgery providing long-term results beyond 1 year" |
| Pyramidal insoles and orthoses | NCIT:C50074 | 193 children ([PMID: 29580094](https://pubmed.ncbi.nlm.nih.gov/29580094/)) | 174/193 (90.2%) treated successfully; 8/193 (4.15%) went to surgery after mean 2.72 years; toe walking stopped completely in 50 cases after mean 2.83 years |
| Achilles tendon lengthening, open | NCIT:C51764 | 15 children ([PMID: 16670545](https://pubmed.ncbi.nlm.nih.gov/16670545/)) | 8 degrees plantarflexion contracture to 12 degrees dorsiflexion; stance-phase ankle -8 to 12 degrees; no clinically relevant triceps surae weakness |
| Achilles tendon lengthening, percutaneous | NCIT:C51764 | 19 children over 10 years old ([PMID: 40433254](https://pubmed.ncbi.nlm.nih.gov/40433254/)) | all achieved active dorsiflexion at or above neutral and could voluntarily toe-walk and heel-walk; 14/19 free of involuntary toe walking at mean 30.3 months |
| Percutaneous vs open Z-plasty | NCIT:C51764 | 60 children ([PMID: 42652612](https://pubmed.ncbi.nlm.nih.gov/42652612/)) | mean dorsiflexion gain 30 degrees percutaneous vs 32.5 degrees Z-plasty; return to normal activity 6-7 weeks vs 6-11 weeks (p = 0.024); complications 1/25 vs 4/35 |
| Gastrocnemius recession | NCIT:C157325 | 17 toe walkers, 11 cerebral palsy ([PMID: 33770533](https://pubmed.ncbi.nlm.nih.gov/33770533/)) | ankle dorsiflexion increased across 90% of the gait cycle in toe walkers; medial gastrocnemius muscle-tendon length increased over 78% of the cycle; push-off power generation unaffected |
| Selective percutaneous myofasciotomy | NCIT:C15329 | technique description, level V ([PMID: 42835530](https://pubmed.ncbi.nlm.nih.gov/42835530/)) | proposed minimally invasive alternative, no outcome series |

A direct comparison of Achilles tendon lengthening against Vulpius gastrocnemius recession in 38 subjects found "no significant differences between CP and ITW patients or indications that the surgery affected the groups differently", with peak muscle-tendon lengths increasing after surgery in 84% of limbs and the change in length well correlated with the pre-operative length ([PMID: 19200730](https://pubmed.ncbi.nlm.nih.gov/19200730/)). Procedure choice therefore follows the degree of shortening rather than the diagnosis.

### Supportive care and rehabilitation

Post-operative management is below-knee casting followed by stretching. Six weeks of cast immobilisation "helped achieve good outcomes and caused few complications in children from both study groups" ([PMID: 42652612](https://pubmed.ncbi.nlm.nih.gov/42652612/)). Adapted footwear is worth trying: in a 45-year-old man with arthrogryposis and unsteady barefoot gait, claudication "improved significantly with adapted shoes" ([PMID: 38481879](https://pubmed.ncbi.nlm.nih.gov/38481879/)).

### Treatment algorithm

```dot
digraph treatment {
  rankdir=TB;
  "Fixed plantar flexion\ncontracture, DA10" -> "Stretching, physiotherapy,\npyramidal insoles\n90.2% success, n=193";
  "Stretching, physiotherapy,\npyramidal insoles\n90.2% success, n=193" -> "Range of motion\nimproving?";
  "Range of motion\nimproving?" -> "Continue conservative care,\nreview 6 monthly" [label="yes"];
  "Range of motion\nimproving?" -> "Serial casting" [label="no"];
  "Serial casting" -> "Fixed contracture\npersists";
  "Fixed contracture\npersists" -> "Gastrocnemius recession\n(knee-flexion-dependent\nequinus only)";
  "Fixed contracture\npersists" -> "Achilles tendon lengthening\npercutaneous or Z-plasty\n30 to 32.5 deg gain";
  "Achilles tendon lengthening\npercutaneous or Z-plasty\n30 to 32.5 deg gain" -> "6 weeks below-knee cast,\nthen stretching";
  "Gastrocnemius recession\n(knee-flexion-dependent\nequinus only)" -> "6 weeks below-knee cast,\nthen stretching";
  "6 weeks below-knee cast,\nthen stretching" -> "Plantigrade gait;\nmonitor recurrence\n5/19 occasional at 30 mo";
}
```

<i class="fa-circle-xmark"></i> No combination therapy and no personalised or genotype-guided approach exists. Treatment is identical regardless of genotype because the genotype is unknown.

---

## 13. Prevention

### Primary prevention

<i class="fa-circle-xmark"></i> **Not possible.** DA10 is a germline Mendelian condition with no modifiable risk factor. No vaccination, no risk-factor modification and no behavioural intervention can prevent its occurrence. No prophylactic medication or procedure exists.

### Secondary prevention

Early detection and early treatment is the only operative level. Identifying fixed equinus in an at-risk child before the contracture becomes rigid allows conservative management, which succeeded in 90.2% of 193 children with isolated toe walking and in which failure was associated with older age at diagnosis ([PMID: 29580094](https://pubmed.ncbi.nlm.nih.gov/29580094/)). Within a known DA10 family, examining infants and toddlers for limited passive ankle dorsiflexion is a reasonable cascade measure. There is no population screening programme and no case for one.

### Tertiary prevention

Preventing the secondary consequences of untreated equinus: maintain ankle range of motion with stretching, treat fixed contracture before compensatory proximal adaptation and lumbar hyperlordosis become established, and after surgery avoid over-lengthening, which converts equinus into calcaneal gait.

### Genetic screening and counselling

<i class="fa-dna"></i> Carrier screening, preimplantation genetic diagnosis and prenatal testing are all **unavailable** because no causal variant is known. Genetic counselling is possible and should be offered: the condition is autosomal dominant, so each child of an affected parent has a 50% risk of inheriting the allele. Counselling should state that the condition is non-progressive, does not shorten life, does not affect cognition, and is treatable mechanically. Germline mosaicism should be mentioned as a theoretical consideration for apparently sporadic cases, given that it has been documented for a *MYBPC1* distal arthrogryposis variant ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)).

### Immunisation, public health, environmental intervention

Not applicable. No vaccine, no sanitation measure, no vector control and no environmental exposure is relevant to a Mendelian contracture syndrome.

---

## 14. Other species and natural disease

Parsing the complete OMIA phene table (6,166 records) returns 22 entries matching arthrogryposis, contracture, equinus or tendon. None matches DA10.

### Natural phenotypic analogues, no gene assigned

| OMIA | Phene | Species | NCBI Taxon | Gene |
|---|---|---|---|---|
| OMIA:000990 | Tendons, contracted, congenital | *Bos taurus* | NCBITaxon:9913 | none |
| OMIA:000990 | Tendons, contracted, congenital | *Equus caballus* | NCBITaxon:9796 | none |
| OMIA:002098 | Digital flexor musculotendinous contracture | *Felis catus* | NCBITaxon:9685 | none |
| OMIA:000674 | Muscle contracture | *Bos taurus* | NCBITaxon:9913 | none |
| OMIA:000674 | Muscle contracture | *Oryctolagus cuniculus* | NCBITaxon:9986 | none |

Congenital contracted tendons in calves and foals is the closest natural phenotypic parallel to a congenital short tendo calcaneus. It is a veterinary problem of practical importance: developmental disorders causing foetal malformation are "a significant challenge in bovine obstetrics, often resulting in severe birth complications", with arthrogryposis among the reviewed syndromes ([PMID: 40899133](https://pubmed.ncbi.nlm.nih.gov/40899133/)). No causal gene has been assigned to any of these phenes.

### Genetically solved animal contracture diseases

| OMIA | Gene | Species | Variant | Year |
|---|---|---|---|---|
| OMIA:002022 | *CHRNB1* | *Bos taurus*, Red dairy cattle | c.55delG p.(Ala19Profs*47) | 2016 |
| OMIA:002135 | *AGRN* | *Bos taurus*, Angus | deletion | 2011 |
| OMIA:001953 | *PIGH* | *Bos taurus* | not stated in OMIA | 2015 |
| OMIA:002283 | *KIF21A* | *Sus scrofa* | not stated in OMIA | 2020 |

All four are recessive and cause generalised arthrogryposis multiplex congenita that is lethal or severely disabling. The bovine *CHRNB1* allele is the best characterised: *"Bovine arthrogryposis multiplex congenita (AMC) is a syndromic term for a congenital condition characterized by multiple joint contractures."* and the variant "represents a single base deletion in the first exon of CHRNB1 (c.55delG) introducing a premature stop codon (p.Ala19Profs47*) in the second exon, truncating 96 % of the protein" ([PMID: 27364156](https://pubmed.ncbi.nlm.nih.gov/27364156/)).

### Comparative biology

<i class="fa-scale-balanced"></i> Veterinary genetics has solved the severe, recessive, generalised end of the contracture spectrum and has not touched the mild, dominant, single-tendon end that DA10 occupies. The *CHRNB1* and *AGRN* alleles show that disrupting acetylcholine receptor clustering produces fetal akinesia and fixed contractures, which supports the akinesia model of contracture formation in general and gives independent weight to *CHRNA1* as a regional candidate. They do not model DA10, where movement is preserved, neurological examination is normal and the deficit is confined to ankle dorsiflexion range.

Orthologous genes cannot be listed for DA10 because the human gene is unknown. For the regional candidates: human *TTN* (NCBI Gene 7273) has mouse ortholog *Ttn* (Gene 22138); human *KLHL41* (Gene 10324) has mouse *Klhl41* (Gene 94184) and zebrafish *klhl41a* and *klhl41b*; human *CHRNA1* (Gene 1134) has mouse *Chrna1* (Gene 11435), with bovine *CHRNB1* the paralogous subunit of the same receptor.

### Breed specificity and transmission

No breed-specific DA10-like condition is catalogued, so no Vertebrate Breed Ontology identifier applies. The bovine and equine contracted-tendon phenes are not breed-restricted in OMIA. **DA10 has no zoonotic potential and no cross-species transmission**: it is a germline Mendelian trait, not a transmissible disease.

---

## 15. Model organisms

<i class="fa-circle-xmark"></i> **No model organism, cell line, organoid or iPSC line exists for distal arthrogryposis type 10, and none can be made until the causal variant is identified.** MGI, RGD, ZFIN, FlyBase, WormBase, IMPC, KOMP, IMSR, MMRRC, ATCC and Cellosaurus hold no DA10 model. The Alliance of Genome Resources has no DA10 disease-to-model association.

### Models of the mechanism class

The following models do not model DA10. They establish the physiology that any DA10 mechanism would have to work through, and they are the right starting points if a candidate gene emerges.

| Model | Type | Lesion | Phenotype | Recapitulates DA10? |
|---|---|---|---|---|
| *Ttn*Δ112-158 mouse | mammalian germline deletion | 47 titin I-band spring exons | titin is "the main determinant of skeletal muscle passive stiffness"; 30% increase in serial sarcomere number; compensatory thin filament shortening ([PMID: 30565562](https://pubmed.ncbi.nlm.nih.gov/30565562/)) | <i class="fa-circle-xmark"></i> No. No joint contracture develops |
| *Ttn*Δ219-225 mouse (MGI *Ttn*-tm2.1Mgot) | mammalian germline deletion | PEVK exons 219-225 | passive tension at 3.0 um sarcomere length up 53 ± 11% in soleus and 62 ± 4% in EDL, via a shorter N2A2 isoform; cross-sectional and longitudinal hypertrophy ([PMID: 32547410](https://pubmed.ncbi.nlm.nih.gov/32547410/)) | <i class="fa-circle-xmark"></i> No. Raises passive stiffness in the right muscle, produces no contracture |
| *Drosophila Mhc* DA1 and DA2B knock-in | invertebrate knock-in | *MYH3*-equivalent DA alleles | "reduced power output along with increased stiffness and force production" in indirect flight muscle fibres of DA1 heterozygotes ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)) | Models DA1 and DA2B |
| Zebrafish *smyhc1*R673H | vertebrate knock-in | DA2A *MYH3* equivalent | notochord phenotype normalised by para-aminoblebbistatin ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)) | Models DA2A; shows pharmacological rescue of a gain-of-function contractile allele |
| Zebrafish *klhl41b* CRISPR | vertebrate knockout | *KLHL41* loss | "reduced sarcomere size, defective sarcomere assembly followed by progressive destabilization of sarcomeres, nemaline body formation, and reduced muscle function" ([PMID: 42870309](https://pubmed.ncbi.nlm.nih.gov/42870309/)) | Models recessive nemaline myopathy |
| Bovine *CHRNB1* c.55delG | natural mammalian | NMJ receptor truncation | generalised AMC, multiple joint contractures ([PMID: 27364156](https://pubmed.ncbi.nlm.nih.gov/27364156/)) | <i class="fa-circle-xmark"></i> No. Severe recessive akinesia |

### Model limitations

<i class="fa-triangle-exclamation"></i> The central limitation is shared by all of them: raising passive stiffness in mouse skeletal muscle by shortening the titin spring produces longitudinal hypertrophy and fibre-type shift, and does not produce a fixed joint contracture. Either the mouse compensates by adding sarcomeres in a way the human developing limb does not, or the DA10 lesion acts on tendon length and periarticular connective tissue instead of on sarcomere mechanics. Distinguishing those two is the point of building a DA10 model once the gene is known.

### Research applications once a gene exists

A knock-in mouse carrying the human allele would allow measurement of passive tension against sarcomere length in soleus and gastrocnemius, serial sarcomere counts, tendon length and cross-sectional area, ankle range of motion through growth, and titin isoform composition on low-porosity gels. Patient-derived iPSC myotubes would allow the same measurements in human cells. Neither is possible now.

---

## Mechanistic model and interpretation

The investigation converges on a disease that is well characterised clinically and completely unmapped genetically, and on a published gene assignment that does not survive checking.

### What the evidence supports

| Claim | Status | Basis |
|---|---|---|
| DA10 has no causal gene | <i class="fa-circle-check"></i> Confirmed | `mim2gene_medgen` GeneID `-`; Monarch `causal_gene = []`; HPO `genes = []`; ClinVar count 0 across three queries |
| *TTN* is not supported as the DA10 gene | <i class="fa-circle-check"></i> Confirmed | Ensembl coordinates place *TTN* 869,198 bp (GRCh38) and 4,471 bp (GRCh37) outside the quoted interval; the interval holds 23 protein-coding genes, not one |
| The quoted interval is not a mapping result | <i class="fa-circle-check"></i> Confirmed | It equals 2q31.3 plus 2q32.1 exactly; the founding abstract reports no interval; the 2022 paper gives no primary citation |
| *TTN* lacks the constraint signature of dominant DA genes | <i class="fa-circle-check"></i> Confirmed | missense o/e 0.91 (48.8th percentile), 1,525 observed LoF alleles; raw missense Z 6.98 is a length artefact (slope 1.284 on log10 expected missense) |
| Dominant DA genes are missense-constrained and LoF-tolerant | <i class="fa-circle-check"></i> Confirmed | 9 genes vs 17,310 MANE: length-adjusted missense Z median 84.0th percentile, p = 0.0004, r = +0.682; LOEUF median 22.2nd percentile, p = 0.0139 |
| DA10 is phenotypically separate from the other DA subtypes | <i class="fa-circle-check"></i> Confirmed | max Jaccard 0.086, median 0.028, 4/16 subtypes sharing zero terms across 237 HPO terms in 17 OMIM entries |
| HPO and Monarch APIs misrepresent two DA10 features | <i class="fa-circle-check"></i> Confirmed | HP:0003236 and HP:0001883 are 0/7 in `phenotype.hpoa`, exposed without frequency by both APIs; the primary paper confirms normal CK |
| The DA10 lesion is passive-mechanical | <i class="fa-scale-balanced"></i> Supported by exclusion | normal EMG, normal CK, normal neurological examination, normal strength; no positive evidence, no biopsy ever done |
| Titin spring mechanics is the right mechanism class | <i class="fa-circle-question"></i> Plausible, untested | two mouse models show spring length sets passive stiffness; neither develops contractures |
| *KLHL41* or *CHRNA1* is the DA10 gene | <i class="fa-circle-question"></i> Open | expression and constraint prioritisation only; both known diseases are recessive and severe |

### The synthesis

DA10 is an autosomal dominant congenital shortening of one muscle-tendon unit, transmitted through five generations of one Utah family, with preserved movement, preserved strength, normal electromyography and normal creatine kinase. Those four normal findings exclude the three mechanisms that account for most congenital contractures: motor neuron loss, neuromuscular transmission failure and fibre degeneration. What remains is the passive mechanics of the triceps surae, the resting length at which the muscle-tendon unit sits.

Titin biology supplies the physics. The I-band spring sets passive stiffness, isoform choice sets spring length, and shortening the spring raises passive tension at a given sarcomere length by 53-62% in soleus and extensor digitorum longus. A variant that raised passive tension, or that shifted the set-point for serial sarcomere addition and tendon elongation during growth, would produce exactly the DA10 picture: a short tendo calcaneus with normal contractile function. That mechanism class is sound. Its application to *TTN* is not, for two independent reasons: the interval used to pick *TTN* excludes it, and neither titin spring-deletion mouse develops a contracture.

The population-genetic signature gives the most useful prediction. Dominant distal arthrogryposis genes are selected against missense variation and tolerate heterozygous loss, the footprint of dominant negative and gain-of-function alleles, and it fits the functional work: a *Drosophila MYH3* model shows increased stiffness and force production, and a zebrafish *MYH3* model is rescued by reducing actin-myosin affinity. If DA10 belongs to this family mechanistically, the causal allele is a missense variant in a gene expressed in the triceps surae that controls passive tension or muscle-tendon length, acting by gain of function. That is a specific enough prediction to filter a genome sequencing result.

```dot
digraph synthesis {
  rankdir=LR;
  "DA10: 1 family,\n5 generations,\nAD, gene unknown" -> "Normal EMG";
  "DA10: 1 family,\n5 generations,\nAD, gene unknown" -> "Normal CK\n(0/7)";
  "DA10: 1 family,\n5 generations,\nAD, gene unknown" -> "Normal strength\nand neuro exam";
  "Normal EMG" -> "Not neurogenic";
  "Normal CK\n(0/7)" -> "Not degenerative\nmyopathy";
  "Normal strength\nand neuro exam" -> "Not fetal akinesia\nin the usual sense";
  "Not neurogenic" -> "Passive-mechanical lesion\nof triceps surae MTU";
  "Not degenerative\nmyopathy" -> "Passive-mechanical lesion\nof triceps surae MTU";
  "Not fetal akinesia\nin the usual sense" -> "Passive-mechanical lesion\nof triceps surae MTU";
  "gnomAD: DA genes\nmissense-constrained,\nLoF-tolerant" -> "Predict dominant\nmissense GoF allele";
  "Passive-mechanical lesion\nof triceps surae MTU" -> "Predict dominant\nmissense GoF allele" [style=dashed];
  "Predict dominant\nmissense GoF allele" -> "WGS of Utah pedigree\nand multiplex ITW families";
  "TTN proposal\nPMID 35951140" -> "Interval excludes TTN\nby 869,198 bp" [style=dashed];
  "Interval excludes TTN\nby 869,198 bp" -> "TTN refuted";
}
```

---

## Evidence base

### Primary DA10 literature, 2 papers

| PMID | Role | How it bears on the findings |
|---|---|---|
| [17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) | Founding clinical description, *Am J Med Genet A* 2007 | Supplies the entire phenotype and the inheritance mode: *"We now report on the phenotypic features of a novel DA disorder characterized primarily by plantar flexion contractures in a large five-generation Utah family."*, *"All affected individuals had normal neurological examinations; electromyography and creatinine kinase levels were normal on selected individuals."* and *"We have tentatively labeled this condition distal arthrogryposis type 10 (DA10)."* Reports no mapping interval |
| [35951140](https://pubmed.ncbi.nlm.nih.gov/35951140/) | In silico *TTN* proposal, 2022 | <i class="fa-circle-xmark"></i> Challenged by this report. Its own framing concedes the gap: *"Although ten different types and several subtypes of DAs have been described, the genes associated with each of these DAs are yet to be characterized."* and *"The objective of this study was to identify the candidate gene for DA10 by scrutinizing the protein-protein interaction (PPI) networks using in silico tools."* The quoted interval excludes *TTN* |

### Distal arthrogryposis genetics and classification

[PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/) is the Bamshad classification and the operative diagnostic standard: *"We propose a strict definition of DA and diagnostic criteria for DA disorders."* [PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/) establishes that the DA series involves six genes, none assigned to DA10. [PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/) and [PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/) supply the functional evidence for gain of function in *MYH3* disease that the constraint analysis predicts. [PMID: 36069346](https://pubmed.ncbi.nlm.nih.gov/36069346/) (*TNNI2*), [PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/) (*MYBPC1*, with germline mosaicism), [PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/) (*MYL11* DA1C found on 7-year exome re-analysis), [PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/), [PMID: 35906671](https://pubmed.ncbi.nlm.nih.gov/35906671/) and [PMID: 36317804](https://pubmed.ncbi.nlm.nih.gov/36317804/) (*PIEZO2* DA3 and DA5), [PMID: 35169139](https://pubmed.ncbi.nlm.nih.gov/35169139/) (*MYH3* and TGF-beta), [PMID: 42998217](https://pubmed.ncbi.nlm.nih.gov/42998217/) and [PMID: 42211024](https://pubmed.ncbi.nlm.nih.gov/42211024/) (*MYBPC1* spectrum) define the subtypes DA10 must be distinguished from.

### Titin and passive stiffness

[PMID: 30565562](https://pubmed.ncbi.nlm.nih.gov/30565562/) and [PMID: 32547410](https://pubmed.ncbi.nlm.nih.gov/32547410/) are the two mouse spring-deletion models that carry the mechanism. [PMID: 14609029](https://pubmed.ncbi.nlm.nih.gov/14609029/) establishes titin isoform switching as the normal stiffness-setting mechanism. [PMID: 36989971](https://pubmed.ncbi.nlm.nih.gov/36989971/), [PMID: 17148202](https://pubmed.ncbi.nlm.nih.gov/17148202/) and [PMID: 28915917](https://pubmed.ncbi.nlm.nih.gov/28915917/) give the wider context of titin mechanics and of how passive tension rises in human myopathy. [PMID: 36495114](https://pubmed.ncbi.nlm.nih.gov/36495114/) and [PMID: 37497165](https://pubmed.ncbi.nlm.nih.gov/37497165/) show that *TTN* contracture phenotypes in humans are recessive and severe: *"TTN, the largest known gene in the human genome, has been known to be associated with autosomal dominant dilated cardiomyopathy. However, homozygote and compound heterozygote pathogenic variants with recessive inheritance have rarely been reported."*

### Regional candidates

[PMID: 28826497](https://pubmed.ncbi.nlm.nih.gov/28826497/), [PMID: 30986853](https://pubmed.ncbi.nlm.nih.gov/30986853/), [PMID: 24268659](https://pubmed.ncbi.nlm.nih.gov/24268659/) and [PMID: 42870309](https://pubmed.ncbi.nlm.nih.gov/42870309/) establish *KLHL41* as a sarcomeric disease gene with a defined mechanism, which is why expression-based re-prioritisation of the region puts it first.

### Toe walking, differential diagnosis and treatment

[PMID: 37091313](https://pubmed.ncbi.nlm.nih.gov/37091313/), [PMID: 27370652](https://pubmed.ncbi.nlm.nih.gov/27370652/) and [PMID: 26872463](https://pubmed.ncbi.nlm.nih.gov/26872463/) define the familial idiopathic toe-walking population as the reservoir hypothesis. [PMID: 29309384](https://pubmed.ncbi.nlm.nih.gov/29309384/) supplies the referral-bias caveat (62% neurological aetiology after orthopaedic referral). [PMID: 41551139](https://pubmed.ncbi.nlm.nih.gov/41551139/) characterises *PMP22*-related toe walking as a distinct mimic. [PMID: 26709689](https://pubmed.ncbi.nlm.nih.gov/26709689/), [PMID: 29580094](https://pubmed.ncbi.nlm.nih.gov/29580094/), [PMID: 16670545](https://pubmed.ncbi.nlm.nih.gov/16670545/), [PMID: 40433254](https://pubmed.ncbi.nlm.nih.gov/40433254/), [PMID: 42652612](https://pubmed.ncbi.nlm.nih.gov/42652612/), [PMID: 33770533](https://pubmed.ncbi.nlm.nih.gov/33770533/), [PMID: 19200730](https://pubmed.ncbi.nlm.nih.gov/19200730/), [PMID: 11675556](https://pubmed.ncbi.nlm.nih.gov/11675556/) and [PMID: 42835530](https://pubmed.ncbi.nlm.nih.gov/42835530/) supply the entire treatment evidence base. [PMID: 11851748](https://pubmed.ncbi.nlm.nih.gov/11851748/) is the botulinum toxin comparator that does not transfer to DA10.

### Arthrogryposis context, outcomes and animal disease

[PMID: 42353834](https://pubmed.ncbi.nlm.nih.gov/42353834/) gives the fetal akinesia framework and the 1 in 3000-5000 class incidence. [PMID: 26499455](https://pubmed.ncbi.nlm.nih.gov/26499455/), [PMID: 39436578](https://pubmed.ncbi.nlm.nih.gov/39436578/), [PMID: 9260644](https://pubmed.ncbi.nlm.nih.gov/9260644/) and [PMID: 38481879](https://pubmed.ncbi.nlm.nih.gov/38481879/) give long-term outcome and quality-of-life data for generalised arthrogryposis, used here to show why those data do not apply to DA10. [PMID: 27364156](https://pubmed.ncbi.nlm.nih.gov/27364156/) and [PMID: 40899133](https://pubmed.ncbi.nlm.nih.gov/40899133/) cover the natural animal disease.

### Evidence source types

| Type | Count and use |
|---|---|
| <i class="fa-heart-pulse"></i> Human clinical | 1 paper on DA10 itself (n = 17 affected individuals), plus about 20 papers on the differential diagnosis and treatment, all in non-DA10 populations |
| <i class="fa-microscope"></i> Model organism | 6 papers: 2 mouse titin alleles, 1 *Drosophila MYH3*, 2 zebrafish (*smyhc1*, *klhl41b*), 1 natural bovine *CHRNB1* |
| <i class="fa-vial"></i> In vitro | 2 papers: *KLHL41*-NRAP ubiquitination biochemistry, human skinned myofibre mechanics |
| <i class="fa-database"></i> Computational and database | The *TTN* proposal itself, plus the original analyses here: Ensembl coordinates, gnomAD v4.0 constraint across 17,310 MANE genes, Human Protein Atlas expression across 95 genes, `phenotype.hpoa` across 17 OMIM entries, the 6,166-record OMIA phene table |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The disease is one family.** Every frequency in this report has a denominator of 7 or 17 individuals from one Utah pedigree reported in 2007. Penetrance, expressivity, sex ratio, prevalence and natural history beyond childhood are all unmeasured. A second independent family has never been reported.

<i class="fa-triangle-exclamation"></i> **No tissue has ever been examined.** There is no muscle biopsy, no tendon histology, no imaging study and no molecular profiling from any DA10 patient. The passive-mechanical mechanism is supported entirely by exclusion (normal EMG, normal CK, normal strength) and has no positive evidence.

<i class="fa-triangle-exclamation"></i> **The mapping interval has no primary source.** The 2022 paper cites "previously reported genomic coordinates" without naming a publication, and the founding abstract contains no interval. The 2q31.3-q32.1 window may be a misremembering, a misconversion, or a report in a source not indexed by its abstract. The regional analyses here (expression ranking across 2q31.1-q32.1, the 23-gene content of the quoted window) are conditional on a locus assignment that is itself unverified. If the true linkage interval is elsewhere, or if no linkage study was ever done, all regional prioritisation falls away and only the negative result about *TTN* stands.

<i class="fa-triangle-exclamation"></i> **The constraint analysis assumes DA10 belongs with the other DA genes.** The nine-gene training set is small, and the phenotype analysis showed DA10 is near-disjoint from the other subtypes. If DA10 is mechanistically a tendon or connective-tissue disease instead of a sarcomere disease, the missense-constrained gain-of-function prediction does not apply to it.

<i class="fa-triangle-exclamation"></i> **Treatment evidence is borrowed and the source cohorts are mixed.** Every outcome number in section 12 comes from idiopathic toe-walking or isolated equinus series in which 62% of neurology-referred patients had a neurological aetiology. Those are not clean estimates for a Mendelian short-Achilles phenotype.

<i class="fa-triangle-exclamation"></i> **Orphanet epidemiology is missing, not zero.** Six epidemiology endpoints return HTTP 404 while the entity endpoint returns 200, which establishes that no record exists rather than that prevalence is negligible.

<i class="fa-circle-question"></i> **Open questions:** Is the contracture in the muscle, the tendon or the joint capsule? Does the Utah family still exist and is DNA available? Is DA10 a distinct entity or the severe tail of familial idiopathic toe walking? Does the phenotype change in adulthood? Are the milder proximal contractures part of the same allele's effect or incidental?

---

## Proposed follow-up

1. <i class="fa-dna"></i> **Genome sequencing of the original Utah pedigree.** This is the single action that would resolve the entry. Whole genome sequencing of three or more affected individuals across at least two meioses, with linkage or identity-by-descent analysis, filtered first for heterozygous missense variants in genes expressed in skeletal muscle and tendon. Do not restrict to the published 2q window. If the family is not traceable, record that in the knowledge base as the reason the gene remains unknown.

2. <i class="fa-magnifying-glass"></i> **Sequence multiplex familial idiopathic toe-walking pedigrees.** The 42% family-positive rate in 836 toe walkers and the 16.9% panel-positive rate in 89 children make this the richest available source of candidate DA10 families. Select for vertical transmission over at least two generations, fixed equinus with the knee both extended and flexed, normal creatine kinase, normal nerve conduction and no pes cavus, then run trio or quad genome sequencing. Shared-gene analysis across several such families would substitute for the power a single pedigree lacks.

3. <i class="fa-flask"></i> **Filter candidate variants with the constraint prediction.** Rank variants by length-free missense depletion percentile of the gene in gnomAD v4 instead of raw missense Z, require skeletal muscle or tendon expression, and prioritise predicted dominant negative or gain-of-function mechanisms. Genes with a LOEUF in the tolerant half and a missense o/e in the constrained quartile are the target class.

4. <i class="fa-vial"></i> **Test the passive-mechanical hypothesis in patient tissue.** If a DA10 family consents to biopsy at the time of Achilles tendon lengthening, measure passive tension against sarcomere length in skinned fibres from gastrocnemius, count serial sarcomeres, and resolve titin isoform composition on low-porosity polyacrylamide gels. Raised passive tension at matched sarcomere length with normal histology would confirm the mechanism class and would be the first positive evidence for it.

5. <i class="fa-database"></i> **Correct the downstream records.** Submit the coordinate discrepancy to Monarch and to any resource propagating *TTN* as the DA10 gene. Report to the HPO and Monarch maintainers that HP:0003236 and HP:0001883 are exposed without their 0/7 frequency, which inverts their meaning. Advise rare-disease ingestion pipelines to parse `phenotype.hpoa` frequencies directly.

6. <i class="fa-book-open"></i> **Locate the source of the 2q interval.** Retrieve the full text of PMID 35951140 and of the 2007 paper, and any conference abstract or thesis from the Bamshad group, to establish whether a linkage study was ever performed and what interval it produced. The whole regional candidate analysis hangs on this.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist da10 region gtex](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_da10_region_gtex.csv)
- [OpenScientist da10 region prioritization](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_da10_region_prioritization.csv)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_10-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 50 |
| On topic | 14 |
| Off topic | 8 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:28826497` (5 mentions) - KLHL41 stabilizes skeletal muscle sarcomeres by nonproteolytic ubiquitination.
  - shared terms: disease, muscle
- `PMID:27370652` (7 mentions) - Idiopathic Toe Walking: Family Predisposition and Gender Distribution.
  - shared terms: family, affected
- `PMID:37091313` (7 mentions) - NGS-Panel Diagnosis Developed for the Differential Diagnosis of Idiopathic Toe Walking and Its Application for the Investigation of Possible Genetic Causes for the Gait Anomaly.
  - shared terms: variant, condition
- `PMID:41132621` (3 mentions) - Intramuscular hemangioma presenting as ankle equinus deformity in a pediatric patient: a case report and literature review.
  - shared terms: muscle, tendon
- `PMID:26499455` (5 mentions) - Long-term outcome for patients with arthrogryposis multiplex congenita.
  - shared terms: arthrogryposis
- `PMID:11851748` (5 mentions) - Botulinum toxin type A in the management of equinus in children with cerebral palsy: an evidence-based economic evaluation.
  - shared terms: exist
- `PMID:17148202` (3 mentions) - Modulation of passive force in single skeletal muscle fibres.
  - shared terms: muscle, passive
- `PMID:11675556` (3 mentions) - Simplified approach to idiopathic toe-walking.
  - shared terms: tendon, exist

Weighed against this report's own most characteristic terms: `da10`, `class`, `contracture`, `gene`, `arthrogryposis`, `normal`, `family`, `dominant`, `disease`, `variant`, `distal`, `allele`, `affected`, `muscle`, `fa-circle-xmark`, `ttn`, `tendon`, `condition`, `exist`, `passive`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 47 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 14 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0016675` (3 mentions) - the report calls it "<i class="fa-database"></i> MONDO"; MONDO calls it **distal arthrogryposis type 10**
- `DOID:0111593` (1 mention) - the report calls it "DOID"; DOID calls it **distal arthrogryposis type 10**
- `UBERON:0001514` (1 mention) - the report calls it "Calcaneal (Achilles) tendon"; UBERON calls it **descending aorta**
- `UBERON:0008188` (1 mention) - the report calls it "Hamstring muscle group"; UBERON calls it **tendon of biceps brachii**
- `UBERON:0001424` (1 mention) - the report calls it "Wrist joint"; UBERON calls it **ulna**
- `UBERON:0001465` (1 mention) - the report calls it "Elbow joint"; UBERON calls it **knee**
- `CL:0002372` (1 mention) - the report calls it "Slow type I skeletal muscle fibre"; CL calls it **myotube**
- `CL:0000057` (1 mention) - the report calls it "Fibroblast of connective tissue"; CL calls it **fibroblast**
- `NCIT:C15682` (1 mention) - the report calls it "Stretching and physiotherapy"; NCIT calls it **Dose-Rate**
- `NCIT:C92875` (1 mention) - the report calls it "Serial casting"; NCIT calls it **Second Stage of Labor**
- `NCIT:C50074` (1 mention) - the report calls it "Pyramidal insoles and orthoses"; NCIT calls it **Monitor Device**
- `NCIT:C51764` (3 mentions) - the report calls it "Achilles tendon lengthening, open", "Achilles tendon lengthening, percutaneous", "Percutaneous vs open Z-plasty"; NCIT calls it **Needle Biopsy of Kidney**
- `NCIT:C157325` (1 mention) - the report calls it "Gastrocnemius recession"; NCIT calls it **Feel Left Out When with a Group of Friends Due to Hearing Problem Question**
- `NCIT:C15329` (1 mention) - the report calls it "Selective percutaneous myofasciotomy"; NCIT calls it **Surgical Procedure**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001383` (1 mention) - the report calls it "Gastrocnemius muscle"; UBERON calls it **muscle of leg**, and lists "leg muscle" among its other names
- `UBERON:0001485` (1 mention) - the report calls it "Ankle joint"; UBERON calls it **knee joint**
- `UBERON:0004252` (1 mention) - the report calls it "Hindlimb musculature"; UBERON calls it **hindlimb stylopod muscle**
- `UBERON:0003695` (1 mention) - the report calls it "Interphalangeal joint of manus"; UBERON calls it **metacarpophalangeal joint**
- `UBERON:0001464` (1 mention) - the report calls it "Hip joint"; UBERON calls it **hip**, and lists "hip region" among its other names
- `UBERON:0006448` (1 mention) - the report calls it "Lumbar vertebral region"; UBERON calls it **L1 segment of lumbar spinal cord**, and lists "first lumbar spinal cord segment" among its other names
- `CL:0000188` (1 mention) - the report calls it "Skeletal muscle fibre"; CL calls it **cell of skeletal muscle**, and lists "skeletal muscle cell" among its other names
- `CL:0000190` (1 mention) - the report calls it "Fast type II skeletal muscle fibre"; CL calls it **fast muscle cell**
- `CL:0000388` (1 mention) - the report calls it "Tendon cell (tenocyte)"; CL calls it **tendon cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C51764` - called "Achilles tendon lengthening, open", "Achilles tendon lengthening, percutaneous", "Percutaneous vs open Z-plasty"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `OMIA`.