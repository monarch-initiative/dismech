---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-03T18:02:32.691699'
end_time: '2026-12-03T18:49:19.512893'
duration_seconds: 2806.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: REST-Related Wilms Tumor Predisposition
  mondo_id: MONDO:0014779
  category: Mendelian
  causal_genes: REST
  omim_id: OMIM:616806
  synonyms: Wilms tumor 6; WT6; Wilms tumor type 6; WT6; Wilms tumour 6; WT6; Wilms
    tumour type 6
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
provider_job_id: 607656dc-6fc4-4013-b47c-44ffd1414133
provider_job_url: https://www.openscientist.io/job/607656dc-6fc4-4013-b47c-44ffd1414133
run_metadata:
  job_id: 607656dc-6fc4-4013-b47c-44ffd1414133
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 34
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 2
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:37892159
  - PMID:36283507
  - PMID:42123644
  relevance_assessed: 40
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 65
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 12
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0031146
    reported_labels:
    - REST protein level is set by regulated proteolysis as well as by gene dosage
    ontology_label: SCF-dependent proteasomal ubiquitin-dependent protein catabolic
      process
  labels_variant: 4
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 21
artifact_sources:
  openscientist_artifacts_zip: 21
artifacts:
- filename: final_report.html
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** REST-Related Wilms Tumor Predisposition
- **MONDO ID:** MONDO:0014779 (if available)
- **Causal gene(s):** REST
- **OMIM:** OMIM:616806
- **Synonyms:** Wilms tumor 6; WT6; Wilms tumor type 6; WT6; Wilms tumour 6; WT6; Wilms tumour type 6
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **REST-Related Wilms Tumor Predisposition** covering all of the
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

# REST-related Wilms tumour predisposition (Wilms tumour 6, WT6)

**MONDO:0014779 | OMIM:616806 | causal gene REST (HGNC:9966, NCBI Gene 5978, UniProt Q13127, ENSG00000084093, 4q12)**

---

## Summary

REST-related Wilms tumour predisposition is an autosomal dominant, non-syndromic childhood cancer predisposition caused by heterozygous inactivating germline variants in **REST**, the gene encoding RE1-silencing transcription factor (also called neuron-restrictive silencer factor, NRSF). It accounts for about 2% of all Wilms tumour. REST is a C2H2 zinc-finger protein with no enzymatic activity of its own: it binds the 21 bp RE1 element and delivers the CoREST and SIN3 corepressor complexes to those sites. Germline variants that destroy the zinc-finger array remove the only part of the protein that reads DNA, so the corepressor enzymes are never brought to their targets. A somatic second hit at the remaining allele in a clone of nephron progenitor cells completes a Knudson two-hit sequence and produces nephroblastoma, usually in the first five years of life.

Three results from this investigation anchor the entry. First, position within REST predicts which disease a carrier develops. Wilms tumour alleles cluster in the zinc-finger DNA-binding array (10 of 11, binomial p = 3.7e-6), while the allelic gingival fibromatosis alleles sit in the last exon 3' of zinc finger 8 (Mann-Whitney U = 108.0, p = 9.9e-4, rank-biserial 0.80), where they keep DNA binding but lose the RCOR1 interaction surface and act as dominant negatives. Second, REST is the most loss-of-function constrained gene in the Wilms predisposition set (gnomAD v4 LOEUF 0.156, 1 observed against 30.4 expected truncating alleles) while carrying no missense constraint at all (missense z 0.82), which separates how truncating and missense variants should be interpreted under ACMG/AMP rules. Third, REST is not a sporadic somatic driver: zero somatic REST mutations across 657 TARGET Wilms tumours, so tumour-only sequencing will miss WT6 and germline testing of blood DNA is required.

The investigation ran for five iterations, produced 12 recorded findings, and reviewed 73 papers. The mechanism was assembled into an 11-step ordered causal chain with three branches. Steps 5 to 7 of that chain, which cover what happens inside the nephron progenitor, are inferred from REST biology in other cell types rather than demonstrated in kidney. The single largest evidence gap is that no penetrance estimate for REST carriers has ever been published; everything quantitative about carrier risk here is derived from a carrier-frequency bound or borrowed from comparator genes (DIS3L2, DROSHA) in the same mechanistic class.

---

## Key findings

### 1. Disease information

<i class="fa-solid fa-database"></i> **What it is.** A Mendelian predisposition to nephroblastoma. Carriers are born with one inactivated copy of REST in every cell. The kidney is the only organ in which tumours arise. Most carriers have no dysmorphic or syndromic features, which means the condition is invisible on clinical examination and is found only by sequencing. MONDO defines the term purely by gene: "Any Wilms tumor in which the cause of the disease is a mutation in the REST gene".

**Identifiers** *[computational, this work: OLS4 query of MONDO:0014779, 2026-12-03]*

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0014779 (parent MONDO:0003321 hereditary Wilms tumor) |
| OMIM | 616806 |
| UMLS | C3891301 |
| MedGen | 855962 |
| GARD | 0016162 |
| Orphanet | **none**; WT6 has no ORPHA code |
| ICD-10 | **none specific**; falls under C64 malignant neoplasm of kidney except renal pelvis |
| ICD-11 | **none specific**; falls under 2C90.0 |
| MeSH | **none specific**; falls under D009396 Wilms tumor |
| NCIT | **none specific**; coded as NCIT:C3267 Wilms Tumor or NCIT:C27730 Childhood Kidney Wilms Tumor |

The MONDO record carries exactly four cross-references (GARD, MedGen, OMIM, UMLS). A knowledge base entry must inherit ICD, MeSH and NCIT codes from Wilms tumour and keep the gene as the distinguishing attribute, which is how MONDO itself defines the term.

**Synonyms.** Wilms tumor 6; WT6; Wilms tumor type 6; Wilms tumour 6; Wilms tumour type 6; "Wilms tumour 6, susceptibility to"; REST-related Wilms tumour predisposition.

**Allelic disorders at the same gene** (different phenotype, different variant position): gingival fibromatosis 5 (GINGF5/HGF5, OMIM:617626) and autosomal dominant nonsyndromic hearing loss 27 (DFNA27).

**Data provenance.** All information here comes from aggregated disease-level resources (OMIM, MONDO, ClinVar, gnomAD, HPO, cBioPortal/TARGET, GTEx, STRING, OLS4) and from published case series. No EHR or individual patient record data was used. The largest individual-patient evidence base is the 13 carriers in Mahamdallie et al. 2015 plus scattered case reports. There is no WT6 registry.

### 2. Etiology

A single genetic cause: a heterozygous inactivating germline variant in REST, inherited from a parent or arising de novo. No environmental, infectious or metabolic cause contributes to WT6 as defined.

<i class="fa-solid fa-dna"></i> **Founding evidence** *[human clinical]*, [PMID: 26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/): "Here we describe 11 different inactivating mutations in the REST gene (encoding RE1-silencing transcription factor) in four familial Wilms tumor pedigrees and nine non-familial cases." The same study: "Notably, no similar mutations were identified in the ICR1000 control series (13/558 versus 0/993; P < 0.0001) or in the ExAC series (13/558 versus 0/61,312; P < 0.0001)."

Recomputation of these counts *[computational, this work, 2026-12-03]*: Fisher exact one-sided p = **1.55e-6** against ICR1000 and **2.27e-27** against ExAC. Combined control denominator 62,305 with zero carriers.

**Independent population replication** *[human clinical]*, [PMID: 34308104](https://pubmed.ncbi.nlm.nih.gov/34308104/), Childhood Cancer Survivor Study, exomes from 5451 long-term pediatric cancer survivors: "A statistically significant excess of P/LP variants, after correction for multiple tests, was detected in patients with central nervous system cancers (NF1, SUFU, TSC1, PTCH2), Wilms tumor (WT1, REST), non-Hodgkin lymphoma (PMS2), and soft tissue sarcomas (SDHB, DICER1, TP53, ERCC4, FGFR3) compared with other pediatric cancers." The comparison is Wilms survivors against other pediatric cancer survivors, which controls for the general excess of predisposition alleles in childhood cancer and makes this the strongest population-scale human evidence for WT6.

**Genetic risk factors.** The causal variants are truncating (nonsense, frameshift, splice) variants in REST, overwhelmingly in the zinc-finger array. Large 4q12 deletions removing REST together with neighbouring genes are a second route; 16 such CNVs are recorded in ClinVar, and when the deletion also removes **KIT** the carrier has piebaldism. No modifier gene has been identified and no modifier study of REST carriers exists. The second hit is a somatic event at the wild-type allele, documented in 2 of the 13 index tumours. Family history is the strongest clinical risk indicator, present in 4 of 13 index carriers.

**Environmental risk factors, protective factors, gene-environment interactions.** No environmental exposure has been linked to WT6 specifically. Wilms tumour in general has weak and inconsistent environmental associations (parental occupational exposures, birth weight), none of which has been tested in REST carriers. **Information not available for this disease.** No protective factor is identified, genetic or environmental. **Not available.** The mechanism, a stochastic somatic second hit during a fixed developmental window, offers no obvious modifiable target. No published gene-environment interaction for REST. **Not available.** The one theoretical interaction worth naming is iatrogenic: abdominal radiotherapy in a carrier treated for a first tumour adds mutagenic pressure to the contralateral kidney, which is an argument for nephron-sparing strategies and not a demonstrated interaction.

### 3. Phenotypes

The only consistently penetrant phenotype is the tumour itself. HPO currently annotates OMIM:616806 with a **single** organ-system term *[computational, this work: HPO annotation API, 2026-12-03]*, which under-represents the published cases.

| Phenotype | HPO term | Type | Onset | Frequency | Evidence |
|---|---|---|---|---|---|
| Nephroblastoma | **HP:0002667** | neoplasm | infantile to juvenile, median ~41 months in the comparable DIS3L2 cohort | defining; the only HPO-annotated term | [PMID: 26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/) *[human clinical]* |
| Nephroblastomatosis / nephrogenic rests | **HP:0008643** | pathology finding | congenital, persists past 36 weeks gestation | occasional; reported in a de novo 4q12 deletion carrier | [PMID: 32917767](https://pubmed.ncbi.nlm.nih.gov/32917767/) *[human clinical]* |
| Bilateral renal tumour | **no HPO term exists** (record as laterality modifier) | physical manifestation | childhood | reported in individual REST carriers; 27% in the nephroblastomatosis series | [PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/) *[human clinical]* |
| Gingival fibromatosis | **HP:0000169** | physical manifestation | childhood | allelic, last-exon variants | [PMID: 37427114](https://pubmed.ncbi.nlm.nih.gov/37427114/) *[human clinical]* |
| Piebald skin depigmentation | **HP:0007544** | physical manifestation | congenital | contiguous 4q12 deletions removing KIT | [PMID: 41933220](https://pubmed.ncbi.nlm.nih.gov/41933220/) *[human clinical]* |
| Hypopigmented skin patches | **HP:0001053** | physical manifestation | congenital | as above | as above |
| Abdominal mass | **HP:0031500** | presenting sign | at tumour presentation | the usual presentation of Wilms tumour | [PMID: 43036296](https://pubmed.ncbi.nlm.nih.gov/43036296/) *[human clinical]* |
| Haematuria | **HP:0000790** | sign | at presentation | minority | general Wilms literature |
| Hypertension | **HP:0000822** | clinical sign | at presentation | minority | general Wilms literature |
| Renal neoplasm (general) | **HP:0009726** | neoplasm | childhood | parent term | ontology |
| Abnormal sternum morphology | **HP:0000766** | physical manifestation | congenital | annotated to the allelic GINGF5 entry, not to WT6 | OMIM:617626 |

**Clinical course terms annotated to OMIM:616806:** HP:0003593 Infantile onset, HP:0011463 Childhood onset, HP:0003621 Juvenile onset, HP:0000006 Autosomal dominant inheritance.

**Severity and progression.** The tumour is the severe event. Untreated it is lethal; treated it is curable in most cases. There is no progressive degenerative component. Carriers who never develop a tumour are clinically normal for life. Progression is a single stochastic event within a bounded developmental window.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist for REST carriers specifically. **Not available.** The relevant burden is that of childhood Wilms tumour survivorship generally: nephrectomy and reduced renal reserve, anthracycline cardiotoxicity where doxorubicin is used, and the psychological burden of lifelong surveillance in a child known to be a carrier.

<i class="fa-solid fa-lightbulb"></i> **Recommended HPO expansion:** add HP:0008643, HP:0000169, HP:0007544 and HP:0031500 to OMIM:616806 with frequency qualifiers, and record bilaterality as a modifier because no HPO term covers it.

### 4. Genetic and molecular information

**REST** / NRSF. HGNC:9966, NCBI Gene 5978, UniProt Q13127, Ensembl ENSG00000084093, GRCh38 chr4:56,907,899-56,935,843. Aliases NRSF, XBR, WT6, GINGF5, HGF5, DFNA27. Protein 1097 aa. Domain architecture: an N-terminal SIN3A interaction domain (aa 32-122), a central C2H2 zinc-finger DNA-binding array spanning **aa 159 to 412** (eight fingers: 159-181, 216-238, 248-270, 276-298, 304-326, 332-355, 361-383, 389-412), and a C-terminal single zinc finger mediating the RCOR1/CoREST interaction (aa 1009-1087).

CDS exon structure reconstructed from Ensembl ENST00000309042 (MANE Select, NM_005612.5) *[computational, this work]*: exon 2 c.1-898, exon 3 c.899-982, exon 4 (last) c.983-3294. Total CDS 3294 nt = 1097 aa plus stop, which validates the derivation. The **50-nucleotide NMD boundary falls at c.933 (aa 311)**: premature termination codons 5' of this position trigger nonsense-mediated decay, those 3' of it escape it.

#### Finding 1: REST truncating variants segregate by position

<i class="fa-solid fa-circle-check"></i> Frameshift and nonsense variants predominate. ClinVar holds 850 REST records *[computational, this work, 2026-12-03]*, of which **47 are pathogenic or likely pathogenic** and **16 are large 4q12 CNVs**. Restricting to the 26 P/LP truncating small variants with a parsable c. position gives a clean positional separation.

All 6 variants annotated to gingival fibromatosis lie in exon 4 (p.Leu437Ter, p.Glu501fs, p.Leu805fs, p.Gln924Ter, p.Glu932fs, p.Lys937Ter), so 6/6 escape NMD and 6/6 truncate 3' of zinc finger 8. Of the 20 remaining P/LP truncating variants, 14 are NMD-competent and 15/20 truncate within or 5' of the zinc-finger array.

| Test | Statistic | p | Effect size |
|---|---|---|---|
| Mann-Whitney U on c. position, gingival fibromatosis (n = 6) vs other P/LP truncating (n = 20) | U = 108.0 | 9.9e-4 | rank-biserial 0.80 (large) |
| Fisher exact, PTC 3' of aa 412 | 6/6 vs 5/20 | 2.0e-3 | OR infinite |
| Binomial, Wilms alleles in ZnF array (aa 159-412 = 23.1% of CDS) | 10 of 11 | 3.70e-6 | 4.3-fold over expectation |

Median c. position: 2592 (gingival fibromatosis) against 797 (other). Every gingival fibromatosis allele truncates before aa 1009, so all six delete the RCOR1/CoREST interaction domain while retaining the complete DNA-binding array.

{{figure:plot_1.png|caption=ClinVar pathogenic and likely pathogenic REST truncating variants mapped onto the protein. Wilms tumour alleles cluster in the zinc-finger DNA-binding array (aa 159-412) and are nonsense-mediated-decay competent. All six gingival fibromatosis alleles lie in the last exon 3' of zinc finger 8, escape NMD, and truncate before the RCOR1 interaction domain at aa 1009. Mann-Whitney p = 9.9e-4, rank-biserial 0.80.}}

The functional interpretation is directly supported in vitro. [PMID: 26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/): "ten of 11 mutations clustered within the portion of REST encoding the DNA-binding domain, and functional analyses showed that these mutations compromise REST transcriptional repression" *[in vitro]*. For the opposite end of the protein, [PMID: 33719663](https://pubmed.ncbi.nlm.nih.gov/33719663/) reports "All 5 mutations reported to date are nonsenses or frameshifts in the last exon of REST and would presumably truncate the protein" and, decisively for mechanism, "When coexpressed with the full-length protein, the truncated RESTs impaired the repressive ability of wild-type REST" *[in vitro]*. [PMID: 28686854](https://pubmed.ncbi.nlm.nih.gov/28686854/) independently established the gingival fibromatosis association: "Whole-exome sequencing (WES) revealed three different truncating mutations including two frameshifts and one nonsense variant in RE1-silencing transcription factor (REST) in the probands from all families."

#### Findings 2 and 7: constraint profile

<i class="fa-solid fa-circle-check"></i> **REST is among the most loss-of-function-intolerant genes in gnomAD.** Retrieved via the gnomAD v4 GraphQL API, 2026-12-03 *[computational, this work]*.

| Metric | Value |
|---|---|
| Observed pLoF | **1** |
| Expected pLoF | **30.41** |
| o/e LoF | 0.0329 (90% CI 0.0117-0.1560) |
| LOEUF | **0.156** |
| pLI | 0.99999831 |
| LoF z | 4.52 |
| Observed missense | 1259 |
| Expected missense | 1329.5 |
| Missense o/e | 0.947 |
| **Missense z** | **0.82** (unconstrained) |

<i class="fa-solid fa-circle-check"></i> **REST is the most LoF-constrained Wilms predisposition gene and has no missense constraint.** Across 10 Wilms predisposition genes for which gnomAD returned a constraint record, REST has the **lowest LOEUF of the set**, below WT1 itself, the paradigm Wilms tumour suppressor.

| Gene | LOEUF | Observed / expected pLoF | Missense z |
|---|---|---|---|
| **REST** | **0.156** | 1 / 30.4 | **0.82** |
| TRIM28 | 0.165 | 8 / 87.4 | 2.08 |
| WT1 | 0.237 | 8 / 60.8 | 2.30 |
| DGCR8 | 0.279 | 14 / 78.5 | 4.28 |
| DICER1 | 0.286 | 43 / 194.1 | 6.28 |
| CTR9 | 0.350 | 41 / 152.1 | 5.73 |
| CDC73 | 0.361 | 21 / 83.7 | 5.19 |
| DROSHA | 0.385 | 56 / 181.9 | 5.37 |
| DIS3L2 | 0.464 | 34 / 97.5 | not constrained |
| NYNRIN | 0.702 | 86 / 146.6 | not constrained |

A missense z of 0.82 sits within the neutral range (the threshold for constraint is about 3.09), so REST tolerates missense change at close to the expected rate while almost completely excluding truncating change.

{{figure:plot_5.png|caption=Loss-of-function constraint (gnomAD v4 LOEUF) for REST against other Wilms tumour predisposition genes. REST has the lowest LOEUF of the set at 0.156, with 1 observed truncating allele against 30.4 expected.}}

{{figure:plot_6.png|caption=REST constraint profile against other Wilms predisposition genes. REST combines the strongest loss-of-function depletion (LOEUF 0.156) with the weakest missense constraint (missense z 0.82) of the group, which marks it as a pure haploinsufficiency gene. The right panel shows the expression rank of kidney for REST across 54 GTEx tissues.}}

<i class="fa-solid fa-lightbulb"></i> **Variant interpretation rules that follow directly.** This profile separates the two halves of ACMG/AMP application cleanly:

- Truncating variants 5' of c.933 are NMD-competent, produce true haploinsufficiency and carry strong **PVS1** support.
- Truncating variants in the last exon escape NMD, retain DNA binding and should be evaluated for a dominant-negative gingival fibromatosis mechanism before being assumed to cause Wilms predisposition.
- **Missense variants have no constraint-based prior. PP2 should not be applied to REST.** A missense VUS in REST requires functional (repression assay) or segregation evidence. A candidate pathogenic missense would need to fall in the zinc-finger array.

#### Finding 4: REST is not a recurrent somatic driver

<i class="fa-solid fa-circle-xmark"></i> cBioPortal query of Pediatric Wilms Tumor (TARGET, 2018; study `wt_target_2018_pub`), run 2026-12-03 *[computational, this work]*.

Zero somatic REST point mutations were found in any of the 657 samples, including the 102 whole-exome discovery tumours that carry 750 somatic mutations across 623 distinct genes. In the same 102 exomes the expected Wilms drivers are recovered: TP53 2.28%, CTNNB1 1.07%, DROSHA 0.91%, SIX1 0.61%, WT1 0.61%, DGCR8 0.46%, BCOR 0.30%, MYCN 0.30%, AMER1 0.15%, NONO 0.15%, SIX2 0.15%. The null is therefore not a detection artefact.

GISTIC discrete copy number at the REST locus (n = 129 tumours): 92 neutral, **30 shallow deletion (23.3%)**, 5 gain, 2 amplification, **0 homozygous (deep) deletion**.

Power analysis: given 0/102, the one-sided 95% upper bound on the somatic REST mutation rate is **2.9%**. P(observe 0 | true rate 2%) = 0.127, P(0 | 3%) = 0.045, P(0 | 5%) = 0.005. The cohort excludes a rate above about 3% but cannot exclude the roughly 2% rate predicted if only germline carriers acquire a second hit. The two results agree.

{{figure:plot_2.png|caption=Somatic mutation frequency of REST against other Wilms tumour genes in the TARGET 2018 cohort. REST has zero somatic point mutations across 657 samples while the expected drivers (TP53, CTNNB1, DROSHA, SIX1, WT1) are recovered in the same data.}}

{{figure:plot_3.png|caption=REST somatic mutation and copy-number status across the TARGET Wilms tumour cohort. Of 129 tumours with GISTIC calls, 30 (23.3%) show shallow deletion and none show homozygous deletion, consistent with the second hit being a point mutation or loss of heterozygosity instead of biallelic deletion.}}

<i class="fa-solid fa-triangle-exclamation"></i> **Practical consequence: tumour-only somatic sequencing will not identify REST-driven Wilms tumour.** Germline testing of blood DNA is required, and a normal somatic profile does not rule out WT6.

**Modifier genes, epigenetics, chromosomal abnormalities.** No modifier genes are known. **Not available.** REST does not itself carry a disease-associated methylation signature. Its *mechanism* is epigenetic: it recruits HDAC1/HDAC2 (histone deacetylation), KDM1A/LSD1 (H3K4me2 demethylation) and EHMT2/G9a (H3K9 methylation) to RE1 elements. No episignature for REST carriers has been published, and whether WT6 tumours show the 11p15 H19/ICR1 loss of imprinting typical of sporadic Wilms tumour has not been reported. **Not available.**

Contiguous 4q12 deletions are a recognised cause. Sixteen large CNVs at the locus appear in ClinVar, one annotated to piebaldism (GRCh38 4q12-21.1 chr4:51,891,814-76,009,719 x1). A de novo germline deletion arr[GRCh37] 4q12(57,385,330-57,947,405)x1 encompassing REST was found in an infant with diffuse hyperplastic perilobar nephroblastomatosis ([PMID: 32917767](https://pubmed.ncbi.nlm.nih.gov/32917767/)): "Array comparative genomic hybridisation in an infant presenting with apparently sporadic diffuse HPLN revealed a de novo germline CNV, arr[GRCh37] 4q12(57,385,330-57,947,405)x1." **Chromosomal microarray therefore belongs in the diagnostic pathway and sequencing alone is insufficient.**

### 5. Environmental information

No environmental factor is identified for WT6. **Not applicable** as a cause; the disease is Mendelian. No CTD entry links a chemical exposure to REST-related Wilms tumour.

Lifestyle factors are **not applicable**: the disease presents in early childhood, before lifestyle exposures are meaningful.

No infectious agent is implicated. **Not applicable.** REST is studied in the context of HSV-1, KSHV, HIV and influenza latency and gene regulation ([PMID: 40006989](https://pubmed.ncbi.nlm.nih.gov/40006989/)), none of which relates to Wilms tumour predisposition.

The honest statement for a knowledge base is that the environmental contribution to WT6 is unmeasured, not zero. The incomplete penetrance has to be explained by something, and stochastic somatic mutation during nephrogenesis is the simplest candidate that requires no environmental input.

---

## Mechanistic model and interpretation

### Ordered causal chain

1. A **germline inactivating REST variant** is inherited or arises de novo (13/558 Wilms cases, 0/62,305 controls; 10 of 11 in the zinc-finger array, p = 3.7e-6) *[human clinical, PMID: 26551668]*.
2. This **leads to** loss of one functional REST allele in every cell of the body. gnomAD shows the gene cannot absorb this (LOEUF 0.156, 1 observed against 30.4 expected pLoF), so the heterozygous state is a genuine functional deficit *[computational]*.
3. Reduced REST dosage **results in** less REST protein available to occupy RE1 elements genome-wide. REST has no catalytic activity; it is the targeting subunit only *[in vitro, PMID: 41239142]*.
4. Reduced RE1 occupancy **leads to** failure to deliver the CoREST complex (RCOR1, KDM1A/LSD1, HDAC1/HDAC2) and the SIN3 complex (SIN3A, SIN3B, HDAC1/HDAC2, RBBP7) to RE1-bearing promoters *[computational, STRING v12]*.
5. Loss of delivered enzymes **results in** retained H3K4 methylation and histone acetylation at those promoters, so RE1 target genes escape repression. <i class="fa-solid fa-circle-question"></i> **[Inferred in kidney: demonstrated for REST targets in neural and non-neural cell lines, not directly demonstrated in nephron progenitors.]**
6. Derepression **leads to** inappropriate target gene expression in **metanephric mesenchyme stem cells (CL:0000324)** and **nephrogenic zone cells (CL:0009019)** of the developing kidney. <i class="fa-solid fa-circle-question"></i> **[Inferred: the cell type has not been assayed in a REST-mutant human or mouse kidney.]**
7. This **results in** failure of nephron progenitors to exit self-renewal and undergo mesenchymal-to-epithelial transition (GO:0060231) on schedule. <i class="fa-solid fa-circle-question"></i> **[Inferred: no REST-specific nephron progenitor experiment has been published.]**
8. Delayed differentiation **leads to** persistence of undifferentiated blastema past 36 weeks gestation, visible clinically as **nephrogenic rests and nephroblastomatosis (HP:0008643)** *[human clinical, PMID: 32917767]*.
9. A **somatic second hit** at the wild-type REST allele in a clone of rest cells **results in** complete loss of REST function in that clone. Observed in 2 of the index tumours *[human clinical, PMID: 26551668]*.
10. Complete loss **leads to** clonal expansion of **blastemal cells (CL:0000354)** and progression to **nephroblastoma (HP:0002667)**, often bilateral or multifocal because every progenitor in both kidneys already carries the first hit.
11. The tumour **results in** an **abdominal mass (HP:0031500)**, sometimes **haematuria (HP:0000790)** or **hypertension (HP:0000822)**, in a child under about seven years.

```dot
digraph wt6 {
  rankdir=TB;
  node [shape=box, fontsize=10];
  g [label="Germline REST\nZnF truncation\n13/558 vs 0/62,305"];
  h [label="One functional\nallele lost\nLOEUF 0.156"];
  o [label="Reduced RE1\noccupancy"];
  c [label="CoREST + SIN3\nnot delivered\nRCOR1 0.998, SIN3A 0.978"];
  k [label="H3K4me retained\nRE1 targets derepressed"];
  n [label="Nephron progenitor\nmisexpression\nCL:0000324"];
  m [label="MET fails on schedule\nGO:0060231"];
  r [label="Nephrogenic rests\nHP:0008643"];
  s [label="Somatic second hit\n2 of 13 tumours"];
  b [label="Blastemal expansion\nCL:0000354"];
  t [label="Nephroblastoma\nHP:0002667"];
  p [label="Abdominal mass\nHP:0031500"];
  a1 [label="Branch A:\nlast-exon allele\nescapes NMD"];
  a2 [label="Binds RE1 but cannot\nrecruit CoREST\ndominant negative"];
  a3 [label="Gingival fibromatosis\nHP:0000169"];
  b1 [label="Branch B:\n4q12 deletion\nalso removes KIT"];
  b2 [label="Melanoblast migration fails\nPiebaldism HP:0007544"];
  c1 [label="Branch C:\nbiallelic loss\ncell-lethal, never seen"];

  g -> h -> o -> c;
  c -> k [style=dashed];
  k -> n [style=dashed];
  n -> m [style=dashed];
  m -> r -> s -> b -> t -> p;
  g -> a1 -> a2 -> a3;
  g -> b1 -> b2;
  h -> c1 [style=dashed];
}
```

{{figure:plot_9.png|caption=Ordered causal chain from germline REST variant to nephroblastoma. Eleven numbered steps run from the initiating lesion to clinical presentation, with steps 5 to 7 marked as inferred, three branches shown (last-exon dominant-negative alleles giving gingival fibromatosis, contiguous 4q12 deletion with KIT giving piebaldism, biallelic loss as a path that does not exist), and the negative result recorded: zero somatic REST mutations in 657 TARGET tumours.}}

### Branches

<i class="fa-solid fa-scale-balanced"></i> **Branch A, at step 3 (variant position determines the disease).** If the variant lies in the **last exon 3' of zinc finger 8**, it escapes NMD and produces a protein that still binds DNA but has lost the RCOR1 interaction surface. This occupies RE1 sites without delivering CoREST, which is a **dominant-negative** configuration. All six ClinVar gingival fibromatosis alleles sit here (Mann-Whitney p = 9.9e-4, rank-biserial 0.80). The outcome is **gingival fibromatosis 5 (HP:0000169, OMIM:617626)**. [PMID: 33719663](https://pubmed.ncbi.nlm.nih.gov/33719663/) demonstrates the dominant negative directly: "When coexpressed with the full-length protein, the truncated RESTs impaired the repressive ability of wild-type REST."

**Branch B, at step 1 (contiguous deletion).** If the lesion is a large **4q12 deletion removing REST and KIT**, KIT haploinsufficiency **leads to** failure of melanoblast (CL:0000541) migration from the neural crest, producing **piebaldism (HP:0007544)** alongside the tumour risk. Mouse data give a second, REST-intrinsic route to the same appearance: [PMID: 25818501](https://pubmed.ncbi.nlm.nih.gov/25818501/) reports "we have established viable heterozygous NCC-specific Rest CKO mice to analyze the function of Rest in an NCC-derived melanocyte cell lineage and found that the white spotting phenotype was associated with the reduction in the number of melanoblasts in the embryonic skin" *[model organism]*.

**Branch C, the path that does not exist (biallelic germline loss).** Complete REST loss is cell-lethal. [PMID: 10376008](https://pubmed.ncbi.nlm.nih.gov/10376008/): "Knockout of REST led to malformations in several non-neural tissues, as well as apoptosis and embryonic lethality in mice" *[model organism]*. In human tumours, 0 of 129 show homozygous 4q12 deletion while 30 of 129 (23.3%) show shallow loss. The second hit is a point mutation or LOH, never a biallelic deletion. No human has been reported with biallelic germline REST loss.

<i class="fa-solid fa-circle-xmark"></i> **What the chain rules out.** REST does not enter Wilms tumorigenesis as a sporadic somatic driver. Zero somatic REST mutations across 657 TARGET tumours, with a 95% upper bound of 2.9% on the somatic rate. The entry point is the germline.

### Finding 8: molecular pathways and protein function

<i class="fa-solid fa-circle-check"></i> **REST acts through CoREST and SIN3 and is degraded by SCF-beta-TrCP.** STRING v12 human functional partners of REST, retrieved 2026-12-03, ranked by combined score *[computational, this work]*.

| Partner | Combined score | Module |
|---|---|---|
| BTRC | 0.999 | SCF-beta-TrCP degradation receptor |
| RCOR1 | 0.998 | CoREST complex |
| HDAC1 | 0.991 | CoREST and SIN3 |
| FBXW11 | 0.989 | SCF-beta-TrCP degradation receptor |
| CTDSP1 | 0.981 | phosphatase, REST stability |
| SIN3A | 0.978 | SIN3 complex |
| HTT | 0.965 | REST sequestration (neural context) |
| HDAC2 | 0.935 | CoREST and SIN3 |
| SIN3B | 0.930 | SIN3 complex |
| KDM1A | 0.915 | CoREST, H3K4me2 demethylase |
| HDAC5 | 0.900 | deacetylase |
| EHMT2 | 0.890 | H3K9 methyltransferase |
| SMARCA4 | 0.863 | chromatin remodelling |
| MDM2 | 0.830 | ubiquitin ligase |
| RNF2 | 0.771 | PRC1 |
| RBBP7 | 0.771 | SIN3 complex |

{{figure:plot_4.png|caption=Left: REST expression across 54 GTEx tissues. Kidney cortex ranks 35th at 4.66 TPM, below the all-tissue median of 9.05 TPM, so kidney-specific expression does not explain the tissue specificity of the disease. Right: REST corepressor partners from STRING v12, resolving into the CoREST complex (RCOR1, KDM1A, HDAC1/2), the SIN3 complex (SIN3A/B, RBBP7) and the SCF-beta-TrCP degradation machinery (BTRC, FBXW11).}}

The partner set resolves into four modules: the CoREST complex (RCOR1 with KDM1A/LSD1 and HDAC1/HDAC2); the SIN3 complex (SIN3A and SIN3B with HDAC1/HDAC2 and RBBP7); histone-modifying and chromatin-remodelling enzymes recruited to RE1 sites (EHMT2/G9a, RNF2, SMARCA4); and degradation control (BTRC and FBXW11, the two interchangeable F-box receptors of SCF-beta-TrCP, plus CTDSP1/SCP1).

Two of the top four partners are ubiquitin ligase receptors, so **REST protein level is set by regulated proteolysis as well as by gene dosage** (GO:0031146). Whether this creates a therapeutic opening to raise residual REST in heterozygotes is untested.

[PMID: 41239142](https://pubmed.ncbi.nlm.nih.gov/41239142/) states the core mechanism: "The repressor element 1-silencing transcription factor (REST), or neuron-restrictive silencer factor (NRSF), is crucial for gene regulation since it binds to chromatin and recruits chromatin-modifying enzymes." [PMID: 37892159](https://pubmed.ncbi.nlm.nih.gov/37892159/) confirms independently: "The repressor element-1 (RE1) silencing transcription factor (REST), also known as neuron-restrictive silencer factor (NRSF) and X2 box repressor (XBR), was found to regulate gene transcription by binding to chromatin and recruiting chromatin-modifying enzymes." [PMID: 36283507](https://pubmed.ncbi.nlm.nih.gov/36283507/) frames the context dependence: "Interestingly, this transcription factor may act as a tumor suppressor or an oncogenic role in developing neuroendocrine and other tumors in patients."

**Pathways.** REST sits at the top of a transcriptional repression module. KEGG and Reactome do not place REST in Wnt, MAPK, mTOR or PI3K-AKT. Its documented pathway memberships are transcriptional repression and chromatin modification. Downstream connections to Wnt in Wilms tumour (where CTNNB1 and AMER1 are recurrent somatic drivers at 1.07% and 0.15% in TARGET) are **not demonstrated for REST** and should not be asserted.

**Cellular processes.** Failure of differentiation timing in a progenitor population, with retained self-renewal. Apoptosis is relevant only to the null state (mouse embryonic lethality). Cell cycle genes are not direct REST targets in this context.

**Protein dysfunction.** Loss of DNA-binding capacity (zinc-finger alleles) or loss of corepressor recruitment capacity (last-exon alleles). No misfolding or aggregation mechanism. UniProt Q13127; no experimental PDB structure of full-length REST, AlphaFold model available.

**Metabolic, immune, tissue damage, biochemical.** **Not applicable.** WT6 is not a metabolic, immune or degenerative disease. There is no enzyme deficiency, no ion channel defect, no oxidative stress or fibrosis mechanism.

**Molecular profiling.** No WT6-specific expression study exists. **Not available.** GTEx v8 shows REST is broadly expressed: kidney cortex 4.66 TPM (rank 35/54 tissues), kidney medulla 9.02 TPM (rank 28/54), all-tissue median 9.05 TPM, range 0.68 (cerebellar hemisphere) to 18.74 (cultured fibroblasts), a 27.7-fold span *[computational, this work]*.

<i class="fa-solid fa-circle-xmark"></i> This is a negative control for a simple expression explanation of tissue specificity. **The kidney does not express more REST than other organs**, so the restriction of the phenotype to the developing kidney comes from the developmental window of nephron progenitor expansion and the identity of RE1-bearing target genes active in that cell state.

Proteomics, metabolomics and lipidomics are **not available** for this disease. Single-cell and spatial transcriptomics of REST-mutant kidney are **not available**, and this is the most obvious experimental gap: single-cell profiling of a REST-heterozygous nephrogenic zone would test steps 5 to 7 of the causal chain directly. Functional genomics screens have not been reported for REST in a nephron progenitor context.

**Ontology terms for this section.** GO biological process: GO:0000122 negative regulation of transcription by RNA polymerase II; GO:0003714 transcription corepressor activity; GO:0006338 chromatin remodeling; GO:0072006 nephron development; GO:0001656 metanephros development; GO:0060231 mesenchymal to epithelial transition; GO:0031146 SCF-dependent proteasomal ubiquitin-dependent protein catabolic process. GO molecular function: GO:0003700 DNA-binding transcription factor activity; GO:0043565 sequence-specific DNA binding. GO cellular component: GO:0005634 nucleus; GO:0017053 transcription repressor complex; GO:0070822 Sin3-type complex; GO:0000118 histone deacetylase complex. CL: CL:0000324 metanephric mesenchyme stem cell; CL:0009019 nephrogenic zone cell; CL:0000354 blastemal cell; CL:1000497 kidney cell; CL:0000541 melanoblast; CL:0011012 neural crest cell; CL:0002552 fibroblast of gingiva.

### 7. Anatomical structures affected

<i class="fa-solid fa-circle-check"></i> **Finding 11: resolved ontology term set.** 56 OLS4 lookups run 2026-12-03 across six ontologies, each identifier verified against its returned label *[computational, this work]*.

{{figure:plot_7.png|caption=Resolved NCIT, CHEBI, UBERON, CL, HPO and GO identifiers for the WT6 knowledge base entry, verified by OLS4 label match.}}

{{figure:plot_8.png|caption=Remaining ontology terms resolved, and independent verification of the Mahamdallie 2015 enrichment and domain-clustering statistics for germline REST variants: Fisher p = 1.55e-6 against ICR1000, p = 2.27e-27 against ExAC, binomial p = 3.7e-6 for zinc-finger clustering.}}

**Organ level.** The **kidney (UBERON:0002113)** is the only organ with tumour risk, specifically the **cortex of kidney (UBERON:0001225)** where nephrogenic rests and tumours arise. Secondary involvement is metastatic, predominantly lung, and iatrogenic (reduced renal reserve after nephrectomy). Body system: urinary/renal. In contiguous deletion carriers the integumentary system is involved through pigmentary anomaly; in last-exon allelic carriers the oral cavity is involved through gingival overgrowth.

**Tissue and cell level.** The affected tissue is embryonic **metanephric mesenchyme (UBERON:0003220)**, specifically the **metanephric cap (UBERON:0005107)** and the **nephrogenic zone (UBERON:0009871)** where **metanephros induced blastemal cells (UBERON:0010531)** and **nephron progenitors (UBERON:0010536)** reside. The cells are **metanephric mesenchyme stem cells (CL:0000324)** and **nephrogenic zone cells (CL:0009019)**; the tumour's undifferentiated component is **blastemal cells (CL:0000354)**. The resulting structure is a **nephron (UBERON:0001285)** that fails to form on schedule. Gingival involvement in the allelic disorder affects **gingiva (UBERON:0001828)** and **fibroblast of gingiva (CL:0002552)**.

**Subcellular level.** **GO:0005634 nucleus** is where the defect operates: REST is a nuclear transcription factor acting within **GO:0017053 transcription repressor complex** and **GO:0070822 Sin3-type complex** on chromatin. No cytoplasmic, mitochondrial, ER or lysosomal compartment is implicated in WT6. REST cytoplasmic mislocalisation is described in neurodegenerative disease ([PMID: 37517069](https://pubmed.ncbi.nlm.nih.gov/37517069/)), which is a different context.

**Localisation and lateralisation.** Tumours arise in the renal cortex, often at the nephrogenic periphery. **Bilateral and multifocal disease is over-represented** relative to sporadic Wilms tumour, the expected consequence of a germline first hit present in every progenitor cell of both kidneys. In the SIOP/GPOH nephroblastomatosis series 27% had bilateral involvement ([PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/)): "Of the 37 patients, 23 had a single lesion, and 14 had oligofocal disease; 65% had a clinically apparent and/or molecularly diagnosed cancer predisposition syndrome, and 27% bilateral involvement." Bilaterality is a prompt for germline testing. HPO has no term for it, so it must be recorded as laterality metadata.

### 8. Temporal development

**Onset.** Pediatric. HPO annotates OMIM:616806 with **HP:0003593 Infantile onset**, **HP:0011463 Childhood onset** and **HP:0003621 Juvenile onset**. The underlying lesion is present from conception; the precursor (nephrogenic rest) is congenital; the tumour is the delayed event. In the closest comparable cohort (DIS3L2, same mechanistic class), [PMID: 40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/) reports "Median age at WT diagnosis was 41 months (range: 8-101)" *[human clinical]*. Carriers of predisposition alleles tend to present earlier than sporadic cases.

**Onset pattern.** Insidious then abrupt. The child is well; a painless abdominal mass is noticed by a parent or on surveillance imaging.

**Progression and staging.** Staged by the standard renal tumour systems, COG (stages I to V, V denoting bilateral) and SIOP (pre- and post-chemotherapy, with the SIOP 2016 Umbrella protocol in current use). No WT6-specific staging exists and none is needed: a REST-related tumour is staged and treated as a Wilms tumour.

**Progression rate.** Rapid once established. Wilms tumours double quickly, which is the rationale for surveillance intervals of 3 to 4 months instead of annual imaging.

**Course and duration.** A single event in most patients. The predisposition is lifelong but the *risk window* is not: nephrogenesis ends at about 36 weeks gestation, the progenitor pool is exhausted in infancy, and residual rests involute or transform during early childhood. Beyond about age 7 to 8 the risk falls to near baseline, which is why surveillance is discontinued. There is no evidence of increased adult cancer risk in this gene class; for the comparator DROSHA, [PMID: 39992227](https://pubmed.ncbi.nlm.nih.gov/39992227/) finds no evidence for increased adult cancer risk.

**Remission.** Treatment-induced, and usually complete. Spontaneous regression of nephrogenic rests does occur and is the basis for watch-and-wait management of some precursor lesions: of 26 patients managed with short postoperative treatment or watch-and-wait, 3 (11.5%) progressed to nephroblastoma and 2 of those 3 were salvaged ([PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/)).

**Critical periods.** Two. The **developmental window** (late gestation to about 36 weeks) when progenitor differentiation fails and rests form, which is inaccessible to intervention. The **surveillance window** (birth or carrier diagnosis to about age 7) when imaging can detect tumours at lower stage, which is the only actionable period.

### 9. Inheritance and population

<i class="fa-solid fa-circle-check"></i> **Finding 10: incidence derived from the founding cohort.** No prevalence or incidence figure exists for WT6 as a named entity. Derived estimate *[computational, this work]*: REST accounts for **2.33% of Wilms tumour** (13/558, exact binomial 95% CI **1.25% to 3.95%**). Applied to 500 to 650 new Wilms tumours per year in the United States, this predicts **6 to 26 REST-related cases per year**. Against an overall Wilms tumour incidence of roughly 0.8 per 100,000 children per year, WT6 incidence is on the order of 0.02 per 100,000 children per year. These are derived figures, not registry observations.

Independent cohorts reproduce the ~2% rate. [PMID: 37427114](https://pubmed.ncbi.nlm.nih.gov/37427114/): "The REST gene, classified as a putative tumor suppressor, is affected in 2% of WTs." [PMID: 42123644](https://pubmed.ncbi.nlm.nih.gov/42123644/), a Russian multicentre series: "Twenty-five mutations in eight genes were found in 17% (n = 23) of patients: WT1 (n = 10), TRIM28 (n = 4), REST (n = 3), CHEK2 (n = 3), BRCA2 (n = 2), NF1 (n = 1), RAD50 (n = 1), and CDC73 (n = 1)." That places REST third among Wilms predisposition genes at 3/134 = 2.2%.

**Inheritance pattern.** Autosomal dominant (**HP:0000006**). Four of the 13 index carriers were familial; the remaining nine were non-familial, which includes both de novo variants and unascertained family history.

<i class="fa-solid fa-triangle-exclamation"></i> **Penetrance. Incomplete and probably low, but not quantified for REST.** No penetrance estimate has been published. Two independent arguments support low penetrance. First, the carrier-frequency bound (zero carriers in 62,305 controls gives a one-sided 95% upper bound near **1 in 20,800**) combined with only 6 to 26 cases per year implies most carriers never develop a tumour. Second, in the closest comparable gene, unaffected transmitting parents are the rule: [PMID: 40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/) reports 17 parents carried the DIS3L2 variant and only 1 had a past Wilms tumour, concluding "WT penetrance is likely low". Counselling should state incomplete penetrance explicitly instead of quoting a high figure. **This is the single largest evidence gap for WT6.**

**Expressivity.** Variable. The same gene produces isolated unilateral Wilms tumour, bilateral disease, nephroblastomatosis without tumour, gingival fibromatosis (allelic, last-exon alleles), and asymptomatic carriage. Expressivity is partly determined by variant position (Branch A) and partly unexplained.

**Genetic anticipation. Not applicable.** REST is not a repeat expansion gene and no anticipation has been reported.

**Germline mosaicism.** Not reported for REST. **Not available.** It cannot be excluded and should be considered when a de novo variant recurs in a sibling.

**Founder effects.** None reported. The 11 discovery variants were all different, which argues against a founder allele. **Not available.**

**Consanguinity. Not applicable.** The disease is dominant and biallelic loss appears to be lethal.

**Carrier frequency.** Upper bound ~**1 in 20,800** from 0/62,305 controls *[computational, this work]*. For scale, germline DROSHA loss-of-function variants in the same class are estimated at 1 in 3,875 to 1 in 4,843 ([PMID: 39992227](https://pubmed.ncbi.nlm.nih.gov/39992227/)).

**Population demographics.** No ethnic or geographic enrichment is known. The discovery cohorts were predominantly European and the CCSS replication cohort was 5105 of 5451 European, so **non-European populations are under-ascertained** and any apparent absence elsewhere is an ascertainment artefact. **Sex ratio: not available** for REST carriers. Sporadic Wilms tumour has a slight female excess, and one prospective Danish cohort found WT predisposing variants, Beckwith-Wiedemann spectrum or macrosomia exclusively in female patients ([PMID: 37019617](https://pubmed.ncbi.nlm.nih.gov/37019617/)), with a REST variant among the three pathogenic germline findings, but n = 24 is too small to establish a sex ratio for REST.

### 10. Diagnostics

Abdominal ultrasound (**NCIT:C71375 Transabdominal Ultrasound**) is the first-line test for both presentation and surveillance. CT or MRI stages the tumour and assesses the contralateral kidney, which matters more than usual in a predisposed child. Chest CT detects pulmonary metastases. [PMID: 43036296](https://pubmed.ncbi.nlm.nih.gov/43036296/) illustrates the pathway *[human clinical]*: "Imaging, particularly abdominal ultrasound and computed tomography (CT) scan, revealed a massive left renal tumor."

No diagnostic biochemical marker exists. Urinalysis may show haematuria. Baseline renal function matters before nephrectomy. No specific enzyme assay applies. **Biomarkers: not available.** There is no circulating biomarker for Wilms tumour or for REST carriage, and no FDA-recognised biomarker for this disease. Functional tests and electrophysiology are **not applicable**.

Histopathology shows classic triphasic nephroblastoma (blastemal, epithelial, stromal). The finding that most directly suggests a predisposition is **nephrogenic rests or nephroblastomatosis in the adjacent parenchyma**, together with bilateral or multifocal disease. Anaplasia is a risk-stratifying feature and is not specifically associated with REST.

<i class="fa-solid fa-dna"></i> **Recommended genetic testing approach: germline testing of blood or saliva, not tumour tissue.** The somatic null makes this a hard requirement: 0 somatic REST mutations in 657 unselected Wilms tumours, so tumour-only sequencing will not find WT6.

| Modality | Utility for REST |
|---|---|
| Gene panel (Wilms/renal tumour predisposition) | First-line. Must include WT1, REST, TRIM28, CTR9, DIS3L2, DICER1, DROSHA, DGCR8, CDC73, NYNRIN, FBXW7, BRCA2, PALB2, TP53, BUB1B, AMER1, GPC3, NSD1 plus 11p15 methylation analysis |
| WES | The discovery modality ([PMID: 26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/)); detects point variants |
| WGS | Detects point variants plus the structural variants that panels with poor CNV calling miss |
| Single gene testing | Only for cascade testing once a familial variant is known |
| **Chromosomal microarray** | **Required, not optional.** 16 large 4q12 CNVs in ClinVar; contiguous deletions removing REST and KIT are a documented cause. Sequencing-only strategies will miss these |
| MLPA | Alternative for targeted exon-level dosage analysis of REST |
| Karyotyping | Low yield; superseded by CMA |
| FISH | Only to confirm a known 4q12 deletion or test relatives |
| Mitochondrial DNA testing | **Not applicable** |
| Repeat expansion testing | **Not applicable** |

<i class="fa-solid fa-triangle-exclamation"></i> **Clinical flag:** a child with Wilms tumour or nephroblastomatosis plus piebaldism or hypopigmented patches should go to CMA first. [PMID: 41933220](https://pubmed.ncbi.nlm.nih.gov/41933220/) documents exactly this: "a child with piebaldism had a WT-associated REST deletion identified early through critical clinical thinking and expedited microarray."

**Variant interpretation rules specific to REST** *[computational, this work]*: a truncating variant 5' of **c.933** gives NMD-competent true haploinsufficiency with strong PVS1; a truncating variant in the last exon 3' of zinc finger 8 escapes NMD, retains DNA binding and should be evaluated for the dominant-negative gingival fibromatosis mechanism; a **missense variant carries no constraint-based prior (missense z 0.82), so PP2 should not be applied** and functional or segregation evidence is required.

**Omics-based diagnostics.** RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy are **not established** for WT6. No episignature has been described. **Not available.**

**Clinical criteria.** There are **no formal diagnostic criteria** for WT6. The diagnosis is made by finding a pathogenic germline REST variant in a child with Wilms tumour or nephroblastomatosis, or by cascade testing of a relative. Features that should trigger germline testing: bilateral or multifocal Wilms tumour; nephroblastomatosis or nephrogenic rests; family history of Wilms tumour; unusually young age at diagnosis; any associated pigmentary anomaly or gingival overgrowth.

| Differential | Distinguishing features |
|---|---|
| WAGR / WT1-related (Denys-Drash, Frasier) | Aniridia, genitourinary anomalies, nephropathy. REST carriers have none of these. WT1 drives a stereotyped 11p LOH pathway ([PMID: 40340749](https://pubmed.ncbi.nlm.nih.gov/40340749/)) |
| Beckwith-Wiedemann spectrum | Overgrowth, macroglossia, hemihypertrophy, 11p15 methylation defect; prevalence >1:10,000 ([PMID: 41126215](https://pubmed.ncbi.nlm.nih.gov/41126215/)) |
| DIS3L2 (Perlman syndrome in biallelic form) | Heterozygous carriers also lack recognisable features, so distinguished only by sequencing ([PMID: 40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/)) |
| TRIM28, CTR9, NYNRIN, FBXW7 predisposition | Non-syndromic like REST; distinguished only by the gene. TRIM28 tumours are epithelial-predominant with TRIM28 immunohistochemistry loss ([PMID: 37792584](https://pubmed.ncbi.nlm.nih.gov/37792584/)) |
| DICER1 / DROSHA / DGCR8 | Pleuropulmonary blastoma, pineoblastoma, thyroid and ovarian tumours in the DICER1 spectrum |
| AMER1 / osteopathia striata with cranial sclerosis | Metaphyseal striations, macrocephaly ([PMID: 38801192](https://pubmed.ncbi.nlm.nih.gov/38801192/)) |
| Simpson-Golabi-Behmel (GPC3), Sotos (NSD1) | Overgrowth syndromes with distinct dysmorphology |
| Mesoblastic nephroma, clear cell sarcoma, rhabdoid tumour, renal cell carcinoma | Distinguished histologically |
| Sporadic Wilms tumour | The default. Unilateral, no family history, no rests |

**Screening of asymptomatic individuals.** Cascade testing of first-degree relatives is the main screening modality once a familial variant is identified. Newborn screening and population carrier screening are **not indicated** given the rarity and the low penetrance. Prenatal testing and preimplantation genetic diagnosis are technically available for a known familial variant; their use is a family decision complicated by the low penetrance and the high curability of the tumour.

### 11. Outcome and prognosis

No WT6-specific survival data exist. **Not available as a disease-specific figure.** The applicable outcomes are those of Wilms tumour and of its precursor.

| Outcome | Figure | Source |
|---|---|---|
| Wilms tumour overall 5-year survival | >90% in high-income settings | general Wilms literature |
| Nephroblastomatosis 10-year event-free survival | 77.4% | [PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/) |
| Nephroblastomatosis 10-year nephroblastoma-free survival | 80.7% | as above |
| Nephroblastomatosis 10-year overall survival | 92.0% | as above |
| Progression from precursor to tumour on watch-and-wait | 3/26 (11.5%) | as above |
| Nephron-sparing surgery rate in that series | 71% | as above |

[PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/) reports: "Prognosis was favorable: 10-year event-free, nephroblastoma-free, and overall survival rates were 77.4%, 80.7%, and 92.0%, respectively." A representative modern treatment course ([PMID: 43036296](https://pubmed.ncbi.nlm.nih.gov/43036296/)): "Initial 6-week chemotherapy (vincristine, actinomycin-D, and doxorubicin) was highly effective, leading to a 93% reduction in tumor volume and complete resolution of lung metastases."

**Mortality.** Disease-specific mortality follows Wilms tumour. Deaths are from metastatic or relapsed disease, concentrated in high-stage and anaplastic tumours. In the comparator DIS3L2 cohort, 4 of 34 children died and 3 relapsed or developed a second primary.

**Morbidity and disability.** Driven by treatment. Nephrectomy reduces renal reserve, which matters disproportionately in a predisposed child who may later need contralateral surgery. Anthracycline cardiotoxicity where doxorubicin is used. Radiotherapy-related late effects where radiation is given. Acute kidney injury is common during pediatric kidney tumour treatment and is associated with later chronic kidney disease ([PMID: 39966140](https://pubmed.ncbi.nlm.nih.gov/39966140/)). **No ICF-coded disability data for WT6. Not available.**

**Quality of life.** **No EQ-5D, SF-36 or PROMIS data for REST carriers. Not available.** The distinctive burden relative to sporadic Wilms tumour is years of 3- to 4-monthly imaging in a well child and the family implications of a dominant result.

**Complications.** Bilateral or metachronous contralateral tumour (the main predisposition-specific complication), metastasis (predominantly pulmonary), relapse, and chronic kidney disease after bilateral surgery.

**Prognostic factors.** Standard Wilms tumour factors apply: stage, histology (anaplasia), age at diagnosis, tumour volume and response to preoperative chemotherapy. [PMID: 42849494](https://pubmed.ncbi.nlm.nih.gov/42849494/) establishes age as independently adverse: "The effect of age as a continuous variable was significantly associated with worse prognosis for event-free and overall survival after accounting for differences in disease stage and histology." Loss of heterozygosity at 1p/16q and 1q gain are the established molecular prognostic markers.

<i class="fa-solid fa-circle-question"></i> **Is REST genotype itself prognostic? Unknown.** No study has compared outcomes of REST-mutant against REST-wild-type Wilms tumours. The comparator gene offers a cautionary signal: [PMID: 40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/) found 11 of 34 DIS3L2 carriers with metastases (32%) and 8 with high-risk histology (24%). Whether REST carriers show similar enrichment has not been tested and should not be assumed.

### 12. Treatment

**There is no REST-specific therapy.** A child with WT6 receives the same risk-stratified treatment as any child with Wilms tumour. The genotype changes surveillance, surgical planning and family testing, not the drugs.

| Agent | NCIT | CHEBI | Role |
|---|---|---|---|
| Vincristine | NCIT:C933 | CHEBI:28445 | Microtubule inhibitor; backbone of all regimens |
| Dactinomycin (actinomycin-D) | NCIT:C412 | CHEBI:27666 | Transcription inhibitor; backbone of all regimens |
| Doxorubicin | NCIT:C456 | CHEBI:28748 | Anthracycline; added for higher stage or risk |
| Cyclophosphamide | NCIT:C405 | not resolved | High-risk and relapse regimens |
| Etoposide | NCIT:C491 | not resolved | High-risk and relapse regimens |
| Carboplatin | NCIT:C1282 | not resolved | High-risk and relapse regimens |

Standard protocols: **SIOP 2016 Umbrella** (preoperative chemotherapy then surgery) and the **COG AREN** series (primary surgery then chemotherapy).

**Pharmacogenomics.** No REST-specific pharmacogenomic interaction. **Not applicable.** General pediatric oncology pharmacogenomics applies, including anthracycline cardiotoxicity risk alleles relevant to doxorubicin exposure.

**Surgical and interventional.** **Nephrectomy (NCIT:C15284)** for unilateral disease. **Partial nephrectomy / nephron-sparing surgery (NCIT:C51928)** is preferentially considered in predisposed children because of bilateral and metachronous risk: nephron-sparing surgery was performed in 71% of the SIOP/GPOH nephroblastomatosis series ([PMID: 42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/)). **Radiation therapy (NCIT:C15313)** for higher stage and unfavourable histology. There is an argument for restraint in a carrier whose contralateral kidney remains at risk, which is reasoning from mechanism and not trial evidence.

**Advanced therapeutics.** **Gene therapy, cell therapy, RNA therapy, targeted therapy and immunotherapy: none exists for WT6. Not available.** No clinical trial targets REST or WT6 specifically. Carriers are eligible for the general Wilms tumour protocols (COG AREN03B2 biology and classification study and its successors, SIOP Umbrella 2016).

<i class="fa-solid fa-lightbulb"></i> Mechanistically, the therapeutic idea with the clearest rationale is **raising residual REST protein in heterozygotes by inhibiting its SCF-beta-TrCP-mediated degradation** (BTRC and FBXW11, the two highest-confidence STRING partners at 0.999 and 0.989). This is a hypothesis generated by this analysis, not an existing therapy, and has not been tested. REST-directed strategies described in the literature (microRNA modulation, small molecules, complex-disrupting compounds, [PMID: 41239142](https://pubmed.ncbi.nlm.nih.gov/41239142/)) were developed for neurological indications and aim to modulate REST, not to restore it in a haploinsufficient kidney.

**Supportive care and treatment strategy.** Standard pediatric oncology supportive care: antiemetics, nutritional support, infection prophylaxis, pain control, blood product support. No WT6-specific rehabilitation need. Long-term follow-up for renal function, cardiac function after anthracycline, and growth. Treatment is risk-stratified by stage and histology using COG or SIOP algorithms. The genotype-driven modifications are a lower threshold for nephron-sparing surgery, careful assessment of the contralateral kidney at every step, and immediate family cascade testing. **Genetic counselling (NCIT:C15240)** is part of management.

### 13. Prevention

<i class="fa-solid fa-circle-check"></i> **Finding 12: WT6 falls under the updated AACR surveillance guidelines for emerging Wilms tumour predisposition genes.**

**Primary prevention does not exist for WT6.** The initiating lesion is germline and the triggering event is a stochastic somatic mutation during a developmental window that is complete before birth. Nothing in current practice prevents tumour formation. The only primary-prevention option is reproductive: prenatal diagnosis or preimplantation genetic diagnosis for a known familial variant, which prevents transmission instead of disease.

**Secondary prevention is the whole of practical prevention.** [PMID: 39466169](https://pubmed.ncbi.nlm.nih.gov/39466169/) *[human clinical]*: "Recently, members of the AACR Pediatric Cancer Working Group met to update surveillance guidelines for patients with a predisposition to Wilms tumors with a review of recently published evidence and risk estimates." The guideline explicitly covers the situations REST families present with, including family history of Wilms tumour with no identified gene, and bilateral tumours. It also captures why REST carriers are hard to find clinically: "In general, variants in these genes are less likely to be associated with other phenotypic features."

**Surveillance protocol** as applied to this gene class: **abdominal ultrasound (NCIT:C71375) every 3 to 4 months**, from identification of carrier status (or birth) until about **age 7**, after which the nephrogenic risk window has closed. Encoded as **NCIT:C15722 Patient Observation** plus NCIT:C71375, since NCIT has no dedicated cancer-predisposition-surveillance term. The aim is stage reduction and preservation of renal parenchyma, not risk reduction.

**Tertiary prevention.** Nephron-sparing surgery where feasible; contralateral kidney monitoring after a first tumour; restraint with radiotherapy where the contralateral kidney remains at risk; long-term renal function follow-up.

**Genetic screening.** Cascade testing of first-degree relatives (**NCIT:C15240 Genetic Counseling**). Newborn and population carrier screening are **not indicated**.

**Risk stratification.** No validated risk model for REST carriers. **Not available.** Carriers with a contiguous 4q12 deletion, a family history of affected relatives, or existing nephroblastomatosis are reasonably regarded as higher risk, which is clinical judgement and not a validated model.

**Immunization, behavioural interventions, public health and environmental interventions, prophylactic medication: not applicable.** No vaccine, lifestyle modification, environmental control or chemoprophylaxis is relevant to a Mendelian pediatric predisposition.

### 14. Other species and natural disease

| Species | NCBI Taxon | Gene | NCBI Gene ID |
|---|---|---|---|
| Homo sapiens | 9606 | REST | 5978 |
| Mus musculus | 10090 | Rest | 19712 |
| Rattus norvegicus | 10116 | Rest | 29089 |
| Danio rerio | 7955 | rest | 541505 |

REST is conserved across vertebrates. The RE1 element and REST-mediated repression are vertebrate innovations; invertebrates (Drosophila, C. elegans) have no REST orthologue, which limits comparative models to vertebrates.

**Natural disease in other species.** **No naturally occurring REST-related Wilms tumour predisposition has been reported in any species.** OMIA records no REST-associated phenotype. **Not available.**

**Breed. Not applicable.** No VBO breed association exists.

**Veterinary relevance.** Nephroblastoma occurs naturally in several species, notably pigs, chickens and occasionally dogs and cats, and rat nephroblastoma has its own NCIT term (NCIT:C60478). **None of these has been linked to REST.** The veterinary relevance of WT6 is nil at present.

<i class="fa-solid fa-circle-xmark"></i> **Comparative pathology.** The striking comparative observation is a negative one: species in which Rest is disrupted do not develop nephroblastoma. Mice show lens, gut and pigmentary phenotypes; zebrafish show behavioural phenotypes; neither shows a renal tumour. This suggests either that the mouse nephrogenic window is too short to allow a second hit to be realised, or that an additional human-specific context is required.

**Evolutionary conservation.** The mechanism (RE1 binding, CoREST and SIN3 recruitment) is conserved across vertebrates, and embryonic lethality of the null is conserved in mouse. The *disease* is not conserved.

**Zoonotic potential and cross-species transmission. Not applicable.** WT6 is a germline genetic condition and is not transmissible.

### 15. Model organisms

<i class="fa-solid fa-circle-check"></i> **Finding 6: Rest-null mice are embryonically lethal and conditional models reproduce the non-renal features, but no model develops Wilms tumour.**

| Model | Phenotype | PMID |
|---|---|---|
| Conventional Rest knockout (mouse) | Mid-gestation embryonic lethality with apoptosis and malformations in non-neural tissues, derepression of REST target genes | [10376008](https://pubmed.ncbi.nlm.nih.gov/10376008/) |
| Sox1-Cre; Rest fl/fl (neural tissue CKO) | Postnatal lens abnormality with upregulated Notch signalling and downregulated c-Maf and Prox1, early-onset cataract | [27631609](https://pubmed.ncbi.nlm.nih.gov/27631609/) |
| Neural-crest-specific CKO (homozygous) | Neonatally lethal from gastrointestinal distension with reduced acetylcholinesterase activity in the myenteric plexus | [25135772](https://pubmed.ncbi.nlm.nih.gov/25135772/) |
| Neural-crest-specific CKO (heterozygous) | White spotting coat from reduced embryonic melanoblast number | [25818501](https://pubmed.ncbi.nlm.nih.gov/25818501/) |
| Brain CKO | No effect on in vivo brain development; neuronal gene derepression is in vitro-specific | [22241837](https://pubmed.ncbi.nlm.nih.gov/22241837/) |
| Sox1-Cre CKO (autonomic) | Altered stimulus-induced vagal nerve response, parasympathetic effects in stomach and heart | [33211397](https://pubmed.ncbi.nlm.nih.gov/33211397/) |
| Zebrafish rest mutant | Viable; erratic swimming and atypical spatial preference in a novel environment; no renal phenotype | [25712696](https://pubmed.ncbi.nlm.nih.gov/25712696/) |

The conventional null forces all in vivo work onto conditional alleles. [PMID: 25135772](https://pubmed.ncbi.nlm.nih.gov/25135772/) states the constraint directly: "Rest null mice have embryonic lethality which prevents further investigations of the functions of the Rest gene in vivo." Zebrafish (Danio rerio, NCBITaxon:7955) rest mutants are viable: "Adult rest mutants of both sexes showed abnormal behaviors in a novel environment including increased vertical swimming, erratic swimming patterns and a proclivity for the tank walls" ([PMID: 25712696](https://pubmed.ncbi.nlm.nih.gov/25712696/)). Rat (Rattus norvegicus, NCBITaxon:10116) has no published Rest disease model. **Not available.**

**In vitro.** The functional assays that established pathogenicity were transcriptional repression assays showing that the Wilms-associated zinc-finger variants "compromise REST transcriptional repression" ([PMID: 26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/)) *[in vitro]*. REST knockdown and knockout have been performed in HeLa ([PMID: 36984538](https://pubmed.ncbi.nlm.nih.gov/36984538/)), A549 lung adenocarcinoma ([PMID: 35367201](https://pubmed.ncbi.nlm.nih.gov/35367201/)) and 22rv1 prostate cells ([PMID: 38542313](https://pubmed.ncbi.nlm.nih.gov/38542313/)); all are cancer-cell contexts unrelated to nephrogenesis. **No REST-mutant kidney organoid or iPSC-derived nephron progenitor model has been published.**

| Human feature | Recapitulated? | Model |
|---|---|---|
| Embryonic lethality of biallelic loss | <i class="fa-solid fa-circle-check"></i> Yes | Rest-null mouse ([PMID: 10376008](https://pubmed.ncbi.nlm.nih.gov/10376008/)) |
| Pigmentary anomaly (white spotting / piebaldism) | <i class="fa-solid fa-circle-check"></i> Yes | Rest NCC-CKO heterozygote ([PMID: 25818501](https://pubmed.ncbi.nlm.nih.gov/25818501/)) |
| Gastrointestinal dysfunction | Yes in a model, but not a reported human WT6 feature | Rest NCC-CKO ([PMID: 25135772](https://pubmed.ncbi.nlm.nih.gov/25135772/)) |
| Cataract | Yes in a model, but not a reported human WT6 feature | Sox1-Cre Rest CKO ([PMID: 27631609](https://pubmed.ncbi.nlm.nih.gov/27631609/)) |
| Gingival fibromatosis | <i class="fa-solid fa-circle-xmark"></i> No | none |
| **Nephroblastoma** | <i class="fa-solid fa-circle-xmark"></i> **No. No mouse, rat or zebrafish Rest model has been reported to develop nephroblastoma.** | none |

The decisive limitation is that **the defining phenotype of the human disease has never been modelled**. Contributing reasons: mouse nephrogenesis ends shortly after birth and the progenitor window may be too brief for a second hit to be realised and expanded; haploinsufficiency in mouse may be better compensated; and the reported conditional alleles target neural and neural-crest lineages, not the metanephric mesenchyme. Mouse models also show phenotypes (cataract, gut dysmotility) that are not features of human WT6, so cross-species phenotype mapping must be done feature by feature.

**Resources.** MGI (mouse), RGD (rat), ZFIN (zebrafish), Alliance of Genome Resources, IMPC/KOMP and IMSR for allele availability, EMMA and MMRRC for strain distribution, Cellosaurus for cell lines.

---

## Supported and refuted hypotheses

### Supported

<i class="fa-solid fa-circle-check"></i> **H1. Germline REST inactivating variants cause Wilms tumour predisposition through haploinsufficiency plus a somatic second hit.** 13/558 against 0/62,305, Fisher p = 1.55e-6 and 2.27e-27; second hit in 2 tumours; 2.33% attributable fraction (95% CI 1.25-3.95%).

<i class="fa-solid fa-circle-check"></i> **H2. Variant position within REST determines which allelic phenotype a carrier develops.** Zinc-finger clustering for Wilms alleles p = 3.7e-6; gingival fibromatosis last-exon clustering Mann-Whitney p = 9.9e-4, rank-biserial 0.80, Fisher p = 2.0e-3.

<i class="fa-solid fa-circle-check"></i> **H3. REST is a dosage-sensitive gene whose heterozygous loss is strongly selected against, more so than any other Wilms predisposition gene.** LOEUF 0.156, 1 observed / 30.4 expected, pLI 0.99999831, below WT1 (0.237) and TRIM28 (0.165).

<i class="fa-solid fa-circle-check"></i> **H4. Complete REST loss is cell-lethal, so the second hit is never a biallelic deletion.** Mouse null lethality; 0/129 homozygous deletions against 30/129 shallow losses in TARGET.

<i class="fa-solid fa-circle-check"></i> **H5. REST acts as the targeting subunit for CoREST and SIN3 corepressor complexes and has no catalytic activity of its own.** STRING combined scores: RCOR1 0.998, HDAC1 0.991, SIN3A 0.978, KDM1A 0.915.

### Refuted or ruled out

<i class="fa-solid fa-circle-xmark"></i> **H6. REST is a recurrent sporadic somatic driver in Wilms tumour. REFUTED.** 0 somatic mutations in 657 TARGET samples; 95% upper bound 2.9%. Entry to the disease is through the germline, and tumour-only sequencing will miss WT6.

<i class="fa-solid fa-circle-xmark"></i> **H7. Kidney-specific REST expression explains the tissue specificity. REFUTED.** GTEx places kidney cortex at rank 35 of 54 tissues (4.66 TPM) against an all-tissue median of 9.05 TPM. The explanation is developmental timing.

<i class="fa-solid fa-circle-xmark"></i> **H8. REST missense variants carry a constraint-based prior of pathogenicity. REFUTED.** Missense z 0.82 against a constraint threshold of 3.09, observed/expected 0.947. PP2 should not be applied to REST.

---

## Evidence base

| PMID | Type | Contribution |
|---|---|---|
| [26551668](https://pubmed.ncbi.nlm.nih.gov/26551668/) | human clinical + in vitro | Founding WT6 study: 11 variants, 4 familial pedigrees, case-control counts, second hit in 2 tumours, domain clustering, functional repression assays |
| [27023775](https://pubmed.ncbi.nlm.nih.gov/27023775/) | corrigendum | Correction to the founding study |
| [34308104](https://pubmed.ncbi.nlm.nih.gov/34308104/) | human clinical | CCSS replication: REST with WT1 significantly enriched in Wilms survivors against other pediatric cancers |
| [37427114](https://pubmed.ncbi.nlm.nih.gov/37427114/) | human clinical | REST affected in 2% of WTs; documents Wilms tumour with gingival fibromatosis comorbidity in REST carriers |
| [42123644](https://pubmed.ncbi.nlm.nih.gov/42123644/) | human clinical | Russian cohort: REST third among predisposition genes, 3/134 patients |
| [32917767](https://pubmed.ncbi.nlm.nih.gov/32917767/) | human clinical | De novo 4q12 deletion encompassing REST causing diffuse hyperplastic perilobar nephroblastomatosis |
| [41933220](https://pubmed.ncbi.nlm.nih.gov/41933220/) | human clinical | Piebaldism as clinical flag for a REST deletion identified by expedited microarray |
| [33719663](https://pubmed.ncbi.nlm.nih.gov/33719663/) | human clinical + in vitro | All gingival fibromatosis alleles in the last exon; truncated REST impairs wild-type repression (dominant negative) |
| [28686854](https://pubmed.ncbi.nlm.nih.gov/28686854/) | human clinical | REST final-exon truncations cause hereditary gingival fibromatosis |
| [39466169](https://pubmed.ncbi.nlm.nih.gov/39466169/) | human clinical | AACR updated Wilms predisposition surveillance guidelines; the newer genes lack other phenotypic features |
| [40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/) | human clinical | DIS3L2 comparator cohort: median age 41 months, second hit in 19/20, no recognisable phenotype, low penetrance |
| [39992227](https://pubmed.ncbi.nlm.nih.gov/39992227/) | human clinical | DROSHA comparator: obligate second hit in all 8 tumours, carrier frequency 1:3,875 to 1:4,843 |
| [42053023](https://pubmed.ncbi.nlm.nih.gov/42053023/) | human clinical | Nephroblastomatosis natural history: 65% predisposition, 27% bilateral, 10-year survival, 71% nephron-sparing surgery |
| [43036296](https://pubmed.ncbi.nlm.nih.gov/43036296/) | human clinical | Modern SIOP Umbrella treatment course: 93% volume reduction on vincristine, actinomycin-D, doxorubicin |
| [40028679](https://pubmed.ncbi.nlm.nih.gov/40028679/) | human clinical | 10-15% of childhood renal tumours relate to predisposition syndromes |
| [42849494](https://pubmed.ncbi.nlm.nih.gov/42849494/) | human clinical | Age as an independent adverse prognostic factor in unilateral Wilms tumour |
| [39665570](https://pubmed.ncbi.nlm.nih.gov/39665570/) | human clinical | Tumour development differs by predisposition gene and developmental timing |
| [40340749](https://pubmed.ncbi.nlm.nih.gov/40340749/) | human clinical | 129 familial/bilateral WT cases: REST among predisposition genes; germline genetic against postzygotic imprinting mechanisms |
| [41126215](https://pubmed.ncbi.nlm.nih.gov/41126215/) | human clinical | Beckwith-Wiedemann spectrum, main differential diagnosis |
| [37019617](https://pubmed.ncbi.nlm.nih.gov/37019617/) | human clinical | Prospective Danish WT cohort with a REST variant segregating in the only family with Wilms tumour history |
| [37792584](https://pubmed.ncbi.nlm.nih.gov/37792584/) | human clinical | TRIM28 comparator: biallelic inactivation, germline events in 46%, rests carry the same alterations |
| [39966140](https://pubmed.ncbi.nlm.nih.gov/39966140/) | human clinical | Acute kidney injury during pediatric kidney tumour treatment and later chronic kidney disease |
| [38801192](https://pubmed.ncbi.nlm.nih.gov/38801192/) | human clinical | AMER1 / osteopathia striata with cranial sclerosis, differential diagnosis |
| [41239142](https://pubmed.ncbi.nlm.nih.gov/41239142/) | review / in vitro | REST binds chromatin and recruits chromatin-modifying enzymes; therapeutic strategies |
| [37892159](https://pubmed.ncbi.nlm.nih.gov/37892159/) | review | REST biology in neural and non-neural tissue |
| [36283507](https://pubmed.ncbi.nlm.nih.gov/36283507/) | review | REST as context-dependent tumour suppressor or oncogene |
| [37517069](https://pubmed.ncbi.nlm.nih.gov/37517069/) | review | REST nuclear mislocalisation in neurological disease (different context) |
| [40006989](https://pubmed.ncbi.nlm.nih.gov/40006989/) | computational | REST in virus infection; unrelated to Wilms predisposition |
| [10376008](https://pubmed.ncbi.nlm.nih.gov/10376008/) | model organism | Rest-null mouse embryonic lethality with non-neural malformations |
| [25818501](https://pubmed.ncbi.nlm.nih.gov/25818501/) | model organism | Heterozygous Rest NCC-CKO white spotting from reduced melanoblasts |
| [25135772](https://pubmed.ncbi.nlm.nih.gov/25135772/) | model organism | Rest NCC-CKO gastrointestinal distension; null lethality blocks in vivo study |
| [27631609](https://pubmed.ncbi.nlm.nih.gov/27631609/) | model organism | Sox1-Cre Rest CKO early-onset cataract with Notch upregulation |
| [22241837](https://pubmed.ncbi.nlm.nih.gov/22241837/) | model organism | Rest CKO brain development unaffected; derepression is in vitro-specific |
| [33211397](https://pubmed.ncbi.nlm.nih.gov/33211397/) | model organism | Sox1-Cre Rest CKO altered vagal nerve response |
| [29536271](https://pubmed.ncbi.nlm.nih.gov/29536271/) | model organism | Conditional Rest ablation: primitive endoderm differentiation, lens, NCC phenotypes |
| [25712696](https://pubmed.ncbi.nlm.nih.gov/25712696/) | model organism | Zebrafish rest mutant erratic swimming and atypical spatial preference |
| [38542313](https://pubmed.ncbi.nlm.nih.gov/38542313/) | in vitro | REST overexpression represses EMT and decreases aggressiveness in prostate cancer cells |
| [36984538](https://pubmed.ncbi.nlm.nih.gov/36984538/) | in vitro | REST silencing in HeLa derepresses RE1-containing neuronal genes |
| [35367201](https://pubmed.ncbi.nlm.nih.gov/35367201/) | in vitro | REST inactivation required for neuroendocrine transformation of lung adenocarcinoma |
| [33562123](https://pubmed.ncbi.nlm.nih.gov/33562123/) | in vitro | MYCN represses REST in anaplastic Wilms tumour cell lines; REST as presumptive WT suppressor |

**How the evidence fits together.** The human clinical evidence establishes association (case-control enrichment, familial segregation, independent cohorts at ~2%). The in vitro evidence establishes that the variants break the protein's function and shows how two classes of truncation break it differently. The model organism evidence establishes that complete loss is lethal and that heterozygous loss produces pigmentary and neural-crest phenotypes, and it fails to produce the tumour, which is the one place where the models do not support the human picture. The computational evidence (constraint, somatic null, expression, interaction network) supplies the quantitative scaffolding: how intolerant the gene is, which molecular partners the mechanism runs through, and which explanations for tissue specificity are excluded.

**Where the literature challenges the findings.** [PMID: 22241837](https://pubmed.ncbi.nlm.nih.gov/22241837/) reports that Rest conditional knockout did not affect in vivo brain development and that neuronal gene derepression is in vitro-specific. That is a direct caution against assuming step 5 of the causal chain holds in vivo in any tissue, which is why that step is marked inferred. [PMID: 36283507](https://pubmed.ncbi.nlm.nih.gov/36283507/) notes REST acts as either suppressor or oncogene depending on tumour type, so the tumour-suppressor role established for Wilms tumour does not generalise.

**Computational resources queried in this work (all 2026-12-03):** ClinVar via NCBI E-utilities (850 REST records), gnomAD v4 GraphQL (constraint for 10 Wilms genes), cBioPortal TARGET `wt_target_2018_pub` (657 samples, 102 exomes, 129 GISTIC calls), GTEx v2 API with datasetId gtex_v8 (54 tissues), STRING v12 (20 partners), Ensembl ENST00000309042 (CDS exon structure), HPO annotation API (ontology.jax.org), OLS4 (56 ontology term lookups across HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO).

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No penetrance estimate exists for REST carriers.** This is the largest gap. Everything quantitative about carrier risk in this report is inferred from carrier-frequency bounds or borrowed from comparator genes in the same mechanistic class (DIS3L2, DROSHA). A knowledge base entry should carry "incomplete, not quantified" and no number.

<i class="fa-solid fa-triangle-exclamation"></i> **Sample sizes are small.** The founding evidence rests on 13 carriers. The 95% CI on the attributable fraction (1.25% to 3.95%) is correspondingly wide, and the 6 to 26 annual case estimate inherits that width.

<i class="fa-solid fa-triangle-exclamation"></i> **Steps 5 to 7 of the causal chain are inferred, not demonstrated.** No experiment has shown REST target derepression in a nephron progenitor, in any species. The chain is mechanistically coherent and consistent with all available data, and the kidney-specific links are reasoning, not measurement.

<i class="fa-solid fa-triangle-exclamation"></i> **Ascertainment is European-weighted.** The discovery and CCSS replication cohorts were predominantly European, so population differences cannot be assessed and the apparent absence of WT6 elsewhere is an ascertainment artefact.

<i class="fa-solid fa-triangle-exclamation"></i> **No animal model reproduces the tumour**, so the causal chain cannot currently be tested experimentally end to end.

<i class="fa-solid fa-triangle-exclamation"></i> **The somatic null is power-limited.** 0/102 exomes excludes a somatic rate above ~3% but is consistent with the ~2% predicted by the germline model. The TARGET cohort cannot prove the absence of rare somatic REST mutation.

<i class="fa-solid fa-triangle-exclamation"></i> **The gnomAD constraint comparison covers 10 of 19 attempted genes.** Nine genes (FBXW7, PALB2, BRCA2, TP53, BUB1B, AMER1, SIX1, GPC3, NSD1) returned non-JSON responses consistent with rate limiting and were excluded. The REST ranking is against the 10 that returned records.

<i class="fa-solid fa-triangle-exclamation"></i> **This analysis used public databases and PubMed abstracts.** OMIM full text, HGMD, COSMIC and DECIPHER were not directly accessible, and full-text papers were not retrieved, so some case-level detail in the primary literature is not captured here.

<i class="fa-solid fa-circle-question"></i> **Open questions with no current evidence:** sex ratio among REST carriers; age-at-diagnosis distribution specific to REST; whether WT6 tumours show 11p15 loss of imprinting; whether REST genotype affects prognosis; whether germline mosaicism occurs.

<i class="fa-solid fa-triangle-exclamation"></i> **Three ontology coverage gaps** block complete annotation: HPO has no term for bilateral nephroblastoma (the most clinically distinctive feature of a predisposed carrier); NCIT has no dedicated term for cancer predisposition surveillance; MONDO has no Orphanet mapping for WT6.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **1. Measure penetrance.** Systematic testing of relatives in known REST families, with age-at-onset modelling, is the single most valuable study. The DIS3L2 cohort design ([PMID: 40481679](https://pubmed.ncbi.nlm.nih.gov/40481679/)) is the template: collect carriers through both affected probands and unaffected transmitting parents to avoid ascertainment inflation. Target n of at least 50 carriers across 15 families.

<i class="fa-solid fa-flask"></i> **2. Build the kidney model.** Six2-Cre or Wt1-Cre conditional Rest deletion with heterozygous and homozygous arms, assayed for persistent nephrogenic rests past the normal end of nephrogenesis and for tumour formation. This is the one experiment that would convert the causal chain from inference to demonstration, and no published model attempts it.

<i class="fa-solid fa-microscope"></i> **3. Identify the RE1 targets that matter in nephron progenitors.** REST ChIP-seq plus single-cell RNA-seq in human fetal kidney and in REST-mutant kidney organoids would test steps 5 to 7 directly and name the derepressed genes that keep progenitors in self-renewal.

<i class="fa-solid fa-chart-column"></i> **4. Test whether REST genotype is prognostic.** Compare stage, histology, metastasis rate and survival between REST-mutant and REST-wild-type Wilms tumours, given the 32% metastasis and 24% high-risk histology seen in the comparable DIS3L2 cohort.

<i class="fa-solid fa-database"></i> **5. Expand HPO annotation of OMIM:616806** beyond the single term HP:0002667 to include HP:0008643, HP:0000169, HP:0007544 and HP:0031500, and propose an HPO term for bilateral nephroblastoma, which currently cannot be encoded.

<i class="fa-solid fa-pills"></i> **6. Test the degradation hypothesis.** Whether inhibiting SCF-beta-TrCP (BTRC, FBXW11) raises residual REST protein in heterozygous cells is an experimentally tractable question with a therapeutic rationale, currently untested. The readout is RE1 occupancy and target repression in a REST-heterozygous nephron progenitor model, which depends on item 2 existing first.

<i class="fa-solid fa-dna"></i> **7. Check 11p15 status in WT6 tumours.** Whether REST-mutant tumours share the loss of imprinting typical of sporadic Wilms tumour, or follow an independent route like the WT1 11p LOH pathway described in [PMID: 40340749](https://pubmed.ncbi.nlm.nih.gov/40340749/), is unreported and answerable from existing banked material.

<i class="fa-solid fa-book-open"></i> **8. Register WT6 with Orphanet and add an NCIT term for cancer predisposition surveillance.** Both gaps block clean machine-readable annotation of the disease and of its only actionable intervention.


## Artifacts

- [OpenScientist final report](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](REST-Related_Wilms_Tumor_Predisposition-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 40 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37892159` *(abstract only)*: "The repressor element 1-silencing transcription factor (REST), or neuron-restrictive silencer factor (NRSF), is crucial for gene regulation since it binds to chromatin and recruits chromatin-modifying enzymes."
  - closest text in source: "The repressor element-1 (RE1) silencing transcription factor (REST), also known as neuron-restrictive silencer factor (NRSF) and X2 box repressor (XBR), was found to regulate gene transcription by binding to chromatin and recruiting chromatin-modifying enzymes"
- `PMID:36283507` *(abstract only)*: "The repressor element-1 (RE1) silencing transcription factor (REST), also known as neuron-restrictive silencer factor (NRSF) and X2 box repressor (XBR), was found to regulate gene transcription by binding to chromatin and recruiting chromatin-modifying enzymes."
  - closest text in source: "The RE-1 silencing transcription factor (REST), or neuron restrictive silencing factor (NRSF), was first identified as a repressor of neuronal genes in non-neuronal tissue"
- `PMID:42123644`: "The REST gene, classified as a putative tumor suppressor, is affected in 2% of WTs."
  - closest text in source: "| ID | M/F, Age at WT (Month) | UL/BL | Histology | Stage | Status, Age (Year) | Gene | Variant, Aminoacid, dbSNP or ClinVar ID | Type | ClinVar/ ACMG | Phenotype | | 105 [rowspan=2] | F, 6 [rowspan=2] | 2 [rowspan=2] | Epithelial [rowspan=2] | I [rowspan=2] | Alive, 5 [rowspan=2] | TRIM28 | c.839+1G>A ClinVar ID 3655749 | Spl | LP/P | Facial dysmorphism, genital anomalies [rowspan=2] | | CHEK2 | c.1100delC Thr367Metfs*15 | Fms | P/P | | 19 | M, 13 | 2 | Epithelial | I | Alive, 3 | TRIM28 | c.2004_2005del p.Cys669Profs*5 | Fms | -/LP | Congenital heart defects | | 65 | M, 30 | 2 | NBM/ Epithelial | I | Alive, 6 | TRIM28 | c.2268_2277del p.Ser756Argfs*17 | Fms | -/LP | Neurologic impairment, strabismus | | 82 | M, 41 | 2 | Epithelial | IV | Dead, 8 | TRIM28 | c.1162G>T p.Glu388* | Non | -/LP | Cognitive impairment, genital anomalies | | 11 | M, 80 | 1 | Complete necrosis | I | Alive, 8 | REST | c.534del Arg179Glufs*57 | Fms | -/LP | Bilateral retinal angiopathy, grade 2 obesity | | 72 | M, 25 | 1 | Blastemal | II | Alive, 20 | REST | c.831_832del Cys278Trpfs*18 rs869025310 | Fms | P/P | Facial dysmorphism, cognitive impairment | | 101 | F, 44 | 2 | Regressive/ Blastemal | I | Alive, 8 | REST | c.2668_2671del p.Glu891Profs*6 | Fms | P/P | Gingival fibromatosis, cerebral palsy | | 74 | F, 58 | 2 | Regressive/ NBM | V | Alive, 13 | NF1 | c.5624dup p.Asn1875fs ClinVar ID 4713153 | Fms | P/P | Multiple café-au-lait spots, scoliosis | | 5 | M, 9 | 2 | Blastemal | III | Alive, 2 | CDC73 | c.1A>G p.Met1Val rs1558276054 | Sl | P/P | Multiple congenital malformations | | 50 | F, 4 | 2 | Mixed/ND | I | Alive, 3 | BRCA2 | c.5286T>G p.Tyr1762* rs80358754 | Non | P/P | Polycystic kidney disease, axillary lipoma | | 20 | F, 39 | 1 | No operation | ND | Dead, 5 | RAD50 | c.1928_1931del p.Asp643Glyfs*30 | Fms | -/LP | Normal | | 1 | M, 32 | 1 | Regressive | I | Alive, 5 | CHEK2 | c.592+3A>T rs587782849 | Spl | P/LP | Spina bifida | | 71 | F, ND | 2 | NBM | V | Alive, 11 | CHEK2 | c.444+1G>A rs121908698 | Spl | P/P | Normal | ## Table 4 Epigenetic aberrations in patients with Wilms tumor suspected for BWS"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 17 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0031146` (2 mentions) - the report calls it "REST protein level is set by regulated proteolysis as well as by gene dosage"; GO calls it **SCF-dependent proteasomal ubiquitin-dependent protein catabolic process**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008643` (4 mentions) - the report calls it "Nephroblastomatosis / nephrogenic rests"; HP calls it **Nephroblastomatosis**
- `HP:0000790` (2 mentions) - the report calls it "Haematuria"; HP calls it **Hematuria**
- `HP:0009726` (1 mention) - the report calls it "Renal neoplasm (general)"; HP calls it **Renal neoplasm**
- `NCIT:C412` (1 mention) - the report calls it "Dactinomycin (actinomycin-D)"; NCIT calls it **Dactinomycin**, and lists "ACTINOMYCIN D" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.