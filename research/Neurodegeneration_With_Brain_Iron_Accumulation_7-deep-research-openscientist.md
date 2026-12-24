---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-12T18:45:08.018760'
end_time: '2026-12-12T19:24:46.129188'
duration_seconds: 2378.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodegeneration With Brain Iron Accumulation 7
  mondo_id: MONDO:0054763
  category: Genetic
  causal_genes: REPS1
  omim_id: OMIM:617916
  synonyms: NBIA7; REPS1-related neurodegeneration with brain iron accumulation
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
    timeout: 6900
provider_instance_url: https://www.openscientist.io
provider_job_id: c2f346ca-d7b4-4d56-8507-316cfdce9160
provider_job_url: https://www.openscientist.io/job/c2f346ca-d7b4-4d56-8507-316cfdce9160
run_metadata:
  job_id: c2f346ca-d7b4-4d56-8507-316cfdce9160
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
citation_count: 15
reference_validation:
  total_references: 31
  verified: 30
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.032
  quotes_checked: 14
  quotes_valid: 14
  relevance_assessed: 30
  on_topic: 4
  off_topic: 3
  off_topic_references:
  - PMID:40890756
  - PMID:41086885
  - PMID:42352319
  unresolved_references:
  - PMID:42506055
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 96
  verified: 87
  not_found: 0
  obsolete: 1
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 24
  labels_mismatched: 11
  mislabelled_terms:
  - term_id: MONDO:0054763
    reported_labels:
    - MONDO
    ontology_label: neurodegeneration with brain iron accumulation 7
  - term_id: HP:0003593
    reported_labels:
    - shared by 1 of 12 other subtypes
    - Infantile onset
    ontology_label: Infantile onset
  - term_id: HP:0001251
    reported_labels:
    - 8 of 12
    - Ataxia
    ontology_label: Ataxia
  - term_id: HP:0001272
    reported_labels:
    - 6 of 12
    - Cerebellar atrophy
    ontology_label: Cerebellar atrophy
  - term_id: HP:0002079
    reported_labels:
    - 2 of 12
    - Hypoplasia of the corpus callosum
    ontology_label: Hypoplasia of the corpus callosum
  - term_id: HP:0012675
    reported_labels:
    - 3 of 12
    - Iron accumulation in brain
    ontology_label: Iron accumulation in brain
  - term_id: HP:0002505
    reported_labels:
    - 3 of 12
    - Loss of ambulation
    ontology_label: Loss of ambulation
  - term_id: HP:0033643
    reported_labels:
    - raised VLCFA
    - Raised VLCFA
    ontology_label: Increased circulating very long-chain fatty acid concentration
  - term_id: NCIT:C15215
    reported_labels:
    - Deep brain stimulation of globus pallidus internus
    ontology_label: Cryosurgery
  - term_id: NCIT:C61928
    reported_labels:
    - Deferiprone (iron chelation)
    ontology_label: Rimantadine Hydrochloride
  - term_id: NCIT:C15345
    reported_labels:
    - Gastrostomy and nutritional support
    ontology_label: Ureterostomy
  labels_variant: 2
  obsolete_terms:
  - term_id: NCIT:C1858
    ontology_label: BMS-247550
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - UMLS
  - GARD
  - MGI
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodegeneration With Brain Iron Accumulation 7
- **MONDO ID:** MONDO:0054763 (if available)
- **Causal gene(s):** REPS1
- **OMIM:** OMIM:617916
- **Synonyms:** NBIA7; REPS1-related neurodegeneration with brain iron accumulation
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodegeneration With Brain Iron Accumulation 7** covering all of the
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

# Neurodegeneration with brain iron accumulation 7 (NBIA7, MONDO:0054763, OMIM:617916): a REPS1 disease entity resting on four patients and one fibroblast assay

## Summary

NBIA7 is an autosomal recessive, infantile-onset neurodegenerative disease caused by biallelic missense variants in **REPS1** (RALBP1 associated Eps domain containing 1, HGNC:9963, gene MIM 614825, ENSG00000135597, NCBIGene:85021, 6q24.3). REPS1 is an EH-domain adaptor of the clathrin-coated pit. The proposed mechanism is loss of S-palmitoylation of transferrin receptor 1 (TfR1/TFRC) with disturbed TfR1 recycling, which leads to iron accumulation in the brain, cerebellar atrophy with progressive ataxia, hypoplasia of the corpus callosum and loss of ambulation. The disease name is a serial number that does not name the gene, so the identifiers matter: MONDO:0054763 maps to OMIM:617916, UMLS:C4693583, MedGen:1647672 and GARD:0025969, and the gene in every one of those records is REPS1, not PANK2, C19orf12 or any other NBIA gene.

The entity is thin. The whole clinical description derives from two patients in one family reported in a single 2018 paper ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/)), plus a 2025 consanguineous Pashtun family carrying a second allele ([PMID: 40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/)). All 26 HPO annotations for OMIM:617916 come from the 2018 paper with frequencies written as n/2. There is no animal model, no natural history study, no therapy and no clinical trial. ClinVar holds 307 REPS1 variant records, of which exactly one is Pathogenic and 152 are of uncertain significance.

Four claims that circulate about this disease are contradicted by the analyses in this report. The only ClinVar Pathogenic allele, c.232G>C p.Val78Leu, is predicted tolerated by SIFT in 50 of 50 scored transcripts and benign by PolyPhen-2 (score 0.000) in 12 of 12, and sits at a residue that is valine in only 62.9% of 221 orthologues, with leucine (the disease allele) being the zebrafish and *Drosophila* wild type. REPS1 does not bind TfR1 directly: in a 16-node STRING network the shortest REPS1 to TFRC path is length 2, through the shared AP-2 and EPS15 core. The restriction of pathology to the brain is not explained by REPS1 expression, which the Human Protein Atlas classes as housekeeping with low tissue, low brain region and low cell type specificity; it is explained by the distribution of the TfR1 cargo, which serves neurons and maturing oligodendrocyte precursors but not mature oligodendrocytes. The OMIM and MedGen narrative describing dystonia, rigidity and choreoathetosis contains two terms (rigidity HP:0002063, choreoathetosis HP:0001266) that appear nowhere in the HPO annotation set derived from the same two patients, whose dominant picture is cerebellar.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. The disease is defined by biallelic REPS1 variants and was delineated from two patients

OMIM:617916 corresponds to MONDO:0054763 and to NCBIGene:85021 (REPS1, gene MIM 614825, ENSG00000135597, chr6:138,902,982-138,988,356, minus strand). The complete HPO annotation set for OMIM:617916 contains 26 terms and derives from one source, [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/), with every frequency expressed as n/2.

ClinVar lists 307 REPS1 variant records. Six carry an NBIA7 trait annotation. Exactly one is classified Pathogenic: NM_001286611.2(REPS1):c.232G>C (p.Val78Leu), VCV000503503, review status "no assertion criteria provided". That allele is absent from gnomAD v4 (0 of approximately 1.6 million alleles). A second candidate, NM_001286611.1:c.1460A>C (p.Lys487Thr), was reported in 2025 in a consanguineous Pashtun family ([PMID: 40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/)) with gnomAD v4 allele frequency 3.1e-6 (5 of 1,602,362 alleles, 0 homozygotes).

> "After studying fibroblast cell lines from subjects carrying both known and unreported biallelic mutations in CRAT and REPS1, we ascribe iron overload to the abnormal recycling of transferrin receptor (TfR1) and the reduction of TfR1 palmitoylation in NBIA." ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/))

p.Val78Leu falls inside EH domain 1 of REPS1 (UniProt Q96D71, residues 10-113), the module that binds NPF motifs of endocytic partners. By ClinGen-style criteria the gene-disease validity is **Limited**: two to three families, no segregating loss-of-function alleles, functional support from a single fibroblast study.

{{figure:plot_1.png|caption=NBIA7 phenotype frequencies from the 26-term HPO annotation set (all n/2, from PMID 29395073), with the REPS1 domain map showing p.Val78Leu inside EH domain 1 and p.Lys487Thr in the central linker, and gnomAD v4 constraint metrics.}}

### <i class="fa-solid fa-brain"></i> F2. The phenotype is cerebellar and developmental, with brain iron as one feature among several

Present in 2 of 2 patients: infantile onset (HP:0003593), ataxia (HP:0001251), cerebellar atrophy (HP:0001272), hypoplasia of the corpus callosum (HP:0002079), iron accumulation in brain (HP:0012675), delayed speech and language development (HP:0000750), loss of ambulation (HP:0002505).

Present in 1 of 2: dystonia (HP:0001332), leukodystrophy (HP:0002415), cerebral atrophy (HP:0002059), spinocerebellar tract degeneration (HP:0002503), dysarthria (HP:0001260), dysmetria (HP:0001310), tremor (HP:0001337), motor delay (HP:0001270), sensory neuropathy (HP:0000763), brisk reflexes (HP:0001348), lower limb spasticity (HP:0002061), axial hypotonia (HP:0008936), hypotonia (HP:0001252), dysphagia (HP:0002015), nystagmus (HP:0000639), pes cavus (HP:0001761), increased circulating very long-chain fatty acid concentration (HP:0033643).

Course is annotated progressive (HP:0003676) and inheritance autosomal recessive (HP:0000007). The weighting toward cerebellar and white matter involvement, with a structural component (corpus callosum hypoplasia), separates NBIA7 from the pallidal dystonia-dominant classic forms such as PKAN. The single observation of raised very long-chain fatty acids should be treated as a possible incidental or secondary finding, not an established biomarker.

### <i class="fa-solid fa-dna"></i> F3. REPS1 is under strong constraint against loss of function, and both disease alleles are missense

UniProt Q96D71 (796 aa) carries two EH domains (residues 10-113 and 285-374), an EF-hand (318-353) and 21 annotated phosphosites, with subcellular location "Membrane, clathrin-coated pit" and colocalization with ITSN1.

gnomAD v4 constraint for ENSG00000135597: 39 observed versus 100.9 expected predicted loss-of-function alleles, o/e = 0.386 (90% CI 0.299-0.505), pLI 0.865, LoF Z 5.23; missense o/e 0.848, Z 2.02. Across 4,315 gnomAD v4 REPS1 variants, 74 high-confidence pLoF alleles pass filters with summed allele frequency 1.94e-4 and **zero homozygotes**.

> "The RalBP1 associated Eps-homology domain protein, Reps1, is tyrosine-phosphorylated in response to EGF stimulation of cells." ([PMID: 9395447](https://pubmed.ncbi.nlm.nih.gov/9395447/))

Complete REPS1 loss of function is depleted in the population, which fits with biallelic null alleles being lethal or never observed and explains why both reported families carry missense alleles in or near the EH protein-interaction modules. If the predicted pLoF carrier frequency (q = 1.94e-4) were disease-relevant, biallelic pLoF birth prevalence would be 0.004 per 100,000, far below the observed case count and consistent with REPS1 contributing a negligible fraction of the combined recessive NBIA risk:

> "The combined estimated lifetime risk of all 13 investigated NBIA disorders is 0.88 (95% confidence interval 0.70-1.10) per 100,000 based on the global gnomAD dataset" ([PMID: 35180557](https://pubmed.ncbi.nlm.nih.gov/35180557/))

### <i class="fa-solid fa-circle-xmark"></i> F4. REPS1 and TfR1 are linked indirectly through the AP-2 and EPS15 module, with no direct interaction

STRING v12 top partners of REPS1 by combined score: BMP2K 0.999, RALBP1 0.999, AAK1 0.999, AP2S1 0.996, REPS2 0.995, AP2A1 0.993, AP2A2 0.991, AP2B1 0.976, AP2M1 0.967, CLINT1 0.953, SGIP1 0.909, DAB2 0.900, EPS15 0.872, ITSN1 0.831, RAB11FIP2 0.795. In a 16-node network containing REPS1 and TFRC, REPS1 has degree 14 and there is **no REPS1-TFRC edge**. TFRC connects instead to AP2B1, EPS15, AP2M1, DAB2, CLINT1, AP2S1, AP2A1 and RAB11FIP2, so the shortest REPS1 to TFRC path is length 2 through the shared coated-pit core.

GO annotations for Q96D71: GO:0006897 endocytosis, GO:0016197 endosomal transport, GO:0005905 clathrin-coated pit, GO:0005886 plasma membrane, GO:0017124 SH3 domain binding, GO:0005509 calcium ion binding, GO:0030674 protein-macromolecule adaptor activity.

> "In addition, Reps1 has the capacity to form a complex with the SH3 domains of the adapter proteins Crk and Grb2" ([PMID: 9395447](https://pubmed.ncbi.nlm.nih.gov/9395447/))

The TfR1 recycling defect in patient fibroblasts is therefore best read as an indirect consequence of a general perturbation of the AP-2 and EH-adaptor coated-pit module, with TfR1 as one cargo among many. This predicts that other AP-2 cargoes are mishandled in NBIA7, which has not been tested.

{{figure:plot_3.png|caption=STRING functional network (16 nodes, 89 edges) placing REPS1 inside the AP-2 clathrin endocytosis module. REPS1 has degree 14 but no direct edge to TFRC; the shortest path between them has length 2 through AP-2 subunits and EPS15.}}

### <i class="fa-solid fa-circle-xmark"></i> F5. REPS1 expression does not explain why the disease is restricted to the brain

Human Protein Atlas for ENSG00000135597: "RNA tissue specificity: Low tissue specificity", "RNA tissue distribution: Detected in all", "RNA single cell type specificity: Low cell type specificity, Detected in all", "RNA single nuclei brain specificity: Low cell type specificity, Detected in all", "RNA brain regional specificity: Low region specificity, Detected in all". Protein class includes "Housekeeping proteins". Main subcellular location is plasma membrane, consistent with UniProt.

No tissue, brain region or brain cell type reaches HPA enrichment thresholds, so no specificity scores are reported. This negative result constrains the mechanism: selective vulnerability must come from tissue-intrinsic properties, specifically the brain's dependence on transferrin-receptor-mediated iron import, the high iron content of basal ganglia, the post-mitotic state of neurons which prevents dilution of accumulated iron by division, and the limited capacity of CNS tissue for iron export. Dividing peripheral cells such as fibroblasts show the biochemical defect without clinical disease.

{{figure:plot_2.png|caption=REPS1 expression across tissues and brain cell types from the Human Protein Atlas. No tissue, brain region or cell type reaches HPA enrichment thresholds, so the panels are empty by construction: REPS1 is a housekeeping gene detected in all tissues.}}

### <i class="fa-solid fa-microscope"></i> F6. Orthologues run from yeast to human, and no animal model of NBIA7 exists

Ensembl Compara for ENSG00000135597 returns 221 orthologue entries across 195 species, 174 of them one-to-one. One-to-one vertebrate orthologues include mouse *Reps1* (ENSMUSG00000019854, MGI:1858257), rat (ENSRNOG00000059224), zebrafish *reps1* (ENSDARG00000002877), chicken (ENSGALG00010004214), *Xenopus tropicalis* (ENSXETG00000005123), cat (ENSFCTG00005009170), pig (ENSSSCG00000004146), cattle (ENSBTAG00000012299), rhesus macaque (ENSMMUG00000000224) and chimpanzee (ENSPTRG00000018654). Dog resolves one-to-many (ENSCAFG00845010329, ENSCAFG00845021408). Deeper many-to-many homology maps to *Drosophila* FBgn0035060 and FBgn0023388, *C. elegans ehs-1* (WBGene00001224) and WBGene00006405, and budding yeast *EDE1* (YBL047C) plus YJL083W and YKR019C.

IMPC returns zero significant genotype-phenotype calls for *Reps1*. The Alliance/MGI record carries only 4 phenotype entries with no NBIA-like annotation. No published *Reps1* knockout, knock-in, zebrafish or fly model of NBIA7 was found. Given pLI 0.865 and zero biallelic pLoF carriers in gnomAD, a straight knockout risks being lethal or uninformative, so a knock-in of the EH1 missense allele is the better design.

### <i class="fa-solid fa-pills"></i> F7. No NBIA7-specific therapy or trial exists

ClinicalTrials.gov v2 returns 24 studies for "neurodegeneration with brain iron accumulation" and zero for REPS1 or NBIA7 (the 16 hits for the string "REPS1" are physiotherapy trials matching "reps"). The interventional NBIA trial set is PKAN-only: deferiprone NCT01741532 (phase 3, n=89, completed), its open-label extension NCT02174848 (phase 3, n=68, completed), fosmetpantotenate NCT03041116 (phase 3, n=84, terminated), compassionate-use deferiprone NCT02635841 (no longer available). The only recruiting study open to any NBIA subtype is the observational TIRCON International NBIA Registry NCT05522374 (target n=2000), plus the European rare neurological disease registry NCT04319796.

The only REPS1-directed therapeutic observation is in vitro:

> "A widely used antimalarial agent, artesunate, rescued abnormal TfR1 palmitoylation in cultured fibroblasts of NBIA subjects." ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/))

Eight years later there has been no animal or human follow-up. Deep brain stimulation evidence is extrapolated from mixed NBIA cohorts:

> "we undertook this multi-centre retrospective study to gather worldwide experiences with bilateral pallidal deep brain stimulation in patients with neurodegeneration with brain iron accumulation" ([PMID: 20207700](https://pubmed.ncbi.nlm.nih.gov/20207700/))

> "A multi-centre retrospective study with bilateral pallidal deep brain stimulation in patients with NBIA revealed a significant improvement of dystonia." ([PMID: 22515741](https://pubmed.ncbi.nlm.nih.gov/22515741/))

### <i class="fa-solid fa-scale-balanced"></i> F8. OMIM and MedGen describe a syndrome the HPO annotations do not contain

MedGen CUI C4693583 (uid 1647672) defines NBIA7 as "characterized by iron accumulation in the basal ganglia and manifests as a progressive extrapyramidal syndrome with dystonia, rigidity, and choreoathetosis. Severity and rate of progression are variable (Drecourt et al., 2018)". The HPO annotation set for the same OMIM entry, derived from the same two patients, places dystonia at 1/2 and contains neither rigidity (HP:0002063) nor choreoathetosis (HP:0001266), while the 2/2 terms are ataxia, cerebellar atrophy, corpus callosum hypoplasia, brain iron accumulation, delayed speech, loss of ambulation and infantile onset.

> "Neurodegeneration with brain iron accumulation (NBIA) is a genetically heterogeneous condition characterized by progressive dystonia with iron accumulation in the basal ganglia." ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/))

That sentence is the general NBIA definition from the paper's opening, and the OMIM prose appears to inherit it as a template. A knowledge base should prefer the HPO term set with its explicit n/2 frequencies and add HP:0002063 and HP:0001266 only with the qualifier "reported in the OMIM narrative, absent from the structured annotation". Anyone reading the OMIM text alone would expect a pallidal dystonia-rigidity syndrome and might not consider REPS1 in an infant with cerebellar atrophy and a thin corpus callosum.

### <i class="fa-solid fa-magnifying-glass"></i> F9. Testing is available; interpretation is the bottleneck

The NCBI Genetic Testing Registry returns 15 clinical tests that include REPS1: dedicated NBIA next-generation sequencing panels ("NGS Panel for Neurodegeneration with Brain Iron Accumulation Disorders", "Invitae Neurodegeneration with Brain Iron Accumulation Panel", "Neurodegeneration with Brain Iron Accumulation Disorders: Full gene sequencing panel"), broader panels (Invitae Leukodystrophy and Genetic Leukoencephalopathy Panel, Invitae Comprehensive Neurometabolic Disorders Panel, Ataxia Exome, an NGS preconception panel for consanguineous couples), and two single-gene offerings. PubMed contains 36 records mentioning REPS1 in title or abstract since 1997.

ClinVar holds 307 REPS1 records: 152 uncertain significance, 1 pathogenic. With no ClinGen gene-disease validity classification and no functional assay in routine use, a biallelic REPS1 missense result in a child with brain iron will usually be returned as a VUS.

### <i class="fa-solid fa-scale-balanced"></i> F10. The in-silico evidence for the two alleles is inverted relative to their ClinVar status

Ensembl VEP (GRCh38, REST) on NM_001286611.2:c.232G>C (chr6:138,947,835 G/C) returns missense_variant across 58 REPS1 transcript annotations, with SIFT "tolerated_low_confidence" (0.19 to 0.28) in 50 of 50 scored transcripts and PolyPhen-2 "benign" (0.000) in 12 of 12 scored transcripts: 0 deleterious SIFT calls, 0 damaging PolyPhen calls. NM_001286611:c.1460A>C (chr6:138,920,283 A/C) returns SIFT "deleterious_low_confidence" (0.00 to 0.01) in 44 of 44 scored transcripts and PolyPhen-2 "probably_damaging" 0.985 to 0.996 in 3 of 3.

Conservation computed from 221 Ensembl Compara orthologue protein alignments (human reference ENSP00000392065, 796 aa):

| Residue | Wild type | Conserved | Alternatives seen | Disease allele | Grantham |
|---|---|---|---|---|---|
| 78 | Val | 139/221 (62.9%), 16 gapped | Ile in 51, Leu in 9 | Leu, the zebrafish and *Drosophila* wild type | V to L = 32 |
| 487 | Lys | 197/221 (89.1%), 13 gapped | conserved through *Danio rerio*, *Gallus gallus*, *Xenopus tropicalis*, *Ciona intestinalis* | Thr | K to T = 78 |

Under ACMG/AMP rules p.Val78Leu would not collect PP3 and would arguably attract BP4. Its pathogenicity rests on PM2 (absent from gnomAD v4), PP1 (two affected siblings in one family) and PS3, the fibroblast assay showing loss of TfR1 palmitoylation and abnormal recycling. **PS3 is the load-bearing evidence for the entire gene-disease relationship**, and the in-silico tools do not corroborate it. The position sits inside EH1 (residues 10-113), so the defect is plausibly a subtle change in ligand binding that substitution matrices cannot see. The second allele, p.Lys487Thr, has the opposite profile: strong computational and conservation support, no functional assay, and it has never been submitted to ClinVar.

{{figure:plot_5.png|caption=Cross-species conservation of the two mutated REPS1 residues across 221 Ensembl Compara orthologue alignments. Position 78 is valine in 62.9% of species, with leucine (the disease allele) present as the wild type in zebrafish and Drosophila; position 487 is lysine in 89.1% and conserved to Ciona.}}

{{figure:plot_6.png|caption=ACMG/AMP evidence matrix for the two reported NBIA7 variants (blue, criterion met; red, not met; grey, not assessed), with Human Protein Atlas comparison of the REPS1 adaptor against its TFRC cargo and the palmitoylation enzymes. The only ClinVar Pathogenic allele is the one that fails PP3.}}

### <i class="fa-solid fa-lightbulb"></i> F11. The cargo, not the adaptor, sets the cell-type selectivity, and it defines a developmental window

REPS1 is "Low tissue specificity", "Low cell type specificity", "Low region specificity", plasma membrane, "Housekeeping proteins". The cargo TFRC (ENSG00000072274) is "Cell type enhanced" with main locations endosomes and lysosomes. The selectivity in this pathway comes from the receptor.

> "Oligodendrocytes stain more strongly for iron than any other cell in the CNS, and they require iron for the production of myelin. For most cell types transferrin is the major iron delivery protein, yet neither transferrin receptor protein nor mRNA are detectable in mature oligodendrocytes." ([PMID: 19014383](https://pubmed.ncbi.nlm.nih.gov/19014383/))

> "we found that both transferrin receptor and ferritin-H are significantly upregulated during oligodendrocyte maturation" ([PMID: 25206366](https://pubmed.ncbi.nlm.nih.gov/25206366/))

> "Transferrin is the major source of iron delivery to neurons." ([PMID: 22138408](https://pubmed.ncbi.nlm.nih.gov/22138408/))

A TfR1 recycling defect therefore cannot act directly on mature oligodendrocytes, which are TfR1-independent and use the H-ferritin/Tim-2 route. It acts on neurons and on differentiating oligodendrocyte precursors during the transient window when TfR1 is upregulated. This matches the NBIA7 phenotype: corpus callosum **hypoplasia** (2/2) and leukodystrophy (1/2) are developmental white matter deficits rather than loss of established myelin, cerebellar atrophy (2/2) is neuronal, and both patients had infantile onset. The cell types for annotation are CL:0000540 neuron, CL:0000121 Purkinje cell, CL:0002453 oligodendrocyte precursor cell and CL:0000128 oligodendrocyte, with the mechanistic weight on the first three. The therapeutic corollary is that any attempt to restore TfR1 trafficking has an early postnatal window, before myelination of the corpus callosum completes. No study has tested this.

### <i class="fa-solid fa-clock"></i> F12. No prognosis data exist; the only recessive-NBIA natural history comes from 85 MPAN patients

Neither NBIA7 report gives survival, mortality or disability scale data. The HPO set records only progressive course (HP:0003676) and loss of ambulation (HP:0002505, 2/2) with no ages attached. The closest quantitative comparator is the MPAN (*C19orf12*) cross-sectional study of 85 patients with functional outcomes in 45 ([PMID: 37831662](https://pubmed.ncbi.nlm.nih.gov/37831662/)):

> "Median age at onset was 9 years and the median diagnostic delay was 5 years."

> "After 16 years with the disease, 50% of patients were wheelchair dependent."

That study reports gait disturbance in 99%, pyramidal involvement 95%, dysarthria 90%, vision disturbance 82%, annual progression of 4.5 points on total UPDRS, decline of 3.9% on Schwab and England ADL and 2.14 points on PedsQL per year, with the Barry-Albright Dystonia scale showing no significant progression. Both NBIA7 patients had already lost ambulation and onset was infantile against a median of 9 years in MPAN, which predicts a faster course. Any NBIA7 prognosis statement has to be marked as extrapolated. The MPAN study also indicates which instruments would work: UPDRS and Schwab and England ADL progress measurably, the Barry-Albright Dystonia scale does not, so it should not be a primary endpoint.

### <i class="fa-solid fa-chart-column"></i> F13. NBIA7 is phenotypically closest to NBIA8 (CRAT), and infantile onset plus a thin corpus callosum is the discriminating combination

HPO annotation sets were retrieved for 13 NBIA and NBIA-overlapping entries and compared with the 26-term NBIA7 set by Jaccard overlap.

| Subtype (gene) | OMIM | Terms | Shared with NBIA7 | Jaccard |
|---|---|---|---|---|
| NBIA8 (CRAT) | 617917 | 16 | 12 | **0.400** |
| Atypical PLAN (PLA2G6) | 610217 | 32 | | 0.208 |
| FAHN (FA2H) | 612319 | 32 | | 0.208 |
| MPAN (C19orf12) | 614298 | 41 | | 0.175 |
| INAD (PLA2G6) | 256600 | 36 | | 0.148 |
| CoPAN (COASY) | 615643 | 28 | | 0.125 |
| BPAN (WDR45) | 300894 | 29 | | 0.122 |
| Neuroferritinopathy (FTL) | 606159 | 32 | | 0.115 |
| Kufor-Rakeb (ATP13A2) | 606693 | 42 | | 0.115 |
| PKAN (PANK2) | 234200 | 57 | | 0.107 |
| Aceruloplasminemia (CP) | 604290 | 17 | | 0.075 |
| Woodhouse-Sakati (DCAF17) | 241080 | 41 | | 0.047 |

Of the seven features present in 2/2 NBIA7 patients, the discriminating ones are infantile onset HP:0003593 (shared by 1 of 12 other subtypes), hypoplasia of the corpus callosum HP:0002079 (2 of 12), loss of ambulation HP:0002505 (3 of 12) and iron accumulation in brain HP:0012675 (3 of 12). Ataxia HP:0001251 (8 of 12) and cerebellar atrophy HP:0001272 (6 of 12) carry little discriminating value. Four NBIA7 terms appear in no other subtype in this set: leukodystrophy HP:0002415, spinocerebellar tract degeneration HP:0002503, axial hypotonia HP:0008936 and increased circulating very long-chain fatty acid concentration HP:0033643, each at 1/2 frequency.

PKAN, the subtype a clinician reaches for first, is the least similar of the common subtypes to NBIA7, so NBIA7 will be missed by pattern recognition anchored on the eye-of-the-tiger sign. The nearest neighbour is mechanistically informative as well as diagnostically: CRAT is a carnitine acyltransferase handling acyl-CoA, and REPS1 disease acts through loss of palmitoyl transfer onto TfR1, so both subtypes sit on acyl group handling. The one laboratory abnormality unique to NBIA7 in this set, raised very long-chain fatty acids, points the differential at peroxisomal disease and at X-linked adrenoleukodystrophy, a trap worth stating explicitly.

{{figure:plot_7.png|caption=Differential diagnosis across 13 NBIA subtypes. Left, Jaccard overlap of HPO annotation sets with NBIA7: NBIA8 (CRAT) is the nearest neighbour at 0.400 and PKAN the least similar common subtype at 0.107. Right, discriminating value of the seven features present in 2 of 2 NBIA7 patients, counted as the number of the 12 other subtypes sharing each term.}}

---

## 1. Disease information

NBIA7 is an ultra-rare autosomal recessive neurodegenerative disease of infantile onset caused by biallelic variants in REPS1. It presents with progressive ataxia, cerebellar atrophy, hypoplasia of the corpus callosum, delayed speech and loss of ambulation, with iron accumulation visible in the brain on susceptibility-sensitive MRI.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0054763 |
| OMIM (phenotype) | 617916 |
| OMIM (gene) | 614825 |
| UMLS | C4693583 |
| MedGen | 1647672 |
| GARD | 0025969 |
| Orphanet | no dedicated subtype entry; covered by the group ORPHA:385 (neurodegeneration with brain iron accumulation) |
| ICD-10 / ICD-11 / MeSH | no specific code for NBIA7; the group falls under ICD-10 G23.0 (Hallervorden-Spatz disease) and MeSH D006211 |
| HGNC | HGNC:9963 (REPS1) |
| Ensembl gene | ENSG00000135597 |
| NCBI Gene | 85021 |
| UniProt | Q96D71 |

Synonyms: NBIA7; REPS1-related neurodegeneration with brain iron accumulation; neurodegeneration with brain iron accumulation 7.

**Source of information.** Everything clinical is individual-patient data abstracted into aggregated resources: 2 patients in [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/) and 2 in the consanguineous Pashtun family of [PMID: 40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/), giving 4 patients in 2 families worldwide. No EHR-derived cohort, registry series or population dataset describes this disease.

---

## 2. Etiology

**Causal factor.** Biallelic (homozygous or compound heterozygous) missense variants in REPS1. There is no infectious, toxic or multifactorial component.

**Genetic risk factors.** The causal alleles are NM_001286611.2:c.232G>C (p.Val78Leu), VCV000503503, and NM_001286611.1:c.1460A>C (p.Lys487Thr). Consanguinity is the dominant risk context: both families are consanguineous, and the 2025 family is Pashtun. No susceptibility loci, GWAS signals or modifier genes have been reported for NBIA7. No entry exists in the GWAS Catalog or PheGenI for this phenotype.

**Environmental risk factors.** <i class="fa-solid fa-circle-xmark"></i> None identified. No CTD entry links REPS1 to a chemical exposure in the context of this disease. Age and sex distributions cannot be estimated from 4 patients.

**Protective factors.** <i class="fa-solid fa-circle-xmark"></i> None identified, genetic or environmental. gnomAD contains no candidate protective REPS1 allele, and the absence of biallelic pLoF homozygotes among roughly 730,000 individuals argues the gene has no tolerated null state to protect against.

**Gene-environment interactions.** <i class="fa-solid fa-circle-question"></i> Not studied. A plausible untested interaction is dietary and supplemental iron load during the first two years of life, since the lesion is in iron import regulation and the vulnerable window is developmental. No data exist.

---

## 3. Phenotypes

All frequencies below are n/2 from [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/). Treat percentages as unestimable.

### Present in 2 of 2 patients

| Phenotype | HPO | Type | Onset | Progression |
|---|---|---|---|---|
| Infantile onset | HP:0003593 | onset modifier | infancy | n/a |
| Ataxia | HP:0001251 | clinical sign | infantile | progressive |
| Cerebellar atrophy | HP:0001272 | imaging finding | infantile | progressive |
| Hypoplasia of the corpus callosum | HP:0002079 | structural, imaging | congenital or early developmental | static |
| Iron accumulation in brain | HP:0012675 | imaging finding | childhood | progressive |
| Delayed speech and language development | HP:0000750 | developmental | infantile | static or progressive |
| Loss of ambulation | HP:0002505 | functional outcome | childhood | progressive |

### Present in 1 of 2 patients

Dystonia HP:0001332, leukodystrophy HP:0002415, cerebral atrophy HP:0002059, spinocerebellar tract degeneration HP:0002503, dysarthria HP:0001260, dysmetria HP:0001310, tremor HP:0001337, motor delay HP:0001270, sensory neuropathy HP:0000763, brisk reflexes HP:0001348, lower limb spasticity HP:0002061, axial hypotonia HP:0008936, hypotonia HP:0001252, dysphagia HP:0002015, nystagmus HP:0000639, pes cavus HP:0001761, increased circulating very long-chain fatty acid concentration HP:0033643.

Modifiers: progressive HP:0003676; autosomal recessive inheritance HP:0000007.

### Phenotype classes

Laboratory abnormality: HP:0033643 (raised VLCFA), 1/2, a single observation. Imaging: HP:0001272, HP:0002079, HP:0012675, HP:0002059, HP:0002415. Behavioural changes: none annotated. No psychiatric or cognitive-behavioural term appears in the set, which differs from PKAN and BPAN.

### Quality of life

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or PedsQL data exist for NBIA7. Both patients lost ambulation (HP:0002505), and one had dysphagia (HP:0002015) and dysarthria (HP:0001260), so the functional burden covers mobility, feeding and communication. The only measured quality-of-life trajectory in any recessive NBIA subtype is a decline of 2.14 PedsQL points per year in MPAN ([PMID: 37831662](https://pubmed.ncbi.nlm.nih.gov/37831662/)).

### Curation conflict to resolve in the knowledge base

<i class="fa-solid fa-scale-balanced"></i> MedGen and OMIM describe "a progressive extrapyramidal syndrome with dystonia, rigidity, and choreoathetosis". The structured HPO annotations from the same patients contain dystonia at 1/2 and contain neither rigidity (HP:0002063) nor choreoathetosis (HP:0001266). Record the HPO set as primary and the two narrative terms as unverified.

---

## 4. Genetic and molecular information

**Causal gene.** REPS1 (RALBP1 associated Eps domain containing 1), HGNC:9963, gene MIM 614825, ENSG00000135597, NCBIGene:85021, 6q24.3, chr6:138,902,982-138,988,356, minus strand. Protein Q96D71, 796 aa, two EH domains (10-113, 285-374), EF-hand 318-353, 21 phosphosites.

**Pathogenic variants.**

| Variant | Protein | Type | ClinVar | Review status | gnomAD v4 AF | SIFT | PolyPhen-2 | Source |
|---|---|---|---|---|---|---|---|---|
| NM_001286611.2:c.232G>C | p.Val78Leu | missense, EH1 | Pathogenic (VCV000503503) | no assertion criteria provided | 0 | tolerated_low_confidence 0.19-0.28 (50/50) | benign 0.000 (12/12) | [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/) |
| NM_001286611.1:c.1460A>C | p.Lys487Thr | missense, central linker | not submitted | n/a | 3.1e-6 (5/1,602,362, 0 hom) | deleterious_low_confidence 0.00-0.01 (44/44) | probably_damaging 0.985-0.996 (3/3) | [PMID: 40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/) |

> "we identified a novel homozygous variant (NM_001286611.1:c.1460A > C, p.Lys487Thr) in the REPS1 gene in the proband" ([PMID: 40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/))

**ACMG/AMP re-evaluation.** For p.Val78Leu: PM2 met (absent from gnomAD v4), PP1 met (two affected siblings), PS3 met only if the fibroblast palmitoylation and recycling assay is accepted, PP3 not met, BP4 arguably met. Without PS3 the variant falls to VUS. For p.Lys487Thr: PM2 met (AF 3.1e-6), PP3 met, PS3 not assessed, PP1 limited.

**Allele frequency context.** ClinVar: 307 REPS1 records, 152 VUS, 1 Pathogenic. gnomAD v4 whole gene: 4,315 variants, 74 high-confidence pLoF alleles, summed AF 1.94e-4, zero homozygotes.

**Somatic versus germline.** All reported variants are germline. No REPS1 somatic driver role is reported in this disease context.

**Functional consequence.** Loss of function, presumed hypomorphic. Complete loss is depleted in the population (pLI 0.865, LOEUF 0.50), so the disease alleles are expected to retain partial adaptor activity. Gain of function and dominant negative mechanisms have not been tested and are not supported by the recessive inheritance.

**Modifier genes.** <i class="fa-solid fa-circle-question"></i> None reported. The candidate list from the mechanism includes the ZDHHC palmitoyl acyltransferases, PPT1, REPS2 (the paralogue) and the AP-2 subunits, none of which has been examined in a REPS1 patient.

**Epigenetics.** <i class="fa-solid fa-circle-xmark"></i> No DNA methylation, histone modification or chromatin data exist for NBIA7. No ENCODE, Roadmap or DiseaseMeth entry addresses this disease.

**Chromosomal abnormalities.** <i class="fa-solid fa-circle-xmark"></i> None reported. No NBIA7-associated CNV, translocation or inversion appears in ClinVar, DECIPHER or dbVar. Both families carry single-nucleotide missense alleles.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** NBIA7 is monogenic. No environmental factor, lifestyle factor or infectious agent has been reported to cause, trigger or modify it. CTD contains no REPS1-chemical-disease association for this phenotype. The one environmental variable with a mechanistic rationale, systemic iron availability during infancy, has never been studied in a REPS1 patient and should be recorded as an untested hypothesis rather than a risk factor.

---

## 6. Mechanism and pathophysiology

### The causal chain

1. **Biallelic missense variants in REPS1** (p.Val78Leu in EH domain 1, p.Lys487Thr in the central linker) **lead to** a hypomorphic EH-domain adaptor protein at the clathrin-coated pit. *Demonstrated for the genotype; the hypomorphic state is inferred, since no protein-level assay of mutant REPS1 has been published.*
2. The altered adaptor **results in** disturbed assembly or turnover of the AP-2 and EH-adaptor module of the coated pit, in which REPS1 sits with AAK1, BMP2K, AP2A1/A2/B1/M1/S1, EPS15, ITSN1, DAB2, CLINT1 and SGIP1. *Inferred from STRING network topology and the GO annotation GO:0005905 clathrin-coated pit; not directly demonstrated in patient cells.*
3. Disturbed coated-pit function **leads to** reduced S-palmitoylation of transferrin receptor 1. *Demonstrated in patient fibroblasts ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/)). Whether REPS1 acts on TfR1 acylation directly or through the acyltransferase machinery is unresolved; there is no REPS1-TFRC edge in STRING and the shortest path is length 2.*
4. Hypopalmitoylated TfR1 **results in** abnormal receptor recycling and altered residency of TfR1 at the plasma membrane and in the endosomal system. *Demonstrated in patient fibroblasts.*

**Branch at step 4.**

5A. In neurons, including cerebellar Purkinje cells (CL:0000121), abnormal TfR1 recycling **leads to** dysregulated transferrin-bound iron import, raising the labile iron pool. *Inferred; transferrin is the main neuronal iron route ([PMID: 22138408](https://pubmed.ncbi.nlm.nih.gov/22138408/)), but no neuronal measurement exists in a REPS1 patient.*

6A. A raised labile iron pool **results in** Fenton-chemistry-driven oxidative damage and lipid peroxidation in post-mitotic neurons that cannot dilute iron by division and cannot export it efficiently. *Inferred from general NBIA pathophysiology.*

7A. Oxidative injury **leads to** progressive neuronal loss, seen as cerebellar atrophy (HP:0001272) and cerebral atrophy (HP:0002059), and as iron signal on susceptibility-weighted imaging (HP:0012675). *Demonstrated as imaging phenotype; the causal link to oxidative injury is inferred.*

8A. Cerebellar neuronal loss **results in** ataxia (HP:0001251), dysmetria, dysarthria, tremor and eventual loss of ambulation (HP:0002505). *Demonstrated clinically.*

5B. In oligodendrocyte precursor cells (CL:0002453) during the transient window when TfR1 and ferritin-H are upregulated for maturation ([PMID: 25206366](https://pubmed.ncbi.nlm.nih.gov/25206366/)), abnormal TfR1 recycling **leads to** failure of iron acquisition at the precursor-to-oligodendrocyte transition. *Inferred.*

6B. Failed precursor iron acquisition **results in** reduced myelin deposition during the first years of life, since mature oligodendrocytes are the most iron-loaded CNS cells and need iron for myelin synthesis ([PMID: 19014383](https://pubmed.ncbi.nlm.nih.gov/19014383/)). *Inferred.*

7B. Reduced myelin deposition **leads to** hypoplasia of the corpus callosum (HP:0002079, 2/2) and leukodystrophy (HP:0002415, 1/2), which are developmental deficits that are fixed rather than progressive. *Demonstrated as imaging phenotype; the developmental causation is inferred from the hypoplasia versus atrophy distinction.*

8B. White matter deficit **results in** delayed speech and language development (HP:0000750, 2/2) and contributes to motor delay. *Inferred.*

**Second branch, unresolved.** <i class="fa-solid fa-circle-question"></i> Whether the palmitoylation lesion is specific to TfR1 or is a general S-acylation defect affecting many coated-pit cargoes is not known. The general-defect version predicts additional unmeasured phenotypes and would place NBIA7 near the S-acylation disorders. Loss of ZDHHC9 function causes intellectual disability with hypoplasia of the corpus callosum in humans and a 36% reduction in corpus callosum volume in mutant mice ([PMID: 29944857](https://pubmed.ncbi.nlm.nih.gov/29944857/)), which is a phenotypic convergence worth testing.

```dot
digraph nbia7 {
  rankdir=TB;
  "REPS1 biallelic\nmissense (V78L, K487T)" -> "Hypomorphic EH-domain\ncoated-pit adaptor";
  "Hypomorphic EH-domain\ncoated-pit adaptor" -> "Disturbed AP-2 / EPS15\ncoated-pit module" [style=dashed];
  "Disturbed AP-2 / EPS15\ncoated-pit module" -> "Reduced TfR1\nS-palmitoylation";
  "Reduced TfR1\nS-palmitoylation" -> "Abnormal TfR1\nrecycling";
  "Abnormal TfR1\nrecycling" -> "Neuron / Purkinje cell\niron dysregulation" [style=dashed];
  "Abnormal TfR1\nrecycling" -> "OPC iron acquisition\nfailure at maturation" [style=dashed];
  "Neuron / Purkinje cell\niron dysregulation" -> "Labile iron pool,\nlipid peroxidation" [style=dashed];
  "Labile iron pool,\nlipid peroxidation" -> "Cerebellar atrophy,\nbrain iron on SWI";
  "Cerebellar atrophy,\nbrain iron on SWI" -> "Ataxia, dysarthria,\nloss of ambulation";
  "OPC iron acquisition\nfailure at maturation" -> "Reduced myelin\ndeposition" [style=dashed];
  "Reduced myelin\ndeposition" -> "Corpus callosum hypoplasia,\nleukodystrophy";
  "Corpus callosum hypoplasia,\nleukodystrophy" -> "Delayed speech,\nmotor delay";
  "Reduced TfR1\nS-palmitoylation" -> "General S-acylation\ndefect (untested)" [style=dashed];
}
```

{{figure:plot_4.png|caption=The NBIA7 causal chain with each step coloured by evidence level, running from the REPS1 missense alleles to the clinical phenotype and branching at TfR1 recycling into a neuronal arm and a developmental myelination arm.}}

### Molecular pathways

Clathrin-mediated endocytosis and receptor recycling. Reactome R-HSA-8856828 (Clathrin-mediated endocytosis) and R-HSA-917977 (Transferrin endocytosis and recycling) are the relevant pathway entries. REPS1 is downstream of EGF receptor signalling and of Ral GTPase signalling through RalBP1 ([PMID: 9395447](https://pubmed.ncbi.nlm.nih.gov/9395447/)), neither of which has been implicated in the disease phenotype. No Wnt, MAPK, mTOR or PI3K-AKT involvement has been reported.

### Cellular processes

GO:0006897 endocytosis, GO:0016197 endosomal transport, GO:0072583 clathrin-dependent endocytosis, GO:0006826 iron ion transport, GO:0033212 iron import into cell, GO:0006979 response to oxidative stress, GO:0042552 myelination, GO:0018345 protein palmitoylation.

### Protein dysfunction

Both variants are missense in or near EH modules that bind NPF motifs of endocytic partners. Grantham distance V to L is 32 (conservative) and K to T is 78 (moderate). No crystal structure of REPS1 exists in the PDB; AlphaFold model AF-Q96D71-F1 is the only structural resource. No aggregation or misfolding has been reported. The functional model is reduced ligand binding at the coated pit.

### Metabolic and biochemical changes

The specific biochemical defect is reduced S-palmitoylation of TfR1, that is, reduced thioester attachment of palmitate (CHEBI:15756, hexadecanoic acid) to cysteine residues of the receptor. The enzymes that catalyse and reverse this modification are the 23 ZDHHC palmitoyl acyltransferases and the palmitoyl-protein thioesterases. The one patient with raised very long-chain fatty acids (HP:0033643) raises the question of a wider lipid handling defect, which a single observation cannot settle.

### Immune system involvement

<i class="fa-solid fa-circle-xmark"></i> None reported in NBIA7. No autoimmunity, immunodeficiency or chronic inflammation appears in the HPO annotation set. Neuroinflammation is a general feature of iron-loaded neurodegeneration and has not been measured in a REPS1 patient.

### Tissue damage mechanisms

Iron-catalysed oxidative stress is the assumed mechanism, by analogy to the other NBIA subtypes. It has not been measured in REPS1 tissue. Ferroptosis is a plausible but untested death modality.

### Epigenetic changes

<i class="fa-solid fa-circle-xmark"></i> No data.

### Molecular profiling

Transcriptomics: no NBIA7 dataset exists in GEO or ArrayExpress. GTEx returns no usable data for ENSG00000135597, so Human Protein Atlas values were used instead. Proteomics: no NBIA7 dataset in PRIDE; the STRING and HPA annotations used here are database-level. Metabolomics and lipidomics: no NBIA7 dataset in MetaboLights or Metabolomics Workbench. The only comparable work in recessive NBIA is a fibroblast study of 11 *C19orf12* (MPAN) patients showing impaired metabolic flexibility under OXPHOS-promoting conditions ([PMID: 39419454](https://pubmed.ncbi.nlm.nih.gov/39419454/)), which names REPS1 among the recently described NBIA genes and studies none.

### Advanced technologies

<i class="fa-solid fa-circle-xmark"></i> No single-cell, spatial transcriptomic, multi-omic or CRISPR screen data exist for NBIA7. REPS1 appears in no published DepMap selective-dependency list relevant to this disease.

---

## 7. Anatomical structures affected

### Organ and system level

| Structure | UBERON | Involvement |
|---|---|---|
| Brain | UBERON:0000955 | primary |
| Cerebellum | UBERON:0002037 | primary, atrophy in 2/2 |
| Corpus callosum | UBERON:0002336 | primary, hypoplasia in 2/2 |
| Basal ganglia | UBERON:0002420 | primary, iron deposition |
| Globus pallidus | UBERON:0001875 | iron deposition, by analogy with other NBIA |
| White matter of brain | UBERON:0003544 | leukodystrophy in 1/2 |
| Cerebral cortex | UBERON:0000956 | cerebral atrophy in 1/2 |
| Spinocerebellar tract | UBERON:0002240 | degeneration in 1/2 |
| Peripheral nerve | UBERON:0001021 | sensory neuropathy in 1/2 |
| Foot | UBERON:0002387 | pes cavus in 1/2, secondary to neuropathy |

Body system: nervous system (UBERON:0001016), central and peripheral. No cardiovascular, respiratory, digestive, endocrine or haematological involvement is annotated, which is a notable negative given that the lesion is in iron handling: there is no reported anaemia, iron overload of liver or spleen, or systemic iron abnormality.

### Tissue and cell level

Nervous tissue only. Cell types, with the mechanistic weight on the first three:

- CL:0000540 neuron
- CL:0000121 Purkinje cell
- CL:0002453 oligodendrocyte precursor cell
- CL:0000128 oligodendrocyte, iron-loaded but TfR1-independent, so affected indirectly
- CL:0000057 fibroblast, the assay cell type, biochemically abnormal without clinical disease

### Subcellular level

GO:0005905 clathrin-coated pit, GO:0005886 plasma membrane, GO:0030136 clathrin-coated vesicle, GO:0005768 endosome, GO:0055037 recycling endosome, GO:0005764 lysosome (TFRC main location in HPA).

### Localization and lateralization

Bilateral and symmetric. Cerebellar atrophy, corpus callosum hypoplasia and basal ganglia iron are midline or bilateral findings in both reported patients. No asymmetric or unilateral presentation has been described.

---

## 8. Temporal development

**Onset.** Infantile (HP:0003593) in 2 of 2 patients. The corpus callosum hypoplasia implies a prenatal or early postnatal developmental component, so the structural lesion predates the clinical presentation. Onset pattern is insidious, presenting as motor and speech delay rather than an acute event.

**Progression.** Annotated progressive (HP:0003676). No staging system exists for NBIA7 or for NBIA generally. Both patients reached loss of ambulation (HP:0002505). The two arms of the mechanism have different time courses: the cerebellar and iron components progress, while the corpus callosum hypoplasia is fixed once myelination of that structure is complete.

**Duration.** Chronic and lifelong.

**Remission.** <i class="fa-solid fa-circle-xmark"></i> None reported, spontaneous or treatment-induced.

**Critical periods.** The inferred window of vulnerability and of therapeutic opportunity is the first two to three years of life, during the oligodendrocyte precursor maturation phase when TfR1 is transiently upregulated ([PMID: 25206366](https://pubmed.ncbi.nlm.nih.gov/25206366/)). After myelination of the corpus callosum completes, restoring TfR1 trafficking would be expected to act only on the progressive neuronal arm. This is a prediction from the cell biology, untested in any patient or model.

---

## 9. Inheritance and population

**Prevalence and incidence.** No prevalence or incidence estimate exists for NBIA7. Four patients in two families are known worldwide. For context, the combined lifetime risk of all 13 autosomal recessive NBIA disorders is 0.88 per 100,000 (95% CI 0.70-1.10) from gnomAD-based calculation ([PMID: 35180557](https://pubmed.ncbi.nlm.nih.gov/35180557/)). The REPS1 share of that figure is negligible: using the gnomAD v4 pLoF allele frequency of 1.94e-4 under Hardy-Weinberg, biallelic pLoF birth prevalence would be 0.004 per 100,000, and no pLoF homozygote has ever been observed.

**Inheritance.** Autosomal recessive (HP:0000007). Both families are consanguineous, and both probands are homozygous.

**Penetrance.** Assumed complete in homozygotes on the basis of 4 of 4 affected homozygotes, which is uninformative at this sample size.

**Expressivity.** Variable between the two siblings in the 2018 family, with dystonia, leukodystrophy, neuropathy and several other features present in only one of the two.

**Genetic anticipation.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. REPS1 disease is not a repeat expansion disorder.

**Germline mosaicism.** <i class="fa-solid fa-circle-xmark"></i> Not reported.

**Founder effects.** <i class="fa-solid fa-circle-question"></i> Not established. p.Lys487Thr has gnomAD v4 allele frequency 3.1e-6 (5 alleles) and was found in a Pashtun family, which is consistent with a rare regional allele but does not demonstrate a founder effect. p.Val78Leu is absent from gnomAD entirely.

**Consanguinity.** The dominant demographic factor. Both reported families are consanguineous, so NBIA7 is most likely to be found in populations with high rates of cousin marriage, where recessive NBIA panels and consanguinity-targeted preconception panels are already in use.

**Carrier frequency.** Not estimable for the pathogenic missense alleles: p.Val78Leu is absent from gnomAD v4 and p.Lys487Thr has 5 alleles in 1,602,362. The gene-wide pLoF carrier frequency is 1.94e-4, which is a ceiling for null alleles and not for the missense mechanism actually reported.

**Demographics.** Reported patients come from two consanguineous families, one of them Pashtun (Pakistan and Afghanistan region). Sex ratio is not estimable. Age distribution is infantile onset in all cases.

---

## 10. Diagnostics

### Clinical tests

**Imaging** is the entry point. Brain MRI with susceptibility-weighted imaging (SWI) or quantitative susceptibility mapping (QSM) documents iron (HP:0012675), and standard sequences document cerebellar atrophy (HP:0001272), corpus callosum hypoplasia (HP:0002079) and white matter change (HP:0002415). NCIT:C16809 magnetic resonance imaging.

**Laboratory tests.** No specific blood or urine test diagnoses NBIA7. Systemic iron studies (serum ferritin, transferrin saturation) are expected to be normal, since no systemic iron phenotype is annotated, and a normal result does not exclude the disease. Plasma very long-chain fatty acids were raised in 1 of 2 patients (HP:0033643), which in practice will prompt a peroxisomal workup and an *ABCD1* test for X-linked adrenoleukodystrophy first.

**Biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None validated. The fibroblast TfR1 palmitoylation and recycling assay from [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/) is the only disease-specific functional readout and exists in a research setting only.

**Electrophysiology.** Nerve conduction studies are indicated where sensory neuropathy (HP:0000763) is suspected. No characteristic EEG or evoked potential pattern is described.

**Biopsy and pathology.** <i class="fa-solid fa-circle-xmark"></i> No neuropathological description of a REPS1 patient has been published. Skin biopsy for fibroblast culture is useful for the research assay rather than for histology.

### Genetic testing

Recommended approach: trio exome or genome sequencing with phasing, or an NBIA or leukodystrophy panel that contains REPS1. Fifteen clinical tests in the NCBI Genetic Testing Registry include REPS1, comprising three dedicated NBIA panels, broader leukodystrophy, neurometabolic and ataxia panels, a preconception panel aimed at consanguineous couples, and two single-gene REPS1 tests.

<i class="fa-solid fa-triangle-exclamation"></i> The limiting step is interpretation. With 1 Pathogenic and 152 VUS records in ClinVar and no ClinGen validity classification, a biallelic REPS1 missense result will usually be reported as a VUS. Upgrading it requires segregation data from the family and, ideally, the fibroblast palmitoylation assay as PS3 evidence.

Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have **no role** in diagnosing NBIA7: no CNV, structural rearrangement, mitochondrial variant or repeat expansion has been reported in this disease.

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy have no established diagnostic role here. RNA sequencing could in principle resolve a splice-affecting REPS1 variant, which has not yet been reported in a patient.

### Clinical criteria and differential diagnosis

No society guideline or standardized diagnostic criteria exist for NBIA7. The working definition is biallelic REPS1 variants plus brain iron on susceptibility-sensitive MRI plus a compatible phenotype.

The quantitative differential, by Jaccard overlap of HPO annotation sets, is given in F13. The practical rules that follow from it:

- NBIA8 (*CRAT*, OMIM:617917) is the nearest phenotypic neighbour (Jaccard 0.400, 12 shared terms) and was described in the same 2018 paper. Distinguish by gene.
- PKAN (*PANK2*) is the least similar of the common subtypes (0.107). An infant with cerebellar atrophy and a thin corpus callosum will not look like PKAN, and the eye-of-the-tiger sign will be absent.
- Raised VLCFA (HP:0033643) will pull the differential toward X-linked adrenoleukodystrophy and other peroxisomal disease. State this trap explicitly in the knowledge base entry.
- Infantile onset with corpus callosum hypoplasia is the discriminating combination: infantile onset is shared by only 1 of the 12 other subtypes and corpus callosum hypoplasia by 2 of 12.

### Screening

<i class="fa-solid fa-circle-xmark"></i> NBIA7 is not on any newborn screening panel and there is no biochemical marker that would support one. REPS1 appears on at least one preconception carrier panel aimed at consanguineous couples. Cascade testing of siblings in a family with a confirmed biallelic genotype is the only screening with a clear rationale.

---

## 11. Outcome and prognosis

<i class="fa-solid fa-triangle-exclamation"></i> **Everything in this section is extrapolated.** Neither NBIA7 report gives survival, mortality or disability scale data, and the HPO annotations carry no ages.

**What is known directly.** The course is progressive (HP:0003676). Both reported patients lost independent ambulation (HP:0002505). One had dysphagia (HP:0002015), which in childhood neurodegeneration is the usual route to aspiration pneumonia and nutritional failure, the common proximate cause of death.

**Extrapolated comparator.** The MPAN natural history study of 85 patients, with functional outcomes in 45, is the only quantitative dataset for a recessive NBIA subtype ([PMID: 37831662](https://pubmed.ncbi.nlm.nih.gov/37831662/)): median onset at 9 years, median diagnostic delay 5 years, 50% wheelchair dependent after 16 years of disease, annual progression 4.5 points on total UPDRS, 3.9% per year decline on Schwab and England ADL, 2.14 points per year on PedsQL, with the Barry-Albright Dystonia scale not progressing significantly. Infantile onset in NBIA7 against a median of 9 years in MPAN predicts a faster course, and both NBIA7 patients had already lost ambulation.

**Complications.** Aspiration and nutritional failure from dysphagia, contractures and skin breakdown after loss of ambulation, and the communication burden of dysarthria and delayed speech.

**Prognostic factors and biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None identified. No molecular marker predicts the NBIA7 disease course.

**Instrument selection for any future study.** UPDRS and the Schwab and England ADL scale progress measurably in recessive NBIA; the Barry-Albright Dystonia scale does not, so it should not be a primary endpoint.

---

## 12. Treatment

<i class="fa-solid fa-triangle-exclamation"></i> No treatment has ever been given to a patient on the basis of a REPS1 genotype. Everything below is symptomatic management extrapolated from other NBIA subtypes, or preclinical.

| Intervention | NCIT | Status for NBIA7 | Evidence |
|---|---|---|---|
| Deep brain stimulation of globus pallidus internus | NCIT:C15215 | extrapolated, for dystonia | 23 NBIA patients from 16 centres, mixed subtypes ([PMID: 20207700](https://pubmed.ncbi.nlm.nih.gov/20207700/), [PMID: 22515741](https://pubmed.ncbi.nlm.nih.gov/22515741/)) |
| Deferiprone (iron chelation) | NCIT:C61928 | never tested in REPS1 | PKAN phase 3 NCT01741532 and extension NCT02174848 ([PMID: 31202468](https://pubmed.ncbi.nlm.nih.gov/31202468/)); pilot in 6 NBIA patients ([PMID: 21791473](https://pubmed.ncbi.nlm.nih.gov/21791473/)) |
| Artesunate | CHEBI:63918 | in vitro only | rescued abnormal TfR1 palmitoylation in patient fibroblasts ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/)) |
| Botulinum toxin, oral antidystonia agents, baclofen including intrathecal | NCIT:C1858 botulinum toxin, NCIT:C28884 baclofen | extrapolated | standard NBIA symptomatic care |
| Physical, occupational and speech therapy | NCIT:C15346, NCIT:C15316, NCIT:C15300 | standard of care | general |
| Gastrostomy and nutritional support | NCIT:C15345 | indicated with dysphagia | general |

**Pharmacogenomics.** <i class="fa-solid fa-circle-xmark"></i> No PharmGKB or CPIC entry relates REPS1 genotype to drug response.

**Gene therapy, cell therapy, RNA therapy, targeted therapy, immunotherapy.** <i class="fa-solid fa-circle-xmark"></i> None exists, none in development, none in trial. REPS1 is a 796 aa protein with a coding sequence within AAV packaging capacity, so gene replacement is technically conceivable, and there is no model in which to test it.

**Surgery.** Pallidal DBS is the only reported surgical intervention in NBIA, and no REPS1 patient has received it.

**Experimental treatments.** ClinicalTrials.gov contains zero studies of REPS1 or NBIA7. The only recruiting study a REPS1 patient could join is the observational TIRCON International NBIA Registry, NCT05522374.

**Treatment outcomes and adverse events.** For deferiprone in PKAN, the 18-month randomised trial found a BAD scale difference of -1.51 points (95% CI -3.19 to 0.16, p=0.076) favouring deferiprone, with anaemia in 12 of 58 treated patients and none in placebo, and three discontinuations for moderate neutropenia ([PMID: 31202468](https://pubmed.ncbi.nlm.nih.gov/31202468/)). The mechanistic rationale for chelation in NBIA7 is arguably stronger than in PKAN, because the REPS1 lesion sits directly on iron import rather than on CoA synthesis, and it has never been tested in a REPS1 patient. A caution applies: a 2025 review notes that deferiprone "consistently reduces brain iron on neuroimaging but worsens clinical outcomes in both PD and AD" ([PMID: 42332177](https://pubmed.ncbi.nlm.nih.gov/42332177/)), so target engagement is not a sufficient endpoint.

**Treatment algorithm.** <i class="fa-solid fa-circle-xmark"></i> None published for NBIA7. The pragmatic sequence is: confirm the genotype, image with SWI or QSM to document iron, manage dystonia and spasticity medically with DBS reserved for refractory generalized dystonia, support feeding and communication, and enrol in the TIRCON registry.

---

## 13. Prevention

**Primary prevention.** For a monogenic recessive disease, primary prevention means reproductive genetics. Genetic counselling for consanguineous couples with an affected child gives a 25% recurrence risk per pregnancy. Carrier testing of at-risk relatives, prenatal diagnosis by chorionic villus sampling or amniocentesis, and preimplantation genetic testing for monogenic disease (PGT-M) are all technically available once the familial variants are known. REPS1 appears on at least one preconception carrier panel for consanguineous couples in the GTR.

**Secondary prevention.** Early detection means sequencing earlier in a child with infantile cerebellar atrophy, a thin corpus callosum and basal ganglia iron. There is no screening test and no evidence that earlier diagnosis changes the course, since no disease-modifying treatment exists.

**Tertiary prevention.** Prevent complications that follow from the phenotype: aspiration pneumonia and nutritional failure where dysphagia is present (HP:0002015), contractures and skin breakdown after loss of ambulation (HP:0002505), and fractures from immobility. These are extrapolated from general paediatric neurodegeneration care.

**Immunization.** <i class="fa-solid fa-circle-xmark"></i> Not applicable to disease causation, with the general caveat that respiratory immunization matters more in a child at risk of aspiration.

**Behavioural and public health interventions, environmental interventions, prophylaxis.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. There is no known environmental contributor to modify.

**An untested prevention hypothesis.** <i class="fa-solid fa-lightbulb"></i> Whether iron supplementation during infancy is harmful in a REPS1 homozygote is unknown and mechanistically reasonable to ask, since the lesion is in iron import regulation and the vulnerable period is developmental. No data support either giving or withholding iron, and this should be recorded as an open question rather than as guidance.

---

## 14. Other species and natural disease

**Taxonomy and orthologues.** REPS1 has one-to-one orthologues across vertebrates: 221 orthologue entries across 195 species in Ensembl Compara, 174 one-to-one.

| Species | NCBI Taxon | Gene / Ensembl ID |
|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | *Reps1*, ENSMUSG00000019854, MGI:1858257 |
| *Rattus norvegicus* | NCBITaxon:10116 | ENSRNOG00000059224 |
| *Danio rerio* | NCBITaxon:7955 | *reps1*, ENSDARG00000002877 |
| *Gallus gallus* | NCBITaxon:9031 | ENSGALG00010004214 |
| *Xenopus tropicalis* | NCBITaxon:8364 | ENSXETG00000005123 |
| *Felis catus* | NCBITaxon:9685 | ENSFCTG00005009170 |
| *Sus scrofa* | NCBITaxon:9823 | ENSSSCG00000004146 |
| *Bos taurus* | NCBITaxon:9913 | ENSBTAG00000012299 |
| *Macaca mulatta* | NCBITaxon:9544 | ENSMMUG00000000224 |
| *Pan troglodytes* | NCBITaxon:9598 | ENSPTRG00000018654 |
| *Canis lupus familiaris* | NCBITaxon:9615 | one-to-many: ENSCAFG00845010329, ENSCAFG00845021408 |
| *Drosophila melanogaster* | NCBITaxon:7227 | FBgn0035060, FBgn0023388 (many-to-many) |
| *Caenorhabditis elegans* | NCBITaxon:6239 | *ehs-1* WBGene00001224, WBGene00006405 |
| *Saccharomyces cerevisiae* | NCBITaxon:4932 | *EDE1* YBL047C, plus YJL083W, YKR019C |

**Breed.** <i class="fa-solid fa-circle-xmark"></i> No VBO breed association. No breed-specific REPS1 disease is known.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None. OMIA contains no REPS1 entry. No naturally occurring REPS1 disease has been described in companion animals or wildlife, and there is no veterinary relevance.

**Comparative biology.** The EH-domain endocytic adaptor module is conserved from budding yeast Ede1 to humans, so the cell biology is tractable in any of these systems. Whether the iron phenotype is conserved is a different question: it depends on transferrin-receptor-mediated iron import into a myelinating CNS, which exists in vertebrates and not in yeast, flies or worms. A fly or worm model would report on adaptor function, not on brain iron.

**Transmission.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. NBIA7 is a germline genetic disease with no zoonotic or cross-species transmission.

---

## 15. Model organisms

<i class="fa-solid fa-circle-xmark"></i> **No animal model of NBIA7 exists.** This is the largest single gap in the field.

**What is available.** IMPC returns zero significant genotype-phenotype calls for *Reps1*. The Alliance/MGI record carries 4 phenotype entries with no NBIA-like annotation. No published *Reps1* knockout, knock-in, zebrafish, fly or worm model of this disease was found in PubMed. No iPSC line, organoid or immortalized cell model has been reported.

**What exists instead.** Primary skin fibroblasts (CL:0000057) from the two 2018 patients. That single culture system carries the entire functional evidence base for the gene-disease relationship: reduced TfR1 palmitoylation, abnormal TfR1 recycling, and rescue by artesunate ([PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/)).

**Design considerations for a first model.** A straight *Reps1* knockout risks being lethal or uninformative: gnomAD v4 gives pLI 0.865 and LOEUF 0.50 with zero pLoF homozygotes among roughly 730,000 individuals, and the human disease alleles are missense. A knock-in of the EH1 missense allele in mouse (*Reps1*, ENSMUSG00000019854) is the better design. Zebrafish *reps1* is a cheaper alternative with the caveat that position 78 is already leucine in zebrafish, so the p.Val78Leu allele cannot be modelled there as a change; p.Lys487Thr can, since lysine 487 is conserved in zebrafish.

**Phenotype recapitulation to test.** Brain iron by MRI or histochemistry, cerebellar Purkinje cell counts, corpus callosum thickness and myelin content, TfR1 palmitoylation in brain lysate, and motor behaviour. The corpus callosum endpoint has a precedent in a related acylation gene: *Zdhhc9* mutant mice show "a 36% reduction in corpus callosum volume revealed by MRI" ([PMID: 29944857](https://pubmed.ncbi.nlm.nih.gov/29944857/)).

**Model limitations to anticipate.** Mouse myelination timing differs from human, and the human phenotype includes a developmental structural deficit that may require embryonic or early postnatal readouts. A conditional oligodendrocyte-lineage allele would separate the neuronal and myelination branches of the mechanism.

**Resources.** MGI, IMPC, IMSR, EMMA, MMRRC for mouse; ZFIN for zebrafish; Alliance of Genome Resources for cross-species orthology. None currently holds an NBIA7 model.

---

## Mechanistic model and interpretation

The coherent reading of NBIA7 places the primary lesion at the clathrin-coated pit and the clinical phenotype two cell types downstream.

REPS1 is a housekeeping EH-domain adaptor expressed in every tissue. Its disease alleles are missense in or beside its EH modules, and complete loss of the gene is not tolerated in the population. The adaptor sits in a dense module with AP-2, EPS15, ITSN1, AAK1 and BMP2K. TfR1 is a cargo of that module, reached through the AP-2 and EPS15 core rather than through a direct REPS1 contact. Patient fibroblasts show reduced TfR1 palmitoylation and abnormal recycling, so the functional consequence of the missense alleles is a cargo-handling defect at the coated pit.

The question that follows is why a housekeeping defect produces a brain-only disease. The answer is in the cargo distribution. TfR1 is the dominant iron route for neurons, and it is transiently upregulated during oligodendrocyte precursor maturation, while mature oligodendrocytes, the most iron-loaded cells in the CNS, do not express it and use the H-ferritin/Tim-2 route instead. Post-mitotic neurons cannot dilute accumulated iron by division and the CNS exports iron poorly. Dividing fibroblasts show the biochemical defect and no disease.

That distribution predicts the two-arm phenotype seen in the patients. The neuronal arm gives progressive cerebellar atrophy, ataxia, dysarthria and eventual loss of ambulation, with iron visible on SWI. The developmental arm gives corpus callosum hypoplasia and leukodystrophy, fixed deficits produced by failed myelin deposition during a window that closes in early childhood, with delayed speech as the functional consequence. The distinction between hypoplasia and atrophy is what separates the arms, and it carries a therapeutic implication: any intervention aimed at TfR1 trafficking has a developmental window for the white matter component and an open-ended one for the neuronal component.

| Claim commonly repeated about NBIA7 | Status after this analysis | Basis |
|---|---|---|
| p.Val78Leu is a damaging variant | <i class="fa-solid fa-circle-xmark"></i> contradicted by prediction | SIFT tolerated 50/50, PolyPhen benign 0.000 12/12, residue conserved in 62.9% of 221 orthologues, Leu is the zebrafish wild type |
| REPS1 binds TfR1 directly | <i class="fa-solid fa-circle-xmark"></i> contradicted | no STRING edge; shortest path length 2 via AP-2 and EPS15 |
| Brain-restricted disease reflects brain-restricted REPS1 expression | <i class="fa-solid fa-circle-xmark"></i> contradicted | HPA housekeeping, low tissue, region and cell type specificity |
| NBIA7 features rigidity and choreoathetosis | <i class="fa-solid fa-circle-xmark"></i> contradicted by the structured annotations | HP:0002063 and HP:0001266 absent from all 26 HPO terms derived from the same patients |
| Biallelic REPS1 variants cause brain iron accumulation | <i class="fa-solid fa-scale-balanced"></i> supported by one fibroblast study in 2 patients | PS3 from [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/); PP3 absent; no model |
| TfR1 palmitoylation is reduced in patient cells | <i class="fa-solid fa-circle-check"></i> demonstrated, n=2 | [PMID: 29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/) |
| Cell-type selectivity comes from TfR1 distribution | <i class="fa-solid fa-circle-check"></i> supported by independent cell biology | [PMID: 19014383](https://pubmed.ncbi.nlm.nih.gov/19014383/), [PMID: 25206366](https://pubmed.ncbi.nlm.nih.gov/25206366/), [PMID: 22138408](https://pubmed.ncbi.nlm.nih.gov/22138408/) |

---

## Evidence base

| PMID | Role in this report | What it supports or challenges |
|---|---|---|
| [29395073](https://pubmed.ncbi.nlm.nih.gov/29395073/) | the primary source for the disease | Biallelic REPS1 and CRAT mutations; reduced TfR1 palmitoylation and abnormal recycling in patient fibroblasts; artesunate rescue in vitro. The source of all 26 HPO annotations and of the PS3 evidence that carries the gene-disease assertion. |
| [40788509](https://pubmed.ncbi.nlm.nih.gov/40788509/) | second family | Homozygous NM_001286611.1:c.1460A>C (p.Lys487Thr) in a consanguineous Pashtun family. The allele with strong computational support and no functional assay. |
| [9395447](https://pubmed.ncbi.nlm.nih.gov/9395447/) | protein function | REPS1 as an EH-domain protein binding RalBP1, tyrosine-phosphorylated after EGF stimulation, complexing with Crk and Grb2 SH3 domains. Supports GO:0017124 and the adaptor role. |
| [35180557](https://pubmed.ncbi.nlm.nih.gov/35180557/) | epidemiological denominator | Combined lifetime risk of 13 recessive NBIA disorders 0.88 per 100,000 (95% CI 0.70-1.10) from gnomAD. Frames the REPS1 contribution as negligible. |
| [19014383](https://pubmed.ncbi.nlm.nih.gov/19014383/) | cell-type selectivity | Mature oligodendrocytes stain most strongly for iron yet lack TfR1 protein and mRNA; Tim-2 is their H-ferritin receptor. Rules out direct TfR1 action on mature oligodendrocytes. |
| [25206366](https://pubmed.ncbi.nlm.nih.gov/25206366/) | developmental window | TfR1 and ferritin-H are upregulated during oligodendrocyte maturation. Defines the window in which a TfR1 recycling defect can impair myelination. |
| [22138408](https://pubmed.ncbi.nlm.nih.gov/22138408/) | neuronal iron route | Transferrin is the major source of iron delivery to neurons. Links the lesion to the cerebellar and basal ganglia phenotype. |
| [37831662](https://pubmed.ncbi.nlm.nih.gov/37831662/) | prognosis comparator | MPAN natural history, 85 patients: onset at 9 years, 50% wheelchair dependent after 16 years, UPDRS and Schwab and England progress while the Barry-Albright scale does not. The only quantitative recessive-NBIA course data. |
| [31202468](https://pubmed.ncbi.nlm.nih.gov/31202468/) | treatment extrapolation | Deferiprone in PKAN: 18-month randomised trial plus extension, BAD difference -1.51 points (95% CI -3.19 to 0.16, p=0.076), anaemia in 12 of 58. |
| [21791473](https://pubmed.ncbi.nlm.nih.gov/21791473/) | treatment extrapolation | Pilot deferiprone in 6 NBIA patients, reduced pallidal iron in 2, mild to moderate motor improvement in 3. |
| [20207700](https://pubmed.ncbi.nlm.nih.gov/20207700/) | treatment extrapolation | Multi-centre retrospective pallidal DBS experience across NBIA. |
| [22515741](https://pubmed.ncbi.nlm.nih.gov/22515741/) | treatment extrapolation | Summarises the significant dystonia improvement with bilateral pallidal DBS in NBIA. |
| [42332177](https://pubmed.ncbi.nlm.nih.gov/42332177/) | challenges the chelation rationale | Deferiprone consistently reduces brain iron on imaging but worsens clinical outcomes in Parkinson disease and Alzheimer disease, a translational paradox. |
| [29944857](https://pubmed.ncbi.nlm.nih.gov/29944857/) | comparative acylation phenotype | *Zdhhc9* mutant mice show a 36% reduction in corpus callosum volume; human ZDHHC9 mutations cause intellectual disability with corpus callosum hypoplasia. Phenotypic convergence with NBIA7 from a different acylation gene. |
| [39419454](https://pubmed.ncbi.nlm.nih.gov/39419454/) | methodological precedent | Fibroblasts from 11 *C19orf12* patients show cellular aberrations correlating with disease severity under OXPHOS-promoting conditions. Names REPS1 among the newer NBIA genes and demonstrates the fibroblast approach that NBIA7 needs at scale. |

Additional papers reviewed that inform the background and carry no NBIA7-specific claim: [32993319](https://pubmed.ncbi.nlm.nih.gov/32993319/) and [27714689](https://pubmed.ncbi.nlm.nih.gov/27714689/) on oligodendrocyte iron metabolism and oxidative vulnerability, [37860913](https://pubmed.ncbi.nlm.nih.gov/37860913/) and [42635102](https://pubmed.ncbi.nlm.nih.gov/42635102/) on transferrin and oligodendroglial differentiation, [40890756](https://pubmed.ncbi.nlm.nih.gov/40890756/), [41353868](https://pubmed.ncbi.nlm.nih.gov/41353868/), [41086885](https://pubmed.ncbi.nlm.nih.gov/41086885/) and [42352319](https://pubmed.ncbi.nlm.nih.gov/42352319/) on S-palmitoylation in disease, [35150145](https://pubmed.ncbi.nlm.nih.gov/35150145/) and [40158736](https://pubmed.ncbi.nlm.nih.gov/40158736/) on PPT1 and depalmitoylation in CLN1 disease, [31747610](https://pubmed.ncbi.nlm.nih.gov/31747610/) on ZDHHC9 in dendrite outgrowth and inhibitory synapse formation, [33692746](https://pubmed.ncbi.nlm.nih.gov/33692746/) on the TIRCON network, [34002881](https://pubmed.ncbi.nlm.nih.gov/34002881/) and [42506055](https://pubmed.ncbi.nlm.nih.gov/42506055/) on NBIA therapeutic development, [28659169](https://pubmed.ncbi.nlm.nih.gov/28659169/) on PBT434 and iron-mediated neurodegeneration, and [33141066](https://pubmed.ncbi.nlm.nih.gov/33141066/) on iron import during post-stroke repair.

### Evidence source types

| Claim | Source type | n |
|---|---|---|
| Clinical phenotype, 26 HPO terms | human clinical | 2 patients, 1 family |
| Second causal allele | human clinical | 2 patients, 1 family |
| TfR1 palmitoylation and recycling defect, artesunate rescue | in vitro, patient fibroblasts | 2 patients |
| REPS1 as EH-domain RalBP1-binding adaptor | in vitro biochemistry | n/a |
| Network position, expression class, constraint, conservation, variant prediction, phenotype overlap | computational, database | 221 orthologues, 4,315 gnomAD variants, 307 ClinVar records, 13 HPO annotation sets |
| Oligodendrocyte and neuronal iron routes | model organism and in vitro | rodent |
| Natural history comparator | human clinical | 85 MPAN patients |
| Deferiprone efficacy | human clinical trial | 89 PKAN patients |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Four patients in two families.** Every clinical statement about NBIA7 has a denominator of 2. HPO frequencies are n/2 and cannot be converted to percentages. The phenotypic distances computed in F13 measure published descriptions, not true phenotypic distance, and a 26-term set from 2 patients will understate the real feature range.

<i class="fa-solid fa-triangle-exclamation"></i> **One functional assay carries the gene-disease relationship.** The fibroblast TfR1 palmitoylation and recycling result has never been replicated, never been reproduced in an independent laboratory, and never been applied to the second family. Removing it from the ACMG calculation drops p.Val78Leu to a VUS and the gene-disease validity below Limited.

<i class="fa-solid fa-triangle-exclamation"></i> **The computational evidence contradicts the pathogenicity call for the only Pathogenic allele.** This could mean the predictors fail on a subtle EH-domain interface change, or that the variant is not causal. The analyses here cannot distinguish these.

<i class="fa-solid fa-triangle-exclamation"></i> **Steps 2, 5A, 6A, 5B and 6B of the causal chain are inferred, not demonstrated.** The link from REPS1 to the coated-pit module is network inference. The neuronal iron, oxidative damage and oligodendrocyte precursor steps come from general cell biology in rodent systems, not from REPS1 tissue.

<i class="fa-solid fa-triangle-exclamation"></i> **No model organism, no neuropathology, no omics.** There is no brain tissue from a REPS1 patient, no animal to generate it, and no transcriptomic, proteomic or metabolomic dataset for this disease in GEO, PRIDE or MetaboLights.

<i class="fa-solid fa-triangle-exclamation"></i> **No natural history, no prognosis, no treatment data.** Every statement in sections 11 and 12 is extrapolated from PKAN or MPAN cohorts with different genes, different onset ages and different dominant phenotypes.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Is the palmitoylation defect TfR1-specific or a general S-acylation lesion? Which ZDHHC enzyme acylates TfR1, and is it mislocalized in REPS1 cells? Are other AP-2 cargoes mishandled? Does the raised VLCFA in one patient indicate a wider lipid handling defect or is it incidental? Is there a REPS1 founder allele in South Asian populations? Does systemic iron status in infancy modify the course?

---

## Proposed follow-up experiments and actions

1. <i class="fa-solid fa-vial"></i> **Run the fibroblast TfR1 palmitoylation and recycling assay on the 2025 Pashtun family carrying p.Lys487Thr.** This is the single most informative outstanding experiment. That allele has strong computational and conservation support (SIFT deleterious 44/44, PolyPhen 0.985-0.996, lysine conserved in 89.1% of 221 orthologues) and no functional data, while the ClinVar Pathogenic allele has the opposite profile. A positive assay would convert two half-supported reports into one well-supported gene-disease assertion and would let ClinGen classify the relationship.

2. <i class="fa-solid fa-flask"></i> **Generate a *Reps1* p.Lys487Thr knock-in mouse**, not a knockout. pLI 0.865 and zero pLoF homozygotes in gnomAD argue a null is lethal or uninformative. Read out brain iron by MRI and histochemistry, Purkinje cell counts, corpus callosum thickness and myelin content, TfR1 palmitoylation in brain lysate, and motor behaviour. Include an oligodendrocyte-lineage conditional allele to separate the neuronal and myelination branches.

3. <i class="fa-solid fa-microscope"></i> **Test whether the palmitoylation defect is TfR1-specific.** Acyl-biotin exchange or acyl-resin-assisted capture proteomics on patient versus control fibroblasts, with and without artesunate, would say whether REPS1 loss produces a broad S-acylome shift or a narrow one. A broad shift would reclassify NBIA7 alongside the S-acylation disorders and would redirect therapy away from iron chelation.

4. <i class="fa-solid fa-dna"></i> **Submit p.Lys487Thr to ClinVar** with the family segregation data, and **re-curate VCV000503503** with explicit ACMG criteria. The current "no assertion criteria provided" status for the only Pathogenic allele in the gene is the reason diagnostic laboratories return REPS1 findings as VUS.

5. <i class="fa-solid fa-table"></i> **Fix the curation conflict in the knowledge base.** Record the 26 HPO terms with n/2 frequencies as primary. Add HP:0002063 rigidity and HP:0001266 choreoathetosis only with the qualifier "reported in the OMIM narrative, absent from the structured annotation derived from the same patients". Flag the disease as a provisional gene-disease relationship.

6. <i class="fa-solid fa-magnifying-glass"></i> **Reanalyse existing exome and genome cohorts for biallelic REPS1 variants** in children with infantile cerebellar atrophy, thin corpus callosum and brain iron, through GeneMatcher and the TIRCON network. Four patients is too few for any statement about the disease; the discriminating phenotype combination identified in F13 gives a concrete query.

7. <i class="fa-solid fa-arrow-right"></i> **Enrol any identified REPS1 patient in the TIRCON International NBIA Registry (NCT05522374)**, which accepts all NBIA subtypes and is the only realistic route to a natural history. Use UPDRS and the Schwab and England ADL scale as progression measures; do not use the Barry-Albright Dystonia scale, which did not progress measurably in MPAN.

8. <i class="fa-solid fa-pills"></i> **Take artesunate from fibroblast to animal before considering it in a patient.** Eight years have passed since the in vitro rescue with no follow-up. The prediction from the cell biology is that any TfR1-trafficking intervention acts on the white matter component only within an early postnatal window, which an animal model can test and a case report cannot.


## Artifacts

- [OpenScientist final report](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Neurodegeneration_With_Brain_Iron_Accumulation_7-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 30 |
| On topic | 4 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:42506055` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40890756` (1 mention) - Recent advances in S-palmitoylation and its emerging roles in human diseases.
  - shared terms: disease
- `PMID:41086885` (1 mention) - The emerging role of palmitoyl acyltransferase zDHHC5 in health and disease: A review.
  - shared terms: disease
- `PMID:42352319` (1 mention) - Protein Palmitoylation as a Molecular Switch Linking Regulated Cell Death and Disease.
  - shared terms: disease

Weighed against this report's own most characteristic terms: `reps1`, `class`, `fa-solid`, `patient`, `nbia7`, `iron`, `disease`, `phenotype`, `brain`, `nbia`, `tfr1`, `fa-circle-xmark`, `fibroblast`, `annotation`, `callosum`, `corpus`, `gene`, `exist`, `variant`, `loss`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 96 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 8 |
| Terms whose name was checked | 37 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 11 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0054763` (4 mentions) - the report calls it "MONDO"; MONDO calls it **neurodegeneration with brain iron accumulation 7**
- `HP:0003593` (4 mentions) - the report calls it "shared by 1 of 12 other subtypes", "Infantile onset"; HP calls it **Infantile onset**
- `HP:0001251` (4 mentions) - the report calls it "8 of 12", "Ataxia"; HP calls it **Ataxia**
- `HP:0001272` (6 mentions) - the report calls it "6 of 12", "Cerebellar atrophy"; HP calls it **Cerebellar atrophy**
- `HP:0002079` (6 mentions) - the report calls it "2 of 12", "Hypoplasia of the corpus callosum"; HP calls it **Hypoplasia of the corpus callosum**
- `HP:0012675` (6 mentions) - the report calls it "3 of 12", "Iron accumulation in brain"; HP calls it **Iron accumulation in brain**
- `HP:0002505` (9 mentions) - the report calls it "3 of 12", "Loss of ambulation"; HP calls it **Loss of ambulation**
- `HP:0033643` (7 mentions) - the report calls it "raised VLCFA", "Raised VLCFA"; HP calls it **Increased circulating very long-chain fatty acid concentration**
- `NCIT:C15215` (1 mention) - the report calls it "Deep brain stimulation of globus pallidus internus"; NCIT calls it **Cryosurgery**
- `NCIT:C61928` (1 mention) - the report calls it "Deferiprone (iron chelation)"; NCIT calls it **Rimantadine Hydrochloride**
- `NCIT:C15345` (1 mention) - the report calls it "Gastrostomy and nutritional support"; NCIT calls it **Ureterostomy**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `NCIT:C1858` (BMS-247550) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002420` (1 mention) - the report calls it "Basal ganglia"; UBERON calls it **basal ganglion**, and lists "basal ganglia" among its other names
- `UBERON:0002240` (1 mention) - the report calls it "Spinocerebellar tract"; UBERON calls it **spinal cord**, and lists "cerebrocerebellar fissure" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0003593` - called "shared by 1 of 12 other subtypes", "Infantile onset"
- `HP:0001251` - called "8 of 12", "Ataxia"
- `HP:0001272` - called "6 of 12", "Cerebellar atrophy"
- `HP:0002079` - called "2 of 12", "Hypoplasia of the corpus callosum"
- `HP:0012675` - called "3 of 12", "Iron accumulation in brain"
- `HP:0002505` - called "3 of 12", "Loss of ambulation"
- `HP:0033643` - called "raised VLCFA", "Raised VLCFA"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `UMLS`, `GARD`, `MGI`, `ORPHA`.