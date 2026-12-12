---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-12T00:05:16.876623'
end_time: '2026-12-12T00:52:47.677433'
duration_seconds: 2850.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Branchiootic Syndrome 3
  mondo_id: MONDO:0012025
  category: Genetic
  causal_genes: SIX1
  omim_id: OMIM:608389
  synonyms: branchiootic syndrome type 3; SIX1 branchiootic syndrome; branchiootic
    syndrome caused by mutation in SIX1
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
provider_job_id: 28016d75-6a2b-48df-a4cc-982339a5b9ec
provider_job_url: https://www.openscientist.io/job/28016d75-6a2b-48df-a4cc-982339a5b9ec
run_metadata:
  job_id: 28016d75-6a2b-48df-a4cc-982339a5b9ec
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 33
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 21
  quotes_valid: 20
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:15496442
  relevance_assessed: 45
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 131
  verified: 98
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 25
  labels_variant: 5
  not_configured: 32
  not_configured_terms:
  - OMIM:608389
  - Gene:6495
  - OMIM:113650
  - MP:0002989
  - MP:0003068
  - MP:0002135
  - MP:0009142
  - MP:0010506
  - MP:0005333
  - MP:0000221
  - MP:0000217
  - MP:0000195
  - MP:0001325
  - MP:0002574
  - MP:0000689
  - MP:0001120
  - MP:0001711
  - MP:0003231
  - MP:0001614
  - MP:0001785
  - MP:0011100
  - MP:0003984
  - MP:0000428
  - DOID:0061210
  - GARD:0015430
  - MEDGEN:333995
  - MESH:C564248
  - UMLS:C1842124
  - MGI:102780
  - RGD:620906
  - ORPHA:52429
  - ORPHA:107
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Branchiootic Syndrome 3
- **MONDO ID:** MONDO:0012025 (if available)
- **Causal gene(s):** SIX1
- **OMIM:** OMIM:608389
- **Synonyms:** branchiootic syndrome type 3; SIX1 branchiootic syndrome; branchiootic syndrome caused by mutation in SIX1
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Branchiootic Syndrome 3** covering all of the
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

# Branchiootic syndrome 3 (MONDO:0012025, SIX1): a disease characteristics report

## Summary

Branchiootic syndrome 3 is an autosomal dominant congenital malformation syndrome caused by heterozygous variants in **SIX1** (HGNC:10887, OMIM:608389, NCBI Gene:6495, ENSG00000126778). The MONDO record is gene-anchored and settles the ambiguity that the serial number in the name creates: MONDO:0012025 (branchiootic syndrome 3) is defined as "Any branchiootic syndrome in which the cause of the disease is a mutation in the SIX1 gene." Its ontology neighbours are caused by other genes, with MONDO:0011258 (branchiootic syndrome 1) and MONDO:0007236 (branchiootorenal syndrome 1) caused by EYA1 and MONDO:0012575 (branchiootorenal syndrome 2) caused by SIX5, so every statement in this report refers to the SIX1 entity. The clinical picture is hearing loss, branchial cleft cysts and fistulae, preauricular pits and skin tags, and an absence of the renal anomalies that define EYA1-related branchiootorenal syndrome.

Three quantitative results organise the report. First, SIX1 and EYA1 cause overlapping phenotypes by different allelic mechanisms: 8 of 12 (66.7%) pathogenic or likely pathogenic SIX1 small coding variants in ClinVar are missense, against 7 of 142 (4.9%) for EYA1, Fisher exact OR = 38.6 (95% CI 7.6-208.1), p = 4.1e-07, and gnomAD v4 constraint agrees (SIX1 LOEUF 0.687, pLI 0.284; EYA1 LOEUF 0.30, pLI 1.00). All 12 pathogenic SIX1 coding variants with an assigned codon lie inside the EYA1-binding SIX domain (aa 13-130) or the DNA-binding homeodomain (aa 133-192). Second, the renal sparing is a genotype effect: in the 2026 Japanese nationwide cohort, 0 of 14 SIX1 carriers had kidney anomalies (exact binomial p = 2.76e-07 against the ~66% rate reported for the branchiootorenal spectrum, p = 6.8e-03 even against a conservative 30% null), and SIX1 accounted for 17.9% (14/78) of genotyped probands against 66.7% (52/78) for EYA1. Third, the disease is developmental and finished before birth: SIX1 is a nuclear transcription factor whose adult expression is weighted to skeletal muscle (nTPM 111.8) with no adult inner ear or kidney enrichment, and its interaction module is enriched only for transcriptional and morphogenetic categories with no canonical signalling cascade.

The mechanism is dominant-negative. Most SIX1 disease alleles retain EYA1 binding and nuclear localisation but lose DNA binding, so mutant SIX1 sequesters the limiting EYA coactivator away from functional complexes and lowers SIX1-EYA1 transcriptional output at otic and pharyngeal enhancers below the morphogenetic threshold. The kidney escapes because SIX2, not SIX1, is the SIX factor that maintains nephron progenitors, a redundancy with no counterpart in the otic placode. ClinicalTrials.gov registers zero studies for the branchiootic or branchiootorenal spectrum against a validated query, so management is entirely symptomatic: early amplification or cochlear implantation, and complete excision of branchial and preauricular tracts. OMIA contains no SIX1 record, so no naturally occurring animal counterpart exists and all animal evidence comes from engineered or ENU-induced mutants.

---

## Key findings

### <i class="fa-dna"></i> 1. Pathogenic SIX1 coding variants cluster entirely within the two functional domains

ClinVar holds 333 SIX1 records: 176 uncertain significance, 57 likely benign, 25 likely pathogenic, 20 conflicting, 19 pathogenic, 13 benign/likely benign, 12 benign, 5 pathogenic/likely pathogenic, 6 not provided or blank. Variant types across the full set are 275 SNVs, 23 deletions, 12 copy-number gains, 8 copy-number losses, 7 duplications, 4 microsatellites, 2 variations, 1 indel and 1 insertion.

Of the 24 pathogenic or likely pathogenic records, 12 are copy-number events (8 gains or duplications, 4 losses) and 12 are small coding variants: p.Glu19fs, p.Ser76Ter, p.Leu103fs, p.Arg110Gln, p.Arg110Trp, p.Arg113Ter, p.Lys114Glu, p.Trp122Arg, p.Glu125Lys and p.Tyr129Cys, all within the SIX domain (aa 13-130), plus p.Glu133del and p.Asn174Lys within the homeodomain (aa 133-192). Every one of the 12 falls inside a functional domain, against 2 of 4 benign or likely benign variants carrying a codon annotation. Fisher exact OR = infinity, p = 0.050.

The positional signal matters because interpretation, not detection, is the bottleneck for this gene: 176 of 333 records (53%) are variants of uncertain significance. A SIX1 variant outside residues 13-192 currently has no precedent for pathogenicity. The structural rationale is solved, with the 2.0 Å SIX1-EYA2 co-structure providing "a rationale for the effect of BOR syndrome mutations" ([PMID: 23435380](https://pubmed.ncbi.nlm.nih.gov/23435380/)). A further point from the annotation itself: 117 of the 333 records are annotated to the joint trait "Autosomal dominant nonsyndromic hearing loss 23;Branchiootic syndrome 3", 17 to BOS3 alone and 79 as not provided, so the gene produces both a syndromic and a nonsyndromic deafness phenotype from the same allele pool.

{{figure:plot_1.png|caption=ClinVar SIX1 pathogenic and benign variants mapped onto the 284-amino-acid protein. All 12 pathogenic or likely pathogenic coding variants with an assigned codon fall inside the SIX domain (aa 13-130) or the homeodomain (aa 133-192).}}

### <i class="fa-scale-balanced"></i> 2. SIX1 and EYA1 cause overlapping disease through different allelic mechanisms

Among pathogenic small coding variants, 8 of 12 (66.7%) SIX1 alleles are missense against 7 of 142 (4.9%) EYA1 alleles. Fisher exact OR = 38.6, 95% CI 7.6-208.1, p = 4.1e-07. The full EYA1 pathogenic set (n = 191) is dominated by protein-truncating change: 104 truncating, 35 copy-number, 31 splice, 14 other, 7 missense. The full SIX1 set (n = 24) is 12 copy-number, 8 missense, 4 truncating.

Population constraint agrees and is independent of clinical ascertainment.

| Gene | obs/exp LoF | LOEUF | pLI | missense Z |
|---|---|---|---|---|
| SIX1 | 11/26.5 = 0.415 (90% CI 0.261-0.687) | 0.687 | 0.284 | 0.73 |
| EYA1 | 0.20 | 0.30 | 1.00 | 1.54 |
| SIX2 | - | 1.28 | 0.00 | 0.85 |
| SIX5 | - | 0.81 | 0.00 | -1.49 |

gnomAD v4 contains 1,331 SIX1 variants (402 missense, 388 intronic, 220 synonymous, 177 5'UTR, 74 3'UTR, 19 frameshift, 19 stop-gained, 11 splice region), with 43 predicted loss-of-function alleles at a maximum allele frequency of 2.85e-05. Known disease alleles are far rarer: p.Tyr129Cys has AC = 2 of 1,461,880 (AF 1.37e-06), p.Glu133del AC = 2, p.Tyr129LeufsTer25 AC = 1. A gene with 43 pLoF alleles surviving in roughly 807,000 individuals and pLI 0.284 is not being purged for simple haploinsufficiency. The missense alleles must therefore do something worse than halving the dose.

The in vitro work names what that is. In the original BOS3 report, "We demonstrate that all three mutations are crucial for Eya1-Six1 interaction, and the two mutations within the homeodomain region are essential for specific Six1-DNA binding" ([PMID: 15141091](https://pubmed.ncbi.nlm.nih.gov/15141091/)). Systematic characterisation of six BOR mutants found that "only the most N-terminal mutation in SIX1 (V17E) completely abolishes SIX1-EYA complex formation, whereas all of the other mutants are able to form a stable complex with EYA", and that "The remaining five SIX1 mutants are instead all deficient in DNA binding" ([PMID: 19497856](https://pubmed.ncbi.nlm.nih.gov/19497856/)). An independent Korean series replicated this: "All SIX1 variants interacted with the EYA1 wild-type; their complexes were localized in the nucleus except for the p.Leu103Profs*51 variant. All mutants also showed obvious but varying degrees of reduction in DNA binding affinity, leading to a significant decrease in transcriptional activity" ([PMID: 37479820](https://pubmed.ncbi.nlm.nih.gov/37479820/)). A mutant that binds EYA1 but cannot reach DNA is a sink for a limiting coactivator. That is a dominant-negative allele.

{{figure:plot_2.png|caption=Pathogenic variant class distribution in ClinVar. SIX1 pathogenic coding alleles are 66.7% missense (8/12); EYA1 pathogenic coding alleles are 4.9% missense (7/142). Fisher exact OR = 38.6, 95% CI 7.6-208.1, p = 4.1e-07.}}

### <i class="fa-circle-check"></i> 3. The curated BOS3 phenotype is confined to the ear and the head and neck

OMIM:608389 carries 6 curated HPO phenotype terms plus HP:0000006 (Autosomal dominant inheritance): HP:0000407 (Sensorineural hearing impairment), HP:0009796 (Branchial cyst), HP:0004467 (Preauricular pit), HP:0000384 (Preauricular skin tag), HP:0007678 (Lacrimal duct stenosis) and HP:0002710 (Commissural lip pit). All six are ear or head and neck; none is genitourinary.

OMIM:113650 (BOR1, EYA1) carries 38 terms across 9 categories: head and neck 14, ear 10, genitourinary 7, eye 2, and one each for digestive, endocrine, limbs, neoplasm and nervous system. Its 7 genitourinary terms are HP:0000076, HP:0000122, HP:0000110, HP:0000113, HP:0004712, HP:0000799 and HP:0004742. Five of the 6 BOS3 terms are shared with BOR1; HP:0002710 is annotated to BOS3 alone in the release queried.

<i class="fa-triangle-exclamation"></i> The genitourinary contrast taken alone (0/6 versus 7/38) does not reach significance, Fisher p = 0.568, because the BOS3 annotation set is too small to power the test. The renal-sparing conclusion therefore rests on cohort data (finding 8) rather than on annotation counts. What the annotation comparison does establish is the asymmetry in how thoroughly the two entities have been curated, and the clinical corollary reported directly: "The prevalence of major and minor criteria for BOR/BO syndrome was significantly reduced among individuals with SIX1 variants, compared to 15 BOR/BO syndrome families with EYA1 variants" ([PMID: 37479820](https://pubmed.ncbi.nlm.nih.gov/37479820/)).

{{figure:plot_3.png|caption=Organ-system scope of curated HPO annotations. OMIM:608389 (BOS3, SIX1) carries 6 phenotype terms, all ear or head and neck. OMIM:113650 (BOR1, EYA1) carries 38 terms across 9 organ-system categories including 7 genitourinary terms.}}

{{figure:plot_4.png|caption=Re-fetched HPO annotation comparison for BOS3 and BOR1, confirming the 6-term versus 38-term contrast and the five shared terms.}}

### <i class="fa-microscope"></i> 4. SIX1 sits in a 21-node transcriptional module with no signalling-cascade enrichment

A STRING v12 network seeded on SIX1 at confidence ≥0.7 returns 21 nodes: SIX1, SIX2, EYA1, EYA2, EYA3, EYA4, DACH1, TLE5, PAX2, PAX3, PAX7, SALL1, SNAI2, MYOD1, MYOG, MYF5, MYH3, MYH4, MYH7, BMP4, GREM1. Top partners by combined score: EYA1 0.999, EYA2 0.999, SIX2 0.973, PAX2 0.950, DACH1 0.949, EYA3 0.936, EYA4 0.935, MYOG 0.910, MYH3 0.903, SALL1 0.901, PAX3 0.889, BMP4 0.758.

Enriched biological processes are developmental and transcriptional throughout: GO:0045165 (cell fate commitment) n = 10, FDR 7.26e-10; GO:0048729 (tissue morphogenesis) n = 12, FDR 8.06e-10; GO:0009653 (anatomical structure morphogenesis) n = 17, FDR 1.09e-09; GO:0014706 (striated muscle tissue development) n = 10, FDR 1.09e-09; GO:0072088 (nephron epithelium morphogenesis) n = 7, FDR 1.09e-09; GO:0001656 (metanephros development) n = 7, FDR 3.36e-09; GO:0001710 (mesodermal cell fate commitment) n = 5, FDR 3.36e-09; GO:0007517 (muscle organ development) n = 9, FDR 1.78e-08.

Molecular function enrichment is DNA binding plus phosphatase activity, the latter contributed by the EYA proteins: GO:0140793 (histone H2AXY142 phosphatase activity) n = 3, FDR 1.87e-06; GO:0000978 n = 11, FDR 3.88e-06; GO:0000981 n = 11, FDR 1.26e-05; GO:0140110 (transcription regulator activity) n = 12, FDR 2.65e-05; GO:0070888 (E-box binding) n = 4, FDR 1.20e-04; GO:0004721 (phosphoprotein phosphatase activity) n = 5, FDR 2.30e-04; GO:0004725 (protein tyrosine phosphatase activity) n = 4, FDR 7.20e-04. Cellular components: GO:0000785 (chromatin) n = 10, FDR 4.20e-04; GO:0005667 (transcription regulator complex) n = 6, FDR 2.90e-03; GO:0043232 n = 16, FDR 2.90e-03.

<i class="fa-circle-xmark"></i> **Wnt, MAPK, mTOR and PI3K-AKT all fail to reach enrichment significance.** The only significant KEGG pathway is hsa05202 (transcriptional misregulation in cancer) n = 4, FDR 1.40e-02, which reflects SIX1's separate somatic oncology literature rather than the developmental disease. This is a genuine negative result with a mechanistic reading: BOS3 is not a signalling disease with a druggable kinase node. Canonical Wnt sits upstream of the module rather than downstream of it, since "Eya1 and Six1, genes for branchio-oto-renal (BOR) syndrome were down-regulated in the OV of beta-catenin GOF mutants independently of Tbx1" ([PMID: 20503367](https://pubmed.ncbi.nlm.nih.gov/20503367/)), and Foxi3 sits upstream of both, with Six1 and Eya1 not expressed in the ectoderm of Foxi3 mutants so that no otic placode forms ([PMID: 26550799](https://pubmed.ncbi.nlm.nih.gov/26550799/)).

The module is the vertebrate retinal determination network: "Members of one such family, the Six family, form a transcriptional complex with Eya and Dach proteins, and together these proteins make up part of the retinal determination network first identified in Drosophila" ([PMID: 19055944](https://pubmed.ncbi.nlm.nih.gov/19055944/)). The renal GO terms in the enrichment come from SIX2, PAX2 and SALL1 in the network, which is why the module looks renal while the SIX1 phenotype is not.

{{figure:plot_5.png|caption=High-confidence SIX1 interaction network (STRING v12, confidence 0.7, 21 nodes) with functional groupings. EYA1 and EYA2 are the top partners at 0.999. The module is the SIX-EYA-DACH retinal determination network plus PAX, SALL1 and myogenic factors.}}

### <i class="fa-vial"></i> 5. Mouse Six1 shows the dosage sensitivity that dominant human disease requires

The IMPC null allele Six1<em1(IMPC)Mbp> gives 39 significant phenotype calls, 27 heterozygous and 12 homozygous.

| Zygosity | Domain | Calls and statistics |
|---|---|---|
| Het | Kidney | MP:0002989 small kidney, MP:0003068 enlarged kidney, MP:0002135 abnormal kidney morphology (categorical presence/absence calls, reported at p = 0) |
| Het | Sensorimotor gating | MP:0009142 decreased prepulse inhibition, p = 2.98e-08 and p = 2.84e-05 |
| Het | Cardiac | MP:0010506 prolonged RR interval p = 1.91e-10; MP:0005333 decreased heart rate p = 2.44e-07 |
| Het | Haematology, chemistry | MP:0000221 and MP:0000217 leukocyte p = 4.14e-07; MP:0000195 decreased circulating calcium p = 7.22e-06 |
| Het | Eye, behaviour | MP:0001325 abnormal retina morphology p = 1.09e-05; MP:0002574 increased vertical activity p = 3.68e-05 |
| Het | Other morphology | Spleen MP:0000689/0000691/0000692; uterus MP:0001120; placenta MP:0001711/MP:0003231; vessel MP:0001614; edema MP:0001785 |
| Hom | Lethality, morphology | MP:0011100 preweaning lethality with complete penetrance; MP:0003984 embryonic growth retardation; MP:0000428 abnormal craniofacial morphology; placenta, vessel, edema |

Targeted alleles agree. Six1 heterozygous mice show hearing loss arising from middle ear sound transmission failure, and Six1 null inner ear development arrests at the otic vesicle with increased apoptosis and reduced proliferation ([PMID: 12874121](https://pubmed.ncbi.nlm.nih.gov/12874121/)). The ENU homeodomain point allele *catweasel* (E121G) is the closest available model of a human missense disease allele: heterozygotes show mild head-tossing and a posterior crista defect, homozygotes have absent Preyer and righting reflexes, truncated cochlea and semicircular canals and no hair cells, and the allele is presented as a model for branchio-oto-renal syndrome ([PMID: 19389353](https://pubmed.ncbi.nlm.nih.gov/19389353/)).

<i class="fa-triangle-exclamation"></i> The mouse does not reproduce the human renal sparing: Six1 heterozygotes carry three kidney morphology calls while human SIX1 carriers do not have kidney anomalies. This is the main unresolved tension in the evidence base and is treated under limitations.

{{figure:plot_6.png|caption=IMPC Six1 knockout mouse phenotype calls by zygosity and significance. Heterozygotes show kidney morphology calls and decreased prepulse inhibition (p = 2.98e-08); homozygotes show preweaning lethality with complete penetrance and abnormal craniofacial morphology.}}

### <i class="fa-circle-xmark"></i> 6. No clinical trial has ever registered the branchiootic or branchiootorenal spectrum

ClinicalTrials.gov API v2 returned totalCount = 0 for query.cond "branchiootorenal syndrome", "branchio-oto-renal syndrome" and "branchiootic syndrome". The query mechanism was validated in the same call: "cystic fibrosis" returns studies, "hereditary hearing loss" returns 100, and "congenital hearing loss gene therapy" returns 12, including NCT05788536 (DB-OTO), NCT06370351 (SENS-501), NCT07288580 (EHT102) and NCT06722170 (EH002), all targeting OTOF. A free-text search on "SIX1" returned 36 studies, all unrelated string collisions. No natural history study is registered either.

The mechanistic reason the OTOF programmes do not transfer is in finding 9. In OTOF deafness the cochlea is structurally normal and the defect is synaptic, so postnatal AAV delivery restores function in an existing hair cell. In BOS3 the cochlea is truncated and the hair cell field reduced before birth, and SIX1 has no adult inner ear expression to restore.

### <i class="fa-database"></i> 7. MONDO:0012025 is gene-anchored to SIX1, with an ortholog ladder reaching Drosophila

MONDO:0012025 carries the label "branchiootic syndrome 3", the definition "Any branchiootic syndrome in which the cause of the disease is a mutation in the SIX1 gene.", xrefs DOID:0061210, GARD:0015430, MEDGEN:333995, MESH:C564248, OMIM:608389 and UMLS:C1842124, and the parent MONDO:0018878 (branchiootic syndrome). Its nearest neighbours are MONDO:0011258 (branchiootic syndrome 1, EYA1), MONDO:0007360 (branchiootic syndrome 2), MONDO:0007236 (branchiootorenal syndrome 1, EYA1), MONDO:0012575 (branchiootorenal syndrome 2, SIX5), MONDO:0007029 (branchio-oto-renal syndrome) and MONDO:0054581 (Townes-Brocks syndrome 1, SALL1). Four of those six are attributed to a different gene, which is exactly the confusion the identifier resolves.

Orthologs from the Alliance of Genome Resources: *Mus musculus* Six1 (MGI:102780, NCBITaxon:10090), *Rattus norvegicus* Six1 (RGD:620906, NCBITaxon:10116), *Danio rerio* six1a and six1b (NCBITaxon:7955), *Xenopus tropicalis* six1 (NCBITaxon:8364), *Xenopus laevis* six1.L and six1.S (NCBITaxon:8355), *Drosophila melanogaster sine oculis* (FB:FBgn0003460, NCBITaxon:7227) and *Caenorhabditis elegans* ceh-33 and ceh-34 (NCBITaxon:6239). Human SIX1 is NCBI Gene:6495 (NCBITaxon:9606).

### <i class="fa-chart-column"></i> 8. SIX1 explains about 18% of the spectrum and its carriers are specifically spared renal disease

The 2026 Japanese nationwide series covered 169 branchiootorenal patients in 129 families, with 78 probands genotyped: EYA1 66.7% (52/78, 95% CI 0.551-0.769), SIX1 17.9% (14/78, 95% CI 0.102-0.283), unexplained 15.4% (12/78). The report states directly that "In all, 66.7% of BOR patients carried EYA1 variants, whereas 17.9% carried SIX1 variants" and that "patients with SIX1 variants had no kidney anomalies and fewer middle ear anomalies" ([PMID: 41842599](https://pubmed.ncbi.nlm.nih.gov/41842599/)).

Zero renal anomalies in 14 carriers is a strong result under an exact one-sided binomial test: p = 2.76e-07 against p0 = 0.66 (the spectrum-wide rate implied by the EYA1-dominated cohort), p = 6.10e-05 against p0 = 0.50, and p = 6.78e-03 even against a deliberately conservative p0 = 0.30.

Combining with prevalence: "The prevalence of BOR syndrome is 1/40,000 in Western countries, and nationwide surveillance in 2009-2010 identified approximately 250 BOR patients in Japan" ([PMID: 24730701](https://pubmed.ncbi.nlm.nih.gov/24730701/)). Applying the 17.9% SIX1 share gives a derived BOS3 prevalence of **0.45 per 100,000, roughly 1 in 223,000**.

Orphanet cross-references for the two entities:

| Entity | ORPHA | ICD-10 | ICD-11 | MeSH | OMIM | UMLS |
|---|---|---|---|---|---|---|
| Branchiootic syndrome (parent of BOS3) | ORPHA:52429 | Q87.0 | LD2F.1Y | C537104 | 120502, 602588, 608389 | C4273131 |
| BOR syndrome | ORPHA:107 | Q87.8 | LD2F.1Y | D019280 | 113650, 610896 | C0265234 |

{{figure:plot_7.png|caption=SIX1 share of the branchiootorenal spectrum and the renal-sparing test. SIX1 accounts for 17.9% of genotyped probands (14/78) against 66.7% for EYA1, and 0 of 14 SIX1 carriers had kidney anomalies, exact binomial p = 2.76e-07 against a 66% null.}}

### <i class="fa-chart-line"></i> 9. SIX1 is a nuclear transcription factor with no adult inner ear or kidney expression

Human Protein Atlas (ENSG00000126778): RNA tissue specificity "Tissue enhanced", distribution "Detected in many", tissue-specific nTPM skeletal muscle 111.8, salivary gland 48.1, parathyroid gland 45.0, tongue 43.2. Subcellular location: nucleoplasm and nucleoli. Protein classes include transcription factors and human disease related genes. Single-cell specificity: "Low cell type specificity".

<i class="fa-lightbulb"></i> The absence of adult cochlear and renal enrichment is the strongest single argument that BOS3 is a completed developmental lesion with no postnatal maintenance component. There is no SIX1-dependent adult function in the ear or kidney whose failure could drive progression, and no adult expression for a replacement therapy to restore.

### <i class="fa-circle-xmark"></i> 10. No naturally occurring SIX1 disease exists in any non-human species

An NCBI query against OMIA returned no SIX1 record (count None, empty idlist). PubMed searches for "branchial OMIA" and "six1 cattle deafness" each returned 0 results. All animal evidence for this disease comes from engineered knockouts (IMPC, targeted alleles) or ENU-induced point mutants (*catweasel*). There is consequently no spontaneous veterinary model, no breed predisposition and no comparative natural pathology to draw on.

{{figure:plot_8.png|caption=OMIA natural-disease check plus consolidated evidence. Left: SIX1 versus EYA1 pathogenic variant class (66.7% versus 4.9% missense, OR 38.6). Centre: all 12 pathogenic SIX1 coding variants on the 284-amino-acid protein with the SIX domain (13-130) and homeodomain (133-192) shaded. Right: gnomAD v4 constraint (LOEUF and missense Z) for SIX1, EYA1, SIX2 and SIX5.}}

---

## Mechanistic model

### The causal chain

1. A heterozygous **SIX1** variant arises in the germline, most often a missense substitution in the SIX domain (aa 13-130) or the homeodomain (aa 133-192), less often a whole-gene deletion or duplication. *Demonstrated: 12 of 12 pathogenic ClinVar coding variants with an assigned codon fall in these domains.*
2. The mutant protein is translated, folds and enters the nucleus, where it still binds the EYA1 coactivator but binds MEF3 DNA motifs with reduced affinity. This **leads to** a protein that occupies EYA1 without delivering it to target enhancers. *Demonstrated in vitro: five of six BOR mutants form stable complexes with EYA yet are deficient in DNA binding ([PMID: 19497856](https://pubmed.ncbi.nlm.nih.gov/19497856/)); all tested Korean variants interacted with wild-type EYA1 and localised to the nucleus while showing reduced DNA binding affinity and transcriptional activity ([PMID: 37479820](https://pubmed.ncbi.nlm.nih.gov/37479820/)).*
3. Sequestration of a limiting pool of EYA1 **results in** SIX1-EYA1 transcriptional output at target enhancers falling below the level that one wild-type allele alone would deliver. **This step is inferred**, since the stoichiometry has not been measured in patient tissue. The supporting arguments are the missense enrichment (OR 38.6, p = 4.1e-07), the weak loss-of-function constraint (pLI 0.284, 43 pLoF alleles in gnomAD), and the retained EYA1 binding of the mutants.
   - **Branch A, truncating and copy-number alleles.** Four of 12 coding pathogenic alleles are frameshift or nonsense and 12 of 24 pathogenic records are copy-number events. These **lead to** the same endpoint by simple haploinsufficiency or dosage excess, without the sequestration step. Duplication is causal as well as deletion: "We propose that the increased dosage of SIX1, SIX6, or OTX2 may be responsible for the BOR and OAVS-like features in this family" ([PMID: 18666230](https://pubmed.ncbi.nlm.nih.gov/18666230/)). *The convergence of the two routes on one phenotype is inferred from their shared clinical presentation.*
4. Reduced SIX1-EYA1 output at chromatin **results in** failure to activate SIX1-dependent enhancers in embryonic structures where SIX1 acts without a redundant paralogue. *Demonstrated in mouse: Six1 "pre-occupies enhancers of cell-type-specific regulators and effectors before their expression" ([PMID: 31956913](https://pubmed.ncbi.nlm.nih.gov/31956913/)); Brg1-based SWI/SNF binds two of three distal Sox2 enhancers occupied by Six1, dependent on Eya1-Six1 activity ([PMID: 33723076](https://pubmed.ncbi.nlm.nih.gov/33723076/)).*

The chain then branches by tissue.

5. **Branch 1, otic lineage.** Loss of SIX1-EYA1 enhancer activation in the otic placode and vesicle **leads to** failure to induce and maintain Sox2 in proneurosensory progenitors, which **results in** loss of neurosensory identity, reduced proliferation and increased apoptosis in the otic ectoderm, which **results in** a truncated cochlear duct, deficient semicircular canals and a reduced or absent hair cell field. *Demonstrated: ablation of Brg1 or of Eya1/Six1 causes loss of Sox2 and lack of neurosensory identity, "leading to abnormal apoptosis within the otic ectoderm" ([PMID: 33723076](https://pubmed.ncbi.nlm.nih.gov/33723076/)); Six1 deletion before terminal differentiation gives "formation of only a few hair cells and defective patterning of the sensory epithelium" ([PMID: 28892484](https://pubmed.ncbi.nlm.nih.gov/28892484/)); the homeodomain catweasel allele gives no hair cells in homozygotes ([PMID: 19389353](https://pubmed.ncbi.nlm.nih.gov/19389353/)).* The transcriptional step is also demonstrated: Eya1/Six1 coexpression induces hair cell fate by activating Atoh1 "via direct binding to the conserved Sox- and Six-binding sites in Atoh1 enhancers" ([PMID: 22340499](https://pubmed.ncbi.nlm.nih.gov/22340499/)). Clinical endpoint: **sensorineural hearing impairment (HP:0000407)**.
6. **Branch 2, pharyngeal arches.** Reduced SIX1-EYA1 activity in second pharyngeal cleft and pouch ectoderm, endoderm and neural-crest-derived arch mesenchyme **leads to** incomplete obliteration of the cervical sinus, which **results in** a persistent epithelial tract presenting as a **branchial cyst (HP:0009796)** or lateral cervical fistula, and failure of normal periauricular fusion, which **results in** **preauricular pits (HP:0004467)** and **skin tags (HP:0000384)**. *The arch-level dependency is demonstrated through the EYA1 side of the module: in Eya1 knockouts "Six1 expression is markedly reduced in the arch mesenchyme, pouch endoderm and surface ectoderm in the pharyngeal region", with increased cell death in the surface ectoderm ([PMID: 12070080](https://pubmed.ncbi.nlm.nih.gov/12070080/)). The step from reduced SIX1 dosage to the human branchial fistula is inferred, since no SIX1 patient tissue has been examined at the relevant stage.*
7. **Branch 3, middle ear.** Reduced SIX1 dosage **leads to** ossicular and middle ear malformation, which **results in** a conductive component superimposed on the sensorineural loss, giving the mixed-type hearing loss recorded in 95% of the spectrum ([PMID: 33624842](https://pubmed.ncbi.nlm.nih.gov/33624842/)). *Demonstrated in mouse: Six1 heterozygotes have hearing loss arising from middle ear sound transmission failure ([PMID: 12874121](https://pubmed.ncbi.nlm.nih.gov/12874121/)).* Human SIX1 carriers have fewer middle ear anomalies than EYA1 carriers ([PMID: 41842599](https://pubmed.ncbi.nlm.nih.gov/41842599/)).
8. **Branch 4, kidney, normally not taken.** In the metanephric mesenchyme SIX2 rather than SIX1 maintains nephron progenitors, so a 50% reduction in functional SIX1 **does not** cross the threshold for renal maldevelopment. The buffering is paralogue-specific and one-directional: "Surprisingly, forced expression of Six1 failed to rescue Six2-deficient kidney phenotype" ([PMID: 35178390](https://pubmed.ncbi.nlm.nih.gov/35178390/)). EYA1 has no such buffer because it is the obligate coactivator for all SIX factors including SIX2, which is why EYA1 disease hits ear and kidney together. *The human endpoint is demonstrated (0/14 carriers, p = 2.76e-07); the SIX2-redundancy explanation is inferred from mouse genetics, and the branch is not fully closed, since IMPC Six1 heterozygotes do show kidney morphology calls.*
9. The malformations are complete by the end of organogenesis. Because SIX1 has no adult inner ear or kidney expression, no SIX1-dependent maintenance function exists to fail postnatally. This **results in** a stable, non-degenerative adult phenotype that is the fixed residue of the embryonic event.

```dot
digraph bos3 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "SIX1 missense\nin SIX domain or\nhomeodomain" -> "Mutant SIX1 binds\nEYA1 but not DNA";
  "SIX1 truncating\nor CNV" -> "Reduced SIX1\ngene dosage";
  "Mutant SIX1 binds\nEYA1 but not DNA" -> "EYA1 sequestered\nfrom enhancers" [style=dashed];
  "EYA1 sequestered\nfrom enhancers" -> "Reduced SIX1-EYA1\noutput at chromatin";
  "Reduced SIX1\ngene dosage" -> "Reduced SIX1-EYA1\noutput at chromatin";
  "Reduced SIX1-EYA1\noutput at chromatin" -> "Otic placode:\nSox2 and Atoh1 fail";
  "Reduced SIX1-EYA1\noutput at chromatin" -> "2nd pharyngeal cleft:\ncervical sinus persists" [style=dashed];
  "Reduced SIX1-EYA1\noutput at chromatin" -> "Middle ear:\nossicular malformation";
  "Reduced SIX1-EYA1\noutput at chromatin" -> "Metanephric mesenchyme:\nbuffered by SIX2" [style=dashed];
  "Otic placode:\nSox2 and Atoh1 fail" -> "Truncated cochlea,\nfew or no hair cells";
  "Truncated cochlea,\nfew or no hair cells" -> "Sensorineural hearing loss\nHP:0000407";
  "2nd pharyngeal cleft:\ncervical sinus persists" -> "Branchial cyst or fistula\nHP:0009796";
  "2nd pharyngeal cleft:\ncervical sinus persists" -> "Preauricular pit\nHP:0004467";
  "Middle ear:\nossicular malformation" -> "Conductive component:\nmixed hearing loss";
  "Metanephric mesenchyme:\nbuffered by SIX2" -> "No renal anomaly\n0 of 14 carriers" [style=dashed];
}
```

### What the model explains and what it predicts

The model accounts for four observations at once. It explains why SIX1 disease alleles are missense while EYA1 disease alleles are truncating, because a dominant-negative needs an intact protein and a haploinsufficient gene does not. It explains why SIX1 is less constrained than EYA1 in gnomAD, because loss of one SIX1 copy is tolerated while a poisoned copy is not. It explains why the kidney is spared in SIX1 but not EYA1, because SIX2 buffers the SIX function and nothing buffers the EYA function. It explains why the disease is static, because SIX1 is a placodal patterning factor without an adult inner ear role.

It makes testable predictions. A SIX1 whole-gene deletion carrier should be clinically milder than a SIX domain missense carrier at matched age, because only the latter poisons the remaining wild-type complex. A knock-in mouse carrying p.Tyr129Cys should be more severely affected than a Six1 null heterozygote. And supplying excess wild-type SIX1 should partly rescue a missense allele by competing the mutant out of the EYA1 pool, whereas it would do nothing extra for a null.

### Anatomy, timing and cells affected

| Level | Terms |
|---|---|
| Embryonic origin | UBERON:0003069 (otic placode), UBERON:0003051 (ear vesicle), UBERON:0003243 (2nd arch), UBERON:0003249 (pharyngeal cleft), UBERON:0009477 (pharyngeal pouch) |
| Organ | UBERON:0001844 (cochlea), UBERON:0002496 (semicircular canal), UBERON:0001756 (middle ear), UBERON:0005026 (auditory ossicle), UBERON:0001687 (auditory meatus), UBERON:0001757 (pinna), UBERON:0002227 (nasolacrimal duct), UBERON:0000395 (lip) |
| Cell | CL:0000855 (sensory hair cell), CL:0000589 (cochlear inner hair cell), CL:0000601 (cochlear outer hair cell), CL:0011113 (spiral ganglion neuron), CL:0000008 (migratory cranial neural crest cell), CL:0000114 (surface ectodermal cell) |
| Subcellular | GO:0005634 (nucleus), GO:0000785 (chromatin), GO:0005667 (transcription regulator complex) |
| Critical window | Otic placode induction through vesicle patterning and pharyngeal remodelling: mouse E8.5-E12.5, human weeks 4-8 |

<i class="fa-triangle-exclamation"></i> No Cell Ontology term exists for "otic placode cell" or "nephron progenitor cell" in the release queried, so those populations are named in text without a CURIE rather than assigned a guessed identifier.

The cell-level failures are apoptosis (GO:0006915) and reduced proliferation (GO:0008283). In Eya1 or Six1 mutants, epibranchial progenitors "fail to activate their normal differentiation program resulting in abnormal apoptosis of the progenitor cells" ([PMID: 15496442](https://pubmed.ncbi.nlm.nih.gov/15496442/)).

<i class="fa-circle-xmark"></i> BOS3 involves no enzyme deficiency, ion channel defect, metabolic derangement, autoimmunity, oxidative injury or fibrosis. No CHEBI-codable chemical entity is implicated. No environmental exposure, infection, lifestyle factor or gene-environment interaction has been associated with the disease. No epigenetic signature or imprinting effect is reported.

### Clinical profile derived from the model

| Feature | HPO term | Onset | Course |
|---|---|---|---|
| Sensorineural hearing impairment | HP:0000407 | Congenital | Stable; profound severity over-represented in SIX1 |
| Conductive component (mixed loss) | HP:0000405, HP:0000410 | Congenital | Stable, worsened transiently by middle ear effusion |
| Branchial cyst or fistula | HP:0009796 | Congenital, may present on infection | Stable; recurrent discharge until excised |
| Preauricular pit | HP:0004467 | Congenital | Stable |
| Preauricular skin tag | HP:0000384 | Congenital | Stable |
| Lacrimal duct stenosis | HP:0007678 | Congenital | Stable |
| Commissural lip pit | HP:0002710 | Congenital | Stable |
| Renal anomaly | HP:0000110, HP:0000122, HP:0000076 and others | Absent in SIX1 | Not applicable |

Hearing loss across the spectrum is present in 95% of patients and is "usually bilateral and mixed-type", differing by gene, with profound sensorineural loss more prevalent in SIX1 carriers and periauricular anomalies "more common and more severe in EYA1" ([PMID: 33624842](https://pubmed.ncbi.nlm.nih.gov/33624842/)). Expressivity is highly variable, with "high phenotypic variability between and within BOR families" ([PMID: 22447252](https://pubmed.ncbi.nlm.nih.gov/22447252/)), so a carrier parent with a single preauricular pit can have a severely affected child. Life expectancy is normal, which is the main prognostic difference from EYA1-related disease where bilateral renal agenesis can be lethal.

**Diagnosis** uses the branchiootorenal major and minor criteria plus molecular testing. Sequencing alone is insufficient for SIX1: 12 of 24 pathogenic records are copy-number events, so chromosomal microarray (NCIT:C18084, NCIT:C198497) or read-depth CNV calling must accompany panel or exome testing (NCIT:C15709, NCIT:C101295). Expected yields in the hearing loss setting: ~47% pooled for bilateral loss and ~5% for unilateral ([PMID: 42073420](https://pubmed.ncbi.nlm.nih.gov/42073420/)), 44% in 474 probands ([PMID: 37473993](https://pubmed.ncbi.nlm.nih.gov/37473993/)), "48% (50/105)" in children ([PMID: 38224868](https://pubmed.ncbi.nlm.nih.gov/38224868/)) and 48.3% (1620/3353) in a tiered Han Chinese strategy ([PMID: 41833579](https://pubmed.ncbi.nlm.nih.gov/41833579/)). Audiology uses ABR (NCIT:C184949), otoacoustic emissions (NCIT:C198234, NCIT:C184946, NCIT:C184951) and tympanometry (NCIT:C88505), with behavioural testing in young children (NCIT:C198352, NCIT:C198349). Imaging uses temporal bone CT (NCIT:C17204) and MRI (NCIT:C16809), plus one renal ultrasound (NCIT:C159885) at diagnosis. <i class="fa-circle-xmark"></i> There is no biochemical biomarker, no diagnostic histopathology finding and no role for karyotyping, mitochondrial testing or repeat expansion testing.

The differential includes BOR1 (EYA1, renal involvement present), BOR2 (SIX5), DFNA23 (same gene, no branchial features), isolated preauricular fistula ([PMID: 31163564](https://pubmed.ncbi.nlm.nih.gov/31163564/)), isolated branchial cleft anomaly ([PMID: 30251021](https://pubmed.ncbi.nlm.nih.gov/30251021/)), oculoauriculovertebral spectrum, microtia with associated anomalies ([PMID: 30396412](https://pubmed.ncbi.nlm.nih.gov/30396412/)) and SALL1-related "Townes-Brocks branchio-oto-renal-like (TBS BOR-like) syndrome", which in a 14-family Japanese cohort showed dysplastic ears in 45%, hearing loss in 40%, digital anomalies in 40% and anorectal malformation in 25% ([PMID: 40658219](https://pubmed.ncbi.nlm.nih.gov/40658219/)).

**Treatment** is entirely symptomatic: hearing aids (NCIT:C183182), bone-anchored devices (NCIT:C185117), cochlear implantation (NCIT:C157820, revision NCIT:C219863), speech therapy (NCIT:C19177), complete excision of branchial and preauricular tracts (NCIT:C15232 on lesions NCIT:C2908 and NCIT:C3045), myringotomy with or without tubes (NCIT:C70905, NCIT:C70906), antibiotics for infected tracts (NCIT:C15620), and genetic counselling (NCIT:C15240). In 1,024 implanted children, 45 were syndromic including 3 with branchiootorenal syndrome, 20% had inner ear malformations with 6 perilymph gushers, and outcomes were "similar to non-syndromic cases" ([PMID: 39210075](https://pubmed.ncbi.nlm.nih.gov/39210075/)). For branchial tracts, "complete excision is essential for good prognosis" ([PMID: 30251021](https://pubmed.ncbi.nlm.nih.gov/30251021/)). <i class="fa-triangle-exclamation"></i> No NCIT term matched tympanoplasty, stapedectomy, ossiculoplasty, fistulectomy, pure tone audiometry, otoscopy, newborn hearing screening, prenatal diagnosis or preimplantation genetic testing, so those are named without a CURIE.

**Prevention** is reproductive and secondary only: counselling for a 50% recurrence risk, prenatal or preimplantation testing once the familial variant is known, universal newborn hearing screening, and cascade examination and audiometry of first-degree relatives. Molecular diagnosis itself "permits the early identification of clinically-unrecognized hearing loss syndromes" ([PMID: 34440452](https://pubmed.ncbi.nlm.nih.gov/34440452/)). <i class="fa-circle-xmark"></i> No immunisation, behavioural, environmental or prophylactic intervention applies.

---

## Evidence base

| PMID | Contribution | Relation to findings |
|---|---|---|
| [15141091](https://pubmed.ncbi.nlm.nih.gov/15141091/) | Original SIX1-BOS3 report: "all three mutations are crucial for Eya1-Six1 interaction, and the two mutations within the homeodomain region are essential for specific Six1-DNA binding" | Supports findings 1 and 2 |
| [19497856](https://pubmed.ncbi.nlm.nih.gov/19497856/) | Six BOR mutants: only V17E abolishes EYA complex formation; "The remaining five SIX1 mutants are instead all deficient in DNA binding" | Biochemical basis of the dominant-negative mechanism |
| [37479820](https://pubmed.ncbi.nlm.nih.gov/37479820/) | Korean families: all variants bound wild-type EYA1 and localised to the nucleus with reduced DNA binding and transcriptional activity; SIX1 individuals met significantly fewer BOR/BO criteria than 15 EYA1 families | Independent replication of mechanism and of the narrower SIX1 phenotype |
| [23435380](https://pubmed.ncbi.nlm.nih.gov/23435380/) | 2.0 Å SIX1-EYA2 structure "provides a rationale for the effect of BOR syndrome mutations" | Structural basis for the domain clustering |
| [41842599](https://pubmed.ncbi.nlm.nih.gov/41842599/) | Japanese nationwide cohort: "66.7% of BOR patients carried EYA1 variants, whereas 17.9% carried SIX1 variants"; "patients with SIX1 variants had no kidney anomalies and fewer middle ear anomalies" | Primary human evidence for finding 8 |
| [33624842](https://pubmed.ncbi.nlm.nih.gov/33624842/) | Meta-analysis, 40 publications, 295 patients: "HL was diagnosed in 95%, usually bilateral and mixed-type"; "Especially periauricular anomalies were more common and more severe in EYA1" | Phenotype frequencies and SIX1/EYA1 asymmetry |
| [35178390](https://pubmed.ncbi.nlm.nih.gov/35178390/) | "Surprisingly, forced expression of Six1 failed to rescue Six2-deficient kidney phenotype" | Developmental basis of renal sparing |
| [24730701](https://pubmed.ncbi.nlm.nih.gov/24730701/) | "The prevalence of BOR syndrome is 1/40,000 in Western countries, and nationwide surveillance in 2009-2010 identified approximately 250 BOR patients in Japan" | Baseline for the derived prevalence |
| [12874121](https://pubmed.ncbi.nlm.nih.gov/12874121/) | Six1 knockout: heterozygous hearing loss from middle ear transmission failure; null arrests at the otic vesicle with increased apoptosis | Mouse dosage sensitivity |
| [19389353](https://pubmed.ncbi.nlm.nih.gov/19389353/) | *catweasel* ENU homeodomain allele presented as a model for branchio-oto-renal syndrome | Only point-mutation mouse model of the missense mechanism |
| [28892484](https://pubmed.ncbi.nlm.nih.gov/28892484/) | Six1 deletion gives "only a few hair cells and defective patterning of the sensory epithelium" | Branch 1 of the causal chain |
| [22340499](https://pubmed.ncbi.nlm.nih.gov/22340499/) | Eya1/Six1 induce hair cell fate by activating Atoh1 "via direct binding to the conserved Sox- and Six-binding sites in Atoh1 enhancers" | Transcriptional step in branch 1 |
| [33723076](https://pubmed.ncbi.nlm.nih.gov/33723076/) | Brg1 SWI/SNF binds Six1-occupied Sox2 enhancers dependent on Eya1-Six1 activity; loss causes "abnormal apoptosis within the otic ectoderm" | Chromatin step in the chain |
| [31956913](https://pubmed.ncbi.nlm.nih.gov/31956913/) | "Six1 pre-occupies enhancers of cell-type-specific regulators and effectors before their expression" | SIX1 acts at cis-regulatory elements |
| [15496442](https://pubmed.ncbi.nlm.nih.gov/15496442/) | Progenitors "fail to activate their normal differentiation program resulting in abnormal apoptosis of the progenitor cells" | Cellular mechanism |
| [12070080](https://pubmed.ncbi.nlm.nih.gov/12070080/) | Eya1 nulls: "Six1 expression is markedly reduced in the arch mesenchyme, pouch endoderm and surface ectoderm in the pharyngeal region" | Branch 2, pharyngeal arch dependency |
| [16916509](https://pubmed.ncbi.nlm.nih.gov/16916509/) | "Our data strongly suggest that Pax2 interacts with Eya1 during inner ear morphogenesis" | The PAX2 arm of the module (STRING 0.950) |
| [20503367](https://pubmed.ncbi.nlm.nih.gov/20503367/) | "Eya1 and Six1, genes for branchio-oto-renal (BOR) syndrome were down-regulated in the OV of beta-catenin GOF mutants independently of Tbx1" | Places Wnt upstream, supporting the negative in finding 4 |
| [26550799](https://pubmed.ncbi.nlm.nih.gov/26550799/) | In Foxi3 mutants "Six1 and Eya1-are not expressed in the ectoderm" | Upstream boundary of the chain |
| [19055944](https://pubmed.ncbi.nlm.nih.gov/19055944/) | "the Six family, form a transcriptional complex with Eya and Dach proteins ... part of the retinal determination network first identified in Drosophila" | Identifies the STRING module |
| [18666230](https://pubmed.ncbi.nlm.nih.gov/18666230/) | "increased dosage of SIX1, SIX6, or OTX2 may be responsible for the BOR and OAVS-like features" | Duplication as well as deletion is causal |
| [22447252](https://pubmed.ncbi.nlm.nih.gov/22447252/) | 12 East Asian families: two novel EYA1 variants, "No SIX1 and SIX5 mutations were detected"; "high phenotypic variability between and within BOR families" | Variable expressivity; an underpowered negative |
| [17238186](https://pubmed.ncbi.nlm.nih.gov/17238186/) | "over 60% of BOR syndrome patients do not have known mutations in EYA1 and relatively little is known about mutations to SIX1" | States the gap this investigation addresses |
| [42073420](https://pubmed.ncbi.nlm.nih.gov/42073420/) | "pooled diagnostic yield for bilateral hearing loss was ~47%, while unilateral cases demonstrated a yield of only ~5%" | Diagnostic expectations |
| [37473993](https://pubmed.ncbi.nlm.nih.gov/37473993/) | 474 probands, 44% yield | Panel performance |
| [38224868](https://pubmed.ncbi.nlm.nih.gov/38224868/) | "48% (50/105) of patients were genetically diagnosed" | Corroborating yield, 40% syndromic |
| [41833579](https://pubmed.ncbi.nlm.nih.gov/41833579/) | "overall diagnostic yield of 48.3% (1620/3353)" | Large-scale confirmation |
| [41367487](https://pubmed.ncbi.nlm.nih.gov/41367487/) | Genome sequencing "captures both SNVs and CNVs missed by ES and targeted testing" | Relevant because half the pathogenic SIX1 records are CNVs |
| [36672845](https://pubmed.ncbi.nlm.nih.gov/36672845/) | Recommends "regular re-evaluation of hearing loss patients with presumably genetic etiology after negative molecular diagnostics" | Reanalysis policy |
| [34593925](https://pubmed.ncbi.nlm.nih.gov/34593925/) | Automated prioritisation "outperformed human accuracy, especially at discovering causative variants of rare syndromic deafness" | Tooling for a gene with 53% VUS |
| [34440452](https://pubmed.ncbi.nlm.nih.gov/34440452/) | Exome "permits the early identification of clinically-unrecognized hearing loss syndromes" | Route by which a BOS3 child labelled nonsyndromic is reclassified |
| [39210075](https://pubmed.ncbi.nlm.nih.gov/39210075/) | 45 syndromic implanted children including 3 with BOR; outcomes "similar to non-syndromic cases"; "All children with congenital hearing loss should undergo pediatric, cardiologic, ophthalmologic and nephrologic examination" | Implant prognosis and surgical risk |
| [30251021](https://pubmed.ncbi.nlm.nih.gov/30251021/) | "Complete excision is essential for good prognosis"; advises checking for BOR syndrome in branchial cleft anomaly with auricular deformity or family history | Surgical management and case finding |
| [31163564](https://pubmed.ncbi.nlm.nih.gov/31163564/) | Preauricular fistula surgery during acute infection does not increase recurrence | Periauricular management |
| [22901925](https://pubmed.ncbi.nlm.nih.gov/22901925/) | 6-year-old with bilateral discharging neck swellings, MRI-confirmed bilateral second branchial cleft fistulae, uneventful bilateral excision | Clinical presentation and laterality |
| [30396412](https://pubmed.ncbi.nlm.nih.gov/30396412/) | "Microtia is a malformation of the ear that is associated with other craniofacial or systemic anomalies in 50% of cases" | Differential diagnosis context |
| [40658219](https://pubmed.ncbi.nlm.nih.gov/40658219/) | SALL1 cohort, 14 families, four with "TBS BOR-like" syndrome; dysplastic ears 45%, hearing loss 40% | The most important differential |
| [29257230](https://pubmed.ncbi.nlm.nih.gov/29257230/) | Proposes "a digenic inheritance model involving EYA1 and GLI3, where the effect of the GLI3 variant observed here only emerges in the background of the EYA1 defect" | The only modifier hypothesis in the spectrum, and it concerns EYA1 |
| [40060658](https://pubmed.ncbi.nlm.nih.gov/40060658/) | Inducible virus-free Six1/Atoh1/Pou4f3/Gfi1 iPS system, "~19-fold greater conversion to a hair cell fate in half the time" | SIX1 as a reprogramming tool |
| [38810137](https://pubmed.ncbi.nlm.nih.gov/38810137/) | AAV Gfi1/Pou4f3/Atoh1/Six1 produce induced inner hair cells with "similar electrophysiological characteristics to those of native inner HCs" | Regeneration proof of principle |
| [38103445](https://pubmed.ncbi.nlm.nih.gov/38103445/) | Four-factor transfer in deafened mature guinea pig flat epithelium gave significantly more induced hair cells than controls | Regeneration in a severe-lesion mature model |
| [23766537](https://pubmed.ncbi.nlm.nih.gov/23766537/) | Six-factor pool (SIX1, SIX2, OSR1, EYA1, HOXA11, SNAI2) reprogrammes HK2 cells toward nephron progenitors | Functional confirmation of the module's renal arm |
| [30827514](https://pubmed.ncbi.nlm.nih.gov/30827514/) | Three-factor piggyBac (SNAI2, EYA1, SIX1) cells "integrated into developing nephron structures in vitro and in vivo" | SIX1 can induce renal progenitor identity even though SIX2 maintains it |
| [40371963](https://pubmed.ncbi.nlm.nih.gov/40371963/) | South African families with branchiootorenal syndrome, EYA1 | Geographic distribution |
| [42233699](https://pubmed.ncbi.nlm.nih.gov/42233699/) | Brazilian cohort, 99 probands, branchiootorenal among syndromic diagnoses | Geographic distribution |

**Papers that qualify or challenge the findings.** [PMID: 22447252](https://pubmed.ncbi.nlm.nih.gov/22447252/) found no SIX1 variants in 12 East Asian branchiootorenal families and asked whether SIX1 contributes in East Asian populations at all; the larger Japanese nationwide series ([PMID: 41842599](https://pubmed.ncbi.nlm.nih.gov/41842599/)) answered that it does, at 17.9%, so the earlier result is a power problem rather than a population difference. [PMID: 35178390](https://pubmed.ncbi.nlm.nih.gov/35178390/) qualifies the redundancy argument: Six1 and Six2 are not interchangeable in either direction, so SIX2 covers the nephron progenitor function without the two proteins being equivalent. [PMID: 30827514](https://pubmed.ncbi.nlm.nih.gov/30827514/) and [PMID: 23766537](https://pubmed.ncbi.nlm.nih.gov/23766537/) show SIX1 is sufficient to help induce a nephron progenitor state in vitro, which sits awkwardly beside the claim that SIX1 is dispensable in the human kidney and suggests the sparing is about redundancy in vivo rather than about SIX1 being renally inert.

<i class="fa-triangle-exclamation"></i> Two citation snippets recorded during the investigation (from [PMID: 12874121](https://pubmed.ncbi.nlm.nih.gov/12874121/) and [PMID: 33624842](https://pubmed.ncbi.nlm.nih.gov/33624842/)) failed verbatim validation against the stored abstracts. The underlying claims (hearing loss in Six1 heterozygotes; profound sensorineural loss over-represented in SIX1 carriers) are stated in this report as paraphrase rather than as quoted text.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The renal-sparing statistic rests on 14 patients.** Zero events in 14 carriers gives p = 2.76e-07 against a 66% null, but the upper 95% bound on the true renal anomaly rate in SIX1 carriers is about 23%. "No kidney anomalies" should be read as "substantially lower than EYA1", not "never". The result also comes from a single Japanese cohort and has not been replicated at comparable size in a European or admixed population.

<i class="fa-triangle-exclamation"></i> **The dominant-negative mechanism is inferred, not measured.** The support is a variant-class contrast, a constraint contrast and in vitro binding assays. No experiment has measured EYA1 sequestration by a mutant SIX1 at physiological stoichiometry in a cell expressing both alleles, and no mouse carries a human BOS3 missense allele as a knock-in.

<i class="fa-triangle-exclamation"></i> **ClinVar is not an unbiased variant sample.** Pathogenic SIX1 variants come from patients sequenced because they had a branchiootic phenotype, so the missense enrichment partly reflects ascertainment. The gnomAD constraint comparison is independent of this and points the same way, which is why the conclusion survives, but OR = 38.6 is an inflated estimate of the true mechanistic difference.

<i class="fa-triangle-exclamation"></i> **The domain-clustering test is marginal.** p = 0.050 with 12 cases and 4 controls, and the comparison group is small because most benign ClinVar records lack a codon annotation in the fields retrieved. The direction is consistent with the structural data but the test itself is weak.

<i class="fa-triangle-exclamation"></i> **The prevalence figure mixes sources.** 0.45 per 100,000 multiplies a Western prevalence (1 in 40,000) by a Japanese genotype share (17.9%). Both derive from referral-based ascertainment that under-counts exactly the mild, kidney-normal phenotype SIX1 produces, so the true figure is probably higher.

<i class="fa-triangle-exclamation"></i> **HPO annotation for BOS3 is thin.** Six terms cannot capture the inner ear structural anomalies, vestibular features and audiometric configurations described in primary case literature. Any knowledge base built on HPO alone will under-represent the disease, and the 0/6 versus 7/38 genitourinary comparison was underpowered (p = 0.568) for that reason.

<i class="fa-triangle-exclamation"></i> **The IMPC kidney calls contradict human renal sparing.** Six1 heterozygous mice show small kidney, enlarged kidney and abnormal kidney morphology. These are categorical calls reported at p = 0 with no continuous test statistic, and they come from a null allele rather than a missense allele. Either the mouse metanephros is more dosage-sensitive than the human, or human carriers have subclinical renal findings nobody has looked for with adequate imaging.

<i class="fa-triangle-exclamation"></i> **Progression is assumed, not measured.** The claim of stable hearing loss comes from absent adult SIX1 expression plus cross-sectional series. No longitudinal audiometry exists for a genotyped SIX1 cohort.

<i class="fa-triangle-exclamation"></i> **The STRING negative has a scope limit.** Absence of Wnt or MAPK enrichment in a 21-node protein-interaction module is evidence that the disease module is transcriptional, not proof that no signalling pathway is involved downstream in the affected tissue.

**Gaps with no data at all:** de novo mutation rate, germline mosaicism, modifier genes acting on SIX1, quality-of-life measurement, prospective natural history, patient-derived cell or organoid models, and any therapeutic development programme.

---

## Proposed follow-up

<i class="fa-arrow-right"></i> **Replicate the renal-sparing result outside Japan.** Pool SIX1 carriers from European, North American and South Asian branchiootorenal registries with recorded renal imaging status. Fifty carriers with zero renal anomalies would push the upper 95% bound below 7% and settle whether the sparing is near-absolute or merely strong.

<i class="fa-flask"></i> **Measure EYA1 sequestration directly.** Co-express wild-type SIX1, a BOS3 missense SIX1 (p.Tyr129Cys or p.Arg110Trp) and EYA1 at controlled ratios, then quantify EYA1 occupancy at a SIX1-dependent enhancer by ChIP. The dominant-negative model predicts that the missense allele reduces wild-type SIX1-EYA1 enhancer occupancy below what half-dose wild type alone produces, and that a truncating allele does not. This single experiment converts finding 2 from inference to demonstration.

<i class="fa-dna"></i> **Build a knock-in mouse carrying a human BOS3 missense allele.** A p.Tyr129Cys heterozygote compared with a Six1 null heterozygote tests whether the missense allele is more severe at equal gene dosage, the in vivo signature of dominant negativity. *catweasel* is the closest existing model but is not a human disease variant.

<i class="fa-heart-pulse"></i> **Image the kidneys properly in SIX1 carriers.** The IMPC heterozygous kidney calls predict subclinical renal findings. Renal ultrasound with measured length, plus eGFR and urine albumin-to-creatinine ratio, in a cohort of adult SIX1 carriers would resolve whether human sparing is complete or whether routine clinical assessment is simply missing what the mouse detects.

<i class="fa-chart-line"></i> **Run longitudinal audiometry in a genotyped SIX1 cohort.** Serial pure tone and speech audiometry over ten years converts the inferred stability of the hearing loss into measured natural history, which is also the prerequisite for any future trial endpoint in a disease with zero registered studies.

<i class="fa-microscope"></i> **Derive patient iPS cells and inner ear organoids.** No BOS3 patient-derived model exists. An inner ear organoid from a missense carrier compared with an isogenic corrected line would test whether the otic patterning defect reproduces in vitro and would give the first platform on which an intervention could be screened.

<i class="fa-vial"></i> **Test hair cell reprogramming in a SIX1-mutant background.** The four-factor cocktail (Six1, Atoh1, Pou4f3, Gfi1) regenerates hair cells in wild-type mouse and guinea pig. In a BOS3 cochlea the endogenous dominant-negative SIX1 would still sequester EYA. Running the cocktail in a Six1 missense knock-in cochlea tests whether exogenous wild-type SIX1 competes the mutant out of the EYA pool, which is the only plausible route from the existing regeneration literature to a BOS3 therapy.

<i class="fa-book-open"></i> **Submit the domain-clustering result as ClinGen curation evidence.** With 176 of 333 SIX1 ClinVar records classified as uncertain, formalising the SIX domain and homeodomain as a PM1 hot-spot region, paired with a validated DNA-binding and EYA1-binding assay as PS3 evidence, would reclassify a meaningful share of those VUS. This is the cheapest available improvement in diagnostic yield for the gene.

<i class="fa-magnifying-glass"></i> **Re-examine branchiootorenal cohorts for CNVs at the SIX1 locus.** Twelve of 24 pathogenic SIX1 records are copy-number events, yet 15.4% of probands in the Japanese cohort remained unexplained. Applying read-depth CNV calling to stored sequencing data from unexplained probands is a low-cost test of whether missed SIX1 dosage changes account for part of that residual.


## Artifacts

- [OpenScientist final report](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Branchiootic_Syndrome_3-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 21 |
| Quoted claims found in source | 20 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 45 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15496442` *(abstract only)*: "fail to activate their normal differentiation program resulting in abnormal apoptosis of the progenitor cells"
  - closest text in source: "Failure to activate their normal differentiation program resulted in abnormal apoptosis of the progenitor cells"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 131 |
| Resolved | 98 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 32 |
| Terms whose name was checked | 30 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0011258` (2 mentions) - the report calls it "branchiootic syndrome 1", "branchiootic syndrome 1, EYA1"; MONDO calls it **branchiootic syndrome 1**
- `MONDO:0007236` (2 mentions) - the report calls it "branchiootorenal syndrome 1", "branchiootorenal syndrome 1, EYA1"; MONDO calls it **branchiootorenal syndrome 1**
- `MONDO:0012575` (2 mentions) - the report calls it "branchiootorenal syndrome 2", "branchiootorenal syndrome 2, SIX5"; MONDO calls it **branchiootorenal syndrome 2**
- `HP:0009796` (3 mentions) - the report calls it "Branchial cyst", "Branchial cyst or fistula"; HP calls it **Branchial cyst**, and lists "Branchial cysts" among its other names
- `MONDO:0054581` (1 mention) - the report calls it "Townes-Brocks syndrome 1, SALL1"; MONDO calls it **Townes-Brocks syndrome 1**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011258` - called "branchiootic syndrome 1", "branchiootic syndrome 1, EYA1"
- `MONDO:0007236` - called "branchiootorenal syndrome 1", "branchiootorenal syndrome 1, EYA1"
- `MONDO:0012575` - called "branchiootorenal syndrome 2", "branchiootorenal syndrome 2, SIX5"
- `HP:0009796` - called "Branchial cyst", "Branchial cyst or fistula"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608389` (4 mentions), reported as "BOS3, SIX1"
- `Gene:6495` (2 mentions)
- `OMIM:113650` (2 mentions), reported as "BOR1, EYA1"
- `MP:0002989` (1 mention)
- `MP:0003068` (1 mention)
- `MP:0002135` (1 mention)
- `MP:0009142` (1 mention)
- `MP:0010506` (1 mention)
- `MP:0005333` (1 mention)
- `MP:0000221` (1 mention)
- `MP:0000217` (1 mention)
- `MP:0000195` (1 mention)
- `MP:0001325` (1 mention)
- `MP:0002574` (1 mention)
- `MP:0000689` (1 mention)
- `MP:0001120` (1 mention)
- `MP:0001711` (1 mention)
- `MP:0003231` (1 mention)
- `MP:0001614` (1 mention)
- `MP:0001785` (1 mention)
- `MP:0011100` (1 mention)
- `MP:0003984` (1 mention)
- `MP:0000428` (1 mention)
- `DOID:0061210` (1 mention)
- `GARD:0015430` (1 mention)
- `MEDGEN:333995` (1 mention)
- `MESH:C564248` (1 mention)
- `UMLS:C1842124` (1 mention)
- `MGI:102780` (1 mention)
- `RGD:620906` (1 mention)
- `ORPHA:52429` (1 mention), reported as "Branchiootic syndrome (parent of BOS3)"
- `ORPHA:107` (1 mention), reported as "BOR syndrome"

98 of 131 terms resolved to a current term; the rest could not be looked up either way.