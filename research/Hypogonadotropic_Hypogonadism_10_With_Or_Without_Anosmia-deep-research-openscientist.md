---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T06:03:52.354053'
end_time: '2026-12-07T06:47:06.373279'
duration_seconds: 2594.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 10 With or Without Anosmia
  mondo_id: MONDO:0013912
  category: Mendelian
  causal_genes: TAC3
  omim_id: OMIM:614839
  synonyms: TAC3 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused
    by mutation in TAC3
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
provider_job_id: 0d12f378-00ce-4a63-87bd-aaeb7181fdcf
provider_job_url: https://www.openscientist.io/job/0d12f378-00ce-4a63-87bd-aaeb7181fdcf
run_metadata:
  job_id: 0d12f378-00ce-4a63-87bd-aaeb7181fdcf
citation_count: 21
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 26
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 19
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0013912
    reported_labels:
    - MONDO
    ontology_label: hypogonadotropic hypogonadism 10 with or without anosmia
  - term_id: DOID:0090089
    reported_labels:
    - Disease Ontology
    ontology_label: hypogonadotropic hypogonadism 10 with or without anosmia
  - term_id: NCIT:C845
    reported_labels:
    - Testosterone
    ontology_label: Streptozocin
  - term_id: NCIT:C1281
    reported_labels:
    - Gonadorelin, pulsatile GnRH
    ontology_label: Biohazardous Substance
  - term_id: NCIT:C808
    reported_labels:
    - Human chorionic gonadotropin
    ontology_label: Riboflavin
  - term_id: NCIT:C2268
    reported_labels:
    - Follitropin
    ontology_label: Glucagon
  labels_variant: 6
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - ORPHA
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 10 With or Without Anosmia
- **MONDO ID:** MONDO:0013912 (if available)
- **Causal gene(s):** TAC3
- **OMIM:** OMIM:614839
- **Synonyms:** TAC3 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in TAC3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 10 With or Without Anosmia** covering all of the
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

# Hypogonadotropic hypogonadism 10 with or without anosmia (MONDO:0013912, TAC3)

## Summary

Hypogonadotropic hypogonadism 10 with or without anosmia (MONDO:0013912, OMIM:614839) is an autosomal recessive congenital deficiency of gonadotropin-releasing hormone caused by biallelic loss-of-function variants in **TAC3** at 12q13.3 (HGNC:11521, NCBIGene:6866, UniProt Q9UHF0). TAC3 encodes protachykinin-3, the precursor of the decapeptide **neurokinin B**. Neurokinin B acts on the NK3 receptor (NK3R, encoded by TACR3) on KNDy neurons of the hypothalamic infundibular (arcuate) nucleus, the neurons that co-express kisspeptin, neurokinin B and dynorphin and that constitute the GnRH pulse generator. Losing neurokinin B leaves GnRH neurons present and correctly positioned but unable to fire in a normal pulse pattern, so LH and FSH secretion fails and the gonads never receive their trophic drive. The disease name is a serial number from the HH series and carries a misleading suffix: patients with TAC3 variants are characteristically **normosmic**. The receptor disease, caused by TACR3 on 4q24, is a separate OMIM entry, HH11 (OMIM:614840). Any curation that follows the disease name rather than the gene will attribute the wrong gene.

Four quantitative results define the entry. First, pathogenic TAC3 missense alleles hit exactly two chemical requirements of the precursor: the Lys79-Arg80 prohormone convertase cleavage site and the alpha-amidated C-terminal message FxGLM at residues 85-90. Variants elsewhere in the 121-residue precursor, including the frequently observed p.His83Arg in the address region, do not meet the frequency or position criteria for a penetrant recessive allele. Second, reversal of hypogonadism after therapy withdrawal occurred in 10 of 12 neurokinin B pathway patients (83.3%) against 6 of 32 other congenital hypogonadotropic hypogonadism (CHH) genotypes (18.8%), a Fisher exact odds ratio of 21.67 (p = 1.5e-4) and a risk ratio of 4.44 (95% CI 2.07 to 9.54). Third, the same deficiency gives an irreversible sign before birth, micropenis in 15 of 16 males (93.8%), because neurokinin B is obligatory during the fetal and minipubertal androgen window and dispensable in adulthood. Fourth, carriers of TAC3 predicted loss-of-function alleles are common at roughly 1 in 4,800 while outbred affected individuals are vanishingly rare at 1 in 92.5 million, so the disease is essentially restricted to consanguineous pedigrees: first-cousin parentage raises predicted risk 602-fold.

The mechanistic explanation that ties these together is **tachykinin redundancy**. Substance P and neurokinin A, products of TAC1 acting through TACR1 and TACR2, can substitute for neurokinin B once the reproductive axis has been primed. Mouse genetics agrees: single Tac2 knockouts are fertile, and only the Tac1/Tac2 double knockout reproduces severe disease, with 80% female infertility and loss of the preovulatory LH surge ([PMID: 32512561](https://pubmed.ncbi.nlm.nih.gov/32512561/)). The clinical consequences are specific. The axis can be fully reconstituted from downstream because the lesion is loss of a secreted ligand acting on an intact receptor on intact neurons, so prognosis is good and there is no end-organ pathology. Planned treatment withdrawal to test for reversal is a genotype-specific recommendation for TAC3 and TACR3 patients.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Pathogenic TAC3 missense alleles hit exactly two chemical requirements of the precursor

{{figure:plot_3.png|caption=TAC3 variants mapped onto the 121-residue protachykinin-3 precursor and its processing sites. Pathogenic missense alleles fall on the Lys79-Arg80 convertase site or within the amidated C-terminal FxGLM message at residues 85-90. The over-frequent p.His83Arg sits in the address region between them.}}

The protachykinin-3 precursor is 121 residues long and has a definite architecture. Residues 1-16 are the signal peptide. Residues 17-78 are the N-terminal propeptide. Residues 79-80 are the Lys-Arg dibasic site at which a prohormone convertase cuts. Residues 81-90 are the mature neurokinin B decapeptide, DMHDFFVGLM, of which 81-84 (DMHD) are the address region that gives receptor selectivity and 85-90 (FFVGLM) are the pan-tachykinin message FxGLM-NH2 that activates the receptor. Residues 91-93 are Gly-Lys-Arg, and Gly91 is the amide donor used by peptidylglycine alpha-amidating monooxygenase to put the alpha-amide on Met90.

Every reported pathogenic or likely pathogenic TAC3 missense allele falls on one of exactly two of these requirements. c.238C>A, p.Arg80Ser destroys the P1 arginine of the convertase site, so the decapeptide is never excised. c.269T>C, p.Met90Thr removes the amidated terminal methionine of the message, and UniProt annotates the resulting peptide as having markedly reduced activity in vitro. The truncating alleles c.61del, p.Ala21fs and the splice variants c.209-1G>C and c.238+1G>C remove the decapeptide entirely. ClinVar holds 51 TAC3 records in total: 8 Pathogenic, 4 Likely pathogenic, 23 variants of uncertain significance and 14 Benign or Likely benign.

This gives a mechanistic classification rule with the structure of ACMG PM1. A change at Lys79, Arg80, Phe85, Gly88, Leu89, Met90 or Gly91 carries a high prior for pathogenicity. A change in the N-terminal propeptide or at the address residues Asp81 to Asp84 carries a low prior.

<i class="fa-solid fa-lightbulb"></i> The rule makes a testable prediction. The ClinVar variant of uncertain significance c.272G>A, p.Gly91Asp should be loss of function, because removing Gly91 abolishes alpha-amidation of Met90 and deamidated tachykinins lose most of their receptor potency. This is computational, and no reporter assay has tested it.

<i class="fa-solid fa-circle-xmark"></i> The rule also excludes a variant currently in circulation. c.248A>G, p.His83Arg has gnomAD v4 allele frequency 3.26e-4 (526 of 1,614,160 alleles) with one observed homozygote, which is far above any plausible frequency for a fully penetrant allele of a disease occurring at roughly 1 in 2 million (ACMG BS1 and BS2). It also sits in the address region, outside both chemical requirements. It is best treated as benign or at most a weak modifier of pubertal timing.

| Variant (NM_013251.4) | Protein | Type | ClinVar class | gnomAD v4 AF | Position rule |
|---|---|---|---|---|---|
| c.61del | p.Ala21fs | frameshift | Pathogenic | absent | truncates before the decapeptide |
| c.269T>C | p.Met90Thr | missense | Pathogenic | 5.58e-6 (9 alleles, 0 hom) | removes the amidated terminal Met |
| c.238C>A | p.Arg80Ser | missense | Likely pathogenic | absent | destroys the P1 residue of the K-R site |
| c.209-1G>C | splice acceptor | splice | conflicting | 5.89e-5 global, 1.17e-3 African/African American | ancestry-enriched, needs caution |
| c.238+1G>C | splice donor | splice | reported | not in gnomAD | abolishes the exon junction |
| c.248A>G | p.His83Arg | missense | conflicting | 3.26e-4, 1 homozygote | address region, benign on BS1/BS2 |
| c.272G>A | p.Gly91Asp | missense | uncertain significance | not reported | predicted LoF, removes the amide donor |

### <i class="fa-solid fa-arrow-trend-up"></i> Reversal is 4.4 times more frequent in neurokinin B pathway disease than in other CHH genotypes

{{figure:plot_5.png|caption=Reversal frequency in neurokinin B pathway disease compared against other CHH genotypes, plotted alongside the resolved Orphanet, MeSH and MedGen identifiers for MONDO:0013912.}}

Pooling the two cohorts that assessed reproductive function after planned therapy withdrawal gives a large and statistically clear difference. In TAC3 and TACR3 patients, 10 of 12 reversed (83.3%, Wilson 95% CI 55.2 to 95.3%), split 6 of 7 males (85.7%) and 4 of 5 females (80%). In patients with CHD7, FGFR1 and GNRHR variants, 6 of 32 reversed (18.8%, Wilson 95% CI 8.9 to 35.3%). Fisher exact test gives an odds ratio of 21.67 with p = 1.5e-4. The risk ratio by the Katz log method is 4.44 (95% CI 2.07 to 9.54). Tested against the 20% upper bound of the European consensus estimate for CHH as a whole, the exact one-sided binomial p is 4.5e-6.

| Group | Reversed | n | Rate | Wilson 95% CI | Source |
|---|---|---|---|---|---|
| Neurokinin B pathway (TAC3/TACR3) | 10 | 12 | 83.3% | 55.2-95.3% | [PMID: 20332248](https://pubmed.ncbi.nlm.nih.gov/20332248/) |
| Other CHH genotypes (CHD7, FGFR1, GNRHR) | 6 | 32 | 18.8% | 8.9-35.3% | [PMID: 22724017](https://pubmed.ncbi.nlm.nih.gov/22724017/) |

<i class="fa-solid fa-triangle-exclamation"></i> The two cohorts come from different centres with different ascertainment, and reversal was assessed only in patients in whom treatment was actually withdrawn (7 of 16 males and 5 of 7 females in the source cohort), which plausibly selects for patients already showing signs of recovery. The effect is large enough that selection alone is unlikely to account for all of it, but the point estimate is probably optimistic.

### <i class="fa-solid fa-clock"></i> One deficiency gives a permanent congenital sign and a reversible adult state

{{figure:plot_2.png|caption=Phenotype frequencies with Wilson 95% confidence intervals in the pooled TAC3 and TACR3 cohorts. Micropenis is near universal in males (15 of 16) and no female showed spontaneous thelarche (0 of 7), while reversal after therapy withdrawal occurred in 10 of 12 patients assessed off treatment.}}

The same patients who reverse in adulthood were born with fixed genital hypoplasia. Micropenis was present in 15 of 16 affected males (93.8%, Wilson 95% CI 71.7 to 98.9%), and no female among 7 had spontaneous thelarche (0 of 7). Those signs do not reverse. The explanation is developmental timing. The hypothalamic-pituitary-gonadal axis activates in the third trimester and again in minipuberty during the first months of life, and androgen action in that window determines penile growth. Neurokinin B is obligatory in that window, so its absence produces a permanent deficit. In adulthood the axis can run without neurokinin B, because TAC1 products acting through TACR1 and TACR2 substitute for it.

Mouse genetics supports the redundancy half of this. Tac2 single knockouts are fertile. The Tac1/Tac2 double knockout is required to produce severe disease: delayed puberty onset and reduced LH pulse frequency and amplitude in males, and in females no first estrus within 45 days of vaginal opening, low-frequency LH pulses, absent preovulatory LH surge and 80% infertility ([PMID: 32512561](https://pubmed.ncbi.nlm.nih.gov/32512561/)).

### <i class="fa-solid fa-chart-column"></i> TAC3 carriers are common, outbred cases are not, so disease concentrates in consanguineous pedigrees

{{figure:plot_1.png|caption=Predicted birth frequency of biallelic TAC3 and TACR3 loss of function as a function of parental consanguinity, computed from gnomAD v4 cumulative predicted loss-of-function allele frequencies under P(affected) = q squared (1 minus F) plus qF.}}

{{figure:plot_7.png|caption=Attributable fraction of normosmic CHH caused by TAC3 with Wilson confidence intervals, alongside consanguinity-dependent recurrence risk on a logarithmic scale. The 27 to 67 fold gap between observed prevalence and the outbred genetic prediction is the quantitative signature of consanguinity.}}

gnomAD v4 gives a cumulative TAC3 predicted loss-of-function allele frequency of q = 1.040e-4 (26 variants, 152 alleles, allele number approximately 1.46 million, zero homozygotes). That corresponds to a carrier frequency 2q(1-q) of 2.08e-4, or 1 in 4,808. The outbred affected frequency q squared is 1.08e-8, or 1 in 92,455,621. Applying P(affected) = q²(1-F) + qF across degrees of parental relatedness:

| Parental relationship | F | Predicted affected frequency | Fold increase over outbred |
|---|---|---|---|
| Unrelated | 0 | 1 in 92,455,621 | 1x |
| Second cousins | 1/64 | 1 in 611,379 | 151x |
| First cousins once removed | 1/32 | 1 in 306,703 | 301x |
| First cousins | 1/16 | 1 in 153,607 | 602x |
| Uncle-niece or double first cousins | 1/8 | 1 in 76,867 | 1,203x |

Observed prevalence, derived from CHH at 1 in 4,000 to 1 in 10,000 males times a TAC3 attributable fraction of 0.29%, is 1 in 1.38 million to 1 in 3.45 million males, which exceeds the outbred prediction by 27 to 67 fold. Two sources account for that gap: consanguinity, worth 151 to 1,203 fold depending on degree, and pathogenic missense alleles such as p.Met90Thr and p.Arg80Ser that are not counted in the predicted loss-of-function burden. For counselling, the practical point is that in a first-cousin union the inbreeding coefficient, not the population allele frequency, sets the risk: the qF term exceeds the q squared term by a factor of F/q = 601 at F = 1/16.

TAC3 also has no heterozygous constraint, which is consistent with a recessive, secreted-peptide mechanism: observed/expected loss of function 0.546 (90% CI 0.329-0.953), pLI 0.029, LoF z 1.56, missense z 0.70.

### <i class="fa-solid fa-magnifying-glass"></i> TAC3 accounts for about 0.3% of normosmic CHH, and TACR3 for about 5.5%

In the largest systematic screen, 345 normosmic CHH probands yielded 1 TAC3 case (0.29%, Wilson 95% CI 0.05 to 1.62%) and 19 TACR3 cases (5.51%, 3.55 to 8.44%), a combined neurokinin B pathway fraction of 5.80% (3.78 to 8.78%) and a TACR3 to TAC3 proband ratio of 19 to 1 ([PMID: 20332248](https://pubmed.ncbi.nlm.nih.gov/20332248/)). A separate 603-patient single-centre cohort gave TAC3 1.0% against TACR3 2.6%, GNRHR 4.7%, KISS1R 2.0%, GNRH1 1.5% and KISS1 0% ([PMID: 27094476](https://pubmed.ncbi.nlm.nih.gov/27094476/)). In families with more than one affected member, yields are far higher: GNRHR, TACR3, TAC3, KISS1R and KISS1 together explained 77% of 22 multiplex autosomal recessive nCHH families ([PMID: 22766261](https://pubmed.ncbi.nlm.nih.gov/22766261/)).

<i class="fa-solid fa-circle-xmark"></i> The gnomAD loss-of-function burden predicts a TACR3 to TAC3 case ratio of 37 to 1 (TACR3 q = 6.36e-4 against TAC3 q = 1.040e-4), which does not match either observed ratio (19 to 1, or about 2.6 to 1). The discrepancy means reported TAC3 disease alleles are disproportionately missense and splice changes not counted as predicted loss of function, and that ascertainment in consanguineous founder populations inflates TAC3 relative to its genome-wide allele burden.

### <i class="fa-solid fa-vial"></i> An elevated FSH/LH ratio marks the pulse generator defect

Patients with biallelic TAC3 or TACR3 variants have a higher mean FSH/LH ratio than other normosmic CHH patients, p < 0.0001 in 11 TAC3/TACR3 patients against 47 nCHH patients with KISS1R or GNRHR variants or no identified mutation ([PMID: 22031817](https://pubmed.ncbi.nlm.nih.gov/22031817/)). Three of 11 had an apulsatile LH profile with preserved low-frequency alpha-subunit pulses, and pulsatile GnRH administration raised alpha-subunit pulse frequency and lowered the FSH/LH ratio. Slow GnRH pulses favour FSH over LH at the gonadotrope, so the raised ratio is a direct readout of pulse generator failure and places the lesion upstream of the pituitary.

### <i class="fa-solid fa-table"></i> Three curation defects in current resources

{{figure:plot_4.png|caption=Current HPO annotations for OMIM:614839 compared against the phenotype set supported by primary literature. Eight of fifteen literature-supported terms are missing, including micropenis, the most frequent physical sign.}}

The HPO annotation for OMIM:614839 contains 8 terms with no frequency or onset data and omits 8 of 15 literature-supported terms (53%), including the single most frequent physical sign, micropenis (HP:0000054), present in 15 of 16 males. Also absent are HP:0008187 (absence of secondary sex characteristics), HP:0000823 (delayed puberty), HP:0000028 (cryptorchidism), HP:0008734 (decreased testicular size), HP:0000789 (infertility), HP:0002750 (delayed skeletal maturation) and HP:0004349 (reduced bone mineral density). In the other direction, HP:0001256 (mild intellectual disability) rests on a single pedigree, and HP:0000458 (anosmia) derives from the disease name rather than from observation.

The second defect concerns the only reported non-human natural case. The third is a treatment gap: a survey of 100 ClinicalTrials.gov v2 records for hypogonadotropic hypogonadism (query run 2026-12-07) found 20 testosterone trials, 13 hCG, 12 GnRH or gonadorelin, 7 kisspeptin, 5 FSH, 3 estrogen, 2 letrozole and **zero** neurokinin interventions. No NK3R agonist has ever been trialled, although it would be genotype-matched for TAC3 (receptor intact) and useless for TACR3 (receptor absent). The reverse pharmacology is well developed: NK3R antagonists fezolinetant and elinzanetant are licensed for menopausal vasomotor symptoms, which they treat by damping the same KNDy neurons that are underactive here.

### <i class="fa-solid fa-scale-balanced"></i> The feline TAC3 case fails two independent quantitative tests

{{figure:plot_6.png|caption=The ordered causal chain from the TAC3 lesion to clinical manifestation with its three temporal branches, alongside the test of whether the feline TAC3 c.220G>A allele is too frequent to be a fully penetrant recessive disease allele.}}

A male domestic shorthair cat with failure to complete puberty, persistent primary dentition, testicular hypoplasia and small size at four years was homozygous for TAC3 c.220G>A, p.(Val74Met) ([PMID: 31615056](https://pubmed.ncbi.nlm.nih.gov/31615056/)). Two checks applied here both argue against confirmed causation.

The position test. The authors place the variant "11 residues away from the mature neurokinin B sequence", which puts it in the N-terminal propeptide. Aligned to the human precursor, the equivalent region is around human residues 68 to 72, outside both positions that carry every known human pathogenic missense allele. Human residue 74 is serine, so the valine is not positionally conserved under human numbering and the feline residue number does not transfer.

The frequency test. In 171 randomly sampled cats, 169 were homozygous wild-type and 2 were heterozygous, giving q = 2/342 = 0.58% (Wilson 95% CI 0.16 to 2.11%), a carrier frequency of 1.16% or 1 in 86 cats, and an expected homozygote frequency of 3.4e-5 or 1 in 29,241 cats. That allele is 1,044 times more frequent than the human pathogenic allele p.Met90Thr (gnomAD AF 5.58e-6) and 18 times more frequent than p.His83Arg, which was itself excluded on frequency grounds. The authors are appropriately hedged, writing that the data "tentatively suggest" causation. The cat belongs in a knowledge base as a putative natural model with a stated caveat.

---

## Mechanistic model

### The causal chain

1. **Biallelic loss-of-function variants in TAC3 at 12q13.3** (frameshift, splice, or missense destroying the Lys79-Arg80 cleavage site or the FxGLM 85-90 message) **lead to** absent or inactive mature neurokinin B decapeptide. *Human clinical and in vitro: four pedigrees homozygous for TAC3 or TACR3 loss of function ([PMID: 19079066](https://pubmed.ncbi.nlm.nih.gov/19079066/)); UniProt Q9UHF0 annotates p.Met90Thr as markedly reduced activity.*

2. Absent neurokinin B **results in** loss of NK3R signalling between KNDy neurons of the hypothalamic infundibular nucleus. *Inferred in humans from genotype plus rodent KNDy physiology, not demonstrated directly in patients.*

3. Loss of intra-network NK3R signalling **results in** failure to synchronise the KNDy network, so kisspeptin output onto GnRH neurons loses pulsatility. *Inferred. KNDy neurons form "a bilateral, interconnected network that projects to NK3R-expressing GnRH terminals in the median eminence" ([PMID: 20800582](https://pubmed.ncbi.nlm.nih.gov/20800582/)).*

4. Loss of pulsatile kisspeptin drive **leads to** low-frequency, low-amplitude GnRH release into the hypophyseal portal circulation at the median eminence. *Inferred in humans from the measured LH pulse pattern and raised FSH/LH ratio ([PMID: 22031817](https://pubmed.ncbi.nlm.nih.gov/22031817/)); measured directly in Tac1/Tac2 double knockout mice ([PMID: 32512561](https://pubmed.ncbi.nlm.nih.gov/32512561/)).*

5. Abnormally slow GnRH pulses **lead to** deficient LH and FSH secretion from pituitary gonadotrophs, with FSH relatively preserved over LH because slow pulses favour FSH. *Human clinical: the ratio normalises under exogenous pulsatile GnRH.*

6. Deficient gonadotropin drive **leads to** absent gonadal steroidogenesis and gametogenesis in Leydig, Sertoli, theca and granulosa cells. *Human clinical.*

The chain then branches by developmental window.

- **6a. Fetal and minipubertal branch.** Androgen failure in the fetal and neonatal activation of the axis **results in** micropenis (15 of 16 males) and cryptorchidism. Irreversible, because the window closes.
- **6b. Pubertal branch.** Sex steroid failure at the expected age of puberty **results in** absent secondary sex characteristics, primary amenorrhoea, delayed skeletal maturation and low bone mineral density. Reversible with hormone replacement.
- **6c. Adult branch.** Parallel tachykinin input through TACR1 and TACR2, driven by TAC1 products substance P and neurokinin A, **substitutes for** neurokinin B once the axis has been primed, **resulting in** recovery of reproductive function in 10 of 12 patients tested off treatment. Human clinical for the outcome, model organism for the mechanism.

```dot
digraph mechanism {
  rankdir=TB;
  node [shape=box];
  "Biallelic TAC3 LoF\n12q13.3" -> "No mature amidated\nneurokinin B";
  "No mature amidated\nneurokinin B" -> "Loss of NK3R signalling\nbetween KNDy neurons" [style=dashed];
  "Loss of NK3R signalling\nbetween KNDy neurons" -> "KNDy network fails\nto synchronise" [style=dashed];
  "KNDy network fails\nto synchronise" -> "Slow, low-amplitude\nGnRH pulses";
  "Slow, low-amplitude\nGnRH pulses" -> "Low LH and FSH\nraised FSH/LH ratio";
  "Low LH and FSH\nraised FSH/LH ratio" -> "No gonadal steroid\nor gamete production";
  "No gonadal steroid\nor gamete production" -> "Fetal window:\nmicropenis 15/16\nIRREVERSIBLE";
  "No gonadal steroid\nor gamete production" -> "Pubertal window:\nabsent puberty\nreversible on therapy";
  "No gonadal steroid\nor gamete production" -> "Adult window:\nTAC1 via TACR1/TACR2\nsubstitutes, reversal 10/12";
}
```

### How each observation maps onto a mechanistic property

| Observation | Quantity | Mechanistic property that explains it |
|---|---|---|
| Strictly recessive, healthy heterozygotes | pLI 0.029, o/e LoF 0.546, zero LoF homozygotes in 1.46M exomes | The product is a secreted peptide, so a mutant allele cannot poison the wild-type product and no dominant-negative mechanism exists |
| Pathogenic missense clusters at two sites | Lys79-Arg80 and FxGLM 85-90 | Only two chemical events are required for activity: excision from the precursor and C-terminal amidation |
| Micropenis in 15 of 16 males, permanent | 93.8% (CI 71.7-98.9%) | Neurokinin B is obligatory in the fetal and minipubertal androgen window, and the window closes |
| Reversal in 10 of 12 adults | 83.3% vs 18.8%, OR 21.67 | TAC1 products acting via TACR1 and TACR2 substitute once the axis is primed |
| Mouse Tac2 null is fertile | Tac1/Tac2 double KO needed for severe disease | The same tachykinin redundancy, demonstrated by genetics |
| Raised FSH/LH ratio | p < 0.0001 vs other nCHH | Slow GnRH pulses favour FSH at the gonadotrope, so the ratio reads out pulse frequency |
| Disease invisible until autozygosity mapping | carriers 1 in 4,808, outbred affected 1 in 92.5M | High carrier frequency with vanishing outbred homozygosity concentrates cases in consanguineous pedigrees |
| No end-organ pathology, full bypass rescue | spermatogenesis in 75-80% | The lesion is loss of a ligand acting on an intact receptor on intact neurons, so nothing is damaged |

The organising idea is **developmental timing against molecular redundancy**. Neurokinin B has a redundant partner system that is competent in the adult and apparently not competent during the fetal and neonatal activation of the axis. That asymmetry produces the signature combination of a permanent congenital sign and a reversible adult endocrine state from a single deficiency, and it explains why a Tac2 single knockout mouse is fertile.

---

## Disease entry data

### Identifiers and synonyms

| Resource | Identifier | Note |
|---|---|---|
| MONDO | MONDO:0013912 | "Any hypogonadotropic hypogonadism in which the cause of the disease is a mutation in the TAC3 gene" (EBI OLS4) |
| OMIM | 614839 | HH10 |
| Disease Ontology | DOID:0090089 | |
| MedGen | 766757 | |
| UMLS | C3553843 | |
| GARD | 0018600 | |
| Orphanet | ORPHA:432 | normosmic CHH; no TAC3-specific entry exists |
| Orphanet parent | ORPHA:238666 | isolated congenital hypogonadotropic hypogonadism |
| MeSH | D007006, D017436 | no specific descriptor exists |
| ICD-10 / ICD-11 | E23.0 / 5A61.0 | |
| Gene | HGNC:11521, NCBIGene:6866, ENSG00000166863, Q9UHF0 | TAC3, 12q13.3, NM_013251.4 |

Synonyms: TAC3 hypogonadotropic hypogonadism; HH10; neurokinin B deficiency; normosmic congenital hypogonadotropic hypogonadism due to TAC3 mutation; isolated GnRH deficiency, TAC3 type.

### Phenotypes with HPO terms

| Phenotype | HPO | Frequency | Onset | Course |
|---|---|---|---|---|
| Hypogonadotropic hypogonadism | HP:0000044 | 100% (defining) | congenital | reversible in a majority |
| Micropenis | HP:0000054 | 15/16 males = 93.8% (71.7-98.9%) | congenital | fixed |
| Absence of secondary sex characteristics | HP:0008187 | very frequent; 0/7 females had thelarche | adolescence | reversible |
| Delayed or absent puberty | HP:0000823 | very frequent | adolescence | reversible |
| Primary amenorrhea | HP:0000786 | frequent in females | adolescence | reversible |
| Cryptorchidism | HP:0000028 | frequent | congenital | surgically correctable |
| Decreased testicular size | HP:0008734 | frequent | childhood onwards | reversible |
| Decreased serum testosterone | HP:0040171 | very frequent | congenital | reversible |
| Decreased circulating LH | HP:0030344 | very frequent | congenital | reversible |
| Decreased circulating FSH | HP:0030341 | variable; FSH/LH ratio raised | congenital | reversible |
| Infertility | HP:0000789 | frequent untreated | adult | treatable |
| Delayed skeletal maturation | HP:0002750 | frequent | childhood | corrects on treatment |
| Reduced bone mineral density | HP:0004349 | frequent untreated | adolescence onwards | partly reversible |
| Mild intellectual disability | HP:0001256 | rare, single pedigree | congenital | stable |
| Anosmia | HP:0000458 | annotated from the disease name, not observed | n/a | n/a |
| Autosomal recessive inheritance | HP:0000007 | 100% | n/a | n/a |

### Anatomy, cells and pathways

Affected structures: hypothalamus **UBERON:0001898**, arcuate (infundibular) nucleus **UBERON:0001932**, median eminence **UBERON:0002197**, adenohypophysis **UBERON:0002196** (secondary), testis **UBERON:0000473** and ovary **UBERON:0000992** (secondary), penis **UBERON:0000989** (secondary). The olfactory bulb **UBERON:0002264** is structurally normal, which separates this disease from Kallmann syndrome.

Affected cells: KNDy neuron **CL:4023125** (the primary target), hypothalamus kisspeptin neuron **CL:4023123**, hypothalamic GnRH neuron **CL:0011111** (intact but under-driven), gonadotroph **CL:0000437**, Leydig cell **CL:0000178**, Sertoli cell **CL:0000216**.

Subcellular: neuronal dense core vesicle **GO:0098992** for storage and regulated release, extracellular region **GO:0005576** for the site of action.

Pathways: tachykinin receptor signaling **GO:0007217**, phospholipase C-activating tachykinin receptor signaling **GO:0007209**, neuropeptide signaling **GO:0007218**, peptide hormone processing **GO:0016486**, positive regulation of gonadotropin secretion **GO:0032278**. NK3R is a class A GPCR coupled through Gq/11 to phospholipase C beta, raising intracellular calcium and depolarising the KNDy neuron. Senktide, an NK3R agonist, increases the frequency of fast and slow calcium events in arcuate kisspeptin neurons, amplified after gonadectomy ([PMID: 42935294](https://pubmed.ncbi.nlm.nih.gov/42935294/)). Within KNDy, neurokinin B is the stimulatory signal and dynorphin the inhibitory one ([PMID: 42309751](https://pubmed.ncbi.nlm.nih.gov/42309751/)).

Chemical entities: neurokinin B **CHEBI:80312**, substance P **CHEBI:80308**, testosterone **CHEBI:17347**, estradiol **CHEBI:23965**, gonadorelin **CHEBI:5520**.

The lesion is bilateral and symmetric by definition, since it is a germline deficiency of a diffusible peptide affecting a bilateral network. Brain MRI is structurally normal including olfactory bulbs and sulci.

### Environment, epigenetics and somatic involvement

No environmental, toxic, radiation, occupational, dietary or infectious factor is known to cause or trigger this disease, and the Comparative Toxicogenomics Database lists no chemical association for MONDO:0013912. There is no disease-associated DNA methylation, histone modification or chromatin change reported for TAC3, no copy number variant, translocation or aneuploidy causing HH10, and no somatic or oncogenic role. Prevention is therefore entirely genetic. The one non-genetic determinant of who is born with the disease is consanguineous marriage practice.

### Diagnostics

The diagnostic core is paired basal gonadotropins and sex steroids: low or inappropriately normal LH and FSH with low testosterone or estradiol, supported by inhibin B and anti-Mullerian hormone and by overnight frequent LH sampling. Other pituitary axes must be normal. Brain MRI with olfactory sequences excludes Kallmann syndrome and structural lesions. Formal olfactory testing is required, since normosmia points toward TAC3, TACR3, GNRHR, KISS1R or GNRH1. Bone age radiography and DXA quantify the skeletal consequences. Biopsy, EEG, EMG and nerve conduction have no role, and neither does chromosomal microarray, karyotyping, mitochondrial testing or repeat expansion testing, because no such mechanism causes this disease.

Genetic testing uses a CHH panel or whole exome sequencing. TAC3 is one of roughly 29 genes unequivocally disease-causing in males with absent or arrested puberty, out of 93 genes linked to the phenotype ([PMID: 40101754](https://pubmed.ncbi.nlm.nih.gov/40101754/)). For equivocal cases, GNRHR and TACR3 are the first two genes to screen ([PMID: 26680571](https://pubmed.ncbi.nlm.nih.gov/26680571/)). In populations with a known founder allele, targeted founder-allele testing is cheaper than sequencing: eight founder mutations across five GnRH deficiency genes including TACR3 W275X have estimated allele ages of 1925 to 5600 years ([PMID: 26207952](https://pubmed.ncbi.nlm.nih.gov/26207952/)).

The main differential is constitutional delay of growth and puberty, and micropenis or cryptorchidism argues strongly for CHH. TAC3 and TACR3 coding mutations do not underlie common constitutional delay, tested in 146 Finnish subjects ([PMID: 21292259](https://pubmed.ncbi.nlm.nih.gov/21292259/)). HH11 (TACR3) is clinically indistinguishable and separated only by genotype, which matters because an NK3R agonist would work for one and not the other. Adult-onset idiopathic hypogonadotropic hypogonadism shows no spontaneous reversal over 10.6 years of follow-up, separating it from congenital neurokinin B pathway disease ([PMID: 20591981](https://pubmed.ncbi.nlm.nih.gov/20591981/)).

### Treatment and prognosis

| Intervention | NCIT | Mechanism | Response |
|---|---|---|---|
| Testosterone | NCIT:C845 | androgen replacement | reliable virilisation, no fertility restoration |
| Estradiol with progestin | NCIT:C2295 | estrogen replacement | reliable pubertal induction and bone protection |
| Gonadorelin, pulsatile GnRH | NCIT:C1281 | GnRH receptor agonist at physiological pulse frequency | spermatogenesis in 75-80% of males |
| Human chorionic gonadotropin | NCIT:C808 | LH receptor agonist | component of combined fertility therapy |
| Follitropin | NCIT:C2268 | FSH receptor agonist | component of combined fertility therapy |
| Orchidopexy | surgical | corrects cryptorchidism | standard paediatric care |
| Psychological support | supportive | body image, delayed puberty, infertility | advised, especially in adolescence |

Both pulsatile GnRH and combined gonadotropin therapy induce spermatogenesis in 75-80% of males with CHH, though semen parameters usually stay below WHO normal, while cumulative fertility outcomes in females on gonadotropin treatment are indistinguishable from reproductively normal women ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)). Life expectancy is normal and there is no disease-specific mortality. Morbidity is reproductive and psychosocial: infertility, absent secondary sexual characteristics, reduced bone mineral density, and the permanent genital phenotype. Prognostic factors favouring reversal are neurokinin B pathway genotype (OR 21.67) and spontaneous testicular enlargement during testosterone replacement, which was "highly suggestive for reversal" ([PMID: 22724017](https://pubmed.ncbi.nlm.nih.gov/22724017/)). No pharmacogenomic variant affects any CHH therapy, and no gene, cell or RNA therapy exists or is in development, which is reasonable given that bypass therapy already reconstitutes the axis.

The genotype-specific element in management is the withdrawal step: given an 83.3% reversal rate, planned treatment interruption with reassessment of the axis is a specific recommendation for TAC3 and TACR3 patients.

### Prevention

Primary prevention is genetic counselling in families with a known TAC3 variant and counselling about consanguinity risk, with preimplantation genetic testing and prenatal diagnosis available for couples with a known biallelic risk. No lifestyle, dietary, vaccination or exposure measure applies. Secondary prevention means evaluating the axis during minipuberty in a neonate with micropenis with or without cryptorchidism, when gonadotropins are physiologically detectable, and referring an adolescent with absent puberty by 14 (boys) or 13 (girls). Cascade testing of siblings is appropriate given a 25% recurrence risk. There is no newborn or population screening programme and none is justified at this disease frequency. Tertiary prevention is timely pubertal induction, DXA monitoring, orchidopexy, fertility counselling and periodic treatment withdrawal to avoid unnecessary lifelong therapy in the 83% who recover.

### Other species and model organisms

| Species | Taxon | Gene | Note |
|---|---|---|---|
| Human | NCBITaxon:9606 | TAC3 | |
| Mouse | NCBITaxon:10090 | **Tac2** (MGI:98476) | the orthologue is named Tac2, not Tac3 |
| Mouse receptor | NCBITaxon:10090 | Tacr3 (MGI:892968) | |
| Rat | NCBITaxon:10116 | Tac3 (RGD:3809) | |
| Cat | NCBITaxon:9685 | TAC3 (NCBIGene:101089368) | one putative natural case |
| Western clawed frog | NCBITaxon:8364 | tac3 | stringent orthologue (Alliance) |
| Zebrafish | NCBITaxon:7955 | tac3a, tac3b | duplicated |
| Nile tilapia | NCBITaxon:8128 | tac3 | encodes NKB and NKB-related peptide |

| Model | Phenotype | Fit |
|---|---|---|
| *Tac2*-/- mouse | fertile | <i class="fa-solid fa-circle-xmark"></i> does not reproduce the disease |
| *Tac1*-/-;*Tac2*-/- double KO | males: delayed puberty, reduced LH pulse frequency and amplitude. Females: no first estrus within 45 days of vaginal opening, absent LH surge, 80% infertile | <i class="fa-solid fa-circle-check"></i> the appropriate model |
| *Tacr3*-/- mouse | normal pubertal timing; at P60 smaller testes and lower FSH in males, abnormal estrous cycles and subfertility in females | models HH11, milder than human receptor disease ([PMID: 22253416](https://pubmed.ncbi.nlm.nih.gov/22253416/)) |
| NKB or substance P receptor antagonist in wild-type females | loss of the LH surge | acute phenocopy, useful for timing |
| mESC-derived KNDy neurons | kisspeptin, NKB and dynorphin immunoreactivity, kisspeptin secretion into medium | <i class="fa-solid fa-flask"></i> new platform ([PMID: 41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/)); no TAC3 variant tested in it |
| Nile tilapia | NKB-related peptide lowers GnRH I, Kiss2 and tac3 expression | <i class="fa-solid fa-circle-xmark"></i> opposite sign of effect ([PMID: 27294210](https://pubmed.ncbi.nlm.nih.gov/27294210/)) |

<i class="fa-solid fa-triangle-exclamation"></i> No mouse model reproduces micropenis, the most frequent human sign, so the fetal branch of the mechanism has no animal model. The Tac2 single knockout, the direct genetic equivalent of the human disease, is fertile, which makes it a cautionary case for inferring human phenotype severity from single-gene mouse knockouts. Receptor conservation reaches further than ligand conservation: TACR3 orthologues extend to *Drosophila* TkR99D and *C. elegans* tkr-1/tkr-2, which indicates the tachykinin receptor system predates the vertebrate reproductive axis and was recruited into it.

---

## Evidence base

| PMID | Evidence type | What it supports | Weight |
|---|---|---|---|
| [19079066](https://pubmed.ncbi.nlm.nih.gov/19079066/) | human clinical | The founding demonstration. Four pedigrees, all affected homozygous for TAC3 or TACR3 loss of function. Establishes causation, recessive inheritance and KNDy localisation | landmark |
| [20332248](https://pubmed.ncbi.nlm.nih.gov/20332248/) | human clinical | 345 probands, 1 TAC3, 19 TACR3. Source of micropenis 15/16, thelarche 0/7, reversal 10/12 and the attributable fraction | landmark |
| [22031817](https://pubmed.ncbi.nlm.nih.gov/22031817/) | human clinical | The FSH/LH discriminator, p < 0.0001 against 47 other nCHH patients; apulsatile LH with preserved alpha-subunit pulses | strong |
| [32512561](https://pubmed.ncbi.nlm.nih.gov/32512561/) | model organism | Tac1/Tac2 double knockout. The redundancy hypothesis and its link to human reversal; the only direct LH pulse and surge measurements | strong |
| [22724017](https://pubmed.ncbi.nlm.nih.gov/22724017/) | human clinical | The comparator arm, 6 of 32 reversals in CHD7, FGFR1 and GNRHR patients, plus the testicular enlargement predictor | strong |
| [26194704](https://pubmed.ncbi.nlm.nih.gov/26194704/) | expert consensus | The 10-20% background reversal rate for CHH, the constitutional delay differential, and the case for timely pubertal induction | strong |
| [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) | review | 75-80% spermatogenesis induction in males; normal cumulative fertility in females | strong |
| [22253416](https://pubmed.ncbi.nlm.nih.gov/22253416/) | model organism | Tacr3-/- mice: smaller testes, lower FSH, abnormal cyclicity, subfertile but fertile females | moderate |
| [27094476](https://pubmed.ncbi.nlm.nih.gov/27094476/) | human clinical | Gene-by-gene prevalence in 603 nCHH patients: TAC3 1.0%, TACR3 2.6%, GNRHR 4.7% | moderate |
| [31615056](https://pubmed.ncbi.nlm.nih.gov/31615056/) | veterinary clinical | The feline p.(Val74Met) case and the 171-cat allele frequency survey | <i class="fa-solid fa-scale-balanced"></i> challenged here on position and frequency |
| [26207952](https://pubmed.ncbi.nlm.nih.gov/26207952/) | population genetics | Eight founder mutations across five GnRH deficiency genes including TACR3 W275X, allele ages 1925-5600 years | moderate |
| [20800582](https://pubmed.ncbi.nlm.nih.gov/20800582/) | review | KNDy circuit anatomy: co-expression of NKB, kisspeptin, dynorphin, NK3R and ER alpha, projecting to GnRH terminals in the median eminence | strong for steps 2-4 |
| [40101754](https://pubmed.ncbi.nlm.nih.gov/40101754/) | systematic review | ACMG/AMP reclassification of 1,001 variants in 775 CHH males; 29 of 93 genes unequivocally causal. A caution on pre-ACMG attributions | strong |
| [22766261](https://pubmed.ncbi.nlm.nih.gov/22766261/) | human clinical | 77% diagnostic yield in 22 multiplex nCHH families across GNRHR, TACR3, TAC3, KISS1R, KISS1 | moderate |
| [26680571](https://pubmed.ncbi.nlm.nih.gov/26680571/) | review | Testing strategy: GNRHR and TACR3 first in equivocal cases | moderate |
| [21292259](https://pubmed.ncbi.nlm.nih.gov/21292259/) | human clinical | <i class="fa-solid fa-circle-xmark"></i> Negative result: TAC3/TACR3 coding mutations do not underlie common constitutional delay in 146 Finnish subjects | moderate |
| [23955308](https://pubmed.ncbi.nlm.nih.gov/23955308/) | review | NKB pathway mutations give a more variable adult phenotype with paradoxical recovery, distinguishing the NKB arm from the kisspeptin arm | moderate |
| [41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/) | in vitro | First differentiation of KNDy neurons from mouse embryonic stem cells with confirmed kisspeptin secretion | emerging |
| [42935294](https://pubmed.ncbi.nlm.nih.gov/42935294/) | model organism | Senktide increases calcium event frequency in arcuate kisspeptin neurons, amplified after gonadectomy | moderate |
| [42309751](https://pubmed.ncbi.nlm.nih.gov/42309751/) | review | NKB stimulatory and dynorphin inhibitory within KNDy, generating rhythmic GnRH release | moderate |
| [27294210](https://pubmed.ncbi.nlm.nih.gov/27294210/) | model organism | <i class="fa-solid fa-scale-balanced"></i> Teleost NKB-related peptide suppresses GnRH I, Kiss2 and tac3 in tilapia, limiting fish as models |
| [20591981](https://pubmed.ncbi.nlm.nih.gov/20591981/) | human clinical | Adult-onset IHH shows no spontaneous reversal over 10.6 years | moderate |
| [36260530](https://pubmed.ncbi.nlm.nih.gov/36260530/) | model organism | <i class="fa-solid fa-scale-balanced"></i> Conditional kappa opioid receptor deletion in kisspeptin cells does not alter LH pulses, puberty or fertility, so step 3 stays marked as inferred |
| [42258023](https://pubmed.ncbi.nlm.nih.gov/42258023/) | clinical guideline | Testosterone for gynaecomastia restricted to men with proven hypogonadism; psychological support in adolescents | moderate |
| [42175648](https://pubmed.ncbi.nlm.nih.gov/42175648/) | clinical guideline | Updated Bardet-Biedl criteria, relevant to the syndromic differential | moderate |
| [28251550](https://pubmed.ncbi.nlm.nih.gov/28251550/) | review | Context on genetic and epigenetic control of pubertal timing | background |

### Supported hypotheses

<i class="fa-solid fa-circle-check"></i> **Pathogenic TAC3 missense alleles fall only on the convertase cleavage site or the amidated FxGLM message.** All reported pathogenic and likely pathogenic missense alleles are consistent, and the one over-frequent variant falls outside both positions and is excluded on independent frequency grounds.

<i class="fa-solid fa-circle-check"></i> **Reversal is more frequent in neurokinin B pathway disease than in other CHH genotypes.** 83.3% against 18.8%, OR 21.67, p = 1.5e-4, RR 4.44 (2.07-9.54).

<i class="fa-solid fa-circle-check"></i> **Permanent micropenis with reversible adult hypogonadism reflects a developmental window in which neurokinin B is obligatory.** Supported by the pairing of 93.8% micropenis with 83.3% reversal in the same cohort and mechanistically by the mouse double-knockout genetics.

<i class="fa-solid fa-circle-check"></i> **TAC3 disease occurs almost exclusively in consanguineous pedigrees.** Observed prevalence exceeds the outbred prediction by 27 to 67 fold, and first-cousin parentage raises risk 602-fold.

### Refuted or unsupported

<i class="fa-solid fa-circle-xmark"></i> **p.His83Arg is pathogenic.** Refuted on allele frequency 3.26e-4 with an observed homozygote, position in the address region, and a ClinVar trait of "delayed puberty" rather than frank hypogonadotropic hypogonadism.

<i class="fa-solid fa-circle-xmark"></i> **The feline p.(Val74Met) case is a confirmed natural model.** Not supported: fails a position test and a frequency test.

<i class="fa-solid fa-circle-xmark"></i> **The gnomAD loss-of-function burden predicts the observed TACR3 to TAC3 case ratio.** Not supported: 37 to 1 predicted against 19 to 1 or 2.6 to 1 observed.

<i class="fa-solid fa-circle-xmark"></i> **TAC3 variation underlies common constitutional delay of growth and puberty.** Refuted in 146 Finnish subjects.

<i class="fa-solid fa-circle-xmark"></i> **The Tac2 single knockout mouse models HH10.** Refuted: it is fertile.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> Sample size is the binding constraint. The entire human evidence base for TAC3 specifically is a handful of probands. Every reversal statistic, the FSH/LH ratio and the micropenis frequency pool TAC3 with TACR3 because TAC3-only numbers cannot support analysis. Confidence intervals are correspondingly wide: the TAC3 attributable fraction is 0.29% with a Wilson interval from 0.05% to 1.62%, a 32-fold range.

<i class="fa-solid fa-triangle-exclamation"></i> The reversal comparison is not randomised or matched, and reversal was assessed only in patients whose treatment was withdrawn, which plausibly selects for those already recovering.

<i class="fa-solid fa-triangle-exclamation"></i> Steps 2 and 3 of the causal chain are inferred. No patient has had hypothalamic NKB signalling measured, and the inference rests on rodent KNDy physiology. One mouse experiment challenges the completeness of the KNDy model: conditional deletion of the kappa opioid receptor from kisspeptin cells did not alter LH pulses, puberty or fertility ([PMID: 36260530](https://pubmed.ncbi.nlm.nih.gov/36260530/)).

<i class="fa-solid fa-triangle-exclamation"></i> The redundancy hypothesis has never been tested in patients. It predicts that non-reversing patients carry additional deficits in TAC1, TACR1, TACR2, KISS1 or KISS1R, and nobody has sequenced those genes in non-reversing TAC3 patients.

<i class="fa-solid fa-triangle-exclamation"></i> Only one TAC3 variant has a functional annotation. UniProt records markedly reduced activity for p.Met90Thr. p.Arg80Ser is classified on position reasoning, and p.Gly91Asp on computational prediction. No cell-based assay of mutant precursor processing and secretion has been published for any TAC3 allele.

<i class="fa-solid fa-triangle-exclamation"></i> No transcriptomic, proteomic, metabolomic or lipidomic dataset exists from a TAC3 patient, and no single-cell or spatial study of patient hypothalamus. Tissue inaccessibility and patient numbers make this unlikely to change. There is also no disease-specific quality-of-life measurement, so the burden of micropenis, infertility and delayed puberty in this genotype has never been quantified with an instrument.

<i class="fa-solid fa-circle-question"></i> Open questions: what determines whether an individual reverses, and why a minority do not; whether c.209-1G>C, at 1.17e-3 in African/African American samples with no observed homozygotes, causes disease in homozygotes or is a leaky splice variant; and what the true missense contribution is to the disease allele burden at the two pathogenic positions.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Cell-based reporter assay for TAC3 variants.** Express wild-type and mutant protachykinin-3 (p.Arg80Ser, p.Met90Thr, p.Gly91Asp, p.His83Arg, and feline p.Val74Met in the feline backbone) in a neuroendocrine cell line with prohormone convertase and PAM activity. Measure mature amidated neurokinin B in conditioned medium by immunoassay, then assay NK3R activation with a calcium or inositol phosphate reporter. Predicted outcome: p.Arg80Ser abolishes release; p.Met90Thr and p.Gly91Asp release peptide with little receptor activity; p.His83Arg and the feline variant are near wild-type. One experiment settles the classification rule, the p.Gly91Asp variant of uncertain significance, and the feline model question.

<i class="fa-solid fa-dna"></i> **2. Sequence the tachykinin and kisspeptin arms in non-reversing patients.** Genotype TAC1, TACR1, TACR2, KISS1 and KISS1R in TAC3 and TACR3 patients who did and did not reverse. The redundancy hypothesis predicts deficits concentrated in non-reversers. Even at the available sample sizes this is a direct test of the mechanism behind the disease's most distinctive clinical feature.

<i class="fa-solid fa-microscope"></i> **3. Model TAC3 variants in mESC-derived KNDy neurons.** The platform now exists ([PMID: 41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/)). Introducing a TAC3 null or a patient missense allele and measuring network calcium synchronisation would test steps 2 and 3 of the causal chain, which are the only inferred links.

<i class="fa-solid fa-pills"></i> **4. Acute NK3R agonist proof-of-concept.** Senktide activates arcuate kisspeptin neurons ([PMID: 42935294](https://pubmed.ncbi.nlm.nih.gov/42935294/)), and NK3R antagonists are licensed for the mirror indication. An acute LH response study in a TAC3 homozygote (receptor intact) against a TACR3 homozygote (receptor absent) would test the mechanism with a predicted dissociation. Feasibility is limited by patient numbers and would need an n-of-1 or small crossover design.

<i class="fa-solid fa-table"></i> **5. Curate the HPO annotation for OMIM:614839.** Add the 8 missing terms with frequency qualifiers (micropenis HP:0000054 very frequent at 94%; absence of secondary sex characteristics HP:0008187 very frequent), set onset of HP:0000054 and HP:0000028 to congenital (HP:0003577), demote HP:0000458 anosmia to occasional with a note that it derives from the disease name, and annotate CL:4023125 (KNDy neuron) as the affected cell type.

<i class="fa-solid fa-chart-column"></i> **6. Bound the missense allele burden.** Sum gnomAD frequencies at only the Lys79, Arg80, Phe85, Gly88, Leu89, Met90 and Gly91 codons to add a missense term to the carrier frequency estimate. This closes part of the 27 to 67 fold gap between predicted and observed prevalence by calculation rather than new data.

<i class="fa-solid fa-vial"></i> **7. Resolve the c.209-1G>C splice allele.** At 1.17e-3 in African/African American samples with no observed homozygotes, it is either an unascertained recessive disease allele or a leaky splice variant. A minigene splicing assay decides, and the answer changes carrier screening advice for that ancestry group.


## Artifacts

- [OpenScientist final report](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Hypogonadotropic_Hypogonadism_10_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 15 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 31 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013912` (5 mentions) - the report calls it "MONDO"; MONDO calls it **hypogonadotropic hypogonadism 10 with or without anosmia**
- `DOID:0090089` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **hypogonadotropic hypogonadism 10 with or without anosmia**
- `NCIT:C845` (1 mention) - the report calls it "Testosterone"; NCIT calls it **Streptozocin**
- `NCIT:C1281` (1 mention) - the report calls it "Gonadorelin, pulsatile GnRH"; NCIT calls it **Biohazardous Substance**
- `NCIT:C808` (1 mention) - the report calls it "Human chorionic gonadotropin"; NCIT calls it **Riboflavin**
- `NCIT:C2268` (1 mention) - the report calls it "Follitropin"; NCIT calls it **Glucagon**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000823` (2 mentions) - the report calls it "delayed puberty", "Delayed or absent puberty"; HP calls it **Delayed puberty**
- `HP:0040171` (1 mention) - the report calls it "Decreased serum testosterone"; HP calls it **Decreased serum testosterone concentration**, and lists "Decreased serum testosterone level" among its other names
- `HP:0030344` (1 mention) - the report calls it "Decreased circulating LH"; HP calls it **Decreased circulating luteinizing hormone level**
- `HP:0030341` (1 mention) - the report calls it "Decreased circulating FSH"; HP calls it **Decreased circulating follicle stimulating hormone concentration**, and lists "Decreased circulating follicle stimulating hormone level" among its other names
- `NCIT:C2295` (1 mention) - the report calls it "Estradiol with progestin"; NCIT calls it **Estradiol**
- `NCBITaxon:10090` (2 mentions) - the report calls it "Mouse", "Mouse receptor"; NCBITaxon calls it **Mus musculus**, and lists "mouse" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0008187` - called "absence of secondary sex characteristics", "Absence of secondary sex characteristics"
- `HP:0000823` - called "delayed puberty", "Delayed or absent puberty"
- `HP:0000028` - called "cryptorchidism", "Cryptorchidism"
- `HP:0008734` - called "decreased testicular size", "Decreased testicular size"
- `HP:0000789` - called "infertility", "Infertility"
- `HP:0002750` - called "delayed skeletal maturation", "Delayed skeletal maturation"
- `HP:0004349` - called "reduced bone mineral density", "Reduced bone mineral density"
- `HP:0001256` - called "mild intellectual disability", "Mild intellectual disability"
- `HP:0000458` - called "anosmia", "Anosmia"
- `NCBITaxon:10090` - called "Mouse", "Mouse receptor"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `ORPHA`, `MGI`, `RGD`.