---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T06:40:01.330633'
end_time: '2026-12-05T07:34:54.305514'
duration_seconds: 3292.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 4
  mondo_id: MONDO:0012195
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:609128
  synonyms: distal arthrogryposis type IID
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
provider_job_id: 0ac7cc19-3569-430d-a7e8-8be638cefb4e
provider_job_url: https://www.openscientist.io/job/0ac7cc19-3569-430d-a7e8-8be638cefb4e
run_metadata:
  job_id: 0ac7cc19-3569-430d-a7e8-8be638cefb4e
citation_count: 54
reference_validation:
  total_references: 55
  verified: 55
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 35
  quotes_valid: 35
  relevance_assessed: 55
  on_topic: 21
  off_topic: 3
  off_topic_references:
  - PMID:37102433
  - PMID:41191822
  - PMID:42462055
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 67
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 38
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0012195
    reported_labels:
    - MONDO
    ontology_label: arthrogryposis-severe scoliosis syndrome
  - term_id: CL:0002372
    reported_labels:
    - Skeletal muscle myotube
    ontology_label: myotube
  - term_id: UBERON:0011823
    reported_labels:
    - Joint capsule
    ontology_label: dense connective tissue
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 4
- **MONDO ID:** MONDO:0012195 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:609128
- **Synonyms:** distal arthrogryposis type IID
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 4** covering all of the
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

# Distal arthrogryposis type 4 (MONDO:0012195, OMIM:609128): a disease entity with no recorded causal gene

## Summary

**Distal arthrogryposis type 4 (DA4) has no recorded causal gene.** That is a verified property of the entity, not a gap in this report. Three independent checks agree: the HPO annotation service for OMIM:609128 returns `"genes": []`, ClinVar holds zero submitted variants for the disease name or for its UMLS concept C1836756, and the Genetic Testing Registry lists no DA4 test. OMIM 609128 has no molecular basis section. The research-question field "causal gene(s): not recorded" is accurate, and a knowledge base entry must state it rather than borrowing a gene from a neighbouring distal arthrogryposis subtype. By contrast every sibling subtype queried the same way carries a gene: DA1 (OMIM:108120, *TPM2*), DA2A/Freeman-Sheldon (OMIM:193700, *MYH3*), DA2B/Sheldon-Hall (OMIM:601680, *TNNI2*), DA3/Gordon (OMIM:114300, *PIEZO2*), DA5 (OMIM:108145, *PIEZO2*).

The reason is historical and quantitative. DA4 originated as Hall's "distal arthrogryposis type IID" in 1982 ([PMID: 7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/)) and was renumbered to DA4 in the Bamshad revision of 1996 ([PMID: 8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/)). Orphanet's own epidemiology record for ORPHA:65720 gives a worldwide case count of exactly **2.0 families**, with the source field reading `3565478[PMID]_7039311[PMID]`, and a point prevalence class of **less than 1 per 1,000,000**. Two pedigrees, one from 1982 and one from 1987, are too few for linkage, and no third family has accrued in 39 years because a modern patient with this presentation is sequenced and receives a molecularly defined label instead.

The mechanism DA4 inherits from its molecular neighbours is **gain of contractile function in fetal fast-twitch muscle**, not weakness and not haploinsufficiency. Thin-filament distal arthrogryposis mutations raise actomyosin ATPase rates and myofilament calcium sensitivity in vitro ([PMID: 17194691](https://pubmed.ncbi.nlm.nih.gov/17194691/), [PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/), [PMID: 23378224](https://pubmed.ncbi.nlm.nih.gov/23378224/)). gnomAD v4.1 constraint across 17,329 MANE transcripts shows the dominant sarcomeric genes tolerate heterozygous loss of function while being missense-constrained (dominant-mechanism genes median missense-constraint percentile 91.7 versus 36.6 for the recessive genes, Mann-Whitney U=16, p=0.022). IMPC null alleles of ten distal arthrogryposis genes produce lethality or metabolic phenotypes and **no contracture term at all**, while a missense knock-in zebrafish carrying the *MYH3* R672H-equivalent allele reproduces scoliosis with vertebral fusions and is normalised by the myosin ATPase inhibitor para-aminoblebbistatin ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)). The allele matters, the gene dose does not, which is what gain of function predicts.

---

## 1. Disease information

<i class="fa-solid fa-table"></i> Identifiers and cross-references, retrieved from OLS4, MedGen, HPO and Orphadata.

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0012195 | Distal arthrogryposis type 4 |
| OMIM | 609128 | ARTHROGRYPOSIS, DISTAL, TYPE 4; DA4 |
| Orphanet | ORPHA:65720 | Arthrogryposis-severe scoliosis syndrome (exact MONDO match) |
| ICD-10 | Q68.8 | Other specified congenital musculoskeletal deformities (attributed, narrower-term-broader-term) |
| ICD-11 | LD26.4Y | Other specified structural developmental anomalies of the musculoskeletal system |
| UMLS | C1836756 | Distal arthrogryposis type 4 |
| MedGen | UID 373169 | Distal arthrogryposis type 4 |
| MeSH | D001176 | Arthrogryposis (parent term only; no DA4-specific descriptor) |
| Orphanet typology | | Malformation syndrome |

**Synonyms:** distal arthrogryposis type IID (Hall's original designation), DA4, DA2D, arthrogryposis-severe scoliosis syndrome (Orphanet preferred term), arthrogryposis multiplex congenita distal type 4.

**What the disease is.** DA4 is an autosomal dominant congenital contracture syndrome defined by distal limb contractures (camptodactyly, clubfoot, toe deviation) combined with **severe scoliosis in the absence of vertebral segmentation anomalies**. The MedGen definition is explicit about what separates it from the rest of the group: "Distal arthrogryposis type 4 (DA4) is distinguished by the presence of scoliosis (summary by Bamshad et al., 2009)." Intelligence is described as normal and there are no visceral anomalies, consistent with Hall's founding definition of the distal arthrogryposes ([PMID: 7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/)): "There are no associated visceral anomalies; intelligence is normal."

**Source of information.** All DA4 content in public resources is **aggregated disease-level annotation derived from two case reports**, not from EHR, registry or cohort data. No DA4 patient has ever been entered into a clinical trial, a registry or a sequencing cohort under that label. Everything in sections 2 to 15 that is DA4-specific comes from two papers; everything else is transferred from the parent group and labelled as such.

{{figure:plot_1.png|caption=DA4 compared with other distal arthrogryposis subtypes. DA4 carries 25 HPO terms but an empty gene list and zero ClinVar variants, while DA1, DA2A, DA2B, DA3 and DA5 each carry an assigned causal gene (TPM2, MYH3, TNNI2, PIEZO2).}}

---

## 2. Etiology

**Causal factors.** Genetic, Mendelian, autosomal dominant (HP:0000006). The causative gene is unknown. The 1987 report documents transmission through three generations of a Brazilian family ([PMID: 3565478](https://pubmed.ncbi.nlm.nih.gov/3565478/)): "This autosomal dominant trait was described by Hall et al [1982] and is characterized by scoliosis without associated vertebral anomalies and distal contractures."

**Genetic risk factors.** <i class="fa-solid fa-circle-xmark"></i> No causal variant, no susceptibility locus and no modifier allele has been reported for DA4. There is no linkage interval; the two published families were never mapped. The candidate set has to be imported from molecularly solved distal arthrogryposis: *TNNI2*, *TNNT3*, *TPM2*, *MYH3*, *MYH8*, *MYBPC1*, *MYLPF*, *PIEZO2*, *CHRNG*, *ECEL1*, *FBN2*, *TTN*, *DYNC1H1*, *RYR1*, *ZC4H2*. In a 153-kindred DA1/DA2B series, "Disease-causing mutations in 56/153 (37%) kindreds including 14/48 (29%) with DA1 and 42/105 (40%) with DA2B were distributed nearly equally across TNNI2, TNNT3, TPM2, and MYH3" ([PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/)). DA4 kindreds were not part of any gene-discovery cohort, which is the direct explanation for the absent gene assignment.

**Environmental risk factors.** <i class="fa-solid fa-circle-xmark"></i> None identified for DA4. For the parent phenotype of multiple congenital contractures, non-genetic causes are mechanical (oligohydramnios, uterine constraint), maternal (anti-acetylcholine-receptor antibody transfer), teratogenic and infectious. Those belong to the differential diagnosis, not to DA4, which has an established dominant pedigree.

**Protective factors.** <i class="fa-solid fa-circle-xmark"></i> None reported, genetic or environmental. gnomAD contains no protective allele annotation for any distal arthrogryposis gene.

**Gene-environment interactions.** Not reported for DA4. The general mechanism supplies one interaction demonstrated in animals rather than humans: extrinsic mechanical stimulation from maternal and littermate movement partially rescues the skeletal phenotype of muscleless-limb mice, which is why immobilised chicks are affected at all joints and muscleless mice at only a subset ([PMID: 20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/)). Transferred to humans, this predicts that fetal position and amniotic fluid volume modulate contracture severity for a fixed genotype. That is inference, not measurement.

---

## 3. Phenotypes

The complete HPO annotation set for OMIM:609128 is **25 terms**. There is **no frequency value on any term**, and one onset qualifier in the whole set. Twenty-one terms trace to [PMID: 3565478](https://pubmed.ncbi.nlm.nih.gov/3565478/) and four to the OMIM clinical synopsis. The `"medicalActions"` array is empty.

<i class="fa-solid fa-triangle-exclamation"></i> Because every annotation derives from one or two pedigrees, **no DA4 phenotype frequency can be stated as a counted proportion**. Any percentage published for DA4 is an editorial judgement taken from a single 1987 family.

| HPO term | Label | Phenotype type | Onset | Source |
|---|---|---|---|---|
| HP:0005684 | Distal arthrogryposis | Physical manifestation | Congenital | PMID:3565478 |
| HP:0002650 | Scoliosis | Clinical sign | Infancy to childhood | PMID:3565478 |
| HP:0004626 | Lumbar scoliosis | Clinical sign | Childhood | PMID:3565478 |
| HP:0002808 | Kyphosis | Clinical sign | Childhood | PMID:3565478 |
| HP:0012385 | Camptodactyly | Physical manifestation | **HP:0003577 congenital onset** | PMID:3565478 |
| HP:0001215 | Camptodactyly of 2nd-5th fingers | Physical manifestation | Congenital | PMID:3565478 |
| HP:0001762 | Talipes equinovarus | Physical manifestation | Congenital | PMID:3565478 |
| HP:0008110 | Equinovarus deformity | Physical manifestation | Congenital | PMID:3565478 |
| HP:0100499 | Tibial deviation of toes | Physical manifestation | Congenital | OMIM synopsis |
| HP:0100500 | Fibular deviation of toes | Physical manifestation | Congenital | PMID:3565478 |
| HP:0010326 | Deviation of the 2nd toe | Physical manifestation | Congenital | PMID:3565478 |
| HP:0005650 | 2-5 finger cutaneous syndactyly | Physical manifestation | Congenital | PMID:3565478 |
| HP:0000954 | Single transverse palmar crease | Clinical sign | Congenital | PMID:3565478 |
| HP:0000938 | Osteopenia | Imaging abnormality | Childhood | PMID:3565478 |
| HP:0000639 / HP:0000666 | Nystagmus | Clinical sign | Unspecified | PMID:3565478 |
| HP:0000473 | Torticollis | Clinical sign | Congenital | OMIM synopsis |
| HP:0000267 | Cranial asymmetry | Physical manifestation | Congenital | OMIM synopsis |
| HP:0002162 | Low posterior hairline | Physical manifestation | Congenital | OMIM synopsis |
| HP:0000294 | Low anterior hairline | Physical manifestation | Congenital | PMID:3565478 |
| HP:0005280 | Depressed nasal bridge | Physical manifestation | Congenital | OMIM synopsis |
| HP:0008589 | Hypoplastic helices | Physical manifestation | Congenital | PMID:3565478 |
| HP:0000059 | Hypoplastic labia majora | Physical manifestation | Congenital | PMID:3565478 |
| HP:0010864 | Severe intellectual disability | Behavioural/cognitive | Childhood | PMID:3565478 |
| HP:0000006 | Autosomal dominant inheritance | Inheritance modifier | n/a | PMID:3565478 |

<i class="fa-solid fa-scale-balanced"></i> **Two annotations conflict with the entity definition and should be flagged as low-confidence single-pedigree observations.** HP:0010864 (severe intellectual disability) contradicts both the Orphanet description ("Intelligence is normal") and Hall's founding stipulation that the distal arthrogryposes carry no primary neurologic disease ([PMID: 7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/)): "There are no associated visceral anomalies; intelligence is normal." HP:0000639 (nystagmus) is similarly idiosyncratic. Propagating either as disease-defining misrepresents DA4.

**Severity and progression.** The contractures are congenital and non-progressive, which is the defining property of the distal arthrogryposis group. The scoliosis is the progressive element and gives the entity its Orphanet name. In the related multiple pterygium series, "Bracing and serial spine casting appear to be beneficial for a few years", and *MYH3* carriers reached curves of 50 degrees or more before age 4 ([PMID: 34440395](https://pubmed.ncbi.nlm.nih.gov/34440395/)), which is the severity trajectory most applicable to DA4.

**Quality of life.** No DA4-specific instrument data exist. The transferable measurements come from the distal arthrogryposis stratum of arthrogryposis multiplex congenita cohorts (section 11): current knee involvement costs 27.7% of WeeFIM mobility score and each additional perinatal joint contracture costs 3.1% ([PMID: 41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/)). In 60 adults with arthrogryposis multiplex congenita, mean HADS-depression was 4.0 ± 3.6 with 19% showing some signs of depression, similar to the general US adult population, and occupation status, age, sex, physical independence, environmental factors, anxiety and fatigue together explained 52.2% of the variance ([PMID: 37102433](https://pubmed.ncbi.nlm.nih.gov/37102433/)).

---

## 4. Genetic and molecular information

**Causal genes.** <i class="fa-solid fa-circle-xmark"></i> **None recorded.** No gene symbol, no HGNC ID, no OMIM molecular basis entry, no locus. Verified by the HPO annotation API (`"genes": []`), ClinVar E-utilities (0 variants for `"Arthrogryposis, distal, type 4"[dis]`, for the free-text name, and for UMLS C1836756) and GTR (no registered test).

**Pathogenic variants.** <i class="fa-solid fa-circle-xmark"></i> Zero variants of any classification (pathogenic, likely pathogenic, VUS) are submitted against DA4 in ClinVar. There is no variant nomenclature to report, no allele frequency to quote and no ACMG/AMP classification exercise to describe. Origin is germline by pedigree inference (three-generation dominant transmission); no somatic involvement has been proposed and COSMIC is not applicable.

**Functional consequence, inferred from the group.** The dominant distal arthrogryposis genes act through gain-of-function or dominant-negative missense substitutions, not haploinsufficiency. gnomAD v4.1 constraint metrics across MANE Select transcripts:

| Gene | pLI | LOEUF | Observed/expected LoF | Missense Z | Missense constraint percentile | Inferred DA mechanism |
|---|---|---|---|---|---|---|
| *MYH3* | 0.00 | 0.60 | 126/242 | 4.67 | 97.9 | Gain of function (dominant) |
| *TPM2* | 0.00 | 0.87 | 26/41 | 3.31 | 92.9 | Gain of function (dominant) |
| *MYH8* | 0.00 | 0.78 | 168/244 | 3.23 | 92.5 | Gain of function (dominant) |
| *PIEZO2* | - | - | - | 3.03 | 90.9 | Gain of function (dominant) |
| *TNNI2* | 0.01 | 0.82 | 14/27 | - | - | Gain of function (dominant) |
| *TNNT3* | 0.00 | 0.87 | 36/55 | - | - | Gain of function (dominant) |
| *MYBPC1* | - | - | - | - | - | Dominant negative |
| *DYNC1H1* | - | 0.12 | - | - | - | LoF-constrained, dominant |
| *FBN2* | - | 0.31 | - | - | - | LoF-constrained, dominant |
| *CHRNG* | - | - | - | - | ~37 | Recessive loss of function |
| *ECEL1* | - | - | - | - | ~37 | Recessive loss of function |

<i class="fa-solid fa-circle-check"></i> Dominant-mechanism genes (n=8) had a median missense-constraint percentile of 91.7 against 36.6 for the two recessive genes (Mann-Whitney U=16, p=0.022).

<i class="fa-solid fa-circle-xmark"></i> **Honest negative:** within the dominant set, missense percentile was not significantly higher than LoF percentile (paired Wilcoxon W=8.0, p=0.19, n=8). *DYNC1H1* (LOEUF 0.12) and *FBN2* (LOEUF 0.31) are themselves LoF-constrained, so the dominant group is not mechanistically uniform. The per-gene pattern for the sarcomeric genes is clear; the group-level statistic rests on 8 versus 2 genes and is descriptive.

**Practical consequence for variant interpretation.** Heterozygous truncating alleles of *TPM2*, *TNNI2*, *TNNT3*, *MYH3* and *MYH8* occur in the general population at roughly half to three-quarters of expectation, with pLI near zero. A truncating variant found in one of these genes in a DA4-like patient should not be reported as causal without further evidence.

{{figure:plot_4.png|caption=gnomAD v4.1 constraint for distal arthrogryposis genes across 17,329 MANE transcripts. The dominant sarcomeric genes sit high on missense constraint (MYH3 Z=4.67, 97.9th percentile) while tolerating heterozygous loss of function (pLI near zero, LOEUF 0.60 to 0.87), the signature of a gain-of-function mechanism.}}

**Modifier genes.** <i class="fa-solid fa-circle-xmark"></i> None identified for DA4. Exome sequencing of 89 arthrogryposis families found that "Eleven out of 58 families (19.0%) showed evidence for potential involvement of pathogenic variation at more than one locus" ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)), which supplies a mechanism by which the atypical features of the historical DA4 families (nystagmus, intellectual disability) could arise from a second locus rather than from the DA4 allele itself.

**Epigenetics.** <i class="fa-solid fa-circle-xmark"></i> No methylation signature, histone or chromatin study exists for DA4 or for any distal arthrogryposis subtype. ENCODE, Roadmap Epigenomics and DiseaseMeth contain no DA entry.

**Chromosomal abnormalities.** <i class="fa-solid fa-circle-xmark"></i> None reported for DA4; DECIPHER and dbVar hold no DA4-associated CNV. For arthrogryposis in general, chromosomal causes exist and must be excluded first: among 504 clubfoot cases in a population-based registry, 31 (6.1%) had chromosomal abnormalities ([PMID: 32592281](https://pubmed.ncbi.nlm.nih.gov/32592281/)), and mosaic trisomy 9 presenting with arthrogryposis required FISH on abdominal wall muscle after a normal blood karyotype ([PMID: 16732770](https://pubmed.ncbi.nlm.nih.gov/16732770/)).

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable to DA4.** No toxin, radiation, pollutant, occupational exposure, lifestyle factor or infectious agent has been implicated. CTD holds no DA4 entry. The disease segregates as a Mendelian dominant trait through three generations.

Infectious and teratogenic arthrogryposis is real and belongs to the differential diagnosis. Japanese encephalitis virus genotype IV caused hydranencephaly-porencephaly in 235 piglets, where "Arthrogryposis, scoliosis, and kyphosis were observed in a small subset of the cases, which had myelodysplasia" ([PMID: 41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/)). Congenital Oropouche virus infection has been associated with arthrogryposis in human newborns ([PMID: 39423837](https://pubmed.ncbi.nlm.nih.gov/39423837/), [PMID: 42944021](https://pubmed.ncbi.nlm.nih.gov/42944021/)). These are neurogenic arthrogryposes with CNS lesions and do not resemble DA4, which has normal intelligence and no visceral anomaly.

---

## 6. Mechanism and pathophysiology

### The causal chain

DA4 has no gene, so steps 1 and 2 are inferred by membership in the dominant distal arthrogryposis group rather than demonstrated for DA4. Steps 3 to 11 carry in vitro, model-organism or human-clinical evidence from that group.

1. A **heterozygous missense allele** arises in a gene encoding a fast-twitch sarcomeric or thin-filament regulatory protein. *(Inferred for DA4. Demonstrated for DA1, DA2A and DA2B: [PMID: 23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/).)*
2. The mutant protein **is incorporated** alongside wild-type protein into developing myofibrils, producing a mixed filament population, which **results in** a dominant effect at the filament level rather than a 50% reduction in protein. *(Inferred for DA4; demonstrated for TPM2 p.K7del, which impairs head-to-tail polymerisation and sarcomere incorporation, [PMID: 23378224](https://pubmed.ncbi.nlm.nih.gov/23378224/).)*
3. The altered tropomyosin-troponin steric switch **is held near the open position**, which **permits** strong myosin head binding to actin at resting calcium. *(Demonstrated in vitro: "During the ATPase cycle the movement of the mutant tropomyosin is restrained, it is located near the open position, which allows strong binding of the myosin heads to actin even at low Ca2+", [PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/).)*
4. This **leads to** increased actomyosin ATPase rate and increased myofilament calcium sensitivity. *(Demonstrated: "Thin filaments containing either a troponin or beta-TM DA mutant produced significantly enhanced ATPase rates at all calcium concentrations", [PMID: 17194691](https://pubmed.ncbi.nlm.nih.gov/17194691/); replicated in patient-derived myofibres, [PMID: 23378224](https://pubmed.ncbi.nlm.nih.gov/23378224/).)*
5. Increased calcium sensitivity **causes** hypercontractility of developing fast-twitch fetal skeletal muscle, so the muscle fails to relax fully. *(Proposed by the authors of the primary assay: "We propose the mutations cause increased contractility of developing fast-twitch skeletal muscles, thus causing muscle contractures and the development of the observed limb deformities", [PMID: 17194691](https://pubmed.ncbi.nlm.nih.gov/17194691/).)*
6. Sustained muscle shortening **holds the fetal limb** in a fixed posture, which **reduces** joint excursion during joint morphogenesis. *(Inferred step, bridging in vitro to in vivo.)*
7. Reduced fetal joint movement **results in** abnormal joint cavitation and altered rudiment and joint shape. *(Demonstrated in animal models: "In both immobilized chicks and 'muscleless limb' mice, a range of effects are seen, such as shorter rudiments with less bone formation, changes in rudiment and joint shape, and abnormal joint cavitation", [PMID: 20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/).)*
8. Defective cavitation plus periarticular connective-tissue shortening **produces** the fixed congenital contractures present at birth: camptodactyly (HP:0012385), talipes equinovarus (HP:0001762), toe deviation (HP:0100500).
9. **Branch A, axial:** asymmetric paraspinal muscle tone and abnormal trunk loading **lead to** progressive scoliosis **without** vertebral segmentation anomalies, which is the defining DA4 feature. *(Inferred for DA4 from the 1987 description of "scoliosis without associated vertebral anomalies", [PMID: 3565478](https://pubmed.ncbi.nlm.nih.gov/3565478/). Demonstrated in the smyhc1 R673H zebrafish, where heterozygotes "developed notochord kinks that progressed to scoliosis with vertebral fusions", [PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/).)*
10. **Branch B, skeletal fragility:** reduced fetal and postnatal loading **leads to** reduced bone formation and osteopenia (HP:0000938), which **results in** elevated fracture risk. *(Human clinical: "Postoperative fractures occurred in 9.4% of patients, and infections in 5.3%", [PMID: 41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/).)*
11. **Branch C, respiratory endpoint:** severe scoliosis **causes** restrictive lung disease and, at the extreme, pulmonary hypertension. *(Human clinical, in a distal arthrogryposis syndrome: "His pulmonary functions were indicative of a restrictive lung disease potentially caused by severe scoliosis", [PMID: 32392656](https://pubmed.ncbi.nlm.nih.gov/32392656/).)*

**Alternative branch not taken by DA4.** True loss of a fast-muscle component gives weakness and segmental amyoplasia rather than hypercontractility: "The mylpfa mutant had reduced trunk contractile force and complete pectoral fin paralysis, demonstrating that mylpf impairment most severely affects limb movement" ([PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)). Both routes converge on congenital contractures through reduced fetal movement, which is why the fetal akinesia sequence "is an aetiologically non-specific symptom complex that can be caused by a number of underlying mechanisms" ([PMID: 3101283](https://pubmed.ncbi.nlm.nih.gov/3101283/)).

```dot
digraph DA4 {
  rankdir=TB;
  "Heterozygous missense\nallele (gene unknown\nfor DA4)" -> "Mutant protein in\nmixed myofibril" [style=dashed];
  "Mutant protein in\nmixed myofibril" -> "Tropomyosin held\nnear open position";
  "Tropomyosin held\nnear open position" -> "Raised actomyosin ATPase\nand Ca2+ sensitivity";
  "Raised actomyosin ATPase\nand Ca2+ sensitivity" -> "Fetal fast-twitch muscle\nhypercontractility";
  "Fetal fast-twitch muscle\nhypercontractility" -> "Reduced fetal\njoint excursion" [style=dashed];
  "Reduced fetal\njoint excursion" -> "Abnormal joint cavitation\nand rudiment shape";
  "Abnormal joint cavitation\nand rudiment shape" -> "Fixed distal contractures\nat birth";
  "Reduced fetal\njoint excursion" -> "Reduced bone formation\nosteopenia HP:0000938";
  "Reduced bone formation\nosteopenia HP:0000938" -> "Fracture in 9.4%\nafter surgery";
  "Fetal fast-twitch muscle\nhypercontractility" -> "Asymmetric paraspinal\ntone and trunk loading" [style=dashed];
  "Asymmetric paraspinal\ntone and trunk loading" -> "Severe scoliosis\nno vertebral anomaly";
  "Severe scoliosis\nno vertebral anomaly" -> "Restrictive lung disease\npulmonary hypertension";
  "Mutant protein in\nmixed myofibril" -> "Alternative: true LoF\n(MYLPF) weakness" [style=dashed];
  "Alternative: true LoF\n(MYLPF) weakness" -> "Segmental amyoplasia";
  "Segmental amyoplasia" -> "Fixed distal contractures\nat birth";
}
```

### Detail by category

**Molecular pathways.** Striated muscle contraction (Reactome R-HSA-390522), calcium regulation of the thin filament, actomyosin cross-bridge cycling. KEGG contains no distal arthrogryposis pathway. <i class="fa-solid fa-circle-xmark"></i> No signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) has been implicated.

**GO biological process terms:** GO:0006936 muscle contraction; GO:0006942 regulation of striated muscle contraction; GO:0030049 muscle filament sliding; GO:0003009 skeletal muscle contraction; GO:0007517 muscle organ development; GO:0060537 muscle tissue development; GO:0051480 regulation of cytosolic calcium ion concentration; GO:0072498 embryonic skeletal joint morphogenesis; GO:0060350 endochondral bone growth; GO:0001503 ossification.

**GO cellular component terms:** GO:0030017 sarcomere; GO:0030016 myofibril; GO:0005865 striated muscle thin filament; GO:0032982 myosin filament; GO:0005861 troponin complex; GO:0016529 sarcoplasmic reticulum; GO:0005884 actin filament.

**Cell types (CL):** CL:0000190 fast muscle cell; CL:0002372 skeletal muscle myotube; CL:0000515 skeletal muscle myoblast; CL:0000187 muscle cell; CL:0000138 chondrocyte (joint interzone); CL:0000062 osteoblast; CL:0000100 motor neuron (relevant to neurogenic differential diagnoses, not to DA4 itself).

**Protein dysfunction.** Altered function without misfolding or aggregation. The substitutions change the dynamics of the regulatory switch. Glu139 deletion in beta-tropomyosin "increased strongly the flexibility of tropomyosin and kept its strands near the inner domain of actin", and "decreased also the amount of the myosin heads which bound strongly to actin at high Ca2+ and increased the number of these heads at relaxation; this may contribute to contractures and muscle weakness" ([PMID: 29196649](https://pubmed.ncbi.nlm.nih.gov/29196649/)). UniProt entries of interest: P07951 (TPM2), P48788 (TNNI2), P45378 (TNNT3), P11055 (MYH3), P13535 (MYH8).

**Metabolic changes.** <i class="fa-solid fa-circle-xmark"></i> No metabolomic study of any distal arthrogryposis subtype exists. HMDB, MetaboLights and Metabolomics Workbench hold no entry. One indirect signal: IMPC *Tnni2* null mice showed decreased circulating glucose and decreased total body fat, which is a knockout phenotype and does not describe the human missense disease.

**Immune involvement.** <i class="fa-solid fa-circle-xmark"></i> None. DA4 is not autoimmune, immunodeficient or inflammatory. The only immune-mediated arthrogryposis is maternal anti-AChR antibody transfer, a separate non-heritable entity.

**Tissue damage.** The mechanism is developmental misconstruction, not injury. There is no oxidative stress, ischaemia, fibrosis or necrosis component. Periarticular soft tissue shortening and joint surface mis-shaping are the structural lesions; reduced bone formation is the secondary one.

**Biochemical abnormalities.** Increased myofilament calcium sensitivity and increased maximal actomyosin ATPase. No enzyme deficiency and no receptor defect. Ion channel defects appear only in the *PIEZO2*- and *RYR1*-related subtypes that sit in the differential diagnosis.

**Molecular profiling.** <i class="fa-solid fa-circle-xmark"></i> No transcriptomic, proteomic, metabolomic, lipidomic or single-cell dataset exists for DA4. GEO, ArrayExpress, PRIDE and the Human Cell Atlas return no DA4 study. One histological observation from the *PIEZO2* spectrum: "A systematic assessment of skeletal muscle involvement revealed a severe myofibrillar disarray in one case" ([PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)). In a *CPSFS1A* family with a novel *MYH3* variant, "the WB and pathological results did not indicate a significant change in the norm" ([PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)), so muscle pathology in this group is not reliably abnormal.

**Advanced technologies.** <i class="fa-solid fa-circle-xmark"></i> No spatial transcriptomics, multi-omics integration or CRISPR/RNAi screen has been applied to DA4 or to the distal arthrogryposis group. DepMap holds no relevant dependency.

---

## 7. Anatomical structures affected

| Level | Structure | Ontology term | Involvement |
|---|---|---|---|
| Organ | Musculature | UBERON:0001015 | Primary, fetal fast-twitch muscle |
| Organ | Vertebral column | UBERON:0002412 | Primary for the DA4 definition: severe scoliosis |
| Organ | Synovial joint | UBERON:0002217 | Primary: cavitation and shaping |
| Organ | Manus and manual digit | UBERON:0002398, UBERON:0002389 | Camptodactyly, syndactyly, ulnar deviation |
| Organ | Pes and pedal digit | UBERON:0002387, UBERON:0001466 | Talipes equinovarus, toe deviation |
| Organ | Knee joint | UBERON:0001485 | Dominant functional limitation (27.7% WeeFIM cost) |
| Organ | Hip joint | UBERON:0001464 | Dislocation in the parent group |
| Organ | Long bone | UBERON:0002495 | Secondary: osteopenia, fracture |
| Organ | Lung | UBERON:0002048 | Secondary: restrictive disease from scoliosis |
| Organ | Skin of neck, external ear | UBERON:0001037, UBERON:0001690 | Low hairline, hypoplastic helices |
| Tissue | Skeletal muscle tissue | UBERON:0001134 | Primary |
| Tissue | Joint capsule | UBERON:0011823 | Shortening |
| Tissue | Cartilage tissue | UBERON:0002418 | Abnormal cavitation |
| Cell | Fast muscle cell | CL:0000190 | Primary target |
| Cell | Skeletal muscle myotube | CL:0002372 | Developmental target |
| Cell | Chondrocyte | CL:0000138 | Joint shaping |
| Cell | Osteoblast | CL:0000062 | Reduced bone formation |
| Subcellular | Sarcomere | GO:0030017 | Primary lesion site |
| Subcellular | Striated muscle thin filament | GO:0005865 | Regulatory switch |
| Subcellular | Troponin complex | GO:0005861 | Calcium sensing |
| Subcellular | Sarcoplasmic reticulum | GO:0016529 | Calcium handling |

**Lateralization.** Limb involvement is bilateral and broadly symmetric in the distal arthrogryposes. Scoliosis is by definition asymmetric, and torticollis (HP:0000473) and cranial asymmetry (HP:0000267) in the DA4 annotation set are unilateral features. No systematic left-right bias has been reported, which is unsurprising at n=2.

**Body systems.** Musculoskeletal (primary). Respiratory (secondary, through scoliosis). Cardiovascular involvement is limited to pulmonary hypertension secondary to restrictive lung disease. Nervous, digestive, endocrine and genitourinary systems are not involved; hypoplastic labia majora (HP:0000059) is a single-family external genital finding with no reported functional consequence.

---

## 8. Temporal development

**Onset.** Congenital. The contractures are present at birth and originate in fetal life. The one HPO onset qualifier in the DA4 set is HP:0003577 (congenital onset) on camptodactyly. Prenatal detection is realistic: fetal akinesia deformation sequence, limited limb movement, scoliosis and clubfoot are visible on ultrasound and fetal MRI, and in a prenatal exome cohort "additional anomalies were detected between the second and third trimesters in 73.3% (11/15) of cases, predominantly secondary to progressive hydropic features (3/11 (27.3%)), arthrogryposis (3/11 (27.3%)) or brain anomaly (2/11 (18.2%))" ([PMID: 34940998](https://pubmed.ncbi.nlm.nih.gov/34940998/)).

**Onset pattern.** Chronic and static for the limbs, progressive for the spine.

**Progression and stages.** No formal staging system exists. The natural course has four phases that follow from the causal chain:

| Phase | Timing | What happens |
|---|---|---|
| Fetal | Second and third trimesters | Hypercontractility, reduced movement, joint mis-shaping. The window in which the deformity is created |
| Infancy to early childhood | 0 to 5 years | Contractures static. Serial casting and stretching most effective. Scoliosis appears |
| Childhood to adolescence | 5 to 18 years | Scoliosis progresses with growth. Surgical decisions on knees, hips and spine. Osteopenia and fracture risk accumulate |
| Adulthood | 18+ | Contractures stable. Function limited by residual deformity, pain and fatigue. Restrictive lung disease if the curve was severe |

**Disease duration.** Chronic, lifelong, non-remitting. <i class="fa-solid fa-circle-xmark"></i> No spontaneous remission occurs; the only improvement is treatment-induced.

**Critical periods.** <i class="fa-solid fa-clock"></i> Two windows matter. The fetal window is the only time at which a mechanism-directed intervention could prevent deformity, and the zebrafish rescue suggests it is real: para-aminoblebbistatin applied to embryos "normalized the notochord phenotype" ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)). The postnatal window for orthopaedic correction is early childhood for casting and later for osteotomy, because operating on an immature skeleton drives recurrence: "DFEO should be reserved for patients approaching skeletal maturity to avoid the need for reoperation" ([PMID: 42825524](https://pubmed.ncbi.nlm.nih.gov/42825524/)).

---

## 9. Inheritance and population

**Epidemiology.** <i class="fa-solid fa-database"></i> Orphadata rd-epidemiology for ORPHA:65720, 2026-06-23 release, returns two records:

| Field | Record 1 | Record 2 |
|---|---|---|
| Prevalence type | Cases/families | Point prevalence |
| Qualification | Family(ies) | Class |
| Value (ValMoy) | **2.0** | 0.0 |
| Class | - | **<1 / 1 000 000** |
| Geographic scope | Worldwide | Worldwide |
| Source | `3565478[PMID]_7039311[PMID]` | - |
| Validation | Validated | - |

The source field is independent confirmation of the provenance chain: Orphanet's entire case count is Hall's 1982 type IID cases plus the Pagnan and Gollop 1987 Brazilian family, and nothing else. The 1987 paper states its own position in the series: "To the best of our knowledge, this family is the second literature report of distal arthrogryposis type II D."

**Incidence.** <i class="fa-solid fa-circle-xmark"></i> Not calculable. For the parent phenotype, "Multiple congenital contractures or arthrogryposis is a birth defect that occurs in approximately one in 3000 births" ([PMID: 3978933](https://pubmed.ncbi.nlm.nih.gov/3978933/)). Clubfoot in a population-based registry of 387,067 consecutive births had a prevalence of 13.02 per 10,000, with 6 of 504 cases attributable to arthrogryposis multiplex congenita ([PMID: 32592281](https://pubmed.ncbi.nlm.nih.gov/32592281/)).

**Inheritance.** Autosomal dominant (HP:0000006), established by three-generation transmission in the 1987 family.

**Penetrance and expressivity.** <i class="fa-solid fa-circle-question"></i> Not quantifiable for DA4 at n=2. The distal arthrogryposes as a class show "variable expressivity and reduced penetrance" ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)), and that paper documents an adult carrying the family *TNNI2* mutation who had only facial contractures. A *TNNI2* deletion family was described with "marked variability of expression", where different individuals resembled DA1 or DA2B ([PMID: 16802141](https://pubmed.ncbi.nlm.nih.gov/16802141/)). In DA2A, severity varied significantly by genotype (P=0.0055), with p.T178I carriers the most severely affected and showing both facial contractures and congenital scoliosis ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). That last result is the closest genotype-phenotype anchor to DA4's defining feature.

**Anticipation.** <i class="fa-solid fa-circle-xmark"></i> Not reported and not expected; no repeat expansion mechanism is involved.

**Germline mosaicism.** Not reported for DA4. Somatic mosaicism occurs in the group: an atypical adult Freeman-Sheldon case with only facial contractures was attributed to somatic mosaicism ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)).

**Founder effects, consanguinity, carrier frequency.** <i class="fa-solid fa-circle-xmark"></i> Not applicable to DA4: a dominant condition with no identified allele has no carrier frequency, and consanguinity is irrelevant. Founder effects do occur in recessive DA subtypes. An *ECEL1* intronic variant c.1507-9G>A in two Sardinian patients was attributed to a founder effect ([PMID: 33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/)), and the *STAC3* c.851G>C variant causing congenital myopathy with arthrogryposis in a Southern African cohort has an estimated carrier rate of 1/56 and a predicted birth rate of 1/12,500 ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)).

**Demographics.** The two reported families were from North America (Hall's series) and Brazil. No ethnic predilection, geographic clustering, sex ratio or age distribution can be stated. <i class="fa-solid fa-triangle-exclamation"></i> Reporting any of these for DA4 would be fabrication from n=2.

{{figure:plot_5.png|caption=Three views of the DA4 evidence base. Left: IMPC significant phenotype calls per distal arthrogryposis gene, with no contracture, clubfoot, camptodactyly or scoliosis term returned for any null allele. Centre: DA4 rests on 2 families with 0 genes and 0 ClinVar variants, against molecularly defined subtypes. Right: adjusted odds of a higher Gillette FAQ level by arthrogryposis subtype, with distal arthrogryposis as reference (PMID 41475428).}}

---

## 10. Diagnostics

**Diagnosis is clinical.** DA4 is recognised by congenital distal contractures with severe scoliosis in the absence of vertebral segmentation anomalies, with normal intelligence and no visceral anomaly, transmitted as an autosomal dominant trait. There is no confirmatory test.

**Laboratory tests.** <i class="fa-solid fa-circle-xmark"></i> No diagnostic blood, urine or enzyme assay. Creatine kinase is used to triage congenital contractures toward a myopathic cause and is not DA4-specific. LOINC holds no DA4 panel.

**Biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None, diagnostic or prognostic. The FDA biomarker list contains no arthrogryposis entry.

**Imaging.** Spine radiography establishes the defining feature and separates DA4 from its mimics: the curve must be present and the vertebrae normally segmented. Prenatal ultrasound and fetal MRI detect scoliosis, joint abnormality and clubfoot ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). Muscle MRI with Mercuri grading is used for pattern recognition in congenital myopathies (observational study NCT05137756). RadLex terms: RID13056 (radiography), RID10312 (MRI).

**Functional tests.** <i class="fa-solid fa-heart-pulse"></i> Pulmonary function testing is indicated once the curve is significant, because restrictive lung disease is the main route to morbidity: "His pulmonary functions were indicative of a restrictive lung disease potentially caused by severe scoliosis" ([PMID: 32392656](https://pubmed.ncbi.nlm.nih.gov/32392656/)). Goniometry of knee arc of motion and flexion contracture is the primary orthopaedic outcome measure.

**Electrophysiology.** EMG and nerve conduction studies separate myopathic from neurogenic arthrogryposis, the main diagnostic fork in the parent group. In recessive *PIEZO2* disease, "Somatosensory evoked potentials supported bilateral involvement of dorsal column-medial lemniscal sensory pathways and nerve conduction studies revealed a mild axonal neuropathy" ([PMID: 27974811](https://pubmed.ncbi.nlm.nih.gov/27974811/)). No DA4-specific electrophysiological finding exists.

**Biopsy and pathology.** Muscle biopsy is not diagnostic for DA4 and is often normal in this group ([PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)). Myopathic changes with neonatal myosin expression were seen in recessive *PIEZO2* disease ([PMID: 27974811](https://pubmed.ncbi.nlm.nih.gov/27974811/)), and severe myofibrillar disarray in one *PIEZO2* case ([PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)).

**Genetic testing.** <i class="fa-solid fa-dna"></i> There is no DA4 test, so the recommended approach is to test for everything else. The semantic-similarity analysis in this investigation ranked DA4 against 10,610 annotated diseases and placed its nearest neighbours across sarcomeric, mechanosensory, neuromuscular-junction and extracellular-matrix mechanisms, which argues for a broad panel over single-gene testing.

| Modality | Utility for a DA4-labelled patient |
|---|---|
| Multigene contracture panel | First line. Must include at least *MYBPC1*, *TPM2*, *TNNI2*, *TNNT3*, *MYH3*, *MYH8*, *PIEZO2*, *CHRNG*, *ECEL1*, *FBN2*, *TTN*, *DYNC1H1*, *RYR1*, *ZC4H2* |
| Whole exome sequencing | High yield: 65.2% (58/89) of arthrogryposis families solved ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)); 55% (55/100) in a 2025 cohort ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/)) |
| Whole genome sequencing | For exome-negative cases; adds structural and deep intronic variants |
| Single gene testing | <i class="fa-solid fa-circle-xmark"></i> Not indicated. There is no gene to test |
| Chromosomal microarray | Indicated first in syndromic presentations: 6.1% of clubfoot cases had chromosomal abnormalities ([PMID: 32592281](https://pubmed.ncbi.nlm.nih.gov/32592281/)) |
| Karyotype and FISH | Indicated when mosaicism is suspected; mosaic trisomy 9 with arthrogryposis required FISH on muscle after a normal blood karyotype ([PMID: 16732770](https://pubmed.ncbi.nlm.nih.gov/16732770/)) |
| Homozygous CNV analysis of exome data | Adds diagnoses in consanguineous settings; identified biallelic *FILIP1* as a cause of syndromic arthrogryposis ([PMID: 41646768](https://pubmed.ncbi.nlm.nih.gov/41646768/)) |
| Mitochondrial DNA testing | <i class="fa-solid fa-circle-xmark"></i> Not indicated |
| Repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> Not indicated |

The gene distribution to expect: "The most frequently implicated genes were TTN (16%, 9/55), CHRNG (10.9%, 6/55), PIEZO2 (9.1%, 5/55), ZC4H2 (9.1%, 5/55), DYNC1H1 (7.2%, 4/55), MYH3 (5.4%, 3/55), and RYR1 (5.4%, 3/55)" ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/)).

**Omics diagnostics.** <i class="fa-solid fa-circle-xmark"></i> RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy have no established role. RNA sequencing of muscle would be the logical next tier for splice-variant resolution and has not been applied to this entity.

**Differential diagnosis.** <i class="fa-solid fa-magnifying-glass"></i> The breadth is the problem: "Arthrogryposis is a clinical finding that is present either as a feature of a neuromuscular condition or as part of a systemic disease in over 400 Mendelian conditions" ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)).

| Condition | Gene | Distinguishing feature from DA4 |
|---|---|---|
| DA2B / Sheldon-Hall | *TNNI2*, *TNNT3*, *TPM2*, *MYH3* | Triangular facies with prominent nasolabial folds; no defining scoliosis |
| DA2A / Freeman-Sheldon | *MYH3* | Microstomia, whistling face; p.T178I carriers do have congenital scoliosis ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)) |
| DA8, spondylocarpotarsal synostosis, CPSFS1 | *MYH3* | **Vertebral fusion and segmentation anomalies**, which DA4 lacks by definition ([PMID: 35169139](https://pubmed.ncbi.nlm.nih.gov/35169139/), [PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/)) |
| DA3 / Gordon, DA5 | *PIEZO2* | Cleft palate (DA3); ophthalmoplegia and ptosis (DA5) |
| DAIPT (recessive *PIEZO2*) | *PIEZO2* | Proprioceptive loss, sensory ataxia, neonatal respiratory distress ([PMID: 41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/), [PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)) |
| DA5D | *ECEL1* | Recessive; ptosis, astigmatism, short stature ([PMID: 33672664](https://pubmed.ncbi.nlm.nih.gov/33672664/), [PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)) |
| Escobar / multiple pterygium syndrome | *CHRNG* | Pterygia; lethal form with hydrops and cystic hygroma ([PMID: 32587836](https://pubmed.ncbi.nlm.nih.gov/32587836/)) |
| Bruck syndrome type 2 | *PLOD2* | Congenital fractures with contractures and osteopenia; overlaps DA4's osteopenia annotation ([PMID: 38983978](https://pubmed.ncbi.nlm.nih.gov/38983978/)) |
| *TRPV4* neuromuscular disease | *TRPV4* | Vocal fold weakness (55%), scoliosis (64%), arthrogryposis (33%) ([PMID: 38917025](https://pubmed.ncbi.nlm.nih.gov/38917025/)) |
| Schaaf-Yang syndrome | *MAGEL2* | Developmental delay in 100%, joint contractures in 83%, neonatal hypotonia in 96% ([PMID: 36220858](https://pubmed.ncbi.nlm.nih.gov/36220858/)) |
| *STAC3* disorder | *STAC3* | Palatal abnormality 93%, malignant hyperthermia history 22% ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)) |
| Amyoplasia | Sporadic | No family history; internally rotated shoulders, midface haemangioma |
| Congenital infection | OROV, JEV | CNS lesions, microcephaly ([PMID: 39423837](https://pubmed.ncbi.nlm.nih.gov/39423837/), [PMID: 41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/)) |

{{figure:plot_2.png|caption=Resnik best-match-average semantic similarity of DA4's HPO profile against 10,610 annotated diseases. The nearest neighbours are DA1B/MYBPC1 (2.611 bits, rank 1), DA3 Gordon/PIEZO2 (2.287, rank 3), Escobar/CHRNG (2.254, rank 4) and DA1A/TPM2 (2.218, rank 5), spanning sarcomeric, mechanosensory and neuromuscular-junction mechanisms.}}

{{figure:plot_3.png|caption=Contracture syndromes are enriched among DA4's nearest phenotypic neighbours: median similarity 1.63 bits for 103 contracture-named diseases against 0.93 for the other 10,507 (Mann-Whitney U=949,378, p=4.5e-40, rank-biserial r=0.754). Six of the top 30 neighbours are contracture syndromes against 0.29 expected.}}

**Screening.** <i class="fa-solid fa-circle-xmark"></i> DA4 is not in any newborn screening programme and no carrier screen exists. Cascade testing within a family is impossible without an identified variant. Prenatal ultrasound surveillance in a known affected family is the only available screening, and it detects the phenotype rather than the genotype.

---

## 11. Outcome and prognosis

**Survival.** <i class="fa-solid fa-circle-xmark"></i> No DA4 survival data. Life expectancy is not reported as reduced for the distal arthrogryposes in general, which have no visceral involvement. The route to premature mortality in DA4 specifically is respiratory, through severe scoliosis causing restrictive lung disease and pulmonary hypertension ([PMID: 32392656](https://pubmed.ncbi.nlm.nih.gov/32392656/)). In that reported case the abnormalities normalised on non-invasive ventilation, so the risk is manageable where it is recognised.

**Functional prognosis.** <i class="fa-solid fa-chart-column"></i> The transferable evidence comes from a multisite cross-sectional study of 256 individuals aged 5 to 21 with arthrogryposis multiplex congenita (amyoplasia n=122, distal arthrogryposis n=62, CNS/syndromic n=39), which used distal arthrogryposis as the reference group ([PMID: 41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/)): "Children with CNS/syndromic and amyoplasia subtypes demonstrated significantly lower WeeFIM scores (coefficients [Exp(B)]=0.74 and 0.85, respectively; both P<.05) and reduced odds of higher FAQ levels (adjusted odds ratio [AOR]=0.16 and 0.18, respectively; both P<.001) compared with those with distal arthrogryposis."

| Predictor | Effect on WeeFIM mobility | Effect on Gillette FAQ level |
|---|---|---|
| Distal arthrogryposis (reference) | 1.00 | 1.00 |
| Amyoplasia | Exp(B)=0.85, P<.05 | AOR=0.18, P<.001 |
| CNS/syndromic | Exp(B)=0.74, P<.05 | AOR=0.16, P<.001 |
| Each additional perinatal contracture | Exp(B)=0.97 (-3.1%), P<.001 | AOR=0.92 (-8.2%), P<.05 |
| Current knee involvement | **-27.7%** | - |

DA4 sits in the best-functioning stratum. Most affected people walk, intelligence is normal, and the limiting problems are the knee and the spine. The two numbers that transfer directly to DA4 are the knee penalty and the scoliosis trajectory, since DA4 is defined by severe scoliosis.

**Complications.** Progressive scoliosis with restrictive lung disease; hip dislocation; recurrence of knee flexion contracture; osteopenia with fracture ("Postoperative fractures occurred in 9.4% of patients, and infections in 5.3%", [PMID: 41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/)); growth arrest after posterior knee release, documented in 8 children a mean of 43 months postoperatively and described by the authors as a previously unreported complication ([PMID: 41866993](https://pubmed.ncbi.nlm.nih.gov/41866993/)); implant failure in growing spinal constructs, where "mechanical complications rate was 42.1%" across 19 early-onset scoliosis patients ([PMID: 22744523](https://pubmed.ncbi.nlm.nih.gov/22744523/)).

**Recovery potential.** Contractures do not resolve spontaneously. Surgery converts non-ambulators into ambulators reliably (section 12). Adult mental health outcomes sit close to population norms ([PMID: 37102433](https://pubmed.ncbi.nlm.nih.gov/37102433/)).

**Prognostic factors.** Number of perinatal contractures, knee involvement, scoliosis magnitude and age at curve onset, and preoperative range of motion, which correlated moderately with final range of motion (r_s=0.51, [PMID: 39466235](https://pubmed.ncbi.nlm.nih.gov/39466235/)). <i class="fa-solid fa-circle-xmark"></i> No prognostic biomarker exists.

---

## 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> **There is no pharmacotherapy for DA4 or for any distal arthrogryposis subtype.** Treatment is orthopaedic, orthotic and rehabilitative.

**Pharmacotherapy.** No approved drug, and no DrugBank entry targets a distal arthrogryposis mechanism. Pharmacogenomics is not applicable, with one safety caveat from the differential diagnosis: *STAC3* disorder and *RYR1*-related congenital contractures carry malignant hyperthermia susceptibility, with 22% of the *STAC3* cohort having a suggestive history ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)), so anaesthetic planning for any arthrogryposis patient of unresolved genotype should account for it.

**Advanced therapeutics.** <i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy, RNA therapy, targeted therapy or immunotherapy exists or is in development. A gain-of-function dominant allele is in principle an allele-specific silencing target, and this has not been attempted.

**The one mechanism-directed candidate.** <i class="fa-solid fa-lightbulb"></i> Myosin ATPase inhibition. "Treatment of smyhc1R673H/R673H embryos with the myosin ATPase inhibitor, para-aminoblebbistatin, which decreases actin-myosin affinity, normalized the notochord phenotype", and the authors conclude that their model "provides insight into pathogenic mechanisms and suggests a beneficial therapeutic role for myosin inhibitors in treating disabling contractures" ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)). This is zebrafish embryo data; no human trial of any myosin inhibitor in arthrogryposis has been registered. <i class="fa-solid fa-triangle-exclamation"></i> A countervailing in vitro result warns that calcium desensitisation will not work for every allele: "The use of reagents that decrease the Ca2+ sensitivity of the troponin complex may not be appropriate to restore muscle function in patients with this mutation" ([PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/)).

**Surgical interventions, with measured outcomes.**

| Procedure | Series | Outcome |
|---|---|---|
| Posterior knee release with proximal femoral shortening and nerve decompression | 29 patients, 51 knees | "The mean ROM increased from 49 to 80 degrees between pre-op and latest follow-up (P<0.0001)" and "The percentage of ambulatory patients improved from 39% to 93%." 5 limbs fractured, 5 required reoperation ([PMID: 39466235](https://pubmed.ncbi.nlm.nih.gov/39466235/)) |
| Revision posterior release with femoral shortening after failed distal femoral extension osteotomy | 6 patients, 10 knees | Radiographic flexion contracture 75.8 to 40.0 degrees (P<0.001); arc of motion 29.7 to 59.1 degrees (P<0.001); ambulation 2/6 to 6/6 patients; complications in 6 of 10 knees ([PMID: 42825524](https://pubmed.ncbi.nlm.nih.gov/42825524/)) |
| Open reduction of dislocated hip | 52 patients, 75 hips, mean follow-up 68 months | Flexion contracture improved by 22 degrees; flexion-extension arc changed by 1 degree (P=0.733), so the procedure does not cause stiffness; 31 patients independently ambulatory at follow-up ([PMID: 40304381](https://pubmed.ncbi.nlm.nih.gov/40304381/)) |
| Posterior release with bilateral V-Y advancement flaps for arthrogrypotic clubfoot | 1 patient | Independent ambulation at 4 months; pain-free functional ambulation at 1 year with persistent toe-walking ([PMID: 42462055](https://pubmed.ncbi.nlm.nih.gov/42462055/)) |
| Growing spinal implants for early-onset scoliosis | 19 patients | 42.1% mechanical complication rate; the authors recommend hooks as proximal anchors, avoiding single-rod constructs and bracing until final surgery ([PMID: 22744523](https://pubmed.ncbi.nlm.nih.gov/22744523/)) |

**Spine management, which is the DA4-defining problem.** "Bracing and serial spine casting appear to be beneficial for a few years; non-fusion spinal instrumentation may be needed to modulate more severe curves during growth and spontaneous spine fusions may occur in those cases" ([PMID: 34440395](https://pubmed.ncbi.nlm.nih.gov/34440395/)).

**Supportive and rehabilitative care.** Serial casting and stretching from infancy, static and dynamic orthoses, physiotherapy and occupational therapy, power mobility, adapted exercise, and non-invasive ventilation when restrictive lung disease develops. Mental health support is indicated, since anxiety and fatigue were independent correlates of depression in adults with arthrogryposis ([PMID: 37102433](https://pubmed.ncbi.nlm.nih.gov/37102433/)).

**Experimental treatments and the registered trial portfolio.** <i class="fa-solid fa-circle-xmark"></i> The ClinicalTrials.gov v2 API returned 20 studies for "arthrogryposis" and 4 for "distal arthrogryposis". **No study names DA4, OMIM 609128 or ORPHA 65720, and there is no interventional drug trial for the whole condition.**

| NCT ID | Type | Intervention or focus |
|---|---|---|
| NCT04798378 | Interventional | NuroSleeve powered brace and stimulation system |
| NCT01959581 | Interventional | Movement-enhancing device |
| NCT06192134 | Interventional (not yet recruiting) | Continuous passive motion device |
| NCT01028833 | Interventional | Power mobility |
| NCT04789746 | Interventional | Adapted running programme |
| NCT06130592 | Interventional | Antenatal ultrasound muscle imaging |
| NCT05673265 | Observational (status unknown) | Pediatric and adult arthrogryposis registry |
| NCT07360574 | Observational | *PIEZO2*-related arthrogryposis physiopathology |
| NCT05137756 | Observational | Mercuri MRI analysis |
| NCT02218593 | Observational | WREX orthosis |
| NCT01307475, NCT01144741, NCT01306994 | Terminated or withdrawn | Freeman-Sheldon syndrome studies |

**Treatment strategy.** Diagnose clinically, sequence broadly to find the real gene, cast and brace early, correct knee and hip contractures with timing chosen to avoid recurrence and physeal injury, monitor the spine from infancy with radiographs, brace and cast while growth remains, instrument without fusion when the curve becomes severe, and monitor pulmonary function once the curve is established. There is no genotype-guided therapy to personalise.

**NCIT intervention terms:** C15329 Surgical Procedure; C15313 Orthopedic Procedure; C51693 Osteotomy; C15321 Spinal Fusion; C15401 Physical Therapy; C15685 Occupational Therapy; C15337 Rehabilitation Therapy; C157076 Serial Casting; C50159 Orthotic Device; C94774 Non-Invasive Ventilation; C49236 Genetic Counseling; C15189 Genetic Testing; C38016 Supportive Care.

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-xmark"></i> Not possible. A de novo or inherited dominant mutation cannot be prevented by risk factor modification, and no modifiable exposure is involved. There is no vaccine and no prophylactic drug.

**Secondary prevention.** Early detection within a known family, by prenatal ultrasound and neonatal examination, allows casting and stretching to start in the window where they work best. Fetal akinesia on ultrasound should trigger genetic investigation: in 12 fetal akinesia cases investigated by clinical trio exome sequencing, "A definite molecular diagnosis was achieved in six (50 %) of the 12 cases" ([PMID: 33743358](https://pubmed.ncbi.nlm.nih.gov/33743358/)).

**Tertiary prevention.** This is where the actionable content for DA4 sits: spine surveillance from infancy so that an unmonitored curve does not reach the surgical and pulmonary threshold; fracture prophylaxis given the osteopenia annotation and the 9.4% postoperative fracture rate ([PMID: 41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/)); surgical timing chosen to avoid recurrence ([PMID: 42825524](https://pubmed.ncbi.nlm.nih.gov/42825524/)) and growth arrest ([PMID: 41866993](https://pubmed.ncbi.nlm.nih.gov/41866993/)); pulmonary monitoring with non-invasive ventilation when restriction develops ([PMID: 32392656](https://pubmed.ncbi.nlm.nih.gov/32392656/)).

**Genetic screening and counselling.** <i class="fa-solid fa-triangle-exclamation"></i> The recurrence risk for an affected parent is 50% by autosomal dominant inheritance, but **preimplantation genetic testing and targeted prenatal diagnosis are not available for DA4 because there is no variant to test**. This is the clearest practical cost of the missing gene. Where a gene is known the pathway works: molecular prenatal diagnosis of DA2B was performed on three high-risk fetuses using linkage analysis and direct *TNNI2* deletion detection on chorionic villus and amniotic samples ([PMID: 17380469](https://pubmed.ncbi.nlm.nih.gov/17380469/)). Counselling for a DA4 family therefore rests on ultrasound surveillance and on a strong recommendation to re-sequence, since finding the gene converts an unmonitorable 50% risk into a testable one.

**Public health and environmental interventions.** <i class="fa-solid fa-circle-xmark"></i> Not applicable.

---

## 14. Other species and natural disease

| Item | Value |
|---|---|
| Species in which the disease is defined | *Homo sapiens*, NCBI:txid9606 |
| Model species used for the gene group | *Mus musculus* NCBI:txid10090, *Danio rerio* NCBI:txid7955, *Gallus gallus* NCBI:txid9031 |
| Breed (VBO) | <i class="fa-solid fa-circle-xmark"></i> Not applicable. No breed-associated form |
| OMIA entry | <i class="fa-solid fa-circle-xmark"></i> No OMIA entry corresponds to DA4 |
| Zoonotic potential | <i class="fa-solid fa-circle-xmark"></i> None. DA4 is a germline Mendelian disorder |

**Orthologues.** The human candidate genes have one-to-one orthologues in mouse (*Tpm2*, *Tnni2*, *Tnnt3*, *Myh3*, *Myh8*, *Mybpc1*, *Piezo2*, *Chrng*, *Ecel1*, *Fbn2*) and zebrafish (*smyhc1* as the *MYH3* counterpart, *mybpc1*, *mylpfa*). The thin-filament regulatory switch is conserved across vertebrates, which is why a zebrafish knock-in reproduces a human spinal phenotype.

**Naturally occurring arthrogryposis in animals.** Congenital contractures occur naturally in livestock, usually from in utero infection or toxin exposure rather than from a sarcomeric mutation. The 2022 Australian Japanese encephalitis outbreak in pigs produced cases where "Arthrogryposis, scoliosis, and kyphosis were observed in a small subset of the cases, which had myelodysplasia" ([PMID: 41738435](https://pubmed.ncbi.nlm.nih.gov/41738435/)). That is a neurogenic arthrogryposis from a spinal cord lesion and is pathologically distinct from DA4.

**Comparative pathology.** The informative comparison is between species in how they respond to loss of fetal movement: immobilised chick embryos show abnormality at all bones and synovial joints, while muscleless-limb mice show it at only a subset, attributed to extrinsic mechanical stimulation from maternal and littermate movement ([PMID: 20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/)). Mammalian fetuses are partially buffered against intrinsic akinesia, which predicts that a mouse model of a human DA allele will under-represent the human phenotype.

**Palaeopathology.** The oldest published candidate case of arthrogryposis multiplex congenita is a 20-25 year old male from a thirteenth to fourteenth century Mudejar cemetery in Guadalajara, Spain, with posterior fusion of T11 to L5 zygapophyseal joints, iliac asymmetry and coxa magna, diagnosed by differential reasoning on skeletal remains ([PMID: 37294431](https://pubmed.ncbi.nlm.nih.gov/37294431/)).

---

## 15. Model organisms

<i class="fa-solid fa-circle-xmark"></i> **No model of DA4 exists and none can be built until a gene is assigned.** What exists are models of the gene group, and their pattern is itself evidence about the mechanism.

**Mouse null alleles do not model the disease.** IMPC genotype-phenotype data, significant calls only, for ten distal arthrogryposis genes:

| Gene | Significant calls | Phenotypes returned |
|---|---|---|
| *Fbn2* | 152 | Abnormal autopod, clavicle, femur, fibula and cranium morphology |
| *Tnni2* | 9 | Decreased circulating glucose, decreased total body fat, preweaning lethality with complete penetrance |
| *Myh8* | 9 | Abnormal embryo size, decreased haematocrit, oedema, preweaning lethality |
| *Piezo2* | 6 | Abnormal embryo size, increased vertical activity, preweaning lethality |
| *Mybpc1* | 3 | Preweaning lethality |
| *Tpm2*, *Tnnt3*, *Myh3*, *Chrng*, *Ecel1* | 0 | No significant call |

<i class="fa-solid fa-circle-check"></i> **No knockout returned a joint contracture, clubfoot, camptodactyly or scoliosis term.** Deleting the gene kills the embryo or perturbs metabolism. This is the model-organism counterpart of the gnomAD constraint result: the allele matters, the gene dose does not.

**Zebrafish missense knock-in models reproduce the disease, including the DA4-defining feature.**

| Model | Construction | Phenotype | Relevance to DA4 |
|---|---|---|---|
| *smyhc1* R673H (orthologous to human *MYH3* R672H) | Knock-in | "Heterozygous smyhc1R673H/+ embryos developed notochord kinks that progressed to scoliosis with vertebral fusions; motor deficits accompanied the disorganized and shortened slow-twitch skeletal muscle myofibers." Dosage-dependent, with homozygotes and transheterozygotes worse and early lethal. Rescued by para-aminoblebbistatin ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)) | <i class="fa-solid fa-circle-check"></i> The only model reproducing contractures plus scoliosis, the combination that defines DA4. The closest available proxy |
| *mybpc1* morphant with human W236R or Y856H mRNA | Morpholino plus mRNA injection | "Dominant-negative effects of these mutations were suggested by the resultant mild bent body curvature, decreased motor activity, as well as impaired overall survival compared with overexpression of wild-type RNA" ([PMID: 23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/)) | Confirms dominant action of human DA alleles in vivo |
| *mylpfa* knockout | Knockout | "The mylpfa mutant had reduced trunk contractile force and complete pectoral fin paralysis, demonstrating that mylpf impairment most severely affects limb movement" ([PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)) | The loss-of-function branch: weakness and segmental amyoplasia |

**Induced models.** Pharmacological immobilisation of chick embryos and genetically muscleless-limb mice are the standard preparations for the mechanobiology step, producing "shorter rudiments with less bone formation, changes in rudiment and joint shape, and abnormal joint cavitation" ([PMID: 20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/)).

**Model limitations.** <i class="fa-solid fa-triangle-exclamation"></i> Zebrafish lack limbs in the tetrapod sense, so digital contractures cannot be modelled directly and fin paralysis is the substitute. Mouse nulls are lethal before the relevant developmental window in several genes. Mammalian fetuses are buffered by external mechanical stimulation, so a mouse knock-in may understate the human phenotype. No model carries a DA4 allele, because no DA4 allele is known.

**Resources.** MGI, IMPC, ZFIN, Alliance of Genome Resources, IMSR, EMMA, MMRRC. No DA4-specific line exists in any of them. <i class="fa-solid fa-triangle-exclamation"></i> The Alliance `/api/gene/{HGNC}/models` endpoint returned models for only 1 of 9 queried distal arthrogryposis genes, so MGI and IMPC are the reliable sources here.

---

## Mechanistic model: how the pieces fit

The investigation produced one coherent model and one honest boundary around it.

Inside the boundary: dominant distal arthrogryposis is a disease of too much contraction in fetal fast-twitch muscle. Three lines of evidence converge. Biochemistry shows mutant thin filaments running faster at every calcium concentration and holding tropomyosin open. Population genetics shows the responsible genes tolerating heterozygous truncation while rejecting missense change, which is what a toxic-allele mechanism looks like and what haploinsufficiency does not. Model organisms show the same split: delete the gene and the embryo dies without contractures, install the human missense allele and the fish develops the human skeletal phenotype, which then reverses under a myosin inhibitor. The developmental biology supplies the bridge from molecule to joint, because reduced fetal movement from any cause produces abnormal joint cavitation and reduced bone formation.

Outside the boundary: DA4 itself. The model is transferred to DA4 by membership in a group, and membership is established by phenotype similarity rather than by genotype. The similarity analysis places DA4 firmly inside the contracture-syndrome neighbourhood (p=4.5e-40, r=0.754) and equally firmly fails to pick a gene, because the nearest neighbours span four distinct mechanisms. The entity is a phenotype description awaiting a molecular identity.

| What is known about DA4 | Source | Confidence |
|---|---|---|
| Autosomal dominant, three-generation transmission | PMID 3565478 | High, directly observed |
| Distal contractures plus severe scoliosis, vertebrae normally segmented | PMID 3565478, PMID 7039311 | High, definitional |
| No causal gene | HPO, ClinVar, GTR, OMIM | High, verified three ways |
| Two families worldwide | Orphanet ORPHA:65720, source field | High, independently corroborated |
| Phenotype frequencies | - | None. No frequency on any HPO term |
| Mechanism | Transferred from the dominant DA group | Moderate. Steps 1-2 inferred |
| Intellectual disability, nystagmus | PMID 3565478, single family | Low. Contradicts the entity definition |
| Prognosis | Transferred from the DA stratum of AMC cohorts | Moderate |
| Treatment | Transferred from AMC orthopaedic series | Moderate |

---

## Evidence base

| PMID | What it contributes | Evidence type |
|---|---|---|
| [7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/) | Hall 1982 created type IIA-IIE, the ancestor of DA4: "Twenty-two propositi with similar distal contractures had additional findings and were classified into five subcategories of distal arthrogryposis (type IIA-E)." Also "There are no associated visceral anomalies; intelligence is normal", which contradicts the HP:0010864 annotation | Human clinical |
| [3565478](https://pubmed.ncbi.nlm.nih.gov/3565478/) | The second and last DA4 family, source of 21 of 25 HPO terms: "This autosomal dominant trait ... is characterized by scoliosis without associated vertebral anomalies and distal contractures" and "this family is the second literature report of distal arthrogryposis type II D" | Human clinical |
| [8923935](https://pubmed.ncbi.nlm.nih.gov/8923935/) | Bamshad 1996 renumbered IID to DA4 and conceded the limits of the scheme: "The breadth of disorders labeled as DAs has diminished the usefulness of the DA classification" | Human clinical |
| [17194691](https://pubmed.ncbi.nlm.nih.gov/17194691/) | Core mechanism: enhanced ATPase at all calcium concentrations for four DA mutants, with the proposal of "increased contractility of developing fast-twitch skeletal muscles" | In vitro |
| [29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/) | Structural step: mutant tropomyosin "is located near the open position, which allows strong binding of the myosin heads to actin even at low Ca2+"; warns against calcium desensitisers | In vitro |
| [23378224](https://pubmed.ncbi.nlm.nih.gov/23378224/) | Replicates increased calcium sensitivity in patient myofibres for TPM2 K7del | In vitro and human tissue |
| [29196649](https://pubmed.ncbi.nlm.nih.gov/29196649/) | TPM2 Glu139 deletion increases tropomyosin flexibility and raises the number of strongly bound heads at relaxation | In vitro |
| [20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/) | The mechanobiology step: immobilisation causes "abnormal joint cavitation" and reduced bone formation in chick and mouse | Model organism |
| [33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/) | The closest model to DA4 and the only named therapeutic class: smyhc1 R673H scoliosis with vertebral fusions, normalised by para-aminoblebbistatin | Model organism |
| [23873045](https://pubmed.ncbi.nlm.nih.gov/23873045/) | Dominant-negative action of human MYBPC1 alleles in zebrafish | Model organism |
| [32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/) | The loss-of-function branch: mylpfa mutants show reduced force and fin paralysis | Model organism |
| [23401156](https://pubmed.ncbi.nlm.nih.gov/23401156/) | 37% (56/153) of DA1/DA2B kindreds solved across TNNI2, TNNT3, TPM2 and MYH3; DA4 was not in the discovery cohorts | Human clinical |
| [40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/) | 55% (55/100) diagnostic yield in AMC, 58% (47/81) in neuromuscular AMC; gene distribution led by TTN, CHRNG, PIEZO2, ZC4H2 | Human clinical |
| [31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/) | 65.2% (58/89) yield; 19.0% multilocus; arthrogryposis features in "over 400 Mendelian conditions" | Human clinical |
| [41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/) | The prognosis anchor: distal arthrogryposis is the reference, best-functioning stratum among 256 children | Human clinical |
| [39466235](https://pubmed.ncbi.nlm.nih.gov/39466235/) | Knee surgery raises ambulation from 39% to 93% and ROM from 49 to 80 degrees | Human clinical |
| [42825524](https://pubmed.ncbi.nlm.nih.gov/42825524/) | Revision after failed DFEO: all 6 patients ambulatory, complications in 6 of 10 knees | Human clinical |
| [41866993](https://pubmed.ncbi.nlm.nih.gov/41866993/) | Growth arrest after posterior knee release, a previously unreported complication in this population | Human clinical |
| [40304381](https://pubmed.ncbi.nlm.nih.gov/40304381/) | Open hip reduction does not cause stiffness (arc change 1 degree, P=0.733) | Human clinical |
| [41191822](https://pubmed.ncbi.nlm.nih.gov/41191822/) | 9.4% postoperative fracture rate, quantifying the osteopenia branch | Human clinical |
| [34440395](https://pubmed.ncbi.nlm.nih.gov/34440395/) | Spine management pathway; MYH3 carriers reach 50 degree curves before age 4 | Human clinical |
| [32392656](https://pubmed.ncbi.nlm.nih.gov/32392656/) | Severe scoliosis causes restrictive lung disease in a distal arthrogryposis syndrome | Human clinical |
| [25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/) | Genotype-severity relationship in DA2A (P=0.0055); p.T178I gives congenital scoliosis | Human clinical |
| [35169139](https://pubmed.ncbi.nlm.nih.gov/35169139/) | MYH3 with "vertebral segmentation anomalies accompanied with variable joint contractures", the differential-diagnosis anchor against DA4 | Human clinical |
| [29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/) | Sheldon-Hall with carpal and vertebral fusions, extending MYH3 into bone development | Human clinical |
| [3978933](https://pubmed.ncbi.nlm.nih.gov/3978933/) | Arthrogryposis occurs in approximately one in 3000 births | Human clinical |
| [43035101](https://pubmed.ncbi.nlm.nih.gov/43035101/) | 50% (24/48) prenatal NGS yield; 25 single gene disorders identified, none of them DA4 | Human clinical |
| [17380469](https://pubmed.ncbi.nlm.nih.gov/17380469/) | Molecular prenatal diagnosis is achievable once a gene is known (DA2B, TNNI2) | Human clinical |
| [37102433](https://pubmed.ncbi.nlm.nih.gov/37102433/) | Adult mental health in AMC: 19% with signs of depression, similar to the general population | Human clinical |
| [3101283](https://pubmed.ncbi.nlm.nih.gov/3101283/) | The fetal akinesia sequence "is an aetiologically non-specific symptom complex" | Human clinical and pathology |

**How the literature challenges the findings.** Three results cut against a simple story. The within-dominant constraint test was not significant (p=0.19) because *DYNC1H1* and *FBN2* are LoF-constrained, so "dominant DA gene" is not a single mechanistic class. The warning in [PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/) that calcium desensitisers may not restore function conflicts with the simplest therapeutic reading of the calcium-sensitivity mechanism. And the *MYH3* vertebral-fusion phenotypes ([PMID: 35169139](https://pubmed.ncbi.nlm.nih.gov/35169139/), [PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/)) show the same gene producing primary vertebral malformation, which is the one thing DA4 is defined not to have, so *MYH3* cannot be assumed to be the DA4 gene despite being the best mechanistic fit for the scoliosis.

---

## Hypotheses: supported and refuted

<i class="fa-solid fa-circle-check"></i> **DA4 has no assigned causal gene.** Supported by three independent queries: empty HPO gene array, zero ClinVar variants under both the disease name and UMLS C1836756, no GTR test. Verified, not assumed.

<i class="fa-solid fa-circle-check"></i> **The entire DA4 evidence base is two families.** Supported by HPO provenance tracing (21 of 25 terms to PMID:3565478, 4 to the OMIM synopsis) and independently by Orphanet's prevalence Source field, `3565478[PMID]_7039311[PMID]`, with a worldwide family count of 2.0.

<i class="fa-solid fa-circle-check"></i> **DA4's phenotype profile sits in the contracture-syndrome neighbourhood.** Supported: 103 contracture-named diseases scored a median 1.63 bits against 0.93 for the other 10,507 (U=949,378, p=4.5e-40, rank-biserial r=0.754), with 6 of the top 30 neighbours being contracture syndromes against 0.29 expected, a 20-fold enrichment. DA4's median rank is 648 of 10,610.

<i class="fa-solid fa-circle-xmark"></i> **Semantic similarity can nominate a single candidate gene for DA4.** Refuted. The top neighbours span *MYBPC1*, *PIEZO2*, *CHRNG*, *TPM2*, *MET*, *FBN2*, *MYH3*, *TNNI2* and *ECEL1*, covering sarcomeric, mechanosensory, neuromuscular-junction and extracellular-matrix mechanisms. Absolute scores are modest (top 2.61 bits, z=3.8 above an all-disease mean of 0.93) and unrelated syndromes interleave in the top 10, because DA4's 24 annotations are thin and low in information content (scoliosis IC=2.04 bits; only distal arthrogryposis itself reaches 5.85).

<i class="fa-solid fa-circle-check"></i> **Dominant distal arthrogryposis is gain of contractile function, not haploinsufficiency.** Supported by in vitro ATPase and calcium-sensitivity assays, by gnomAD constraint (dominant missense percentile median 91.7 against 36.6 recessive, U=16, p=0.022), and by the IMPC-versus-knock-in contrast.

<i class="fa-solid fa-circle-xmark"></i> **The dominant DA genes form a uniform constraint class with missense constraint exceeding LoF constraint.** Refuted within the group: paired Wilcoxon W=8.0, p=0.19, n=8, driven by *DYNC1H1* (LOEUF 0.12) and *FBN2* (LOEUF 0.31).

<i class="fa-solid fa-circle-xmark"></i> **Mouse knockouts model distal arthrogryposis.** Refuted. Across 10 genes and 179 significant IMPC calls, not one contracture, clubfoot, camptodactyly or scoliosis term was returned.

<i class="fa-solid fa-circle-check"></i> **DA4 lies in the best-functioning arthrogryposis stratum.** Supported by the 256-child cohort in which distal arthrogryposis was the reference, with AOR 0.16 and 0.18 for the other two subtypes (both P<.001).

<i class="fa-solid fa-circle-check"></i> **No interventional drug trial exists for any distal arthrogryposis subtype.** Supported by the ClinicalTrials.gov v2 API: 20 arthrogryposis studies and 4 distal arthrogryposis studies, all devices, rehabilitation or registries.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **n=2.** Everything DA4-specific descends from two pedigrees described 44 and 39 years ago. No frequency, sex ratio, penetrance estimate, survival figure or quality-of-life score is calculable for DA4 itself. Any such number published elsewhere is an editorial judgement.

<i class="fa-solid fa-triangle-exclamation"></i> **The mechanism is transferred, not demonstrated.** Steps 1 and 2 of the causal chain are inferred from group membership. If DA4 turns out to be caused by a non-sarcomeric gene, those steps are wrong even though steps 6 to 11 would still hold, because the fetal akinesia sequence is aetiologically non-specific ([PMID: 3101283](https://pubmed.ncbi.nlm.nih.gov/3101283/)).

<i class="fa-solid fa-triangle-exclamation"></i> **Two HPO annotations contradict the entity definition.** HP:0010864 and HP:0000639 are single-family observations and should be flagged rather than propagated. They may reflect a second locus, given the 19.0% multilocus rate in arthrogryposis families ([PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)).

<i class="fa-solid fa-triangle-exclamation"></i> **Small statistical samples.** The constraint comparison rests on 8 dominant and 2 recessive genes. It is descriptive, and the per-gene values carry more weight than the group test.

<i class="fa-solid fa-triangle-exclamation"></i> **No omics of any kind.** There is no transcriptomic, proteomic, metabolomic, epigenomic or single-cell dataset for DA4 or for the distal arthrogryposis group. Sections asking for molecular profiling are answered "not available", not "not relevant".

<i class="fa-solid fa-triangle-exclamation"></i> **The full text of the two primary DA4 papers was not available.** The phenotype table is reconstructed from HPO provenance and abstract quotes. The original photographs, radiographs and pedigree structures were not re-examined.

<i class="fa-solid fa-triangle-exclamation"></i> **Database currency.** Constraint, phenotype and trial data were pulled from gnomAD v4.1, the 2026-09-02 HPO release, the 2026-06-23 Orphanet release and the ClinicalTrials.gov v2 API. A gene assignment made after those releases would not appear here.

<i class="fa-solid fa-circle-question"></i> **The open question.** Is DA4 a distinct genetic entity, or is it a severe-scoliosis presentation of *MYH3*, *TPM2* or *MYBPC1* disease that was carved out before sequencing existed? The *MYH3* p.T178I result, where the most severely affected carriers had "both facial contractures and congenital scoliosis" ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)), makes the second possibility concrete and testable.

---

## Proposed follow-up

<i class="fa-solid fa-dna"></i> **Re-sequence the original families.** Locate descendants of the Pagnan and Gollop 1987 Brazilian three-generation kindred and run trio or multiplex genome sequencing. Three generations of a dominant trait gives usable segregation power even at small n. This is the single action that would resolve the entity, and the family was large and recent enough that living affected members are plausible.

<i class="fa-solid fa-magnifying-glass"></i> **Phenotype-driven re-query of existing cohorts.** Search solved and unsolved arthrogryposis exome cohorts ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/), [PMID: 31230720](https://pubmed.ncbi.nlm.nih.gov/31230720/)) and Genomics England for the specific combination of distal contractures plus severe scoliosis with normally segmented vertebrae. If that phenotype maps consistently to one gene, DA4 should be merged into it; if it maps to several, DA4 should be retired as a nosological class.

<i class="fa-solid fa-flask"></i> **Build a mammalian knock-in of a scoliosis-associated DA allele.** *MYH3* p.T178I is the best candidate because it has a demonstrated congenital scoliosis association. A mouse knock-in would test whether the axial branch of the causal chain operates in a mammal, where extrinsic mechanical stimulation buffers the phenotype ([PMID: 20860060](https://pubmed.ncbi.nlm.nih.gov/20860060/)).

<i class="fa-solid fa-pills"></i> **Take myosin inhibition past the fish.** Para-aminoblebbistatin normalised the smyhc1 R673H notochord phenotype in zebrafish embryos ([PMID: 33016623](https://pubmed.ncbi.nlm.nih.gov/33016623/)). The next steps are a mammalian knock-in efficacy study and a pharmacokinetic assessment of whether any myosin inhibitor reaches fetal muscle at a tolerable maternal dose. The therapeutic window is prenatal, which is the hard part.

<i class="fa-solid fa-vial"></i> **Test allele specificity of calcium desensitisation.** [PMID: 29097206](https://pubmed.ncbi.nlm.nih.gov/29097206/) predicts that calcium desensitisers will fail for alleles that hold tropomyosin open independently of calcium. A panel of DA alleles assayed against both a calcium desensitiser and a myosin inhibitor would show which mechanism-directed class fits which allele.

<i class="fa-solid fa-book-open"></i> **Curate the two contradictory HPO annotations.** Submit HP:0010864 and HP:0000639 for review with a single-family provenance note, so they are not inherited by downstream phenotype-matching tools as disease-defining features of DA4.

<i class="fa-solid fa-chart-line"></i> **Register DA4-labelled patients prospectively.** The arthrogryposis registry NCT05673265 has unknown status. A functioning registry recording subtype, genotype, Cobb angle trajectory and pulmonary function would convert the retrospective, anecdotal prognosis in section 11 into measured natural history.

---

## What a knowledge base entry should record

| Field | Value |
|---|---|
| Causal gene | **Not recorded.** Verified by empty HPO gene array, 0 ClinVar variants, no GTR test, no OMIM molecular basis |
| Inheritance | Autosomal dominant (HP:0000006) |
| Defining phenotype | Distal contractures (HP:0005684) plus scoliosis (HP:0002650) without vertebral segmentation anomaly |
| Phenotype frequencies | **None available.** No frequency value on any of the 25 HPO terms |
| Low-confidence annotations to flag | HP:0010864 severe intellectual disability, HP:0000639 nystagmus |
| Prevalence | Point prevalence class <1/1,000,000; worldwide count 2.0 families (Orphanet ORPHA:65720) |
| Evidence provenance | PMID 7039311 (1982), PMID 3565478 (1987) |
| Mechanism | Gain of contractile function in fetal fast-twitch muscle, transferred from the dominant DA group; steps 1 and 2 inferred |
| Model organism | None for DA4. Closest proxy: smyhc1 R673H zebrafish (PMID 33016623) |
| Pharmacotherapy | None. No interventional drug trial for any DA subtype |
| Recommended test | Broad contracture gene panel or exome, not single-gene testing |


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_4-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 55 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 35 |
| Quoted claims found in source | 35 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 55 |
| On topic | 21 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:37102433` (8 mentions) - Mental health in adults living with arthrogryposis multiplex congenita.
  - shared terms: arthrogryposis
- `PMID:41191822` (8 mentions) - Fracture Risk Following Hardware Removal in Children With Arthrogryposis.
  - shared terms: arthrogryposis
- `PMID:42462055` (3 mentions) - Bilateral V-Y Advancement Flaps After Posterior Release for Arthrogrypotic Clubfoot: A Case Report.
  - shared terms: arthrogryposis

Weighed against this report's own most characteristic terms: `da4`, `arthrogryposis`, `class`, `distal`, `scoliosis`, `contracture`, `gene`, `dominant`, `fa-solid`, `disease`, `phenotype`, `mechanism`, `congenital`, `fa-circle-xmark`, `myh3`, `muscle`, `fetal`, `severe`, `annotation`, `hpo`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 44 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012195` (2 mentions) - the report calls it "MONDO"; MONDO calls it **arthrogryposis-severe scoliosis syndrome**
- `CL:0002372` (2 mentions) - the report calls it "Skeletal muscle myotube"; CL calls it **myotube**
- `UBERON:0011823` (1 mention) - the report calls it "Joint capsule"; UBERON calls it **dense connective tissue**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000006` (4 mentions) - the report calls it "Autosomal dominant inheritance", "Autosomal dominant"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names
- `UBERON:0002412` (1 mention) - the report calls it "Vertebral column"; UBERON calls it **vertebra**, and lists "vertebra bone" among its other names
- `UBERON:0001464` (1 mention) - the report calls it "Hip joint"; UBERON calls it **hip**, and lists "hip region" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Autosomal dominant"
- `HP:0010864` - called "Severe intellectual disability", "severe intellectual disability"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.