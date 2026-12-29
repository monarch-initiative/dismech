---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-28T22:44:35.246791'
end_time: '2026-12-28T22:44:36.456074'
duration_seconds: 1.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Coxopodopatellar Syndrome
  mondo_id: MONDO:0007841
  category: Mendelian
  causal_genes: TBX4
  omim_id: OMIM:147891
  synonyms: Scott-Taor syndrome; ischiocoxopodopatellar syndrome with or without pulmonary
    arterial hypertension; ischiopatellar dysplasia; small patella syndrome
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
provider_job_id: 3aa6cfdb-d51f-4043-ac6c-970d73e249d8
provider_job_url: https://www.openscientist.io/job/3aa6cfdb-d51f-4043-ac6c-970d73e249d8
run_metadata:
  job_id: 3aa6cfdb-d51f-4043-ac6c-970d73e249d8
citation_count: 62
reference_validation:
  total_references: 62
  verified: 61
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.016
  quotes_checked: 12
  quotes_valid: 11
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:39552269
  relevance_assessed: 61
  on_topic: 31
  unresolved_references:
  - PMID:18579682
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 107
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 59
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 8
  not_configured_terms:
  - MIM:601360
  - MGI:102556
  - OMIM:147891
  - ORPHA:1509
  - ORPHA:93890
  - DOID:0111382
  - MIM:147891
  - RGD:1309057
  service_unreachable: 58
  obsolescence_unchecked: 10
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 23
artifact_sources:
  openscientist_artifacts_zip: 23
artifacts:
- filename: final_report.html
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_report_curies.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_report_curies.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist report curies
- filename: provenance_report_pairs.json
  path: Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_report_pairs.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist report pairs
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Coxopodopatellar Syndrome
- **MONDO ID:** MONDO:0007841 (if available)
- **Causal gene(s):** TBX4
- **OMIM:** OMIM:147891
- **Synonyms:** Scott-Taor syndrome; ischiocoxopodopatellar syndrome with or without pulmonary arterial hypertension; ischiopatellar dysplasia; small patella syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Coxopodopatellar Syndrome** covering all of the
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

# Coxopodopatellar syndrome (MONDO:0007841): disease characteristics report

## Summary

Coxopodopatellar syndrome, MONDO:0007841 (coxopodopatellar syndrome), is caused by heterozygous loss-of-function variants in **TBX4**, HGNC:11603 (TBX4), the hindlimb-restricted T-box transcription factor at 17q23.2 (NCBI GeneID 9496, UniProt P57082, Ensembl ENSG00000121075). The mechanism is haploinsufficiency. gnomAD records 13 observed loss-of-function alleles against 54.638 expected (o/e 0.238, LOEUF 0.378, lof_z 4.779, pLI 0.99998) while missense variation is unconstrained (o/e 0.866, mis_z 1.54). Among 425 ClinVar TBX4 records retrieved on 2026-12-28, the 105 pathogenic and likely pathogenic entries are 87.5% truncating (33 frameshift, 26 nonsense, 18 large copy number loss, 12 splice-site, 11 missense, 5 other indels) against 7.5% truncating among benign, likely benign and uncertain records: Fisher exact OR 85.87 (95% CI 35.77-179.90), p = 5.65e-42. A dominant-negative or gain-of-function route is excluded for the skeletal phenotype by the same two observations.

The disease is a dose-dependent allelic series under one gene. One null allele gives the skeletal syndrome with near-complete penetrance and a low, unpredictable risk of lung disease. One null allele plus an in-trans hypomorphic variant in the lung-specific TBX4 super-enhancer gives lethal lung developmental disorder in the neonate. Two null alleles give posterior amelia with pelvic and pulmonary hypoplasia (PAPPAS, MIM:601360). The organising asymmetry is that the skeleton reads total gene dose while the lung reads a lung-specific regulatory allele. That is why skeletal penetrance is high and uniform (patellar hypoplasia 15/15) while pulmonary penetrance is low and varies inside a single pedigree.

Three further results shape the knowledge base entry. Pathogenic missense variants cluster on the DNA-binding surface: 7 of 10 ClinVar P/LP missense fall inside the T-box at residues 71-251 against 37 of 150 uncertain and benign, OR 7.13 (95% CI 1.73-24.31), p = 4.83e-03, which gives an interpretive prior for variant curation. Variant class stratifies outcome: copy number deletions produce a neonatal lung growth disorder with worse transplant-free survival, intragenic single nucleotide variants a later vascular disease. ClinicalTrials.gov holds zero registered studies for this disease or any of its synonyms, against 2,339 interventional pulmonary arterial hypertension trials, none selected by TBX4 genotype. Every treatment in use is borrowed from another diagnosis. Evidence came from aggregated disease-level resources (OMIM, Orphanet, ClinVar, gnomAD, UniProt, HPO, Alliance of Genome Resources, NCBI Gene, ClinicalTrials.gov, EBI OLS4) and 66 published papers; no individual-level patient data were used. All 98 ontology identifiers in this report were verified by exact-identifier lookup against OLS4 on 2026-12-28.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: TBX4 haploinsufficiency is the mechanism, and the effect size is extreme

Pathogenicity in TBX4 tracks almost perfectly with loss of one functional allele. Restricting the 425 ClinVar records to coding variants classifiable as truncating (frameshift, nonsense, canonical splice, CNV deletion) against missense gives 77 truncating versus 11 missense among pathogenic and likely pathogenic records (87.5% truncating), and 15 truncating versus 184 missense among benign, likely benign and uncertain records (7.5%). Fisher exact OR = 85.87 (95% CI 35.77-179.90), p = 5.65e-42. Healthy population databases are depleted of TBX4 loss-of-function alleles roughly four-fold: gnomAD v4 gives observed 13 against expected 54.638, o/e 0.238, LOEUF 0.378, lof_z 4.779, pLI 0.99998.

The missense column of the same dataset is the control that makes the inference clean. TBX4 missense variation is essentially unconstrained in gnomAD (631 observed against 728 expected, o/e 0.866, mis_z 1.54), and most missense alleles in ClinVar are benign or uncertain. A protein that caused disease by poisoning its wild-type partner would show the opposite pattern. The 11 pathogenic missense alleles that do exist cluster inside the DNA-binding domain (Finding 2), where they act by removing contact with target DNA.

[PMID: 31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/) states the mechanism directly: "In humans, heterozygous loss-of-function TBX4 mutations cause dominant small patella syndrome (SPS) due to haploinsufficiency." [PMID: 39552269](https://pubmed.ncbi.nlm.nih.gov/39552269/) supplies the independent observation that pathogenic missense are rare and domain-restricted: "Of more than 50 missense SNVs scattered across the entire TBX4, only three have been reported in patients with LLDDs, all mapping to the T-box domain."

{{figure:plot_1.png|caption=ClinVar TBX4 variant spectrum by molecular consequence and classification, with gnomAD constraint metrics. Pathogenic and likely pathogenic records are dominated by frameshift, nonsense, splice-site and whole-gene deletion alleles.}}

{{figure:plot_2.png|caption=Test of truncating enrichment among pathogenic TBX4 alleles (Fisher OR 85.87, 95% CI 35.77-179.90, p = 5.65e-42) alongside the gnomAD loss-of-function constraint that independently supports haploinsufficiency (o/e 0.238, LOEUF 0.378, pLI 0.99998).}}

### <i class="fa-solid fa-magnifying-glass"></i> Finding 2: Pathogenic missense variants cluster in the T-box DNA-binding domain

UniProt P57082 (TBX4_HUMAN) is 545 residues with a single annotated DNA-binding feature, the T-box at residues 71-251, covering 33.2% of the chain. The only other annotated features are a disordered region at 479-509 and a phosphoserine at Ser507. There is no experimental PDB entry; AlphaFoldDB P57082 is the only structure.

Parsing all 425 ClinVar records gave 191 single-residue missense substitutions with an unambiguous protein position: 10 pathogenic or likely pathogenic, 133 uncertain significance, 17 benign or likely benign, 13 conflicting, 18 not provided. Seven of the 10 P/LP missense (70.0%) fall inside residues 71-251, against 37 of 150 uncertain plus benign (24.7%): Fisher exact OR = 7.13 (95% CI 1.73-24.31), p = 4.83e-03. Against the uniform null that variants land in proportion to protein length, pathogenic missense are enriched (binomial one-sided p = 1.93e-02) while uncertain and benign variants sit exactly at expectation (37/150, p = 0.991). Conflicting-classification missense are also T-box-weighted (8 of 13), which suggests some are misclassified pathogenics.

The practical consequence for variant curation is that a novel TBX4 missense inside residues 71-251 carries roughly sevenfold higher odds of pathogenicity than one outside. Clinical cohort data agree independently. [PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/) reports that "Variants located in the T-BOX and nuclear localization domains were associated with earlier presentation (P = 0.005) and increased incidence of interstitial lung disease (P = 0.003). Event-free survival (death or transplantation) was shorter in the T-BOX group (P = 0.022)".

The same study complicates the pure loss-of-function picture for the missense class: "Functional assessment of TBX4 missense variants led to the novel finding of gain-of-function effects associated with older age at diagnosis of lung disease compared with loss-of-function effects (P = 0.038)." Missense alleles therefore split into loss-of-function and gain-of-function subsets with different clinical timing, while truncating and deletional alleles are uniformly loss of function.

<i class="fa-solid fa-triangle-exclamation"></i> Only 10 pathogenic missense variants exist in ClinVar, so the confidence interval is wide and the result is a prior for curation, not a classification rule.

{{figure:plot_4.png|caption=Positional distribution of TBX4 missense variants along the 545-residue protein. Pathogenic and likely pathogenic variants concentrate inside the T-box DNA-binding domain (residues 71-251, 33.2% of the chain) while variants of uncertain significance follow the uniform length expectation.}}

### <i class="fa-solid fa-lightbulb"></i> Finding 3: Variable expressivity follows a compound inheritance model with the lung-specific super-enhancer

A single coding TBX4 loss-of-function allele sets a dosage deficit sufficient for the skeletal phenotype and insufficient on its own for the lung phenotype. Whether a carrier develops nothing, small patella syndrome alone, adult pulmonary arterial hypertension, or neonatal lethal lung developmental disorder depends on how much residual TBX4 the intact allele produces, which is set by regulatory variants in the lung-specific super-enhancer acting in trans. Three independent families support the model.

In a three-generation family, the single heterozygous frameshift c.1112dup (p.Pro372Serfs*14) segregated with mild interstitial lung disease (1 individual), bronchiolitis obliterans (1), recurrent pneumothorax (1), ICPPS/SPS (1), lethal lung developmental disorder (2) and 4 unaffected carriers. The two deceased neonates also carried an in-trans noncoding variant: [PMID: 35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/) reports "we identified a noncoding SNV rs62069651-C located in trans to the mutated TBX4 allele that reduced the TBX4 promoter activity by 63% in the reporter assay".

In a second family, an approximately 108-kb CNV deletion encompassing TBX4 was inherited from a mildly affected mother and a grandfather with surgically corrected genu valgum, and three neonates died at 35-66 days of lethal lung developmental disorder. Patient tissue showed more loss than a simple heterozygous deletion predicts: [PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/) reports "RT-qPCR from the proband's lung biopsy showed a decrease of TBX4 transcript level greater than 50%, suggesting additional deregulation of TBX4 expression."

In a five-generation family with 12 affected individuals carrying a complex rearrangement of the TBX4 promoter and 5'UTR (approximately 38-bp insertion, 24-bp deletion, 2.4-kb deletion, 235-bp inversion), 27 candidate modifying noncoding variants were found in the lung-specific super-enhancer and 45 within the TAD. [PMID: 42549073](https://pubmed.ncbi.nlm.nih.gov/42549073/) states the model explicitly: "we propose that one or more of the variants within the TBX4 lung-specific super-enhancer or TAD may act in trans with the pathogenic CGR, modulating TBX4 expression from the intact allele".

The ClinVar trait distribution for the 105 pathogenic records mirrors the allelic series: 21 annotated to coxopodopatellar syndrome, 20 to primary pulmonary hypertension 1, 17 to TBX4-related disorder, 8 to pulmonary arterial hypertension, 2 to autosomal recessive amelia.

{{figure:plot_7.png|caption=The TBX4 allelic series expressed as functional gene dose. 100% unaffected, 50% coxopodopatellar syndrome, approximately 35% lethal lung developmental disorder when an in-trans hypomorphic super-enhancer allele lowers output from the intact copy, 0% PAPPAS.}}

### <i class="fa-solid fa-heart-pulse"></i> Finding 4: Variant class stratifies the pulmonary phenotype and outcome

Two distinct disease mechanisms sit under the single label of TBX4 pulmonary hypertension, and the variant class predicts which one a patient has. In the UK National Paediatric Pulmonary Hypertension Service cohort of 21 children (2001-2025), 10 carried a copy number variant encompassing TBX4 and 11 an intragenic single nucleotide variant. [PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/): "Children in the CNV group were referred at a younger age (p = 0.03), more frequently had prolonged oxygen dependence from birth (p < 0.01), more severe lung disease (p < 0.01) and cyanosis (p = 0.04), congenital heart disease (p = 0.03), neurodevelopmental disorders (p < 0.01), and deafness (p = 0.01)." The SNV group was less likely to have any lung disease (p = 0.03).

A deletion removes TBX4 plus flanking sequence including part of the lung-specific regulatory region, so the lung never grows normally: neonatal oxygen dependence, parenchymal growth failure, and extra features (deafness, neurodevelopmental disorder, congenital heart disease) attributable to the contiguous genes lost. An intragenic SNV leaves the regulatory region intact and produces later vascular remodelling with comparatively normal parenchyma. Histopathology supports the growth-failure reading: "Histopathology from five children (CNV = 3, SNV = 2) demonstrated predominantly lung growth abnormalities with variable pulmonary vascular remodeling."

Survival figures differ by cohort and must be read with their selection in mind.

| Cohort | n | Survival measure | Result |
|---|---|---|---|
| TBX4-PAH adults, French PH network ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)) | 20 in 17 families | event-free survival | 100% / 94% / 83% at 1 / 3 / 5 years |
| TBX4-PH children, UK national service ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)) | 21 | transplant- or Potts-shunt-free survival | 100% at 1 year, 94.4% at 5 years, worse in the CNV group |
| Paediatric IPAH/HPAH, all genotypes, China ([PMID: 40604975](https://pubmed.ncbi.nlm.nih.gov/40604975/)) | 170 | overall survival | 93.4% / 86.7% / 68.6% at 1 / 3 / 5 years; variant carriers worse, log-rank p < 0.001 |
| Neonatal lethal lung developmental disorder ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)) | 3 | age at death | 35-66 days |

<i class="fa-solid fa-scale-balanced"></i> The paediatric figure looks better than the adult one despite younger onset. The explanation is survivorship bias running in both directions: the most severe CNV cases with lethal lung developmental disorder die in the neonatal period and never reach a pulmonary hypertension service, while the adult cohort accumulates years of disease before the event window opens. Neither number is the prognosis of TBX4 disease overall.

TBX4 is a numerically important PAH gene. In 154 Chinese children with PAH, [PMID: 42927780](https://pubmed.ncbi.nlm.nih.gov/42927780/) reports "Pathogenic or likely pathogenic (P/LP) variants were identified in 38 patients (24.7 %): 23 BMPR2 (60.5 %), 7 TBX4 (18.4 %), 5 ACVRL1 (13.2 %), 2 SOX17 (5.3 %), and 1 GDF2 (2.6 %)", making TBX4 the second commonest cause. Expert panel assessment places it in the top evidence tier: [PMID: 37422716](https://pubmed.ncbi.nlm.nih.gov/37422716/) found "Twelve genes (BMPR2, ACVRL1, ATP13A3, CAV1, EIF2AK4, ENG, GDF2, KCNK3, KDR, SMAD9, SOX17, and TBX4) were classified as having definitive evidence".

{{figure:plot_5.png|caption=Reported event-free and overall survival across published TBX4 and paediatric pulmonary arterial hypertension cohorts, with the TBX4 share of genetically solved cases. The apparent paediatric advantage reflects selection, since neonatal lethal cases never enter either cohort.}}

### <i class="fa-solid fa-microscope"></i> Finding 5: Mouse models reproduce the skeleton and not the lung

Alliance of Genome Resources holds 40 phenotype annotations for mouse Tbx4 (MGI:102556). Limb and pelvis terms map one to one onto the human HPO set for OMIM:147891, and 8 of 11 mapped human feature groups are recapitulated (73%).

| Mouse phenotype | Human HPO term | Source |
|---|---|---|
| Abnormal patella morphology, patellar dislocation | HP:0006443 (Patellar aplasia), HP:0003065 (Patellar hypoplasia), HP:0002999 (Patellar dislocation) | PMID:18579682 |
| Abnormal ischium morphology, abnormal pelvic girdle bone morphology | HP:0003174 (Abnormal ischium morphology), HP:0002812 (Coxa vara) | PMID:17164415, PMID:18579682 |
| Fused tarsal bones | HP:0008368 (Tarsal synostosis), HP:0005682 (Talocalcaneal synostosis) | Alliance |
| Short femur, tibia, fibula, hindlimb | HP:0003097 (Short femur), HP:0004322 (Short stature) | Alliance |
| Brachydactyly, abnormal digit morphology | HP:0001852 (Sandal gap) | Alliance |

The three features not captured are HP:0002092 (Pulmonary arterial hypertension), HP:0000175 (Cleft palate) and HP:0001763 (Pes planus). The pulmonary gap is structural. Homozygous Tbx4 null mice die during organogenesis with complete penetrance, failure of chorioallantoic fusion, small hindlimb buds and increased allantois apoptosis (PMID:12736212), so the null allele cannot be carried to an age at which adult pulmonary vascular disease could develop. The lethality mechanism itself has no human counterpart.

Two systems fill the gap. Lung-mesenchyme conditional alleles (Tbx4-rtTA, Tbx4LME-Cre) exploit the same lung-specific enhancer that drives the human disease, and patient-derived cells now exist: [PMID: 41406515](https://pubmed.ncbi.nlm.nih.gov/41406515/) reports "Our five patient-derived TBX4-mutant hiPSC lines provide a powerful model to investigate cell-specific mechanisms in HPAH/DEVLD-PH and support precision drug discovery and therapy development targeting TBX4-related abnormalities."

The hindlimb requirement is conserved outside mammals. [PMID: 31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/): "CRISPR/Cas9-mediated TBX4 deletion in Xenopus embryos confirmed its restricted role during leg development."

{{figure:plot_3.png|caption=Human HPO phenotypes of coxopodopatellar syndrome mapped against mouse Tbx4 mutant phenotypes from the Alliance of Genome Resources. The skeletal core is recapitulated in 8 of 11 mapped feature groups; the pulmonary vascular branch is not.}}

### <i class="fa-solid fa-circle-xmark"></i> Finding 6: No interventional trial exists for this disease

ClinicalTrials.gov API v2, retrieved 2026-12-28. The exact disease terms return nothing: "coxopodopatellar syndrome" 0 studies of any type, "ischiopatellar dysplasia" 0, "patellar aplasia" 0 interventional (2 observational). The term "TBX4" returns 2 records, of which the only interventional study is NCT04183699, a terminated prostate biopsy trial matching on an unrelated acronym; the single genuine hit is NCT01793168, the Sanford CoRDS rare disease patient registry and natural history study (recruiting, target 20,000, started 2010-07), which administers no intervention.

<i class="fa-solid fa-triangle-exclamation"></i> The 77 interventional hits for the free-text string "small patella syndrome" are all patellofemoral pain syndrome studies (for example NCT05351814 core stabilization exercises, NCT01504100 patellar taping, NCT01771952 Synvisc-One for patellofemoral chondromalacia). None concerns small patella syndrome. The number is a string-matching artefact and should not be quoted.

The comparator shows what a funded indication looks like: "pulmonary arterial hypertension" returns 2,339 interventional studies and "sotatercept" 45, including paediatric studies NCT05587712 (phase 2, n = 42, recruiting since 2023-01-19) and NCT07646860 (phase 2, Japanese children, n = 6), the extension NCT06814145 (phase 2, n = 440), and the completed NCT03496207 (phase 2, n = 106) and NCT03738150 (phase 2, n = 21). None selects or stratifies participants by TBX4 genotype. A TBX4 patient can enrol in a PAH trial and cannot enrol in a trial of their own disease. There is no registered gene therapy, RNA therapy or cell therapy for this gene.

{{figure:plot_6.png|caption=Registered ClinicalTrials.gov studies for coxopodopatellar syndrome and its synonyms against the pulmonary arterial hypertension comparator. Zero disease-specific interventional studies exist; the only genuine TBX4 record is a patient registry.}}

### <i class="fa-solid fa-circle-check"></i> Finding 7: Ontology provenance of this entry

Every CURIE in this report was extracted programmatically from the rendered text and queried against EBI OLS4 by exact identifier match (queryFields=obo_id, exact=true, filtered on is_defining_ontology). Result: 98 of 98 found in their defining ontology, 0 obsolete, and 98 of 98 with the bracketed label matching the ontology's own label character for character. Distribution: HP 34, NCIT 17, UBERON 15, GO 13, CL 10, NCBITaxon 6, CHEBI 2, MONDO 1, plus HGNC:11603 (TBX4) verified separately against NCBI Gene 9496.

The verification also exposed a curation gap worth recording. The HPO annotation network for OMIM:147891 returns 18 phenotype terms across five categories, and only two carry a frequency: HP:0003065 (Patellar hypoplasia) at 15/15 and HP:0001597 (Abnormal nail morphology) at 0/15, both from PMID:15106123. The remaining 16 terms are sourced to OMIM:147891 with no frequency at all. HP:0002092 (Pulmonary arterial hypertension) is absent from the annotation set even though the OMIM disease title names pulmonary arterial hypertension. A knowledge base entry built from HPO alone would miss the branch of the disease that kills patients.

{{figure:plot_8.png|caption=Ontology provenance audit of the report: every CURIE verified against EBI OLS4 by exact identifier match in its defining ontology, with the written label matching the ontology label in every case.}}

---

## Disease information and identifiers

A rare autosomal dominant skeletal dysplasia of the hindlimb and pelvic girdle, defined by aplasia or hypoplasia of the patella, disrupted ossification of the ischium and inferior pubic ramus, and foot malformations, with or without pulmonary arterial hypertension. The Orphanet definition: "A rare genetic condition characterized by the association of patellar aplasia or hypoplasia, pelvic abnormalities, and foot malformations, with or without pulmonary arterial hypertension." The MONDO definition: "Small patella syndrome (SPS) is a very rare benign bone dysplasia affecting skeletal structures of the lower limb and the pelvis."

| <i class="fa-solid fa-database"></i> Resource | Identifier | Note |
|---|---|---|
| Mondo | MONDO:0007841 (coxopodopatellar syndrome) | Active, defining ontology, not obsolete |
| OMIM | 147891 | Ischiocoxopodopatellar syndrome with or without pulmonary arterial hypertension |
| Orphanet | ORPHA:1509 | Active, Disease, Disorder level; parent ORPHA:93890 rare developmental defect during embryogenesis |
| DOID | DOID:0111382 | MONDO cross-reference |
| MeSH | C535540 | MONDO cross-reference |
| MedGen | 333474 | MONDO cross-reference |
| SNOMED CT | 720752007 | MONDO cross-reference |
| UMLS | C1840061 | MONDO cross-reference |
| GARD | 0003030 | MONDO cross-reference |
| ICD-11 | foundation entity 794154672 | MONDO cross-reference |
| UniProt disease | DI-02312 | ICPPS, MIM:147891, evidence PMID 15106123 |
| Gene | HGNC:11603 (TBX4) | NCBI GeneID 9496, gene OMIM 601719, Ensembl ENSG00000121075, GRCh38 chr17:61,451,906-61,485,110 (+) |
| Allelic disorder | MIM:601360, UniProt DI-05747 | PAPPAS, evidence PMID 31761294 |

An ICD-10 code was not retrieved from an authoritative source in this work and is not reported rather than guessed.

Synonyms from Orphanet and MONDO: ischiocoxopodopatellar syndrome, ischiopatellar dysplasia, ischiopubicpatellar syndrome, SPS, ICPPS, Scott-Taor syndrome, small patella syndrome, coxo-podo-patellar syndrome, patella aplasia coxa vara tarsal synostosis, congenital coxa vara patella aplasia and tarsal synostosis. The French-language original term is *syndrome coxo-podo-patellaire* ([PMID: 7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/)). Fewer than 50 cases of the skeletal syndrome are reported: [PMID: 38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/) states "Scott-Taor syndrome is a benign bone dysplasia with less than 50 cases reported."

---

## Etiology

The cause is monogenic: heterozygous loss of one functional TBX4 allele. No infectious, toxic or multifactorial contribution is established. The causal variant classes are frameshift, nonsense, canonical splice-site, whole-gene and multi-exon deletion, and missense substitutions within the T-box DNA-binding domain. Carrier status of any such allele is the risk factor. There is no susceptibility locus, no GWAS and no polygenic component reported.

Modifier alleles are the substantive part of the etiology. Noncoding variants in the lung-specific TBX4 super-enhancer, inherited in trans to the coding lesion, convert a survivable skeletal phenotype into lethal neonatal lung disease (three families, Finding 3). Within-family coding modifiers have also been proposed: in an ICPPS family with the frameshift c.735delT, the proband alone carried three additional TBX4 variants and had the most severe phenotype, one of them predicted to disrupt a splicing protein binding site ([PMID: 39467966](https://pubmed.ncbi.nlm.nih.gov/39467966/)). Nonsense-mediated decay escape is a second modifier of expressivity: [PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/) describes two frameshift variants, c.1019del and c.1167dup, "both predicted to escape nonsense mediated mRNA decay (NMD) and associated with highly variable phenotypes", with RT-qPCR and immunohistochemistry implying incomplete decay in one family.

<i class="fa-solid fa-circle-xmark"></i> No environmental risk factor is identified. Sex is not a risk factor for the skeletal phenotype. For the pulmonary branch the French PH network cohort reported a female-to-male ratio of 3:1 among 20 TBX4-PAH patients ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)), consistent with the female preponderance of pulmonary arterial hypertension in general and not shown to be TBX4-specific. No protective factor is identified. By inverse inference from the compound-inheritance model, a wild-type lung super-enhancer haplotype in trans is what keeps most coding-variant carriers free of lung disease, an inference from three families rather than a demonstrated protective allele. Gene-environment interaction is not demonstrated; the interaction that drives expressivity here is cis-regulatory allele by coding allele.

---

## Phenotypes

HPO annotates 18 terms to OMIM:147891 (ontology.jax.org, retrieved 2026-12-28). Only two carry a frequency, both from the 15-patient series in PMID:15106123. The skeletal phenotype is a congenital, static malformation with progressive secondary joint disease.

| HPO term | Frequency | Source |
|---|---|---|
| HP:0003065 (Patellar hypoplasia) | 15/15 (100%) | PMID:15106123 |
| HP:0006443 (Patellar aplasia) | not stated | OMIM:147891 |
| HP:0006498 (Aplasia/Hypoplasia of the patella) | umbrella term | OLS4 |
| HP:0002999 (Patellar dislocation) | not stated | OMIM:147891 |
| HP:0002812 (Coxa vara) | not stated | OMIM:147891 |
| HP:0008368 (Tarsal synostosis) | not stated | OMIM:147891 |
| HP:0005682 (Talocalcaneal synostosis) | not stated | OMIM:147891 |
| HP:0001852 (Sandal gap) | not stated | OMIM:147891 |
| HP:0001763 (Pes planus) | not stated | OMIM:147891 |
| HP:0003097 (Short femur) | not stated | OMIM:147891 |
| HP:0008784 (Wide capital femoral epiphyses) | not stated | OMIM:147891 |
| HP:0003370 (Flat capital femoral epiphysis) | not stated | OMIM:147891 |
| HP:0008801 (Hypoplasia of the lesser trochanter) | not stated | OMIM:147891 |
| HP:0004322 (Short stature) | not stated | OMIM:147891 |

Pelvic involvement is captured by HP:0003174 (Abnormal ischium morphology) and HP:6000654 (Abnormal ischium ossification), which are absent from the current OMIM:147891 annotation set and describe the defining radiographic sign. Secondary joint phenotypes reported clinically: HP:0005001 (Recurrent patellar dislocation), HP:0005086 (Knee osteoarthritis), HP:0002857 (Genu valgum), HP:0001385 (Hip dysplasia), HP:0012427 (Increased femoral anteversion), HP:0008094 (Widely spaced toes). Inconstant craniofacial features: HP:0000175 (Cleft palate), HP:0000218 (High palate), HP:0000347 (Micrognathia).

The discriminating negative is HP:0001597 (Abnormal nail morphology) at 0/15 (PMID:15106123). [PMID: 9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/) states it as a rule: "No nail change, iliac horn, elbow anomaly, or renal disease is associated with this condition."

The pulmonary phenotype runs from neonatal to adult onset and is progressive and life-limiting. HP:0002092 (Pulmonary arterial hypertension) is absent from the HPO annotation set for OMIM:147891, a curation gap. Applicable terms from the clinical literature: HP:0002089 (Pulmonary hypoplasia), HP:0002107 (Pneumothorax), HP:0002108 (Spontaneous pneumothorax), HP:0045051 (Decreased DLCO), HP:0001708 (Right ventricular failure), HP:0001648 (Cor pulmonale). All 20 French TBX4-PAH patients had decreased DLCO, and half had mild restrictive or obstructive limitation ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)).

The skeletal malformation is congenital and structurally fixed; what progresses is the mechanical consequence, patellofemoral instability and secondary osteoarthritis over decades. Delayed patellar ossification means the patella may be radiographically absent in a child and small in an adult: [PMID: 7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/) reports "Both children showed retarded patellar bone age (small patellae in Patient 1 and absent patellae in Patient 2) and pelvic abnormalities." The pulmonary phenotype is bimodal: neonatal lethal lung developmental disorder in enhancer-modified and CNV cases, or pulmonary arterial hypertension presenting in childhood or adulthood (median age at diagnosis 29 years, range 0-76, in the French cohort).

<i class="fa-solid fa-circle-xmark"></i> No EQ-5D, SF-36, PROMIS or disease-specific quality-of-life instrument has been applied to this population. Functional scores come only from the generic patellofemoral literature applied to patients who mostly do not have this syndrome. One long-term report of medial patellofemoral ligament reconstruction in isolated patella aplasia-hypoplasia recorded Kujala improving from 28 to 68 (right) and 23 to 73 (left) over 12 years ([PMID: 17916489](https://pubmed.ncbi.nlm.nih.gov/17916489/)). In the pulmonary branch, 70% of French TBX4-PAH patients were NYHA functional class III or IV at diagnosis.

---

## Genetic and molecular information

HGNC:11603 (TBX4), NCBI GeneID 9496, 17q23.2. Protein UniProt P57082, 545 residues, located in GO:0005634 (nucleus), with a single annotated functional feature, the T-box DNA-binding domain at residues 71-251. No experimental PDB structure exists; only an AlphaFold model.

ClinVar holds 425 TBX4 records, of which 105 are pathogenic or likely pathogenic: 33 frameshift, 26 nonsense, 18 large copy number loss, 12 splice-site, 11 missense, 5 other indels. Truncating classes are enriched among pathogenic records with OR 85.87 (95% CI 35.77-179.90), p = 5.65e-42 (Finding 1); the positional analysis of missense variants is in Finding 2. Reported alleles include c.1021+1G>A, a canonical splice variant in an adult with PAH and absent patellae that was absent from commercial gene panels at the time ([PMID: 34557690](https://pubmed.ncbi.nlm.nih.gov/34557690/)), c.251del in an adult with congenital heart disease-associated PAH and small patella syndrome features ([PMID: 40126773](https://pubmed.ncbi.nlm.nih.gov/40126773/)), and c.1241C>T (p.P414L), c.256G>C and c.743G>T assayed functionally in mesenchymal stromal cells ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/)).

The functional consequence is loss of function, with a demonstrated minority gain-of-function missense subset ([PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/)). The loss-of-function route for missense alleles is loss of DNA-binding efficiency, not mislocalisation. [PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/) reports that TBX4 mutants were "evenly expressed in the nucleus suggesting that these mutations do not alter the translocation of TBX4 into the nucleus", that mutant-overexpressing cells "exhibited reduced differentiation activities and decreased FGF10 expression", that chromatin immunoprecipitation showed mutants "still could bind to the promoter of FGF10", and that dual luciferase reporter assay "clarified that the binding efficiencies of TBX4 mutants to FGF10 promoter were reduced".

Carrier frequency of a TBX4 null allele is below roughly 1 in 10,000 by inference from the 13 observed gnomAD loss-of-function alleles, and no founder haplotype is evident. All disease-causing variants are germline; somatic TBX4 alteration appears only in cancer. De novo cases occur ([PMID: 7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/) reports two sporadic cases). No trans-acting protein-coding modifier is established; the demonstrated modifiers are cis-regulatory noncoding variants in the lung-specific super-enhancer (Finding 3), nonsense-mediated decay escape ([PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/)), and possibly additional in-cis coding variants ([PMID: 39467966](https://pubmed.ncbi.nlm.nih.gov/39467966/)).

### <i class="fa-solid fa-circle-xmark"></i> Epigenetics

No methylation, imprinting, histone or chromatin defect has been reported in coxopodopatellar syndrome or in any germline TBX4 variant carrier. TBX4 epigenetic change is documented only as somatic silencing in cancer. In non-small cell lung carcinoma, [PMID: 38413457](https://pubmed.ncbi.nlm.nih.gov/38413457/) found "the methylation of TBX2 subfamily members in the promoter region of NSCLC was significantly higher than that in normal tissue". In salivary adenoid cystic carcinoma, [PMID: 21692051](https://pubmed.ncbi.nlm.nih.gov/21692051/) found "Hypermethylation was identified near genes encoding predominantly transcription factors (EN1, FOXE1, GBX2, FOXL1, TBX4, MEIS1, LBX2, NR2F2, POU3F3, IRX3, TFAP2C, NKX2-4, PITX1, NKX2-5)", co-silencing TBX4 with its upstream activator PITX1. The promoter is under DNMT3A control: [PMID: 31311130](https://pubmed.ncbi.nlm.nih.gov/31311130/) reports "the TTTY15 knockdown increased the binding of DNMT3A to the TBX4 promoter". A tissue-specific negative comes from pancreas: [PMID: 21954337](https://pubmed.ncbi.nlm.nih.gov/21954337/) concludes "Down-regulation of the TBX4 gene in pancreas is less likely to be regulated by DNA methylation." The one inference carrying to the germline disease is that the TBX4 promoter is a methylation-sensitive CpG island, so the promoter and 5'UTR rearrangements in the five-generation family plausibly disturb a methylation-sensitive element. That is an inference, not a demonstration.

17q23.2 deletions encompassing TBX4 account for 18 of the 105 pathogenic ClinVar records and for 10 of 21 children in the UK paediatric cohort, with contiguous-gene features (deafness, neurodevelopmental disorder, congenital heart disease). No translocation, inversion or aneuploidy mechanism is reported beyond the complex promoter rearrangement of [PMID: 42549073](https://pubmed.ncbi.nlm.nih.gov/42549073/).

---

## Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** No environmental factor, toxin, radiation exposure, occupational exposure, dietary factor, smoking association or infectious agent is implicated in causing coxopodopatellar syndrome. The Comparative Toxicogenomics Database records chemical-gene interactions for TBX4, none linked to this disease in a patient population. No infectious trigger exists, so no NCBITaxon pathogen term applies. Where lifestyle matters it is downstream and generic: physical activity modifies patellofemoral symptom burden, and in established pulmonary arterial hypertension the standard advice against pregnancy and high-altitude exposure applies without being TBX4-specific.

---

## Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous null allele arises in **TBX4** (frameshift, nonsense, canonical splice-site, whole-gene deletion, or a missense substitution in the T-box DNA-binding domain at residues 71-251), which **leads to** loss of one functional copy of the gene. Demonstrated: ClinVar spectrum, truncating enrichment OR 85.87, p = 5.65e-42.
2. Premature termination codons in internal exons **result in** degradation of the mutant transcript by GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay), so no truncated protein accumulates and no dominant-negative species is produced. Variants in the penultimate and last exons escape this and yield a stable truncated protein. *Partly demonstrated*: escape predicted and incomplete decay implied by RT-qPCR and immunohistochemistry in one family ([PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/)); the decay step itself is inferred from transcript architecture.
3. Reduced TBX4 protein **leads to** reduced occupancy of T-box response elements by GO:0003700 (DNA-binding transcription factor activity) and GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific), which **results in** a quantitative deficit in GO:0045944 (positive regulation of transcription by RNA polymerase II) at TBX4 target genes. Demonstrated by dual-luciferase reporter and chromatin immunoprecipitation ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/), [PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/)).
4. The chain **branches by tissue**, because the gene has tissue-separable regulatory inputs. The skeleton reads total gene dose; the lung reads the lung-specific super-enhancer allele.

**Branch A, hindlimb and pelvic girdle (penetrance near complete).**

5A. Reduced TBX4 output in CL:0000134 (mesenchymal stem cell) populations of the hindlimb field **results in** a deficit in GO:0060174 (limb bud formation), GO:0035116 (embryonic hindlimb morphogenesis) and GO:0035137 (hindlimb morphogenesis). Demonstrated in mouse: homozygous Tbx4 null embryos have small hindlimb buds (PMID:12736212).

6A. Reduced TBX4 **leads to** reduced transcription of FGF10, which **results in** attenuated GO:0008543 (fibroblast growth factor receptor signaling pathway) between limb-bud mesenchyme and the apical ectodermal ridge. Demonstrated by reporter and chromatin immunoprecipitation ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/)). FGF10 is the necessary output: [PMID: 9916808](https://pubmed.ncbi.nlm.nih.gov/9916808/) reports that in Fgf10-deficient mice "limb bud formation was initiated but outgrowth of the limb buds did not occur" and "the apical ectodermal ridge (AER) and the zone of polarizing activity (ZPA) did not form".

7A. Attenuated mesenchymal-epithelial FGF signalling **results in** reduced proliferation and delayed GO:0002062 (chondrocyte differentiation) in CL:0000138 (chondrocyte) populations of the hindlimb skeletal condensations. Consistent with the upstream regulator: [PMID: 10101115](https://pubmed.ncbi.nlm.nih.gov/10101115/) reports that Pitx1 null hindlimb defects "appear to be, at least partly, due to abnormal chondrogenesis", and [PMID: 29273440](https://pubmed.ncbi.nlm.nih.gov/29273440/) finds PITX1 directly regulates Sox9 and Six1, concluding "PITX1 promotes chondrogenesis and myogenesis in the hindlimb by direct regulation of several key members of the cartilage and muscle transcriptional networks".

8A. Delayed condensation and ossification in the latest-forming, most dose-sensitive elements **leads to** the defining lesions: failure of UBERON:0002446 (patella) to form or ossify, giving HP:0006443 (Patellar aplasia) and HP:0003065 (Patellar hypoplasia) at 15/15; and failure of ossification at the ischiopubic junction, UBERON:0001274 (ischium) and UBERON:0001275 (pubis) within UBERON:0001271 (pelvic girdle region), giving HP:6000654 (Abnormal ischium ossification). Parallel effects in UBERON:0000981 (femur), UBERON:0006767 (head of femur), UBERON:0001269 (acetabular part of hip bone) and UBERON:0001447 (tarsal bone) give HP:0003097 (Short femur), HP:0003370 (Flat capital femoral epiphysis), HP:0002812 (Coxa vara) and HP:0008368 (Tarsal synostosis). *Inferred*: the patella is the most sensitive element because it is a sesamoid that ossifies late, after the critical window has closed.

9A. The hypoplastic patella **results in** loss of the normal patellofemoral bearing surface in UBERON:0001485 (knee joint), which **leads to** HP:0002999 (Patellar dislocation) and HP:0005001 (Recurrent patellar dislocation), and over decades to HP:0005086 (Knee osteoarthritis). This step is mechanical and postnatal, the only progressive component of the skeletal phenotype.

**Branch B, lung (penetrance low and variable, set by the in-trans enhancer allele).**

5B. A hypomorphic variant in the lung-specific TBX4 super-enhancer, inherited **in trans** to the coding allele, **results in** a further reduction of TBX4 transcription restricted to UBERON:0002048 (lung). Demonstrated: rs62069651-C reduced promoter activity by 63% ([PMID: 35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/)); lung biopsy showed greater than 50% transcript reduction ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)).

6B. Combined coding plus regulatory reduction **leads to** TBX4 output in CL:0002553 (fibroblast of lung) and CL:2000093 (bronchus fibroblast of lung) falling below the threshold for GO:0030324 (lung development) and GO:0060441 (epithelial tube branching involved in lung morphogenesis), within GO:0060541 (respiratory system development). Demonstrated in mouse: [PMID: 22876201](https://pubmed.ncbi.nlm.nih.gov/22876201/) reports that Tbx4 and Tbx5 mutants "show severely reduced lung branching at mid-gestation" with downregulation of "mesenchymal markers Wnt2 and Fgf10, as well as Fgf10 target genes Bmp4 and Spry2".

7B. Deficient mesenchymal FGF10 signalling to the airway epithelium **results in** arrested branching and arrested distal acinar development in UBERON:0002185 (bronchus) and the distal lung. The same axis controls tracheal and bronchial cartilage: [PMID: 22876201](https://pubmed.ncbi.nlm.nih.gov/22876201/) reports lung-specific Tbx4/Tbx5 mutants "show severe disruptions in tracheal/bronchial cartilage rings" where "mesenchymal cells fail to condense".

8B. Arrested acinar development **leads to** lethal lung developmental disorder in the neonate (acinar dysplasia, congenital alveolar dysplasia), with HP:0002089 (Pulmonary hypoplasia) and death in the first weeks. Demonstrated: three neonates dying at 35-66 days ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)); two neonates in the three-generation family ([PMID: 35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/)). The pathway is the recognised one for this group of disorders: [PMID: 31189067](https://pubmed.ncbi.nlm.nih.gov/31189067/) reports "disruption of the TBX4-FGF10-FGFR2 epithelial-mesenchymal signaling pathway has been reported in patients with these lethal pulmonary dysplasias" with "complex compound inheritance".

9B. Where the enhancer allele is milder or absent, the deficit **results in** a reduced distal vascular bed, which **leads to** remodelling of UBERON:0002012 (pulmonary artery) involving CL:1000413 (endothelial cell of artery), CL:0000359 (vascular associated smooth muscle cell) and CL:0009089 (lung pericyte). *The cell-type assignment is inferred from pulmonary vascular biology; TBX4-specific single-cell data in patient lung are not available.* A mesenchymal-to-endothelial signalling axis in the Tbx4 lineage is demonstrated in a different disease model: [PMID: 38127441](https://pubmed.ncbi.nlm.nih.gov/38127441/) shows mesenchyme-specific Tsc2 knockout driven by Tbx4LME-Cre produces "paracrine ligands originating from Tsc2KO mesenchyme, which can signal through receptors in arterial ECs", with pulmonary vascular remodelling and increased medial thickness, establishing that the Tbx4-expressing mesenchymal compartment can remodel arteries without any endothelial mutation.

10B. Vascular remodelling plus reduced vascular cross-section **results in** elevated pulmonary vascular resistance (median 13.6 Wood units, range 6.2-41.8, [PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)), giving HP:0002092 (Pulmonary arterial hypertension). Explant histology shows both components: "alveolar growth abnormalities, major pulmonary vascular remodelling similar to that observed in idiopathic pulmonary arterial hypertension (IPAH) and accumulation of cholesterol crystals within the lung parenchyma."

11B. Sustained afterload on UBERON:0002080 (heart right ventricle) **leads to** HP:0001648 (Cor pulmonale) and HP:0001708 (Right ventricular failure), the proximate cause of death.

**Branch C, biallelic null.** Complete absence of TBX4 **results in** failure of hindlimb initiation and, in mouse, failure of chorioallantoic fusion with increased allantois apoptosis and embryonic lethality during organogenesis (PMID:12736212). In humans this gives PAPPAS: posterior amelia, absent or severely hypoplastic pelvic bones, sacral hypoplasia, pulmonary hypoplasia and ambiguous genitalia ([PMID: 31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/)).

### <i class="fa-solid fa-dna"></i> The causal chain as a diagram

```dot
digraph tbx4 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "TBX4 null allele\n(frameshift, nonsense,\nsplice, CNV, T-box missense)" -> "NMD of mutant\ntranscript";
  "NMD of mutant\ntranscript" -> "50% TBX4 protein\ndose";
  "TBX4 null allele\n(frameshift, nonsense,\nsplice, CNV, T-box missense)" -> "NMD escape\n(last 2 exons)" [style=dashed];
  "NMD escape\n(last 2 exons)" -> "Truncated protein,\nvariable phenotype" [style=dashed];
  "50% TBX4 protein\ndose" -> "Reduced T-box\nelement occupancy";
  "Reduced T-box\nelement occupancy" -> "Reduced FGF10\ntranscription";

  "Reduced FGF10\ntranscription" -> "Hindlimb mesenchyme:\nattenuated FGF signalling";
  "Hindlimb mesenchyme:\nattenuated FGF signalling" -> "Delayed chondrocyte\ndifferentiation";
  "Delayed chondrocyte\ndifferentiation" -> "Patellar aplasia\n15/15";
  "Delayed chondrocyte\ndifferentiation" -> "Ischiopubic\nossification defect";
  "Patellar aplasia\n15/15" -> "Patellar dislocation";
  "Patellar dislocation" -> "Knee osteoarthritis";

  "In-trans hypomorphic\nsuper-enhancer allele" -> "Lung-only extra\nTBX4 loss (>50%)";
  "Lung-only extra\nTBX4 loss (>50%)" -> "Arrested branching\nmorphogenesis";
  "Reduced FGF10\ntranscription" -> "Arrested branching\nmorphogenesis";
  "Arrested branching\nmorphogenesis" -> "Acinar dysplasia,\ndeath 35-66 days";
  "Arrested branching\nmorphogenesis" -> "Reduced distal\nvascular bed";
  "Reduced distal\nvascular bed" -> "Pulmonary artery\nremodelling" [style=dashed];
  "Pulmonary artery\nremodelling" -> "PVR 13.6 WU,\npulmonary arterial\nhypertension";
  "PVR 13.6 WU,\npulmonary arterial\nhypertension" -> "Right ventricular\nfailure";

  "Biallelic null\n(0% dose)" -> "PAPPAS:\nposterior amelia,\npelvic + lung hypoplasia";
}
```

### Supporting detail

TBX4 sits in the limb-identity transcriptional hierarchy. Upstream, SALL1 and SALL4 act as master regulators of hindlimb initiation: [PMID: 38386912](https://pubmed.ncbi.nlm.nih.gov/38386912/) reports that double conditional knockouts "displayed a loss of expression of hindlimb progenitor markers (Isl1, Pitx1, Tbx4) and failed to develop hindlimbs". PITX1 specifies hindlimb identity and activates Tbx4: [PMID: 10049363](https://pubmed.ncbi.nlm.nih.gov/10049363/) reports Pitx1 deletion causes the hindlimb "to more closely resemble the corresponding forelimb structures" with "decreased distal expression of the hindlimb-specific marker, the T-box factor, Tbx4", and ectopic chick Pitx1 in the wing bud causes "altered digit number and morphogenesis, with Tbx4 induction". Downstream, TBX4 activates FGF10 ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/)) and interacts reciprocally with SHOX2: [PMID: 24347445](https://pubmed.ncbi.nlm.nih.gov/24347445/) reports "Tbx4 activates Shox2 expression in fore- and hindlimbs, suggesting Shox2 as a feedback modulator of Tbx4". Post-transcriptional control runs through the RNA-binding protein HuR, whose deletion reduces both Fgf10 and Tbx4 ([PMID: 21515253](https://pubmed.ncbi.nlm.nih.gov/21515253/)). Enhancer architecture matters beyond the lung: [PMID: 26439399](https://pubmed.ncbi.nlm.nih.gov/26439399/) reports that in mice "deletion of HLEB, an enhancer of Tbx4, produces defects in hindlimbs and genitalia". No Wnt, mTOR or PI3K-AKT involvement is established for this disease.

The cellular processes involved are mesenchymal proliferation, chondrocyte differentiation, epithelial branching morphogenesis, and apoptosis (demonstrated in allantois of Tbx4 null mice). <i class="fa-solid fa-circle-xmark"></i> No autoimmunity, immunodeficiency or chronic inflammation is implicated; immune involvement is not applicable to this disease.

Protein dysfunction is loss of DNA binding, localised to residues 71-251 by the positional enrichment in Finding 2 and confirmed by the reduced FGF10 promoter binding efficiency of mutant protein that still localises correctly to the nucleus ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/)). There is no misfolding or aggregation mechanism. TBX4 also carries a repressor domain specific to hindlimb identity: [PMID: 20975709](https://pubmed.ncbi.nlm.nih.gov/20975709/) reports "Tbx4 is the primary effector of HL identity for both skeletal and muscle development; this activity relies on a repressor domain that is inactivated by a human TBX4 small-patella syndrome mutation."

<i class="fa-solid fa-circle-xmark"></i> No enzyme deficiency, receptor dysfunction or ion channel defect applies, and no metabolomic or lipidomic signature is reported. Tissue damage in the lung is growth arrest and remodelling, not oxidative or ischaemic injury. One computational study raises a transient oxidative route to the same loss-of-function endpoint without genomic mutation: [PMID: 42926533](https://pubmed.ncbi.nlm.nih.gov/42926533/) identified "116 NMD-prone positions in BMPR2, KDR, SMAD9, and TBX4" where template-strand 8-oxoguanine could generate premature termination codons in transcripts. That is computational and unvalidated in patients.

Molecular profiling evidence is limited to targeted RT-qPCR on patient lung biopsy ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/), [PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/)) and reporter assays. No published GEO transcriptome, proteome, metabolome or spatial transcriptome of TBX4-mutant human tissue was identified, and no CRISPR or RNAi functional genomics screen addresses TBX4 in this disease context. Patient-derived hiPSC lines ([PMID: 41406515](https://pubmed.ncbi.nlm.nih.gov/41406515/)) are the available route to cell-type-resolved profiling. Single-cell RNA sequencing has been applied to the Tbx4 lineage in a different disease model ([PMID: 38127441](https://pubmed.ncbi.nlm.nih.gov/38127441/)) and not to TBX4 haploinsufficiency itself.

---

## Anatomical structures affected

The primary organ-level targets are the UBERON:0002103 (hindlimb) skeleton, specifically UBERON:0002446 (patella), UBERON:0001271 (pelvic girdle region) with UBERON:0001274 (ischium) and UBERON:0001275 (pubis), UBERON:0001269 (acetabular part of hip bone), UBERON:0000981 (femur), UBERON:0006767 (head of femur) and UBERON:0001447 (tarsal bone), with joint involvement at UBERON:0001485 (knee joint) and UBERON:0001486 (hip joint). The second primary target, in branch B, is UBERON:0002048 (lung) with UBERON:0002012 (pulmonary artery) and UBERON:0002185 (bronchus). UBERON:0002080 (heart right ventricle) is affected secondarily by pressure overload, not by TBX4 expression in cardiac tissue.

Systems involved: musculoskeletal (primary), respiratory and cardiovascular (primary in branch B, cardiac secondary). Renal, nail and elbow structures are not involved, the explicit contrast with nail-patella syndrome ([PMID: 9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/)). Neurodevelopmental and auditory involvement occurs only in 17q23.2 deletion carriers and is attributed to contiguous gene loss ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)).

Limb-bud and lung mesenchyme are the TBX4-expressing compartments: CL:0000134 (mesenchymal stem cell), CL:0000138 (chondrocyte), CL:0002553 (fibroblast of lung), CL:2000093 (bronchus fibroblast of lung), CL:4028006 (alveolar adventitial fibroblast). Cells affected secondarily in the vasculature: CL:1000413 (endothelial cell of artery), CL:0000359 (vascular associated smooth muscle cell), CL:0000192 (smooth muscle cell), CL:0009089 (lung pericyte), CL:0000669 (pericyte). The epithelium is affected non-cell-autonomously, since TBX4 acts in the mesenchyme. The subcellular location is GO:0005634 (nucleus), recorded by UniProt P57082 as the sole location.

Involvement is bilateral and broadly symmetric. [PMID: 9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/) describes "absent ossification of the ischium and inferior pubic ramus on both sides". Asymmetry in degree of patellar subluxation is reported ([PMID: 17916489](https://pubmed.ncbi.nlm.nih.gov/17916489/): right severely subluxated, left mildly).

---

## Temporal development

The skeletal lesion is congenital, arising during hindlimb bud morphogenesis in the embryonic period. Clinical onset is usually in childhood, when delayed walking, knee instability or an incidental radiograph brings it to attention. Diagnosis can be delayed to adolescence or adulthood: the index case in [PMID: 38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/) was 17 years old, and a 35-year-old serving soldier with bilateral patellar absence was found incidentally on radiographs taken for another reason ([PMID: 40936854](https://pubmed.ncbi.nlm.nih.gov/40936854/)).

The critical period is limb-bud formation and early lung branching, both first-trimester events. By the time the diagnosis is made the developmental window is long closed. That is the structural reason the disease has no disease-modifying therapy, and the reason any future gene-dosage therapy would have to act prenatally for the malformation component.

Three courses run in parallel after birth. The malformation is static. The mechanical consequence is slowly progressive: patellofemoral instability from childhood, secondary osteoarthritis over decades. The pulmonary vascular disease is progressive and life-limiting where it occurs, with event-free survival falling from 100% at 1 year to 83% at 5 years in adults ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)).

Pulmonary timing is bimodal: neonatal in enhancer-modified and CNV cases, with death at 35-66 days ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)), or later, with median age at PAH diagnosis of 29 years in adults. The paediatric CNV group is referred significantly younger than the SNV group (p = 0.03, [PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)). Gain-of-function missense associate with older age at lung disease diagnosis than loss-of-function (p = 0.038, [PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/)).

No spontaneous remission occurs; duration is lifelong. Treatment-induced functional improvement does occur: all 12 treatment-naive children in the UK cohort showed stable or improved functional class after starting vasodilator therapy, and the French adults improved clinically on PAH therapy. Anticipation is not reported and not expected, since this is not a repeat expansion disorder. Apparent worsening across generations in the reported families is explained by segregation of the in-trans enhancer allele.

---

## Inheritance and population

<i class="fa-solid fa-circle-xmark"></i> **Prevalence and incidence are not available.** The Orphanet record for ORPHA:1509 carries no prevalence or incidence class, and no population-based estimate exists in Orphanet, GBD or any national registry identified. The only quantitative statement is "less than 50 cases reported" ([PMID: 38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/)). Prevalence per 100,000 is not reported rather than estimated.

The inheritance pattern is HP:0000006 (Autosomal dominant inheritance), sourced to PMID:15106123. The biallelic form (PAPPAS, MIM:601360) is autosomal recessive and is a distinct entity.

Penetrance splits by organ, and that split is the central genetic feature of the disease. Skeletal penetrance is near complete, with HP:0003065 (Patellar hypoplasia) at 15/15 (100%). Pulmonary penetrance is low and age-dependent: in the three-generation family of [PMID: 35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/), four carriers of the frameshift were unaffected while six relatives ranged from mild interstitial lung disease to neonatal death. The reciprocal observation is that 80% of French adult TBX4-PAH patients had skeletal signs of small patella syndrome, so the skeleton is the more penetrant organ. Expressivity is highly variable with a demonstrated mechanism: the compound-inheritance model accounts for why the same frameshift gives an unaffected carrier, a mildly affected adult and a dead neonate in one pedigree.

Anticipation is not reported. Germline mosaicism is not reported for TBX4; de novo cases occur ([PMID: 7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/)) and empiric recurrence risk from gonadal mosaicism cannot be excluded. No founder effect is identified, since the gnomAD loss-of-function spectrum is sparse and unclustered. Consanguinity is relevant only to the recessive PAPPAS form ([PMID: 31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/)). Carrier frequency is below roughly 1 in 10,000 by inference from 13 observed loss-of-function alleles in gnomAD.

No ethnic or geographic predilection is established; cases are reported from European, Chinese, Japanese, Russian, Spanish and North American series, with no geographic clustering of specific variants. Sex ratio for the skeletal phenotype is not reported; for TBX4-PAH the French cohort gives female-to-male 3:1 (n = 20), matching PAH in general. Age distribution is bimodal in the pulmonary branch.

TBX4 is a definitive PAH gene ([PMID: 37422716](https://pubmed.ncbi.nlm.nih.gov/37422716/)) and the second commonest genetic cause in paediatric cohorts (18.4% of solved Chinese paediatric cases, [PMID: 42927780](https://pubmed.ncbi.nlm.nih.gov/42927780/)). In the Dutch national paediatric registry, 19 of 70 children (27%) had a PAH-associated gene variant, of which TBX4 accounted for 8, the largest single group alongside BMPR2 (7), and "Survival rates differed between groups and was most favorable in TBX4 variant carriers" ([PMID: 32502478](https://pubmed.ncbi.nlm.nih.gov/32502478/)). In the Spanish REHIPED registry, genetic reclassification moved 28.6% of the cohort between clinical groups and raised the TBX4 group to 4.1% ([PMID: 36142358](https://pubmed.ncbi.nlm.nih.gov/36142358/)). In the Spanish adult registry, 8 patients from 7 families out of 579 adults and 45 children carried disease-associated TBX4 variants ([PMID: 32348326](https://pubmed.ncbi.nlm.nih.gov/32348326/)).

---

## Diagnostics

Imaging is the primary diagnostic modality. Plain radiography of the knees and pelvis establishes the diagnosis: small or absent patellae with retarded patellar bone age, plus absent or delayed ossification of the ischium and inferior pubic ramus bilaterally ([PMID: 9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/), [PMID: 7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/)). [PMID: 38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/) states "The diagnosis is clinical and radiographical". In children the patella may be entirely unossified and invisible on radiograph, so ultrasound or MRI is needed to distinguish true aplasia from delayed ossification. Pelvic radiography is the step most often omitted and the one that makes the diagnosis specific.

For the pulmonary branch: NCIT:C16525 (Echocardiography Test) for screening, NCIT:C80411 (Right Heart Catheterization) for diagnosis and haemodynamic staging, and CT of the chest, which has a distinguishable parenchymal pattern. In 15 paediatric TBX4-PAH patients against 14 age-matched PAH controls, [PMID: 38191808](https://pubmed.ncbi.nlm.nih.gov/38191808/) found "increased presence of peripheral or subpleural irregularity (73% vs 0%, P < 0.01), cystic lucencies (67% vs 7%, P < 0.01), and linear or reticular opacity (53% vs 0%, P < 0.01)", while ground glass opacities, bronchiectasis and centrilobular nodules did not differ. The adult French cohort adds "bronchial abnormalities, peri-bronchial cysts, mosaic distribution and mediastinal lymphadenopathies" ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)). Pulmonary function testing shows HP:0045051 (Decreased DLCO), reduced in all 20 French patients.

<i class="fa-solid fa-circle-xmark"></i> No disease-specific laboratory test, enzyme assay or circulating biomarker exists, and no FDA-qualified biomarker exists for this disease. NT-proBNP and the generic PAH risk-stratification variables apply to the pulmonary branch without being TBX4-specific. ECG findings of right ventricular hypertrophy and strain in established PAH are non-specific. EEG, EMG and nerve conduction studies are not applicable.

Lung biopsy or explant pathology shows "predominantly lung growth abnormalities with variable pulmonary vascular remodeling" ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/), n = 5), and in adults "alveolar growth abnormalities, major pulmonary vascular remodelling similar to that observed in idiopathic pulmonary arterial hypertension (IPAH) and accumulation of cholesterol crystals within the lung parenchyma" ([PMID: 32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/)). In neonates the picture is acinar dysplasia or congenital alveolar dysplasia. This histological signature, growth failure with superimposed vasculopathy, is the pathological statement of the mechanism. Bone biopsy has no role.

Genetic testing requires sequencing plus copy number analysis of TBX4, since 18 of 105 pathogenic records are large deletions that sequencing alone will miss.

| Modality | Utility in this disease |
|---|---|
| Gene panel | PAH panel containing the definitive genes ([PMID: 37422716](https://pubmed.ncbi.nlm.nih.gov/37422716/)) for a pulmonary presentation; skeletal dysplasia panel for a patellar presentation. <i class="fa-solid fa-triangle-exclamation"></i> Panel content matters: a pathogenic splice variant was missed because it was "currently not included in commercial gene panel" ([PMID: 34557690](https://pubmed.ncbi.nlm.nih.gov/34557690/)) |
| Single gene testing | Appropriate when the radiographic phenotype is classical |
| Chromosomal microarray | Required to detect 17q23.2 deletions; first-line in a neonate with unexplained lung disease plus dysmorphism, deafness or neurodevelopmental concern |
| Whole exome sequencing | Detects coding variants, unreliable for CNVs, blind to the lung super-enhancer modifiers |
| Whole genome sequencing | The only modality capturing coding allele, CNV and noncoding enhancer variant together. [PMID: 31189067](https://pubmed.ncbi.nlm.nih.gov/31189067/) proposes "for more precise lethal lung developmental disorder diagnosis, a diagnostic pathway including whole-genome sequencing should be implemented" |
| Karyotyping | Not applicable, resolution too low |
| FISH | Applicable only for targeted confirmation of a known familial deletion |
| Mitochondrial DNA testing | Not applicable |
| Repeat expansion testing | Not applicable |

Variant reclassification is a live issue in this gene family. [PMID: 40229839](https://pubmed.ncbi.nlm.nih.gov/40229839/) re-evaluated published PAH-gene variants and found "80 pathogenic variants became of uncertain significance, and 152 unclassified variants became P/LP", concluding "It is crucial to periodically reassess the pathogenicity of published variants".

RNA sequencing of lung tissue has been used in research to demonstrate greater-than-expected transcript reduction ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)) and to assess nonsense-mediated decay escape ([PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/)), and is not a clinical test. Proteomics, metabolomics, epigenomics and liquid biopsy have no established diagnostic role. <i class="fa-solid fa-circle-xmark"></i> No formal consensus criteria or society guideline exists for coxopodopatellar syndrome; the working criteria are radiographic (patellar aplasia or hypoplasia plus ischiopubic ossification defect) with molecular confirmation.

### Differential diagnosis

| Condition | Distinguishing feature |
|---|---|
| Nail-patella syndrome (LMX1B) | Adds nail dysplasia, iliac horns, elbow anomalies, nephropathy, all absent here ([PMID: 9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/)); HP:0001597 recorded 0/15 |
| Isolated patella aplasia-hypoplasia | No pelvic ossification defect, normal ischiopubic junction, no elbow or iliac findings ([PMID: 17916489](https://pubmed.ncbi.nlm.nih.gov/17916489/)) |
| Other heritable PAH (BMPR2, ACVRL1, SOX17, GDF2) | No skeletal phenotype; BMPR2 dominates numerically ([PMID: 42927780](https://pubmed.ncbi.nlm.nih.gov/42927780/)) |
| Trisomy 8 mosaicism, Meier-Gorlin syndrome | Patellar hypoplasia within a different multisystem pattern ([PMID: 40936854](https://pubmed.ncbi.nlm.nih.gov/40936854/)) |
| Holt-Oram syndrome (TBX5), tetralogy of Fallot (TBX1) | Paralogous T-box genes with forelimb or cardiac phenotypes ([PMID: 40126773](https://pubmed.ncbi.nlm.nih.gov/40126773/)) |
| Pulmonary veno-occlusive disease | Overlapping radiology; genetic testing resolves it ([PMID: 32348326](https://pubmed.ncbi.nlm.nih.gov/32348326/)) |
| Lethal lung developmental disorder from FOXF1 | Alveolar capillary dysplasia with misalignment of pulmonary veins; pelvic and patellar radiographs plus family history point to TBX4 ([PMID: 31189067](https://pubmed.ncbi.nlm.nih.gov/31189067/)) |

Screening consists of cascade testing of first-degree relatives of a proband, since skeletal penetrance is near complete and pulmonary penetrance is not. Echocardiographic surveillance of identified carriers has been proposed: [PMID: 40166048](https://pubmed.ncbi.nlm.nih.gov/40166048/) states "Systematic genetic counselling for TBX4 carriers and their relatives enables screening for small patella syndrome and early diagnosis of pulmonary arterial hypertension". There is no newborn screening and no population carrier screening, and neither is justified at this prevalence.

---

## Outcome and prognosis

There are two prognoses in one disease. A patient with the skeletal phenotype alone has a normal life expectancy; the syndrome is described in the orthopaedic literature as "a benign bone dysplasia" ([PMID: 38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/)). A patient with the pulmonary phenotype has a life-limiting disease, with survival figures tabulated in Finding 4. Life expectancy for the disease as a whole has not been formally estimated. Disease-specific mortality in the pulmonary branch is from right ventricular failure, HP:0001708 (Right ventricular failure), or from neonatal respiratory failure.

Skeletal morbidity consists of recurrent patellar dislocation, anterior knee pain, limitation of running and stair-climbing, and secondary HP:0005086 (Knee osteoarthritis) in later life. Pulmonary morbidity: 70% of French TBX4-PAH patients were NYHA class III or IV at diagnosis with median pulmonary vascular resistance 13.6 Wood units; in children, prolonged oxygen dependence from birth in the CNV group. Complications include HP:0002108 (Spontaneous pneumothorax) and interstitial lung disease in carriers ([PMID: 35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/)), asthma, added to the phenotypic spectrum by [PMID: 42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/), HP:0001648 (Cor pulmonale), patellofemoral osteoarthritis, and in deletion carriers deafness, neurodevelopmental disorder and congenital heart disease ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)).

Prognostic factors in order of strength:

1. **Variant class.** CNV deletion predicts earlier referral, more severe lung disease and worse transplant-free survival than intragenic SNV ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)).
2. **Protein domain.** T-box and nuclear localization domain variants give earlier presentation (p = 0.005), more interstitial lung disease (p = 0.003) and shorter event-free survival (p = 0.022) ([PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/)).
3. **Functional direction.** Gain-of-function missense associate with older age at lung disease diagnosis than loss-of-function (p = 0.038).
4. **In-trans enhancer genotype.** Determines whether the lung phenotype is lethal in the neonate; established in three families and not yet a clinical test.
5. Standard PAH haemodynamic and functional variables. In 170 Chinese children, "pathogenic variants and higher pulmonary vascular resistance index (PVRI) and were associated with a higher risk of death" ([PMID: 40604975](https://pubmed.ncbi.nlm.nih.gov/40604975/)).

<i class="fa-solid fa-circle-xmark"></i> No prognostic biomarker has been qualified for this disease. The prognostic information is genotypic.

---

## Treatment

There is no therapy directed at the cause. Nothing restores TBX4 dosage, and the malformation component is fixed before birth. All current management is symptomatic and borrowed from other diagnoses.

Pharmacotherapy applies to the pulmonary branch only, using standard PAH drug classes without genotype-specific evidence: endothelin receptor antagonists NCIT:C47417 (Bosentan), NCIT:C87728 (Macitentan), NCIT:C72694 (Ambrisentan); phosphodiesterase-5 inhibitors NCIT:C61940 (Sildenafil), CHEBI:9139 (sildenafil), and NCIT:C47743 (Tadalafil); the soluble guanylate cyclase stimulator NCIT:C152225 (Riociguat); prostacyclin pathway agents NCIT:C61748 (Epoprostenol), NCIT:C61983 (Treprostinil), NCIT:C152321 (Selexipag); the activin signalling inhibitor NCIT:C80038 (Sotatercept); plus NCIT:C94624 (Oxygen Therapy), calcium channel blockers and inhaled CHEBI:16480 (nitric oxide).

Real-world use: "Twenty of 21 (95%) children received long-term pulmonary vasodilator therapy, and 9 (43%) received concurrent calcium-channel blockers" ([PMID: 42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/)). Riociguat permitted weaning from inhaled nitric oxide in an infant after other agents failed: "Case 1 is a 6-month-old term male with TBX4 deletion who presented with severe hypoxemic respiratory failure and severe PAH immediately after birth" ([PMID: 36533232](https://pubmed.ncbi.nlm.nih.gov/36533232/)). Sotatercept produced an exceptional response in one TBX4 adult who had been listed for lung transplantation in November 2023, started sotatercept in July 2024, resumed sporting activities and was removed from the waiting list, with effects persisting at one year without significant side effects ([PMID: 42146787](https://pubmed.ncbi.nlm.nih.gov/42146787/)). That is a single case report.

<i class="fa-solid fa-triangle-exclamation"></i> A caution follows from the pathology: TBX4 lung disease is predominantly a lung growth abnormality, so vasodilators are being applied to a developmental deficit of lung tissue. That plausibly explains the limited response in CNV carriers.

<i class="fa-solid fa-circle-xmark"></i> No CPIC guideline, PharmGKB TBX4 entry or FDA pharmacogenomic biomarker exists, so pharmacogenomics is not applicable. No gene therapy, gene editing, RNA-based therapy, cell therapy or targeted small molecule for TBX4 haploinsufficiency is registered or in development. Immunotherapy is not applicable, since this is not an immune-mediated disease.

For the knee, the generic patellofemoral instability algorithm applies. [PMID: 41289448](https://pubmed.ncbi.nlm.nih.gov/41289448/): "The medial patellofemoral ligament reconstruction remains the primary surgical option for soft-tissue stabilization, although the medial quadriceps tendon-femoral ligament reconstruction has emerged as a promising alternative in addition to a hybrid technique. In cases of significant bony abnormalities, osteotomies can help optimize patellar tracking."

<i class="fa-solid fa-triangle-exclamation"></i> A caution specific to this population: the patella is small or absent, so soft-tissue reconstruction has less bone to anchor. [PMID: 42815203](https://pubmed.ncbi.nlm.nih.gov/42815203/) reports "Isolated medial patellofemoral ligament (MPFL) reconstruction for instability in this group has been associated with high failure rates at mid-term follow-up", with KOOS-Child improving from 38.1 to 78.7 (p < 0.005) after derotational osteotomy in 30 knees. Torsional assessment should precede surgery: [PMID: 42769269](https://pubmed.ncbi.nlm.nih.gov/42769269/) finds that increased femoral anteversion and tibial torsion "may contribute to failure of isolated soft-tissue procedures". In 34 children with habitual patellar dislocation treated by combined soft-tissue realignment, quadriceps lengthening, Roux-Goldthwait procedure and MPFL reconstruction, Lysholm improved from 73 to 94 (p < 0.0001) but recurrence occurred in 32.35%, associated with generalized hyperlaxity (p = 0.0041), trochlear dysplasia (p = 0.045) and lateral patellar subluxation (p = 0.039) ([PMID: 41597076](https://pubmed.ncbi.nlm.nih.gov/41597076/)). In congenital patellar dislocation, the 4in1 procedure improved Kujala from 39.9 to 82.9 (p < 0.001) in 14 patellae with no recurrence ([PMID: 40744519](https://pubmed.ncbi.nlm.nih.gov/40744519/)). Patella alta was not an independent risk factor for poor outcome after medializing tibial tubercle osteotomy in 42 military patients ([PMID: 41556349](https://pubmed.ncbi.nlm.nih.gov/41556349/)).

NCIT:C51565 (Total Knee Replacement) applies to end-stage secondary osteoarthritis. For the lung, NCIT:C15274 (Lung Transplantation) is the endpoint, and Potts shunt or PDA stenting decompresses the right ventricle in refractory paediatric pulmonary hypertension: [PMID: 38655005](https://pubmed.ncbi.nlm.nih.gov/38655005/) reports that "Early genetic testing can provide both diagnostic and prognostic value in managing and counseling children with severe PAH and it can guide transcatheter or surgical management in refractory cases". Supportive care uses NCIT:C15302 (Physical Therapy) for quadriceps strengthening and patellar tracking, plus bracing and orthotic management for instability and HP:0001763 (Pes planus). No NCIT term for orthotic device was verifiable, so none is given.

Genotype should guide management even though no genotype-selected therapy exists. A CNV carrier presenting neonatally needs lung-growth-directed supportive care, oxygen and evaluation for the contiguous-gene features (hearing, cardiac, developmental). An intragenic SNV carrier presenting with PAH is managed on the standard combination-therapy algorithm. A patient with isolated skeletal disease needs orthopaedic follow-up plus a baseline echocardiogram and surveillance, not PAH therapy.

---

## Prevention

<i class="fa-solid fa-circle-xmark"></i> Primary prevention is not possible. The causal event is a germline variant acting in the first trimester. No vaccination, risk factor modification, behavioural intervention, public health measure, environmental intervention or prophylactic medication can prevent occurrence; all of these categories are not applicable.

Reproductive prevention is the only route to preventing occurrence in a family: genetic counselling, NCIT:C15240 (Genetic Counseling), with a 50% transmission risk per pregnancy for HP:0000006 (Autosomal dominant inheritance), and the option of prenatal diagnosis or preimplantation genetic testing once the familial variant is known. No NCIT term for preimplantation genetic diagnosis or prenatal diagnosis resolved cleanly in OLS4, so none is given rather than a guessed identifier. Counselling must convey that the skeletal phenotype is near-fully penetrant and predictable while the pulmonary phenotype is neither, and that a mildly affected parent can have a child who dies as a neonate ([PMID: 40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/)).

Secondary prevention is where evidence-based action exists. Cascade genetic testing of first-degree relatives identifies carriers, and echocardiographic screening aims to detect pulmonary arterial hypertension before symptomatic presentation ([PMID: 40166048](https://pubmed.ncbi.nlm.nih.gov/40166048/)), followed by NCIT:C80411 (Right Heart Catheterization) where indicated. Since 70% of TBX4-PAH patients were already NYHA III or IV at diagnosis, there is substantial room for earlier detection. The reciprocal pathway also applies: a patient diagnosed with pulmonary arterial hypertension should have knee and pelvic radiographs, because 80% of French TBX4-PAH patients had skeletal signs, and an orthopaedic patient with patellar aplasia should have a baseline echocardiogram.

Tertiary prevention consists of pulmonary vasodilator therapy to delay right ventricular failure, patellar stabilisation and physiotherapy to delay secondary osteoarthritis, and avoidance of pregnancy in established PAH per general PAH management. Population screening is not justified at a carrier frequency below roughly 1 in 10,000 with no preventive intervention available, and no newborn screening programme includes this disease.

---

## Other species, natural disease and model organisms

<i class="fa-solid fa-circle-xmark"></i> No OMIA entry for TBX4 exists and no naturally occurring TBX4-associated disease in any non-human species was identified. Veterinary relevance is none, no VBO breed term applies since no affected breed exists, and zoonotic potential and cross-species transmission are not applicable for a germline genetic disease. All non-human evidence comes from engineered models.

| Species | NCBITaxon | Gene | Identifier |
|---|---|---|---|
| Human | NCBITaxon:9606 (Homo sapiens) | TBX4 | NCBI GeneID 9496; HGNC:11603 (TBX4) |
| Mouse | NCBITaxon:10090 (Mus musculus) | Tbx4 | NCBI GeneID 21387; MGI:102556 |
| Rat | NCBITaxon:10116 (Rattus norvegicus) | Tbx4 | NCBI GeneID 303399; RGD:1309057 |
| Zebrafish | NCBITaxon:7955 (Danio rerio) | tbx4 | ZFIN:ZDB-GENE-991124-5 |
| Western clawed frog | NCBITaxon:8364 (Xenopus tropicalis) | tbx4 | Xenbase:XB-GENE-951382 |
| African clawed frog | NCBITaxon:8355 (Xenopus laevis) | tbx4.L, tbx4.S | Xenbase |

Orthologue calls are high confidence in the Alliance of Genome Resources, with 9-10 concordant prediction methods. The T-box DNA-binding domain is the deeply conserved element. The Tbx2/3/4/5 subfamily is present across chordates, with a single Tbx2/3 copy in *Ciona intestinalis* and the Tbx4/5 split occurring in vertebrates ([PMID: 15254908](https://pubmed.ncbi.nlm.nih.gov/15254908/)). The domain is conserved even in non-tetrapod fish: in Siberian sturgeon, Tbx3 "shares 73.5% identity with its human homolog" overall while "the DNA-binding domain of AbTbx3 shared 95.2% identity with human Tbx3" ([PMID: 22467390](https://pubmed.ncbi.nlm.nih.gov/22467390/)), the pattern that makes a T-box missense interpretable across species.

Hindlimb-restricted Tbx4 expression and forelimb-restricted Tbx5 expression are conserved from mouse to chick and are functionally sufficient for limb identity: [PMID: 9609833](https://pubmed.ncbi.nlm.nih.gov/9609833/) reports "whereas bud regions expressing Tbx4 developed characteristic leg structures, regions expressing Tbx5 developed characteristic wing features", and that heterotopic grafts "retained autonomous expression of the appropriate, limb-specific T-box gene, with no evidence of regulation by the host bud". [PMID: 9655805](https://pubmed.ncbi.nlm.nih.gov/9655805/) found that in FGF-induced ectopic chick limbs, "early expression of cTbx5, cTbx4 and cPtx1 in the induced limb buds correlates with later wing- or leg-type identity of ectopic limbs". The hindlimb function of TBX4 is therefore conserved across at least 400 million years, which is why mouse models reproduce the skeletal phenotype well.

The mouse (MGI:102556) is the main model, with 40 phenotype annotations in the Alliance of Genome Resources. Allele types include null, hypomorph, conditional (floxed), and the lung-mesenchyme drivers Tbx4-rtTA and Tbx4LME-Cre, which exploit the lung-specific enhancer and are themselves a tool built from the biology that causes the human disease. Tbx4LME-Cre has been used to drive mesenchyme-specific Tsc2 deletion and reproduce pulmonary vascular remodelling in a lymphangioleiomyomatosis model ([PMID: 38127441](https://pubmed.ncbi.nlm.nih.gov/38127441/)). Phenotype recapitulation is 8 of 11 mapped human feature groups (73%), with the mapping table in Finding 5. <i class="fa-solid fa-triangle-exclamation"></i> The three features the mouse does not capture are HP:0002092 (Pulmonary arterial hypertension), HP:0000175 (Cleft palate) and HP:0001763 (Pes planus), and the pulmonary gap is structural for the reason given in Finding 5. Compound Tbx4/Tbx5 conditional mutants partially fill the gap by producing lung branching arrest and tracheal cartilage disruption with postnatal death ([PMID: 22876201](https://pubmed.ncbi.nlm.nih.gov/22876201/)).

Rat (RGD:1309057) and zebrafish (ZFIN:ZDB-GENE-991124-5) orthologues exist with no disease model developed in either. *Xenopus* CRISPR deletion of tbx4 confirmed a leg-restricted requirement ([PMID: 31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/)). Chick embryology established the limb-identity function through ectopic limb induction and heterotopic mesenchyme grafts ([PMID: 9655805](https://pubmed.ncbi.nlm.nih.gov/9655805/), [PMID: 9609833](https://pubmed.ncbi.nlm.nih.gov/9609833/)) and remains the clearest demonstration of what the gene does, as an embryological rather than a disease model. No invertebrate model is applicable, since Tbx4/Tbx5 arose with the vertebrate paired appendage ([PMID: 15254908](https://pubmed.ncbi.nlm.nih.gov/15254908/)).

Cellular models: five patient-derived TBX4-mutant hiPSC lines are the route to the pulmonary mechanism in human cells ([PMID: 41406515](https://pubmed.ncbi.nlm.nih.gov/41406515/)). Mesenchymal stromal cell overexpression combined with chromatin immunoprecipitation and dual-luciferase reporter demonstrated the TBX4 to FGF10 link ([PMID: 35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/)). The T-box-motif luciferase reporter of [PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/) is the functional assay that classifies missense variants as loss- or gain-of-function and should be applied to any new T-box-domain missense. No organoid model of TBX4 lung disease has been reported. Strain and reagent resources: MGI, Alliance of Genome Resources, RGD, ZFIN, Xenbase, IMSR.

---

## Mechanistic model and interpretation

The disease is a single quantitative defect read differently by two tissues.

| Property | Hindlimb skeleton | Lung |
|---|---|---|
| Regulatory input read | total TBX4 gene dose | lung-specific super-enhancer allele |
| Penetrance of one null allele | near complete (15/15 patellar hypoplasia) | low, variable within a pedigree |
| Effect of in-trans enhancer hypomorph | none demonstrated | converts survivable to lethal |
| Timing | embryonic, fixed at birth | embryonic (acinar) or decades later (vascular) |
| Progression after birth | mechanical only | progressive, life-limiting |
| Prognostic genotype signal | variant class not shown to matter | CNV worse than SNV; T-box worse than non-T-box |

That asymmetry resolves three observations that look contradictory in isolation. It explains why a benign bone dysplasia and a lethal neonatal lung disease share a gene. It explains why pedigrees show unaffected obligate carriers next to dead neonates without invoking a second gene. It explains why the clinical literature has split into an orthopaedic strand that calls the condition benign and a pulmonary strand that reports 17% five-year mortality: both are correct about the patients they see.

The allelic series is the organising frame for a knowledge base entry. Functional TBX4 dose runs from 100% (unaffected) to 50% (coxopodopatellar syndrome) to roughly 35% (lethal lung developmental disorder, where the intact allele is further suppressed in lung only) to 0% (PAPPAS). An entry keyed on MONDO:0007841 should treat PAPPAS (MIM:601360) as a distinct dose-dependent entity rather than a severity grade.

The practical consequence for testing is that whole genome sequencing has a specific value in this disease that it lacks in most Mendelian conditions. The prognostic information, the in-trans enhancer allele, is noncoding. A panel or exome finds the coding allele and tells a family nothing about whether their next child will die at six weeks.

---

## Evidence base

Sixty-six papers were reviewed. The ones carrying the main claims, and what each contributes:

| PMID | Contribution | Evidence type |
|---|---|---|
| [31761294](https://pubmed.ncbi.nlm.nih.gov/31761294/) | States haploinsufficiency as the SPS mechanism; defines PAPPAS as the biallelic entity; Xenopus CRISPR confirms leg-restricted role | Human clinical + model organism |
| [39552269](https://pubmed.ncbi.nlm.nih.gov/39552269/) | Pathogenic missense are rare and map to the T-box domain | Human clinical |
| [35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/) | 137-patient genotype-phenotype study; T-box variants present earlier with shorter event-free survival; functional assay identifies gain-of-function missense | Human clinical + in vitro |
| [35075769](https://pubmed.ncbi.nlm.nih.gov/35075769/) | rs62069651-C in trans reduces promoter activity 63%; converts mild allele to lethal | Human clinical + in vitro |
| [40542660](https://pubmed.ncbi.nlm.nih.gov/40542660/) | 108-kb CNV; three neonatal deaths at 35-66 days; greater than 50% transcript loss in patient lung | Human clinical |
| [42549073](https://pubmed.ncbi.nlm.nih.gov/42549073/) | Five-generation family; complex promoter rearrangement; 27 candidate enhancer modifiers | Human clinical |
| [42836726](https://pubmed.ncbi.nlm.nih.gov/42836726/) | UK paediatric cohort n = 21; CNV vs SNV stratification across six features; histology shows lung growth abnormality | Human clinical |
| [32079640](https://pubmed.ncbi.nlm.nih.gov/32079640/) | French adult cohort n = 20; median age 29 y, F:M 3:1, PVR 13.6 WU, 80% skeletal signs, 1/3/5-y event-free survival 100/94/83% | Human clinical |
| [35216193](https://pubmed.ncbi.nlm.nih.gov/35216193/) | TBX4 mutants localise normally, still bind the FGF10 promoter, bind with reduced efficiency | In vitro |
| [42063190](https://pubmed.ncbi.nlm.nih.gov/42063190/) | Two frameshifts predicted to escape nonsense-mediated decay; incomplete decay implied by RT-qPCR and IHC; adds asthma to the spectrum | Human clinical |
| [37422716](https://pubmed.ncbi.nlm.nih.gov/37422716/) | Expert panel places TBX4 in the definitive PAH gene tier | Curation |
| [42927780](https://pubmed.ncbi.nlm.nih.gov/42927780/) | TBX4 is 18.4% of solved Chinese paediatric PAH, second to BMPR2 | Human clinical |
| [32502478](https://pubmed.ncbi.nlm.nih.gov/32502478/) | Dutch registry n = 70; TBX4 the largest variant group; survival most favourable in TBX4 carriers | Human clinical |
| [31189067](https://pubmed.ncbi.nlm.nih.gov/31189067/) | TBX4-FGF10-FGFR2 axis in lethal lung developmental disorders; recommends a WGS pathway | Review |
| [9133358](https://pubmed.ncbi.nlm.nih.gov/9133358/) | Radiographic diagnostic signs; explicit exclusion of nail, iliac horn, elbow and renal involvement | Human clinical |
| [7573128](https://pubmed.ncbi.nlm.nih.gov/7573128/) | Retarded patellar bone age; sporadic de novo cases | Human clinical |
| [38169661](https://pubmed.ncbi.nlm.nih.gov/38169661/) | Fewer than 50 reported cases; diagnosis is clinical and radiographic | Case report |
| [38191808](https://pubmed.ncbi.nlm.nih.gov/38191808/) | TBX4-specific CT phenotype in 15 children vs 14 controls | Human clinical |
| [12736212](https://pubmed.ncbi.nlm.nih.gov/12736212/) | Mouse Tbx4 null: embryonic lethality, chorioallantoic failure, small hindlimb buds | Model organism |
| [22876201](https://pubmed.ncbi.nlm.nih.gov/22876201/) | Tbx4/Tbx5 lung mutants: reduced branching, Fgf10 and Wnt2 downregulation, tracheal cartilage disruption | Model organism |
| [9609833](https://pubmed.ncbi.nlm.nih.gov/9609833/) | Tbx4 and Tbx5 determine leg vs wing identity in chick | Model organism |
| [41406515](https://pubmed.ncbi.nlm.nih.gov/41406515/) | Five patient-derived TBX4-mutant hiPSC lines | In vitro |
| [38413457](https://pubmed.ncbi.nlm.nih.gov/38413457/), [31311130](https://pubmed.ncbi.nlm.nih.gov/31311130/), [21692051](https://pubmed.ncbi.nlm.nih.gov/21692051/), [21954337](https://pubmed.ncbi.nlm.nih.gov/21954337/) | TBX4 methylation is somatic and cancer-restricted; promoter is DNMT3A-controlled; pancreas is a negative control | In vitro + human tumour tissue |

<i class="fa-solid fa-scale-balanced"></i> Two tensions in the evidence are worth recording rather than smoothing over. [PMID: 32502478](https://pubmed.ncbi.nlm.nih.gov/32502478/) reports survival "most favorable in TBX4 variant carriers" among Dutch children, while [PMID: 40604975](https://pubmed.ncbi.nlm.nih.gov/40604975/) reports that pathogenic-variant carriers as a class did worse than non-carriers in a Chinese cohort (log-rank p < 0.001). The cohorts differ in composition (the Chinese group is dominated by BMPR2) and the comparison is not the same comparison. Second, [PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/) finds gain-of-function missense effects, which sit awkwardly beside the haploinsufficiency model supported by gnomAD and ClinVar. The resolution is that the two apply to different variant classes: truncating and deletional alleles are uniformly loss of function, and the missense class splits.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The frequency data are thin. A single 15-patient series from 2004 (PMID:15106123) supplies the only HPO penetrance figures, and 16 of 18 phenotype terms carry no frequency at all. No prevalence estimate exists in any resource.

The missense-clustering result rests on 10 pathogenic variants. The confidence interval (OR 7.13, 95% CI 1.73-24.31) is wide, so the finding is a prior for variant interpretation and not a classification rule.

The compound-inheritance model rests on three families. The enhancer variants have been shown to reduce promoter activity in reporter assays and have not been tested in a cohort large enough to estimate how much of the pulmonary penetrance they explain.

Both survival figures carry survivorship bias in opposite directions, as set out in Finding 4. ClinVar classifications are submitter-dependent and of mixed review status, and PAH-gene variant reclassification is known to move large fractions of calls in both directions ([PMID: 40229839](https://pubmed.ncbi.nlm.nih.gov/40229839/)).

Not available for this disease, stated explicitly: prevalence, incidence, sex ratio for the skeletal phenotype, geographic distribution; an ICD-10 code; any interventional clinical trial; any gene, cell or RNA therapy; any germline epigenetic or imprinting defect; any OMIA record or veterinary counterpart; any experimental protein structure; any published transcriptome, proteome, metabolome, lipidome or single-cell atlas of TBX4-mutant human tissue; any quality-of-life measurement; any formal diagnostic criteria or society guideline; any prognostic biomarker; NCIT identifiers for preimplantation genetic diagnosis, prenatal diagnosis and orthotic device.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Genotype the lung super-enhancer prospectively.** A registry recording, for each TBX4 family, the coding allele, CNV status and the super-enhancer haplotype on both chromosomes would turn the three-family compound-inheritance model into a clinical prognostic test. This is the highest-value action, because it addresses the one question families ask that cannot currently be answered.

<i class="fa-solid fa-dna"></i> **Replace panel testing with whole genome sequencing in TBX4 families.** The prognostic information is noncoding, and panels have already missed pathogenic alleles in this gene ([PMID: 34557690](https://pubmed.ncbi.nlm.nih.gov/34557690/)).

<i class="fa-solid fa-flask"></i> **Apply the T-box luciferase reporter to the 133 missense variants of uncertain significance in ClinVar.** The assay exists and is validated ([PMID: 35852389](https://pubmed.ncbi.nlm.nih.gov/35852389/)). The positional prior from Finding 2 gives a ranked order: start with the 37 inside residues 71-251. This is the fastest route to reclassification and requires no new method development.

<i class="fa-solid fa-microscope"></i> **Single-cell and spatial profiling of TBX4-mutant human lung.** The cell-type assignment in step 9B of the causal chain is currently inferred. Explant tissue from transplanted patients and the five patient-derived hiPSC lines ([PMID: 41406515](https://pubmed.ncbi.nlm.nih.gov/41406515/)) provide the material; the Tbx4LME-Cre mouse provides the parallel lineage-resolved system.

<i class="fa-solid fa-pills"></i> **Add a genotype-stratified arm to an existing PAH trial.** This is the minimal step toward evidence that is about this disease rather than borrowed from another. The sotatercept super-responder report ([PMID: 42146787](https://pubmed.ncbi.nlm.nih.gov/42146787/)) is a single case and is the kind of signal a stratified arm would either confirm or dispose of.

<i class="fa-solid fa-book-open"></i> **Fix the HPO annotation.** HP:0002092 (Pulmonary arterial hypertension) should be annotated to OMIM:147891, and frequencies should be added from the cohorts published since 2004. A knowledge base built from the current annotation set misses the lethal branch of the disease.

<i class="fa-solid fa-circle-question"></i> **Open question: why is the patella the most sensitive element?** The explanation offered here, that it is a late-ossifying sesamoid, is an inference from developmental timing and has not been tested. A staged conditional Tbx4 knockdown across the ossification window in mouse would test it directly.


## Artifacts

- [OpenScientist final report](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_plot_9.png)
- [OpenScientist report curies](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_report_curies.json)
- [OpenScientist report pairs](Coxopodopatellar_Syndrome-deep-research-openscientist_artifacts/provenance_report_pairs.json)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 62 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 61 |
| On topic | 31 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:18579682` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39552269` *(abstract only)*: "In humans, heterozygous loss-of-function TBX4 mutations cause dominant small patella syndrome (SPS) due to haploinsufficiency."
  - closest text in source: "Loss- and gain-of-function variants have been proposed to cause pediatric PAH and LLDDs, and adult forms of PAH, respectively"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 107 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 59 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `OMIM:147891` - called "ontology.jax.org, retrieved 2026-12-28", "not stated"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MIM:601360` (4 mentions)
- `MGI:102556` (3 mentions)
- `OMIM:147891` (19 mentions), reported as "ontology.jax.org, retrieved 2026-12-28", "not stated"
- `ORPHA:1509` (2 mentions), reported as "Orphanet"
- `ORPHA:93890` (1 mention)
- `DOID:0111382` (1 mention), reported as "DOID"
- `MIM:147891` (1 mention)
- `RGD:1309057` (2 mentions)

### Terms the ontology service could not be reached for

58 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0007841` (4 mentions)
- `HP:0003097` (3 mentions)
- `HP:0002092` (6 mentions)
- `HP:0001763` (4 mentions)
- `HP:0001597` (3 mentions)
- `HP:0000347` (1 mention)
- `HP:0002108` (2 mentions)
- `GO:0005634` (2 mentions)
- `GO:0000981` (1 mention)
- `UBERON:0001275` (2 mentions)
- `UBERON:0000981` (2 mentions)
- `UBERON:0006767` (2 mentions)
- `UBERON:0001269` (2 mentions)
- `UBERON:0001447` (2 mentions)
- `UBERON:0001485` (2 mentions)
- `UBERON:0002048` (2 mentions)
- `CL:0002553` (2 mentions)
- `CL:2000093` (2 mentions)
- `GO:0030324` (1 mention)
- `GO:0060441` (1 mention)
- `GO:0060541` (1 mention)
- `UBERON:0002185` (2 mentions)
- `UBERON:0002012` (2 mentions)
- `CL:1000413` (2 mentions)
- `CL:0000359` (2 mentions)
- `CL:0009089` (2 mentions)
- `UBERON:0002080` (2 mentions)
- `UBERON:0002103` (1 mention)
- `UBERON:0001486` (1 mention)
- `CL:4028006` (1 mention)
- `CL:0000192` (1 mention)
- `CL:0000669` (1 mention)
- `HP:0000006` (2 mentions)
- `NCIT:C16525` (1 mention)
- `NCIT:C80411` (2 mentions)
- `NCIT:C47417` (1 mention)
- `NCIT:C87728` (1 mention)
- `NCIT:C72694` (1 mention)
- `NCIT:C61940` (1 mention)
- `CHEBI:9139` (1 mention)
- `NCIT:C47743` (1 mention)
- `NCIT:C152225` (1 mention)
- `NCIT:C61748` (1 mention)
- `NCIT:C61983` (1 mention)
- `NCIT:C152321` (1 mention)
- `NCIT:C80038` (1 mention)
- `NCIT:C94624` (1 mention)
- `CHEBI:16480` (1 mention)
- `NCIT:C51565` (1 mention)
- `NCIT:C15274` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9606` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:10116` (1 mention)
- `NCBITaxon:7955` (1 mention)
- `NCBITaxon:8364` (1 mention)
- `NCBITaxon:8355` (1 mention)

### Terms whose obsolescence could not be checked

10 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002999` (3 mentions)
- `HP:0002812` (3 mentions)
- `HP:0001852` (2 mentions)
- `HP:0000218` (1 mention)
- `HP:0002107` (1 mention)
- `HP:0001708` (3 mentions)
- `GO:0003700` (1 mention)
- `GO:0035137` (1 mention)
- `GO:0008543` (1 mention)
- `UBERON:0001271` (2 mentions)

40 of 107 terms resolved to a current term; the rest could not be looked up either way.