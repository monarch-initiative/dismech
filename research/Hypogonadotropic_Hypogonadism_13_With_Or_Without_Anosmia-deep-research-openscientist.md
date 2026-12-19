---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T06:03:52.355597'
end_time: '2026-12-07T06:54:12.007547'
duration_seconds: 3019.65
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 13 With or Without Anosmia
  mondo_id: MONDO:0013915
  category: Mendelian
  causal_genes: KISS1
  omim_id: OMIM:614842
  synonyms: KISS1 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused
    by mutation in KISS1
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
provider_job_id: c534b5f7-b5ad-41e6-b1fa-19c8263c0831
provider_job_url: https://www.openscientist.io/job/c534b5f7-b5ad-41e6-b1fa-19c8263c0831
run_metadata:
  job_id: c534b5f7-b5ad-41e6-b1fa-19c8263c0831
citation_count: 41
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 9
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:39375014
  - PMID:18775460
  - PMID:23998663
  relevance_assessed: 46
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - PMID:42939508
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 95
  verified: 87
  not_found: 0
  obsolete: 1
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 8
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0013915
    reported_labels:
    - MONDO
    ontology_label: hypogonadotropic hypogonadism 13 with or without anosmia
  - term_id: HP:0000458
    reported_labels:
    - <i class="fa-solid fa-circle-xmark"></i> Anosmia
    ontology_label: Anosmia
  - term_id: DOID:0090073
    reported_labels:
    - DOID
    ontology_label: hypogonadotropic hypogonadism 13 with or without anosmia
  - term_id: GO:0008528
    reported_labels:
    - KISS1R
    ontology_label: G protein-coupled peptide receptor activity
  - term_id: NCIT:C593
    reported_labels:
    - "Pulsatile GnRH (gonadorelin), 7 to 15 \xB5g per pulse every 90 min"
    ontology_label: Recombinant Interleukin
  - term_id: NCIT:C51757
    reported_labels:
    - Orchidopexy
    ontology_label: Excision of Soft Tissue
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  unresolvable_prefixes:
  - OMIM
  - GARD
  - UMLS
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 13 With or Without Anosmia
- **MONDO ID:** MONDO:0013915 (if available)
- **Causal gene(s):** KISS1
- **OMIM:** OMIM:614842
- **Synonyms:** KISS1 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in KISS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 13 With or Without Anosmia** covering all of the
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

# Hypogonadotropic hypogonadism 13 with or without anosmia (MONDO:0013915, OMIM:614842)

## Summary

Hypogonadotropic hypogonadism 13 with or without anosmia is an autosomal recessive failure of puberty caused by biallelic inactivating variants in **KISS1** (HGNC:6341, NCBI Gene 3814, UniProt Q15726, chromosome 1q32.1), the gene encoding the kisspeptin precursor. Loss of functional kisspeptin removes the signal that drives gonadotropin-releasing hormone (GnRH) neurons into pulsatile firing. GnRH is therefore not released in pulses, luteinizing hormone (LH) and follicle stimulating hormone (FSH) stay low, the gonads are never stimulated, and puberty does not occur. The GnRH neuron population, the pituitary and the gonads are structurally intact, which is why the condition is correctable with sex steroid, gonadotropin or pulsatile GnRH therapy.

Two warnings belong at the front of this entry. The disease name does not say which gene it is about, and a reader who searches on "hypogonadotropic hypogonadism with anosmia" will land on the Kallmann syndrome genes (ANOS1, FGFR1, PROKR2, PROK2, FGF8), none of which cause HH13. The name is also factually misleading: anosmia (HP:0000458) is annotated in HPO for OMIM:614842 at a frequency of **0 of 4**, meaning it was explicitly absent in every patient of the only published pedigree. The "with or without anosmia" suffix comes from the OMIM series naming convention, not from any KISS1 patient. HH13 belongs with the normosmic congenital hypogonadotropic hypogonadism (nCHH) group. A second structural warning: the sibling disease **HH8 (OMIM:614837)** is caused by **KISS1R/GPR54**, the receptor for the KISS1 product. Allele names circulate between the two entries, and the frequently cited p.Leu102Pro is a KISS1R variant, not a KISS1 variant ([PMID: 31885997](https://pubmed.ncbi.nlm.nih.gov/31885997/)).

The evidence base for this disease is inverted relative to most Mendelian conditions. Human evidence is minimal: one index publication, four patients, nine HPO terms all traceable to [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/), two ClinVar accessions describing the same substitution, and no Orphanet, MeSH or ICD code. Mechanistic evidence is extensive and predates the human disease, because the kisspeptin pathway was mapped in mice and in receptor pharmacology before any KISS1 patient was found. Confidence in the mechanism should therefore be recorded as high while confidence in the clinical description stays low. The ten-step causal chain presented below has eight steps with direct experimental support and two inferred junctions.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. The anchor pathogenic allele is p.Asn115Lys inside the kisspeptin-10 pharmacophore, and ClinVar carries it twice

NCBI Gene 3814 places KISS1 at 1q32.1, GRCh38 chr1:204,190,340-204,196,490, three exons, with the official alias HH13. OMIM allelic variant 603286.0001 is ASN115LYS, cross-referenced to OMIM:614842 and cited to Topaloglu et al., N Engl J Med 2012;366:629-635 ([PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/)): "We describe an inactivating mutation in KISS1 in a large consanguineous family that results in failure of pubertal progression, indicating that functional kisspeptin is important for puberty and reproduction in humans."

UniProt Q15726 annotates the natural variant at residue 115 as "in HH13; likely pathogenic; severely decreased receptor ligand activity; reduced phospholipase C-activating G protein-coupled receptor signaling". The 138-residue precursor carries metastin/kisspeptin-54 at residues 68-121, kisspeptin-14 at 108-121, kisspeptin-13 at 109-121 and kisspeptin-10 at 112-121 (sequence YNWNSFGLRF). Residues 112-121 are flagged "Essential for receptor binding and receptor activation", and Phe121 is C-terminally amidated. Asn115 is therefore position 4 of the KP-10 pharmacophore.

ClinVar carries the same reported substitution under two discordant accessions:

| Accession | HGVS | Classification | Assertion |
|---|---|---|---|
| VCV000030349 | NM_002256.4:c.339C>G (p.Asn113Lys) | Pathogenic | No assertion criteria, OMIM-submitted |
| VCV003381872 | NM_002256.4:c.345C>G (p.Asn115Lys) | Likely pathogenic | Criteria provided |

Only c.345C>G is consistent with the OMIM and UniProt residue assignment, since codon 115 spans c.343-345. Europe PMC full-text search returns "p.N115K" in three KISS1 papers ([PMID: 34970798](https://pubmed.ncbi.nlm.nih.gov/34970798/), [PMID: 23550007](https://pubmed.ncbi.nlm.nih.gov/23550007/), [PMID: 22766261](https://pubmed.ncbi.nlm.nih.gov/22766261/)) and no literature support for p.N113K. A knowledge base should merge these accessions under c.345C>G (p.Asn115Lys); carrying both risks double-counting a single founder-family allele.

The structural logic matters for interpretation. KISS1 encodes a ligand, so the mutation is a loss-of-ligand lesion and the receptor is untouched. [PMID: 30205368](https://pubmed.ncbi.nlm.nih.gov/30205368/) states the relationship directly: "Kisspeptin is a product of KISS1 gene that binds to a G-protein-coupled receptor (GPR54/KISS1R) stimulating the release of GnRH by hypothalamic neurons, leading to secretion of pituitary gonadotropins (LH and FSH) and sexual steroids". This predicts that HH13 patients retain an intact KISS1R and an intact GnRH neuron population, which is the basis for their responsiveness to exogenous GnRH and gonadotropins.

Two further human alleles are reported. A homozygous KISS1 frameshift was found in two brothers who later showed reversal of congenital hypogonadotropic hypogonadism ([PMID: 40480241](https://pubmed.ncbi.nlm.nih.gov/40480241/)). A heterozygous Kozak-sequence variant, NM_002256.4:c.-7C>T, was reported in two brothers with HH ([PMID: 41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/)), a reminder that coding-exon-only screening will miss causal KISS1 variants.

### <i class="fa-solid fa-chart-column"></i> F2. KISS1 is unconstrained in gnomAD, and biallelic inactivation is expected in 1 in 47 million outbred births but 1 in 110,000 first-cousin births

gnomAD v4 constraint for KISS1 (ENSG00000170498): observed missense 182 against expected 182.7, o/e_mis 0.996, missense Z 0.021, synonymous Z -0.52. pLI and o/e LoF are not computed because a three-exon, 138-codon open reading frame generates too few expected LoF events.

Enumerating variants across the KISS1 region in gnomAD v4 returned 1,275 alleles: 419 3'UTR, 352 missense, 201 intronic, 163 synonymous, 49 5'UTR, 33 frameshift, 23 stop-gained, 11 stop-lost, 3 start-lost, 2 splice-donor, 1 splice-acceptor. One apparent loss-of-function allele, c.417del (p.Ter139TrpfsTer8), is a common polymorphism (AC 344,031 / AN 1,600,964, AF 0.215, 39,128 homozygotes) that affects the terminal stop codon and was excluded as benign. After exclusion, 61 distinct rare predicted LoF alleles remain with cumulative q = 1.458e-4.

{{figure:plot_1.png|caption=KISS1 loss-of-function allele burden in gnomAD v4. After excluding the common terminal-codon frameshift c.417del (AF 0.215, 39,128 homozygotes), 61 rare predicted LoF alleles give a cumulative frequency of 1.458e-4 and a carrier frequency of 1 in 3,429, with zero homozygotes observed in 1.6 million alleles.}}

| Quantity | Value |
|---|---|
| Rare pLoF allele frequency q | 1.458e-4 |
| Carrier frequency 2q | 2.9e-4, i.e. 1 in 3,429 |
| Homozygous LoF individuals observed | 0 in up to 1.6 million alleles |
| Expected biallelic frequency, outbred (q²) | 2.1e-8, i.e. 1 in 47.0 million |
| Adding 5% of rare missense as pathogenic | 1 in 19.3 million |
| Adding 10% | 1 in 10.4 million |
| Adding 25% | 1 in 3.2 million |
| Second cousins (F = 1/64) | 1 in 435,000 |
| First cousins (F = 1/16) | 1 in 109,500 |
| Double first cousins (F = 1/8) | 1 in 54,800 |

Allowing for inbreeding uses P = Fq + (1-F)q². A first-cousin union raises the expected risk **430-fold** over random mating.

{{figure:plot_2.png|caption=Expected birth frequency of biallelic KISS1 inactivation as a function of the inbreeding coefficient F. Random mating gives 1 in 47.0 million; a first-cousin union (F = 1/16) gives 1 in 109,500, a 430-fold increase.}}

Two conclusions follow. KISS1 shows no detectable population-level selection against missense variation, the expected signature of a gene whose disease is fully recessive, non-lethal and reproduction-limited: heterozygotes are unaffected and affected homozygotes are infertile but survive, so purifying selection acts only on a vanishingly rare class. Constraint metrics are therefore uninformative for KISS1 missense classification, and ACMG PP2 and BP1 should not be applied to this gene. The arithmetic also explains the published epidemiology. Outside consanguineous pedigrees, biallelic KISS1 inactivation should essentially never occur, which is why every confirmed HH13 family comes from a consanguineous union, and why a 61-patient outbred Brazilian IHH cohort screening the KISS1 promoter and all three exons reported that "Only polymorphisms were found in the IHH group" ([PMID: 20237166](https://pubmed.ncbi.nlm.nih.gov/20237166/)). Consanguinity is the dominant epidemiological risk factor for HH13, and no environmental exposure competes with it.

### <i class="fa-solid fa-triangle-exclamation"></i> F3. The phenotype set rests on four patients from one pedigree, and anosmia was absent in all four

The HPO annotation for OMIM:614842 contains 9 terms, every one sourced from [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/).

| Phenotype | HPO | Frequency |
|---|---|---|
| Decreased circulating luteinizing hormone level | HP:0030344 | 4/4 |
| Decreased circulating follicle stimulating hormone concentration | HP:0030341 | 4/4 |
| Decreased serum estradiol | HP:0008214 | 4/4 |
| Juvenile onset | HP:0003621 | 4/4 |
| Hypogonadotropic hypogonadism | HP:0000044 | not stated |
| Hypoplasia of the uterus | HP:0000013 | not stated |
| Delayed skeletal maturation | HP:0002750 | not stated |
| Autosomal recessive inheritance | HP:0000007 | not stated |
| <i class="fa-solid fa-circle-xmark"></i> Anosmia | HP:0000458 | **0/4** |

Benchmarking HPO annotation depth across 12 congenital HH entries places HH13 at the bottom for source diversity.

{{figure:plot_3.png|caption=HPO annotation depth for 12 congenital hypogonadotropic hypogonadism entries. HH13/KISS1 carries 9 terms from a single publication and is the only entry in the series annotated from one source.}}

| Disease | Gene | HPO terms | Sources |
|---|---|---|---|
| HH1 | ANOS1 | 27 | 3 |
| HH2 | FGFR1 | 25 | 3 |
| HH3 | PROKR2 | 19 | 2 |
| HH8 | KISS1R | 16 | 2 |
| HH4 | PROK2 | 16 | 2 |
| HH12 | TAC3 | 14 | 2 |
| HH7 | GNRHR | 12 | 2 |
| HH11 | FGF8 | 8 | 2 |
| HH10 | TACR3 | 8 | 2 |
| HH5 | - | 7 | 2 |
| HH20 | FEZF1 | 6 | 2 |
| **HH13** | **KISS1** | **9** | **1** |

MONDO:0013915 cross-references are DOID:0090073, GARD:0018601, MEDGEN:762090, OMIM:614842 and UMLS:C3541462. There is no Orphanet, MeSH or ICD cross-reference, and Orphadata returns no clinical entity for NCBI Gene 3814. MedGen C3541462 inherits the generic GeneReviews isolated GnRH deficiency description (normosmic in about 40%, anosmic in about 60% across all genetic causes), which is not a KISS1-specific description.

The absence of anosmia is mechanistically coherent. Kisspeptin acts on GnRH neurons after their olfactory-placode-derived migration is complete, whereas the anosmic forms disrupt that migration. [PMID: 30205368](https://pubmed.ncbi.nlm.nih.gov/30205368/) places KISS1 within the kisspeptin-signalling causes of HH: "Inactivating and activating mutations in both KISS1 or GPR54 genes were associated with hypogonadotropic hypogonadism and precocious puberty." A knowledge base should record HP:0000458 as excluded in the only cohort examined, with the caveat that four patients cannot exclude a low-frequency association.

### <i class="fa-solid fa-microscope"></i> F4. Kiss1-null animals reproduce HH13 across three species with intact GnRH neuron anatomy

Mouse Kiss1-/- ([PMID: 17563351](https://pubmed.ncbi.nlm.nih.gov/17563351/)): "Kiss1-null mice are viable and healthy with no apparent abnormalities but fail to undergo sexual maturation." Females do not cycle, have thread-like uteri, small ovaries and no mature Graafian follicles. Males have small testes with spermatogenic arrest mainly at the early haploid spermatid stage. Both sexes have low LH, FSH and sex steroids. The branch point of the whole mechanism is in the same paper: "Migration of GnRH neurons into the hypothalamus appears normal with appropriate axonal connections to the median eminence and total GnRH content. The hypothalamic-pituitary axis is functional in these mice as shown by robust luteinizing hormone secretion after peripheral administration of kisspeptin." The phenotype is virtually identical to Gpr54-null mice.

A second independent line ([PMID: 17595229](https://pubmed.ncbi.nlm.nih.gov/17595229/)) shows the same core phenotype with greater female variability: "Kiss1 knockout females demonstrate two distinct phenotypes: half have markedly reduced gonadal weights similar to those of Gpr54 knockout mice, whereas half exhibit persistent vaginal cornification and have gonadal weights comparable with those of wild-type females." Kiss1-/- mice responded to metastin 43-52 with increased gonadotropins whereas Gpr54-/- mice did not, the clean discrimination between ligand-null and receptor-null.

Conditional kisspeptin-neuron-specific deletion localises the requirement to the hypothalamus: "The conditional Kiss1 KO mice showed pubertal failure along with a suppression of gonadotropin secretion and ovarian atrophy" ([PMID: 32307336](https://pubmed.ncbi.nlm.nih.gov/32307336/)). This matters because KISS1 is also expressed in placenta and testis.

CRISPR/Cas9 KISS1 knockout pigs (42 boars followed to 220 days, 36 gilts to 160 days) give the cross-species confirmation and the recessiveness test: "These data indicate that knocking out KISS1 causes hypogonadotropic hypogonadism but does not negatively affect growth in pigs. Only one KISS1 allele is needed for normal g[rowth]" ([PMID: 39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/)). Gonadotropins were reduced in both sexes (P<0.05), with reduced serum testosterone and reduced adipose androstenone and skatole in boars (P<0.05).

### <i class="fa-solid fa-dna"></i> F5. Asn115 is invariant in 138 of 138 vertebrate KISS1 proteins, so constraint is confined to 7% of the gene

Computational analysis of 150 KISS1 entries retrieved from UniProt across Vertebrata (taxid 7742), reduced to 138 non-redundant precursors carrying an identifiable KP-10 core, gives per-position identity to human:

| KP-10 position | Human residue | Precursor position | Identity across 138 species | Alternatives seen |
|---|---|---|---|---|
| 1 | Tyr | 112 | 100% | - |
| 2 | Asn | 113 | 97.1% | Arg |
| 3 | Trp | 114 | 76.8% | F, H, L, M, R, V |
| **4** | **Asn** | **115** | **100%** | none |
| 5 | Ser | 116 | 99.3% | Val |
| 6 | Phe | 117 | 97.1% | Tyr |
| 7 | Gly | 118 | 100% | none |
| 8 | Leu | 119 | 99.3% | Phe |
| 9 | Arg | 120 | 100% | motif-constrained, uninformative |
| 10 | Phe | 121 | 8.7% | Tyr in 91.3%, the non-mammalian RY-amide form |

{{figure:plot_5.png|caption=Per-position conservation of the kisspeptin-10 decapeptide across 138 non-redundant vertebrate KISS1 precursors. Asn115, the HH13 missense residue, is invariant in all 138 species, while position 10 varies between the mammalian RF-amide and the non-mammalian RY-amide form.}}

The contradiction between a gene with no measurable missense constraint and a disease-causing missense allele resolves at the level of sequence structure. KISS1 is a 138-residue precursor whose only essential product is a 10-residue amidated peptide, so 128 of 138 codons tolerate substitution freely and dilute the gene-wide signal to zero. [PMID: 19817802](https://pubmed.ncbi.nlm.nih.gov/19817802/) states the processing: "The KISS1 gene encodes a hydrophobic 145-amino acid protein that is cleaved into a 54-amino acid protein, kisspeptin-54 or KP54. Shorter kisspeptins also exist, such as kisspeptin-10 (KP10) and kisspeptin-13 (KP13)." [PMID: 18775460](https://pubmed.ncbi.nlm.nih.gov/18775460/) confirms the functional unit: "Kisspeptins, a family of peptide products derived from the KiSS-1 gene, activate their cognate receptor GPR54 in various target tissues to exert disparate functions, including inhibition of tumor metastasis and control of reproductive function."

<i class="fa-solid fa-lightbulb"></i> The practical rule for variant interpretation: **ACMG PP2 and BP1 are uninformative for KISS1. Ask instead whether the variant falls inside residues 112-121, disrupts a processing site, or removes the C-terminal glycine amidation donor.** Missense variants elsewhere in the precursor should default to benign. p.Asn115Lys replaces an invariant neutral amide with a positively charged lysine in the middle of the receptor-binding face, which is the structural reason a single substitution abolishes signalling while the peptide is still made.

### <i class="fa-solid fa-brain"></i> F6. The causal chain reaches down to ion channels

KISS1R is a Galpha(q/11)-coupled seven-transmembrane receptor ([PMID: 23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/)): "The kisspeptin receptor (KISS1R) is a Gα(q/11)-coupled seven-transmembrane receptor activated by a group of peptides referred to as kisspeptins (Kps). The Kp/KISS1R signaling system is a powerful regulator of GnRH secretion, and inactivating mutations in this system are associated with hypogonadotropic hypogonadism."

The second-messenger sequence is specified in [PMID: 18775460](https://pubmed.ncbi.nlm.nih.gov/18775460/): "These include typical G-protein (Galphaq/11)-coupled cascades, such as activation of phospholipase C (PLC), and subsequent accumulation of inositol-(1,4,5)-triphosphate (IP3), intracellular Ca(2+) mobilization, and activation of protein kinase C." Independent pharmacological confirmation comes from a non-neuronal system: "chemical inhibitors against Gq, PLC or PKC blocked kisspeptin-induced glioblastoma cell invasiveness" ([PMID: 31892569](https://pubmed.ncbi.nlm.nih.gov/31892569/)).

The ion-channel step is where receptor occupancy becomes electrical activity ([PMID: 23548613](https://pubmed.ncbi.nlm.nih.gov/23548613/)): "Previous studies have shown that kisspeptin potently depolarizes GnRH neurons through the activation of canonical transient receptor potential channels and inhibition of inwardly rectifying K(+) channels to generate sustained firing." The same work shows PKC-dependent inhibition of a calcium-activated slow afterhyperpolarisation current, abolished by calphostin C and mimicked by phorbol 12,13-dibutyrate. Calcium coupling is documented in [PMID: 22343183](https://pubmed.ncbi.nlm.nih.gov/22343183/): "Kisspeptin plays an important role in puberty and subsequent fertility by activating its receptor, G-protein-coupled receptor 54 (GPR54), and increasing cytoplasmic free Ca(2+) concentration ([Ca(2+)](i)) and gonadotropin-releasing hormone (GnRH) secretion in GnRH neurons." The switch from silence to bursting is in [PMID: 18948403](https://pubmed.ncbi.nlm.nih.gov/18948403/): "Activation of native GPR54 by kisspeptin-10 initiated [Ca(2+)](i) oscillations in quiescent GnRH-1 cells, increased the frequency of calcium spiking in oscillating cells that led to summation of individual spikes into plateau-bursting type of calcium signals in a subset of active cells."

Signalling is unusually prolonged because the receptor pool is maintained at the surface ([PMID: 23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/)): "A recent study revealed that Kp triggers prolonged signaling; not from the inability of the receptor to undergo rapid desensitization, but instead from the maintenance of a dynamic and active pool of KISS1R at the cell surface." This is the receptor property that makes dosing schedule, pulsatile against continuous, the central design question for kisspeptin agonist therapy.

GO annotation is thin for the ligand (7 terms) and richer for the receptor (20 terms). The IMPC has **no phenotype data for Kiss1** (zero significant calls), so standardised broad phenotyping exists only for the receptor: Kiss1r^tm1.1(KOMP)Vlcg homozygotes carry 33 distinct MP terms across 45 term-by-sex calls.

{{figure:plot_6.png|caption=GO terms for KISS1 and KISS1R, and IMPC phenotype calls for the Kiss1r null mouse. Reproductive terms dominate the 33 MP calls, with a secondary skeletal and metabolic tail that follows from sex steroid deficiency.}}

| Domain | Terms | Representative call |
|---|---|---|
| Reproductive system | 12 | absent testes MP:0006415; ovarian aplasia MPATH:58; uterine hypoplasia MPATH:133 |
| Skeleton | 4 | decreased bone mineral density MP:0000063, p = 3.3e-9 in males |
| Growth and size | 3 | decreased body weight MP:0001262, p = 2.9e-6; decreased lean mass MP:0003961, p = 8.4e-10 |
| Renal | 3 | decreased kidney weight MP:0003918, p = 1.9e-14 |
| Cardiovascular | 2 | decreased heart weight MP:0002834, p = 1.3e-5 |
| Behaviour | 2 | decreased locomotor activity MP:0001402 |

### <i class="fa-solid fa-pills"></i> F7. HH13 is pharmacologically correctable because every node below the break is intact

Direct KISS1 evidence comes from the Kozak-variant brothers ([PMID: 41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/)): "In both patients, complete development of primary and secondary male sex characteristics and stabilization of serum sex steroid hormone levels was achieved by testosterone therapy. Additionally, human chorionic gonadotropin and follicle stimulating hormone combination therapy in the older brother (patient 1) induced spermatogenesis and enabled fatherhood."

Group-level prognosis has to be borrowed from mixed-genotype CHH cohorts, because no KISS1-specific treatment series exists.

{{figure:plot_4.png|caption=Spermatogenesis induction rates across four published congenital hypogonadotropic hypogonadism series, with exact binomial confidence intervals. Pooled success sits in the 60.7 to 82.1% range, which sets the prognosis expectation for HH13.}}

| Study | PMID | Therapy | Success | 95% CI |
|---|---|---|---|---|
| Niu 2024 | [39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/) | Pulsatile GnRH | 33/45 = 73.3%, sperm 18.2 ± 6.2 x10⁶/mL, 8 natural conceptions | 58.1-85.4% |
| Zheng 2025 | [40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/) | GnRH vs hCG/hMG, n = 155 | 82.1% vs 75.8%, p = 0.356 | - |
| Huang 2024 | [38739523](https://pubmed.ncbi.nlm.nih.gov/38739523/) | Salvage GnRH after failed gonadotropins | 17/28 = 60.7% | 40.6-78.5% |
| Dwyer 2024 review | [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) | Either modality | 75-80% | - |

Supporting quotes: "spermatogenesis was observed in the semen in 33 cases (73.3%), with a mean sperm concentration of (18.2 ± 6.2) 10⁶/ml" ([PMID: 39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/)); "There was no difference in the efficiency of successfully inducing spermatogenesis between pulsatile GnRH therapy and hCG/HMG therapy (82.1% vs. 75.8%, P: 0.356), nor was there a difference in sperm concentration category (SCC) (P: 0.284). However, the mean time required for pulsatile GnRH therapy was shorter (12.34 vs. 14.74 months, P: 0.038)" ([PMID: 40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/)); "Sperm was detected in 17/28 patients (60.7%)" ([PMID: 38739523](https://pubmed.ncbi.nlm.nih.gov/38739523/)); "Both pulsatile GnRH treatment and combined gonadotropin therapy effectively induce spermatogenesis in 75%-80% of males with CHH, albeit the ejaculate does not usually approach normal semen parameters by WHO criteria" ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)).

Salvage after failed gonadotropins is not significantly worse than primary therapy (Fisher exact OR 0.56, p = 0.306). Baseline testicular volume was the only significant predictor of outcome in multivariate analysis ([PMID: 40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/)). Pulsatile GnRH restored pituitary architecture in a KISS1R sibling pair ([PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/)): "resulting in significant clinical improvements, including markedly increased testicular volume (from 0.9 to 5.6 mL), penile growth, and the resolution of gynecomastia. Notably, follow-up imaging demonstrated morphological recovery of the pituitary gland, with an increase in height from 3.5 to 4.5 mm, accompanied by the successful induction of spermatogenesis." The pituitary in ligand-level and receptor-level CHH is intact and merely unstimulated.

Kisspeptin itself would be the mechanistically exact replacement, and it is not yet available: "Pulsatile GnRH is physiologically attractive but limited by availability and treatment complexity, whereas kisspeptin remains investigational" ([PMID: 42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/)).

### <i class="fa-solid fa-magnifying-glass"></i> F8. KISS1 is never tested alone, and bulk tissue expression misleads

The NCBI Genetic Testing Registry returns 37 clinical tests that include KISS1. Panel size: median 62 genes, interquartile range 33 to 306, maximum 4,675 (clinical exome). **No single-gene KISS1 test exists.** The smallest entries are a 2-target assay (KISS1 sequence analysis for OMIM 614842) and a 4-gene KISS1R plus KISS1 Sanger test. The rest are CHH/delayed puberty panels, exome slices and whole clinical exomes.

GTEx v8 median TPM shows why peripheral tissue expression is a poor guide to this disease.

{{figure:plot_7.png|caption=GTEx v8 median expression of KISS1 and KISS1R across human tissues. KISS1R peaks in hypothalamus while KISS1 peaks in testis, because arcuate kisspeptin neurons are too rare a population to register in bulk hypothalamic tissue.}}

| Tissue | KISS1 (TPM) | KISS1R (TPM) |
|---|---|---|
| Hypothalamus | 0.91 | 3.19 |
| Pituitary | 3.05 | 1.76 |
| Testis | 8.08 | 0.10 |
| Nucleus accumbens | 1.88 | 2.00 |
| Cerebellum | 2.00 | - |
| Ovary | 0.07 | - |
| Uterus | 0.00 | - |
| Adrenal | 0.00 | - |

GTEx has no placenta sample, which is the known high-expression tissue for KISS1.

ClinicalTrials.gov lists 36 interventional studies using a kisspeptin-pathway intervention, 16 of which target reproductive deficiency states. Phase distribution: 11 phase 1, 7 phase 2, 3 phase 3, 1 phase 1/2, 14 not applicable.

| NCT | Design | Phase | n | Status |
|---|---|---|---|---|
| NCT04648969 | Prolonged pulsatile kisspeptin in hypogonadotropic hypogonadism | 2 | 18 | Completed |
| NCT05896293 | Subcutaneous kisspeptin in IHH | 2 | 36 | Recruiting |
| NCT07224438 | Kisspeptin in hypothalamic amenorrhoea and HH | 2 | 20 | Recruiting |
| NCT00914823 | Kisspeptin administration in HH and Kallmann syndrome | 1 | 256 | Completed |
| NCT01438034 | Kisspeptin in evaluation of delayed puberty | 1 | 24 | Completed |
| NCT01438073 | Kisspeptin signalling blockade | 1 | 96 | Completed |
| NCT02369796 | TAK-448 kisspeptin analogue in hypogonadism | 2 | 15 | <i class="fa-solid fa-circle-xmark"></i> Terminated |
| NCT01667406 | Kisspeptin in IVF | 2 | 175 | Completed |

### <i class="fa-solid fa-circle-question"></i> F9. Every environmental lever on puberty pulls the gene HH13 has already lost

Arcuate Kiss1 expression is where metabolic input reaches the reproductive axis. [PMID: 24327738](https://pubmed.ncbi.nlm.nih.gov/24327738/): "Thus, in states of severely altered energy balance (either negative or positive), fertility is compromised, as is Kiss1 expression in the arcuate nucleus." [PMID: 23998663](https://pubmed.ncbi.nlm.nih.gov/23998663/): "Reproduction is an energy-demanding function. Accordingly, puberty is metabolically gated, as a means to prevent fertility in conditions of energy insufficiency."

A 72 h fast in 28-day-old female rats ([PMID: 27212704](https://pubmed.ncbi.nlm.nih.gov/27212704/)): "After fasting, the results show a significant decrease in body weight, serum levels of leptin, LH and FSH concentrations and the expression of kisspeptin/kiss1r, GnRH mRNA and reproductive endocrine peptides." Glucocorticoid stress acts on the same gene ([PMID: 42790775](https://pubmed.ncbi.nlm.nih.gov/42790775/)): "Peri-pubertal CR was associated with reduced Pomc mRNA levels in the posterior hypothalamic region (PH) and a greater decrease in Kiss1 expression in the preoptic area (POA) of control females, compared with LeprGRKO mice."

Leptin reaches kisspeptin neurons indirectly ([PMID: 24915437](https://pubmed.ncbi.nlm.nih.gov/24915437/)): "Using a Cre-loxP system to re-express or delete the leptin receptor long form (LepRb) from kisspeptin neurons, our laboratory found that leptin's action on kiss1 cells is neither required nor sufficient for leptin's role in reproductive function."

Endocrine disruptors converge on the same node ([PMID: 34049116](https://pubmed.ncbi.nlm.nih.gov/34049116/)): "The administration of DEHP could elevate the levels of kisspeptin protein and the number of kisspeptin-immunoreactive neurons in anteroventral periventricular nucleu, and this increase was diminished considerably by EODF treatment." CHEBI:17563 covers the phthalate ester class.

<i class="fa-solid fa-lightbulb"></i> **Inferred prediction, untested.** In HH13 the transcriptional target has been removed on both alleles, so the entire environmental regulatory layer is disconnected from the output. HH13 penetrance should show no nutritional or exposure-dependent variation, unlike functional hypothalamic amenorrhoea where the same pathway is suppressed reversibly. No HH13 patient has been studied across energy states, so this remains an inference from the pathway topology.

---

## Mechanistic model

### Ordered causal chain

1. A biallelic inactivating lesion in KISS1 (p.Asn115Lys, a frameshift, or the c.-7C>T Kozak variant) **results in** absence of functional kisspeptin peptide. *Human clinical: [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/), [PMID: 41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/), [PMID: 40480241](https://pubmed.ncbi.nlm.nih.gov/40480241/).*
2. Absence of functional kisspeptin **removes** the signal normally released by kisspeptin neurons of the arcuate nucleus and the anteroventral periventricular area. *Model organism: [PMID: 32307336](https://pubmed.ncbi.nlm.nih.gov/32307336/).*
3. Loss of ligand **leads to** KISS1R on GnRH neurons never being occupied. *<i class="fa-solid fa-circle-question"></i> Inferred from steps 1 and 2; receptor occupancy is not measurable in patients.*
4. Unoccupied KISS1R **fails to activate** Galpha(q/11) and phospholipase C, so IP3 does not accumulate, intracellular Ca2+ is not mobilised and PKC is not activated. *In vitro: [PMID: 23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/), [PMID: 18775460](https://pubmed.ncbi.nlm.nih.gov/18775460/), [PMID: 31892569](https://pubmed.ncbi.nlm.nih.gov/31892569/).*
5. Absent PLC and PKC signalling **means** TRPC channels are not opened, inwardly rectifying K+ conductance is not withdrawn, and the calcium-activated slow afterhyperpolarisation current is not inhibited. *Ex vivo electrophysiology: [PMID: 23548613](https://pubmed.ncbi.nlm.nih.gov/23548613/), [PMID: 22343183](https://pubmed.ncbi.nlm.nih.gov/22343183/).*
6. Without that depolarising drive, GnRH neurons **do not enter** sustained plateau-bursting. *Ex vivo: [PMID: 18948403](https://pubmed.ncbi.nlm.nih.gov/18948403/).*
7. Loss of bursting **results in** failure of pulsatile GnRH release into the hypophyseal portal circulation at the median eminence. *<i class="fa-solid fa-circle-question"></i> Inferred from steps 5 and 6; portal GnRH is not measurable in humans.*
8. Absent pulsatile GnRH **leaves** pituitary gonadotrophs undriven, so LH and FSH remain low. *Human clinical, 4/4: HP:0030344 and HP:0030341, [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/); pituitary recovery on therapy, [PMID: 42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/).*
9. Low gonadotropins **leave** the gonads unstimulated, so steroidogenesis and gametogenesis fail. *Human plus model organism: [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/), [PMID: 17563351](https://pubmed.ncbi.nlm.nih.gov/17563351/), [PMID: 39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/).*
10. Absent sex steroids and gametes **produce** absent puberty, uterine hypoplasia (HP:0000013), delayed skeletal maturation (HP:0002750) and infertility. *Human clinical: [PMID: 22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/).*

{{figure:plot_8.png|caption=The ten-step causal chain for HH13 from the biallelic KISS1 lesion to absent puberty, annotated with evidence class and supporting PMIDs. Eight steps have direct experimental support; steps 3 and 7 are inferred because receptor occupancy and portal GnRH pulsatility are not measurable in patients.}}

```dot
digraph hh13 {
  rankdir=TB;
  node [shape=box, style=rounded];
  L [label="Biallelic KISS1 lesion\np.Asn115Lys / frameshift / c.-7C>T"];
  K [label="No functional kisspeptin\nin arcuate KNDy neurons\nCL:4023032"];
  R [label="KISS1R on GnRH neurons\nCL:0008037 never occupied"];
  G [label="No Gq/11, PLC, IP3,\nCa2+ or PKC activation"];
  I [label="TRPC shut, Kir not withdrawn,\nI_sAHP not inhibited"];
  B [label="No sustained\nplateau-bursting"];
  P [label="No pulsatile GnRH into\nmedian eminence UBERON:0002197"];
  T [label="Gonadotrophs undriven\nLH and FSH low\nHP:0030344, HP:0030341"];
  S [label="Gonads unstimulated\nno steroids or gametes\nHP:0008214"];
  C [label="Absent puberty, uterine hypoplasia\nHP:0000013, delayed bone age\nHP:0002750, infertility"];
  A [label="Branch A: GnRH neuron migration,\nmedian eminence innervation and\nGnRH content normal; olfaction\nspared, anosmia 0/4", shape=note];
  D [label="Branch B: low bone mineral\ndensity, reduced lean mass", shape=note];
  Rx1 [label="Testosterone or estradiol", shape=ellipse];
  Rx2 [label="hCG + FSH", shape=ellipse];
  Rx3 [label="Pulsatile GnRH", shape=ellipse];
  L -> K; K -> R [style=dashed]; R -> G; G -> I; I -> B;
  B -> P [style=dashed]; P -> T; T -> S; S -> C;
  K -> A [style=dashed]; S -> D;
  Rx1 -> C; Rx2 -> S; Rx3 -> T;
}
```

**Branch A, at step 2.** GnRH neuron development, migration from the olfactory placode, innervation of the median eminence and total GnRH content are all normal in Kiss1-null mice, and exogenous kisspeptin still elicits LH release ([PMID: 17563351](https://pubmed.ncbi.nlm.nih.gov/17563351/)). The lesion is one of signal delivery. This is the mechanistic reason HH13 is normosmic: the anosmic CHH genes disrupt the shared migratory route of olfactory and GnRH neurons, whereas KISS1 acts after migration is complete.

**Branch B, at step 9.** Sex steroid deficiency leads to reduced bone mineral density and altered body composition, as seen in the Kiss1r null mouse (MP:0000063, p = 3.3e-9 in males; MP:0003961, p = 8.4e-10). KISS1R also carries GO:0045671 negative regulation of osteoclast differentiation and KISS1 carries GO:0045779 negative regulation of bone resorption, so a sex-steroid-independent contribution cannot be excluded.

**Branch C, therapeutic.** The break is at steps 1 to 3 and everything below it is functional hardware. Testosterone or oestrogen replaces the step 9 output, hCG plus FSH replaces the step 8 output, and pulsatile GnRH replaces the step 7 output.

### Pathways, cells and compartments

Molecular pathways: KEGG hsa04080 (neuroactive ligand-receptor interaction); Reactome R-HSA-375276 (peptide ligand-binding receptors) and R-HSA-416476 (G alpha (q) signalling events).

GO biological process: GO:0007186 G protein-coupled receptor signaling pathway, GO:0007200 phospholipase C-activating GPCR signaling pathway, GO:0007218 neuropeptide signaling pathway, GO:0032278 positive regulation of gonadotropin secretion, GO:0033686 positive regulation of luteinizing hormone secretion, GO:0003254 and GO:1904181 regulation and positive regulation of membrane depolarization, GO:0046887 positive regulation of hormone secretion, GO:0045779 negative regulation of bone resorption, GO:0045671 negative regulation of osteoclast differentiation. Molecular function: GO:0031773 kisspeptin receptor binding (KISS1), GO:0004930, GO:0008188 and GO:0008528 (KISS1R). Cellular component: GO:0005576 extracellular region, GO:0005615 extracellular space, GO:0030141 secretory granule, GO:0005886 plasma membrane, GO:0009986 cell surface, GO:0005929 cilium, GO:0016020 membrane.

Cell types: CL:4023032 kisspeptin neuron (the KNDy neuron co-expressing kisspeptin, neurokinin B and dynorphin), CL:0008037 GnRH neuron, CL:0000202 gonadotroph, CL:0000216 Sertoli cell, CL:0000178 Leydig cell, CL:0000501 granulosa cell, CL:0000504 theca cell, CL:0000092 osteoclast, CL:0000062 osteoblast.

Anatomy: UBERON:0001898 hypothalamus, UBERON:0001882 arcuate nucleus (infundibular nucleus in humans), UBERON:0001937 preoptic area, UBERON:0002197 median eminence, UBERON:0002196 adenohypophysis, UBERON:0000473 testis, UBERON:0000992 ovary, UBERON:0000995 uterus, UBERON:0002481 bone tissue. UBERON:0001997 olfactory epithelium is spared. All involvement is bilateral and symmetric; the arcuate nucleus is a paired midline structure and there is no lateralization.

No immune involvement, no tissue damage mechanism, no oxidative stress, no fibrosis and no primary metabolic defect. Affected tissues are hypoplastic from never having been stimulated.

---

## Disease dossier by research objective

### 1. Disease information

A congenital, lifelong, non-progressive failure of the hypothalamic-pituitary-gonadal axis at its most upstream hormonal node. Infancy and childhood growth are normal; puberty simply does not start. Gonadotropins and sex steroids are low, the GnRH-secreting apparatus is anatomically normal, and olfaction is normal.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013915 |
| OMIM | 614842 |
| DOID | DOID:0090073 |
| GARD | GARD:0018601 |
| MedGen | C3541462, concept 762090 |
| UMLS | C3541462 |
| Orphanet | <i class="fa-solid fa-circle-xmark"></i> none (Orphadata returns no entity for NCBI Gene 3814) |
| MeSH | none specific (nearest: Hypogonadism D007006, Kallmann Syndrome D017436) |
| ICD-10 | none specific (coded as E23.0 or E29.1) |
| ICD-11 | none specific (nearest 5A61.2) |
| Causal gene | KISS1, HGNC:6341, NCBI Gene 3814, OMIM 603286, Ensembl ENSG00000170498 |

Synonyms: KISS1 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in KISS1; HH13; normosmic congenital hypogonadotropic hypogonadism due to kisspeptin deficiency.

Information source: aggregated disease-level resources that trace back to individual case reports. There is no EHR cohort, no registry and no natural history study.

### 2. Etiology

Monogenic, autosomal recessive. Biallelic loss-of-function variants in KISS1 remove functional kisspeptin. No infectious, autoimmune, neoplastic or toxic contribution.

Genetic risk factors: the causal variants themselves, with consanguinity as the dominant population-level risk factor (430-fold increase under first-cousin mating, F2). No modifier gene is established for HH13. One reported KISS1 family also carried a heterozygous CHD7 c.2690G>A whose contribution is undetermined ([PMID: 41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/)). Across CHH generally, digenic disease is uncommon: a 158-patient exome study found pathogenic or likely pathogenic variants in 19% of patients and digenic combinations in 1.2% ([PMID: 38593951](https://pubmed.ncbi.nlm.nih.gov/38593951/)), reporting that "ES resulted in >370,000 variants, from which variants in 44 genes were filtered. Thirty-one confirmed P/LP variants in 10 genes (ANOS1, CHD7, DUSP6, FGFR1, HS6ST1, KISS1, PROKR2, SEMA3A, SEMA3E, TACR3), sufficient to cause disease, were identified in 30/158 (19%) patients."

Environmental risk factors: none. Protective factors: none identified; outbreeding is the only population-level protective factor. Gene-environment interaction is covered in F9 and section 5.

### 3. Phenotypes

All frequencies derive from 4 patients in one family. The HPO set with frequencies is tabulated in F3.

Additional terms applicable to the broader presentation, supported by the CHH literature rather than by the index pedigree: absent puberty HP:0000823, primary amenorrhoea HP:0000787, cryptorchidism HP:0000028, micropenis HP:0000054, decreased testicular size HP:0008734, gynaecomastia HP:0000771, infertility HP:0000789, reduced bone mineral density HP:0004349, eunuchoid habitus HP:0003241, decreased circulating testosterone HP:0040171.

Severity is severe and essentially complete for the reproductive axis, and mild to absent elsewhere. Progression is absent: the biochemical defect is present from fetal life, is clinically silent during childhood because the axis is quiescent in all children, and becomes apparent when puberty fails to start. Untreated, secondary consequences accumulate slowly (low bone density, body composition change, psychosocial effects).

<i class="fa-solid fa-triangle-exclamation"></i> No KISS1-specific or HH13-specific quality of life data exist. No EQ-5D, SF-36 or PROMIS study has been performed. Reasoning from the CHH literature, the burden is reproductive and psychosocial.

### 4. Genetic and molecular information

Covered in F1, F2 and F5. Variant types reported as causal: missense (p.Asn115Lys), frameshift, and 5' untranslated regulatory (c.-7C>T). No nonsense, splice-site or structural variant has been reported as causal. All reported variants are germline; there is no somatic disease counterpart, although KISS1 is separately known as the metastasis suppressor metastin and is somatically downregulated in several cancers, which is different disease biology.

Functional consequence: loss of function. Heterozygous carriers, including both parents in the index pedigree, are unaffected, and KISS1 heterozygous pigs are indistinguishable from wild type ([PMID: 39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/)). No evidence for gain of function or dominant negative behaviour.

<i class="fa-solid fa-circle-xmark"></i> Epigenetics: no DNA methylation, histone modification or chromatin study of KISS1 in HH13 patients exists. In rat, Kiss1 and Kiss1r promoters show puberty-specific differential methylation ([PMID: 25512707](https://pubmed.ncbi.nlm.nih.gov/25512707/)): "Both Kiss1 and Kiss1r showed highly significant puberty-specific differential promoter methylation patterns." That is normal physiology, not disease mechanism.

<i class="fa-solid fa-circle-xmark"></i> Chromosomal abnormalities: none reported. No deletion, duplication, translocation or inversion at the KISS1 locus causes HH13. Chromosomal microarray is not an appropriate test.

### 5. Environmental information

No environmental factor causes HH13. The relevant biology is that kisspeptin is the node where the environment reaches the reproductive axis (F9). Lifestyle factors matter for the differential diagnosis (functional hypothalamic amenorrhoea, relative energy deficiency in sport) and not for causation here. No pathogen causes or triggers HH13.

### 6. Mechanism and pathophysiology

See the mechanistic model above for the ordered causal chain, branches and ontology terms.

<i class="fa-solid fa-circle-xmark"></i> Molecular profiling: no transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial study has been performed on HH13 patient material. No CRISPR or RNAi screen bears on HH13; the relevant genome editing is targeted, not screen-based ([PMID: 39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/)).

No experimental structure of a kisspeptin-KISS1R complex carrying the Asn115Lys substitution has been deposited. The structural argument rests on the invariance of Asn115 and its position in the receptor-binding decapeptide, which is computational evidence.

### 7. Anatomical structures affected

Primary: hypothalamus. Secondary, through lack of stimulation: anterior pituitary, testis, ovary, uterus. Tertiary: skeleton, adipose and lean tissue compartments. Body systems: endocrine, with the nervous system as the site of the primary lesion and the reproductive system as the site of manifestation. Cardiovascular, respiratory, digestive, renal, immune and haematopoietic systems are not involved in humans. UBERON, CL and GO cellular component terms are listed in the mechanistic model section.

### 8. Temporal development

The molecular defect is congenital. The HPO onset annotation is juvenile onset (HP:0003621), 4/4, which records when the condition becomes apparent. The pattern is insidious: absence of pubertal signs is recognised over months to years, typically when a girl has no breast development by 13 or a boy has testicular volume under 4 mL at 14.

<i class="fa-solid fa-clock"></i> A hidden earlier window exists. The HPG axis is transiently active in the first months of life (mini-puberty), and in CHH this window is also silent, which is why some boys present at birth with micropenis and cryptorchidism. Murine work shows the circuit is wired before birth ([PMID: 24599473](https://pubmed.ncbi.nlm.nih.gov/24599473/)): "kisspeptin-producing neurons in the arcuate nucleus (ARC) already communicate with a specific subset of GnRH neurons in utero", and "the neural circuits between ARC kisspeptin and GnRH neurons are fully established and operative before birth". Whether KISS1 patients show mini-puberty has not been reported, because the index pedigree was ascertained in adolescence.

Three loose stages: a silent fetal and childhood phase; failure of pubertal onset in adolescence; an adult phase of treated or untreated hypogonadism. The course is stable, not progressive, and lifelong.

<i class="fa-solid fa-scale-balanced"></i> Spontaneous reversal is documented in CHH generally and has been reported in KISS1 specifically: two brothers homozygous for a KISS1 frameshift showed reversal of congenital hypogonadotropic hypogonadism ([PMID: 40480241](https://pubmed.ncbi.nlm.nih.gov/40480241/)). This weakens any claim that a complete null allele produces an irreversibly complete phenotype, and it argues for periodic retesting off treatment.

Critical periods: mini-puberty (0 to 6 months) for gonadotropin therapy aimed at later fertility; adolescence (about 12 to 14 years) for induction at a developmentally appropriate time; and the window before fertility is sought, since baseline testicular volume predicts spermatogenic success ([PMID: 40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/)).

### 9. Inheritance and population epidemiology

Autosomal recessive, HP:0000007. Both parents in the index pedigree were unaffected heterozygotes. The c.-7C>T Kozak family complicates this picture, since that variant was heterozygous in two affected brothers, implying a dominant or oligogenic mechanism for that allele ([PMID: 41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/)).

Prevalence and incidence are not established. HH13 is ultra-rare: fewer than 10 patients from 3 families reported worldwide. CHH as a whole has an estimated prevalence near 1 in 10,000 to 1 in 86,000 with a male predominance of about 3 to 5:1 in ascertained series. Orphanet carries no prevalence estimate because it carries no entry.

Penetrance appears complete in biallelic carriers (4 of 4 in the index family), with a wide confidence interval at n = 4 and the documented reversal as a caveat. Expressivity in humans cannot be assessed; the mouse hints at female variability ([PMID: 17595229](https://pubmed.ncbi.nlm.nih.gov/17595229/)). No genetic anticipation (no repeat expansion). No germline mosaicism reported. No founder effect identified; the p.Asn115Lys allele has been reported in one family and is absent from gnomAD.

Carrier frequency is modelled at 1 in 3,429 for rare predicted loss-of-function alleles. No empirical carrier screening data exist, and KISS1 is not on any expanded carrier screening panel. The sex ratio is expected to be 1:1 by autosomal recessive inheritance; the male predominance in CHH case series reflects easier ascertainment in males. The index family was described from Turkey; no population has a documented excess beyond the general association with consanguinity.

### 10. Diagnostics

Laboratory: morning LH (LOINC 10501-5) and FSH (LOINC 15067-2), low or inappropriately normal; total testosterone (LOINC 2986-8) in males, typically below 1.0 ng/mL (3.5 nmol/L) with no compensatory gonadotropin rise; estradiol (LOINC 2243-4) low in females. The defining pattern is **low sex steroids with low or normal gonadotropins**. Supporting tests: inhibin B and anti-Mullerian hormone as indices of Sertoli cell mass; prolactin, free T4, TSH, morning cortisol and IGF-1 to exclude other pituitary deficits; ferritin and transferrin saturation to exclude haemochromatosis; karyotype to exclude Klinefelter and Turner syndromes.

Dynamic testing: GnRH stimulation does not reliably separate CHH from constitutional delay. hCG stimulation assesses Leydig capacity. A kisspeptin challenge would localise the defect to the ligand rather than the receptor, and it has been used in NCT00914823, NCT01438034 and NCT01438073, but it is a research procedure.

<i class="fa-solid fa-triangle-exclamation"></i> **There is no validated circulating biomarker of kisspeptin deficiency.** Serum kisspeptin assays exist in research use and are not standardised. HH13 cannot be distinguished biochemically from any other normosmic CHH.

Imaging: pituitary and hypothalamic MRI to exclude a mass, pituitary stalk interruption and septo-optic dysplasia, and to assess olfactory bulbs and sulci (expected normal in HH13). Bone age radiograph, expected delayed (HP:0002750). Pelvic ultrasound showing hypoplastic uterus (HP:0000013) and small ovaries. Scrotal ultrasound and orchidometry in males. DXA for bone density.

Functional testing: formal quantitative olfactometry (UPSIT or Sniffin' Sticks) is required and is the test that assigns a CHH patient to the normosmic group where KISS1 belongs. No EEG, EMG, ECG or nerve conduction study is indicated.

Biopsy and pathology are not indicated for diagnosis. Testicular histology, if obtained, shows immature tubules with arrested spermatogenesis, consistent with the Kiss1-null mouse arrest at the early haploid spermatid stage. Serial-biopsy evidence in severe CHH supports hormone-dependent forward Sertoli cell maturation ([PMID: 42939508](https://pubmed.ncbi.nlm.nih.gov/42939508/)).

Genetic testing is how the diagnosis is made (F8). Recommended approach: a CHH/delayed puberty NGS panel including KISS1 and KISS1R, with autosomal recessive filtering and segregation analysis; homozygosity mapping adds power in consanguineous families. Whole exome sequencing is the practical route, with the caveat that it will miss c.-7C>T unless 5' UTR coverage is adequate. Whole genome sequencing is the only approach guaranteed to see Kozak and promoter alleles. Single-gene testing is not offered. Microarray, karyotype and FISH do not detect HH13, although karyotype is useful to exclude Klinefelter and Turner syndromes. Mitochondrial DNA and repeat expansion testing are not applicable. No omics-based diagnostic is validated.

Clinical criteria: there is no HH13-specific criterion set. The operational definition of CHH is absent or incomplete puberty by age 18 (or testicular volume under 4 mL at 14, no breast development by 13), with low sex steroids, low or normal gonadotropins, otherwise normal anterior pituitary function and normal imaging.

| Differential | Distinguishing feature |
|---|---|
| Constitutional delay of growth and puberty | Eventual spontaneous puberty, family history, delayed bone age |
| Kallmann syndrome (HH1-4, HH11, HH20) | Anosmia or hyposmia, absent or hypoplastic olfactory bulbs on MRI |
| Other normosmic CHH (GNRHR, TACR3, TAC3, KISS1R, FEZF1, NHLH2, SOX2) | Clinically indistinguishable; separated by sequencing |
| Functional hypothalamic amenorrhoea, relative energy deficiency in sport | Acquired, reversible, with a precipitating energy deficit |
| Hyperprolactinaemia | Elevated prolactin, often with adenoma |
| Pituitary stalk interruption syndrome | Stalk agenesis and ectopic posterior pituitary on MRI ([PMID: 39015932](https://pubmed.ncbi.nlm.nih.gov/39015932/)) |
| Hydrocephalus-related amenorrhoea | Ventricular dilation; menstruation returned after decompression in 36/44 reported cases ([PMID: 42874314](https://pubmed.ncbi.nlm.nih.gov/42874314/)) |
| Leptin receptor (LEPRb) mutations | Severe early obesity with HH ([PMID: 41828698](https://pubmed.ncbi.nlm.nih.gov/41828698/)) |
| Klinefelter, Turner syndrome | Hypergonadotropic, abnormal karyotype |
| Haemochromatosis, chronic illness, opioid or steroid use | Acquired cause identifiable from history and iron studies |

Screening: HH13 is not on any newborn screening programme and is not a candidate, since no neonatal biochemical marker exists. KISS1 is not on expanded carrier panels, and a modelled carrier frequency of 1 in 3,429 with no observed homozygotes would not justify adding it outside a consanguineous population. **Cascade testing of at-risk relatives in a family with a known KISS1 genotype is the only clearly indicated screening.**

### 11. Outcome and prognosis

Normal life expectancy. No disease-specific mortality; no survival analysis exists or is needed.

The burden is reproductive and psychosocial. Untreated, the expected morbidities are absent secondary sexual characteristics, infertility, reduced bone mineral density with fracture risk, altered body composition, and psychological consequences. <i class="fa-solid fa-triangle-exclamation"></i> No disability outcome data, ICF coding or quality of life measurement exists for this disease.

Complications: osteoporosis, infertility, and a small risk from uncorrected cryptorchidism. No organ failure, infection risk or malignancy risk is attributable to HH13.

Recovery potential is high with treatment (F7), and spontaneous reversal without treatment has been documented ([PMID: 40480241](https://pubmed.ncbi.nlm.nih.gov/40480241/)).

Prognostic factors: baseline total testicular volume is the only factor significant in multivariate analysis ([PMID: 40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/)). Cryptorchidism predicts poor response: 6 cases with cryptorchidism failed to reach normal testosterone within 18.2 ± 8.6 months ([PMID: 39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/)). Early LH response to pulsatile GnRH at 1 month predicts eventual spermatogenesis, with LH = 1 IU/L as the cutoff ([PMID: 38029930](https://pubmed.ncbi.nlm.nih.gov/38029930/)): "the response group had a higher successful spermatogenesis rate (5.00% vs 48.72%, P = .002)". Female CHH patients do better than males ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)): "cumulative fertility outcomes in females with CHH on gonadotropin treatment ... are indistinguishable from those of reproductively normal females."

Prognostic biomarkers: inhibin B and AMH. No molecular prognostic marker is specific to KISS1 genotype.

### 12. Treatment

No treatment is specific to HH13. Because the lesion sits at the top of the axis, every downstream node is pharmacologically accessible.

| Intervention | NCIT | Role | Evidence |
|---|---|---|---|
| Testosterone, enanthate, cypionate | NCIT:C842, NCIT:C1511, NCIT:C47704, NCIT:C29536 | Virilisation, growth, bone accrual; does not induce spermatogenesis | [41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/), [42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/) |
| Estradiol, then estrogen-progestin | NCIT:C2295, NCIT:C274, NCIT:C1662 | Breast development, uterine growth reversing HP:0000013, menarche | CHH practice |
| hCG plus FSH or hMG | NCIT:C1898, NCIT:C94292, NCIT:C1234 | Sertoli maturation, testicular growth, spermatogenesis | [41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/), [42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/), [40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/) |
| Pulsatile GnRH (gonadorelin), 7 to 15 µg per pulse every 90 min | NCIT:C593 | Recruits the patient's own intact pituitary; restores pituitary architecture | [39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/), [42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/) |
| IVF, ICSI | NCIT:C15215, NCIT:C92707 | When induced sperm concentrations remain low | [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) |
| Orchidopexy | NCIT:C51757 | Cryptorchidism when present | CHH practice |
| Calcium, vitamin D | CHEBI:22984, CHEBI:27300 | Bone density support | CHH practice |
| Kisspeptin and kisspeptin analogues | - | <i class="fa-solid fa-flask"></i> Investigational | [42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/) |

[PMID: 42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/) summarises the hierarchy: "Gonadotropin therapy, particularly sequential follicle-stimulating hormone followed by luteinizing hormone or human chorionic gonadotropin, more directly promotes Sertoli-cell maturation, testicular growth, and spermatogenesis", while testosterone "does not induce testicular maturation or spermatogenesis".

Kisspeptin replacement is the mechanistically exact therapy for HH13 and the reason this rare disease matters beyond its four patients. The termination of the TAK-448 study (NCT02369796, n = 15) and the receptor biology point to the same design constraint: because kisspeptin "triggers prolonged signaling ... from the maintenance of a dynamic and active pool of KISS1R at the cell surface" ([PMID: 23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/)), continuous agonist exposure risks over-driving or desensitising the axis, and pulsatile delivery is what is now being pursued (NCT04648969, NCT05896293, NCT07224438).

<i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy or RNA therapy exists or is in trial, and none is warranted: peptide replacement is simpler than gene replacement for a secreted ligand.

<i class="fa-solid fa-circle-xmark"></i> No pharmacogenomic marker is established for any of these therapies in CHH.

Treatment algorithm: confirm CHH biochemically and exclude other pituitary deficits and acquired causes; in infancy, consider gonadotropins to mimic mini-puberty in boys with micropenis or cryptorchidism; at the developmentally appropriate age, induce puberty with escalating sex steroid doses; when fertility is desired, switch to hCG plus FSH, or to pulsatile GnRH where available, expecting 60 to 82% success over 8 to 15 months; if gonadotropins fail after 6 to 12 months, switch to pulsatile GnRH, which rescues about 61%; retest the axis off treatment periodically, because reversal occurs and has been documented in KISS1.

Adverse events from the 45-patient pulsatile GnRH series: gynaecomastia in 8, subcutaneous induration in 6, and allergic reaction ([PMID: 39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/)). Testosterone carries erythrocytosis risk; hCG can cause gynaecomastia through aromatisation.

### 13. Prevention

Primary prevention is limited to reproductive genetics. In populations with high consanguinity rates, pre-marital and pre-conception counselling reduces autosomal recessive disease as a class, and HH13 benefits as one of many conditions.

Secondary prevention is early recognition. The intervention that matters is shortening the diagnostic delay, so that puberty is induced at a developmentally appropriate age and bone mass accrual is not lost. Practical triggers: testicular volume under 4 mL at 14 years, no breast development by 13 years, and neonatal micropenis with cryptorchidism, each of which should prompt gonadotropin measurement.

Tertiary prevention: sex steroid replacement to prevent osteoporosis, DXA monitoring, calcium and vitamin D, and timely fertility treatment while testicular volume is favourable.

Genetic screening: population carrier screening is not indicated. Within a family with a known KISS1 genotype, cascade carrier testing, prenatal diagnosis and preimplantation genetic testing for monogenic disease are technically available and are the appropriate offer. Whether they are proportionate is a counselling question, because the condition is treatable, compatible with normal lifespan, and compatible with biological parenthood.

Risk stratification: consanguineous union plus an affected relative is the only meaningful stratifier. Offspring of two carriers: 25% affected. Offspring of an affected individual and a non-carrier: 0% affected, 100% carriers.

<i class="fa-solid fa-circle-xmark"></i> Immunisation, public health interventions, environmental interventions and prophylactic medication are not applicable.

Counselling points: autosomal recessive with 25% recurrence risk per pregnancy for carrier couples; parents are unaffected carriers; the condition is treatable and compatible with fatherhood and motherhood using standard fertility induction; reversal has been reported and the axis should be retested periodically; the disease name mentions anosmia but no KISS1 patient has had it.

### 14. Other species and natural disease

| Species | NCBI Taxon | KISS1 | KISS1R |
|---|---|---|---|
| Homo sapiens | 9606 | 3814 (chr 1) | 84634 (chr 19) |
| Pan troglodytes | 9598 | 457654 | 741289 |
| Macaca mulatta | 9544 | 574306 | 574305 |
| Mus musculus | 10090 | 280287 (chr 1) | 114229 (chr 10) |
| Rattus norvegicus | 10116 | 289023 (chr 13) | 78976 (chr 7) |
| Sus scrofa | 9823 | 100145896 (chr 9) | 733704 (chr 2) |
| Bos taurus | 9913 | 615613 | 528699 |
| Ovis aries | 9940 | 101107719 | 100144753 |
| Capra hircus | 9925 | 100860861 | 106502331 |
| Equus caballus | 9796 | 100054297 | - |
| Canis lupus familiaris | 9615 | 106558365 | 612374 |
| Felis catus | 9685 | 101083480 | 109497110 |
| Oryctolagus cuniculus | 9986 | 149122505 | 127489908 |
| Danio rerio | 7955 | kiss1 100134982 | kiss1ra 561898 |

KISS1 has an annotated entry in 298 species and KISS1R in 299.

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring kisspeptin-pathway disease is documented.** OMIA returns no entry for kisspeptin, KISS1 or hypogonadotropic hypogonadism in this pathway (queries returned HTTP 404). There is no VBO breed association. Every animal with the phenotype was engineered. This is a genuine negative finding and should be recorded as such.

Veterinary relevance runs the opposite way from human medicine: the pig KISS1 knockout was made as a route to immunocastration-free boar taint control, since KISS1-null boars show reduced adipose androstenone and skatole ([PMID: 39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/)). The target in livestock is deliberate induction of the phenotype.

Comparative pathology: the phenotype is conserved across mammals, with the mouse additionally revealing female variability that is not assessable in four human patients. Evolutionary conservation is strong and informative (F5): the decapeptide is conserved across 138 vertebrates with Asn115 invariant, and non-mammalian vertebrates use an RY-amide C-terminus where mammals use RF-amide. Teleosts have duplicated kiss genes and a milder reproductive phenotype, so zebrafish suits comparative endocrinology better than disease modelling.

<i class="fa-solid fa-circle-xmark"></i> No zoonotic potential and no cross-species transmission; this is a germline genetic disease.

### 15. Model organisms

| Model | Type | Recapitulation | Reference |
|---|---|---|---|
| Kiss1-/- mouse (d'Anglemont de Tassigny) | Constitutive KO | Absent sexual maturation, low LH/FSH/steroids, normal GnRH neuron anatomy, preserved LH response to kisspeptin | [17563351](https://pubmed.ncbi.nlm.nih.gov/17563351/) |
| Kiss1-/- mouse (Lapatto) | Constitutive KO | Same core phenotype, variable female expressivity, responds to metastin unlike Gpr54-/- | [17595229](https://pubmed.ncbi.nlm.nih.gov/17595229/) |
| Kiss1 conditional KO | Kisspeptin-neuron-specific | Pubertal failure, suppressed gonadotropins, ovarian atrophy | [32307336](https://pubmed.ncbi.nlm.nih.gov/32307336/) |
| Kiss1r^tm1.1(KOMP)Vlcg | Receptor KO, IMPC | 33 MP terms, reproductive plus skeletal and metabolic tail | IMPC |
| KISS1 knockout pig | CRISPR/Cas9, n = 78 | Hypogonadotropic hypogonadism, normal growth, reduced skatole | [39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/) |
| GT1-7 GnRH neurons, HEK293, CHO | In vitro | KISS1R signalling and trafficking | [23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/) |
| Nasal explant GnRH-1 neurons | Primary culture | Calcium oscillation and plateau-bursting | [18948403](https://pubmed.ncbi.nlm.nih.gov/18948403/) |
| Acute hypothalamic slices, GnRH-GFP mice | Ex vivo patch clamp | TRPC, Kir and I_sAHP effects | [23548613](https://pubmed.ncbi.nlm.nih.gov/23548613/), [22343183](https://pubmed.ncbi.nlm.nih.gov/22343183/) |
| mESC-derived KNDy neurons | In vitro differentiation | Kisspeptin, NKB and dynorphin expression with measurable kisspeptin secretion | [41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/) |

The newest in vitro system is relevant to future HH13 work ([PMID: 41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/)): "This is the first report demonstrating the differentiation of KNDy neurons from pluripotent stem cells, which can be applied to create cellular models for various diseases caused by KNDy peptide deficiency."

<i class="fa-solid fa-triangle-exclamation"></i> Model limitations: no p.Asn115Lys knock-in mouse exists and all published models are nulls, so the specific human allele has never been modelled. No model addresses anosmia, which is absent in both the human disease and the models. No model reproduces the reversal phenomenon. No patient-derived iPSC line or organoid model of HH13 exists. Models give no information about quality of life, psychosocial burden or treatment adherence.

Resources: MGI (Kiss1 MGI:2449007, Kiss1r MGI:2181479), IMPC and KOMP, IMSR, EMMA, MMRRC, RGD, ZFIN, Alliance of Genome Resources.

---

## Evidence base

| Theme | PMID | How it supports or challenges the findings |
|---|---|---|
| Index human pedigree | [22335740](https://pubmed.ncbi.nlm.nih.gov/22335740/) | Sole source of the HH13 phenotype set and of OMIM allelic variant 603286.0001 |
| Second KISS1 family | [41786302](https://pubmed.ncbi.nlm.nih.gov/41786302/) | Kozak variant c.-7C>T; documents full response to testosterone and hCG+FSH with fatherhood. Challenges strict recessiveness, since the variant was heterozygous |
| Third KISS1 family | [40480241](https://pubmed.ncbi.nlm.nih.gov/40480241/) | <i class="fa-solid fa-scale-balanced"></i> Reversal in homozygous frameshift carriers; challenges the assumption of an irreversible block |
| Outbred IHH screening | [20237166](https://pubmed.ncbi.nlm.nih.gov/20237166/) | "Only polymorphisms were found in the IHH group", matching the predicted absence of biallelic KISS1 inactivation without consanguinity |
| CHH exome prevalence | [38593951](https://pubmed.ncbi.nlm.nih.gov/38593951/) | KISS1 among 10 genes carrying P/LP variants in 19% of 158 patients; digenicity only 1.2% |
| Mouse ligand KO | [17563351](https://pubmed.ncbi.nlm.nih.gov/17563351/) | Defines the recapitulation and the branch point of intact GnRH neuron anatomy |
| Mouse ligand KO, second line | [17595229](https://pubmed.ncbi.nlm.nih.gov/17595229/) | Variable female expressivity; ligand-null responds to metastin where receptor-null does not |
| Conditional KO | [32307336](https://pubmed.ncbi.nlm.nih.gov/32307336/) | Localises the requirement to hypothalamic kisspeptin neurons |
| Pig KO | [39375014](https://pubmed.ncbi.nlm.nih.gov/39375014/) | Cross-species confirmation; heterozygotes normal, so no haploinsufficiency |
| Receptor coupling | [23070548](https://pubmed.ncbi.nlm.nih.gov/23070548/) | Gq/11 coupling, inactivating mutations cause HH, sustained signalling from a maintained surface pool |
| Second messengers | [18775460](https://pubmed.ncbi.nlm.nih.gov/18775460/) | Gq/11 to PLC to IP3 to Ca2+ to PKC sequence |
| Pharmacological confirmation | [31892569](https://pubmed.ncbi.nlm.nih.gov/31892569/) | Gq, PLC and PKC inhibitors each block kisspeptin action |
| Ion channels | [23548613](https://pubmed.ncbi.nlm.nih.gov/23548613/) | TRPC activation, Kir inhibition, PKC-dependent I_sAHP inhibition |
| Calcium coupling | [22343183](https://pubmed.ncbi.nlm.nih.gov/22343183/) | High-voltage-activated Ca2+ channel modulation via GPR54 |
| Bursting | [18948403](https://pubmed.ncbi.nlm.nih.gov/18948403/) | Kisspeptin converts quiescent GnRH-1 neurons to plateau-bursting |
| Peptide processing | [19817802](https://pubmed.ncbi.nlm.nih.gov/19817802/) | KISS1 precursor is cleaved to KP54, KP13 and KP10 |
| Pathway placement | [30205368](https://pubmed.ncbi.nlm.nih.gov/30205368/) | KISS1 product acts on GPR54/KISS1R to stimulate GnRH; mutations in both cause HH |
| Treatment, pulsatile GnRH | [39210488](https://pubmed.ncbi.nlm.nih.gov/39210488/) | 33/45 = 73.3% spermatogenesis; adverse event profile |
| Treatment, head to head | [40119359](https://pubmed.ncbi.nlm.nih.gov/40119359/) | 82.1% vs 75.8%, p = 0.356; GnRH faster by 2.4 months |
| Treatment, salvage | [38739523](https://pubmed.ncbi.nlm.nih.gov/38739523/) | 17/28 = 60.7% after failed gonadotropins |
| Treatment review | [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) | 75-80% in both modalities; female outcomes near normal |
| Early response predictor | [38029930](https://pubmed.ncbi.nlm.nih.gov/38029930/) | 1-month LH response stratifies success 48.72% vs 5.00% |
| Pituitary recovery | [42145763](https://pubmed.ncbi.nlm.nih.gov/42145763/) | Pituitary height 3.5 to 4.5 mm, testis 0.9 to 5.6 mL on pulsatile GnRH |
| Current practice | [42802581](https://pubmed.ncbi.nlm.nih.gov/42802581/) | Kisspeptin remains investigational; gonadotropins promote Sertoli maturation |
| Environment, energy | [24327738](https://pubmed.ncbi.nlm.nih.gov/24327738/), [23998663](https://pubmed.ncbi.nlm.nih.gov/23998663/) | Arcuate Kiss1 is the variable that tracks energy balance and fertility |
| Environment, fasting | [27212704](https://pubmed.ncbi.nlm.nih.gov/27212704/) | 72 h fast suppresses the kisspeptin to GnRH to gonadotropin chain |
| Environment, glucocorticoid | [42790775](https://pubmed.ncbi.nlm.nih.gov/42790775/) | Caloric restriction reduces preoptic Kiss1, blunted by Lepr-GR deletion |
| Environment, leptin | [24915437](https://pubmed.ncbi.nlm.nih.gov/24915437/) | Leptin action on Kiss1 cells is neither required nor sufficient |
| Environment, phthalate | [34049116](https://pubmed.ncbi.nlm.nih.gov/34049116/) | DEHP raises AVPV kisspeptin and advances puberty |
| Epigenetics | [25512707](https://pubmed.ncbi.nlm.nih.gov/25512707/) | Puberty-specific differential methylation of Kiss1 and Kiss1r promoters in rat |
| Prenatal circuit | [24599473](https://pubmed.ncbi.nlm.nih.gov/24599473/) | ARC kisspeptin to GnRH circuits are operative before birth |
| Cellular model | [41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/) | First differentiation of KNDy neurons from mouse embryonic stem cells |
| Receptor-side disease | [31885997](https://pubmed.ncbi.nlm.nih.gov/31885997/), [23349759](https://pubmed.ncbi.nlm.nih.gov/23349759/), [30124894](https://pubmed.ncbi.nlm.nih.gov/30124894/), [39262158](https://pubmed.ncbi.nlm.nih.gov/39262158/) | KISS1R/HH8 allele reports; the source of the p.Leu102Pro naming confusion, and evidence that pulsatile GnRH induces ovulation even with a fully inactivated receptor |
| Differential diagnosis | [39015932](https://pubmed.ncbi.nlm.nih.gov/39015932/), [42874314](https://pubmed.ncbi.nlm.nih.gov/42874314/), [41828698](https://pubmed.ncbi.nlm.nih.gov/41828698/), [35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/), [36602867](https://pubmed.ncbi.nlm.nih.gov/36602867/) | PSIS, hydrocephalus-related amenorrhoea, LEPRb, NHLH2 and SOX2 as alternative causes of the same presentation |

### Supported and refuted propositions

| Proposition | Status | Basis |
|---|---|---|
| HH13 is a ligand-level defect with intact downstream hardware | <i class="fa-solid fa-circle-check"></i> Supported | Normal GnRH neuron migration, innervation and content in Kiss1-null mice; preserved LH response to exogenous kisspeptin; pituitary recovery on pulsatile GnRH |
| Constraint in KISS1 is confined to the kisspeptin pharmacophore | <i class="fa-solid fa-circle-check"></i> Supported | Gene-wide missense Z 0.021 against 100% invariance of Asn115 across 138 vertebrates |
| Consanguinity is the dominant epidemiological determinant | <i class="fa-solid fa-circle-check"></i> Supported | 430-fold modelled risk increase; consanguineous ascertainment of the index pedigree; polymorphisms only in an outbred IHH cohort |
| HH13 is pharmacologically correctable at every node below the break | <i class="fa-solid fa-circle-check"></i> Supported | Documented fatherhood in a KISS1 variant carrier; 60.7 to 82.1% spermatogenesis induction across four cohorts |
| HH13 presents with anosmia, as the name implies | <i class="fa-solid fa-circle-xmark"></i> Refuted | HP:0000458 annotated 0/4; the name is a series artefact |
| The causal allele is p.Asn113Lys | <i class="fa-solid fa-circle-xmark"></i> Refuted | Codon arithmetic, OMIM 603286.0001, UniProt residue 115, and literature usage all give p.Asn115Lys |
| Gene-level missense tolerance argues against a missense mechanism | <i class="fa-solid fa-circle-xmark"></i> Refuted | Regional conservation analysis; constraint sits in 7% of the coding sequence |
| HH13 has a naturally occurring animal counterpart | <i class="fa-solid fa-circle-xmark"></i> Refuted | OMIA has no entry; all animal models are engineered |
| HH13 penetrance is irreversibly complete | <i class="fa-solid fa-scale-balanced"></i> Weakened | Reversal reported in two brothers with a homozygous KISS1 frameshift |
| Heterozygous KISS1 loss predisposes to functional hypothalamic amenorrhoea under energy deficit | <i class="fa-solid fa-circle-question"></i> Untested | Follows from the pathway topology; no carrier study exists |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The human phenotype rests on 4 patients in one publication. Every frequency statement carries very wide uncertainty, and the 0/4 anosmia finding, while the best available evidence, cannot exclude anosmia at low frequency in unascertained patients.

<i class="fa-solid fa-triangle-exclamation"></i> The epidemiological figures are modelled from gnomAD allele counts under Hardy-Weinberg with an inbreeding coefficient, and are not observed. They depend on which rare variants are counted as loss-of-function, and the 5% to 25% missense sensitivity analysis spans a 15-fold range in the resulting expected frequency.

<i class="fa-solid fa-triangle-exclamation"></i> Treatment outcome rates are borrowed from mixed-genotype CHH cohorts. No KISS1 patient series has been treated and reported as a group, so the 60.7 to 82.1% range is an expectation, not a measurement for this genotype.

<i class="fa-solid fa-triangle-exclamation"></i> Two steps of the causal chain, receptor occupancy and pulsatile portal GnRH delivery, are inferred because they are not measurable in living patients.

<i class="fa-solid fa-triangle-exclamation"></i> No functional assay of the p.Asn115Lys peptide was located. The molecular consequence of that specific substitution is argued from conservation and position, which is computational evidence and not demonstrated receptor binding or signalling data.

<i class="fa-solid fa-triangle-exclamation"></i> The c.-7C>T Kozak family was heterozygous for the KISS1 variant and also carried a heterozygous CHD7 variant, so that family does not cleanly support the autosomal recessive model and may represent oligogenic disease.

Complete absences in the record: no quality of life data, no transcriptomic, proteomic, metabolomic or epigenomic study of patient material, no patient-derived iPSC or organoid, no validated circulating biomarker of kisspeptin deficiency, no natural animal disease in OMIA, no newborn or carrier screening programme, and no Orphanet, MeSH or ICD code.

---

## Proposed follow-up

<i class="fa-solid fa-flask"></i> **1. Characterise synthetic Asn115Lys kisspeptin-10 in vitro.** Measure KISS1R binding affinity, Gq activation, inositol phosphate accumulation, calcium mobilisation and beta-arrestin recruitment against wild-type KP-10 in HEK293 and GT1-7 cells. This converts the central allele from likely pathogenic by inference to demonstrated loss of function, and it is the most tractable gap in the dossier.

<i class="fa-solid fa-pills"></i> **2. Enrol genotyped KISS1-null patients in a kisspeptin agonist trial.** They are the cleanest possible responders, since receptor and downstream machinery are intact. The phase 2 infrastructure already exists (NCT05896293, NCT07224438). Dosing must be pulsatile, given the maintained surface receptor pool and the termination of the continuous-exposure TAK-448 study.

<i class="fa-solid fa-circle-question"></i> **3. Test whether KISS1 heterozygotes are predisposed to functional hypothalamic amenorrhoea under energy deficit.** A 50% reduction in ligand dose interacting with a pathway that is itself nutritionally gated is the one plausible carrier phenotype, and it is untested. Targeted KISS1 sequencing in athletes and in patients with functional hypothalamic amenorrhoea would answer it.

<i class="fa-solid fa-clock"></i> **4. Determine whether KISS1 patients show mini-puberty.** Serial LH, FSH, testosterone, inhibin B and AMH in the first six months of life in a newly ascertained family would refine the critical window for infant gonadotropin therapy. Murine data show the kisspeptin-GnRH circuit is wired before birth ([PMID: 24599473](https://pubmed.ncbi.nlm.nih.gov/24599473/)), so the window should exist.

<i class="fa-solid fa-magnifying-glass"></i> **5. Re-examine the reversal phenomenon in KISS1.** Reversal in a homozygous frameshift carrier implies a kisspeptin-independent route to GnRH pulsatility. If real, that is a finding about the normal physiology of the axis as much as about this disease. Longitudinal hormone profiling off treatment in the reported brothers is the direct test.

<i class="fa-solid fa-dna"></i> **6. Resolve the ClinVar nomenclature conflict formally.** Submit a request to merge VCV000030349 and VCV003381872 under NM_002256.4:c.345C>G (p.Asn115Lys), so that a single founder-family allele stops appearing as two.

<i class="fa-solid fa-microscope"></i> **7. Build a KNDy neuron model of the human allele.** The mESC-derived KNDy differentiation protocol ([PMID: 41736118](https://pubmed.ncbi.nlm.nih.gov/41736118/)) makes a patient-genotype cellular model feasible for the first time, allowing measurement of kisspeptin secretion and peptide processing from an Asn115Lys precursor in the cell type where it matters.


## Artifacts

- [OpenScientist final report](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Hypogonadotropic_Hypogonadism_13_With_Or_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 46 |
| On topic | 20 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39375014` *(abstract only)*: "These data indicate that knocking out KISS1 causes hypogonadotropic hypogonadism but does not negatively affect growth in pigs. Only one KISS1 allele is needed for normal g[rowth]"
  - closest text in source: "These data indicate that knocking out KISS1 causes hypogonadotropic hypogonadism but does not negatively affect growth in pigs"
- `PMID:18775460` *(abstract only)*: "The KISS1 gene encodes a hydrophobic 145-amino acid protein that is cleaved into a 54-amino acid protein, kisspeptin-54 or KP54. Shorter kisspeptins also exist, such as kisspeptin-10 (KP10) and kisspeptin-13 (KP13)."
  - closest text in source: "Kisspeptins, a family of peptide products derived from the KiSS-1 gene, activate their cognate receptor GPR54 in various target tissues to exert disparate functions, including inhibition of tumor metastasis and control of reproductive function"
- `PMID:23998663` *(abstract only)*: "Thus, in states of severely altered energy balance (either negative or positive), fertility is compromised, as is Kiss1 expression in the arcuate nucleus."
  - closest text in source: "Yet, much debate has arisen recently on whether the putative actions of leptin on the Kiss1 system are actually indirect and/or may primarily target Kiss1-independent pathways, such as those originating from the ventral premmamilary nucleus"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42939508` (3 mentions) - Hormonal Regulation of Sertoli and Leydig Cell States in Non-Obstructive Azoospermia: A Critical Narrative Review.
  - shared terms: human

Weighed against this report's own most characteristic terms: `kiss1`, `class`, `fa-solid`, `kisspeptin`, `hh13`, `patient`, `gnrh`, `kiss1r`, `disease`, `gonadotropin`, `human`, `neuron`, `allele`, `receptor`, `gene`, `exist`, `puberty`, `chh`, `functional`, `normal`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 95 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 7 |
| Terms whose name was checked | 14 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013915` (3 mentions) - the report calls it "MONDO"; MONDO calls it **hypogonadotropic hypogonadism 13 with or without anosmia**
- `HP:0000458` (4 mentions) - the report calls it "<i class="fa-solid fa-circle-xmark"></i> Anosmia"; HP calls it **Anosmia**
- `DOID:0090073` (2 mentions) - the report calls it "DOID"; DOID calls it **hypogonadotropic hypogonadism 13 with or without anosmia**
- `GO:0008528` (1 mention) - the report calls it "KISS1R"; GO calls it **G protein-coupled peptide receptor activity**
- `NCIT:C593` (1 mention) - the report calls it "Pulsatile GnRH (gonadorelin), 7 to 15 µg per pulse every 90 min"; NCIT calls it **Recombinant Interleukin**
- `NCIT:C51757` (1 mention) - the report calls it "Orchidopexy"; NCIT calls it **Excision of Soft Tissue**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `UMLS`, `MGI`.