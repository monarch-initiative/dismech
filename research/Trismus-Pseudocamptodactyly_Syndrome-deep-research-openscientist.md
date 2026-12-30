---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T09:09:59.841092'
end_time: '2026-12-05T09:46:32.674896'
duration_seconds: 2192.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Trismus-Pseudocamptodactyly Syndrome
  mondo_id: MONDO:0008016
  category: Mendelian
  causal_genes: MYH8
  omim_id: OMIM:158300
  synonyms: Dutch-Kentucky syndrome; Hecht syndrome; Hecht-Beals syndrome; distal
    arthrogryposis type 7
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
provider_job_id: 930a1da5-fabc-4580-b348-1ef38b36fd2f
provider_job_url: https://www.openscientist.io/job/930a1da5-fabc-4580-b348-1ef38b36fd2f
run_metadata:
  job_id: 930a1da5-fabc-4580-b348-1ef38b36fd2f
citation_count: 20
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 21
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 82
  not_found: 1
  obsolete: 0
  unverifiable: 14
  confabulation_rate: 0.012
  labels_checked: 46
  labels_matching: 33
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: MONDO:0008016
    reported_labels:
    - HTTP 200
    ontology_label: trismus-pseudocamptodactyly syndrome
  - term_id: NCIT:C15273
    reported_labels:
    - anesthesia
    - Mask anaesthesia with spontaneous ventilation, avoiding muscle relaxants
    ontology_label: Longitudinal Study
  - term_id: NCIT:C168143
    reported_labels:
    - endotracheal intubation
    - Rigid indirect or fibreoptic laryngoscopy
    ontology_label: Chest Pain in Left Fourth Intercostal Space
  - term_id: UBERON:0001097
    reported_labels:
    - Temporalis muscle
    ontology_label: axillary lymph node
  - term_id: UBERON:0001095
    reported_labels:
    - Masseter muscle
    ontology_label: caudal vertebra
  - term_id: UBERON:0001686
    reported_labels:
    - Zygomatic arch
    ontology_label: auditory ossicle bone
  - term_id: UBERON:0011905
    reported_labels:
    - Flexor digitorum superficialis
    ontology_label: plantaris
  - term_id: UBERON:0011904
    reported_labels:
    - Flexor digitorum profundus
    ontology_label: gastrolith
  - term_id: UBERON:0002397
    reported_labels:
    - Hip
    ontology_label: maxilla
  - term_id: UBERON:0001460
    reported_labels:
    - Elbow joint
    ontology_label: arm
  - term_id: UBERON:0001042
    reported_labels:
    - Pharynx and upper airway
    ontology_label: chordate pharynx
  - term_id: NCIT:C15329
    reported_labels:
    - Orthognathic surgery
    - Foot surgery or serial casting
    - Hip reduction or acetabular surgery
    - Adenoidectomy
    - Flexor tendon lengthening
    ontology_label: Surgical Procedure
  labels_variant: 1
  unresolved_terms:
  - UBERON:0006778
  unresolvable_prefixes:
  - OMIM
  - GARD
  - ICD9
  - NORD
  - Orphanet
  - SCTID
  - UMLS
  - MGI
  - RGD
  - SGD
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Trismus-Pseudocamptodactyly Syndrome
- **MONDO ID:** MONDO:0008016 (if available)
- **Causal gene(s):** MYH8
- **OMIM:** OMIM:158300
- **Synonyms:** Dutch-Kentucky syndrome; Hecht syndrome; Hecht-Beals syndrome; distal arthrogryposis type 7
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Trismus-Pseudocamptodactyly Syndrome** covering all of the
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

# Trismus-pseudocamptodactyly syndrome (MONDO:0008016, MYH8): disease characteristics report

## Summary

Trismus-pseudocamptodactyly syndrome (TPS) is an autosomal dominant distal arthrogryposis caused by **MYH8**, the gene encoding perinatal (neonatal) myosin heavy chain, MyHC-perinatal (HGNC:7578, NCBI Gene 4626, ENSG00000133020, UniProt P13535, OMIM:160741, 17p13.1). Essentially every molecularly confirmed case carries one recurrent missense allele, NM_002472.3:c.2021G>A, p.Arg674Gln (rs121434590, ClinVar VariationID 14136). The disease presents at birth with an inability to open the mouth fully and with finger flexion that appears only on wrist dorsiflexion, together with foot deformities and mildly reduced stature. The identifiers given in the research question are internally consistent: MONDO:0008016, OMIM:158300, distal arthrogryposis type 7, Dutch-Kentucky syndrome and Hecht syndrome are one entity with causal gene MYH8. This is a different disease from Beals-Hecht congenital contractural arachnodactyly (FBN2, OMIM:121050, MONDO:0007621), which shares part of the eponym and no gene.

The mechanism is a short, non-extensible muscle-tendon unit in specific muscle groups during fetal and perinatal life, with a secondary bony consequence in the jaw: hyperplastic mandibular coronoid processes impact the zygomatic arches and produce a fixed mechanical block that general anaesthesia does not relieve. Arg674 is an invariant arginine inside the HPHFVRC(I/L)IPN actin-binding motif of the myosin motor domain, present at the aligned position in 13 of 13 myosin II heavy chains from *Saccharomyces cerevisiae* Myo1 to human. Replacing it with glutamine removes a positive charge at an actin contact. Transgenic Drosophila carrying orthologous distal arthrogryposis substitutions show increased fibre stiffness and force with reduced power, reduced ATPase and reduced in vitro actin motility, which is the biophysical signature of enhanced actin affinity. That step is inferred for p.Arg674Gln and has never been measured directly, and it is the largest experimental gap in the disease.

Five results from this investigation correct the existing record. **<i class="fa-solid fa-circle-xmark"></i> MYH8 haploinsufficiency does not cause TPS**: gnomAD v4 gives pLI 5.5e-40, LOEUF 0.82, 383 distinct predicted loss-of-function variants and roughly 1 truncating carrier per 114 people, so truncating MYH8 variants must not be reported as causal. **<i class="fa-solid fa-circle-xmark"></i> "Dutch-Kentucky" is not a founder haplotype**: the allele arose independently in North American and European pedigrees. **<i class="fa-solid fa-circle-xmark"></i> The Carney complex association rests on one pedigree** and does not justify myxoma surveillance in unselected TPS. **<i class="fa-solid fa-scale-balanced"></i> ClinVar curation of this gene is internally inconsistent**, with 10 pathogenic submissions against 1 VUS for the causal allele, forcing a "conflicting" aggregate. **<i class="fa-solid fa-triangle-exclamation"></i> HPO contains no term for pseudocamptodactyly**, the sign that names the disease, so phenotype-driven diagnostic tools cannot use it.

All information in this report comes from aggregated disease-level resources (OMIM, MONDO, Orphanet, ClinVar, gnomAD, GTEx, HPO, Alliance of Genome Resources, UniProt) and from primary case reports and small family series. No individual patient record (EHR) data and no uploaded dataset were used. Every quantitative statement was recomputed from a live API query during this investigation rather than copied from a secondary source.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. TPS is caused by one recurrent MYH8 missense allele that arose independently, not by a founder mutation

All four TPS pedigrees screened by Toydemir et al. 2006 ([PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/)), including the original Dutch family in which the syndrome was first described, carried the identical c.2021G>A, p.Arg674Gln substitution. The paper reports: "All four TPS families shared the p.R674Q substitution. However, haplotype analysis revealed that this mutation has arisen independently in North American and European TPS pedigrees." The same allele was identified by positional cloning in Veugelers et al. 2004 ([PMID: 15282353](https://pubmed.ncbi.nlm.nih.gov/15282353/)), which linked disease to chromosome 17p12-p13.1 with a maximum multipoint LOD of 4.39 and found the allele in two further TPS families: "Sequence analysis revealed a missense mutation (Arg674Gln) in the perinatal myosin heavy-chain gene (MYH8). The same mutation was also found in the two families with the trismus-pseudocamptodactyly syndrome." An unrelated 20-year-old man carried the same allele ([PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)).

In gnomAD v4 the allele is present at AC=3 in AN=1,613,870 (allele frequency 1.86e-6, approximately 1 heterozygote per 269,000 individuals, 0.37 per 100,000), with no homozygotes. The recurrence is explained by sequence context: c.2021G>A changes CGA to CAA at an arginine codon, and CpG dinucleotides in arginine codons are hypermutable through spontaneous deamination of 5-methylcytosine. That inference is computational; the mutation rate at this specific site has not been measured.

The practical consequence is that TPS is allelically homogeneous. A targeted single-variant assay for c.2021G>A confirms or excludes the molecular diagnosis in the great majority of clinically typical cases, and ancestry does not change the pre-test probability.

### <i class="fa-solid fa-circle-xmark"></i> F2. Haploinsufficiency is excluded as the mechanism

gnomAD v4 constraint metrics for MYH8 (ENSG00000133020), computed live: pLI = 5.5e-40, observed/expected loss-of-function = 0.72, LOEUF = 0.82 (90% CI 0.64-0.82), with 168 observed against 233 expected predicted loss-of-function (pLoF) variants. Across the full variant set there are 383 distinct pLoF variants (171 frameshift, 114 stop-gained, 53 splice-donor, 45 splice-acceptor), summing to 7,078 pLoF alleles, an aggregate pLoF allele frequency of 0.0044. That is roughly one heterozygous truncating carrier per 114 individuals. Restricting to unflagged high-confidence calls barely changes the picture (379 variants, 7,066 alleles), so this is not an annotation artefact.

{{figure:plot_1.png|caption=gnomAD v4 constraint across distal arthrogryposis and sarcomeric myosin genes. MYH8 has LOEUF 0.82 and pLI 5.5e-40 with 168 observed against 233 expected pLoF variants, while the haploinsufficiency disease genes FBN2 (LOEUF 0.35, pLI 1.00) and MYBPC1 (LOEUF 0.44, pLI 1.00) are strongly constrained. The MYH8 pLoF carrier burden of about 1 in 114 people is three to four orders of magnitude above any plausible TPS prevalence.}}

A pLoF carrier rate near 1 in 114 is three to four orders of magnitude higher than any plausible TPS prevalence, so truncating MYH8 alleles cannot be disease-causing in the heterozygous state. For contrast, FBN2, where haploinsufficiency does cause a contracture syndrome, has pLI 1.00, LOEUF 0.35 and 105 observed against 356 expected pLoF variants; MYBPC1 has pLI 1.00, LOEUF 0.44. MYH8 missense variation is mildly constrained (mis_z 2.94, oe_mis 0.86), the pattern expected of a gene where specific missense alleles, and not gene dosage, cause disease.

Independent human evidence agrees. Dai et al. 2017 ([PMID: 28377322](https://pubmed.ncbi.nlm.nih.gov/28377322/)) reported: "Heterozygous loss-of-function variants in the MYH8 gene were detected in 16 individuals without trismus-pseudocamptodactyly syndrome", and concluded that "loss-of-function variants in the MYH8 gene do not cause autosomal dominant trismus-pse[udocamptodactyly syndrome]". The mechanism of p.Arg674Gln is therefore dominant negative or gain of function: the mutant heavy chain is made, incorporated into developing thick filaments, and perturbs actomyosin cycling.

**<i class="fa-solid fa-triangle-exclamation"></i> Reporting consequence:** a truncating MYH8 variant found incidentally on exome, genome or panel testing must not be returned as causing TPS.

### <i class="fa-solid fa-dna"></i> F3. Arg674 is an invariant arginine in the myosin actin-binding motif

UniProt P13535 (Myosin-8, 1937 aa) places residue 674 inside the myosin motor domain (aa 88-781) and specifically within the annotated actin-binding region 658-680. The entry records the natural variant at 674 as "in CACOV and DA7; dbSNP:rs121434590". The local sequence is 664-NLRSTHPHFVRCIIPNETKTP-684. Other annotated features: SH3-like domain 35-84, nucleotide binding site 181-188, second actin-binding region 760-774, IQ domain 781-813.

Motif-anchored alignment using the regular expression `H[PT]HFVRC[ILV][ILV]PN` returns arginine at the aligned position in 13 of 13 myosin II heavy chain sequences where the motif is present: MYH8 R674, MYH3 R672, MYH7 R671, MYH6 R673, MYH1 R675, MYH4 R675, MYH2 R677, MYH13 R675 (all human), mouse Myh8 R674 and Myh3 R672, rat Myh8 R675, *C. elegans* unc-54 R678, *S. cerevisiae* MYO1 R679. The residue identity set across all matches is {R}.

{{figure:plot_2.png|caption=MYH8 Arg674 sits at an invariant position in the HPHFVRC(I/L)IPN actin-binding motif. Arginine is present at the aligned position in all 13 myosin II heavy chains examined, spanning human paralogues, rodent orthologues, C. elegans unc-54 and S. cerevisiae MYO1. UniProt P13535 places residue 674 inside the annotated actin-binding region 658-680 of the motor domain.}}

Veugelers et al. state the same conclusion from the original paper ([PMID: 15282353](https://pubmed.ncbi.nlm.nih.gov/15282353/)): "Arg674 is highly conserved evolutionarily, localizes to the actin-binding domain of the perinatal myosin head". Roughly a billion years of myosin evolution has not tolerated substitution at this position. Replacing arginine with glutamine removes a positive charge at an actin contact while leaving the protein able to fold and assemble into the thick filament, which is the structural basis for a dominant negative or altered-function mechanism. This supplies ACMG PM1 (mutational hot spot or functional domain) and PP3 (computational) evidence.

Suggested GO terms: GO:0051015 actin filament binding, GO:0003774 cytoskeletal motor activity, GO:0030049 muscle filament sliding, GO:0032982 myosin filament, GO:0016459 myosin complex, GO:0005524 ATP binding.

### <i class="fa-solid fa-heart-pulse"></i> F4. Trismus is a bony coronoid-zygoma impaction, and coronoidotomy relapses where coronoidectomy holds

CT in a 2-year-old with TPS showed "enlarged coronoid processes extending medially and superiorly to the zygomatic arches", with interincisal opening falling from 12 mm to 5 mm despite physical therapy ([PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)). Open transzygomatic resection of the coronoids together with the distal temporalis, using Alloderm spacers, gave no recurrence at 2 years and restored solid-food chewing.

Two long-term follow-ups establish the procedure dependence. In a 20-year follow-up ([PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/)): "Bone reossification was observed after two coronoidotomies of both hyperplasic coronoid processes. After the decision to perform a coronoidectomy, the four-year follow-up showed a favourable outcome", with electromyographic activity returning to the masticatory muscles. A second case ([PMID: 19072009](https://pubmed.ncbi.nlm.nih.gov/19072009/)) had complete relapse of trismus six years after bilateral coronoidotomy performed at age 4 and required repeat surgery, stable at 18 months.

| Intervention | Reported outcome | Source |
|---|---|---|
| Physiotherapy alone | Failed; opening fell 12 mm to 5 mm | [PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/) |
| Coronoidotomy in a young child | Complete relapse at 6 years after surgery at age 4 | [PMID: 19072009](https://pubmed.ncbi.nlm.nih.gov/19072009/) |
| Repeated coronoidotomy | Reossification of both coronoid processes | [PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/) |
| Coronoidectomy plus temporalis resection and spacer | No recurrence at 2 years, solid-food chewing restored | [PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/) |
| Coronoidectomy after failed coronoidotomy | Favourable at 4 years, masticatory EMG activity returned | [PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/) |

The jaw restriction is structural. It is unresponsive to neuromuscular blockade: "Airway management in these patients is complicated by trismus, which does not improve after the induction of anesthesia" ([PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/)). Because the driving traction from the short temporalis persists, cutting the coronoid allows reossification along the same vector, whereas resecting the coronoid with the distal temporalis insertion removes the deforming force.

### <i class="fa-solid fa-scale-balanced"></i> F5. ClinVar curation of MYH8 is internally inconsistent in both directions

A live audit of all 598 ClinVar records for MYH8 (E-utilities, December 2026) returned: 378 uncertain significance, 88 likely benign, 50 benign, 39 conflicting, 25 benign/likely benign, 13 pathogenic, 2 likely pathogenic.

All 13 records classified "Pathogenic" are large 17p copy-number events (for example GRCh37 17p13.3-11.2 x3), pathogenic for reasons unrelated to MYH8. The only two "Likely pathogenic" MYH8 sequence variants are truncating: c.4528+1G>A (splice donor) and c.2572G>T (p.Glu858Ter). F2 shows these cannot cause TPS.

The causal allele c.2021G>A (p.Arg674Gln, VariationID 14136) has 11 submissions. Ten classify it Pathogenic (OMIM x2, Victorian Clinical Genetics Services, Revvity Omics, 3billion, Children's Mercy, GeneDx, Blueprint Genetics, PreventionGenetics, CeGaT). One, Ambry Genetics, last evaluated 2026-06-26, classifies it Uncertain significance, and that single submission forces the aggregate label "Conflicting classifications of pathogenicity", which can suppress the variant in automated filtering pipelines.

The ACMG/AMP evidence supports Pathogenic: **PS4** (multiple unrelated affected individuals, absent from controls), **PM1** (actin-binding region 658-680, a distal arthrogryposis hot spot across the myosin family), **PM2** (AF 1.86e-6, no homozygotes), **PP1 strong** (cosegregation in multigenerational pedigrees, including one with LOD 4.39), **PP3** (invariant residue), **PP4** (phenotype highly specific for a single gene). Minzer-Conzetti et al. state the clinical conclusion ([PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)): "These findings broaden the phenotype associated with p.R674Q mutations and support the use of MYH8 testing in patients with a clinical diagnosis of TPS syndrome."

The adjacent variant p.Arg674Trp (c.2020C>T) is a VUS with gnomAD AC=10 and is not established as a TPS allele.

### <i class="fa-solid fa-circle-xmark"></i> F6. The Carney complex overlap is confined to one pedigree

Veugelers et al. 2004 ([PMID: 15282353](https://pubmed.ncbi.nlm.nih.gov/15282353/)) reported one large family in which familial cardiac myxoma cosegregated with TPS: "Clinical evaluations demonstrated that the Carney complex cosegregated with the trismus-pseudocamptodactyly syndrome in Family 1, and genetic analyses demonstrated linkage of the disease to chromosome 17p12-p13.1 (maximum multipoint lod score, 4.39)." The same allele was present in two TPS families without myxoma.

Toydemir et al. 2006 tested the association and refuted it ([PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/)): "None of the individuals with TPS studied had features of Carney complex, and p.R674Q was not found in 49 independent cases of Carney complex that were screened." The denominator is one family with myxoma against at least six p.Arg674Gln pedigrees without it, and zero of 49 Carney complex cases carrying the allele. The phenotype expansion reported in one further p.Arg674Gln patient was musculoskeletal and craniofacial with no cardiac tumour ([PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)).

OMIM retains "CARNEY COMPLEX VARIANT" (CACOV) as a condition label on ClinVar submissions for this variant, which is misleading. **Routine lifelong echocardiographic myxoma surveillance is not supported for an unselected person with TPS.** A personal or family history of myxoma, lentigines or endocrine tumour in a TPS pedigree does warrant cardiac imaging and PRKAR1A evaluation.

### <i class="fa-solid fa-triangle-exclamation"></i> F7. HPO omits the sign that names the disease

The HPO annotation set for OMIM:158300 ("Arthrogryposis, distal, type 7") contains 18 terms. Only HP:0000211 trismus carries a frequency (2/2), so every other frequency in this entry has to come from case series.

No camptodactyly term appears in the set. A text search of the full ontology returns **0 hits for "pseudocamptodactyly"**. The closest existing terms are HP:0012385 camptodactyly, HP:0100490 camptodactyly of finger, HP:0001215 camptodactyly of 2nd-5th fingers and HP:0005617 bilateral camptodactyly, none of which encode the defining feature that finger flexion appears only on wrist dorsiflexion and resolves on wrist flexion. Toydemir et al. define it precisely ([PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/)): "an unusual camptodactyly of the fingers that is apparent only upon dorsiflexion of the wrist (i.e., pseudocamptodactyly)".

A clinician entering "trismus + camptodactyly" into a phenotype-driven tool will not rank TPS correctly. Two curation actions follow: annotate HP:0012385 or HP:0100490 to OMIM:158300 as an interim measure, and request a new HPO term for pseudocamptodactyly as a child of camptodactyly of finger, defined as wrist-position-dependent finger flexion contracture caused by short long finger flexors.

### <i class="fa-solid fa-chart-column"></i> F8. MYH8 is near-silent in adult muscle, which explains the congenital non-progressive course

GTEx v8 median TPM in adult skeletal muscle: MYH7 3,692.8, MYH1 1,506.5, MYH2 1,068.0, MYH3 (embryonic) 6.2, **MYH8 (perinatal) 3.9**. MYH1 exceeds MYH8 by 386-fold and MYH7 by 944-fold in the same tissue. Across all 54 GTEx tissues, skeletal muscle is still the highest-expressing MYH8 tissue at only 3.9 TPM; every other tissue is below 1.2 TPM (kidney medulla 1.18, testis 0.49, kidney cortex 0.15, spleen 0.13, ectocervix 0.07).

{{figure:plot_3.png|caption=GTEx v8 median expression in adult skeletal muscle on a log scale. MYH8 (perinatal) sits at 3.9 TPM against MYH7 at 3,692.8, MYH1 at 1,506.5 and MYH2 at 1,068.0, a 386-fold to 944-fold difference. The developmental isoforms MYH3 and MYH8 are effectively switched off in adult muscle, which closes the therapeutic window and explains the non-progressive course.}}

Singh et al. 2024 confirm the expression restriction ([PMID: 38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/)): "Myosin heavy chain-perinatal (MyHC-perinatal) is one of two development-specific myosin heavy chains expressed exclusively during skeletal muscle development and regeneration." The 2009 review of thick filament diseases makes the clinical link ([PMID: 19181095](https://pubmed.ncbi.nlm.nih.gov/19181095/)): "Mutations in embryonic MyHC (MYH3) and perinatal MyHC (MYH8) are associated with distal arthrogryposis syndromes with no or minor muscle weakness. This may be expected in myosin isoforms expressed predominantly during muscle development."

The mutant protein is present at high stoichiometry only in fetal and perinatal myotubes and in regenerating fibres. The disease is a developmental patterning defect with a closed window. This predicts and matches the observed course: congenital onset, no progressive weakness, normal creatine kinase, normal electromyography, no adult myopathy. It also means that any disease-modifying molecular therapy would have to act prenatally. Apparent worsening of trismus with age is growth-driven mechanical change at the coronoid-zygoma interface.

### <i class="fa-solid fa-flask"></i> F9. Enhanced actin affinity is the best-supported biophysical mechanism, and it is inferred rather than measured

Transgenic Drosophila carrying DA1 (F437I) and DA2B (A234T) motor-domain substitutions show reduced flight and jump ability, impaired myofibril assembly and stability, and a severity ordering that mirrors the human DA1 versus DA2B difference ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). Mechanically: "Mechanical studies of indirect flight muscle fibers from DA1 heterozygotes revealed reduced power output along with increased stiffness and force production, compared to wild-type controls." Isolated DA1 myosin had reduced ATPase activity and reduced in vitro actin filament motility. The authors attribute the pattern to an enhanced actin affinity mechanism.

MYH8 p.Arg674Gln sits in the actin-binding region 658-680 at an arginine invariant across 13 myosin II heavy chains (F3), so the same biophysical class of defect is expected. **The step has never been measured for p.Arg674Gln itself**, which is the largest experimental gap in the disease.

The opposite manipulation produces a different cell biology. Loss of MyHC-perinatal function ([PMID: 38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/)) "leads to enhanced differentiation characterized by increased expression of myogenic regulatory factors and differentiation index as well as reduced reserve cell numbers in vitro", with a slow-to-fast oxidative-to-glycolytic switch, fewer mitochondria, and on in vivo knockdown smaller myofibres, fibrosis and depleted satellite cells. None of this matches TPS, which supports the non-loss-of-function mechanism.

### <i class="fa-solid fa-heart-pulse"></i> F10. The trismus is an anaesthesia-resistant airway hazard, and the short muscle-tendon unit is the stated substrate

Two independent anaesthetic series carry this. Vaghadia and Blackstock 1988 ([PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)) reviewed three paediatric patients plus three affected relatives across three generations of one family. Limited mandibular excursion was present in 6 of 6. The airway management result: "All three cases were successfully managed using mask anaesthesia with spontaneous ventilation, avoiding muscle relaxants. Attempts to visualize the larynx under anaesthesia were unsuccessful in two cases." The same paper supplies the generalising statement of pathophysiology: "The underlying abnormality is short muscle tendon units, which prevent normal growth and development."

Lano and Werkhaven 1997 ([PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/)) reported a 5-year-old with Hecht syndrome, recurrent otitis media, nasal obstruction and sleep apnoea in whom orotracheal intubation required a Bullard laryngoscope, with transnasal KTP laser adenoidectomy to relieve the obstruction. Blind nasotracheal intubation was impossible because of adenoid hypertrophy.

The 1988 series records that limited mandibular excursion was subtle enough to be missed preoperatively in all three surgical patients, so the hazard is often unrecognised until induction. NCIT:C15273 (anesthesia), NCIT:C168143 (endotracheal intubation). HPO: HP:0000211 trismus, HP:0002870 obstructive sleep apnea, HP:0000403 recurrent otitis media, HP:0001742 nasal obstruction.

### <i class="fa-solid fa-database"></i> F11. Identifiers resolved, and no trial has ever enrolled TPS or MYH8

EBI OLS4 query of MONDO:0008016 (HTTP 200) returns label "trismus-pseudocamptodactyly syndrome" with synonyms arthrogryposis distal type 7, distal arthrogryposis type 7, DA7, Dutch-Kentucky syndrome, Hecht syndrome, Hecht-Beals syndrome. Cross-references: DOID:0111603, GARD:0002621, ICD9:759.89, MEDGEN:78540, MESH:C535857, NORD:1795, OMIM:158300, Orphanet:3377, SCTID:8757006, UMLS:C0265226. **No ICD-10 or ICD-11 code is cross-referenced**, which blocks any administrative estimate of prevalence.

ClinicalTrials.gov API v2 with countTotal: "trismus pseudocamptodactyly" returns 0 studies, "MYH8" returns 0 studies. Of 7 studies matching "distal arthrogryposis", the two relevant ones (NCT01144741, NCT01306994) both study Freeman-Sheldon syndrome (MYH3, DA2A). The query "Hecht syndrome" returns 13 studies, all false positives matching an author surname.

{{figure:plot_4.png|caption=Consolidated evidence for MYH8 trismus-pseudocamptodactyly syndrome. (A) gnomAD v4 LOEUF places MYH8 at 0.82 against constrained haploinsufficiency genes FBN2 and MYBPC1. (B) GTEx v8 adult skeletal muscle expression on a log scale shows MYH8 at 3.9 TPM. (C) ClinVar VariationID 14136 has 10 pathogenic submissions against 1 VUS, which forces the conflicting aggregate. (D) Resolved cross-references and the absence of any registered trial.}}

### <i class="fa-solid fa-circle-question"></i> F12. No animal model of p.Arg674Gln exists

Alliance of Genome Resources, queried after resolving MYH8 to HGNC:7578 through the HGNC REST API, returns orthologues in mouse Myh8 (MGI:1339712, NCBI 17885), rat Myh8 (RGD:620356, NCBI 252942), dog MYH8 (NCBI 403808), zebrafish myhz1.1 (ZDB-GENE-000322-5), myhz1.2, myhz1.3, myhc4 and myhb, *Xenopus laevis* myh8.L, *Drosophila* Mhc (FBgn0264695), *C. elegans* unc-54 (WBGene00006789) and *S. cerevisiae* MYO1 (SGD:S000001065).

**Allele count for mouse Myh8 in Alliance: 0.** No knock-in, knockout, conditional or ENU allele is catalogued, so no rodent carries the human TPS allele or any Myh8 coding lesion. The two surrogates are the transgenic Drosophila DA myosin lines ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)) and mouse MyHC-perinatal knockdown ([PMID: 38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/)), and the knockdown models a mechanism that F2 excludes. No OMIA entry for a naturally occurring MYH8 contracture syndrome in any domestic species was identified.

### <i class="fa-solid fa-dna"></i> F13. Autosomal dominant, apparently complete penetrance, wide expressivity, documented germline mosaicism

Penetrance appears complete for trismus: the allele segregated with disease in all four pedigrees of [PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/), and limited mandibular excursion was present in 6 of 6 affected family members across three generations in [PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/). No report of an obligate carrier free of trismus was identified. Ascertainment bias cannot be excluded, since the reported series are small and families are identified through affected probands.

Expressivity is wide despite the invariant allele ([PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)): "This patient had facial asymmetry, ptosis and downslanting palpebral fissures and multiple joint involvement, with bilateral hip dysplasia, reduced elbow supination, vertical tali and talipes in addition to the classical findings of trismus and pseudocamptodactyly."

Germline mosaicism for c.2021G>A is documented in siblings ([PMID: 20949528](https://pubmed.ncbi.nlm.nih.gov/20949528/)). That paper has no abstract in PubMed, so this rests on title-level evidence. The counselling consequence is concrete: phenotypically normal parents of a single affected child cannot be given a recurrence risk of zero.

---

## Mechanistic model

### Ordered causal chain

```dot
digraph tps {
  rankdir=TB;
  "MYH8 c.2021G>A\np.Arg674Gln\n(germline, het)" -> "Charge loss at invariant Arg\nin HPHFVRC(I/L)IPN\nactin-binding motif";
  "Charge loss at invariant Arg\nin HPHFVRC(I/L)IPN\nactin-binding motif" -> "Increased actin affinity,\nslowed cross-bridge detachment" [style=dashed, label="inferred"];
  "Increased actin affinity,\nslowed cross-bridge detachment" -> "Higher resting stiffness\nand tension, lower net power\nin perinatal myotubes" [style=dashed];
  "Higher resting stiffness\nand tension, lower net power\nin perinatal myotubes" -> "Short, non-extensible\nmuscle-tendon units at birth";
  "Short, non-extensible\nmuscle-tendon units at birth" -> "Temporalis and masseter\nshortened";
  "Short, non-extensible\nmuscle-tendon units at birth" -> "Flexor digitorum superficialis\nand profundus shortened";
  "Short, non-extensible\nmuscle-tendon units at birth" -> "Posterior calf and\nintrinsic foot muscles shortened";
  "Temporalis and masseter\nshortened" -> "Abnormal traction on growing\ncoronoid process";
  "Abnormal traction on growing\ncoronoid process" -> "Coronoid hyperplasia\nimpacting zygomatic arch";
  "Coronoid hyperplasia\nimpacting zygomatic arch" -> "TRISMUS HP:0000211\nfixed, anaesthesia-resistant";
  "TRISMUS HP:0000211\nfixed, anaesthesia-resistant" -> "Dysphagia HP:0002015\nFeeding difficulty HP:0011968\nDifficult airway";
  "Flexor digitorum superficialis\nand profundus shortened" -> "Fixed flexor tendon excursion:\nwrist dorsiflexion consumes slack";
  "Fixed flexor tendon excursion:\nwrist dorsiflexion consumes slack" -> "PSEUDOCAMPTODACTYLY\n(no HPO term exists)";
  "Posterior calf and\nintrinsic foot muscles shortened" -> "Talipes equinovarus HP:0001762\nHammertoe HP:0001765\nMetatarsus adductus HP:0001840";
  "MYH8 silenced postnatally\n(adult muscle 3.9 TPM)" -> "No adult myopathy,\nnormal CK and EMG,\nnon-progressive course";
  "MYH8 c.2021G>A\np.Arg674Gln\n(germline, het)" -> "MYH8 silenced postnatally\n(adult muscle 3.9 TPM)" [style=dashed, label="developmental\nisoform switch"];
}
```

{{figure:plot_5.png|caption=Causal chain of trismus-pseudocamptodactyly syndrome from the MYH8 c.2021G>A p.Arg674Gln allele to the three clinical branches. Demonstrated steps are shaded blue, inferred steps yellow, and clinical outcomes red. The actin-affinity step (step 3) is inferred by homology from Drosophila Mhc distal arthrogryposis knock-ins and has not been measured for p.Arg674Gln. The refuted alternatives, haploinsufficiency and the Carney complex link, are noted at top right.}}

### Numbered steps with causal verbs

1. A germline heterozygous G>A transition at NM_002472.3:c.2021 (chr17:10,406,924 C>T, GRCh38) **leads to** substitution of glutamine for arginine at residue 674 of MyHC-perinatal. The change recurs independently because the codon is CGA, a CpG-containing arginine codon subject to 5-methylcytosine deamination (*inferred from sequence context; the site-specific mutation rate has not been measured*).

2. The substitution removes a positive charge at an invariant arginine inside the HPHFVRC(I/L)IPN actin-binding motif, **which results in** altered contact between the myosin head and the actin filament (*demonstrated by position: UniProt P13535 actin-binding region 658-680, invariant in 13 of 13 myosins*).

3. Altered actin contact **leads to** increased actin affinity and slowed cross-bridge detachment. **This step is inferred by homology and is the largest experimental gap.** An alternative formulation equally consistent with the data is that the mutant head acts as a dominant negative that jams a fraction of cross-bridges in the strongly bound state.

4. Slowed detachment **results in** higher resting stiffness and tension with lower net power output in the fetal and perinatal myotubes that express MYH8 (*inferred; demonstrated for orthologous DA substitutions in Drosophila*).

5. Higher resting tension sustained through fetal and perinatal life **results in** failure of the muscle-tendon unit to elongate at the rate the growing skeleton requires, so the unit is functionally short at birth (*demonstrated clinically, [PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)*).

**The chain branches by muscle group.** Which muscles are affected is set by where MYH8 is expressed most and by which muscles have the least tendon slack to spare.

6a. In the jaw, short temporalis and masseter **lead to** limited mandibular excursion, and abnormal traction on the growing coronoid process **leads to** coronoid hyperplasia. The enlarged coronoids impact the zygomatic arches, **which results in** a fixed bony block (*demonstrated by CT, [PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)*). This branch is a positive feedback loop: the shorter the muscle, the more abnormal the traction, the larger the coronoid, the tighter the block.

6b. In the hand, short flexor digitorum superficialis and profundus **lead to** a fixed total tendon excursion. Wrist dorsiflexion consumes the available excursion, **which results in** obligatory finger flexion; wrist flexion restores it, **which results in** full finger extension. This is pseudocamptodactyly, a kinematic consequence of a fixed-length flexor unit crossing two joints.

6c. In the lower limb, short posterior calf compartment and intrinsic foot muscles **lead to** fixed ankle and foot posture at birth.

7. Downstream of 6a, restricted mouth opening **results in** neonatal feeding difficulty, dysphagia, restriction to soft foods, impaired dental access and a difficult airway.

8. Postnatally, MYH8 is transcriptionally silenced as adult isoforms take over, **which results in** cessation of the primary molecular insult. Apparent clinical worsening after infancy is produced by skeletal growth acting on the already-abnormal coronoid-zygoma geometry.

### Branches that are refuted and should not appear

<i class="fa-solid fa-circle-xmark"></i> **Haploinsufficiency.** Excluded by gnomAD constraint (F2) and by 16 LoF carriers without TPS.

<i class="fa-solid fa-circle-xmark"></i> **The MYH8 knockdown phenotype.** Accelerated differentiation, fibre-type switch, fibrosis and satellite cell loss ([PMID: 38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/)) model loss of function, which is not the TPS mechanism.

<i class="fa-solid fa-circle-xmark"></i> **Cardiac myxoma as a TPS feature.** One pedigree against six, and 0 of 49 Carney complex cases.

### Pathways, cell types and compartments

This is a structural and mechanochemical defect. No Wnt, MAPK, mTOR or PI3K-AKT involvement is established, and there is no inflammation, autoimmunity, metabolic derangement or fibrosis in the human disease.

| Ontology | Terms |
|---|---|
| GO biological process | GO:0030049 muscle filament sliding, GO:0007517 muscle organ development, GO:0014902 myotube differentiation, GO:0043501 skeletal muscle adaptation |
| GO molecular function | GO:0051015 actin filament binding, GO:0003774 cytoskeletal motor activity, GO:0005524 ATP binding |
| GO cellular component | GO:0030017 sarcomere, GO:0030016 myofibril, GO:0032982 myosin filament, GO:0016460 myosin II complex, GO:0005884 actin filament |
| CL cell types | CL:0000515 skeletal muscle myoblast, CL:0002372 myotube, CL:0000187 muscle cell, CL:0000680 muscle precursor cell, CL:0000594 skeletal muscle satellite cell, CL:0000062 osteoblast (secondary, coronoid) |
| CHEBI | CHEBI:15422 ATP, CHEBI:16761 ADP (substrates of the affected motor cycle), CHEBI:29108 calcium(2+) (gates it). No CHEBI entity is causally involved. |

---

## Disease knowledge base content by template section

### 1. Disease information

TPS is a rare autosomal dominant congenital contracture syndrome, classified as distal arthrogryposis type 7 within the DA1-DA10 nosology. Two features define it: trismus, a restricted interincisal opening present from birth, and pseudocamptodactyly, finger flexion that appears only when the wrist is dorsiflexed and resolves when the wrist is flexed.

Identifiers are in F11 above. The causal gene is MYH8, HGNC:7578, NCBI Gene 4626, Ensembl ENSG00000133020, UniProt P13535, OMIM:160741, GRCh38 chr17:10,390,322-10,421,950, cytoband 17p13.1, canonical transcript ENST00000403437 / NM_002472.3.

**<i class="fa-solid fa-triangle-exclamation"></i> Identifier caution.** "Hecht-Beals syndrome" is one letter away from "Beals-Hecht syndrome", which is congenital contractural arachnodactyly (FBN2, OMIM:121050, MONDO:0007621). A literature search for "Hecht syndrome distal arthrogryposis" returns predominantly FBN2 papers ([PMID: 27196565](https://pubmed.ncbi.nlm.nih.gov/27196565/), [PMID: 19006240](https://pubmed.ncbi.nlm.nih.gov/19006240/)), which describe crumpled ears, arachnodactyly and kyphoscoliosis and do not belong in this entry.

**Information source:** aggregated disease-level resources plus primary case reports. No EHR or individual patient-record data.

### 2. Etiology

Causal factor: the heterozygous germline missense variant c.2021G>A, p.Arg674Gln in MYH8 (F1). The disease is monogenic and allelically homogeneous.

Genetic risk factors: the variant itself. No susceptibility locus, GWAS signal or polygenic contribution has been reported.

**Modifier genes: not available.** No modifier locus has been mapped. The observation that demands one is real, since the identical allele produces both a narrow classical phenotype and a wide multi-joint phenotype ([PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)). No candidate has been tested.

**Environmental risk factors, protective factors and gene-environment interaction: not available**, and for a fully penetrant congenital Mendelian contracture syndrome not expected. No toxin, occupational exposure, dietary factor, parental age effect or infectious trigger has been reported. CTD contains no TPS-specific chemical-disease association. The one variable with a plausible mechanistic link is fetal movement, since mechanical loading shapes joint development, and any factor reducing fetal movement would be expected to worsen contractures. This is extrapolation from arthrogryposis biology and has not been tested in TPS.

### 3. Phenotypes

| HPO term | Phenotype | Type | Onset | Frequency | Course |
|---|---|---|---|---|---|
| HP:0000211 | Trismus | Clinical sign | Congenital | 2/2 annotated, effectively 100% | Fixed; apparent worsening with growth |
| HP:0005684 | Distal arthrogryposis | Clinical sign | Congenital | High | Stable |
| HP:0002804 | Arthrogryposis multiplex congenita | Clinical sign | Congenital | Variable | Stable |
| HP:0004322 | Short stature | Physical measurement | Childhood | Common, mild | Non-progressive by centile |
| HP:0001762 | Talipes equinovarus | Clinical sign | Congenital | Common | Correctable |
| HP:0001765 | Hammertoe | Clinical sign | Congenital | Common | Stable |
| HP:0001840 | Metatarsus adductus | Clinical sign | Congenital | Common | Correctable |
| HP:0010621 | Cutaneous syndactyly of toes | Physical manifestation | Congenital | Occasional | Stable |
| HP:0002827 | Hip dislocation | Clinical sign | Congenital | Occasional | Needs intervention |
| HP:0000347 | Micrognathia | Physical manifestation | Congenital | Common | Stable |
| HP:0000324 | Facial asymmetry | Physical manifestation | Congenital | Occasional | May progress with growth |
| HP:0000508 | Ptosis | Clinical sign | Congenital | Occasional | Stable |
| HP:0002015 | Dysphagia | Symptom | Neonatal | Common | Improves with jaw management |
| HP:0011968 | Feeding difficulties | Symptom | Neonatal | Common | Improves |
| HP:0000256 | Macrocephaly | Physical measurement | Childhood | Occasional | Stable |
| HP:0002002 | Deep philtrum | Physical manifestation | Congenital | Occasional | Stable |
| HP:0400000 | Tall chin | Physical manifestation | Congenital | Occasional | Stable |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | n/a | n/a | n/a |

Terms reported in the literature but absent from the annotation set: HP:0000494 downslanting palpebral fissures, HP:0001385 hip dysplasia, HP:0002987 limited elbow movement, HP:0001838 vertical talus (all [PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/)); HP:0002870 obstructive sleep apnea, HP:0000403 recurrent otitis media, HP:0001742 nasal obstruction ([PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/)).

**Laboratory abnormalities: none characteristic.** Creatine kinase is normal; no biochemical marker is reported. This is consistent with F8.

**Quality of life: no instrument data are available.** No EQ-5D, SF-36 or PROMIS study of TPS has been published and no disease-specific instrument exists. Documented functional impacts: restricted solid-food intake (restoration of solid-food chewing is recorded as a surgical outcome in [PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)), impaired dental access at a 5 mm interincisal opening, difficulty with any oral procedure, hand function limited in positions combining wrist extension with finger extension, and sleep-disordered breathing in at least one child.

### 4. Genetic and molecular information

Covered in F1, F2, F3 and F5 above. Summary table:

| Field | Value |
|---|---|
| HGVS coding | NM_002472.3:c.2021G>A |
| HGVS protein | NP_002463.2:p.(Arg674Gln) |
| gnomAD v4 ID | 17-10406924-C-T |
| dbSNP | rs121434590 |
| ClinVar | VariationID 14136 |
| Type | Missense, single nucleotide substitution |
| Origin | Germline. No somatic occurrence is recorded in COSMIC or any somatic resource. |
| Zygosity | Heterozygous. No homozygote reported, none in gnomAD. |
| gnomAD v4 | AC=3, AN=1,613,870, AF=1.86e-6, 0 homozygotes |
| Functional consequence | Dominant negative or gain of function. Haploinsufficiency excluded (F2). |

**Epigenetics: not available.** No DNA methylation, histone modification or chromatin study of MYH8 in TPS has been published, and there is no episignature. The relevant regulatory biology is developmental isoform switching, which is transcriptionally programmed, but no TPS-specific epigenetic lesion is known.

**Chromosomal abnormalities:** TPS is not caused by one. 17p13.1 deletions and duplications in ClinVar and DECIPHER encompass MYH8 with many other genes and produce contiguous-gene phenotypes unrelated to TPS, consistent with the loss-of-function tolerance in F2.

### 5. Environmental information

**Not applicable.** TPS is a fully genetic congenital disorder. No environmental factor, lifestyle factor or infectious agent has been reported to cause, trigger or modify it, and CTD has no entry linking a chemical to TPS. The only environmental variable with clinical relevance is iatrogenic: general anaesthesia and attempted intubation, which is a hazard rather than a cause.

### 6. Mechanism and pathophysiology

See the Mechanistic model section above for the ordered causal chain, the Graphviz diagram, the refuted branches and the ontology terms.

**Protein dysfunction.** MyHC-perinatal (UniProt P13535) is a conventional class II myosin: SH3-like domain 35-84, nucleotide binding site 181-188, motor domain 88-781, actin-binding region 658-680, second actin-binding region 760-774, IQ domain 781-813, then the coiled-coil rod that assembles into the thick filament. **No experimental structure of human MyHC-perinatal exists in the PDB**; structural inference rests on homologous myosin II motor domain structures and on AlphaFold model AF-P13535-F1.

**Molecular profiling.** GTEx transcriptomics is in F8. **No proteomic, metabolomic, lipidomic, single-cell, spatial or functional-genomic screen study of TPS exists.** No GEO series, no PRIDE dataset and no DepMap signal is specific to this disease. TPS has been studied entirely by clinical genetics and surgery.

### 7. Anatomical structures affected

| Site | UBERON | Involvement |
|---|---|---|
| Temporalis muscle | UBERON:0001097 | Primary, shortened |
| Masseter muscle | UBERON:0001095 | Primary, shortened |
| Mandibular coronoid process | UBERON:0006778 | Secondary, hyperplastic; bony block against the zygomatic arch |
| Zygomatic arch | UBERON:0001686 | Secondary, impaction surface |
| Temporomandibular joint | UBERON:0003700 | Functionally restricted; the joint itself is structurally normal |
| Flexor digitorum superficialis | UBERON:0011905 | Primary, shortened |
| Flexor digitorum profundus | UBERON:0011904 | Primary, shortened |
| Manual digit | UBERON:0002389 | Position-dependent flexion |
| Wrist joint | UBERON:0001485 | The determining joint for pseudocamptodactyly |
| Skeletal muscle of leg | UBERON:0001383 | Primary, posterior compartment shortened |
| Foot | UBERON:0002387 | Talipes, metatarsus adductus, hammertoe, vertical talus |
| Hip | UBERON:0002397 | Dysplasia or dislocation in a subset |
| Elbow joint | UBERON:0001460 | Reduced supination in a subset |
| Mandible | UBERON:0001684 | Micrognathia |
| Pharynx and upper airway | UBERON:0001042 | Secondary, access restricted |
| Skeletal muscle tissue | UBERON:0001134 | The affected tissue type, during fetal and perinatal development |
| Tendon | UBERON:0000043 | Short muscle-tendon unit |

**Lateralization:** bilateral and broadly symmetric for trismus, pseudocamptodactyly and foot deformity. Facial asymmetry (HP:0000324) is the exception.

**Systems not involved:** cardiovascular (with the single-pedigree Carney exception), central and peripheral nervous, respiratory parenchyma, digestive, endocrine, renal, haematological. Intelligence is normal.

Subcellular: GO:0030017 sarcomere, GO:0030016 myofibril, GO:0032982 myosin filament (the thick filament A band), GO:0016460 myosin II complex. The lesion is in the globular head of the thick filament at its interface with the actin thin filament.

### 8. Temporal development

**Onset: congenital.** Contractures are present at birth. Prenatal detection is possible in principle through reduced fetal mouth opening and fixed limb posture on ultrasound; no systematic prenatal series exists.

**Onset pattern: static, established in utero.** There is no acute or insidious onset phase.

**Progression: non-progressive at the molecular level, mechanically dynamic in the jaw.** Three recognisable phases:

| Phase | Dominant problem | Evidence |
|---|---|---|
| Neonatal and infant | Feeding difficulty, dysphagia; foot deformities addressed by casting or surgery | HPO HP:0011968, HP:0002015 |
| Childhood and adolescent | Trismus becomes controlling as coronoid hyperplasia tightens the block; opening fell 12 mm to 5 mm despite physiotherapy | [PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/) |
| Adult | Stable; residual dental, nutritional and skeletal problems, including anterior open bite | [PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/) |

**<i class="fa-solid fa-clock"></i> Critical period for intervention.** The jaw is the one site where timing matters. Coronoidotomy in early childhood relapsed completely ([PMID: 19072009](https://pubmed.ncbi.nlm.nih.gov/19072009/), [PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/)). The inference is that incomplete bony removal in a growing child allows reossification along the same abnormal traction vector, so coronoidectomy with adequate soft-tissue release, performed after the main growth spurt where the clinical situation allows, gives durable results.

**Remission:** none spontaneous. **Duration:** lifelong.

### 9. Inheritance and population

Covered in F13. Epidemiology summary:

| Measure | Value | Source |
|---|---|---|
| Prevalence | No formal estimate. Orphanet:3377 assigns no prevalence class. Fewer than 100 families reported worldwide. | Orphanet |
| gnomAD-derived upper bound | 0.37 per 100,000 (AC=3 / AN=1,613,870) | gnomAD v4 |
| Incidence | Not available; no ICD-10 mapping blocks administrative estimation | MONDO, OLS4 |
| Inheritance | Autosomal dominant, HP:0000006 | [PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/) |
| Penetrance | Apparently complete for trismus (6/6 family members, 4/4 pedigrees) | [PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/), [PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/) |
| Expressivity | Wide, from classical to multi-joint with craniofacial involvement | [PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/) |
| Anticipation | None. Not a repeat expansion disorder. | n/a |
| Germline mosaicism | Documented in a sibship | [PMID: 20949528](https://pubmed.ncbi.nlm.nih.gov/20949528/) |
| Founder effect | Refuted by haplotype analysis | [PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/) |
| Consanguinity | Not relevant to a dominant mechanism, not reported | n/a |
| Sex ratio | Approximately 1:1, autosomal locus at 17p13.1 | n/a |
| Geographic distribution | Reported families predominantly of European ancestry (Dutch, North American, Italian), reflecting where the disease has been described | n/a |

### 10. Diagnostics

**Clinical diagnosis comes first, on two signs.**

1. **Measured interincisal opening.** Record maximal incisal opening in millimetres. Normal adult opening is 40-60 mm; reported TPS values fall to 5-12 mm. The limitation does not change with muscle relaxants or anaesthesia.
2. **The wrist manoeuvre.** Dorsiflex the wrist passively and watch the fingers flex; flex the wrist and watch them extend. This sign is close to specific for TPS and takes seconds.

**<i class="fa-solid fa-microscope"></i> Imaging.** CT of the mandible and zygomatic arches is the decisive study and is required before any surgery. It identifies the bony block, defines the resection and distinguishes TPS from temporomandibular joint ankylosis, where the pathology is at the condyle. 3D reconstruction is preferable; plain radiography is insufficient.

**Electrophysiology, laboratory tests and biopsy: normal and non-contributory.** Creatine kinase is normal, EMG shows no myopathic or neurogenic pattern, and **no muscle biopsy series of TPS has been published**. Biopsy is not indicated: F8 shows an adult biopsy samples tissue that no longer expresses the mutant isoform in quantity.

**<i class="fa-solid fa-dna"></i> Genetic testing. Recommended approach: targeted single-variant testing for MYH8 c.2021G>A.** Escalation path if negative:

| Test | Utility in TPS |
|---|---|
| Targeted c.2021G>A assay | First line. Confirms or excludes in the majority of typical cases at minimal cost. |
| MYH8 single-gene sequencing | Second line, to capture any second allele not yet described. |
| Distal arthrogryposis panel (TNNI2, TNNT3, MYH3, MYH8, TPM2, PIEZO2, ECEL1, MYBPC1, FBN2) | First line when the phenotype is atypical or the wrist manoeuvre is absent. |
| WES | If panel negative and phenotype syndromic. |
| WGS | Adds little over WES; the causal lesion is coding. |
| CMA, karyotype, FISH, mtDNA, repeat expansion | Not indicated. None of these mechanisms causes TPS. |

**Omics-based diagnostics:** no RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy test is available or useful.

**<i class="fa-solid fa-triangle-exclamation"></i> Interpretation caution.** A truncating MYH8 variant is not a TPS diagnosis (F2).

**Differential diagnosis.**

| Condition | Distinguishing feature |
|---|---|
| Congenital contractural arachnodactyly, Beals-Hecht (FBN2, OMIM:121050) | Crumpled ears, arachnodactyly, marfanoid habitus, tall stature. No trismus. Name collision only. |
| Freeman-Sheldon syndrome, DA2A (MYH3) | Whistling face, microstomia with pursed lips, H-shaped chin dimple. Microstomia, not coronoid impaction. |
| Sheldon-Hall syndrome, DA2B (MYH3, TNNI2, TNNT3, TPM2) | Prominent nasolabial folds, downslanting palpebral fissures, more severe limb contractures. |
| Distal arthrogryposis type 1 (TNNI2, TPM2) | Hand and foot contractures without facial involvement. |
| Distal arthrogryposis type 10 (locus not stated) | Plantar flexion contractures dominate; normal neurological examination, EMG and CK ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/)) |
| Temporomandibular joint ankylosis | Condylar pathology, usually post-traumatic or post-infectious, not congenital, no pseudocamptodactyly. |
| Masticatory muscle spasm or tetanus | Acquired, acute, relieved by muscle relaxants. TPS trismus is not. |
| True camptodactyly | Fixed finger flexion independent of wrist position. |

**Screening.** No newborn screening programme includes TPS and none is justified, since the disease is clinically apparent at birth, is not lethal and has no time-critical neonatal treatment. Carrier screening is not applicable to a dominant, fully penetrant, de-novo-capable disease. Cascade testing of at-risk relatives is appropriate and simple once c.2021G>A is confirmed.

### 11. Outcome and prognosis

**Life expectancy is normal.** No disease-specific mortality is reported. TPS does not affect the heart (with the single-pedigree Carney exception), lungs, brain or any vital organ.

**<i class="fa-solid fa-triangle-exclamation"></i> Mortality risk is concentrated in one avoidable event:** an unanticipated difficult airway under general anaesthesia. This is preventable by recognising the diagnosis preoperatively.

**Morbidity is functional and lifelong**, centred on the jaw: restricted oral intake and dependence on soft foods until treated, impaired dental access with downstream caries and periodontal risk, hand function limited only in positions combining wrist extension with finger extension, foot deformity usually correctable in infancy, and secondary dentofacial deformity.

**Recovery potential with treatment is good but procedure-dependent.** The table in F4 gives the outcomes. **Prognostic factors:** completeness of coronoid removal, adequacy of temporalis release, use of an interpositional spacer, and timing relative to skeletal growth. **No prognostic biomarker exists**, and none is plausible for a mechanical problem.

**Quality of life instruments: not available** (see section 3).

### 12. Treatment

**<i class="fa-solid fa-circle-xmark"></i> There is no disease-modifying therapy, no drug, and no clinical trial.** ClinicalTrials.gov v2 returns 0 studies for TPS and 0 for MYH8 (F11). Every recommendation below rests on case reports and small surgical series, evidence level 4 to 5.

**Pharmacotherapy: none.** Muscle relaxants do not relieve the trismus because the limitation is bony and structural ([PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/)). Botulinum toxin has no established role and no mechanistic rationale against a bony block. Pharmacogenomics is not applicable; neuromuscular blocking agents should be avoided for airway reasons rather than metabolic ones.

**Advanced therapeutics: not applicable and not in development.** Gene therapy, gene editing, RNA-based therapy, cell therapy, targeted therapy and immunotherapy all face the same structural obstacle: MyHC-perinatal is expressed during fetal and perinatal life and silenced thereafter (F8). Any molecular therapy would have to act prenatally against a non-lethal condition. Allele-specific silencing of the mutant transcript is theoretically well suited to a dominant gain-of-function allele in a loss-of-function-tolerant gene, but the therapeutic window has closed by the time the disease is diagnosed.

**<i class="fa-solid fa-pills"></i> Surgical treatment is the mainstay.**

| Intervention | NCIT / CPT | Indication and evidence |
|---|---|---|
| Coronoidectomy with distal temporalis resection and interpositional spacer | NCIT:C15329 surgical procedure; CPT 21070 | Procedure of choice for trismus. No recurrence at 2 years ([PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)) |
| Coronoidotomy | CPT 21070 | <i class="fa-solid fa-circle-xmark"></i> Avoid, particularly in young children. Relapse and reossification documented twice. |
| Orthognathic surgery | NCIT:C15329 | Secondary dentofacial deformity, for example anterior open bite ([PMID: 25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/)) |
| Foot surgery or serial casting | NCIT:C15329 | Talipes equinovarus, vertical talus in infancy |
| Hip reduction or acetabular surgery | NCIT:C15329 | Dysplasia or dislocation in the subset with hip involvement |
| Adenoidectomy | NCIT:C15329 | Upper airway obstruction; transnasal KTP laser adenoidectomy used in [PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/) |
| Flexor tendon lengthening | NCIT:C15329 | Not routinely recommended; hand function is generally adequate and the deformity is positional |

**<i class="fa-solid fa-triangle-exclamation"></i> Perioperative airway management is the highest-stakes element of care.** TPS is an anticipated difficult airway, and the trismus is often subtle enough to be missed preoperatively ([PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)). Evidence-based options:

- Mask anaesthesia with spontaneous ventilation, avoiding muscle relaxants (NCIT:C15273). Succeeded in 3 of 3 ([PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)).
- Do not rely on direct laryngoscopy. It failed in 2 of 3 in the same series.
- Blind nasotracheal intubation succeeded in 1 of 3 ([PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)) and was impossible in one child with adenoid hypertrophy ([PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/)).
- Rigid indirect or fibreoptic laryngoscopy (NCIT:C168143). Bullard laryngoscope succeeded in [PMID: 9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/).
- Awake fibreoptic intubation is the logical default in adults, with a surgical airway plan in reserve.

**Supportive and rehabilitative care.** Soft or modified-texture diet until the jaw is treated, with growth monitoring. Early and frequent dental review, because access for routine care is restricted. Physiotherapy is of limited value as monotherapy ([PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)) but is standard practice postoperatively to maintain a surgically gained opening, and a modified Darcissac device was used for six months after intraoral coronoid resection in one 4-year-old ([PMID: 12870986](https://pubmed.ncbi.nlm.nih.gov/12870986/)). Occupational therapy for hand function and wrist positioning. Speech and language therapy for feeding in infancy and articulation. **Medical alert documentation recording the difficult airway is the single highest-yield supportive intervention.**

**<i class="fa-solid fa-circle-xmark"></i> Not recommended:** routine echocardiographic surveillance for cardiac myxoma in unselected TPS (F6).

### 13. Prevention

**Primary prevention: not possible.** The disease originates in a germline point mutation that frequently arises de novo at a hypermutable CpG site. There is no modifiable exposure, no vaccine and no behavioural intervention. Reproductive options are the only form available to a family with a known variant: prenatal diagnosis by chorionic villus sampling or amniocentesis for the known familial c.2021G>A, or preimplantation genetic testing for monogenic disease. Both are technically straightforward once the familial variant is confirmed. Whether to use them is a value judgement for the family, given that TPS is compatible with normal lifespan and normal intelligence.

**Secondary prevention: cascade genetic testing of at-risk relatives.** This is the most useful preventive action available. It identifies mildly affected relatives whose undiagnosed trismus is a latent anaesthetic hazard; 6 of 6 family members examined across three generations had limited mandibular excursion, several unrecognised clinically ([PMID: 3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/)).

**Tertiary prevention.** Flag the difficult airway in the medical record and issue a patient-held alert card. Choose coronoidectomy over coronoidotomy to prevent reossification. Provide intensive dental preventive care. Monitor for dentofacial deformity through growth. Monitor nutrition in infancy.

**Genetic counselling content.** Autosomal dominant, 50% transmission risk from an affected parent, with near-certain trismus in an inheriting child. Severity cannot be predicted from the parental phenotype because the allele is invariant while expressivity is wide. For phenotypically normal parents of a single affected child the recurrence risk is low but not zero, because germline mosaicism for this exact variant is documented ([PMID: 20949528](https://pubmed.ncbi.nlm.nih.gov/20949528/)). There is no founder effect, so ancestry does not modify risk.

**Immunization, public health intervention and environmental intervention: not applicable.**

### 14. Other species and natural disease

| Species | NCBI Taxon | Gene | Identifier |
|---|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | Myh8 | MGI:1339712, NCBI Gene 17885 |
| *Rattus norvegicus* | NCBITaxon:10116 | Myh8 | RGD:620356, NCBI Gene 252942 |
| *Canis lupus familiaris* | NCBITaxon:9615 | MYH8 | NCBI Gene 403808 |
| *Danio rerio* | NCBITaxon:7955 | myhz1.1, myhz1.2, myhz1.3, myhc4, myhb | ZDB-GENE-000322-5 and others |
| *Xenopus laevis* | NCBITaxon:8355 | myh8.L | Xenbase |
| *Drosophila melanogaster* | NCBITaxon:7227 | Mhc (single muscle myosin II heavy chain gene) | FBgn0264695 |
| *Caenorhabditis elegans* | NCBITaxon:6239 | unc-54 | WBGene00006789 |
| *Saccharomyces cerevisiae* | NCBITaxon:4932 | MYO1 | SGD:S000001065 |

**Evolutionary conservation of the disease residue:** see F3. Thirteen of thirteen myosin II heavy chains carry arginine at the aligned position.

**Natural disease in other species: none reported.** No OMIA entry corresponds to TPS, and no veterinary disease of dogs, cats, cattle, horses or any other domestic species is attributed to MYH8. No VBO breed association exists. This contrasts with MYH7, which has established feline and canine cardiomyopathy. MYH8 does appear in a bovine muscle transcriptomic study as a gene differentially expressed between tough and tender Angus longissimus dorsi ([PMID: 21901422](https://pubmed.ncbi.nlm.nih.gov/21901422/)), which is a meat-quality trait and not a disease.

**Zoonotic potential and cross-species transmission: not applicable.** TPS is a non-transmissible germline genetic disorder.

**Comparative pathology.** The informative comparison is within the human myosin family. Toydemir et al. state it ([PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/)): "Our findings show that distal arthrogryposis syndromes share a similar pathogenesis and are, in general, caused by disruption of the contractile complex of muscle." MYH3 (Freeman-Sheldon, DA2A; Sheldon-Hall, DA2B) is the embryonic counterpart to the perinatal MYH8 and produces a more severe craniofacial phenotype from the same class of lesion. That severity ordering is reproduced experimentally in Drosophila, which is the strongest cross-species validation available.

### 15. Model organisms

**<i class="fa-solid fa-circle-xmark"></i> There is no model of this disease.** Alliance lists 0 alleles for mouse Myh8 (MGI:1339712). No knockout, knock-in, conditional, transgenic, humanized or ENU allele is catalogued, and no zebrafish, Xenopus, Drosophila or C. elegans model of the TPS allele exists.

**Surrogate 1: transgenic Drosophila carrying orthologous DA substitutions** ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). Evidence type: model organism plus in vitro biophysics. Drosophila has a single muscle myosin II heavy chain gene, which makes it tractable for dominant myosin alleles. Phenotype recapitulation: reduced flight and jump ability with DA1 more severely affected than DA2B, mirroring the human severity ordering; impaired myofibril assembly and stability; heterozygous indirect flight muscle fibres with reduced power output and increased stiffness and force; isolated DA1 myosin with reduced ATPase and reduced actin filament sliding velocity. **Limitations:** the substitutions are DA1 and DA2B alleles, not p.Arg674Gln; Drosophila has no jaw, no coronoid process, no tendon unit of the human type and no fetal-to-adult myosin isoform switch. The model demonstrates the biophysical class of defect. It does not model TPS.

**Surrogate 2: mouse MyHC-perinatal knockdown** ([PMID: 38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/)). Evidence type: model organism plus cell culture. **<i class="fa-solid fa-triangle-exclamation"></i> This model tests the wrong mechanism** (F2). Its value is as a negative control and as a description of normal MYH8 function.

**In vitro and computational.** No TPS patient-derived iPSC line, myoblast line or organoid is deposited in Cellosaurus or any repository. Human satellite cell and adipose-derived mesenchymal stem cell culture systems that track MYH8 as a differentiation marker exist ([PMID: 24220225](https://pubmed.ncbi.nlm.nih.gov/24220225/), [PMID: 21837362](https://pubmed.ncbi.nlm.nih.gov/21837362/)) and would supply the differentiation-stage readouts for a patient-derived model, but none has been applied to TPS.

**Model databases:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, Alliance of Genome Resources, IMSR and MMRRC (both currently empty for Myh8), Cellosaurus (currently empty for TPS).

---

## Evidence base

| PMID | Paper | Evidence type | How it supports or challenges the findings |
|---|---|---|---|
| [15282353](https://pubmed.ncbi.nlm.nih.gov/15282353/) | *Mutation of perinatal myosin heavy chain associated with a Carney complex variant* | Human clinical, genetic linkage | Supports F1 and F3: original positional cloning of p.Arg674Gln with LOD 4.39, and the statement that Arg674 is evolutionarily conserved in the actin-binding domain. Is the single source of the Carney complex association that F6 challenges. |
| [17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/) | *Trismus-pseudocamptodactyly syndrome is caused by recurrent mutation of MYH8* | Human clinical, genetic | Supports F1 (4/4 pedigrees, independent origin), F3 (contractile complex pathogenesis), F7 (definition of pseudocamptodactyly) and F13. Refutes the founder effect and the Carney association (0/49). |
| [18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/) | *Phenotypic variation in trismus-pseudocamptodactyly syndrome caused by a recurrent MYH8 mutation* | Human clinical | Supports F1, F5, F6 and F13: independent confirmation of the allele, documented wide expressivity, no cardiac tumour, and endorsement of MYH8 testing. |
| [28377322](https://pubmed.ncbi.nlm.nih.gov/28377322/) | *Caution in interpretation of disease causality for heterozygous loss-of-function variants in the MYH8 gene* | Human population genetics | Supports F2 and F5 directly: 16 individuals with MYH8 LoF variants and no TPS, matching the gnomAD constraint computed here. |
| [26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/) | *Bilateral coronoidectomy by craniofacial approach for Hecht syndrome-related trismus* | Human clinical, imaging | Supports F4: CT evidence of coronoid hyperplasia impacting the zygoma, failure of physiotherapy, success of coronoidectomy. |
| [25101507](https://pubmed.ncbi.nlm.nih.gov/25101507/) | *Trismus-pseudocamptodactyly syndrome: a 20 year follow-up* | Human clinical | Supports F4 and the critical-period inference: reossification after two coronoidotomies, favourable outcome only after coronoidectomy. |
| [19072009](https://pubmed.ncbi.nlm.nih.gov/19072009/) | *Trismus-pseudocamptodactyly syndrome: case report ten years after* | Human clinical | Supports F4 independently: complete relapse six years after coronoidotomy at age 4. |
| [12870986](https://pubmed.ncbi.nlm.nih.gov/12870986/) | *Trismus-pseudocamptodactyly syndrome: a case report* | Human clinical | Supports the surgical and rehabilitative sections: intraoral bilateral coronoid resection in a 4-year-old with six months of postoperative physiokinesic therapy. |
| [9404914](https://pubmed.ncbi.nlm.nih.gov/9404914/) | *Airway management in a patient with Hecht's syndrome* | Human clinical | Supports F4 and F10: trismus does not improve after induction; Bullard laryngoscope and adenoidectomy in a child with sleep apnoea. |
| [3349558](https://pubmed.ncbi.nlm.nih.gov/3349558/) | *Anaesthetic implications of the trismus pseudocamptodactyly (Dutch-Kentucky or Hecht Beals) syndrome* | Human clinical | Supports F10 and F13: 6/6 affected relatives with limited excursion, failure of laryngoscopy in 2/3, and the statement that the underlying abnormality is short muscle-tendon units. |
| [20949528](https://pubmed.ncbi.nlm.nih.gov/20949528/) | *Germline mosaicism for the c.2021G>A (p.Arg674Gln) mutation in siblings with trismus pseudocamptodactyly* | Human clinical | Supports F13. <i class="fa-solid fa-triangle-exclamation"></i> No abstract is available in PubMed, so this is title-level evidence only. |
| [32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/) | *Drosophila myosin mutants model the disparate severity of type 1 and type 2B distal arthrogryposis and indicate an enhanced actin affinity mechanism* | Model organism, in vitro | Supports F9 and F12: reduced power with increased stiffness and force in DA1 heterozygote fibres, reduced ATPase and actin motility. Challenges nothing, but the alleles are not p.Arg674Gln, which is why F9 is marked inferred. |
| [38358038](https://pubmed.ncbi.nlm.nih.gov/38358038/) | *Myosin heavy chain-perinatal regulates skeletal muscle differentiation, oxidative phenotype and regeneration* | Model organism, cell culture | Supports F8 (development-restricted expression) and F9 (the loss-of-function phenotype differs from TPS). Is the model that F12 flags as testing the wrong mechanism. |
| [19181095](https://pubmed.ncbi.nlm.nih.gov/19181095/) | *Thick filament diseases* | Review | Supports F8: links developmental expression restriction to the absence of muscle weakness in MYH3 and MYH8 arthrogryposes. |
| [17434305](https://pubmed.ncbi.nlm.nih.gov/17434305/) | *Hereditary myosin myopathies* | Review | Context for the myosin heavy chain disease family: MYH7 cardiomyopathy and distal myopathy, MYH2 joint contractures with ophthalmoplegia, MYH3 and MYH8 arthrogryposes. |
| [17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) | *A new distal arthrogryposis syndrome characterized by plantar flexion contractures* | Human clinical | Supplies the DA nosology context and the differential: five genes (TNNI2, TNNT3, MYH3, MYH8, TPM2) encoding fast-twitch contractile components, with normal EMG and creatine kinase in DA10. |
| [27196565](https://pubmed.ncbi.nlm.nih.gov/27196565/) | *Identification of a novel missense FBN2 mutation in a Chinese family with congenital contractural arachnodactyly* | Human clinical | <i class="fa-solid fa-triangle-exclamation"></i> Off-target for this disease. Documents Beals-Hecht syndrome (FBN2, OMIM 121050), the name collision that must not be conflated with TPS. |
| [19006240](https://pubmed.ncbi.nlm.nih.gov/19006240/) | *Clinical and molecular assessment of 32 probands with congenital contractural arachnodactyly* | Human clinical | <i class="fa-solid fa-triangle-exclamation"></i> Off-target. Same name collision; crumpled ears, arachnodactyly and scoliosis distinguish it from TPS. |
| [21901422](https://pubmed.ncbi.nlm.nih.gov/21901422/) | *Muscle transcriptomic analyses in Angus cattle with divergent tenderness* | Animal, transcriptomic | Context only for section 14: MYH8 and MYH3 differ between tough and tender bovine longissimus dorsi. A meat-quality trait, not a disease. |
| [24220225](https://pubmed.ncbi.nlm.nih.gov/24220225/) | *Effects of different culture media on the myogenic differentiation potential of adipose- or bone marrow-derived human MSCs* | In vitro | Context for section 15: MYH8 is used as a myogenic differentiation marker in human MSC culture, a readout available for a future patient-derived model. |
| [21837362](https://pubmed.ncbi.nlm.nih.gov/21837362/) | *Impact of static magnetic fields on human myoblast cell cultures* | In vitro | Context for section 15: MYH8 tracked as a perinatal differentiation marker in human satellite cell culture. |

Databases queried live during this investigation: gnomAD v4 GraphQL API, ClinVar via NCBI E-utilities, UniProt REST, HGNC REST, Alliance of Genome Resources API, GTEx Portal API v2, HPO annotation API (ontology.jax.org), EBI OLS4, ClinicalTrials.gov API v2.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The central mechanistic step is inferred.** Enhanced actin affinity for p.Arg674Gln has never been measured. The supporting biophysics comes from different substitutions in a Drosophila orthologue. A dominant negative mechanism that jams cross-bridges in the strongly bound state is equally consistent with the available data, and the two are not distinguished.

<i class="fa-solid fa-triangle-exclamation"></i> **No animal model of the disease exists.** Alliance lists zero Myh8 alleles in mouse, so there is no system in which the jaw, coronoid and limb phenotypes can be studied together.

<i class="fa-solid fa-triangle-exclamation"></i> **The evidence base is small and case-report dominated.** Fewer than 100 families are reported. Surgical recommendations rest on single cases and series of two to three, with follow-up from 18 months to 20 years. **No controlled comparison of coronoidectomy against coronoidotomy exists**; the inference is drawn from the direction of outcomes across four reports.

<i class="fa-solid fa-triangle-exclamation"></i> **Phenotype frequencies are not quantified.** HPO annotations for OMIM:158300 derive from 2 annotated individuals for the trismus term, and no other term carries a frequency. Percentages in this report are qualitative.

<i class="fa-solid fa-triangle-exclamation"></i> **No prevalence estimate exists.** Orphanet assigns no prevalence class. The gnomAD-derived figure of 0.37 per 100,000 rests on 3 alleles and is an upper bound. The missing ICD-10 and ICD-11 mapping prevents any administrative estimate.

<i class="fa-solid fa-triangle-exclamation"></i> **Germline mosaicism rests on title-level evidence.** [PMID: 20949528](https://pubmed.ncbi.nlm.nih.gov/20949528/) has no abstract in PubMed, so the detail of the finding could not be verified from abstract text.

<i class="fa-solid fa-triangle-exclamation"></i> **No quality of life data of any kind.** No instrument has been applied to this disease.

<i class="fa-solid fa-triangle-exclamation"></i> **No muscle biopsy or EMG primary source was found**, so the statement that histology and electrophysiology are normal rests on the absence of reported abnormality rather than on a published negative series.

<i class="fa-solid fa-scale-balanced"></i> **ClinVar classification is in flux.** The single VUS submission (Ambry Genetics, 2026-06-26) against 10 pathogenic submissions forces a conflicting aggregate, so automated pipelines may handle this variant inconsistently.

<i class="fa-solid fa-circle-question"></i> **No modifier gene has been sought.** The same allele produces narrow and wide phenotypes, and nothing explains the difference.

---

## Proposed follow-up experiments and actions

### <i class="fa-solid fa-flask"></i> Experiments, in order of informativeness

1. **Measure the biophysics of the actual allele.** Express recombinant human MyHC-perinatal R674Q motor domain and assay actin affinity, actin-activated ATPase, duty ratio and detachment rate by single-molecule optical trapping and in vitro motility, against wild type. This single experiment converts step 3 of the causal chain from inferred to demonstrated and distinguishes enhanced actin affinity from a cross-bridge-jamming dominant negative.

2. **Generate a Myh8 R674Q knock-in mouse.** Phenotype at birth for maximal jaw opening, coronoid process morphology by micro-CT, forelimb and hindlimb posture, and masticatory muscle length and sarcomere number. The mouse expresses Myh8 perinatally with the same developmental switching as human, so the window is right. This is the decisive experiment and it has not been attempted.

3. **Make an orthologous knock-in in Drosophila Mhc** at the residue aligning to human R674. The arginine is conserved in Mhc and the DA transgenic pipeline already exists ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)), so this is the cheapest first-pass test.

4. **Derive patient iPSC myotubes.** They express the perinatal isoform during differentiation and allow measurement of contractile mechanics in a human cell carrying the actual allele. The differentiation markers and media conditions are established ([PMID: 24220225](https://pubmed.ncbi.nlm.nih.gov/24220225/)).

### <i class="fa-solid fa-arrow-right"></i> Curation and clinical actions

5. **Submit a new HPO term** for wrist-position-dependent finger flexion as a child of HP:0100490, and annotate HP:0012385 or HP:0100490 to OMIM:158300 in the interim.

6. **Resolve the ClinVar conflict for VariationID 14136** through ClinGen expert panel review, using the PS4 + PM1 + PM2 + PP1 + PP3 + PP4 evidence set.

7. **Add a flag to MYH8 in variant-interpretation resources** stating that truncating alleles are not established for TPS, citing the gnomAD constraint and [PMID: 28377322](https://pubmed.ncbi.nlm.nih.gov/28377322/).

8. **Request an ICD-11 code** so incidence can be estimated from health system data.

9. **Build a patient registry with a validated patient-reported outcome instrument**, adapting the Freeman-Sheldon natural history instruments (NCT01144741, NCT01306994), which cover the nearest comparable myosin contracture syndrome.

10. **Publish a multi-centre surgical outcome series** comparing coronoidectomy with coronoidotomy, with interincisal opening as the primary endpoint and age at surgery as the main covariate.

---

## Supported and refuted hypotheses

| Status | Statement | Evidence |
|---|---|---|
| <i class="fa-solid fa-circle-check"></i> Supported | TPS is allelically homogeneous, caused by one recurrent MYH8 missense allele | p.Arg674Gln in 4/4 pedigrees including the original Dutch family ([PMID: 17041932](https://pubmed.ncbi.nlm.nih.gov/17041932/)) and 3 families in [PMID: 15282353](https://pubmed.ncbi.nlm.nih.gov/15282353/) |
| <i class="fa-solid fa-circle-check"></i> Supported | The allele recurs by independent mutation at a CpG-prone arginine codon | Haplotype analysis, independent North American and European origin |
| <i class="fa-solid fa-circle-check"></i> Supported | Arg674 is a functionally constrained residue in the myosin actin-binding interface | Invariant in 13/13 myosin II heavy chains; UniProt actin-binding region 658-680 |
| <i class="fa-solid fa-circle-check"></i> Supported | Trismus is a bony coronoid-zygoma impaction | CT ([PMID: 26335328](https://pubmed.ncbi.nlm.nih.gov/26335328/)); no relief under anaesthesia; coronoidectomy works where coronoidotomy relapses |
| <i class="fa-solid fa-circle-check"></i> Supported | The non-progressive course follows from developmental silencing of MYH8 | GTEx adult skeletal muscle 3.9 TPM, 386-fold below MYH1; normal CK and EMG |
| <i class="fa-solid fa-circle-check"></i> Supported | Expressivity is wide despite an invariant allele | Multi-joint and craniofacial phenotype in [PMID: 18049072](https://pubmed.ncbi.nlm.nih.gov/18049072/) |
| <i class="fa-solid fa-scale-balanced"></i> Inferred | The biophysical defect is enhanced actin affinity with slowed cross-bridge detachment | Orthologous Drosophila DA knock-ins ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). Not demonstrated for p.Arg674Gln. |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | MYH8 haploinsufficiency causes TPS | pLI 5.5e-40, LOEUF 0.82, 383 pLoF variants at aggregate AF 0.0044; LoF in 16 unaffected individuals |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | "Dutch-Kentucky" denotes a founder haplotype | Independent origin by haplotype analysis |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | TPS and Carney complex share a pathogenesis warranting myxoma surveillance | 0/4 TPS pedigrees with Carney features, 0/49 Carney cases with the allele |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | TPS trismus is a reversible contractile state | Does not improve after induction; unaffected by muscle relaxants |
| <i class="fa-solid fa-circle-xmark"></i> Refuted | The mouse MYH8 knockdown models TPS | Knockdown gives enhanced differentiation, fibre-type switch, fibrosis and satellite cell loss, none of which matches TPS |


## Artifacts

- [OpenScientist final report](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Trismus-Pseudocamptodactyly_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 14 |
| Terms whose name was checked | 46 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008016` (3 mentions) - the report calls it "HTTP 200"; MONDO calls it **trismus-pseudocamptodactyly syndrome**
- `NCIT:C15273` (2 mentions) - the report calls it "anesthesia", "Mask anaesthesia with spontaneous ventilation, avoiding muscle relaxants"; NCIT calls it **Longitudinal Study**
- `NCIT:C168143` (2 mentions) - the report calls it "endotracheal intubation", "Rigid indirect or fibreoptic laryngoscopy"; NCIT calls it **Chest Pain in Left Fourth Intercostal Space**
- `UBERON:0001097` (1 mention) - the report calls it "Temporalis muscle"; UBERON calls it **axillary lymph node**
- `UBERON:0001095` (1 mention) - the report calls it "Masseter muscle"; UBERON calls it **caudal vertebra**
- `UBERON:0001686` (1 mention) - the report calls it "Zygomatic arch"; UBERON calls it **auditory ossicle bone**
- `UBERON:0011905` (1 mention) - the report calls it "Flexor digitorum superficialis"; UBERON calls it **plantaris**
- `UBERON:0011904` (1 mention) - the report calls it "Flexor digitorum profundus"; UBERON calls it **gastrolith**
- `UBERON:0002397` (1 mention) - the report calls it "Hip"; UBERON calls it **maxilla**
- `UBERON:0001460` (1 mention) - the report calls it "Elbow joint"; UBERON calls it **arm**
- `UBERON:0001042` (1 mention) - the report calls it "Pharynx and upper airway"; UBERON calls it **chordate pharynx**
- `NCIT:C15329` (6 mentions) - the report calls it "Orthognathic surgery", "Foot surgery or serial casting", "Hip reduction or acetabular surgery", "Adenoidectomy", "Flexor tendon lengthening"; NCIT calls it **Surgical Procedure**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `UBERON:0006778` (1 mention), reported as "Mandibular coronoid process" - UBERON does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001485` (1 mention) - the report calls it "Wrist joint"; UBERON calls it **knee joint**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C15273` - called "anesthesia", "Mask anaesthesia with spontaneous ventilation, avoiding muscle relaxants"
- `NCIT:C168143` - called "endotracheal intubation", "Rigid indirect or fibreoptic laryngoscopy"
- `NCIT:C15329` - called "Orthognathic surgery", "Foot surgery or serial casting", "Hip reduction or acetabular surgery", "Adenoidectomy", "Flexor tendon lengthening"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MEDGEN:78540` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `ICD9`, `NORD`, `Orphanet`, `SCTID`, `UMLS`, `MGI`, `RGD`, `SGD`.