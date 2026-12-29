---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T06:03:52.353464'
end_time: '2026-12-07T06:55:12.958635'
duration_seconds: 3080.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 12 With or Without Anosmia
  mondo_id: MONDO:0013914
  category: Mendelian
  causal_genes: GNRH1
  omim_id: OMIM:227200, OMIM:614841
  synonyms: eunuchoidism, familial hypogonadotropic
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
provider_job_id: fe45e571-1963-4901-a16c-6a61f767ea3b
provider_job_url: https://www.openscientist.io/job/fe45e571-1963-4901-a16c-6a61f767ea3b
run_metadata:
  job_id: fe45e571-1963-4901-a16c-6a61f767ea3b
citation_count: 22
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 19
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:20194706
  relevance_assessed: 42
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: DOID:0090072
    reported_labels:
    - DOID
    ontology_label: hypogonadotropic hypogonadism 12 with or without anosmia
  - term_id: ORDO:174590
    reported_labels:
    - congenital hypogonadotropic hypogonadism, roughly 1 in 10,000 to 1 in 86,000,
      male excess
    ontology_label: CC BY 4.0
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  - GARD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 12 With or Without Anosmia
- **MONDO ID:** MONDO:0013914 (if available)
- **Causal gene(s):** GNRH1
- **OMIM:** OMIM:227200, OMIM:614841
- **Synonyms:** eunuchoidism, familial hypogonadotropic
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 12 With or Without Anosmia** covering all of the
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

# Hypogonadotropic hypogonadism 12 with or without anosmia (MONDO:0013914, GNRH1)

A disease knowledge base entry assembled from ClinVar, gnomAD v4, HPO, Gene Ontology, UniProt, the Alliance of Genome Resources, EBI OLS4, ClinicalTrials.gov and 42 primary publications.

---

## Summary

**Hypogonadotropic hypogonadism 12 with or without anosmia** is an autosomal recessive isolated congenital hypogonadotropic hypogonadism (CHH) caused by biallelic loss-of-function variants in **GNRH1** (HGNC:4419, NCBI Gene 2796, Ensembl ENSG00000147437, chromosome 8p21.2, GRCh38 chr8:25,419,258-25,424,654). GNRH1 encodes prepro-gonadotropin-releasing hormone (progonadoliberin-1, UniProt P01148), a 92-residue precursor cleaved to the GnRH decapeptide pGlu-His-Trp-Ser-Tyr-Gly-Leu-Arg-Pro-Gly-NH<sub>2</sub> (residues 24-33) plus the GnRH-associated peptide (GAP, residues 37-92). Loss of the decapeptide removes the single obligatory hypothalamic signal for reproduction. Everything downstream of it, the gonadotrope, the pituitary and the gonad, is structurally and functionally normal, which is why pulsatile GnRH restores the entire axis ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)).

Five quantitative results define this entry. **(1)** GNRH1 is unconstrained for loss of function in gnomAD v4 (9 observed pLoF alleles against 13.63 expected, o/e 0.66, LOEUF 1.15, pLI 0.0067, zero homozygotes among roughly 800,000 samples), the population-genetic signature of a recessive disease with healthy carriers. **(2)** The functional unit lost is the decapeptide, not the gene: 8 of 9 curated pathogenic alleles destroy codons at or before 33 (88.9% against 35.9% expected, binomial p = 0.0017), while the 38 positionally mappable gnomAD pLoF alleles are unbiased (28.9%, p = 0.40); Fisher exact OR 19.6, p = 0.002. Twenty-seven truncations confined to GAP circulate at cumulative allele frequency 2.785e-5 with no disease report. **(3)** Consanguinity, not allele frequency, determines where cases appear: with q = 1.050e-4 the expected biallelic genotype frequency rises from 1.10e-8 (1 in 90.7 million) under random mating to 6.57e-6 (1 in 152,141) for first-cousin offspring, a 596-fold multiplication. **(4)** The lesion is pure ligand deficiency: all 10 reported biallelic probands had normal pituitary MRI, low or normal prolactin and no extra-reproductive phenotype ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/)). **(5)** The anosmia in the disease name is not a GNRH1 phenotype.

That last point is the correction this entry most needs. HPO annotates HP:0000458 Anosmia at the "Frequent" band (HP:0040282, 30-79%) for OMIM:614841. Among published GNRH1 biallelic probands with documented olfaction the count is **0 of 11** anosmic, exact 95% binomial confidence interval 0.000 to 0.285, which excludes the entire band; P(0/11) = 1.98e-2 even against the band's 30% lower bound and 3.50e-8 against its 79% upper bound. Three independent non-clinical lines agree: 0 of 52 curated mouse Gnrh1 phenotype statements involve olfaction, 0 of 23 GNRH1 GO annotations refer to olfaction, neuronal migration or axon guidance, and neither the MONDO:0013914 definition nor any of its five synonyms mentions anosmia. "With or without anosmia" is a formula applied across the serially numbered OMIM HH series because that series mixes Kallmann-syndrome genes with normosmic genes under one numbering scheme. The mechanism explains the dissociation: GnRH neurons are born in the olfactory placode and finish migrating into the hypothalamus before GNRH1 expression is required, so a ligand-synthesis defect leaves the olfactory system untouched.

---

## Key findings

### Finding 1: GNRH1 is unconstrained for loss of function, which fixes the genetic model

gnomAD v4 gives GNRH1 an observed-to-expected pLoF ratio of 0.66 with a 90% confidence interval of 0.40-1.15 that crosses 1.0, LOEUF 1.15, pLI 0.0067 and LoF z 1.06. Missense variation is entirely unconstrained (observed 116 against expected 110.8, o/e 1.05, missense z −0.21). Across the gene, 58 predicted loss-of-function alleles reach a cumulative frequency of 1.050e-4 with zero homozygotes.

| Constraint metric | Value | Reading |
|---|---|---|
| Observed pLoF | 9 | |
| Expected pLoF | 13.63 | |
| o/e (LoF) | 0.66 (90% CI 0.40-1.15) | CI crosses 1.0 |
| **LOEUF** | **1.15** | unconstrained |
| **pLI** | **0.0067** | not haploinsufficient |
| LoF z | 1.06 | |
| Observed missense | 116 | |
| Expected missense | 110.8 | |
| o/e (missense) | 1.05 | entirely unconstrained |
| Missense z | −0.21 | |

{{figure:plot_2.png|caption=gnomAD v4 constraint for GNRH1. Observed loss-of-function alleles fall within the expected range (LOEUF 1.15, pLI 0.0067), and missense variation is unconstrained. The 58 pLoF alleles reach a cumulative frequency of 1.05e-4 with no homozygote observed.}}

The most frequent individual pLoF alleles are p.Leu30CysfsTer12 (AC 32 of 1,460,040, AF 2.2e-5), p.Cys21LeufsTer23 (AF 1.6e-5) and p.Arg73Ter (AF 1.1e-5).

<i class="fa-circle-check"></i> A pLI near zero with LOEUF crossing 1.0 means heterozygous GNRH1 null alleles circulate without selection against them, which is what a recessive disorder with healthy carriers predicts, and what the index pedigree showed: "Their unaffected parents and a sibling who was tested were heterozygous" ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)). One functional allele supplies enough decapeptide for normal puberty and fertility. The absence of any homozygous pLoF individual in gnomAD is consistent with biallelic loss being reproductively penetrant, which the clinical series confirms: all 10 biallelic probands had "severe reproductive phenotype, low gonadotropin levels, low/normal prolactin, normal pituitary imaging, and no extra-reproductive phenotype" ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/)).

### Finding 2: every pathogenic or likely pathogenic sequence variant is a truncating indel

Of the 144 ClinVar records overlapping GNRH1, **85 are large 8p21.2 copy-number variants** with non-specific trait labels ("See cases", "not provided"); these are locus-overlapping CNVs ascertained for other indications and should not populate the variant table. Of the **59 sequence-level records**, 9 reach Pathogenic (6) or Likely pathogenic (3), and all 9 are insertions, duplications, deletions or complex rearrangements. Twenty-four are VUS and predominantly missense (p.Lys2Glu, p.Cys17Arg, p.Val18Met, p.Gly29Glu, p.Ile48Thr, p.Glu86Gly) plus the in-frame p.Leu8del; 9 are Likely benign, 7 Benign and 6 have conflicting interpretations. Sixteen records carry the trait label "Hypogonadotropic hypogonadism 12 with or without anosmia", confirming the MONDO mapping.

{{figure:plot_1.png|caption=ClinVar GNRH1 records, split into 85 locus-overlapping 8p21.2 copy-number variants with non-specific trait labels and 59 sequence-level variants. Among the sequence variants, all 9 Pathogenic or Likely pathogenic calls are insertions, duplications or deletions; the 24 VUS are predominantly missense.}}

| Variant (cDNA) | Protein | Class | Classification |
|---|---|---|---|
| c.18_19insA | p.Leu7fs | frameshift | Pathogenic (index family, [PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)) |
| c.18dup | p.Leu7fs | frameshift | Pathogenic |
| c.60dup | p.Cys21fs | frameshift | Pathogenic |
| c.87del | p.Leu30fs | frameshift | Likely pathogenic |
| c.178_179insCT | p.Arg60fs | frameshift | Likely pathogenic |

**No missense allele in GNRH1 reaches Pathogenic or Likely pathogenic in ClinVar.** The published allele spectrum matches: "Of seven biallelic variants reported, three were frameshift, two were splice-site, and two were missense mutations" ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/)). Additional literature alleles not all present in ClinVar as P/LP include c.1A>G p.Met1Val and c.85G>T p.Gly29Ter in compound heterozygosity in a 15-year-old male with normosmic IHH ([PMID: 37798680](https://pubmed.ncbi.nlm.nih.gov/37798680/)), and a novel homozygous splice-site variant in a Brazilian CHH cohort ([PMID: 31200363](https://pubmed.ncbi.nlm.nih.gov/31200363/)).

<i class="fa-triangle-exclamation"></i> Both patient-reported codon-31 missense alleles are present in gnomAD (p.Arg31His AF 5.58e-6, AC 9; p.Arg31Cys AF 6.85e-7, AC 1) with no homozygotes. Their presence at these frequencies argues for reduced penetrance rather than dominance, consistent with the conclusion that the heterozygous GNRH1 allele "is not certain to be dominant or, at least, exhibits incomplete penetrance and variable expressivity" ([PMID: 37372384](https://pubmed.ncbi.nlm.nih.gov/37372384/)).

### Finding 3: consanguinity multiplies the expected genotype frequency 150- to 1,200-fold

Applying P(affected) = q²(1 − F) + qF with the gnomAD cumulative pLoF frequency q = 1.050e-4:

| Parental relationship | F | P(biallelic genotype) | 1 in N | Fold increase over outbred |
|---|---|---|---|---|
| Unrelated | 0 | 1.103e-8 | 90,700,000 | 1x |
| Second cousins | 1/64 | 1.651e-6 | 606,000 | 150x |
| First cousins once removed | 1/32 | 3.292e-6 | 304,000 | 299x |
| **First cousins** | **1/16** | **6.573e-6** | **152,141** | **596x** |
| Double first cousins or uncle-niece | 1/8 | 1.313e-5 | 76,100 | 1,191x |

{{figure:plot_3.png|caption=Identity of the GNRH1 pathogenic alleles in ClinVar, with the inbreeding model of expected biallelic pLoF genotype frequency. First-cousin parentage multiplies the expected frequency 596-fold relative to random mating.}}

Under random mating, fewer than 100 living biallelic GNRH1 null individuals would be expected worldwide, which matches the published tally of roughly 10-21 probands. The carrier frequency of a pLoF allele of any position is about 1 in 4,760. GNRH1 accounts for 1.4% of normosmic CHH probands in a systematic review, where "the affected genes were FGFR1:6.4%, GNRHR:4.3%, PROKR2:3.6%, TACR3:1.8%, CHD7:1.6%, KISS1R:1.4%, GNRH1:1.4% and others (PROK2, SOX3, SOX10, SOX11, IL17RD, IGSF10, TAC3, ANOS1, oligogenic): < 1% each" ([PMID: 35133534](https://pubmed.ncbi.nlm.nih.gov/35133534/)). That small share follows from the arithmetic above: the alleles are not especially rare, but two independent nulls rarely meet outside a consanguineous pedigree. The index p.Arg31His case shows the predicted pattern exactly: "The patient is an index case from a consanguineous family, presenting with severe CHH and his parents presenting with late puberty and normal fertility" ([PMID: 32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/)). Reported probands are enriched in Turkish, Indian and Middle Eastern pedigrees, which reflects background consanguinity rather than an elevated allele frequency in those populations.

### Finding 4: the decapeptide is the functional unit, not the gene

<i class="fa-circle-check"></i> This is the most useful new result for variant interpretation.

{{figure:plot_4.png|caption=Positional analysis of GNRH1 disease alleles against gnomAD v4 pLoF alleles along the 92-residue prepro-GnRH precursor. Eight of nine curated disease alleles fall at or before codon 33, the end of the decapeptide, while gnomAD pLoF alleles are distributed as expected by chance. Twenty-seven gnomAD alleles truncate only the GnRH-associated peptide.}}

| Allele set | At or before codon 33 | After codon 33 | Proportion | Test |
|---|---|---|---|---|
| Curated disease alleles | 8 | 1 | 88.9% | one-sided binomial p = 0.0017 against 35.9% expected |
| gnomAD v4 pLoF (positionally mappable) | 11 | 27 | 28.9% | binomial p = 0.40, consistent with chance |
| Disease vs gnomAD | | | | **Fisher exact OR 19.6, p = 0.002** |

The nine curated disease alleles are p.Met1Val, p.Leu7fs (c.18dup), p.Cys21fs (c.60dup), p.Glu24Leu, p.Gly29fs (c.87del), p.Gly29Ter, p.Arg31His, p.Arg31Cys and p.Arg60fs. Only p.Arg60fs falls outside the decapeptide-destroying window.

The 27 gnomAD alleles that truncate after codon 33 remove only GAP while leaving the decapeptide intact. They reach a cumulative allele frequency of 2.785e-5, led by p.Arg73Ter (AC 17, AF 1.1e-5), p.Lys76GlufsTer9 and p.Gln89Ter, and **none has ever been reported as a cause of hypogonadotropic hypogonadism**. Decapeptide-destroying pLoF alleles reach cumulative AF 5.964e-5, a carrier frequency of about **1 in 8,383**, led by p.Leu30CysfsTer12 (AC 32) and p.Cys21LeufsTer23.

The mechanism is demonstrated directly for the index allele: "This mutation results in an aberrant peptide lacking the conserved GnRH decapeptide sequence, as shown by the absence of immunoreactive GnRH when expressed in vitro" ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)). The same positional clustering was observed clinically: "Both mutations in these families are located in the region encoding the decapeptide and in the loci where the mutations have been described before. Therefore, these areas can be considered as mutational hot spots, indicating priority for routine diagnostic gene mutation analysis" ([PMID: 26595427](https://pubmed.ncbi.nlm.nih.gov/26595427/)). The allele-class distribution matches: "Most are frameshift in nature but the one reported here causes an amino acid change in the Gonadotropin-releasing hormone (GnRH) decapeptide" ([PMID: 32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/)).

The codon-31 missense alleles alter Arg8 of the mature decapeptide, the residue that contacts the GnRH receptor binding pocket. They are expected to reduce receptor binding while leaving peptide synthesis intact, which fits their milder and incompletely penetrant phenotypes. <i class="fa-circle-question"></i> That interpretation is structural inference plus clinical observation; no binding assay has been published for either allele.

<i class="fa-triangle-exclamation"></i> **One caveat limits the inference.** Several reported disease alleles were found by targeted screening of the decapeptide-encoding region, so ascertainment contributes to the clustering in the disease arm. The gnomAD arm is unascertained and carries the weight of the comparison: 27 GAP-only truncations circulating at AF 2.785e-5 with no disease report is a clean negative observation regardless of how the disease alleles were found.

### Finding 5: HH12 is a pure ligand-deficiency state

Every feature of the patient is downstream of one absent molecule, and every structure downstream is normal. All 10 biallelic probands had normal pituitary MRI, low or normal prolactin and no extra-reproductive phenotype ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/)). "No nonreproductive disorder is noted" in the p.Arg31His homozygote ([PMID: 32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/)). The index siblings' phenotype reversed completely on treatment: "This isolated autosomal recessive GnRH deficiency, reversed by pulsatile GnRH administration, shows the pivotal role of GnRH in human reproduction" ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)). One proband in the Patil series achieved fertility with gonadotropin therapy.

The same logic operates one step upstream in TAC3/TACR3 disease, where "pulsatile GnRH administration normalized circulating sex ste" ([PMID: 20194706](https://pubmed.ncbi.nlm.nih.gov/20194706/)): when the defect sits above the gonadotrope, replacing GnRH restores everything below it. This is the human proof that GnRH is the single obligatory hypothalamic signal for reproduction, and it sets the therapeutic hierarchy. It also separates HH12 from GNRHR-related disease (HH7) and from pituitary defects, in which exogenous GnRH cannot restore gonadotropin secretion.

### Finding 6: the anosmia annotation is contradicted by every available source

<i class="fa-circle-xmark"></i> **HP:0000458 at the "Frequent" band (HP:0040282, 30-79%) for OMIM:614841 is not supported.**

{{figure:plot_5.png|caption=Test of the HPO annotation "Anosmia, Frequent" for HH12 against published GNRH1 probands. Zero of eleven probands with documented olfaction were anosmic; the exact 95% binomial confidence interval (0.000-0.285) excludes the entire 30-79% frequency band.}}

Counting published GNRH1 biallelic probands with explicitly documented olfaction gives **0 of 11** anosmic: Bouligand 2009 n = 2 ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)); Mengen 2016 n = 3 ([PMID: 26595427](https://pubmed.ncbi.nlm.nih.gov/26595427/)); Brachet 2020 n = 1 ([PMID: 32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/)); Tian 2023 n = 1 ([PMID: 37798680](https://pubmed.ncbi.nlm.nih.gov/37798680/)); Patil 2022 own cohort n = 2 and regional cohort n = 2 ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/), [PMID: 35133534](https://pubmed.ncbi.nlm.nih.gov/35133534/)).

| Test | Value |
|---|---|
| P(0 of 11 anosmic) at the 30% lower bound | 1.98e-2 |
| P(0 of 11) at 50% | 4.88e-4 |
| P(0 of 11) at the 79% upper bound | 3.50e-8 |
| Exact 95% binomial CI for the true frequency | 0.000 to 0.285 |

The confidence interval excludes the entire "Frequent" band. GNRH1 is also the only one of ten comparator CHH gene-diseases whose anosmia annotation carries that band: KISS1R and TACR3 carry "Occasional", KISS1 carries 0 of 4, FGFR1 carries 2 of 8 for anosmia and 1 of 4 for HP:0032466 aplasia of the olfactory bulb, PROKR2 carries 1 of 4 anosmia and 1 of 1 olfactory bulb aplasia, and ANOS1 carries anosmia plus HP:0001341 olfactory lobe agenesis with no frequency attached. The gene with the weakest biological claim to anosmia carries the strongest annotation, which is the signature of an annotation inherited from the disease label.

Three independent non-clinical lines agree. Zero of 52 curated mouse Gnrh1 phenotype statements mention olfaction, smell, odour, nose or vomeronasal structures. Zero of 23 GNRH1 GO annotations refer to olfaction, neuronal migration, axon guidance or neurodevelopment. Neither the MONDO:0013914 curated definition ("A hypogonadotropic hypogonadism that has material basis in homozygous mutation in the GNRH1 gene on chromosome 8p21") nor any of its five synonyms mentions anosmia.

The mechanism explains the dissociation. GnRH neurons are born in the olfactory placode and migrate along the terminal and vomeronasal nerve into the hypothalamus. Kallmann genes act on that shared placodal and axonal program, so olfactory and endocrine defects travel together: CHD7 mutations "disrupt the targeting of olfactory axons and the migration of GnRH-synthesizing neurons during embryonic development, resulting in congenital idiopathic hypogonadotropic hypogonadism (IHH) and anosmia (or hyposmia), two features that define human Kallmann syndrome" ([PMID: 29152903](https://pubmed.ncbi.nlm.nih.gov/29152903/)). GNRH1 acts after migration is complete, at the step of making the peptide, and the zebrafish work states its consequence without any olfactory component: "Previous research in mice and humans has demonstrated that Gnrh/GNRH null mutations result in hypogonadotropic hypogonadism and infertility" ([PMID: 27355207](https://pubmed.ncbi.nlm.nih.gov/27355207/)).

<i class="fa-arrow-right"></i> **Recommendation:** classify HH12 as normosmic isolated GnRH deficiency and reclassify HP:0000458 from "Frequent" to Excluded or Very rare, with the counts attached. The denominator is 11 and olfaction was assessed by history rather than by UPSIT or Sniffin' Sticks in most reports, which is why the recommendation is reclassification with evidence rather than silent deletion.

### Finding 7: the mouse recapitulates 77% of the human phenotype, and zebrafish bounds the claim

Alliance of Genome Resources stringent orthology for HGNC:4419 returns exactly four orthologs: *Mus musculus* Gnrh1 (MGI:95789, NCBITaxon:10090), *Rattus norvegicus* Gnrh1 (RGD:2720, NCBITaxon:10116), *Xenopus laevis* gnrh1.L (Xenbase:XB-GENE-6500232, NCBITaxon:8355) and *Xenopus tropicalis* gnrh1 (Xenbase:XB-GENE-960286, NCBITaxon:8364).

{{figure:plot_6.png|caption=Human HH12 HPO terms mapped against the 52 curated mouse Gnrh1 (MGI:95789) phenotype statements. Ten of thirteen reproductive and endocrine terms have a direct mouse correlate; none of the 52 mouse annotations involves olfaction, smell, nose or vomeronasal structures.}}

Mouse Gnrh1 carries **52 distinct curated MP phenotype statements**: small testis, small penis, cryptorchism, absent Leydig cells, arrest of male meiosis, small seminal vesicle, male infertility, small ovary, impaired ovarian folliculogenesis, small uterus, delayed vaginal opening, female infertility, decreased LH and decreased FSH. **Ten of 13 human HPO terms have a direct mouse correlate (77%).** The three without are HP:0002555 absent pubic hair (no anatomical correlate exists in the mouse), HP:0008214 decreased circulating estradiol (mouse records come from transgenic rescue lines, an ascertainment gap) and HP:0000458 anosmia (0 of 52, the correct biology).

The *hpg* mouse arose spontaneously and carries "a deletional mutation of at least 33.5 kilobases encompassing the distal half of the gene for the common biosynthetic precursor of gonadotropin-releasing hormone (GnRH) and GnRH-associated peptide (GAP)"; the locus is "transcriptionally active as revealed by in situ hybridization histochemistry of hpg hypothalamic tissue sections, but immunocytochemical analysis failed to show the presence of antigen corresponding to any part of the precursor protein" ([PMID: 3024317](https://pubmed.ncbi.nlm.nih.gov/3024317/)). That is the same molecular endpoint as a human N-terminal frameshift: transcript present, peptide absent.

<i class="fa-lightbulb"></i> Mouse phenotypes beyond the human HPO set are testable predictions for untreated or late-treated patients: decreased bone mineral density, decreased bone mineral content, increased total body fat, obesity, decreased lean body mass, decreased grip strength and thin skin. None has been measured in a GNRH1 patient series.

<i class="fa-scale-balanced"></i> **The mechanism is not conserved across all vertebrates.** TALEN knockout of the hypophysiotropic gnrh3 in zebrafish produced fertile adults: "The gnrh3-/- zebrafish are fertile, displaying normal gametogenesis and reproductive performance in males and females" ([PMID: 27355207](https://pubmed.ncbi.nlm.nih.gov/27355207/)). A compensatory mechanism operates in teleosts that mammals lack, so comparative claims about GnRH ligand loss should be restricted to mammals. The receptor-side mouse comparator sets the step immediately downstream: "Gonadotrope-specific Gα q/11 knockouts exhibit hypogonadotropic hypogonadism and infertility, akin to the phenotypes seen in GnRH- or GnRHR-deficient mice" ([PMID: 34864945](https://pubmed.ncbi.nlm.nih.gov/34864945/)).

### Finding 8: the GO scaffold describes one secretory itinerary and nothing else

UniProt P01148 carries 23 GO annotations.

**Molecular function (3):** GO:0005183 gonadotropin hormone-releasing hormone activity (IBA), GO:0031530 gonadotropin-releasing hormone receptor binding (IBA), GO:0005179 hormone activity (TAS).

**Cellular component (7):** GO:0098556 cytoplasmic side of rough endoplasmic reticulum membrane, GO:0005798 Golgi-associated vesicle, GO:1990008 neurosecretory vesicle, GO:0043204 perikaryon, GO:0030425 dendrite, GO:0043679 axon terminus, GO:0005576 extracellular region.

**Biological process (13):** GO:0007267 cell-cell signaling (TAS), GO:0007165 signal transduction (TAS), GO:0023051 regulation of signaling (IBA), GO:0030238 male sex determination, GO:0044849 estrous cycle, GO:0007565 female pregnancy, GO:0033574 response to testosterone, GO:1990637 response to prolactin, GO:0034695 response to prostaglandin E, GO:0032496 response to lipopolysaccharide, GO:0035864 response to potassium ion, GO:0043066 negative regulation of apoptotic process, GO:0033087 negative regulation of immature T cell proliferation.

<i class="fa-lightbulb"></i> The cellular-component set reads as a single itinerary: rough ER membrane, Golgi-associated vesicle, neurosecretory vesicle, perikaryon, dendrite, axon terminus, extracellular region. That is the biosynthesis-and-release route of a secreted neuropeptide, and it is exactly the route a frameshift in a 92-residue precursor interrupts. The molecular-function set is two informative lines long and both are about engaging one receptor, which is what "The GnRH receptor (GnRHR) is a G protein-coupled receptor that canonically activates Gα q/11-dependent signaling on ligand binding" ([PMID: 34864945](https://pubmed.ncbi.nlm.nih.gov/34864945/)) describes from the receptor side. The complete absence of migration, guidance or olfactory terms in a gene with 23 curated annotations is independent support for Finding 6.

<i class="fa-triangle-exclamation"></i> Only 5 of the 23 annotations rest on TAS or IBA evidence; the other 18 are IEA or ISS. The two non-reproductive biological-process terms (GO:0043066, GO:0033087) have electronic support only and should be flagged as low-confidence.

### Finding 9: treatment is fully developed but gene-agnostic

ClinicalTrials.gov API v2 returns **87 studies** across the queries "congenital hypogonadotropic hypogonadism", "Kallmann syndrome", "pulsatile GnRH hypogonadism" and "GNRH1". **None is restricted to GNRH1 genotype**; all enrol by clinical phenotype.

| Trial | Phase and status | Intervention |
|---|---|---|
| NCT01976728 | phase 3, completed | LutrePulse, gonadorelin acetate 10 µg per pulse subcutaneous |
| NCT01403532 | phase 4, completed | sequential hCG and hMG |
| NCT02871986 | interventional | transdermal oestradiol patch for female pubertal induction |
| NCT00383656 | phase 2 | pulsatile GnRH in anovulatory infertility |
| NCT04648969, NCT05896293 | phase 2 (NCT05896293 recruiting) | kisspeptin analogues, mechanistically excluded in HH12 |
| NCT00914823, NCT01438034, NCT01438073 | kisspeptin programme | mechanistically excluded in HH12 |
| NCT00494169, NCT01601171, NCT00392756, NCT01511588 | natural history and genetics | would accept a GNRH1 proband |
| NCT01914172, NCT02356172 | health needs; psychological outcomes (terminated) | CHH-level patient-reported outcomes |

Reversal, meaning sustained HPG axis activation after treatment is stopped, occurs in "approximately 10% of male individuals with CHH" ([PMID: 41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/)) and is genotype-dependent: "Pathogenic variants in GNRHR favor reversal while ANOS1 variants virtually exclude HPG axis recovery" ([PMID: 41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/)). The largest cohort assembled "87 male patients with CHH reversal and 108 without CHH reversal" across six international referral centres, with latent class mixture modelling identifying two classes, 75 (86%) in class 1 and 12 (14%) in class 2 ([PMID: 38437850](https://pubmed.ncbi.nlm.nih.gov/38437850/)). **No reversal has been reported in any GNRH1 biallelic proband.** The gradient tracks residual signalling capacity: a hypomorphic receptor can still respond to a maturing GnRH drive, whereas a null ligand cannot. <i class="fa-triangle-exclamation"></i> That cohort of 195 men contains no GNRH1 case at all, so the defensible statement is "no reversal reported" rather than "reversal excluded".

### Finding 10: the identifier set is unambiguous and the disease name is not

MONDO:0013914 carries the label "hypogonadotropic hypogonadism 12 with or without anosmia" and the definition "A hypogonadotropic hypogonadism that has material basis in homozygous mutation in the GNRH1 gene on chromosome 8p21."

| Resource | Identifier |
|---|---|
| OMIM | 227200 and 614841 (both map to MONDO:0013914) |
| DOID | DOID:0090072 |
| MeSH | C535764, a supplementary concept only; "Anosmic Idiopathic Hypogonadotropic Hypogonadism" (T841818) is a separate term |
| UMLS | C1856897 |
| MedGen | 347328 |
| GARD | GARD:0000276 |
| Orphanet | ORDO:238666 and ORDO:174590, with no GNRH1-specific entry |
| ICD-10 / ICD-11 | E23.0 / 5A61.2, neither GNRH1-specific |

Synonyms: FIGD, HH12, "eunuchoidism familial hypogonadotropic", "familial hypogonadotropic eunuchoidism", "gonadotropin deficiency familial idiopathic". Parent terms: MONDO:0016553 isolated congenital hypogonadotropic hypogonadism → MONDO:0015770 congenital hypogonadotropic hypogonadism → MONDO:0018555 hypogonadotropic hypogonadism.

<i class="fa-triangle-exclamation"></i> Neither the curated definition nor any of the five synonyms mentions anosmia, and no Orphanet entry is specific to the GNRH1 subtype, so prevalence must be inherited from ORDO:174590 (congenital hypogonadotropic hypogonadism, roughly 1 in 10,000 to 1 in 86,000, male excess) and apportioned by the 1.4% gene share.

---

## Mechanistic model

### The causal chain

Each step names what it causes next. Steps are flagged **demonstrated** where direct evidence exists and **inferred** where the link is reasoned from established physiology.

**1.** A biallelic loss-of-function variant in **GNRH1**, usually inherited from consanguineous carrier parents, **leads to** translation of a truncated or non-functional prepro-GnRH precursor from both alleles. *Demonstrated, human genetics: [PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/), [PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/), [PMID: 37798680](https://pubmed.ncbi.nlm.nih.gov/37798680/).*

**2.** The truncated precursor lacks the decapeptide encoded by codons 24-33, which **results in** no immunoreactive GnRH being produced by the hypothalamic GnRH neuron (CL:0011111). *Demonstrated in vitro ([PMID: 19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/)) and in the mouse, where the hpg locus is transcribed but no precursor antigen is detectable ([PMID: 3024317](https://pubmed.ncbi.nlm.nih.gov/3024317/)).*

> **Branch 2a.** A frameshift or nonsense variant at or after codon 34 destroys only GAP and leaves the decapeptide intact, which **leads to** no reproductive phenotype. *Demonstrated by population data: 27 GAP-only truncating alleles in gnomAD at cumulative AF 2.785e-5, none reported as disease-causing.*
>
> **Branch 2b.** A missense variant at codon 31 alters Arg8 of the mature decapeptide, the receptor contact residue, which **leads to** a peptide that is secreted but binds with reduced affinity, producing a phenotype ranging from severe CHH in homozygotes to self-limited delayed puberty in heterozygous relatives. *Inferred from allele position plus clinical observation ([PMID: 32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/), [PMID: 37372384](https://pubmed.ncbi.nlm.nih.gov/37372384/)).*

**3.** Absence of the decapeptide from neurosecretory vesicles (GO:1990008) along the route rough ER membrane → Golgi-associated vesicle → perikaryon → axon terminus → extracellular region **results in** no GnRH reaching hypophyseal portal blood at the median eminence (UBERON:0002197). *Inferred from the GO cellular-component set and the absence of precursor antigen; human portal-blood measurement is not feasible.*

**4.** Unoccupied GnRH receptors on pituitary gonadotropes (CL:0000437) in the adenohypophysis (UBERON:0002196) **result in** no activation of Gα<sub>q/11</sub>, phospholipase C, IP<sub>3</sub> and DAG, protein kinase C or ERK1/2 MAPK signalling. *Demonstrated in model organism and in vitro ([PMID: 34864945](https://pubmed.ncbi.nlm.nih.gov/34864945/), [PMID: 16687288](https://pubmed.ncbi.nlm.nih.gov/16687288/)).*

**5.** Loss of gonadotrope signalling **results in** failure to transcribe CGA, LHB and FSHB and to secrete LH (CHEBI:81568) and FSH (CHEBI:81569), which **leads to** low or undetectable serum gonadotropins (HP:0011969, HP:0011962). *Demonstrated in humans ([PMID: 34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/)); the pulse-frequency dependence of differential subunit transcription is established in vitro ([PMID: 24056171](https://pubmed.ncbi.nlm.nih.gov/24056171/), [PMID: 29102564](https://pubmed.ncbi.nlm.nih.gov/29102564/)).*

> **Why pulsatility matters.** The mammalian GnRH receptor lacks the C-terminal tail that mediates homologous desensitisation in other GPCRs, so it does not desensitise and internalises poorly ([PMID: 20067899](https://pubmed.ncbi.nlm.nih.gov/20067899/)). The gonadotrope reads a pulse-frequency code, which is why replacement must be pulsatile and why continuous GnRH agonist exposure suppresses the axis instead.

**6.** Absent LH **leads to** no stimulation of Leydig cells (CL:0000178) or theca and granulosa cells (CL:0000501), which **results in** low testosterone (CHEBI:17347, HP:0008191) and low estradiol (CHEBI:23965, HP:0008214).

**7.** Absent FSH with absent intratesticular testosterone **leads to** no Sertoli cell (CL:0000216) support of spermatogenesis and no follicular recruitment, which **results in** abnormal spermatogenesis (HP:0008669), anovulation and infertility.

> **Branch 7a, fetal and neonatal (males).** Absent gonadotropin drive during fetal life and minipuberty **leads to** micropenis (HP:0000040) and cryptorchidism (HP:0000028). Both are more prevalent with GNRH1 variants, though the "red flags" were present in under 30% of CHH males overall ([PMID: 40101754](https://pubmed.ncbi.nlm.nih.gov/40101754/)).
>
> **Branch 7b, pubertal.** Absent sex steroids **lead to** absent or arrested puberty (HP:0000823), primary amenorrhoea (HP:0000786) and absent pubic hair (HP:0002555).
>
> **Branch 7c, skeletal and metabolic (delayed).** Prolonged sex steroid deficiency **leads to** reduced bone mineral density and altered body composition. *Demonstrated in the mouse; inferred for untreated human patients.*

**8. Blocked branch.** <i class="fa-circle-xmark"></i> **No step in this chain reaches the olfactory system.** The olfactory placode (UBERON:0003050), olfactory bulb (UBERON:0002264) and terminal nerve (UBERON:0002924) are structurally and functionally normal, because GNRH1 acts after GnRH neuron migration is complete. Terminal nerve neurons are "formed by neurons distinct from the olfactory neurons" and express multiple Kallmann-associated genes including Prokr2 "during the critical period of GnRH-1 neuron formation, migration, and induction of OB morphogenesis" ([PMID: 38488687](https://pubmed.ncbi.nlm.nih.gov/38488687/)); Gli3 loss of function "compromises the onset of achaete-scute family bHLH transcription factor 1 (Ascl-1)+ vomeronasal progenitors and the formation of OEC in the nasal mucosa" with defective GnRH-1 migration ([PMID: 31767679](https://pubmed.ncbi.nlm.nih.gov/31767679/)). GNRH1 belongs to none of that biology.

```dot
digraph hh12 {
  rankdir=TB;
  node [shape=box, style=rounded];
  "Biallelic GNRH1 LoF\ncodons 1-33" -> "Truncated prepro-GnRH\nno decapeptide";
  "Truncated prepro-GnRH\nno decapeptide" -> "No GnRH in\nneurosecretory vesicle";
  "No GnRH in\nneurosecretory vesicle" -> "No GnRH in portal blood\nmedian eminence";
  "No GnRH in portal blood\nmedian eminence" -> "GnRHR unoccupied\non gonadotrope";
  "GnRHR unoccupied\non gonadotrope" -> "No Gq/11, PLC, PKC,\nERK1/2 signalling";
  "No Gq/11, PLC, PKC,\nERK1/2 signalling" -> "LHB, FSHB, CGA\nnot transcribed";
  "LHB, FSHB, CGA\nnot transcribed" -> "Low serum LH and FSH";
  "Low serum LH and FSH" -> "No Leydig / theca\nsteroidogenesis";
  "Low serum LH and FSH" -> "No Sertoli support,\nno follicle recruitment";
  "No Leydig / theca\nsteroidogenesis" -> "Low testosterone,\nlow estradiol";
  "Low testosterone,\nlow estradiol" -> "Micropenis,\ncryptorchidism";
  "Low testosterone,\nlow estradiol" -> "Absent puberty,\nprimary amenorrhoea";
  "Low testosterone,\nlow estradiol" -> "Low BMD,\nincreased fat mass" [style=dashed];
  "No Sertoli support,\nno follicle recruitment" -> "Infertility";
  "Biallelic GNRH1 LoF\ncodons 1-33" -> "GAP-only truncation\ncodon > 33" [style=dashed];
  "GAP-only truncation\ncodon > 33" -> "No phenotype\nAF 2.8e-5 in gnomAD";
  "Biallelic GNRH1 LoF\ncodons 1-33" -> "Codon 31 missense\nArg8 of decapeptide" [style=dashed];
  "Codon 31 missense\nArg8 of decapeptide" -> "Reduced receptor binding,\nincomplete penetrance" [style=dashed];
  "Olfactory placode,\nbulb, terminal nerve" -> "NORMAL\nno causal link" [style=dashed];
}
```

{{figure:plot_7.png|caption=Ordered causal chain for HH12 from biallelic GNRH1 loss of function to the clinical phenotype, annotated with the GO, CL, UBERON, CHEBI and HPO terms that attach at each step. The olfactory branch is shown as structurally spared.}}

### What is abnormal and what is intact

{{figure:plot_8.png|caption=The four quantitative results for HH12 in one panel. A: gnomAD v4 observed against expected loss-of-function alleles for GNRH1. B: positional clustering of disease alleles in the decapeptide region against the unbiased gnomAD distribution. C: the consanguinity multiplier on expected biallelic genotype frequency, log scale. D: the HPO Frequent anosmia band against the observed 0 of 11 with its exact 95% confidence interval.}}

| Level | What is abnormal | What is normal |
|---|---|---|
| Gene | biallelic GNRH1 LoF | all other CHH genes |
| Transcript | present; the hpg mouse shows transcription continues | |
| Protein | truncated precursor, no decapeptide | the GAP region in many alleles, and dispensable in any case |
| Cell | GnRH neuron alive but silent | gonadotrope, Leydig, Sertoli, granulosa all present |
| Organ | median eminence delivers nothing | hypothalamus, pituitary (normal MRI), gonads structurally normal |
| Axis | no GnRH, so no LH, no FSH, no steroids | the axis is reconstitutable |
| Olfactory system | nothing | placode, bulb, terminal nerve all normal |
| Other systems | nothing | no extra-reproductive phenotype in 10 of 10 probands |

The therapeutic consequence falls out of the table: replace the one abnormal item and the rest of the column resumes. That is what pulsatile GnRH does. It is also why kisspeptin analogues, clomiphene citrate and letrozole cannot work in this genotype: all three act upstream of the missing molecule, by stimulating or disinhibiting a neuron that cannot make the peptide it is being asked to release.

### Clinical and ontology scaffold for the entry

**Cell types:** CL:0011111 hypothalamic gonadotropin-releasing hormone neuron (the affected cell), CL:0000437 gonadotroph, CL:0000178 Leydig cell, CL:0000216 Sertoli cell, CL:0000501 granulosa cell, CL:4023123 hypothalamus kisspeptin neuron.

**Anatomy:** UBERON:0001898 hypothalamus, UBERON:0001928 preoptic area, UBERON:0001932 arcuate nucleus, UBERON:0002197 median eminence, UBERON:0009976 hypothalamo-hypophyseal system, UBERON:0002434 pituitary stalk, UBERON:0000007 pituitary gland, UBERON:0002196 adenohypophysis, UBERON:0000473 testis, UBERON:0001343 seminiferous tubule, UBERON:0000992 ovary, UBERON:0000995 uterus, UBERON:0000989 penis, UBERON:0013698 strand of pubic hair, and the spared UBERON:0003050 olfactory placode, UBERON:0002264 olfactory bulb, UBERON:0002924 terminal nerve.

**Chemicals:** CHEBI:5520 gonadorelin, CHEBI:81568 luteinizing hormone, CHEBI:81569 follicle stimulating hormone, CHEBI:81570 chorionic gonadotropin, CHEBI:17347 testosterone, CHEBI:23965 estradiol, CHEBI:758292 kisspeptin. <i class="fa-triangle-exclamation"></i> No CHEBI term exists for inhibin B or anti-Müllerian hormone, both of which are used clinically in this disease.

**Interventions (NCIT):** C613 Recombinant Gonadorelin, C2275 Human Chorionic Gonadotropin, C634 Menotropin, C181076 Follicle-Stimulating Hormone, C2299 Testosterone, C1247 Testosterone Enanthate, C2295 Estradiol, C15599 Hormone Replacement Therapy, C16580 In Vitro Fertilization, C111066 Orchiopexy, C15240 Genetic Counseling, C62042 Leuprolide (diagnostic GnRH agonist stimulation). <i class="fa-circle-xmark"></i> C379 Clomiphene Citrate and C1527 Letrozole are listed as not applicable in HH12, because both act by relieving negative feedback on an axis that must have GnRH output to respond.

**Diagnostic expectations:** low LH and FSH, low testosterone or estradiol, **low or normal prolactin**, normal TSH, free T4, ACTH, cortisol and IGF-1, normal karyotype, and **normal pituitary MRI with normal olfactory bulbs**. The discriminating functional test is prolonged pulsatile GnRH, which restores gonadotropin secretion in HH12 and does not in GNRHR loss of function. A single GnRH bolus does not discriminate, because a chronically unstimulated gonadotrope is itself hyporesponsive.

**Treatment sequence:** orchidopexy in infancy for cryptorchidism; pubertal induction with low-dose testosterone or transdermal oestradiol escalating over 2-3 years, with progestin added in girls at breakthrough bleeding; lifelong sex steroid maintenance with DXA surveillance; for fertility, either pulsatile GnRH by pump or hCG for 3-6 months followed by hMG or recombinant FSH for 12-24 months, with ICSI if sperm counts remain low; genetic counselling and cascade testing of siblings throughout.

---

## Evidence base

| PMID | Evidence type | What it supports or challenges |
|---|---|---|
| [19535795](https://pubmed.ncbi.nlm.nih.gov/19535795/) | human clinical and in vitro | The first GNRH1 family. Homozygous c.18_19insA producing "an aberrant peptide lacking the conserved GnRH decapeptide sequence, as shown by the absence of immunoreactive GnRH when expressed in vitro"; heterozygous parents unaffected; phenotype "reversed by pulsatile GnRH administration". Supports findings 1, 2, 4, 5, 6 |
| [34923491](https://pubmed.ncbi.nlm.nih.gov/34923491/) | systematic review, human clinical | Ten biallelic probands with "severe reproductive phenotype, low gonadotropin levels, low/normal prolactin, normal pituitary imaging, and no extra-reproductive phenotype"; "Of seven biallelic variants reported, three were frameshift, two were splice-site, and two were missense mutations". Supports findings 1, 2, 5, 6 |
| [32813678](https://pubmed.ncbi.nlm.nih.gov/32813678/) | case report, human clinical | p.Arg31His homozygote; "The patient is an index case from a consanguineous family, presenting with severe CHH and his parents presenting with late puberty and normal fertility"; "Most are frameshift in nature but the one reported here causes an amino acid change in the Gonadotropin-releasing hormone (GnRH) decapeptide"; no nonreproductive disorder. Supports findings 3, 4, 5, 6 |
| [26595427](https://pubmed.ncbi.nlm.nih.gov/26595427/) | case series, human clinical | Independent decapeptide-region clustering: "these areas can be considered as mutational hot spots, indicating priority for routine diagnostic gene mutation analysis". Supports findings 4, 6 |
| [35133534](https://pubmed.ncbi.nlm.nih.gov/35133534/) | systematic review | Gene shares in normosmic CHH with GNRH1 at 1.4%. Supports findings 3, 6 |
| [37372384](https://pubmed.ncbi.nlm.nih.gov/37372384/) | case report | Digenic GNRH1 p.Arg31Cys with AMHR2; the heterozygous GNRH1 allele "is not certain to be dominant or, at least, exhibits incomplete penetrance and variable expressivity". Supports finding 2; challenges a strictly recessive-only model |
| [37798680](https://pubmed.ncbi.nlm.nih.gov/37798680/) | case report | Compound heterozygous c.85G>T p.Gly29Ter and c.1A>G p.Met1Val in a 15-year-old male with normosmic IHH. Supports findings 2, 4, 6 |
| [3024317](https://pubmed.ncbi.nlm.nih.gov/3024317/) | model organism | hpg mouse: deletion of at least 33.5 kb; the locus is transcribed but no precursor antigen is detectable. Supports findings 5, 7 |
| [27355207](https://pubmed.ncbi.nlm.nih.gov/27355207/) | model organism | "The gnrh3-/- zebrafish are fertile, displaying normal gametogenesis and reproductive performance in males and females", alongside "Gnrh/GNRH null mutations result in hypogonadotropic hypogonadism and infertility" in mice and humans. Supports finding 6; bounds finding 7 |
| [34864945](https://pubmed.ncbi.nlm.nih.gov/34864945/) | model organism and in vitro | "The GnRH receptor (GnRHR) is a G protein-coupled receptor that canonically activates Gα q/11-dependent signaling on ligand binding"; gonadotrope-specific Gq/11 knockouts phenocopy GnRH-deficient mice. Supports findings 5, 7, 8 |
| [41206002](https://pubmed.ncbi.nlm.nih.gov/41206002/) | review, human clinical | "Approximately 10% of male individuals with CHH undergo reversal"; "Pathogenic variants in GNRHR favor reversal while ANOS1 variants virtually exclude HPG axis recovery". Supports finding 9 |
| [38437850](https://pubmed.ncbi.nlm.nih.gov/38437850/) | cross-sectional | "A total of 87 male patients with CHH reversal and 108 without CHH reversal were included in the analyses"; two latent reversal classes. Supports finding 9 and bounds the reversal claim for GNRH1 |
| [40101754](https://pubmed.ncbi.nlm.nih.gov/40101754/) | systematic review with ACMG/AMP reclassification | 775 male CHH patients, 1,001 variants, 93 genes; 497 with bona fide disease-causing variants in 29 genes; micropenis more prevalent with GNRH1, TACR3 and KISS1R; cryptorchidism more frequent with FGFR1, ANOS1, KISS1R, SOX10 and GNRH1; red flags present in under 30% of males. Informs the phenotype table and variant-interpretation caution |
| [31200363](https://pubmed.ncbi.nlm.nih.gov/31200363/) | cohort | 130 Brazilian CHH patients, 36-gene panel, 33% diagnostic yield; novel homozygous GNRH1 splice-site variant; 6.9% with variants in more than one gene. Informs diagnostics and the oligogenic caveat |
| [20194706](https://pubmed.ncbi.nlm.nih.gov/20194706/) | human clinical | TAC3/TACR3 hypothalamic CHH in which "pulsatile GnRH administration normalized circulating sex ste[roids]". Supports finding 5 by analogy |
| [29152903](https://pubmed.ncbi.nlm.nih.gov/29152903/) | review | CHD7 mutations "disrupt the targeting of olfactory axons and the migration of GnRH-synthesizing neurons during embryonic development, resulting in congenital idiopathic hypogonadotropic hypogonadism (IHH) and anosmia (or hyposmia), two features that define human Kallmann syndrome". Supports the blocked olfactory branch by contrast |
| [38488687](https://pubmed.ncbi.nlm.nih.gov/38488687/) | model organism, single-cell | Terminal nerve neurons are distinct from olfactory neurons; Prokr2 expressed "during the critical period of GnRH-1 neuron formation, migration, and induction of OB morphogenesis". Supports the blocked branch |
| [31767679](https://pubmed.ncbi.nlm.nih.gov/31767679/) | model organism and human genetics | Gli3 loss "compromises the onset of achaete-scute family bHLH transcription factor 1 (Ascl-1)+ vomeronasal progenitors and the formation of OEC in the nasal mucosa" with defective GnRH-1 migration. Supports the blocked branch |
| [30881290](https://pubmed.ncbi.nlm.nih.gov/30881290/) | model organism | Slit2, Robo3 and NELL2 single mutants do not block GnRH-1 migration. Challenges a simple guidance model for Kallmann syndrome; no bearing on GNRH1 |
| [27013679](https://pubmed.ncbi.nlm.nih.gov/27013679/) | model organism and in vitro | "VAX1 is expressed in GnRH neurons where it is required for GnRH neuron expression of GnRH and maintenance of fertility in mice"; IHH incidence 1-10 per 100,000 births. Informs upstream regulation and prevalence |
| [31211355](https://pubmed.ncbi.nlm.nih.gov/31211355/) | model organism | Six6 required separately for GnRH neuron survival (90% loss by P1 in global knockout) and for GnRH expression. Separates neuron loss from peptide loss, which is the distinction that defines HH12 |
| [37600690](https://pubmed.ncbi.nlm.nih.gov/37600690/) | human genetics and in vitro | POU6F2 isoform 1 represses GNRH1 transcription; one IHH patient variant abolishes the repression. Informs upstream regulation |
| [21722705](https://pubmed.ncbi.nlm.nih.gov/21722705/) | review | *A needle in a haystack: mutations in GNRH1 as a rare cause of isolated GnRH deficiency*. History of GNRH1 as an IHH candidate; heterozygous GNRH1 with NR0B1/DAX1 in two females with delayed puberty |
| [21664428](https://pubmed.ncbi.nlm.nih.gov/21664428/) | review | FGFR1 accounts for about 10% of GnRH deficiency; "reversal of HH in patients carrying FGFR1 mutations suggests potential gene-environment interactions in human GnRH deficiency disorders". Contrast case for the environment section |
| [29108899](https://pubmed.ncbi.nlm.nih.gov/29108899/), [28251550](https://pubmed.ncbi.nlm.nih.gov/28251550/) | reviews | IGD genetics; modifier genes and second hits explain incomplete penetrance; epigenetic control of pubertal onset sits upstream of GNRH1 |
| [24056171](https://pubmed.ncbi.nlm.nih.gov/24056171/), [29102564](https://pubmed.ncbi.nlm.nih.gov/29102564/), [20067899](https://pubmed.ncbi.nlm.nih.gov/20067899/), [15982451](https://pubmed.ncbi.nlm.nih.gov/15982451/) | reviews, in vitro and model organism | GnRH pulse-frequency decoding; the mammalian GnRHR lacks a C-terminal tail and does not desensitise. Support the pulsatility argument |
| [12806174](https://pubmed.ncbi.nlm.nih.gov/12806174/), [16687288](https://pubmed.ncbi.nlm.nih.gov/16687288/), [29163358](https://pubmed.ncbi.nlm.nih.gov/29163358/), [31504396](https://pubmed.ncbi.nlm.nih.gov/31504396/) | in vitro, LβT2 and gonadotrope lines | 12-lipoxygenase activation, PKC and p42/44 MAPK dependence, reactive oxygen species as signalling intermediates, SRXN1 in their resolution. Define the intact downstream cascade that pulsatile GnRH reactivates |
| [29886652](https://pubmed.ncbi.nlm.nih.gov/29886652/), [36130823](https://pubmed.ncbi.nlm.nih.gov/36130823/) | case series and case report | Adult-onset IHH: better spermatogenic response, occasional reversal. Differential diagnosis |
| [39262158](https://pubmed.ncbi.nlm.nih.gov/39262158/), [33819414](https://pubmed.ncbi.nlm.nih.gov/33819414/), [39348320](https://pubmed.ncbi.nlm.nih.gov/39348320/), [40415699](https://pubmed.ncbi.nlm.nih.gov/40415699/), [19282386](https://pubmed.ncbi.nlm.nih.gov/19282386/) | mixed | KISS1R homozygous frameshift; Turkish WES cohort; SPRY4 and ovarian function; LEP deficiency reversed by metreleptin; GnRHR-SV40 transgenic mice. Differential diagnosis and model systems |
| [30024674](https://pubmed.ncbi.nlm.nih.gov/30024674/) | small expression study | <i class="fa-triangle-exclamation"></i> Reports increased GNRH1 expression in leukocytes of 10 women with IHH against 20 controls, with no pathogenic mutations found in any candidate gene. The cohort is mutation-negative and GNRH1 has no established leukocyte function, so this does not bear on HH12 mechanism and should not populate the entry |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The denominator is tiny.** Roughly 10-21 GNRH1-variant-positive probands exist in the world literature, and only 11 have documented olfaction. Every clinical frequency in this entry rests on counts in the single digits. The exact 95% CI of 0.000 to 0.285 for anosmia is wide at its upper end for that reason, even though it excludes the HPO band.

<i class="fa-triangle-exclamation"></i> **Olfaction was assessed by history, not by olfactometry.** In most GNRH1 reports, normosmia was recorded as a clinical impression rather than measured with UPSIT or Sniffin' Sticks, so mild hyposmia could have been missed. This is the weakest link in the anosmia argument, and it is why the recommendation is reclassification with counts attached rather than deletion.

<i class="fa-triangle-exclamation"></i> **The decapeptide clustering has ascertainment in one arm.** Several disease alleles were found by targeted screening of the decapeptide-encoding region, which inflates the 8 of 9 figure. The gnomAD arm is unascertained and carries the inference.

<i class="fa-triangle-exclamation"></i> **No functional assay exists for GNRH1 missense variants.** The 24 ClinVar VUS, mostly missense, cannot be resolved. The codon-31 alleles have never been tested for receptor binding or peptide secretion, so the hypomorph interpretation is inference.

<i class="fa-triangle-exclamation"></i> **The GAP region's function is unresolved.** GAP occupies 56 of the 92 residues and has a proposed prolactin-inhibiting activity. The population data argue it is dispensable for the human reproductive phenotype, but no homozygous GAP-only truncation has ever been observed, so the prediction that such an individual would be unaffected is untested.

<i class="fa-triangle-exclamation"></i> **No GNRH1-specific prevalence, quality-of-life or outcome data exist.** Prevalence must be inherited from ORDO:174590 and apportioned by the 1.4% gene share. No EQ-5D, SF-36 or PROMIS instrument has been applied. No DXA or body-composition series exists for GNRH1 patients, despite the mouse model naming exactly those outcomes.

<i class="fa-triangle-exclamation"></i> **No HH12 omics data of any kind.** GEO, ArrayExpress, PRIDE, MetaboLights and Metabolomics Workbench contain no HH12-annotated study, and the target tissue is inaccessible in life.

<i class="fa-triangle-exclamation"></i> **The reversal exclusion is an inference.** No GNRH1 proband has been reported to reverse, but the largest reversal cohort (87 reversal, 108 non-reversal) contains no GNRH1 case at all. Absence of evidence here reflects the rarity of the genotype.

<i class="fa-triangle-exclamation"></i> **Eighteen of 23 GO annotations rest on IEA or ISS evidence.** The two non-reproductive biological-process terms have electronic support only and should be flagged as low-confidence in the entry.

<i class="fa-triangle-exclamation"></i> **This report synthesises public databases and published abstracts.** No new experiment was performed, and full texts were not read; abstracts and structured database records are the evidence base.

---

## Proposed follow-up experiments and actions

<i class="fa-arrow-right"></i> **Correct the HPO annotation.** Submit a proposal to remove HP:0000458 from OMIM:614841, or reclassify it from HP:0040282 Frequent to Excluded or Very rare, attaching the 0 of 11 count, the exact 95% CI of 0.000 to 0.285, the 0 of 52 mouse and 0 of 23 GO counts, and the MONDO definition text. This is a single curation action with immediate effect on every tool that consumes HPO frequency bands for differential diagnosis.

<i class="fa-flask"></i> **Build the missing functional assay.** Generate CRISPR-engineered or patient-derived iPSC lines carrying GNRH1 p.Arg31Cys, p.Arg31His and the recurrent VUS (p.Cys17Arg, p.Val18Met, p.Gly29Glu), differentiate them to GnRH neurons, and measure secreted immunoreactive GnRH plus GnRHR activation in an LβT2 reporter line. This is the one experiment that would move the 24 ClinVar VUS off the fence, and the target cell type is derivable with published protocols.

<i class="fa-microscope"></i> **Measure olfaction properly.** Apply UPSIT or Sniffin' Sticks prospectively to every newly identified GNRH1 proband and to existing living probands, with olfactory bulb volumetry on MRI. Eleven formal measurements would close the main gap in the normosmia argument.

<i class="fa-heart-pulse"></i> **Measure bone and body composition.** Obtain DXA (bone mineral density, lean mass, fat mass) and grip strength in late-diagnosed or late-treated GNRH1 patients. The mouse annotations make specific predictions that have never been tested in this genotype, and the results would inform tertiary prevention directly.

<i class="fa-dna"></i> **Test the GAP-dispensability prediction.** Search UK Biobank, All of Us and sample-level gnomAD for individuals homozygous or compound heterozygous for GAP-only truncating alleles such as p.Arg73Ter, and check their reproductive phenotypes. A single unaffected biallelic GAP-truncation individual would confirm that the decapeptide is the whole functional payload and would formalise the variant-interpretation rule.

<i class="fa-circle-question"></i> **Test for reversal in the hypomorphic genotypes.** In p.Arg31His and p.Arg31Cys homozygotes, supervised withdrawal of replacement therapy with serial LH, FSH and testosterone measurement would determine whether residual ligand activity permits spontaneous axis recovery. This is the one place where the reversal exclusion might not hold, and it is actionable in existing patients.

<i class="fa-arrow-right"></i> **Encode the position-dependent variant rule.** Add to the gene-level curation that a truncating GNRH1 variant after codon 33 removes only GAP, that 27 such alleles circulate in gnomAD at cumulative AF 2.785e-5 with p.Arg73Ter alone at AC 17, and that naive PVS1 application to these alleles produces a false pathogenic call.

<i class="fa-arrow-right"></i> **Enter the two negative prescribing rules.** Kisspeptin analogues, clomiphene citrate and letrozole are mechanistically excluded in biallelic GNRH1 disease because all three act upstream of the absent ligand. Encode this as a genotype-specific contraindication, since a clinician treating a phenotypically indistinguishable CHH patient would otherwise reasonably try them.

<i class="fa-arrow-right"></i> **Create a GNRH1-specific Orphanet entry**, or record in the knowledge base that prevalence is inherited from ORDO:174590 and apportioned at under 1% of CHH. The absence of a GNRH1-specific ORDO node means downstream tools silently inherit the generic CHH prevalence.

<i class="fa-circle-question"></i> **Determine what GAP does.** A targeted GAP-only mouse knock-in would separate the proposed prolactin-inhibiting function from the reproductive function cleanly, and would test the population-genetic prediction in a controlled system.

---

## Methods

All analyses ran in Python against public APIs; no data file was supplied with this job. Sources queried: the gnomAD v4 GraphQL API (constraint metrics and the full variant list for ENSG00000147437 and ENST00000421054); NCBI E-utilities against ClinVar (144 records, parsed for classification, molecular consequence and trait label); the HPO network annotation API at ontology.jax.org (OMIM:614841 plus nine comparator CHH gene-diseases); UniProt REST (P01148 sequence features and 23 GO cross-references with evidence codes); the Alliance of Genome Resources API (stringent orthology for HGNC:4419 and 52 phenotype statements for MGI:95789); EBI OLS4 (MONDO:0013914 by IRI, plus term resolution in HPO, GO, CL, UBERON, CHEBI, NCIT and ORDO); the NLM MeSH lookup; and the ClinicalTrials.gov API v2 (87 studies across four queries). Statistics used `scipy.stats`: exact binomial tests for positional clustering and for the anosmia frequency, Fisher exact tests for the disease-versus-population allele comparison, and exact Clopper-Pearson binomial proportion confidence intervals. The consanguinity model used P(affected) = q²(1 − F) + qF with q set to the gnomAD v4 cumulative pLoF allele frequency. Literature was retrieved through PubMed; 42 papers were reviewed, and all quoted text is verbatim from the retrieved abstracts.


## Artifacts

- [OpenScientist final report](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Hypogonadotropic_Hypogonadism_12_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 42 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20194706` *(abstract only)*: "pulsatile GnRH administration normalized circulating sex ste"
  - closest text in source: "Finally, in these patients, pulsatile GnRH administration normalized circulating sex steroids, LH release, and restored fertility in one subject"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0090072` (1 mention) - the report calls it "DOID"; DOID calls it **hypogonadotropic hypogonadism 12 with or without anosmia**
- `ORDO:174590` (4 mentions) - the report calls it "congenital hypogonadotropic hypogonadism, roughly 1 in 10,000 to 1 in 86,000, male excess"; ORDO calls it **CC BY 4.0**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`, `GARD`.