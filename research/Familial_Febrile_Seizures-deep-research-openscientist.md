---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T21:22:39.880203'
end_time: '2026-12-04T21:22:41.542831'
duration_seconds: 1.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Febrile Seizures
  mondo_id: MONDO:0000032
  category: Mendelian
  causal_genes: SCN1A, GABRG2
  omim_id: not recorded
  synonyms: seizures, familial febrile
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
provider_job_id: 1b51db06-8523-4115-9bb6-a1961373d28a
provider_job_url: https://www.openscientist.io/job/1b51db06-8523-4115-9bb6-a1961373d28a
run_metadata:
  job_id: 1b51db06-8523-4115-9bb6-a1961373d28a
citation_count: 52
reference_validation:
  total_references: 55
  verified: 55
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 55
  on_topic: 27
  validator_version: 0.8.0
term_validation:
  total_terms: 140
  verified: 113
  not_found: 0
  obsolete: 0
  unverifiable: 27
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 37
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: DOID:0111297
    reported_labels:
    - Disease Ontology
    ontology_label: familial febrile seizures
  - term_id: NCBITaxon:32603
    reported_labels:
    - HHV-6A
    ontology_label: Human betaherpesvirus 6A
  - term_id: NCBITaxon:32604
    reported_labels:
    - HHV-6B
    ontology_label: Human betaherpesvirus 6B
  - term_id: MONDO:0011891
    reported_labels:
    - FEB8
    ontology_label: febrile seizures, familial, 8
  labels_variant: 11
  unresolvable_prefixes:
  - NCBIGene
  - OMIMPS
  - OMIM
  - MGI
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 26
artifact_sources:
  openscientist_artifacts_zip: 26
artifacts:
- filename: final_report.html
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_alliance_gabrg2_models.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_alliance_gabrg2_models.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance gabrg2 models
- filename: provenance_alliance_scn1a_models.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_alliance_scn1a_models.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist alliance scn1a models
- filename: provenance_clingen_gv.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_clingen_gv.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clingen gv
- filename: provenance_clinvar_fs_variants.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_clinvar_fs_variants.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar fs variants
- filename: provenance_ct_febrile_seizure.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_ct_febrile_seizure.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ct febrile seizure
- filename: provenance_gene_condition.tsv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gene_condition.tsv
  media_type: text/tab-separated-values
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gene condition
- filename: provenance_gtr_gabrg2.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gtr_gabrg2.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtr gabrg2
- filename: provenance_gtr_scn1a.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gtr_scn1a.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gtr scn1a
- filename: provenance_hpo_annotations.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_hpo_annotations.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpo annotations
- filename: provenance_ontology_terms.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_ontology_terms.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist ontology terms
- filename: provenance_orthologs.csv
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_orthologs.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist orthologs
- filename: provenance_plot_1.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Febrile Seizures
- **MONDO ID:** MONDO:0000032 (if available)
- **Causal gene(s):** SCN1A, GABRG2
- **OMIM:** not recorded
- **Synonyms:** seizures, familial febrile
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Febrile Seizures** covering all of the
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

# Familial febrile seizures (MONDO:0000032): a disease knowledge base report

## Summary

Familial febrile seizures is an autosomal dominant, incompletely penetrant susceptibility to fever-triggered seizures occurring between 3 months and 6 years of age. The two causal genes for this entry are **SCN1A** (HGNC:10585, NCBIGene:6323, 2q24.3), encoding the Nav1.1 voltage-gated sodium channel alpha subunit, and **GABRG2** (HGNC:4098, NCBIGene:2566, 5q34), encoding the gamma-2 subunit of the GABA-A receptor. Both genes converge on one physical state, a net loss of GABAergic inhibition in neocortex, hippocampus and the thalamocortical loop, by opposite molecular routes. SCN1A acts by loss of sodium current in the parvalbumin-positive fast-spiking interneurons that supply inhibition. GABRG2 acts by dominant-negative misassembly of the receptor that receives it.

The difference between the two routes is visible in primary variant data. Among 1053 ClinVar records retrieved for febrile-seizure traits, SCN1A pathogenic and likely pathogenic alleles are missense-weighted (122/223, 54.7%) while GABRG2 pathogenic alleles are truncating or splice-weighted (80/120, 66.7%), odds ratio 3.18 for missense share, Fisher two-sided p = 1.5e-6. The gnomAD v4.1 release explains why: SCN1A sits at the 0.23rd LOEUF percentile genome-wide (LOEUF 0.098, 9 observed loss-of-function alleles against 159.5 expected, pLI 1.00), so heterozygous SCN1A truncation presents as Dravet syndrome rather than as simple familial febrile seizures, leaving the mild end of the spectrum to partial-loss-of-function missense alleles. GABRG2 tolerates about four times more loss of function (LOEUF 0.428, 11.9th percentile), which is consistent with GABRG2 truncating alleles transmitting through unaffected parents.

MONDO:0000032 is an aggregated disease-level grouping term equivalent to OMIM phenotypic series **OMIMPS:121210** and **DOID:0111297**, with 14 descendants (FEB1 to FEB11 plus two GEFS+ entries). Two of those descendants should not be populated: GEFS+7/FEB3B (SCN9A) and FEB11 (CPA6) are ClinGen-refuted, and population constraint gives an independent reason, since neither gene shows any depletion of damaging variation (SCN9A 94 observed loss-of-function alleles against 130.5 expected, pLI 0.000; CPA6 29 against 29.6, pLI 0.000, missense Z -0.08). The 2q24 adjacency between SCN1A (FEB3A) and SCN9A (FEB3B) is the exact name-versus-gene hazard the brief warned about, and this report follows the identifiers given.

Fever supplies the second input through IL-1beta signalling and the rate of temperature rise. Antipyretics do not prevent recurrence across fever episodes (OR 0.92, 95% CI 0.57-1.48), a negative result consistent with that mechanism. The *Gabrg2*(Q390X) knock-in mouse is the only genotype among 77 MGI genotypes across both genes annotated with the phenotype "febrile seizures", and it carries reduced miniature inhibitory postsynaptic current amplitude and absence seizures in the same animal, linking molecular lesion to clinical sign directly.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: the two causal genes reach the same phenotype by different variant classes

All ClinVar records matching `SCN1A[gene] AND "febrile seizures"[dis]` (n = 485) and `GABRG2[gene] AND "febrile seizures"[dis]` (n = 568) were retrieved on 2026-12-04. The pathogenic or likely pathogenic (P/LP) proportion is 223/485 (46.0%) for SCN1A and 120/568 (21.1%) for GABRG2, odds ratio 3.18, Fisher two-sided p = 9.4e-18.

Parsing molecular consequence from ClinVar HGVS titles gives the composition below.

| Consequence | SCN1A P/LP (n = 223) | GABRG2 P/LP (n = 120) |
|---|---|---|
| Missense | 122 (54.7%) | 33 (27.5%) |
| Frameshift | 38 (17.0%) | 25 (20.8%) |
| Nonsense | 30 (13.5%) | 20 (16.7%) |
| Splice-region or intronic | 18 (8.1%) | 17 (14.2%) |
| Gross deletion | 11 (4.9%) | 18 (15.0%) |
| **Truncating or splice, combined** | **97 (43.5%)** | **80 (66.7%)** |

The missense-share contrast is OR 3.18, p = 1.5e-6. The truncating-or-splice contrast is OR 0.38, p = 4.4e-5. Variant class is about 95% single-nucleotide for both genes (SCN1A 414/485, GABRG2 502/568).

Trait labels attached to the P/LP records separate the two genes further. SCN1A: generalized epilepsy with febrile seizures plus type 2 n = 201, severe myoclonic epilepsy in infancy (Dravet) n = 103, early-infantile developmental and epileptic encephalopathy n = 87, familial hemiplegic migraine 3 n = 41. GABRG2: "Febrile seizures, familial, 8" n = 130, childhood absence epilepsy susceptibility 2 n = 107, developmental and epileptic encephalopathy 74 n = 10.

Review quality is thin. Only 12 SCN1A records and **zero** GABRG2 records carry expert-panel review, and 149 of 1053 records (14.2%) carry conflicting classifications.

{{figure:plot_1.png|caption=ClinVar classification and molecular consequence spectrum for SCN1A and GABRG2 variants indexed under febrile seizure conditions. SCN1A pathogenic alleles are missense-weighted (54.7 percent); GABRG2 pathogenic alleles are truncating or splice-weighted (66.7 percent).}}

The functional reading is that SCN1A febrile-seizure alleles cause partial loss of Nav1.1 function rather than whole-allele loss, while GABRG2 alleles generate stable misfolded gamma-2 subunits with dominant-negative effects on receptor assembly. The same ClinVar records carry both mild labels (FEB8, GEFS+2) and severe labels (Dravet, DEE), so familial febrile seizures sits on a severity continuum with the encephalopathies rather than being a genetically separate entity.

<i class="fa-solid fa-triangle-exclamation"></i> A correction applies to the first statement of this finding. Initial recording quoted p < 1e-20 and p = 4e-7; the recomputed exact Fisher values are 9.4e-18 and 1.5e-6. Direction and magnitude of every contrast hold.

### <i class="fa-solid fa-chart-column"></i> Finding 2: SCN1A is among the 80 most loss-of-function-intolerant genes in the human genome

gnomAD v4.1 constraint metrics on MANE-select transcripts, 34,650 genes with a LOEUF value, downloaded 2026-12-04.

| Gene | Observed / expected LoF | o/e | LOEUF | LOEUF percentile | pLI | Missense Z |
|---|---|---|---|---|---|---|
| SCN2A (for scale) | - | - | 0.161 | 1.2nd | - | - |
| **SCN1A** | 9 / 159.5 | 0.056 | **0.098** | **0.23rd** | 1.00 | 7.62 (99.76th) |
| GABRA1 | - | - | 0.282 | 5.0th | - | 4.27 |
| STX1B | - | - | 0.308 | 6.0th | - | 3.61 |
| **GABRG2** | 13 / 48.3 | 0.269 | **0.428** | **11.9th** | 0.9996 | 3.93 (95.8th) |
| SCN1B | - | - | 0.710 | 29.3rd | 0.198 | 1.93 |
| SCN9A (refuted) | 94 / 130.5 | 0.72 | 0.855 | 40.7th | 0.000 | 1.25 |
| CPA6 (refuted) | 29 / 29.6 | 0.98 | 1.338 | 78.0th | 0.000 | -0.08 |

{{figure:plot_2.png|caption=Genome-wide gnomAD v4.1 LOEUF and missense Z distributions across 34,650 MANE-select transcripts, with SCN1A and GABRG2 marked. SCN1A sits at the 0.23rd LOEUF percentile and the 99.76th missense Z percentile.}}

Heterozygous loss of SCN1A is removed from the population almost completely. That explains the pattern in Finding 1: SCN1A truncating alleles present as Dravet syndrome, so the febrile-seizure end of the SCN1A spectrum is carried by missense alleles with partial loss of function. GABRG2 tolerates about four times more loss of function, which matches GABRG2 truncating alleles being compatible with a milder, incompletely penetrant phenotype and being transmitted through unaffected carriers, as in the Q40X family where the father was healthy ([PMID: 24480790](https://pubmed.ncbi.nlm.nih.gov/24480790/)).

High missense constraint in both genes (Z 7.62 and 3.93) means a novel missense variant in either gene carries real prior probability of pathogenicity, supporting PP2-type ACMG evidence for SCN1A and GABRG2 and explicitly not for SCN1B, SCN9A or CPA6.

### <i class="fa-solid fa-circle-xmark"></i> Finding 3: two FEB loci under MONDO:0000032 are refuted gene-disease relationships

ClinGen gene-disease validity (downloaded 2026-12-04) for genes claimed at FEB or GEFS+ loci:

| Gene-disease relationship | ClinGen classification |
|---|---|
| SCN1A - GEFS+ (MONDO:0018214, AD) | Definitive |
| SCN1A - Dravet syndrome | Definitive |
| SCN1B - GEFS+ | Definitive |
| STX1B - GEFS+ | Definitive |
| GABRG2 - epilepsy (MONDO:0005027, AD) | Definitive |
| GABRA1 - epilepsy | Definitive |
| SCN1A - familial hemiplegic migraine | Moderate |
| SCN1B - Brugada syndrome 1 | Disputed |
| CPA6 - epilepsy (AR) | Disputed |
| **SCN9A - epilepsy (AD)** | **Refuted** |
| **CPA6 - epilepsy (AD)** | **Refuted** |

Testing whether population constraint predicts curation: LOEUF for the 5 Definitive genes (median 0.31) against the 2 Refuted genes (median 1.10) gives Mann-Whitney U = 0.0, one-sided p = 0.048, with perfect rank separation. Missense Z gives the same result (Definitive median 3.93, Refuted median 0.59, U = 10.0, p = 0.048).

{{figure:plot_3.png|caption=LOEUF against missense Z for the seven genes claimed at febrile seizure or GEFS+ loci, coloured by ClinGen gene-disease validity. The five Definitive genes separate perfectly from the two Refuted genes on both axes.}}

<i class="fa-solid fa-triangle-exclamation"></i> With n = 7, p = 0.048 is the smallest achievable value, so this is a consistency check rather than an independently powered inference.

The SCN9A case is a cautionary adjacency. SCN9A lies about 50 kb from SCN1A on 2q24.3, so linkage to FEB3 does not distinguish them, and only SCN1A survives functional and population scrutiny. SCN1B sits at the boundary (LOEUF 0.710, pLI 0.198) yet is Definitive for GEFS+, fitting a mechanism of missense dysfunction and biallelic loss rather than simple haploinsufficiency.

### <i class="fa-solid fa-brain"></i> Finding 4: HPO annotations split the two genes along the same axis as the variant data

HPO disease annotations were retrieved from the Jackson Laboratory API for all 12 OMIM entries in the MONDO:0000032 / OMIMPS:121210 series. Nine returned annotations, giving 61 disease-phenotype pairs. OMIM:611515 (FEB7), OMIM:612637 (FEB10) and the MONDO ID itself returned 404.

| HPO term | Label | Subtypes annotated | Recorded frequencies |
|---|---|---|---|
| HP:0002373 | Febrile seizure (3 months to 6 years) | 9/9 | FEB8 13/14, FEB6 20/20, FEB11 4/4 |
| HP:0002069 | Bilateral tonic-clonic seizure | 8/9 | FEB8 7/14 |
| HP:0010819 | Atonic seizure | 6/9 | - |
| HP:0011463 | Childhood onset | 6/9 | FEB5 20/20 |
| HP:0010818 | Generalized tonic seizure | 5/9 | - |
| HP:0003593 | Infantile onset | 2/9 (FEB4, FEB5) | - |

GABRG2 / FEB8-specific terms: HP:0002121 generalized non-motor (absence) seizure, HP:0010849 EEG with spike-wave complexes (>3.5 Hz), HP:0002392 EEG with polyspike wave complexes, HP:0003829 typified by incomplete penetrance. FEB9 carries the same absence plus spike-wave pair.

SCN1A / GEFS+2 (OMIM:604403, MONDO:0011461) has the largest term set at 11 terms and is the only subtype annotated with HP:0007359 focal-onset seizure, HP:0006813 focal hemiclonic seizure, HP:0002123 generalized myoclonic seizure and HP:0003828 variable expressivity.

Inheritance: HP:0000006 autosomal dominant in 8/9 subtypes. HP:0000007 autosomal recessive appears only in FEB11 (CPA6), the refuted locus.

HP:0002373 is the single obligate term for the grouping, and the age window written into its label (3 months to 6 years) supplies the temporal answer directly from the ontology.

### <i class="fa-solid fa-flask"></i> Finding 5: mouse models recapitulate both routes and explain incomplete penetrance

The Alliance of Genome Resources model endpoint returned 47 genotypes for *Scn1a* (MGI:98246) and 30 for *Gabrg2* (MGI:95623).

Disease-model assertions: *Scn1a* Dravet syndrome 8 genotypes, GEFS+ 5, autism spectrum disorder 2. *Gabrg2* GEFS+ 1.

The single *Gabrg2* GEFS+ model is **Gabrg2(tm1.2Rmac)/Gabrg2(+)**, the heterozygous Q390X knock-in on C57BL/6 * C57BL/6J * SJL. It is the only genotype in either gene set carrying the MP term "febrile seizures". Full annotation set: abnormal nervous system electrophysiology, absence seizures, decreased miniature inhibitory postsynaptic current amplitude, febrile seizures, increased locomotor activity, increased susceptibility to pharmacologically induced seizures, increased vertical activity, myoclonus, seizures, sudden unexpected death in epilepsy, tonic-clonic seizures.

*Scn1a* GEFS+ models all carry the tm1.1Aesc allele (R1648H knock-in), and strain background changes the phenotype:

| Genotype and background | Phenotype |
|---|---|
| Scn1a(tm1.1Aesc)/+ on 129X1/SvJ * C57BL/6J * SJL | seizures, tonic seizures, tonic-clonic seizures, abnormal spike wave discharge, environmentally induced seizures, abnormal GABA-mediated receptor currents |
| Scn1a(tm1.1Aesc)/+ on 129S6/SvEvTac * 129X1/SvJ * C57BL/6J | increased susceptibility to pharmacologically induced seizures only |
| Scn1a(tm1.1Aesc) homozygote, SJL background | adds impaired action potential firing, maximal tonic hindlimb extension, weight loss, postnatal lethality with complete penetrance |
| Scn1a(tm1.1Aesc)/+ with Kcnq2(Nmf134)/+ | convulsive seizures, tonic-clonic seizures, decreased survivor rate, postnatal lethality with incomplete penetrance |
| Scn1a(tm1.1Aesc)/+ with Tg(Eno2-Scn2a1*)Q54Mm | convulsive seizures, tonic-clonic seizures, postnatal lethality with complete penetrance |

Alliance flags the last two with modifierRelationshipTypes ameliorated_by and exacerbated_by, so **Kcnq2 and Scn2a are demonstrated modifier loci**.

Across all 47 *Scn1a* genotypes the commonest phenotypes are premature death (19), convulsive seizures (11), seizures (10), postnatal lethality with complete penetrance (10), tonic-clonic seizures (8), environmentally induced seizures (7). Across all 30 *Gabrg2* genotypes: abnormal inhibitory postsynaptic currents (6), increased susceptibility to pharmacologically induced seizures (4), absence seizures (3), postnatal lethality with complete penetrance (3).

{{figure:plot_4.png|caption=HPO annotation matrix across the MONDO:0000032 locus series (left) and mouse model phenotype recapitulation for Scn1a and Gabrg2 genotypes (right). HP:0002373 is the obligate term; the Gabrg2 Q390X knock-in is the only genotype annotated with febrile seizures.}}

<i class="fa-solid fa-lightbulb"></i> The strain-background contrast is the mechanistic account of the 60-69% penetrance seen in human pedigrees. The identical R1648H allele produces overt spontaneous seizures or merely a lowered chemoconvulsant threshold depending on unlinked modifier alleles, so penetrance in human pedigrees is modifier-dependent rather than a fixed property of the variant.

### <i class="fa-solid fa-magnifying-glass"></i> Finding 6: diagnosis is by broad panel, and the field is genotype-blind in treatment

NCBI Genetic Testing Registry, retrieved 2026-12-04: 190 clinical tests list SCN1A, 94 list GABRG2, 149 are indexed under "febrile seizures".

| Metric | SCN1A | GABRG2 |
|---|---|---|
| Single-gene tests | 53/190 (27.9%) | 20/94 (21.3%) |
| Panels 2-50 genes | 40 | - |
| Panels 51-500 genes | 72 | - |
| Exome-scale (>500 genes) | 25 | 9 |
| Median panel size | 68 genes | 124.5 genes |

56 tests list both genes, including "Febrile seizures / genetic epilepsy with febrile seizures plus (GEFS+)", "Seizures, familial febrile: Full gene sequencing panel", "Epilepsy, generalized, with febrile seizures plus: Full gene sequencing panel", the Invitae Epilepsy Panel, a Dravet Syndrome NGS Panel and the 1501-gene EpiXpanded Panel. Tests are offered mainly from the United States (69 SCN1A, 36 GABRG2), Spain, Germany, Portugal and Turkey.

ClinicalTrials.gov v2, condition "febrile seizure": 37 registered studies, 21 interventional.

| Class | Studies |
|---|---|
| Antiseizure prophylaxis | NCT04364321 clonazepam vs intermittent diazepam (n=74); NCT05860153 intermittent levetiracetam vs diazepam (n=100); NCT03631901 melatonin vs diazepam (phase 4, n=60) |
| Antipyretics | NCT00568217 diclofenac/paracetamol/ibuprofen (n=231, started 1997); NCT03399318 aggressive antipyretics in CNS malaria (n=256) |
| Vaccine safety | NCT06038617 mRNA COVID-19 with routine childhood vaccines (n=347); NCT03165981 simultaneous vs sequential vaccination (n=221) |
| Parent education | 4 studies (NCT07027501, NCT06676020, NCT05947006, NCT05649891) |
| Mechanism-directed | NCT01370044 carbogen 5% CO2 (phase 2/3, n=96); NCT07281027 anakinra vs tocilizumab in NORSE (phase 3, n=438) |
| Gene-directed | ETX101 (AAV9, GABAergic-interneuron-targeted SCN1A upregulation): NCT05419492 (phase 1/2, n=113), NCT06112275 (n=4, Australia) |

**No registered interventional trial targets GABRG2, and none enrols on the basis of genetically defined febrile seizures.**

{{figure:plot_5.png|caption=Genetic testing panel sizes for SCN1A and GABRG2 in the NCBI Genetic Testing Registry, registered interventional trial categories on ClinicalTrials.gov, and vaccine-attributable febrile seizure risk estimates.}}

GABRG2 is almost never tested alone and has zero expert-panel ClinVar classifications, so a GABRG2-related diagnosis in practice arrives as an incidental result of a broad epilepsy panel ordered for another indication. That combination of wide sequencing with thin curation is the mechanism by which variants of uncertain significance accumulate.

### <i class="fa-solid fa-virus"></i> Finding 7: the fever input acts systemically, and the vaccine window is narrow and dated

Vaccine Safety Datalink self-controlled risk-interval analysis of 532,375 children receiving a first measles-containing dose at 12-23 months ([PMID: 30478005](https://pubmed.ncbi.nlm.nih.gov/30478005/)): incidence rate ratio for seizures in days 7-10 against days 15-42 was **3.2 (95% CI 2.7-3.7)** in full-term and 3.9 (95% CI 2.5-6.0) in preterm children, ratio of IRRs 1.2 (95% CI 0.76-1.9), p = 0.41. Prematurity does not modify the risk.

German GePaRD claims cohort of 528,639 children at the second dose ([PMID: 35232594](https://pubmed.ncbi.nlm.nih.gov/35232594/)): 464 febrile convulsions in the 30 days after dose 2, adjusted OR 1.25 (95% CI 0.67-2.30) for MMRV against MMR+V and 1.04 (95% CI 0.82-1.32) for MMRV against MMR. Both intervals include 1, so the first-dose MMRV excess does not carry to the second dose.

Italian active surveillance in Puglia, 2149 children with completed follow-up ([PMID: 31591347](https://pubmed.ncbi.nlm.nih.gov/31591347/)): 992 adverse events after MMRV, reporting rate 46.2 per 100 doses, of which 109 (11.0%) serious and 82 judged causally consistent by the WHO algorithm.

Infectious triggers are HHV-6 and influenza ([PMID: 16939854](https://pubmed.ncbi.nlm.nih.gov/16939854/)). NCBI Taxon identifiers: NCBITaxon:32603 (HHV-6A), NCBITaxon:32604 (HHV-6B), NCBITaxon:11320 (Influenza A virus). CSF viral invasion is absent: in children with CNS complications of influenza, including 7 with febrile convulsions, neither HHV-6 nor HHV-7 DNA was detected in CSF ([PMID: 12586973](https://pubmed.ncbi.nlm.nih.gov/12586973/)). The trigger reaches the brain as a systemic pyrogenic signal.

<i class="fa-solid fa-circle-xmark"></i> HLA association with post-vaccination fever ([PMID: 33351701](https://pubmed.ncbi.nlm.nih.gov/33351701/), n = 82 typed, 13 with MMR-associated fever) gave nominal signals at A*29:02 (p = 0.036), B*57:01 (p = 0.018), C*06:02 (p = 0.006), C*14:02 (p = 0.022) and DRB1*15 (p = 0.045), none surviving Bonferroni correction. No validated immunogenetic predictor exists.

### <i class="fa-solid fa-heart-pulse"></i> Finding 8: epidemiology, penetrance and prognosis

| Parameter | Value | Source |
|---|---|---|
| Population frequency | 2-5% Europe and North America, 6-9% Japan | [PMID: 16887333](https://pubmed.ncbi.nlm.nih.gov/16887333/) |
| Population frequency | 2-4% Great Britain and United States, recur in 30% | [PMID: 34131913](https://pubmed.ncbi.nlm.nih.gov/34131913/) |
| Danish hospital-contact prevalence | 3.9% of 672,119 children | [PMID: 42734920](https://pubmed.ncbi.nlm.nih.gov/42734920/) |
| Incidence density, Ningbo | 4.34 per 1000 person-years (95% CI 4.27-4.40), peak 8.42 (95% CI 8.11-8.74) at 18-23 months | [PMID: 40509838](https://pubmed.ncbi.nlm.nih.gov/40509838/) |
| Recurrence | 21.6% (Ningbo); 27.6% of 631 Vietnamese children, 173 per 1000 person-years | [PMID: 40509838](https://pubmed.ncbi.nlm.nih.gov/40509838/), [PMID: 41840878](https://pubmed.ncbi.nlm.nih.gov/41840878/) |
| Recurrence predictors | age <21 months aHR 2.02 (1.45-2.81), family history aHR 1.83 (1.34-2.49), multiple seizures in one illness aHR 1.60 (1.17-2.21); 2-year recurrence 13.8% with 0 predictors to 63.1% with 3 | [PMID: 41840878](https://pubmed.ncbi.nlm.nih.gov/41840878/) |
| Progression to epilepsy | 5.5% over median 2.0 years, 29 per 1000 person-years; neurodevelopmental delay HR 8.78, focal seizures HR 3.23, family history of epilepsy HR 2.66, each recurrence HR 1.50 (C-index 0.87) | [PMID: 41409019](https://pubmed.ncbi.nlm.nih.gov/41409019/) |
| Penetrance | ~60% across 9 GEFS+ families (91/799 genealogy members with seizures, 63 with GEFS+) | [PMID: 9894880](https://pubmed.ncbi.nlm.nih.gov/9894880/) |
| Penetrance | 69% in 7 Italian GEFS+ families (167 individuals, 41 affected), SCN1A/SCN1B/SCN2A/GABRG2 all excluded | [PMID: 14738422](https://pubmed.ncbi.nlm.nih.gov/14738422/) |
| Acute hippocampal T2 hyperintensity after febrile status | 22/226, evolving to radiological hippocampal sclerosis in 70% of those followed | [PMID: 24318290](https://pubmed.ncbi.nlm.nih.gov/24318290/) |
| 10-year epilepsy incidence (FEBSTAT) | 30% overall, 71% with acute T2 hyperintensity, 23% with normal acute MRI | [PMID: 40770931](https://pubmed.ncbi.nlm.nih.gov/40770931/) |
| School-test difference, Denmark | -0.4 percentile points (95% CI -0.7 to -0.2) across 108,265 tests; girls -0.7, boys -0.2 | [PMID: 42734920](https://pubmed.ncbi.nlm.nih.gov/42734920/) |

Phenotype shares within GEFS+ families: FS+ 29.2%, FS 29.2%, idiopathic generalized epilepsy 18.2%, FS+ with focal seizures 13% ([PMID: 14738422](https://pubmed.ncbi.nlm.nih.gov/14738422/)).

### <i class="fa-solid fa-circle-xmark"></i> Finding 9: both genes are conserved to fish, the disease is not

NCBI Gene ortholog resolution, retrieved 2026-12-04, returned a 1:1 symbol-matched ortholog in every species queried for both genes. The only exception is the teleost genome-duplication paralogy at SCN1A (scn1laa and scn1lab).

| Species | NCBI Taxon | SCN1A ortholog | GABRG2 ortholog |
|---|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | NCBIGene:6323 | NCBIGene:2566 |
| *Mus musculus* | NCBITaxon:10090 | Scn1a NCBIGene:20265 (MGI:98246) | Gabrg2 NCBIGene:14406 (MGI:95623) |
| *Rattus norvegicus* | NCBITaxon:10116 | NCBIGene:81574 | NCBIGene:29709 |
| *Danio rerio* | NCBITaxon:7955 | scn1laa NCBIGene:393101 | gabrg2 NCBIGene:553402 |
| *Canis lupus familiaris* | NCBITaxon:9615 | NCBIGene:478775 | NCBIGene:489141 |
| *Felis catus* | NCBITaxon:9685 | NCBIGene:101081823 | NCBIGene:100286791 |
| *Bos taurus* | NCBITaxon:9913 | NCBIGene:529590 | NCBIGene:282240 |
| *Sus scrofa* | NCBITaxon:9823 | NCBIGene:106506270 | NCBIGene:100516405 |
| *Gallus gallus* | NCBITaxon:9031 | NCBIGene:771555 | NCBIGene:396289 |

No OMIA phene corresponding to familial febrile seizures is identifiable in any species, and targeted PubMed searching for a canine SCN1A-linked fever-triggered seizure disorder returned no papers. Canine idiopathic epilepsy is common but is not a fever-triggered, age-limited syndrome and maps to different loci. No VBO breed term applies. Veterinary relevance of MONDO:0000032 is recorded as not applicable.

---

## Mechanistic model

### Ordered causal chain

1. A **heterozygous germline variant** in SCN1A or GABRG2 is transmitted from a parent or arises de novo. *Demonstrated.* The chain then **branches** by gene.

**Branch A, SCN1A**

2a. The variant **reduces** Nav1.1 current, either by removing one functional allele or by impairing channel gating. *Demonstrated in vitro and in mouse.* The M145T allele segregating in all 12 affected members of an Italian simple febrile seizure family reduces current density by 60% and shifts the activation curve +10 mV ([PMID: 16326807](https://pubmed.ncbi.nlm.nih.gov/16326807/)). GO:0001518 voltage-gated sodium channel complex.

3a. Because Nav1.1 is concentrated at the proximal axon initial segment of parvalbumin-expressing fast-spiking interneurons, loss of current **causes** those interneurons to fail to sustain high-frequency firing. *Demonstrated in mouse.* In Scn1a+/- mice sodium current density is reduced in GABAergic interneurons while pyramidal cells are spared ([PMID: 40048808](https://pubmed.ncbi.nlm.nih.gov/40048808/), [PMID: 42257687](https://pubmed.ncbi.nlm.nih.gov/42257687/)), and antisense restoration of Nav1.1 normalizes PV interneuron sodium current and excitability ([PMID: 37812817](https://pubmed.ncbi.nlm.nih.gov/37812817/)). GO:0043194 axon initial segment; CL:4023036, CL:0000118.

**Branch B, GABRG2**

2b. A nonsense or frameshift gamma-2 subunit **is retained** in the endoplasmic reticulum and **traps** co-assembling wild-type alpha1 and beta2 subunits. *Demonstrated in vitro and in mouse.* Microinjection of mutated gamma-2 cDNA into HEK cells severely inhibits trafficking of alpha1 and beta2 and retains them in the ER ([PMID: 24480790](https://pubmed.ncbi.nlm.nih.gov/24480790/)). GO:0005783, GO:1902711.

3b. ER retention **reduces** the number of GABA-A receptors reaching the synaptic membrane, which **lowers** miniature inhibitory postsynaptic current amplitude. *Demonstrated in mouse*, annotated for the Q390X knock-in and reproduced independently in the A105T line ([PMID: 41053028](https://pubmed.ncbi.nlm.nih.gov/41053028/)). GO:0098982, GO:0045211.

**Branches rejoin**

4. Either route **produces** the same physical state: net loss of GABAergic inhibition relative to glutamatergic drive in neocortex, hippocampus and the thalamocortical loop. *Demonstrated.* UBERON:0001950, UBERON:0001954, UBERON:0001903.

5. A **febrile episode supplies the second input**, by three parallel routes that are not mutually exclusive:

   5i. Infection or measles-containing vaccination **raises** core temperature. *Demonstrated in humans*, IRR 3.2 in the 7-10 day post-vaccination window.

   5ii. The pyrogenic response **raises** IL-1beta, which acts on hippocampal neurons to increase excitability. *Demonstrated in rodent*, since IL-1beta receptor-deficient mice are resistant to experimental febrile seizures ([PMID: 15622539](https://pubmed.ncbi.nlm.nih.gov/15622539/)); *inferred in humans*.

   5iii. Hyperthermia-driven hyperventilation **produces** respiratory alkalosis, which raises neuronal pH and excitability. *Inferred in humans*; the carbogen trial NCT01370044 was designed to test this route and no positive result is published. Heat alone is sufficient in the mouse, where brief heat increases brain excitability and induces multiple seizure types in Gabrg2+/Q390X mice ([PMID: 28505490](https://pubmed.ncbi.nlm.nih.gov/28505490/)).

6. The combination **crosses** the seizure threshold during the developmental window in which GABAergic signalling and HCN channel composition are still immature, 3 months to 6 years. *Demonstrated in mouse; inferred in humans from the age distribution.*

7. The clinical event **appears**, and the chain **branches again**:

   7a. A self-limited febrile seizure, HP:0002373, resolving spontaneously. The usual outcome.

   7b. Seizures persisting past age 6 without fever (GEFS+), with absence seizures and spike-wave EEG on the GABRG2 branch and focal or hemiclonic seizures on the SCN1A branch.

   7c. Prolonged febrile status epilepticus **causes** acute hippocampal T2 hyperintensity, which **can lead to** hippocampal sclerosis and mesial temporal lobe epilepsy. *Demonstrated prospectively in FEBSTAT.* HP:0002133, HP:0410170.

   7d. HCN channel remodelling and endocannabinoid signalling changes after a prolonged seizure are candidate downstream contributors to 7c, since prolonged experimental febrile seizures provoke epilepsy in about a third of animals with changes in HCN channel expression ([PMID: 19232478](https://pubmed.ncbi.nlm.nih.gov/19232478/)). *Demonstrated in rodent; inferred in humans.*

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded];
  "Germline variant\nSCN1A or GABRG2" -> "Nav1.1 current\nreduced";
  "Germline variant\nSCN1A or GABRG2" -> "gamma-2 retained\nin ER";
  "Nav1.1 current\nreduced" -> "PV+ interneurons\nhypoexcitable";
  "gamma-2 retained\nin ER" -> "Surface GABA-A down\nmIPSC amplitude down";
  "PV+ interneurons\nhypoexcitable" -> "Net loss of\nGABAergic inhibition";
  "Surface GABA-A down\nmIPSC amplitude down" -> "Net loss of\nGABAergic inhibition";
  "Infection or\nmeasles vaccine d7-10" -> "Fever";
  "Fever" -> "IL-1beta\nsignalling";
  "Fever" -> "Respiratory\nalkalosis" [style=dashed];
  "Fever" -> "Seizure threshold crossed\nage 3 mo to 6 y";
  "IL-1beta\nsignalling" -> "Seizure threshold crossed\nage 3 mo to 6 y" [style=dashed];
  "Respiratory\nalkalosis" -> "Seizure threshold crossed\nage 3 mo to 6 y" [style=dashed];
  "Net loss of\nGABAergic inhibition" -> "Seizure threshold crossed\nage 3 mo to 6 y";
  "Seizure threshold crossed\nage 3 mo to 6 y" -> "Febrile seizure\nHP:0002373";
  "Seizure threshold crossed\nage 3 mo to 6 y" -> "GEFS+\nafebrile past age 6";
  "Seizure threshold crossed\nage 3 mo to 6 y" -> "Febrile status\nepilepticus";
  "Febrile status\nepilepticus" -> "Hippocampal T2\nhyperintensity";
  "Hippocampal T2\nhyperintensity" -> "Hippocampal\nsclerosis";
  "Hippocampal\nsclerosis" -> "Mesial temporal\nlobe epilepsy";
  "Febrile status\nepilepticus" -> "HCN channel\nremodelling" [style=dashed];
  "HCN channel\nremodelling" -> "Mesial temporal\nlobe epilepsy" [style=dashed];
}
```

{{figure:plot_6.png|caption=Ordered causal chain from germline variant to febrile seizure, showing the SCN1A and GABRG2 branches converging on loss of GABAergic inhibition, with the downstream febrile status epilepticus route to mesial temporal lobe epilepsy.}}

### Why the two branches diverge in variant class

The table below states the contrast that runs through every finding.

| Feature | SCN1A branch | GABRG2 branch |
|---|---|---|
| Molecular mechanism | loss of function of the channel that drives inhibition | dominant-negative misassembly of the receptor that receives it |
| Dominant P/LP variant class | missense, 54.7% | truncating or splice, 66.7% |
| gnomAD LOEUF | 0.098 (0.23rd percentile) | 0.428 (11.9th percentile) |
| Why that class dominates | truncation is lethal to the phenotype's mildness and presents as Dravet | truncated subunit is stably translated and poisons assembly |
| Cell type of first failure | PV+ fast-spiking interneuron (CL:4023036) | postsynaptic GABAergic synapse (GO:0098982) |
| Distinguishing HPO terms | HP:0007359 focal onset, HP:0006813 focal hemiclonic, HP:0002123 myoclonic | HP:0002121 absence, HP:0010849 spike-wave >3.5 Hz, HP:0002392 polyspike-wave |
| Mouse evidence | Scn1a R1648H knock-in, strain-dependent severity | Gabrg2 Q390X knock-in, the only "febrile seizures" genotype |
| Therapeutic lead | ETX101 AAV9 gene therapy (NCT05419492) | 4-phenylbutyrate chaperone rescue (preclinical only) |
| Treatment contraindication | sodium channel blockers worsen seizures | none specific |

---

## The 15 knowledge base sections

### 1. Disease information

A seizure occurring with fever in a child older than one month, without CNS infection or another defined cause, arising in a pedigree with multiple affected relatives. Most episodes are generalized tonic-clonic, brief and self-limited. The familial form differs from sporadic febrile seizures by its Mendelian segregation rather than by the appearance of the seizure.

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0000032 ("febrile seizures, familial") |
| OMIM phenotypic series | OMIMPS:121210 |
| Disease Ontology | DOID:0111297 |
| MeSH | D003294 (Seizures, Febrile), with per-subtype C-numbers such as MESH:C565811 (FEB8) and MESH:C565810 (GEFS+2) |
| ICD-10 | R56.0 |
| ICD-11 | 8A66 |
| SNOMED CT | 41497008; FEB1 SCTID 230432008 |
| Orphanet | no dedicated code for the familial grouping; GEFS+ is ORPHA:36387 |

Full descendant series under MONDO:0000032:

| Subtype | Mondo | OMIM | Locus | Gene |
|---|---|---|---|---|
| FEB1 | MONDO:0007367 | 121210 | 8q13-q21 | none identified |
| FEB2 | MONDO:0011231 | - | 19p | none identified |
| FEB3a | MONDO:0800329 | - | 2q24 | **SCN1A** |
| FEB3b | MONDO:0800354 | - | 2q24 | SCN9A (refuted) |
| FEB4 | MONDO:0011443 | 604352 | 5q14.3-q23.1 | none identified |
| FEB5 | MONDO:0012226 | 609255 | 6q22-q24 | none identified |
| FEB6 | MONDO:0012224 | 609253 | 18p11 | none identified |
| FEB7 | MONDO:0012681 | 611515 | 21q22 | none identified |
| **FEB8** | **MONDO:0011891** | **611277 (607681 in the HPO API)** | **5q34** | **GABRG2** |
| FEB9 | MONDO:0012707 | 611634 | 3p24.2-p23 | none identified |
| FEB10 | MONDO:0012972 | 612637 | 3q26 | none identified |
| FEB11 | MONDO:0024566 | 614418 | - | CPA6 (refuted) |
| **GEFS+2** | **MONDO:0011461** | **604403** | **2q24.3** | **SCN1A** |
| GEFS+7 | MONDO:0013470 | 613863 | 2q24 | SCN9A (refuted) |

Synonyms: seizures, familial febrile; febrile convulsions, familial; FEB; familial febrile convulsions. Where the phenotype extends past age 6, generalized (or genetic) epilepsy with febrile seizures plus, GEFS+.

Data provenance: aggregated disease-level resources, not individual patient or EHR records. The MONDO class is pattern-conformant to an OMIM phenotypic series. The content here comes from ClinVar (1053 records), gnomAD v4.1 (211,523 transcript rows), the ClinGen gene-validity download, the HPO annotation API, the Alliance model endpoint, the NCBI Genetic Testing Registry, ClinicalTrials.gov v2 and primary literature.

### 2. Etiology

**Primary cause.** A heterozygous germline variant in a gene controlling neuronal excitability, acting together with a febrile episode. Neither input alone produces the phenotype: carriers are asymptomatic between fevers, and most febrile children do not seize.

**Genetic risk factors.** SCN1A missense alleles with partial loss of Nav1.1 function; GABRG2 truncating and splice alleles with dominant-negative ER retention (Finding 1). Family history is the strongest clinical risk factor, aHR 1.83 (95% CI 1.34-2.49) for recurrence ([PMID: 41840878](https://pubmed.ncbi.nlm.nih.gov/41840878/)), consistent with 60-69% penetrance in large pedigrees. Demonstrated modifier genes in mouse: *Kcnq2* and *Scn2a*. Six susceptibility loci (8q13-q21, 19p, 2q23-q24, 5q14-q15, 6q22-q24, 18p11) were mapped before the gene era and most remain without an identified gene ([PMID: 16887333](https://pubmed.ncbi.nlm.nih.gov/16887333/)). FEB4 was independently confirmed by linkage with a maximal multipoint LOD of 3.12 at 5q14.3-q23.1 but MASS1/ADGRV1 sequencing was negative ([PMID: 16273391](https://pubmed.ncbi.nlm.nih.gov/16273391/)).

**Environmental risk factors.** Fever from any cause. HHV-6 and influenza are the commonest associated agents. First dose of a measles-containing vaccine, days 7-10, IRR 3.2. Age 12-36 months, incidence peaking at 8.42 per 1000 person-years at 18-23 months. A male excess is reported in the Ningbo cohort.

**Protective factors.** No validated genetic protective allele. Giving MMR and varicella separately at the first dose avoids the MMRV first-dose excess; by the second dose no excess remains for any formulation. Antipyretics are <i class="fa-solid fa-circle-xmark"></i> not protective across fever episodes.

**Gene-environment interaction.** This is the defining feature and it is demonstrated in the mouse. The *Gabrg2*(Q390X) heterozygote is the only genotype among 77 MGI genotypes annotated with "febrile seizures", meaning the genetic lesion converts a normal thermal challenge into a seizure. On the SCN1A side, the identical R1648H allele produces overt seizures on one strain background and only a lowered chemoconvulsant threshold on another, which is the mechanistic account of incomplete penetrance. No immunogenetic predictor of the environmental side exists (Finding 7).

### 3. Phenotypes

Covered quantitatively in Finding 4. Summarizing by category:

**Clinical signs.** HP:0002373 febrile seizure (obligate, 9/9 subtypes), HP:0002069 bilateral tonic-clonic seizure (8/9), HP:0010818 generalized tonic seizure (5/9), HP:0010819 atonic seizure (6/9), HP:0002121 generalized non-motor absence seizure (GABRG2 branch), HP:0007359 focal-onset seizure and HP:0006813 focal hemiclonic seizure (SCN1A branch), HP:0002123 generalized myoclonic seizure (SCN1A branch), HP:0002133 status epilepticus (severe end), HP:0002384 focal impaired awareness seizure.

**Laboratory abnormalities.** The abnormality class for this disease is electrophysiological, not biochemical: HP:0010849 EEG with spike-wave complexes >3.5 Hz and HP:0002392 EEG with polyspike wave complexes, both on the GABRG2 branch. Routine blood and CSF chemistry is normal.

**Physical manifestations.** HP:0410170 hippocampal atrophy (1/4 in FEB11; the FEBSTAT pathway in humans generally).

**Behavioural and developmental.** HP:0001263 global developmental delay and HP:0002376 developmental regression appear at the SCN1A Dravet end only, not in simple familial febrile seizures.

**Characteristics.** Onset 3 months to 6 years, written into the HP:0002373 label. Severity is variable and bimodal across the two genes. Course is episodic and tied to fever, with spontaneous remission by school age in the large majority. Progression to afebrile epilepsy occurs in 5.5% by 2 years.

**Quality of life.** Small at population level, large at the moment of the event. The Danish national school-test difference is -0.4 percentile points (95% CI -0.7 to -0.2), reaching -5.8 points (95% CI -9.1 to -2.4) for children with 7 or more febrile seizure hospital contacts and -7.2 points (95% CI -8.7 to -5.7) for those who develop epilepsy ([PMID: 42734920](https://pubmed.ncbi.nlm.nih.gov/42734920/)). The dominant burden is parental anxiety, which is why 4 of the 21 registered interventional studies test parent education rather than drugs. No EQ-5D or SF-36 dataset specific to familial febrile seizures was found.

### 4. Genetic and molecular information

| Gene | HGNC | NCBI Gene | Locus | Protein | Gene OMIM |
|---|---|---|---|---|---|
| SCN1A | HGNC:10585 | 6323 | 2q24.3 | Nav1.1 alpha subunit, UniProt P35498 | 182389 |
| GABRG2 | HGNC:4098 | 2566 | 5q34 | GABA-A receptor gamma-2, UniProt P18507 | 137164 |

Variant classification, type and population frequency are in Findings 1 and 2. Named recurrent alleles: SCN1A p.Met145Thr (M145T, pure familial simple febrile seizures), p.Arg1648His (R1648H, the canonical GEFS+ allele, modelled in mouse), p.Arg1596His/Cys; GABRG2 p.Gln390Ter (Q390X), p.Arg136Ter (R136*), p.Gln40Ter (Q40X), p.Lys328Met (K328M), p.Arg82Gln (R82Q), p.Pro83Ser (P83S), c.IVS6+2T>G.

**Somatic versus germline.** Germline. Somatic mosaicism is documented for severe SCN1A disease and matters for recurrence counselling, but familial febrile seizures by definition segregates in the germline.

**Functional consequences.** SCN1A: loss of function, with haploinsufficiency dominant at the severe end. GABRG2: dominant negative, with the truncated subunit retained in the ER trapping wild-type alpha1 and beta2. The three missense alleles at the gamma+/beta- interface (N79S, R82Q, P83S) impair assembly to different extents, with R82Q and P83S reducing surface expression through ER retention and degradation while N79S assembles near-normally ([PMID: 24798517](https://pubmed.ncbi.nlm.nih.gov/24798517/)).

**Modifier genes.** *Kcnq2* and *Scn2a*, demonstrated in mouse (Finding 5). Unlinked strain-background modifiers are demonstrated by the two R1648H lines.

**Epigenetics.** No disease-specific DNA methylation or histone-modification signature is reported for MONDO:0000032. Recorded as not available.

**Chromosomal abnormalities.** Whole-gene and multi-exon deletions of SCN1A are in ClinVar and are detectable by deletion/duplication analysis, which is why GTR tests pair sequencing with CNV calling. A 1.2 Mb de novo 16p11.2 deletion removing STX1B has been reported in myoclonic astatic epilepsy ([PMID: 26818399](https://pubmed.ncbi.nlm.nih.gov/26818399/)), which is a different gene at a different locus. No recurrent translocation or aneuploidy is associated with this disease.

### 5. Environmental information

Infectious agents, vaccination and the null HLA result are covered in Finding 7. Toxins, radiation, pollution, occupational exposure, smoking, alcohol and diet: no established association, recorded as not applicable for a disease of infancy.

### 6. Mechanism and pathophysiology

The ordered causal chain and diagram are in the Mechanistic model section above. Filling the remaining checklist items:

**Molecular pathways.** Ion-flux and synaptic rather than a canonical signalling cascade: KEGG hsa04727 GABAergic synapse, KEGG hsa04728 neuroactive ligand-receptor interaction, Reactome phase 1 inactivation of fast Na+ channels. The IL-1beta input runs through IL-1R1 and NF-kB. GABRG2 knockout in HT-22 hippocampal neurons alters MAPK and PI3K-Akt signalling and produces a temperature-dependent decrease in GABRA1 and CACNA1A expression ([PMID: 32418750](https://pubmed.ncbi.nlm.nih.gov/32418750/)).

**Cellular processes.** GO:0007268 chemical synaptic transmission, GO:0051932 synaptic transmission GABAergic, GO:0001508 action potential, GO:0034976 response to endoplasmic reticulum stress (GABRG2 branch), GO:0006954 inflammatory response (fever branch).

**Protein dysfunction.** SCN1A: loss of function with no aggregation. GABRG2: misfolding, ER retention, aggregation and dominant-negative sequestration of partner subunits. The difference is therapeutically meaningful, since the GABRG2 defect is a trafficking defect rescuable in mouse by 4-phenylbutyrate ([PMID: 37746768](https://pubmed.ncbi.nlm.nih.gov/37746768/)) while the SCN1A defect requires restoring gene dosage (ETX101).

**Metabolic changes.** None specific. Not applicable.

**Immune involvement.** Limited to the fever-side input. IL-1beta is the mediator with the best rodent evidence. There is no autoimmunity and no immunodeficiency. Elevated IL-6 and IL-8 and lower IL-1RA/IL-6 ratios after febrile status epilepticus are associated with acute hippocampal T2 hyperintensity, with the IL-1RA/IL-6 ratio strongly predictive (OR 21.5, 95% CI 1.17-393) ([PMID: 28448686](https://pubmed.ncbi.nlm.nih.gov/28448686/)).

**Tissue damage.** Absent in simple febrile seizures. Present only after febrile status epilepticus, as hippocampal injury.

**Biochemical abnormality.** Ion channel and receptor defects. No enzyme deficiency and no abnormal metabolite, which is why routine laboratory testing is normal.

**Molecular profiling.** No transcriptomic, proteomic, metabolomic or lipidomic signature specific to familial febrile seizures has been published in humans. Hippocampal profiling in a Gabrg2 knock-in line showed neuroinflammation and microglial activation ([PMID: 41053028](https://pubmed.ncbi.nlm.nih.gov/41053028/)), which is model-organism evidence. Single-cell, spatial and CRISPR-screen data specific to this disease: not available.

### 7. Anatomical structures affected

Nervous system only, UBERON:0000955 brain. Secondary involvement is limited to the consequences of a convulsion and, at the severe SCN1A end, cardiac arrhythmia contributing to SUDEP.

| UBERON | Structure | Role |
|---|---|---|
| UBERON:0001950 | neocortex | seizure generation and spread |
| UBERON:0000956 | cerebral cortex | as above |
| UBERON:0001954 | hippocampus (Ammon's horn) | seizure generation; injury site after status |
| UBERON:0003881 | CA1 field | injury after febrile status epilepticus |
| UBERON:0001885 | dentate gyrus | granule cell HCN remodelling |
| UBERON:0001871 | temporal lobe | mesial temporal lobe epilepsy outcome |
| UBERON:0001897 | thalamus | thalamocortical oscillation, GABRG2 branch |
| UBERON:0001903 | thalamic reticular nucleus | spike-wave generation |
| UBERON:0001876 | amygdala | limbic spread |
| UBERON:0001898 | hypothalamus | thermoregulatory input |
| UBERON:0001928 | preoptic area | sleep-state modulation of epileptic activity ([PMID: 40693751](https://pubmed.ncbi.nlm.nih.gov/40693751/)) |

Tissue: nervous tissue only, with no epithelial, connective or muscle involvement.

| CL | Cell type | Role |
|---|---|---|
| CL:4023036 | pvalb chandelier GABAergic interneuron | primary target of Nav1.1 loss |
| CL:0000118 | basket cell | primary target of Nav1.1 loss |
| CL:0011005 | GABAergic interneuron | general class |
| CL:0000598 | pyramidal neuron | disinhibited, generates the seizure |
| CL:0000129 | microglial cell | activated in the Gabrg2 model, model-organism evidence only |

Subcellular: GO:0043194 axon initial segment (SCN1A branch), GO:0033268 node of Ranvier, GO:0005783 endoplasmic reticulum (GABRG2 branch), GO:0045211 postsynaptic membrane, GO:0098982 GABA-ergic synapse, GO:0001518 voltage-gated sodium channel complex, GO:1902711 GABA-A receptor complex.

Lateralization: bilateral and generally symmetric, consistent with generalized seizures. Asymmetric features (HP:0006813 focal hemiclonic seizures, unilateral hippocampal T2 hyperintensity after febrile status) occur on the SCN1A branch and after prolonged seizures. FEBSTAT found abnormally low right-to-left hippocampal volume ratios even in children with normal acute MRI ([PMID: 24318290](https://pubmed.ncbi.nlm.nih.gov/24318290/)).

### 8. Temporal development

**Onset.** Pediatric, 3 months to 6 years, written into HP:0002373. Peak incidence 8.42 per 1000 person-years at 18-23 months. Onset of the individual event is acute, over seconds to minutes, during the temperature rise.

**Course.** Episodic, tied to fever, with recovery between events. There is no staging system because there is no continuous progression. Three trajectories:

1. **Remission** (most carriers). Seizures stop spontaneously by age 5 to 6 as GABAergic and HCN signalling mature. Self-limited.
2. **Persistence as GEFS+.** Afebrile seizures continue past age 6. Chronic but usually mild.
3. **Epileptogenesis after febrile status epilepticus.** Prolonged seizure, acute hippocampal T2 hyperintensity, hippocampal sclerosis over months to years, mesial temporal lobe epilepsy. Ten-year epilepsy incidence 30% overall, 71% with hippocampal sclerosis, 23% without.

**Recurrence.** 27.6% in the Vietnamese cohort, 21.6% in Ningbo, 30% in the Cochrane figure.

**Critical period.** The window of vulnerability (3 months to 6 years) is also the only window for intervention aimed at preventing recurrence. Once the child passes age 6 without afebrile seizures, the febrile seizure risk is gone.

### 9. Inheritance and population

Epidemiology, penetrance and prognosis figures are tabulated in Finding 8.

**Inheritance.** Autosomal dominant, HP:0000006, annotated in 8 of 9 HPO-annotated subtypes. The single exception is FEB11 (HP:0000007, autosomal recessive), the ClinGen-refuted CPA6 locus.

**Penetrance.** Incomplete, formally annotated as HP:0003829 for FEB8. 60% ([PMID: 9894880](https://pubmed.ncbi.nlm.nih.gov/9894880/)) and 69% ([PMID: 14738422](https://pubmed.ncbi.nlm.nih.gov/14738422/)) in large pedigrees. The mouse strain-background data give the mechanism.

**Expressivity.** Variable, HP:0003828, annotated for GEFS+2 and GEFS+7. Within one SCN1A pedigree the phenotype can range from asymptomatic carrier through simple febrile seizures and GEFS+ to Dravet syndrome, demonstrated for the recurrent p.Arg1596 residue across three families ([PMID: 26188943](https://pubmed.ncbi.nlm.nih.gov/26188943/)).

**Anticipation.** Not reported. This is not a repeat-expansion disease. Not applicable.

**Germline mosaicism.** Documented for SCN1A in severe disease, with recurrence implications for apparently de novo probands. Not characterized for GABRG2.

**Founder effects.** None established. Recurrent alleles such as GABRG2 Q390X and SCN1A R1648H arise independently rather than from a shared haplotype.

**Consanguinity.** Not a factor for a dominant disease. Relevant only to the refuted recessive FEB11 entry.

**Carrier frequency.** Not estimable. Both genes are highly constrained and pathogenic alleles are effectively absent from gnomAD, so there is no meaningful population carrier rate and no basis for population carrier screening.

**Demographics.** Higher reported prevalence in Japan (6-9%) than in Western Europe and North America (2-5%); whether this is genetic or ascertainment is unresolved. A male excess is reported in Ningbo. Age distribution is the defining demographic feature, with essentially all cases between 3 months and 6 years.

### 10. Diagnostics

**Clinical criteria.** Clinical diagnosis: a seizure with fever in a child aged 6 months to 5 years (some definitions 3 months to 6 years), without CNS infection, metabolic derangement or prior afebrile seizure. Simple (generalized, under 15 minutes, one in 24 hours) against complex (focal, prolonged or repeated) determines investigation intensity. A family history in first-degree relatives moves the diagnosis toward the familial Mendelian entity.

**Laboratory tests.** Normal in this disease, performed to exclude alternatives: serum glucose, electrolytes including sodium and calcium, full blood count. No diagnostic biomarker, no enzyme assay, no metabolite. NCIT:C15327 Lumbar Puncture is reserved for suspected meningitis, especially under 12 months or after antibiotic pre-treatment.

**Electrophysiology.** NCIT:C38054 Electroencephalography. Not indicated after a simple febrile seizure. On the GABRG2 branch EEG carries diagnostic weight (HP:0010849, HP:0002392). After febrile status epilepticus, focal slowing or attenuation over the temporal areas appears in 45.2% of EEGs recorded within 72 hours and associates with hippocampal T2 signal abnormality (OR 3.50 for focal slowing, OR 3.3 for attenuation) ([PMID: 23136262](https://pubmed.ncbi.nlm.nih.gov/23136262/)).

**Imaging.** NCIT:C16809 Magnetic Resonance Imaging. Not indicated after a simple febrile seizure. Indicated after febrile status epilepticus, where acute hippocampal T2 hyperintensity predicts later hippocampal sclerosis. FEBSTAT also found developmental hippocampal abnormalities more common after febrile status (10.5%) than in controls (2.1%, p = 0.0097), hippocampal malrotation being commonest ([PMID: 22843278](https://pubmed.ncbi.nlm.nih.gov/22843278/)).

**Biopsy and pathology.** Not applicable. Hippocampal sclerosis is seen only in resection specimens from the few who proceed to epilepsy surgery.

**Genetic testing** (NCIT:C15709). Detailed in Finding 6.

- **Multigene panel is the standard approach.** Panels should include at minimum SCN1A, GABRG2, SCN1B, STX1B and GABRA1, the five ClinGen Definitive genes.
- **Single-gene testing** is available but uncommon, and markedly less so for GABRG2.
- **WES** underlies 25 SCN1A and 9 GABRG2 registered tests. **WGS** adds little over a well-designed panel for this indication.
- **Deletion/duplication analysis** should accompany sequencing. **CMA** is appropriate only when the presentation includes developmental delay or dysmorphism. **Karyotyping, FISH, mtDNA testing and repeat-expansion testing** are not indicated.
- **Omics-based diagnostics** (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy): no established role. Not applicable.

**Differential diagnosis.**

| Alternative | Distinguishing feature |
|---|---|
| Bacterial or viral meningitis, encephalitis | meningism, altered consciousness between seizures, abnormal CSF |
| Dravet syndrome (SCN1A) | onset under 12 months, prolonged hemiclonic febrile seizures, developmental regression, usually de novo |
| FIRES and NORSE | refractory status in a previously well child, no return to baseline |
| Rigors and febrile delirium | no loss of consciousness, no postictal state |
| Breath-holding spells, syncope | provoked by pain or emotion, rapid recovery |
| Hyponatraemia, hypoglycaemia, hypocalcaemia | abnormal serum chemistry |
| Genetic epilepsy with other channel genes (SCN1B, STX1B, GABRA1) | resolved by panel testing |

**Screening of asymptomatic individuals.** No newborn screening, no population carrier screening, no prenatal testing in routine use. Cascade testing within a pedigree with a known pathogenic variant is reasonable for counselling but changes no management, because the only actionable consequence is awareness and rescue-medication planning.

### 11. Outcome and prognosis

**Survival.** Normal life expectancy for familial febrile seizures and for GEFS+. Simple febrile seizures do not cause death. SUDEP risk applies to the severe SCN1A (Dravet) and GABRG2 Q390X ends, where altered GABA-A receptor expression in brainstem respiratory nuclei including the solitary tract, pre-Botzinger complex and Kolliker-Fuse nuclei is the proposed mechanism ([PMID: 27131289](https://pubmed.ncbi.nlm.nih.gov/27131289/)).

**Morbidity and function.** Minimal at population level (-0.4 percentile points on Danish school tests). Simple febrile seizures do not cause cognitive impairment.

**Complications.** Recurrence 27.6-30%. Afebrile epilepsy 5.5% by 2 years against roughly 1% population risk. After febrile status epilepticus, ten-year epilepsy incidence 30% overall, 71% with hippocampal sclerosis, 23% without.

**Prognostic factors.** Seizure duration is the strongest. Other factors raising recurrence risk: younger age at first seizure (aHR 2.02 under 21 months), family history, multiple seizures within one febrile illness, lower peak temperature at the seizure. Genotype is prognostic in the broad sense but no genotype-stratified prognostic model has been validated.

**Prognostic biomarkers.** Acute hippocampal T2 hyperintensity on MRI after febrile status epilepticus is the one imaging biomarker with demonstrated predictive value. The IL-1RA/IL-6 ratio is a candidate serological biomarker (OR 21.5 for hippocampal T2 hyperintensity) that needs replication. No molecular prognostic biomarker is established.

### 12. Treatment

**Acute seizure termination.** Benzodiazepines: NCIT:C62049 Midazolam (buccal or intranasal), NCIT:C28982 Diazepam (rectal, CHEBI:49575), NCIT:C619 Lorazepam (intravenous). Most febrile seizures stop before treatment arrives; treatment is for seizures lasting beyond 5 minutes.

**Prophylaxis.** Continuous antiseizure medication is not justified for simple febrile seizures, because the adverse-effect burden exceeds the benefit of preventing a self-limited event. The Cochrane update found reduced recurrence with intermittent diazepam (RR 0.64, 95% CI 0.48-0.85 at 6 months; RR 0.69, 95% CI 0.56-0.84 at 12 months) and with continuous phenobarbitone (RR 0.59, 95% CI 0.42-0.83 at 6 months), with adverse effects in up to 30% of children ([PMID: 28225210](https://pubmed.ncbi.nlm.nih.gov/28225210/)). Intermittent benzodiazepine at fever onset is an option in children with frequent or prolonged recurrences.

**<i class="fa-solid fa-circle-xmark"></i> Antipyretics do not prevent recurrence.** NCIT:C198 Acetaminophen (CHEBI:46195), NCIT:C561 Ibuprofen (CHEBI:5855). Four studies found no efficacy across distant fever episodes, OR 0.92, 95% CI 0.57-1.48 ([PMID: 33125519](https://pubmed.ncbi.nlm.nih.gov/33125519/)). A single study reported within-episode benefit (9.1% against 23.5%, p < 0.01). An earlier placebo-controlled trial of 180 children found acetaminophen had no effect on recurrence rate and that combining antipyretic with anticonvulsant did not reduce recurrence ([PMID: 7776115](https://pubmed.ncbi.nlm.nih.gov/7776115/)). Antipyretics remain appropriate for comfort. This negative result is consistent with the mechanism: the fever-side input is IL-1beta signalling and the rate of temperature rise, not peak temperature.

**Maintenance antiseizure medication for GEFS+.** NCIT:C29536 Valproic Acid (CHEBI:9925), NCIT:C47581 Levetiracetam (CHEBI:6437), NCIT:C81615 Clobazam (CHEBI:31413), NCIT:C47764 Topiramate, NCIT:C739 Phenobarbital. For the SCN1A-severe end: NCIT:C152433 Stiripentol (CHEBI:228488), NCIT:C81418 Fenfluramine (CHEBI:5000), cannabidiol (CHEBI:69478). NCIT:C173168 Ketogenic Diet for refractory cases. NCIT:C264 Anticonvulsant Agent is the drug-class term.

**<i class="fa-solid fa-triangle-exclamation"></i> Genotype-directed contraindication.** Sodium channel blockers (carbamazepine CHEBI:3387, lamotrigine CHEBI:6367, phenytoin CHEBI:8107, oxcarbazepine) should be avoided in SCN1A loss-of-function disease. Blocking the residual Nav1.1 current in interneurons that are already hypoexcitable worsens seizures. This is the single most actionable genotype-treatment rule for this entry and belongs on the SCN1A branch as a contraindication.

**Pharmacogenomics.** HLA-B*15:02 and carbamazepine hypersensitivity (CPIC) applies if carbamazepine is considered, which it generally should not be here. No disease-specific pharmacogenomic guidance beyond the mechanistic contraindication.

**Advanced therapeutics.** NCIT:C15238 Gene Therapy. ETX101, an AAV9-delivered GABAergic-interneuron-targeted SCN1A upregulation therapy, is in NCT05419492 and NCT06112275, both in SCN1A-positive Dravet syndrome. Preclinically, a single bilateral intracerebroventricular injection in Scn1a+/- neonates increased SCN1A transcripts specifically in GABAergic interneurons, decreased spontaneous and hyperthermia-induced seizures and prolonged survival, with no adverse findings in nonhuman primates ([PMID: 35435735](https://pubmed.ncbi.nlm.nih.gov/35435735/)). Antisense oligonucleotide upregulation of productive SCN1A transcript restores PV interneuron excitability, sodium current density and GABAergic signalling ([PMID: 37812817](https://pubmed.ncbi.nlm.nih.gov/37812817/)). Temporal manipulation work shows Scn1a expression is required in adulthood, not only during development, so long-lasting restoration would be needed ([PMID: 37812819](https://pubmed.ncbi.nlm.nih.gov/37812819/)).

For **GABRG2 there is no registered interventional trial of any kind**. The preclinical lead is 4-phenylbutyrate, which reduces mutant gamma-2 aggregates, increases wild-type subunit trafficking and membrane expression, and mitigates seizures in Gabrg2+/Q390X mice ([PMID: 37746768](https://pubmed.ncbi.nlm.nih.gov/37746768/)). Overexpressing wild-type gamma-2 subunits from a BAC transgene rescued mIPSC amplitude, thalamocortical oscillation and PTZ seizure threshold in the same model ([PMID: 28586508](https://pubmed.ncbi.nlm.nih.gov/28586508/)). No cell therapy, RNA therapy or immunotherapy applies.

**Mechanism-directed experimental approaches.** NCT01370044 tested carbogen (5% CO2) in phase 2/3 (n = 96), targeting the respiratory alkalosis route. NCT07281027 compares anakinra with tocilizumab in NORSE (phase 3, n = 438), targeting IL-1.

**Surgery.** Not applicable to febrile seizures. Temporal lobectomy applies only to the small group who develop drug-resistant mesial temporal lobe epilepsy after febrile status epilepticus.

**Supportive care and parent education.** Four of the 21 registered interventional studies address this (NCT07027501, NCT06676020, NCT05947006, NCT05649891). Given that the dominant morbidity is parental distress, this is a proportionate allocation.

**Adverse events.** Benzodiazepines cause sedation and respiratory depression, the reason intermittent rather than continuous dosing is preferred. Lower comprehension scores in phenobarbitone-treated children were found in two Cochrane-included studies, with adverse effects in up to 30% of phenobarbitone-treated and up to 36% of benzodiazepine-treated children. Valproate carries hepatotoxicity and teratogenicity.

**Treatment algorithm.** Terminate a seizure lasting over 5 minutes with a benzodiazepine. Exclude meningitis if clinically indicated. Do not start prophylaxis after a simple febrile seizure. Offer rescue medication and a written plan for recurrent or prolonged seizures. Refer for panel genetic testing when there is a positive family history, onset under 6 months, focal or prolonged features, or developmental concern. If SCN1A is positive, avoid sodium channel blockers.

### 13. Prevention

**Primary prevention.** None available. The genotype cannot be modified and fever cannot be prevented. Avoiding the first-dose MMRV formulation in favour of separately administered MMR and varicella removes the formulation-attributable excess at dose 1; by dose 2 no excess remains for any formulation.

**Immunization.** Vaccination is not contraindicated in a child with a febrile seizure history or a known SCN1A or GABRG2 variant. What the data provide is a dated, narrow, three-fold risk window at days 7-10 after a first measles-containing dose. This is actionable as rescue-medication planning rather than as a reason to defer vaccination. The Cochrane review of MMR/MMRV estimates the attributable febrile seizure risk at 1 per 1700 to 1 per 1150 administered doses, against 95% effectiveness against measles after one dose ([PMID: 32309885](https://pubmed.ncbi.nlm.nih.gov/32309885/)). Children with autism spectrum disorder are at no increased risk of fever or emergency visits after measles- or pertussis-containing vaccines compared with children without ([PMID: 35315325](https://pubmed.ncbi.nlm.nih.gov/35315325/)).

**Secondary prevention.** Prompt recognition and termination of prolonged seizures is the one intervention with a plausible disease-modifying rationale, because febrile status epilepticus drives the hippocampal injury pathway. Whether rapid termination prevents hippocampal sclerosis has not been shown in a trial. <i class="fa-solid fa-triangle-exclamation"></i> In one third of FEBSTAT cases, febrile status epilepticus was unrecognized in the emergency department ([PMID: 18525033](https://pubmed.ncbi.nlm.nih.gov/18525033/)), so recognition itself is a target.

**Tertiary prevention.** Rescue benzodiazepine at home, a written seizure action plan, and avoidance of sodium channel blockers in SCN1A carriers.

**Genetic screening.** No newborn screening, no population carrier screening. Preimplantation and prenatal testing are technically available where a familial pathogenic variant is known, but are rarely appropriate for a condition with this prognosis and this penetrance.

**Genetic counselling.** 50% transmission risk per pregnancy for an affected heterozygous parent, reduced to roughly 30-35% expression by 60-69% penetrance. Counselling should set out the range of expressivity within a single pedigree, from asymptomatic carrier to simple febrile seizures to GEFS+, and should state that most affected children remit by school age.

**Public health and behavioural interventions.** Parent education on seizure first aid is the measure with demonstrated uptake. Environmental interventions are not applicable.

### 14. Other species and natural disease

Ortholog table and the negative natural-disease result are in Finding 9.

**Comparative biology.** The proteins are conserved to fish; the disease is not. Febrile seizures require a developmental window in which a still-maturing inhibitory system meets a vigorous febrile response, and that coincidence is a property of human infancy rather than of the channel or the receptor. Every informative animal phenotype comes from a deliberately introduced human-equivalent allele.

**Zoonotic potential and cross-species transmission.** Not applicable. This is a germline genetic disease.

### 15. Model organisms

Detailed in Finding 5. Additional systems and limitations:

**Other model systems.** Zebrafish *scn1lab* mutants are used for antiseizure drug screening. A transgenic Tg(hGABRG2F343L) zebrafish line shows increased locomotor activity under hyperthermia and upregulated pro-inflammatory factors, with dexamethasone reducing excitability preferentially at higher temperature ([PMID: 36738682](https://pubmed.ncbi.nlm.nih.gov/36738682/)). HEK293T heterologous expression is the standard in vitro system for both genes, used for flow cytometry, surface biotinylation and patch clamp. Patient-derived iPSC neurons exist for SCN1A. Induced models of the fever trigger use hyperthermia chambers or warm-water immersion; chemoconvulsant challenge (pentylenetetrazol, flurothyl) is the standard threshold assay.

**Related GABRG2 knock-in lines.** K328M causes GEFS+ and premature sudden death ([PMID: 33582225](https://pubmed.ncbi.nlm.nih.gov/33582225/)). T316N produces sleep-related hypermotor epilepsy with sleep fragmentation, spontaneous seizures during sleep and abnormally enhanced thalamocortical synchronization during the light phase ([PMID: 38604438](https://pubmed.ncbi.nlm.nih.gov/38604438/)). A105T reproduces the reduced mIPSC amplitude ([PMID: 41053028](https://pubmed.ncbi.nlm.nih.gov/41053028/)). Sleep slow-wave oscillations trigger spike-wave discharges in Gabrg2+/Q390X mice preferentially during non-REM sleep, with higher incidence in females ([PMID: 36632186](https://pubmed.ncbi.nlm.nih.gov/36632186/)), and coordinated optogenetic manipulation of the preoptic area with cortical activation modulates epileptic activity ([PMID: 40693751](https://pubmed.ncbi.nlm.nih.gov/40693751/)).

**<i class="fa-solid fa-triangle-exclamation"></i> Limitations of the models.**

- Mouse "febrile seizure" is induced by external heating, which reproduces hyperthermia but not the full pyrogenic cytokine cascade of a childhood infection.
- Most *Scn1a* lines are severe, modelling Dravet syndrome rather than the mild phenotype that MONDO:0000032 denotes. Premature death is annotated in 19 of 47 genotypes, a feature absent from familial febrile seizures.
- The 3 month to 6 year human developmental window has no exact mouse equivalent.
- Strain-background dependence that illuminates human penetrance also means published mouse results are not directly comparable across laboratories.
- GABRG2 modelling rests on very few lines, with one GEFS+ genotype in the entire Alliance record.
- Interneuron dysfunction alone does not explain all cellular phenotypes: CA1 pyramidal cell development is altered by heterozygous *Scn1a* reduction, and synaptic temporal integration in CA1 pyramidal neurons is normal despite reduced mIPSCs and feedforward inhibition ([PMID: 39368670](https://pubmed.ncbi.nlm.nih.gov/39368670/), [PMID: 35523580](https://pubmed.ncbi.nlm.nih.gov/35523580/)).

**Resources.** MGI (informatics.jax.org), Alliance of Genome Resources, IMPC, ZFIN, IMSR, MMRRC, EMMA.

---

## Evidence base

| PMID | What it contributes | Evidence type |
|---|---|---|
| [16326807](https://pubmed.ncbi.nlm.nih.gov/16326807/) | SCN1A M145T cosegregates in all 12 affected members of an Italian simple febrile seizure family; 60% reduction in current density, +10 mV activation shift, "Thus, M145T is a loss-of-function mutant." Anchors step 2a | Human clinical and in vitro |
| [24480790](https://pubmed.ncbi.nlm.nih.gov/24480790/) | GABRG2 Q40X in dizygotic twins and their "apparently healthy father"; mutated gamma-2 cDNA "severely inhibited intracellular trafficking of GABAA receptor subunits α1 and β2, and retention of these proteins in the endoplasmic reticulum". Anchors step 2b and the incomplete-penetrance reading of GABRG2 constraint | In vitro and human clinical |
| [36979350](https://pubmed.ncbi.nlm.nih.gov/36979350/) | "among the GABAA receptor subunit (GABR) genes, most variants associated with FS are harbored in the γ2 subunit (GABRG2)". Confirms gene selection | Review |
| [39143639](https://pubmed.ncbi.nlm.nih.gov/39143639/) | Lists the GABRG2 mutation spectrum (missense, nonsense R136*/Q390*/W429*, frameshift, splice IVS6+2T>G), matching the ClinVar-derived composition | Review |
| [24798517](https://pubmed.ncbi.nlm.nih.gov/24798517/) | N79S, R82Q and P83S at the gamma+/beta- interface disrupt assembly to different extents; R82Q and P83S are ER-retained and degraded while N79S assembles near-normally | In vitro |
| [15622539](https://pubmed.ncbi.nlm.nih.gov/15622539/) | "IL-1beta receptor-deficient mice were resistant to experimental FS." Establishes IL-1beta as a necessary fever-side input, step 5ii | Model organism |
| [28505490](https://pubmed.ncbi.nlm.nih.gov/28505490/) | "brief heat alone increased brain excitability and induced multiple types of seizures in Gabrg2+/Q390X mice". Heat is sufficient, independent of inflammation | Model organism |
| [19232478](https://pubmed.ncbi.nlm.nih.gov/19232478/) | "prolonged experimental febrile seizures provoked epilepsy in a third of the animals", with HCN channel expression and endocannabinoid signalling implicated. Supports steps 7c and 7d | Model organism |
| [37746768](https://pubmed.ncbi.nlm.nih.gov/37746768/) | "PBA reduced the mutant γ2(Q390X) subunit protein aggregates, enhanced the wild-type GABAA receptor subunits' trafficking, and increased the membrane expression of the wild-type receptors." Trafficking rescue mitigates seizures | Model organism |
| [41053028](https://pubmed.ncbi.nlm.nih.gov/41053028/) | A105T knock-in: "a significant decrease in the amplitude of miniature inhibitory postsynaptic currents (mIPSCs), indicating impaired synaptic GABAergic inhibition." Independent reproduction of step 3b | Model organism |
| [16887333](https://pubmed.ncbi.nlm.nih.gov/16887333/) | Population frequency 2-5% Europe and North America, 6-9% Japan; the pre-gene-era FEB loci; "the causative genes have not been identified in most patients with FSs or GEFS+" | Review |
| [25362483](https://pubmed.ncbi.nlm.nih.gov/25362483/) | "Recurrent mutations in three main genes (SCN1A, SCN1B and GABRG2) have been identified that cause febrile seizures with or without epilepsy." Names the Definitive genes, excluding SCN9A and CPA6 | Review |
| [9894880](https://pubmed.ncbi.nlm.nih.gov/9894880/) | 60% penetrance across 9 GEFS+ families, 91/799 genealogy members with seizures | Human clinical |
| [14738422](https://pubmed.ncbi.nlm.nih.gov/14738422/) | 69% penetrance in 7 Italian families; SCN1A, SCN1B, SCN2A and GABRG2 all excluded, so known genes account for a minority of GEFS+ families | Human clinical |
| [16273391](https://pubmed.ncbi.nlm.nih.gov/16273391/) | "obtained a maximal multipoint LOD score of 3.12 with markers on chromosome 5q14.3-q23.1" with negative MASS1 sequencing; FEB4 has no agreed gene | Human clinical |
| [40770931](https://pubmed.ncbi.nlm.nih.gov/40770931/) | FEBSTAT 10-year outcome: 30% overall epilepsy, 71% with acute hippocampal T2 hyperintensity, 23% with normal acute MRI | Human clinical, prospective |
| [24318290](https://pubmed.ncbi.nlm.nih.gov/24318290/) | 22/226 with acute hippocampal T2 hyperintensity, 70% of those followed evolving to hippocampal sclerosis | Human clinical, prospective |
| [41840878](https://pubmed.ncbi.nlm.nih.gov/41840878/) | Recurrence predictors, aHR 2.02, 1.83 and 1.60; 2-year recurrence 13.8% to 63.1% by predictor count | Human clinical, prospective |
| [41409019](https://pubmed.ncbi.nlm.nih.gov/41409019/) | 5.5% epilepsy over 2 years; four predictors with C-index 0.87 | Human clinical, prospective |
| [42734920](https://pubmed.ncbi.nlm.nih.gov/42734920/) | Danish school-test difference -0.4 percentile points across 672,119 children | Human clinical, register |
| [40509838](https://pubmed.ncbi.nlm.nih.gov/40509838/) | Ningbo incidence density 4.34 per 1000 person-years, peak 8.42 at 18-23 months, recurrence 21.6% | Human clinical, register |
| [30478005](https://pubmed.ncbi.nlm.nih.gov/30478005/) | Vaccine Safety Datalink: IRR "3.2 (2.7-3.7) in full-term children" and 3.9 (2.5-6.0) in preterm, days 7-10 after a measles-containing vaccine | Human clinical, pharmacoepidemiology |
| [35232594](https://pubmed.ncbi.nlm.nih.gov/35232594/) | "the adjusted OR for FC in the 30 days after vaccination was 1.25 (95% CI 0.67-2.30) for MMRV compared to MMR + V and 1.04 (0.82-1.32) for MMR". Dose-2 null | Human clinical, claims cohort |
| [31591347](https://pubmed.ncbi.nlm.nih.gov/31591347/) | Puglia active surveillance: 992 adverse events in 2149 children, 46.2 per 100 doses, 109 serious | Human clinical, surveillance |
| [16939854](https://pubmed.ncbi.nlm.nih.gov/16939854/) | "viruses most commonly associated with febrile seizures in the last decade, especially human herpesvirus-6 and influenza" | Review |
| [12586973](https://pubmed.ncbi.nlm.nih.gov/12586973/) | "In the cerebrospinal fluid samples neither HHV-6 DNA nor HHV-7 DNA was detected by real time PCR or nested PCR." The trigger is systemic, not CNS invasion | Human clinical |
| [33351701](https://pubmed.ncbi.nlm.nih.gov/33351701/) | HLA associations with MMR-associated fever, none surviving Bonferroni. Negative result | Human clinical |
| [33125519](https://pubmed.ncbi.nlm.nih.gov/33125519/) | "Four studies found no evidence for the efficacy of antipyretics in preventing febrile seizure recurrence in distant fever episodes (odds ratio, 0.92; 95% confidence interval, 0.57-1.48, for two randomized controlled studies)." Challenges antipyretic prophylaxis | Meta-analysis |
| [34131913](https://pubmed.ncbi.nlm.nih.gov/34131913/) | "Febrile seizures occurring in a child older than one month during an episode of fever affect 2-4% of children in Great Britain and the United States and recur in 30%." | Systematic review |
| [40048808](https://pubmed.ncbi.nlm.nih.gov/40048808/), [42257687](https://pubmed.ncbi.nlm.nih.gov/42257687/), [37812817](https://pubmed.ncbi.nlm.nih.gov/37812817/) | Nav1.1 at the PV interneuron axon initial segment; reduced sodium current in interneurons with pyramidal cells spared; antisense rescue restores excitability. Anchor step 3a | Model organism |
| [35523580](https://pubmed.ncbi.nlm.nih.gov/35523580/), [39368670](https://pubmed.ncbi.nlm.nih.gov/39368670/) | <i class="fa-solid fa-scale-balanced"></i> Challenge the pure interneuronopathy model: CA1 synaptic temporal integration is normal despite reduced mIPSCs, and CA1 pyramidal cell development is itself altered | Model organism |
| [32418750](https://pubmed.ncbi.nlm.nih.gov/32418750/) | GABRG2-knockout HT-22 neurons show temperature-dependent loss of GABRA1 and CACNA1A with MAPK and PI3K-Akt changes | In vitro |
| [28448686](https://pubmed.ncbi.nlm.nih.gov/28448686/) | IL-1RA/IL-6 ratio after febrile status epilepticus predicts acute hippocampal T2 hyperintensity, OR 21.5 (95% CI 1.17-393) | Human clinical |
| [35435735](https://pubmed.ncbi.nlm.nih.gov/35435735/) | ETX101 preclinical: interneuron-selective SCN1A upregulation reduces spontaneous and hyperthermia-induced seizures | Model organism and nonhuman primate |
| [28586508](https://pubmed.ncbi.nlm.nih.gov/28586508/) | Wild-type gamma-2 BAC transgene rescues mIPSC amplitude and seizure threshold in Gabrg2+/Q390X mice | Model organism |

Evidence-type distribution across the 86 papers reviewed: human clinical and epidemiological studies supply the frequency, penetrance, prognosis and environmental-trigger numbers; mouse and zebrafish studies supply every mechanistic step between variant and seizure; HEK293T expression work supplies the trafficking and gating measurements. No human mechanistic study measures Nav1.1 or GABA-A receptor function in a carrier's own neurons, so steps 3a and 3b are inferred for humans by orthology.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The disease entity is heterogeneous by construction.** MONDO:0000032 groups 14 loci of unequal evidence. Seven FEB loci have no identified gene, and two have refuted genes, so "familial febrile seizures" as a single entity is less well-defined than its gene-specific children. Reporting at the grouping level mixes a Definitive SCN1A relationship with 1990s linkage intervals.

**ClinVar counts depend on trait-string matching.** Retrieving by `"febrile seizures"[dis]` conflates GEFS+ and Dravet records for SCN1A and absence-epilepsy records for GABRG2. The consequence classes were parsed from HGVS titles rather than from a curated annotation field, so small misassignments are possible. The direction and size of the gene contrast are large enough that this does not threaten the conclusion.

**GABRG2 variant interpretation rests on submitter-level assertions.** Zero of 568 GABRG2 records carry expert-panel review, and 14.2% of all records across both genes are conflicting.

**Penetrance estimates are ascertainment-biased.** Both the 60% and 69% figures come from large multiplex pedigrees selected because they segregate the phenotype. Population-based penetrance for a given SCN1A or GABRG2 allele is unknown, and in the 69% cohort SCN1A, SCN1B, SCN2A and GABRG2 were all excluded, so those families carry an unidentified gene.

**The constraint-versus-curation test is underpowered.** With n = 7 genes, p = 0.048 is the minimum achievable value. The perfect rank separation is more informative than the p-value, and the test should be read as a consistency check.

**No human molecular profiling exists.** There are no epigenetic, transcriptomic, proteomic or metabolomic data specific to this disease in human carriers. The neuroinflammation signal comes from one mouse line.

**No trial stratifies by genotype.** Every efficacy estimate quoted here comes from unselected febrile seizure populations, so none of them tests whether SCN1A carriers and GABRG2 carriers respond differently. Given that benzodiazepines act at the gamma-2 subunit itself, this gap matters.

**Two causal-chain steps remain inferred in humans.** The IL-1beta route (5ii) is demonstrated only in rodent, and the respiratory alkalosis route (5iii) has a registered trial (NCT01370044) with no published positive result.

**The interneuronopathy model is not complete.** Two mouse studies find normal CA1 pyramidal synaptic integration despite reduced inhibition, and altered pyramidal cell development independent of interneuron dysfunction, so the cell-type assignment in step 3a names a dominant contributor rather than the sole one.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Whether the Japanese 6-9% prevalence against the Western 2-5% is genetic or ascertainment. What the gene is at FEB1, FEB2, FEB4, FEB5, FEB6, FEB7, FEB9 and FEB10. Whether rapid termination of febrile status epilepticus prevents hippocampal sclerosis. Whether the IL-1RA/IL-6 ratio replicates as an acute injury biomarker.

---

## Proposed follow-up actions

<i class="fa-solid fa-database"></i> **Submit GABRG2 for ClinGen expert-panel variant curation.** The gene sits on 94 registered clinical tests with a median panel size of 124.5 genes and has zero expert-panel ClinVar classifications. That combination of wide sequencing with no curation generates variants of uncertain significance at a predictable rate. A variant curation expert panel for GABRG2, applying PP2 with the gnomAD missense Z of 3.93 as supporting evidence, is the highest-yield curation action for this entry.

<i class="fa-solid fa-flask"></i> **Run a genotype-stratified prophylaxis trial.** No existing trial distinguishes carriers from non-carriers. The three registered prophylaxis comparisons (NCT04364321, NCT05860153, NCT03631901) together enrol 234 children with no genetic stratification. A panel-genotyped arm within one of these would test whether intermittent benzodiazepine works equally on both branches, given that the GABRG2 lesion sits at the benzodiazepine binding requirement itself, since the gamma-2 subunit is required for benzodiazepine sensitivity.

<i class="fa-solid fa-pills"></i> **Test chaperone rescue across human GABRG2 trafficking variants.** 4-phenylbutyrate rescues gamma-2 trafficking and mitigates seizures in Gabrg2+/Q390X mice ([PMID: 37746768](https://pubmed.ncbi.nlm.nih.gov/37746768/)) and increases GABA-A receptor expression in Gabra1+/A322D mice ([PMID: 42587736](https://pubmed.ncbi.nlm.nih.gov/42587736/)). The concrete next step is a HEK293T surface-biotinylation panel across the ten commonest GABRG2 P/LP alleles from ClinVar, testing which are PBA-responsive, to define the fraction of the GABRG2 branch that a chaperone could address. This is the only mechanism-matched therapeutic lead on that branch.

<i class="fa-solid fa-dna"></i> **Resolve the orphan FEB loci with modern sequencing.** FEB1, FEB2, FEB4, FEB5, FEB6, FEB7, FEB9 and FEB10 are linkage intervals without genes. Reanalysis of the original pedigrees by whole-genome sequencing, including non-coding and structural variation inside the mapped intervals, is tractable and would either resolve or retire eight MONDO child terms. The FEB4 family is a specific target, since linkage is confirmed at LOD 3.12 and MASS1 is excluded.

<i class="fa-solid fa-microscope"></i> **Replicate the IL-1RA/IL-6 ratio as an acute hippocampal injury biomarker.** The reported OR of 21.5 (95% CI 1.17-393) for hippocampal T2 hyperintensity after febrile status epilepticus comes from a small case-control comparison, and the confidence interval spans two orders of magnitude. A prospective replication in a second febrile status cohort with paired MRI would determine whether a serum test can identify the children who need imaging.

<i class="fa-solid fa-brain"></i> **Record the sodium channel blocker contraindication as a structured annotation.** The rule "avoid carbamazepine, lamotrigine, phenytoin and oxcarbazepine in SCN1A loss-of-function disease" is the single actionable genotype-treatment consequence of this entry. It should be attached to the SCN1A branch as a contraindication rather than left implicit in a therapy list.

<i class="fa-solid fa-book-open"></i> **Mark GEFS+7/FEB3B (SCN9A) and FEB11 (CPA6) as refuted in the knowledge base.** Both carry ClinGen Refuted classifications and neither gene shows depletion of damaging variation in gnomAD v4.1. Populating them as causal would propagate two retracted gene-disease assertions, and the SCN1A/SCN9A adjacency at 2q24 makes the error easy to repeat.


## Artifacts

- [OpenScientist final report](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist alliance gabrg2 models](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_alliance_gabrg2_models.csv)
- [OpenScientist alliance scn1a models](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_alliance_scn1a_models.csv)
- [OpenScientist clingen gv](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_clingen_gv.csv)
- [OpenScientist clinvar fs variants](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_clinvar_fs_variants.csv)
- [OpenScientist ct febrile seizure](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_ct_febrile_seizure.csv)
- [OpenScientist gene condition](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gene_condition.tsv)
- [OpenScientist gtr gabrg2](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gtr_gabrg2.csv)
- [OpenScientist gtr scn1a](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_gtr_scn1a.csv)
- [OpenScientist hpo annotations](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_hpo_annotations.csv)
- [OpenScientist ontology terms](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_ontology_terms.csv)
- [OpenScientist orthologs](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_orthologs.csv)
- [OpenScientist plot 1](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Familial_Febrile_Seizures-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 55 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 55 |
| On topic | 27 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 140 |
| Resolved | 113 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 27 |
| Terms whose name was checked | 52 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 11 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0111297` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **familial febrile seizures**
- `NCBITaxon:32603` (1 mention) - the report calls it "HHV-6A"; NCBITaxon calls it **Human betaherpesvirus 6A**
- `NCBITaxon:32604` (1 mention) - the report calls it "HHV-6B"; NCBITaxon calls it **Human betaherpesvirus 6B**
- `MONDO:0011891` (1 mention) - the report calls it "FEB8"; MONDO calls it **febrile seizures, familial, 8**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002373` (7 mentions) - the report calls it "Febrile seizure (3 months to 6 years)"; HP calls it **Febrile seizure (within the age range of 3 months to 6 years)**
- `MONDO:0011461` (2 mentions) - the report calls it "GEFS+2"; MONDO calls it **generalized epilepsy with febrile seizures plus, type 2**, and lists "GEFSP2" among its other names
- `CL:4023036` (3 mentions) - the report calls it "PV+ fast-spiking interneuron", "pvalb chandelier GABAergic interneuron"; CL calls it **pvalb chandelier GABAergic interneuron**
- `GO:0098982` (3 mentions) - the report calls it "postsynaptic GABAergic synapse"; GO calls it **GABA-ergic synapse**
- `UBERON:0001954` (2 mentions) - the report calls it "hippocampus (Ammon's horn)"; UBERON calls it **Ammon's horn**
- `MONDO:0011443` (1 mention) - the report calls it "FEB4"; MONDO calls it **febrile seizures, familial, 4**, and lists "FEB4" among its other names
- `MONDO:0024566` (1 mention) - the report calls it "FEB11"; MONDO calls it **febrile seizures, familial, 11**, and lists "FEB11" among its other names
- `MONDO:0013470` (1 mention) - the report calls it "GEFS+7"; MONDO calls it **generalized epilepsy with febrile seizures plus, type 7**, and lists "GEFSP7" among its other names
- `UBERON:0003881` (1 mention) - the report calls it "CA1 field"; UBERON calls it **CA1 field of hippocampus**, and lists "field CA1" among its other names
- `UBERON:0001885` (1 mention) - the report calls it "dentate gyrus"; UBERON calls it **dentate gyrus of hippocampal formation**, and lists "dentate gyrus" among its other names
- `UBERON:0001897` (1 mention) - the report calls it "thalamus"; UBERON calls it **dorsal plus ventral thalamus**, and lists "thalamus" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:4023036` - called "PV+ fast-spiking interneuron", "pvalb chandelier GABAergic interneuron"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `NCBIGene`, `OMIMPS`, `OMIM`, `MGI`, `ORPHA`.