---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T11:42:05.276987'
end_time: '2026-12-05T12:32:52.626325'
duration_seconds: 3047.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 12
  mondo_id: MONDO:0957819
  category: Mendelian
  causal_genes: ADAMTS15
  omim_id: OMIM:620545
  synonyms: DA12; ADAMTS15-related distal arthrogryposis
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
provider_job_id: 96167793-dc3d-49c4-833e-217110e4519c
provider_job_url: https://www.openscientist.io/job/96167793-dc3d-49c4-833e-217110e4519c
run_metadata:
  job_id: 96167793-dc3d-49c4-833e-217110e4519c
citation_count: 19
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:28099287
  relevance_assessed: 26
  on_topic: 4
  off_topic: 1
  off_topic_references:
  - PMID:39682243
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 106
  verified: 99
  not_found: 1
  obsolete: 1
  unverifiable: 5
  confabulation_rate: 0.01
  labels_checked: 28
  labels_matching: 18
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: NCIT:C92953
    reported_labels:
    - Serial casting (Ponseti-type)
    ontology_label: Allergen Unit for Ambrosia artemisiifolia
  - term_id: NCIT:C51771
    reported_labels:
    - Percutaneous Achilles tenotomy
    ontology_label: Total Laryngectomy
  - term_id: NCIT:C51692
    reported_labels:
    - Tendon lengthening or release
    ontology_label: Skin Biopsy
  - term_id: NCIT:C15300
    reported_labels:
    - Osteotomy
    ontology_label: Photodynamic Therapy
  - term_id: NCIT:C51714
    reported_labels:
    - Spinal fusion
    ontology_label: RXRA wt Allele
  - term_id: NCIT:C51830
    reported_labels:
    - Orchiopexy
    ontology_label: Laboratory Technologist
  labels_variant: 4
  unresolved_terms:
  - NCIT:C51703
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  unresolvable_prefixes:
  - OMIM
  - GARD
  - MGI
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 23
artifact_sources:
  openscientist_artifacts_zip: 23
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 12
- **MONDO ID:** MONDO:0957819 (if available)
- **Causal gene(s):** ADAMTS15
- **OMIM:** OMIM:620545
- **Synonyms:** DA12; ADAMTS15-related distal arthrogryposis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 12** covering all of the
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

# Distal arthrogryposis type 12 (MONDO:0957819, OMIM:620545): a connective-tissue arthrogryposis caused by biallelic loss of the versicanase ADAMTS15

## Summary

Distal arthrogryposis type 12 (DA12) is an autosomal recessive congenital contracture syndrome caused by biallelic loss-of-function variants in **ADAMTS15** (HGNC:16305, NCBI Gene 170689, Ensembl ENSG00000166106, UniProt Q8TE58, cytoband 11q24.3), a secreted, furin-activated zinc metalloproteinase of the ADAMTS proteoglycanase clade that cleaves versican V1 at the 441E-A442 bond. The gene assignment is unambiguous and does not depend on the serial number in the disease name: NCBI Gene lists "DA12" as an official alias of ADAMTS15, and four ClinVar alleles state "Arthrogryposis, distal, type 12" as their condition. DA12 is distinct from the other 16 distal arthrogryposis entries, which are caused by sarcomeric genes (TPM2, MYH3, MYH8, MYBPC1, MYL11, TNNI2, TNNT3), a mechanosensory channel (PIEZO2), or neuronal genes (ECEL1, NALCN, MET).

The entire clinical description of DA12 rests on one publication, Boschann et al. 2022 ([PMID: 35962790](https://pubmed.ncbi.nlm.nih.gov/35962790/)), which reported 5 affected individuals from 4 unrelated consanguineous families: "We identified homozygous rare variant alleles of ADAMTS15 in 5 affected individuals from 4 unrelated consanguineous families presenting with congenital flexion contractures of the interphalangeal joints and hypoplastic or absent palmar creases." Everything downstream in OMIM, HPO, MONDO and MedGen propagates from that report. This investigation added computational and database evidence on top of it across five iterations, producing 12 recorded findings, four of which are negative results.

Three results give DA12 its mechanistic identity. **ADAMTS15 is a fibro-adipose and vascular connective-tissue gene.** Across 54 GTEx v8 tissues it is highest in visceral omental adipose (31.0 TPM), breast mammary tissue (26.8), subcutaneous adipose (26.4), fallopian tube (23.4) and tibial artery (21.2), while adult skeletal muscle sits at 1.35 TPM, rank 37 of 54. **Population constraint falls on the substrate and the activator, not on the enzyme:** VCAN has LOEUF 0.230 with pLI 1.000 and LoF z = 10.91, FURIN 0.299, ADAMTS1 0.317, while ADAMTS15 is 0.587 with pLI 0.016. That is the genetic signature of a redundantly buffered enzyme, and it explains both the recessive inheritance and the absence of any limb phenotype in the Adamts15 single-knockout mouse. **DA12 is phenotypically the most distinct of the 17 distal arthrogryposis subtypes**, with a maximum HPO profile Jaccard similarity of 0.154 to any other subtype and 12 exclusive terms, separated by sensory and axial features rather than by the contracture itself.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. DA12 is an autosomal recessive connective tissue disorder caused by biallelic ADAMTS15 variants

Boschann et al. identified homozygous rare ADAMTS15 alleles in 5 affected individuals from 4 unrelated consanguineous families using family-based rare variant genomics, exome sequencing and disease-specific panel sequencing ([PMID: 35962790](https://pubmed.ncbi.nlm.nih.gov/35962790/); erratum [PMID: 36853234](https://pubmed.ncbi.nlm.nih.gov/36853234/)). The paper states the conclusion directly: "our findings provide evidence that rare biallelic recessive trait variants in ADAMTS15 cause a novel autosomal recessive connective tissue disorder". ClinVar carries five small variants annotated to this condition: c.123C>G p.(Tyr41Ter) Pathogenic, c.1903-2A>G Pathogenic, c.1903-2A>C Likely pathogenic, c.2281G>A p.(Gly761Ser) Pathogenic, and c.2715C>G p.(Cys905Trp) Likely pathogenic, all on transcript NM_139055.4.

The gene occupies GRCh38 chr11:130,448,635-130,476,645, has 9 exons, canonical transcript ENST00000299164, and encodes a 950-residue, 103,287 Da protein. DA12 is the only distal arthrogryposis subtype whose causal gene encodes a secreted extracellular matrix protease. Every other subtype with an established mechanism involves a sarcomeric, mechanosensory or neuronal protein, which places the DA12 lesion in the muscle and tendon connective tissue compartment and outside the contractile apparatus.

### <i class="fa-solid fa-heart-pulse"></i> F2. The HPO phenotype spectrum has 29 terms, a fully penetrant hand phenotype, and no intellectual disability

{{figure:plot_1.png|caption=HPO phenotype annotations for OMIM:620545 with per-patient frequencies from the single source report of 5 affected individuals. The gradient runs from a fully penetrant hand phenotype through lower limb and axial features to craniofacial and visceral findings at 20 to 50 percent.}}

The HPO annotation set for OMIM:620545 contains 29 terms, all derived from the n = 5 cohort. Six are fully penetrant at 5/5: congenital finger flexion contractures HP:0005879, absent distal interphalangeal creases HP:0001032, tapered distal phalanges HP:0009884, clinodactyly of the 5th finger HP:0004209, hand muscle atrophy HP:0009130, and congenital onset HP:0003577. Five are 4/5: ankle flexion contracture HP:0006466, knee flexion contracture HP:0006380, Achilles tendon contracture HP:0001771, low-set ears HP:0000369, thoracic kyphosis HP:0002942. Four are 3/5: scoliosis HP:0002650, spinal rigidity HP:0003306, dental crowding HP:0000678, hypoesthesia HP:0033748. At 40 to 50 percent: cryptorchidism HP:0000028, inguinal hernia HP:0000023, strabismus HP:0000486, palmar hyperhidrosis HP:0006089, high palate HP:0000218. At 20 to 25 percent: mitral valve prolapse HP:0001634, hypertelorism HP:0000316, ptosis HP:0000508, agenesis of maxillary incisor HP:0200160, talipes equinovarus HP:0001762, hydrocele testis HP:0000034, acroparesthesia HP:0031006. Intellectual disability HP:0001249 is explicitly excluded at 0/5. Inheritance is HP:0000007.

The source report states that "Radiographic investigations showed physiological interphalangeal joint morphology. Additional features included knee, Achilles tendon, and toe contractures, spinal stiffness, scoliosis, and orthodontic abnormalities." Normal joint bone morphology combined with hand muscle atrophy and absent flexion creases points to prenatal soft-tissue restriction of movement rather than a primary bone or joint dysplasia. Palmar and interphalangeal creases form where skin folds during fetal movement at 8 to 12 weeks, so their absence is a direct marker of reduced fetal finger flexion from early gestation.

### <i class="fa-solid fa-dna"></i> F3. ADAMTS15 constraint matches recessive loss-of-function disease with unaffected carriers

gnomAD v4 constraint for ENSG00000166106 gives 35 observed pLoF against 79.06 expected, o/e = 0.443 (90% CI 0.338-0.587, LOEUF 0.587), pLI = 0.0156, LoF z = 4.20. Missense o/e is 1.004 (1,324 observed against 1,318.7 expected) with z = -0.063, the exact neutral expectation.

The DA12 alleles are absent or ultra-rare. c.123C>G, c.1903-2A>G, c.1903-2A>C and c.2715C>G are all absent from gnomAD v4. c.2281G>A (p.Gly761Ser, rs754451064) has exome AC 3 / AN 1,461,210, AF 2.05e-06, 0 homozygotes (2 non-Finnish European, 1 Finnish). That rarity satisfies ACMG PM2 for all five.

Two consequences follow. A pLI near zero with 35 pLoF alleles tolerated in the heterozygous state rules out haploinsufficiency, so carriers are unaffected and the disease needs two hits. The complete absence of missense constraint means ACMG PP3 for p.Gly761Ser and p.Cys905Trp cannot rest on regional constraint in this gene.

### <i class="fa-solid fa-microscope"></i> F4. The mechanism: a furin-activated cell-surface versicanase in Osr1-positive perimuscular limb mesenchyme

{{figure:plot_2.png|caption=The five reported DA12 alleles mapped onto the ADAMTS15 domain architecture. The nonsense allele falls in the propeptide, the two splice-acceptor alleles at the TSR-1 to spacer boundary, and the two missense alleles in the spacer and TSR-3. None alters the catalytic zinc site.}}

The protein has a signal peptide at 1-17, a propeptide at 18-212 carrying the furin site RAKR212, an M12B catalytic domain at 218-427 with active site Glu362 and zinc ligands His361, His365 and His371, a disintegrin-like domain at 428-515, and TSP type-1 repeats at 516-571, 839-895 and 896-949, with a spacer region at 701-838.

Dancevic et al. ([PMID: 24220035](https://pubmed.ncbi.nlm.nih.gov/24220035/)) established the activation and catalytic steps: "We report propeptide processing of the ADAMTS15 zymogen by furin activity, identifying RAKR(212)↓ as a major furin cleavage site within the prodomain. ADAMTS15 was localized on the cell surface, activated extracellularly, and required propeptide processing before cleaving V1 versican at position (441)E↓A(442)." The same paper puts the enzyme in the right place at the right time: "In the mouse embryo, Adamts15 was expressed in the developing heart at E10.5 and E11.5 days post-coitum and in the musculoskeletal system from E13.5 to E15.5 days post-coitum, where it was co-localized with hyaluronan."

Stupka et al. ([PMID: 23233679](https://pubmed.ncbi.nlm.nih.gov/23233679/)) supplied the cellular consequence: "Reducing the levels of Adamts5 mRNA in vitro impaired myoblast fusion, which could be rescued with catalytically active but not the inactive forms of ADAMTS5 or ADAMTS15", and "the expansion of a hyaluronan and versican-rich matrix was observed upon reducing the levels of Adamts5 mRNA in myoblasts."

Boschann et al. localized expression to the correct compartment: "A perimuscular and peritendinous expression was evident in in situ hybridization in the developing mouse limb. In accordance, RNAscope analysis detected a significant coexpression with Osr1, but not with markers for skeletal muscle or joint formation."

### <i class="fa-solid fa-chart-column"></i> F5. Carrier frequency is 1 in 3,416 but outbred birth incidence is under 1 in 46 million, so consanguinity drives essentially all cases

{{figure:plot_5.png|caption=Cumulative high-confidence ADAMTS15 pLoF allele frequency by gnomAD v4 ancestry group, with derived carrier rates. No group shows founder enrichment; all sit within 6-fold of the global rate of 1 in 3,416.}}

From gnomAD v4 exomes (4,322 ADAMTS15 variants, 193 high-confidence pLoF after LOFTEE filtering, summed AC 214 / AN 1,461,884), the cumulative pLoF allele frequency is q = 1.464e-04. Hardy-Weinberg gives a carrier rate 2q = 2.93e-04 (1 in 3,416) and a pLoF/pLoF birth incidence q² = 2.14e-08 (1 in 46.7 million) under random mating.

Per-ancestry carrier rates: East Asian 1 in 2,206, Admixed American 1 in 2,485, Finnish 1 in 2,968, South Asian 1 in 3,081, non-Finnish European 1 in 3,453, African/African-American 1 in 5,580, Ashkenazi Jewish 1 in 13,068. No founder enrichment is measurable anywhere.

All 5 reported individuals were homozygous and all 4 families were consanguineous. The gap between a 1 in 3,400 carrier rate and the handful of reported families shows the disease is found almost exclusively through parental consanguinity, which raises homozygosity far above the random-mating expectation. No Orphanet identifier exists for DA12; MONDO:0957819 cross-references are OMIM:620545, GARD:0026879 and MedGen:1847896 (UMLS C5882704) only.

### <i class="fa-solid fa-dna"></i> F6. Gly761 and Cys905 are near-invariant across 195 vertebrate orthologues

{{figure:plot_3.png|caption=Conservation of the two DA12 missense residues against the ADAMTS15 protein-wide distribution. Gly761 is identical in 188 of 188 aligned orthologues; Cys905 in 180 of 181.}}

{{figure:plot_4.png|caption=Per-residue conservation profile of ADAMTS15 across 195 vertebrate orthologues with the protein-wide histogram. Domain mean identities range from 0.902 for the metalloprotease domain down to 0.650 for TSR-2.}}

Ensembl Compara protein alignments for 195 one-to-one and one-to-many vertebrate orthologues (human to fish and amphibians) were parsed per human residue. **Gly761 is identical in 188/188 aligned orthologues (100.0%)**, placing it in the top conservation percentile; only 4.1% of the 949 scorable residues are at least this conserved (empirical P = 0.041). **Cys905 is identical in 180/181 (99.4%, 88th percentile)** and sits inside TSP type-1 repeat 3, whose mean per-site identity is only 0.725, making it a strong local outlier within a poorly conserved domain. Tyr41 is conserved in only 86/124 (69.4%, 31st percentile), which is expected and irrelevant because c.123C>G acts through transcript loss rather than residue identity.

Domain-level mean identities: metalloprotease 0.902, spacer/Cys-rich 0.847, TSR-1 0.830, disintegrin 0.808, TSR-3 0.725, prodomain 0.673, TSR-2 0.650. Protein-wide median per-site identity is 0.910.

Since gnomAD shows no missense constraint at all in this gene, cross-species conservation supplies the evidence that population depletion cannot, and supports PP3 for both missense alleles. Loss of Cys905 removes one partner of a disulfide pair in a thrombospondin type-1 repeat, which are stabilised by three conserved disulfides, so p.Cys905Trp predicts misfolding of the C-terminal TSR module with retention or loss of ECM binding. That step is inferred from structure, not assayed.

### <i class="fa-solid fa-circle-xmark"></i> F7. Negative result: the Adamts15 single-knockout mouse does not model DA12

IMPC data for Adamts15 (MGI:2449569, line Adamts15-tm1.1(KOMP)Vlcg, homozygous) return only 3 significant phenotype calls across the full broad-based pipeline.

| Phenotype | MP term | p |
|---|---|---|
| Male infertility (gross findings, male) | MP:0001925 | 0.0 |
| Abnormal auditory brainstem response (18 kHz threshold) | MP:0004738 | 2.9e-06 |
| Increased circulating insulin (males) | MP:0002079 | 2.0e-05 |

The limbs/digits/tail, skeleton, craniofacial, cardiovascular, growth/size and nervous system top-level categories are all explicitly recorded as not significant. Six independent mutant alleles exist (2 Velocigene targeted, 4 endonuclease-mediated from GemPharmatech, Shanghai Model Organisms Center and Osaka University), so this is not a single-line artefact.

The explanation is functional redundancy within the ADAMTS proteoglycanase clade. Dancevic et al. observed it directly: "Our findings show overlapping sites of Adamts15 expression with other members of ADAMTS proteoglycanases during embryonic development, suggesting possible cooperative roles during embryogenesis, consistent with other ADAMTS proteoglycanase combinatorial knock-out mouse models."

One convergence is worth noting without claiming mechanism: the mouse male infertility call sits alongside cryptorchidism in 2 of 4 human male patients and hydrocele in 1 of 4.

### <i class="fa-solid fa-chart-column"></i> F8. DA12 is the most phenotypically distinct of the 17 distal arthrogryposis subtypes

{{figure:plot_6.png|caption=Clustered Jaccard similarity heatmap of HPO profiles across all 17 OMIM distal arthrogryposis subtypes, with DA12 outlined. Its maximum similarity to any other subtype is 0.154.}}

HPO annotation profiles were retrieved for all 17 OMIM entries whose names begin "Arthrogryposis, distal" and compared pairwise by Jaccard similarity of term sets. DA12 (28 terms) reaches a maximum of **J = 0.154** to DA1A/TPM2 (8 shared terms), with DA1C/MYL11 at 0.137, DA2A Freeman-Sheldon/MYH3 at 0.129 (12 shared terms, the largest raw overlap but diluted by that entry's 77 terms), and DA10 at 0.000.

Twelve HPO terms are annotated to DA12 and to no other DA subtype.

| HPO | Label |
|---|---|
| HP:0033748 | Hypoesthesia |
| HP:0031006 | Acroparesthesia |
| HP:0003306 | Spinal rigidity |
| HP:0002942 | Thoracic kyphosis |
| HP:0001771 | Achilles tendon contracture |
| HP:0006466 | Ankle flexion contracture |
| HP:0009130 | Hand muscle atrophy |
| HP:0009884 | Tapered distal phalanges of finger |
| HP:0006089 | Palmar hyperhidrosis |
| HP:0001634 | Mitral valve prolapse |
| HP:0000034 | Hydrocele testis |
| HP:0200160 | Agenesis of maxillary incisor |

Seven features annotated in 6 or more of the 17 subtypes are absent from DA12: camptodactyly HP:0012385 (9/17), short stature HP:0004322 (9/17), narrow mouth HP:0000160 (8/17), distal arthrogryposis HP:0005684 (8/17), adducted thumb HP:0001181 (6/17), micrognathia HP:0000347 (6/17), rocker bottom foot HP:0001838 (6/17). Inheritance splits 13 autosomal dominant against 4 autosomal recessive (DA12/ADAMTS15, DA1C/MYL11, DA5D/ECEL1, and the PIEZO2 recessive proprioception form).

The shared core of the group is the contracture itself, so the contracture carries almost no diagnostic information. What separates DA12 is the accompanying sensory and axial phenotype. A clinician anchoring on the Hall DA1 or DA2 gestalt will miss it.

### <i class="fa-solid fa-chart-line"></i> F9. ADAMTS15 is a fibro-adipose and vascular gene: adult skeletal muscle ranks 37 of 54

{{figure:plot_7.png|caption=ADAMTS15 expression across 54 GTEx v8 tissues with the proteoglycanase clade in DA12-relevant tissues. Skeletal muscle sits at 1.35 TPM, rank 37 of 54, while adipose and artery exceed 20 TPM.}}

GTEx v8 median gene-level TPM for ENSG00000166106.3 across 54 tissues: visceral omental adipose 31.0, breast mammary 26.8, subcutaneous adipose 26.4, fallopian tube 23.4, tibial artery 21.2, coronary artery 19.4, kidney medulla 16.7, bladder 16.1, thyroid 15.2, lung 14.3, heart atrial appendage 13.5, tibial nerve 10.9 (rank 12). Median across all tissues is 3.17 TPM. Skeletal muscle is 1.35 TPM, rank 37 of 54, roughly 23-fold below the top tissue. Heart left ventricle is 7.8, skin 5.6, uterus 5.2, ovary 2.4, brain cortex 0.43, whole blood 0.02.

Cross-tissue Spearman correlation with pathway partners (n = 54 tissues):

| Gene | rho | p |
|---|---|---|
| TIMP3 | +0.872 | 9.0e-18 |
| ADAMTS1 | +0.867 | 2.5e-17 |
| ADAMTS9 | +0.832 | 6.8e-15 |
| ADAMTS5 | +0.717 | 1.1e-09 |
| ADAMTS4 | +0.687 | 9.5e-09 |
| FURIN | +0.520 | 5.5e-05 |
| VCAN | +0.511 | 7.8e-05 |
| ACAN | +0.344 | 0.011 |
| ADAMTS8 | +0.286 | 0.036 |
| ADAMTS20 | -0.477 | 2.7e-04 |

The enzyme, its endogenous inhibitor TIMP3, its activating convertase FURIN and its substrate VCAN are co-deployed in the same tissues, which identifies a regulated proteolytic module. In every tissue examined ADAMTS1 exceeds ADAMTS15 by a wide margin (tibial nerve 254.7 against 10.9; tibial artery 450.8 against 21.2; skeletal muscle 37.2 against 1.4), and ADAMTS20 is essentially absent from adult tissue at 0.0 TPM throughout. The 10 to 30-fold ADAMTS1 excess gives a direct explanation for the knockout mouse result in F7.

{{figure:plot_8.png|caption=Bgee anatomical and developmental expression calls for ADAMTS15 in human and mouse. The output is dominated by propagated high-level anatomy terms and adds little beyond the GTEx profile.}}

### <i class="fa-solid fa-dna"></i> F10. Constraint concentrates on the substrate and the activator, not on the enzyme

{{figure:plot_9.png|caption=gnomAD v4 LOEUF across the versican-processing module and all distal arthrogryposis genes. VCAN at 0.230 and FURIN at 0.299 are far more constrained than ADAMTS15 at 0.587.}}

gnomAD v4 constraint across 21 genes, ranked by LOEUF within the versican-processing module:

| Gene | LOEUF | pLI | LoF z | obs/exp pLoF |
|---|---|---|---|---|
| VCAN | 0.230 | 1.000 | 10.91 | 44 / 245.5 |
| FURIN | 0.299 | 1.000 | 6.39 | |
| ADAMTS1 | 0.317 | 1.000 | 6.23 | |
| ADAMTS9 | 0.489 | 0.025 | 7.94 | |
| **ADAMTS15** | **0.587** | **0.016** | **4.20** | **35 / 79.1** |
| TIMP3 | 0.606 | | | |
| ADAMTS4 | 0.747 | | | |
| ADAMTS5 | 0.832 | | | |
| ADAMTS20 | 0.966 | | | |
| ADAMTS8 | 0.983 | | | |

Distal arthrogryposis genes: MYBPC1 0.445 (pLI 1.000), MET 0.459 (0.999), NALCN 0.577, PIEZO2 0.579, MYH3 0.632, MYL11 0.741, MYH8 0.819, TNNI2 0.826, TNNT3 0.877, TPM2 0.880, ECEL1 1.021.

Versican, the substrate, is the single most LoF-constrained gene in the 21-gene set (z = 10.91). Furin, the activating convertase, and ADAMTS1, the dominant paralogue, are also pLI 1.000. ADAMTS15 itself is not. Losing the enzyme is survivable because four other clade members cleave the same substrate; losing the substrate or the activation machinery is not.

<i class="fa-solid fa-circle-xmark"></i> **Negative result within this analysis:** LOEUF does not separate dominant from recessive DA genes. Dominant genes (n = 9) have median LOEUF 0.632 (IQR 0.577-0.826) against recessive genes including ADAMTS15 (n = 3) at median 0.741, Mann-Whitney U = 9, one-sided p = 0.241. Constraint alone cannot predict inheritance mode for a new candidate DA gene. With 9 against 3 genes this test has very low power and rules out only a large effect.

### <i class="fa-solid fa-flask"></i> F11. The biochemical steps of the causal chain are experimentally established

Four papers close the gap between an ADAMTS15 null allele and a limb contracture without requiring any inferred step at the biochemical level.

Dancevic et al. ([PMID: 24220035](https://pubmed.ncbi.nlm.nih.gov/24220035/)) define activation and catalysis, quoted in F4 above, and place the enzyme in the musculoskeletal system at E13.5 to E15.5 co-localized with hyaluronan.

Stupka et al. ([PMID: 23233679](https://pubmed.ncbi.nlm.nih.gov/23233679/)) supply catalytic-activity-dependent rescue of myoblast fusion, and add: "The addition of inactive ADAMTS5, ADAMTS15, or full-length V1 versican effectively impaired myoblast fusion." The rescue experiment is the load-bearing evidence, because recombinant ADAMTS15 substitutes for ADAMTS5 and the effect depends on catalytic activity. That interchangeability is exactly what predicts a normal single-knockout mouse alongside an affected human with no functional ADAMTS15.

Demircan et al. ([PMID: 25101296](https://pubmed.ncbi.nlm.nih.gov/25101296/)) document clade compensation in vivo: "These data indicate that aggrecan and brevican proteolysis is compensated in Adamts4-/- or Adamts5-/- mice by ADAMTS proteoglycanase family members but a threshold of versican proteolysis is sensitive to the loss of a single ADAMTS proteoglycanase."

Binder et al. ([PMID: 32354091](https://pubmed.ncbi.nlm.nih.gov/32354091/)) confirm the substrate relationship in human tissue: "ADAMTS-15 was found to be expressed in human prostate cancer biopsies with evidence of co-localization with VCAN and its bioactive cleavage fragment versikine."

### <i class="fa-solid fa-dna"></i> F12. All five alleles spare the catalytic zinc site; the missense changes hit substrate-binding exosites

Against the UniProt Q8TE58 feature table, Tyr41 lies in the propeptide, the c.1903-2 acceptor site lies between TSR-1 and the spacer, Gly761 lies inside the spacer region (701-838), and Cys905 lies inside TSR-3 (896-949). **None of the five alleles alters the catalytic domain or the zinc-coordinating histidines His361, His365 and His371.**

Tyr41Ter and the two c.1903-2 acceptor-site changes are null or near-null alleles. Gly761Ser and Cys905Trp act on the ancillary C-terminal region, which in ADAMTS proteoglycanases carries the exosites that dock the substrate and anchor the enzyme to the cell surface and matrix; the catalytic domain alone cleaves versican poorly. Both missense alleles are best read as functional nulls by loss of substrate engagement or loss of secretion, which fits the recessive loss-of-function model and fits a gene with exactly neutral missense constraint but deeply conserved affected residues.

The remaining ADAMTS15 ClinVar content is 156 variants of uncertain significance, 18 pathogenic, 12 likely benign, 5 likely pathogenic, and a large set of 11q24.3-25 copy-number losses and gains assigned to 11q partial monosomy (Jacobsen) syndrome, Paris-Trousseau thrombocytopenia and distal trisomy 11q rather than to DA12. **A practical consequence for diagnostic laboratories:** ADAMTS15 sits inside the commonly deleted 11q24.3-25 interval, so a chromosomal microarray showing a terminal 11q loss supplies one null allele by deletion, and DA12 in such a patient requires a second sequence-level variant in trans. The 11q deletion alone is reported under Jacobsen syndrome.

UniProt curates GO:0007520 myoblast fusion, GO:0022617 extracellular matrix disassembly, GO:0030198 extracellular matrix organization, GO:0004222 metalloendopeptidase activity, GO:0008270 zinc ion binding, GO:0031012 extracellular matrix and GO:0009986 cell surface for this protein. The curated GO:0007520 annotation is the formal ontology link between this gene and muscle development.

---

## Mechanistic model

### Ordered causal chain

Evidence level is stated per step. "Demonstrated" means directly shown for ADAMTS15 or for the versicanase clade. "Inferred" means a reasoned step consistent with the data but not directly tested in this disease. "Speculative" means no supporting experiment exists.

1. **Biallelic loss-of-function variants in ADAMTS15** (p.Tyr41Ter, c.1903-2A>G, c.1903-2A>C, p.Gly761Ser, p.Cys905Trp) **lead to** absence of functional ADAMTS15 protein, through nonsense-mediated decay, aberrant splicing, or loss of substrate engagement and secretion. *(Demonstrated at the genetic level. The functional consequence of the two missense alleles is inferred from domain position, not assayed.)*
2. Absence of functional protein **results in** loss of a furin-activated, cell-surface-tethered secreted versicanase. The zymogen is normally processed by furin at RAKR212 and activated extracellularly before it can act. *(Demonstrated in vitro, PMID 24220035.)*
3. Loss of this activity **leads to** failure to cleave versican V1 at the 441E-A442 bond, so versikine is not released and the intact proteoglycan remains in place. *(Demonstrated in vitro, PMID 24220035; substrate relationship confirmed in human tissue, PMID 32354091.)*
4. Uncleaved versican **results in** persistence and expansion of the hyaluronan-rich, versican-rich provisional pericellular matrix in Osr1-positive perimuscular and peritendinous limb mesenchyme during E11.5 to E15.0 in mouse. *(Demonstrated in mouse and in C2C12 cells, PMID 24220035, PMID 23233679, PMID 35962790.)*

The chain then branches.

5a. The persistent versican-rich matrix **impedes myoblast fusion** (GO:0007520), producing fewer and smaller multinucleated myotubes. *(Demonstrated in vitro in C2C12 cells, PMID 23233679; inferred for human fetal limb muscle, where it has not been tested.)*

5b. In parallel, the same uncleared matrix in peritendinous, perimuscular and paraspinal connective tissue **leads to** failure of normal tendon and joint-capsule remodelling. *(Inferred. ADAMTS15 expression in fibro-adipose and perivascular connective tissue supports it; no direct experiment exists.)*

5c. In a third branch, versican-rich matrix around the developing peripheral nerve and its sheath **may lead to** altered sensory axon development or mechanotransduction. *(Speculative. Tibial nerve expression of 10.9 TPM in GTEx is the only supporting evidence, and it is the only candidate explanation for the hypoesthesia and acroparesthesia.)*

6a. Reduced myotube formation and altered connective tissue **lead to** reduced fetal limb movement. *(Inferred. This is the standard model for the distal arthrogryposis group but no fetal movement data exist for the five reported DA12 patients.)*

6b. Reduced movement during joint cavitation and capsule formation **results in** fixed congenital contractures at the fingers, ankles and knees, with absent or shallow flexion creases, together with spinal rigidity and thoracic kyphosis from the axial connective-tissue component. *(Inferred from the group mechanism; the clinical endpoint is directly observed.)*

6c. The nerve branch, if real, **results in** hypoesthesia and acroparesthesia. *(Speculative.)*

7. Steps 6a to 6c together **constitute** the clinical presentation of DA12.

A fourth element runs alongside the whole chain: **four paralogues (ADAMTS1, ADAMTS4, ADAMTS5, ADAMTS9) cleave the same substrate**, and ADAMTS1 is present at 10 to 30-fold higher levels than ADAMTS15 in every tissue measured. Compensation is partial, so a human with no ADAMTS15 crosses a threshold while a mouse lacking only Adamts15 does not.

```dot
digraph DA12 {
  rankdir=LR;
  node [shape=box, style=rounded];
  "Biallelic ADAMTS15\nLoF variants" -> "No functional\nversicanase";
  "No functional\nversicanase" -> "Versican V1\n441E-A442\nuncut";
  "Versican V1\n441E-A442\nuncut" -> "Hyaluronan and\nversican matrix\npersists";
  "Hyaluronan and\nversican matrix\npersists" -> "Impaired\nmyoblast fusion";
  "Hyaluronan and\nversican matrix\npersists" -> "Tendon and capsule\nremodelling fails";
  "Hyaluronan and\nversican matrix\npersists" -> "Peripheral nerve\nmatrix altered" [style=dashed];
  "Impaired\nmyoblast fusion" -> "Reduced fetal\nlimb movement" [style=dashed];
  "Tendon and capsule\nremodelling fails" -> "Reduced fetal\nlimb movement" [style=dashed];
  "Reduced fetal\nlimb movement" -> "Congenital distal\ncontractures,\nabsent creases";
  "Tendon and capsule\nremodelling fails" -> "Spinal rigidity,\nthoracic kyphosis";
  "Peripheral nerve\nmatrix altered" -> "Hypoesthesia,\nacroparesthesia" [style=dashed];
  "ADAMTS1, ADAMTS4,\nADAMTS5, ADAMTS9\npartial compensation" -> "Versican V1\n441E-A442\nuncut" [style=dashed];
}
```

{{figure:plot_10.png|caption=Summary figure. Panel A maps the five DA12 alleles onto the ADAMTS15 domain architecture, showing that none hits the catalytic zinc site. Panel B draws the causal chain with evidence levels, branching at step 5 into myoblast fusion, peritendinous connective tissue and peripheral nerve.}}

### Evidence level by step

| Step | Claim | Evidence type | Level |
|---|---|---|---|
| 1 | Biallelic LoF variants cause the disease | Human clinical, genetic | <i class="fa-solid fa-circle-check"></i> Demonstrated |
| 1 | Missense alleles are functional nulls | Computational, structural | <i class="fa-solid fa-circle-question"></i> Inferred |
| 2 | Furin activation at RAKR212 | In vitro | <i class="fa-solid fa-circle-check"></i> Demonstrated |
| 3 | Versican V1 cleavage at 441E-A442 | In vitro, human tissue | <i class="fa-solid fa-circle-check"></i> Demonstrated |
| 4 | Matrix persists in limb mesenchyme | Model organism, in vitro | <i class="fa-solid fa-circle-check"></i> Demonstrated |
| 5a | Myoblast fusion impaired | In vitro (C2C12) | <i class="fa-solid fa-circle-check"></i> Demonstrated |
| 5b | Tendon remodelling fails | None direct | <i class="fa-solid fa-circle-question"></i> Inferred |
| 5c | Peripheral nerve involvement | GTEx expression only | <i class="fa-solid fa-triangle-exclamation"></i> Speculative |
| 6a | Fetal akinesia in human DA12 | None | <i class="fa-solid fa-circle-question"></i> Inferred |
| 6b | Contractures at birth | Human clinical | <i class="fa-solid fa-circle-check"></i> Observed endpoint |

---

## Section-by-section disease characteristics

### 1. Disease information

DA12 is a Mendelian, congenital-onset disorder of multiple distal joint contractures, affecting the interphalangeal joints, ankles and knees, with absent or hypoplastic palmar creases, spinal rigidity and thoracic kyphosis, and sensory complaints that are unusual in this disease family.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0957819, "arthrogryposis, distal, type 12" |
| OMIM | 620545 (phenotype) |
| MedGen | 1847896, UMLS C5882704 |
| GARD | GARD:0026879 |
| Orphanet | **No entry exists** |
| ICD-10 | No DA12-specific code. Q74.3 (arthrogryposis multiplex congenita) and Q68.8 apply |
| ICD-11 | LB98.0 (arthrogryposis multiplex congenita) is the nearest applicable term |
| MeSH | No DA12-specific descriptor. D001176 (Arthrogryposis) applies at group level |
| Gene | HGNC:16305, NCBI Gene 170689, ENSG00000166106, UniProt Q8TE58 |

Synonyms: DA12; arthrogryposis, distal, type 12; ADAMTS15-related distal arthrogryposis.

All information derives from aggregated disease-level resources (OMIM, HPO, ClinVar, MONDO) that trace back to a single published family report of 5 individuals. There is no registry, no EHR-derived cohort and no natural-history study.

### 2. Etiology

The cause is purely genetic: biallelic loss-of-function variants in ADAMTS15. There is no infectious, toxic or acquired route to this diagnosis. The mechanism is loss of function, which follows from the allelic spectrum and the recessive inheritance.

**Genetic risk factors.** The causal variants are listed in section 4. **Consanguinity** is the dominant risk factor: with a carrier frequency near 1 in 3,416 and an outbred pLoF/pLoF birth incidence near 1 in 46.7 million, first-cousin mating (F = 1/16) raises the expected homozygote frequency by roughly three orders of magnitude. Family history of an affected sibling confers a 25% recurrence risk. No susceptibility loci exist; no GWAS has been performed and the GWAS Catalog contains no DA12 entry.

**Modifier genes.** None demonstrated. <i class="fa-solid fa-lightbulb"></i> On mechanism, the strongest candidates are the paralogues that cleave the same bond (ADAMTS1, ADAMTS4, ADAMTS5, ADAMTS9, ADAMTS20), the substrate VCAN, the activating convertase FURIN, and the inhibitor TIMP3. Interindividual variation in ADAMTS1 dosage is the most plausible, because ADAMTS1 exceeds ADAMTS15 by 10 to 30-fold in every GTEx tissue. This is a hypothesis, not an observation.

**Environmental risk factors.** None known or expected. Age, sex, lifestyle and occupational exposure have no demonstrated role. Sex distribution in the single reported family set was mixed.

**Protective factors.** None identified, genetic or environmental. Higher constitutive expression of a compensating clade paralogue would be protective on mechanism, but no such allele has been described.

**Gene-environment interactions.** No data. CTD lists chemical-gene interactions for ADAMTS15 from toxicogenomic screens, none connected to arthrogryposis. No GxE interaction has been proposed or tested.

### 3. Phenotypes

The full HPO term list with frequencies is given in F2 above and in its figure. Onset is congenital throughout (HP:0003577). Phenotype types break down as follows.

**Physical manifestations and clinical signs**, which make up the bulk of the phenotype: finger flexion contractures HP:0005879, absent distal interphalangeal creases HP:0001032, tapered distal phalanges HP:0009884, clinodactyly HP:0004209, hand muscle atrophy HP:0009130, ankle HP:0006466 and knee HP:0006380 flexion contractures, Achilles tendon contracture HP:0001771, talipes equinovarus HP:0001762, thoracic kyphosis HP:0002942, scoliosis HP:0002650, spinal rigidity HP:0003306, low-set ears HP:0000369, high palate HP:0000218, hypertelorism HP:0000316, ptosis HP:0000508, strabismus HP:0000486, dental crowding HP:0000678, agenesis of maxillary incisor HP:0200160, cryptorchidism HP:0000028, inguinal hernia HP:0000023, hydrocele testis HP:0000034, mitral valve prolapse HP:0001634, palmar hyperhidrosis HP:0006089.

**Symptoms** reported by patients: acroparesthesia HP:0031006. **Clinical sign on examination:** hypoesthesia HP:0033748.

**Behavioral changes:** none. Intellectual disability HP:0001249 is explicitly annotated as excluded at 0/5.

**Laboratory abnormalities:** none reported. No specific biochemical abnormality, enzyme assay result or biomarker exists for DA12. Creatine kinase values were not reported.

**Severity and progression.** Severity is moderate: the contractures are fixed and functionally limiting but are not of the lethal fetal akinesia deformation sequence type. The contractures themselves are stable after birth. The axial features (kyphosis, scoliosis, spinal rigidity) are the components that can worsen through growth, by analogy with the wider arthrogryposis population.

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No DA12-specific quality-of-life data exist. No EQ-5D, SF-36 or PROMIS measurement has been published. The nearest evidence is a cohort of 114 children with arthrogryposis multiplex congenita, of whom 49 had distal arthrogryposis ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)): "Children with DA had less involvement of the proximal joints than those in the two other groups. Contractures and deformities of the foot and ankle were the most prevalent, affecting 91.5% with Amyoplasia, 85.7% with DA and 83.3% in the Other category." The same study reports "98% of participants with DA were independent ambulators" and "most children with DA were independent in self-care and transfers at the most recent follow-up." Extrapolating, the expected burden in DA12 falls on hand function for self-care and on the cumulative load of repeated orthopaedic procedures, with ambulation relatively preserved.

### 4. Genetic and molecular information

Covered in detail in F1, F3, F6 and F12 above. The five alleles:

| HGVS (NM_139055.4) | Protein | Type | ClinVar | Classification | Domain |
|---|---|---|---|---|---|
| c.123C>G | p.(Tyr41Ter) | nonsense | VCV002584761 | Pathogenic | propeptide |
| c.1903-2A>G | splice acceptor | splice | VCV002584762 | Pathogenic | TSR-1 / spacer boundary |
| c.1903-2A>C | splice acceptor | splice | VCV004277881 | Likely pathogenic | TSR-1 / spacer boundary |
| c.2281G>A | p.(Gly761Ser) | missense | VCV002584763 | Pathogenic | spacer region |
| c.2715C>G | p.(Cys905Trp) | missense | VCV002584764 | Likely pathogenic | TSP type-1 repeat 3 |

**Variant classification evidence.** PM2 is satisfiable for all five (absent, or AF 2.05e-06 with 0 homozygotes in 1.46M alleles). PVS1 applies to Tyr41Ter and the splice-acceptor alleles. PP3 for the missense alleles cannot rest on regional constraint (missense o/e 1.004, z = -0.063) and must come from cross-species conservation, which is strong (Gly761 100% invariant across 188 orthologues, empirical P = 0.041; Cys905 99.4% across 181).

**Somatic versus germline.** All DA12 variants are germline. ADAMTS15 appears in somatic cancer contexts as a putative tumour suppressor ([PMID: 32354091](https://pubmed.ncbi.nlm.nih.gov/32354091/)), unrelated to DA12.

**Epigenetic information.** No data. No DNA methylation, histone modification or chromatin study of ADAMTS15 in DA12 exists. No episignature has been defined.

**Chromosomal abnormalities.** ADAMTS15 lies inside the commonly deleted 11q24.3-25 interval. ClinVar holds many pathogenic terminal 11q losses spanning the gene, reported under Jacobsen syndrome (MONDO:0008173), Paris-Trousseau thrombocytopenia and distal trisomy 11q, not under DA12. Hemizygosity for ADAMTS15 alone does not cause DA12.

### 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** DA12 is a monogenic recessive disease with complete dependence on genotype. No toxin, radiation, pollutant or occupational exposure has been associated with it. No lifestyle factor (smoking, diet, exercise, alcohol) has an established relationship. No pathogen causes or triggers it.

One caveat applies to the disease group rather than to DA12: acquired fetal akinesia from maternal causes (oligohydramnios, uterine constraint, maternal myasthenia gravis with transplacental anti-AChR antibody, maternal muscle relaxant exposure) produces an arthrogryposis phenocopy. These are differential diagnoses for the presentation, not contributors to DA12.

### 6. Mechanism and pathophysiology

The ordered causal chain, the Graphviz diagram and the evidence-level table are in the "Mechanistic model" section above.

**Molecular pathways.** The pathway is extracellular matrix proteolysis. Reactome places this activity under "Degradation of the extracellular matrix" (R-HSA-1474228) and "ECM proteoglycans" (R-HSA-3000178). No Wnt, MAPK, mTOR or PI3K-AKT involvement has been demonstrated. A secondary signalling consequence is plausible because versikine is bioactive, but no versikine-dependent signalling event has been tied to DA12.

**Cellular processes.** GO:0007520 myoblast fusion, GO:0022617 extracellular matrix disassembly, GO:0030198 extracellular matrix organization, GO:0007517 muscle organ development. Apoptosis, autophagy, cell-cycle dysregulation and inflammation have no established role.

**Protein dysfunction.** Loss of function by three routes: no protein (nonsense, splice), loss of substrate docking (spacer missense), loss of folding or secretion (TSR-3 cysteine missense). No aggregation, no proteotoxicity, no gain of function. No experimental structure exists in the PDB; AlphaFold model AF-Q8TE58-F1 is available. InterPro and Pfam assignments: PF01421 (Reprolysin/M12B), PF00200 (disintegrin), PF00090 (TSP type-1).

**Metabolic changes, immune involvement, epigenetic changes.** No data for any of these in DA12. No reported alteration of energy, lipid or amino-acid metabolism; no autoimmunity, immunodeficiency or chronic inflammation; no epigenetic change.

**Tissue damage mechanisms.** Tissue is not damaged in the sense of injury. The lesion is a failure of developmental matrix turnover. The nearest applicable concept is fibrosis, and the wider literature documents fibrous replacement of muscle in a related condition: in Freeman-Burian syndrome, "White fibrous tissue within histologically normal muscle fibres and complete replacement of muscle by fibrous tissue, which behaves like tendinous tissue, are observed" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)). Whether DA12 muscle shows the same change is unknown; no DA12 muscle biopsy has been published.

**Molecular profiling.** GTEx v8 gives the adult human tissue distribution (F9). No DA12 patient transcriptome, proteome, metabolome or lipidome exists, and there is no GEO series for DA12. No single-cell or spatial transcriptomics data specific to DA12 exist. In the general limb-development literature the relevant cell population is the Osr1-positive irregular connective tissue mesenchyme of the limb bud, which the source paper identified directly by RNAscope. DepMap CRISPR knockout data show ADAMTS15 is non-essential across cancer cell lines, consistent with redundancy; no DA12-relevant screen exists.

**Cell types.** CL:0000056 myoblast, CL:0000515 skeletal muscle myoblast, CL:0000057 fibroblast, CL:0002372 skeletal muscle myotube, CL:0000136 adipocyte, CL:0000359 vascular associated smooth muscle cell, CL:0000499 stromal cell, CL:0008019 mesenchymal cell.

### 7. Anatomical structures affected

**Organ level, primary:** the musculoskeletal system. UBERON:0002101 limb, UBERON:0002102 forelimb, UBERON:0002103 hindlimb, UBERON:0003842 limb mesenchyme, UBERON:0001134 skeletal muscle tissue, UBERON:0000043 tendon, UBERON:0002217 synovial joint, UBERON:0001434 skeletal system. **Axial:** UBERON:0001130 vertebral column, UBERON:0000915 thoracic segment of trunk.

**Secondary systems:** cardiovascular (UBERON:0004151 mitral valve, from HP:0001634), peripheral nervous system (UBERON:0000010, from hypoesthesia and acroparesthesia), reproductive (UBERON:0000473 testis, from cryptorchidism and hydrocele), abdominal wall (UBERON:0000060, from inguinal hernia), craniofacial (UBERON:0001716 secondary palate, UBERON:0001690 ear, UBERON:0001711 eyelid), integumentary (UBERON:0001511 skin of palm, from palmar hyperhidrosis).

**Tissue level.** The affected tissue type is connective tissue (UBERON:0002384), specifically the dense irregular and loose connective tissue of the limb, tendon and perimysium, and the fibro-adipose compartment. This follows directly from the GTEx profile in F9 and from the Osr1 co-expression result. Muscle tissue is affected as a consequence of impaired myoblast fusion.

**Subcellular level.** GO:0031012 extracellular matrix, GO:0005576 extracellular region, GO:0009986 cell surface, GO:0005615 extracellular space. The protein transits GO:0005789 endoplasmic reticulum membrane and GO:0005802 trans-Golgi network, where furin processing occurs, before reaching the cell surface. No intracellular organelle is pathologically involved.

**Localization and lateralization.** Bilateral and broadly symmetric, as expected for a germline matrix enzyme deficiency acting throughout limb development. Distal predominance is the defining distributional feature: fingers, ankles and knees are affected while hips, shoulders and elbows are relatively spared, matching the group-level observation that children with DA "had less involvement of the proximal joints" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)).

### 8. Temporal development

**Onset.** Congenital (HP:0003577), 5/5. The contractures originate in fetal life. The developmental window is E11.5 to E15.0 in mouse limb mesenchyme per the source report, and E13.5 to E15.5 for musculoskeletal expression co-localized with hyaluronan per [PMID: 24220035](https://pubmed.ncbi.nlm.nih.gov/24220035/), with an earlier cardiac window at E10.5 to E11.5 that aligns with the mitral valve finding. The onset pattern is insidious and prenatal: there is no acute event, and the deformity accumulates from reduced movement during joint cavitation and capsule formation.

**Progression.** Chronic and lifelong, non-progressive at the level of the primary lesion. The enzyme deficiency is permanent but the developmental window during which it does harm closes before birth. No formal staging system exists for DA12 or for distal arthrogryposis generally. The contractures are static; the axial deformity can progress during growth spurts, and joint function can deteriorate with disuse or improve with treatment.

**Patterns.** No spontaneous remission. Treatment-induced improvement in range of motion is achievable. Two critical periods exist, of opposite kinds. The **pathogenic** critical period is prenatal and already closed at birth, which is why no postnatal molecular therapy could reverse an established contracture. The **therapeutic** critical period is the first months and years of life, when connective tissue is most responsive to serial casting and stretching. This asymmetry is the central fact of DA12 management.

### 9. Inheritance and population

**Epidemiology.** <i class="fa-solid fa-triangle-exclamation"></i> No prevalence or incidence figure has been published. Orphanet has no entry and GBD does not disaggregate distal arthrogryposis subtypes. Fewer than 10 affected individuals are described in the literature. The computational estimate in F5 stands in place of observed data: carrier frequency near 1 in 3,416, outbred birth incidence near 1 in 46.7 million for pLoF/pLoF genotypes.

**Inheritance.** Autosomal recessive, HP:0000007. Only 4 of 17 distal arthrogryposis OMIM entries are recessive, so a recessive pedigree points away from the common DA subtypes. Penetrance appears complete in the reported families but cannot be quantified from 5 individuals in 4 kindreds. Expressivity is variable for the minor features (ptosis, cryptorchidism, mitral valve prolapse, each 1 to 2 of 5) and consistent for the distal contractures (5/5). Genetic anticipation is not applicable: DA12 is not a repeat-expansion disorder. Germline mosaicism has not been reported and is of limited counselling relevance for a recessive disease. No founder effect is established; the reported variants are private to the families described. Carrier frequency is approximately 1 in 3,416, and gnomAD constraint (pLI 0.016) corroborates directly that heterozygous loss is under negligible selection.

**Population demographics.** No ethnic group has an established excess; per-ancestry carrier rates range only from 1 in 2,206 (East Asian) to 1 in 13,068 (Ashkenazi Jewish), within 6-fold of the global rate. No endemic area. Distribution is expected to track regional consanguinity rates rather than allele frequency. No sex bias is expected for an autosomal recessive disorder; cryptorchidism and hydrocele testis are male-limited manifestations and do not imply differential susceptibility. Congenital onset with lifelong duration means affected individuals occur at all ages.

### 10. Diagnostics

**Laboratory tests.** No diagnostic laboratory test exists and no specific biochemical abnormality has been described. Creatine kinase (LOINC 2157-6) is measured in the arthrogryposis workup to exclude myopathy and would be expected normal or near-normal, although it has not been reported in DA12.

**Biomarkers.** None. <i class="fa-solid fa-lightbulb"></i> A mechanistically motivated candidate is the ratio of cleaved versican neoepitope to intact versican in tissue, measurable with the antibodies used in the hepatic fibrosis study, which reported "decreases in versican V0 and V1 cleavage products (G1-DPEAAE(1401) and G1-DPEAAE(441))" ([PMID: 26752747](https://pubmed.ncbi.nlm.nih.gov/26752747/)). This has never been tested in DA12 and is a research proposal, not a clinical test.

**Imaging.** Plain radiography of the hands, feet and spine; the source report found physiological interphalangeal joint morphology, which is itself diagnostically useful because it excludes primary joint dysplasia. Spine radiography through growth for scoliosis and kyphosis (Cobb angle). Echocardiography given mitral valve prolapse. No DA12-specific imaging signature has been described.

**Functional tests.** Goniometric range-of-motion measurement at each affected joint is the primary functional assessment and the primary treatment-response endpoint. Pulmonary function testing is indicated when thoracic kyphosis and spinal rigidity are significant.

**Electrophysiology.** EMG and nerve conduction studies are part of the general arthrogryposis workup to distinguish neurogenic from myopathic from connective-tissue causes. <i class="fa-solid fa-circle-question"></i> Given hypoesthesia in 3/5 and acroparesthesia in 1/5, sensory nerve conduction study is specifically indicated in DA12. No DA12 electrophysiology data have been published, which is the clearest single gap, since the test would probe branch 5c of the mechanism directly.

**Biopsy and pathology.** No DA12 muscle or skin biopsy has been reported. On mechanism, the expected findings are increased versican and hyaluronan in the interstitium by immunohistochemistry with reduced DPEAAE neoepitope staining. Muscle biopsy is not required for diagnosis once the genotype is known.

**Genetic testing.** Genetic testing is the only definitive diagnostic route. The recommended approach is **exome or genome sequencing with trio analysis**, filtered for homozygous and compound heterozygous variants, in a child with congenital distal contractures and a consanguineous or recessive family history. All five reported alleles are exonic or at canonical splice sites and detectable by exome sequencing. WGS adds deep intronic and structural variant coverage and resolves the terminal 11q deletion case. <i class="fa-solid fa-triangle-exclamation"></i> **ADAMTS15 is a recent addition and is absent from many commercial arthrogryposis and neuromuscular panels**, which were designed around TPM2, MYH3, MYH8, TNNI2, TNNT3, MYBPC1, PIEZO2 and ECEL1. Verify panel content before ordering; a negative panel does not exclude DA12. Single-gene testing is appropriate only for cascade testing once a familial variant is known. Chromosomal microarray is relevant because of the 11q24.3-25 interval but cannot diagnose DA12 alone. Karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing are not applicable.

**Omics-based diagnostics.** <i class="fa-solid fa-arrow-right"></i> RNA sequencing of patient fibroblasts or muscle has real utility for the two c.1903-2 splice-acceptor alleles, to confirm the splicing consequence and assign PVS1 strength. No such study has been published. Proteomics, metabolomics, epigenomics and liquid biopsy have no established role.

**Clinical criteria and differential diagnosis.** No society guidelines or standardized criteria exist. Diagnosis rests on congenital distal contractures plus biallelic ADAMTS15 variants. The differential is quantitatively informative (F8). Features pointing toward DA12:

| Feature | Interpretation |
|---|---|
| Autosomal recessive pedigree, consanguinity | Excludes 13 of 17 DA subtypes |
| Hypoesthesia, acroparesthesia | DA12-exclusive; the PIEZO2 recessive form has sensory features but with marked proprioceptive loss and ataxia |
| Spinal rigidity, thoracic kyphosis | DA12-exclusive |
| Achilles tendon and ankle flexion contracture | DA12-exclusive emphasis |
| Absent palmar and interphalangeal creases with normal joint radiographs | Points to prenatal soft-tissue restriction |
| Absence of camptodactyly and adducted thumb | Argues against DA1 and DA2 |
| Absence of narrow mouth, micrognathia, whistling face | Argues against DA2A Freeman-Sheldon |
| Absence of short stature | Argues against 9 of 17 subtypes |

Other conditions to exclude: amyoplasia (sporadic, symmetric, proximal and distal involvement); arthrogryposis from fetal akinesia of maternal or mechanical cause; congenital myasthenic syndromes; Escobar syndrome (CHRNG, with pterygia); Bethlem myopathy and Ullrich congenital muscular dystrophy (COL6A1/2/3), the closest connective-tissue mimics; AFF3-related KINSSHIP syndrome, where "Pathogenic variants in AFF3 degron motif were identified as a cause of KINSSHIP syndrome" presenting with "distal contractures at birth and neurodevelopmental delay" ([PMID: 42499216](https://pubmed.ncbi.nlm.nih.gov/42499216/)), separable from DA12 by the CNS involvement that DA12 lacks; biallelic MYH3 disease, since recessive inheritance in distal arthrogryposis has also been reported there ([PMID: 41562327](https://pubmed.ncbi.nlm.nih.gov/41562327/)); and Jacobsen syndrome if 11q deletion is found. The general etiological workup for arthrogryposis is set out in [PMID: 29914754](https://pubmed.ncbi.nlm.nih.gov/29914754/): "The diagnostic process must be rigorous and coordinated within a multidisciplinary team, following a shared protocol for analysis."

**Screening.** Newborn screening is not applicable: DA12 is clinically apparent at birth, has no biochemical marker, and has no treatment whose benefit depends on presymptomatic detection. ADAMTS15 is not on standard expanded carrier screening panels, and inclusion is not currently justified given the rarity. Cascade screening within an affected family by targeted testing for known familial variants is appropriate.

### 11. Outcome and prognosis

<i class="fa-solid fa-triangle-exclamation"></i> **Direct DA12 outcome data do not exist.** No survival, mortality, disability or quality-of-life measurement has been published. What follows is drawn from the distal arthrogryposis group and labelled as such.

**Survival and mortality.** Distal arthrogryposis without CNS involvement or respiratory compromise is compatible with normal life expectancy. Nothing in the DA12 phenotype (no reported respiratory failure, intellectual disability excluded at 0/5) suggests excess mortality. No DA12-specific survival rate, life expectancy or mortality figure is available.

The one quantified risk in this population is perioperative. A review of 45 patients with arthrogryposis multiplex congenita and 16 with distal arthrogryposis across 369 anaesthetics found "no significant difference in intraoperative hyperthermia or hypermetabolic events (odds ratio [OR], 0.94; 95% confidence interval [CI], 0.36-2.47; P = .90)" ([PMID: 28099287](https://pubmed.ncbi.nlm.nih.gov/28099287/)). The same study found "Children with AMC were more likely to have difficult IV access (OR, 7.1; 95% CI, 1.81-27.90; P = .005)", with additional evidence for difficult airway management (OR 4.06, 95% CI 1.01-16.39, P = .049) and hemodynamic instability (OR 4.22, 95% CI 1.03-17.26, P = .045).

**Morbidity and function.** From the 114-child AMC cohort including 49 with DA: "98% of participants with DA were independent ambulators" and "Children with DA had less involvement of the proximal joints than those in the two other groups" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)). Expected functional outcome in DA12 is independent ambulation in most patients, with hand function as the main limitation and the axial features adding a burden not shared by other DA subtypes. No ICF-coded disability data, no EQ-5D, SF-36 or PROMIS values exist for DA12.

**Complications.** Expected by mechanism and analogy: recurrence of foot deformity after correction; progressive scoliosis and thoracic kyphosis through growth, with restrictive lung disease if severe; joint stiffness from disuse; chronic pain; and the cumulative morbidity of repeated surgery. Mitral valve prolapse requires echocardiographic follow-up.

**Recovery potential.** The primary lesion is not recoverable, since it occurred in fetal life. Range of motion is partially recoverable. <i class="fa-solid fa-scale-balanced"></i> The evidence here is mixed and specifically relevant: in a retrospective cohort of 95 children, "Significant reduction in proximal interphalangeal joint contractures were found in children with camptodactyly following conservative treatment, but were not significant in children with distal arthrogryposis", and "Contractures in children with distal arthrogryposis were found to have higher association with skin and soft tissue deficiencies than children with camptodactyly" ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)). That study concludes "Camptodactyly and distal arthrogryposis may require different hand therapy treatment." The soft-tissue deficiency finding fits the DA12 mechanism directly and warns that conservative hand therapy alone does less in DA than in isolated camptodactyly.

**Prognostic factors.** No validated prognostic model or biomarker exists. Factors expected to matter, by analogy: severity and number of joints involved at birth, age at which treatment begins, presence of progressive scoliosis, and adherence to stretching and orthotic regimens. Genotype-phenotype correlation cannot be assessed with 5 patients.

### 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> **There is no disease-modifying or curative treatment for DA12.** No drug, gene therapy, cell therapy or RNA therapy exists, is in trial, or has been proposed. Management is supportive, rehabilitative and surgical, identical to the management of distal arthrogryposis generally. No treatment study has ever enrolled a DA12 patient.

**Pharmacotherapy.** No disease-modifying drug. Symptomatic: analgesia for post-operative and chronic musculoskeletal pain (NCIT:C15632 Analgesic Therapy). Botulinum toxin A (NCIT:C1058) is used adjunctively in paediatric contracture management to reduce dynamic muscle pull during casting; its evidence base in arthrogryposis is weak and its rationale is poor in DA12 specifically, where the contracture is connective-tissue-based.

**Pharmacogenomics.** No DA12-specific consideration. PharmGKB contains no ADAMTS15 entry. The relevant anaesthetic point is that malignant hyperthermia risk is not elevated ([PMID: 28099287](https://pubmed.ncbi.nlm.nih.gov/28099287/)), so standard agents including volatile anaesthetics are not contraindicated on the basis of the arthrogryposis diagnosis alone.

**Advanced therapeutics.** None exist and none is plausible as currently conceived. The reason is mechanistic: the pathogenic window closed before birth, so postnatal restoration of ADAMTS15 cannot reverse an established contracture. Any molecular therapy would have to act in utero during the second-trimester equivalent window, which is not currently feasible. This constraint is stronger than the rarity of the disease.

**Surgical and interventional.**

| Intervention | NCIT | Notes |
|---|---|---|
| Serial casting (Ponseti-type) | NCIT:C92953 | First line for talipes equinovarus, begun in the neonatal period |
| Percutaneous Achilles tenotomy | NCIT:C51771 | Standard adjunct to Ponseti casting |
| Tendon lengthening or release | NCIT:C51692 | For fixed Achilles and ankle flexion contractures |
| Osteotomy | NCIT:C15300 | For residual bony deformity in older children |
| Spinal fusion | NCIT:C51714 | For progressive scoliosis or kyphosis |
| Orchiopexy | NCIT:C51830 | For cryptorchidism |
| Herniorrhaphy | NCIT:C51703 | For inguinal hernia |

Timing principle: non-operative treatment first and early, surgery reserved for deformity that resists casting or recurs. The Freeman-Burian experience gives a warning that applies to operating on fibrous-replaced tissue: "Operative procedures and techniques that do not account for the unique problems of the muscle and fibrous tissue replacement have poor clinical and functional outcomes" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)). Whether DA12 muscle shows the same fibrous replacement is unknown, but the warning fits a disease whose mechanism is matrix turnover failure.

**Supportive and rehabilitative.** Physical therapy including passive stretching (NCIT:C15688), occupational therapy for hand function and self-care (NCIT:C15316), orthotic device fitting including ankle-foot orthoses, hand splints and night splints (NCIT:C50104), rehabilitation (NCIT:C15393), assistive device provision (NCIT:C50148), pain management (NCIT:C15346). Conservative management is the primary modality. Lifelong stretching and splinting are required because gains regress when treatment stops. The SickKids cohort recommends "interweaving interdisciplinary collaboration to provide conservative and surgical intervention is recommended for children with distal arthrogryposis" ([PMID: 42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/)).

**Experimental treatments.** No clinical trial has ever been registered for DA12. ClinicalTrials.gov contains no ADAMTS15 or DA12 interventional study. There are no NCT identifiers to report.

**Treatment outcomes.** No DA12-specific response rate exists. Group-level evidence from hand surgery in Freeman-Sheldon syndrome: of 18 hands evaluated in 9 patients, 15 were operated, "Good results were achieved in five hands and fair results in 10. There were no cases of useless hands" ([PMID: 12792532](https://pubmed.ncbi.nlm.nih.gov/12792532/)). Adverse events are the standard surgical and anaesthetic risks, with difficult airway and venous access elevated in arthrogryposis and malignant hyperthermia not elevated.

**Treatment strategy.** Establish the genetic diagnosis; begin serial casting and stretching in the neonatal period; fit orthoses and maintain a lifelong home stretching programme; add tenotomy or tendon lengthening for resistant foot deformity; monitor the spine radiographically through growth and fuse if curves progress; echocardiographic surveillance for mitral valve prolapse; sensory assessment given the hypoesthesia; repair hernia and cryptorchidism on standard paediatric surgical timelines. There is no genotype-guided element, because genotype does not currently alter management.

### 13. Prevention

**Primary prevention.** Possible only through reproductive intervention. There is no modifiable risk factor, no vaccine and no behavioural measure that prevents DA12. Reduction of consanguineous marriage at population level would reduce incidence, but the effect on this ultra-rare disease would be undetectable. Available options for a couple with a previously affected child (25% recurrence risk): preimplantation genetic testing for monogenic disease (PGT-M) with IVF; prenatal diagnosis by chorionic villus sampling at 10 to 13 weeks or amniocentesis at 15 to 18 weeks with targeted testing for the known familial variants; gamete donation; adoption.

**Secondary prevention.** Prenatal ultrasound can detect reduced fetal movement, fixed limb postures, talipes and polyhydramnios, and is the practical route to early detection in a known at-risk pregnancy. Detection does not change the fetal outcome but allows delivery planning and immediate postnatal referral. Early postnatal detection and immediate initiation of casting is the highest-value secondary prevention measure, because connective tissue responsiveness is greatest in the first weeks of life.

**Tertiary prevention.** Continuous stretching and splinting to prevent recurrence of corrected deformity; radiographic spine surveillance through growth to catch progressive scoliosis and kyphosis before restrictive lung disease develops; echocardiographic surveillance for mitral valve prolapse; pre-anaesthetic planning for difficult airway and difficult venous access; maintenance of ambulation through rehabilitation.

**Immunization.** Not applicable. Standard childhood immunization applies.

**Screening.** Population screening is not justified: too rare, no presymptomatic window, no screen-detectable marker. ADAMTS15 is not on expanded carrier screening panels; inclusion could be argued for populations with very high consanguinity if more families are identified, but current evidence does not support it. Cascade testing of siblings and extended family in a known family is appropriate and low-cost. Family history and consanguinity are the only stratifying variables; no risk prediction model exists.

**Counselling.** Genetic counselling is the main preventive intervention. Content: autosomal recessive inheritance, 25% recurrence per pregnancy for carrier couples, 2 in 3 carrier probability for unaffected siblings, unaffected status of heterozygous carriers (supported directly by pLI 0.016), availability of PGT-M and prenatal diagnosis, and the expectation of normal cognition and normal life expectancy. For an unrelated couple with one affected child, partner carrier risk approximates 1 in 3,400. Counselling should address consanguinity explicitly, since extended-family carrier testing has practical value there.

**Public health and prophylaxis.** No public-health intervention and no prophylactic medication or procedure are applicable.

### 14. Other species and natural disease

**Taxonomy and orthologous genes.** ADAMTS15 orthologues are present across 195 vertebrate species in Ensembl Compara.

| Species | NCBI Taxon | NCBI Gene |
|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | 170689 |
| *Mus musculus* | NCBITaxon:10090 | 235130 (MGI:2449569) |
| *Rattus norvegicus* | NCBITaxon:10116 | 300474 |
| *Canis lupus familiaris* | NCBITaxon:9615 | 489275 |
| *Gallus gallus* | NCBITaxon:9031 | 419733 |
| *Xenopus tropicalis* | NCBITaxon:8364 | 100489270 |

**Breed.** Not applicable. No breed-specific ADAMTS15 disease is known, so no VBO identifier applies.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> **None.** OMIA returns no naturally occurring ADAMTS15-associated disease in any species. No companion animal or wildlife condition has been attributed to this gene. Arthrogryposis occurs naturally and is economically important in cattle, sheep and horses, where it is caused by other genes or by teratogenic plant alkaloids and by in utero Akabane, Schmallenberg and bluetongue virus infection. None of these is related to ADAMTS15, so DA12 has no veterinary counterpart.

ADAMTS15 does appear in canine disease biology outside this phenotype: in spontaneous canine mammary carcinoma, "VKINE was notably expressed in the stroma adjacent to the invasion areas in CMT, whereas ADAMTS-15 was identified as the enzyme associated with VCAN proteolysis" ([PMID: 39682243](https://pubmed.ncbi.nlm.nih.gov/39682243/)). That confirms the enzyme-substrate relationship in a second mammalian species, in a tumour context.

**Comparative biology.** Conservation of the gene is deep, spanning amphibians through mammals, with the DA12-mutated residues near-invariant (F6). Conservation of the **mechanism** is a different matter. The most informative comparative observation is negative: a mouse lacking Adamts15 entirely has no limb or skeletal phenotype (F7). The mechanism is conserved at the level of the enzyme's biochemistry but not at the level of the organismal consequence, because the degree of paralogue buffering differs. ADAMTS20 is essentially absent from adult human tissue (0.0 TPM across GTEx) while the mouse *Adamts20* locus is the site of the classical *belted* mutation, one concrete illustration of divergent clade usage between the species.

**Transmission.** Not applicable. DA12 is genetic. No zoonotic potential, no cross-species susceptibility.

### 15. Model organisms

**Mouse.** Adamts15 (MGI:2449569, NCBI Gene 235130). Six independent mutant alleles exist: two Velocigene targeted alleles including Adamts15-tm1.1(KOMP)Vlcg, and four endonuclease-mediated alleles from GemPharmatech, the Shanghai Model Organisms Center and Osaka University. Repositories: MGI, IMPC, KOMP, IMSR.

**Cell models.** C2C12 mouse myoblasts are the established in vitro system and the one in which the myoblast fusion requirement was demonstrated ([PMID: 23233679](https://pubmed.ncbi.nlm.nih.gov/23233679/)). Human prostate cancer lines have been used for enforced-expression studies of catalytic activity ([PMID: 32354091](https://pubmed.ncbi.nlm.nih.gov/32354091/)). Immortalized myometrium and leiomyoma cell lines show ADAMTS-mediated versican cleavage ([PMID: 28323982](https://pubmed.ncbi.nlm.nih.gov/28323982/)). <i class="fa-solid fa-triangle-exclamation"></i> No DA12 patient-derived fibroblast line, iPSC line or organoid has been reported, and none appears in Cellosaurus.

**Other organisms.** No zebrafish, Drosophila or C. elegans model of ADAMTS15 deficiency relevant to DA12 has been published. Drosophila and C. elegans lack a direct versican orthologue, so they are poor systems for this mechanism.

**Phenotype recapitulation.** <i class="fa-solid fa-circle-xmark"></i> The Adamts15 single-knockout mouse does not model DA12, as set out in F7. Limb, digit, skeletal, craniofacial, cardiovascular, growth and nervous system categories are all non-significant across six alleles. The three positive IMPC calls (male infertility, 18 kHz ABR threshold, increased circulating insulin) have no counterpart in the human disease and are not useful readouts.

**Why the model fails.** Paralogue redundancy, supported by four independent lines of evidence: ADAMTS1 exceeds ADAMTS15 by 10 to 30-fold in every GTEx tissue; in vivo compensation within this clade is documented ([PMID: 25101296](https://pubmed.ncbi.nlm.nih.gov/25101296/)); catalytically active ADAMTS15 rescues the Adamts5 knockdown fusion defect, so the two enzymes substitute for each other in exactly the relevant process ([PMID: 23233679](https://pubmed.ncbi.nlm.nih.gov/23233679/)); and constraint falls on VCAN and FURIN rather than on ADAMTS15 (F10).

**Recommended next model.** <i class="fa-solid fa-flask"></i> A compound mutant, most obviously *Adamts15;Adamts5* double knockout, or a limb-mesenchyme conditional double knockout driven in the Osr1-positive or Prrx1-positive lineage, assayed across E11.5 to E15.5. Readouts that would test the causal chain directly: versican DPEAAE441 neoepitope staining, myotube number and size, hyaluronan content of limb interstitium, and fetal limb movement by ultrasound.

**Research applications.** Existing resources support study of ADAMTS15 biochemistry (furin processing, versican cleavage specificity, TIMP-3 inhibition), of myoblast fusion in C2C12 cells, and of clade redundancy using compound mutants. They do not support preclinical therapeutic testing for DA12, because there is no model with the phenotype to rescue.

---

## Evidence base

| PMID | Study | Evidence type | How it bears on the findings |
|---|---|---|---|
| [35962790](https://pubmed.ncbi.nlm.nih.gov/35962790/) | *Biallelic variants in ADAMTS15 cause a novel form of distal arthrogryposis* | Human clinical and model organism | The source of the disease entity, the 5-patient cohort, all HPO annotations, and the Osr1 co-expression result. Supports F1, F2, F4, F5, F8 |
| [24220035](https://pubmed.ncbi.nlm.nih.gov/24220035/) | *Biosynthesis and expression of a disintegrin-like and metalloproteinase domain with thrombospondin-1 repeats-15: a novel versican-cleaving proteoglycanase* | In vitro and mouse embryo | Furin activation at RAKR212, cell-surface localization, versican V1 cleavage at 441E-A442, E10.5 to E15.5 expression with hyaluronan, and overlapping clade expression. Supports F4, F7, F11 |
| [23233679](https://pubmed.ncbi.nlm.nih.gov/23233679/) | *Versican processing by a disintegrin-like and metalloproteinase domain with thrombospondin-1 repeats proteinases-5 and -15 facilitates myoblast fusion* | In vitro (C2C12) | Catalytic-activity-dependent rescue of fusion by ADAMTS15, and matrix expansion on knockdown. The load-bearing evidence for step 5a and for enzyme interchangeability. Supports F4, F11 |
| [25101296](https://pubmed.ncbi.nlm.nih.gov/25101296/) | *ADAMTS4 and ADAMTS5 knockout mice are protected from versican but not aggrecan or brevican proteolysis* | Model organism | In vivo clade compensation with a threshold specific to versican. Explains the negative mouse result. Supports F7, F11 |
| [32354091](https://pubmed.ncbi.nlm.nih.gov/32354091/) | *ADAMTS-15 Has a Tumor Suppressor Role in Prostate Cancer* | Human tissue and in vitro | Confirms ADAMTS15 acts on VCAN and generates versikine in human tissue, with catalytic dependence. Supports F11 |
| [39682243](https://pubmed.ncbi.nlm.nih.gov/39682243/) | *Versican Proteolysis by ADAMTS: Understanding Versikine Expression in Canine Mammary Carcinomas* | Veterinary, in situ | Identifies ADAMTS-15 as the enzyme associated with VCAN proteolysis in a second mammalian species. Supports section 14 |
| [34687701](https://pubmed.ncbi.nlm.nih.gov/34687701/) | *Post-translational regulation and proteolytic activity of ADAMTS8* | In vitro | Places ADAMTS15 within the proteoglycanase clade with tight genetic linkage on chromosome 11, and establishes TIMP-3 as a clade inhibitor. Context for F9, F10 |
| [26752747](https://pubmed.ncbi.nlm.nih.gov/26752747/) | *Versican: a novel modulator of hepatic fibrosis* | Mouse and in vitro | Supplies the G1-DPEAAE441 and DPEAAE1401 neoepitope readout proposed as a DA12 research biomarker. Supports section 10 |
| [28323982](https://pubmed.ncbi.nlm.nih.gov/28323982/) | *Versican Proteolysis by ADAMTS Proteases and Its Influence on Sex Steroid Receptor Expression in Uterine Leiomyoma* | Human tissue and cell lines | ADAMTS15 upregulated in symptomatic leiomyoma (P = 0.04) with cleaved versican detected, consistent with the fibro-adipose and reproductive-tract expression in F9 |
| [25349050](https://pubmed.ncbi.nlm.nih.gov/25349050/) | *Cell-specific and developmental expression of lectican-cleaving proteases in mouse hippocampus and neocortex* | Model organism | Adamts15 mRNA is expressed exclusively by parvalbumin-expressing interneurons during synaptogenesis, a distinct neural role unconnected to DA12 |
| [15599946](https://pubmed.ncbi.nlm.nih.gov/15599946/) | *Expression and regulation of ADAMTS-1, -4, -5, -9, -15 and TIMP-3 by TGFbeta1 in prostate cells* | In vitro | TGFbeta1 decreases ADAMTS-1, -5, -9 and -15 and increases versican and TIMP-3, a regulatory loop consistent with the co-expression module in F9 |
| [33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) | *Orthopedic interventions and functional outcomes in children with arthrogryposis multiplex congenita* | Human clinical cohort | 49 DA patients; 98% independent ambulators; less proximal joint involvement. The basis for the prognosis section |
| [28099287](https://pubmed.ncbi.nlm.nih.gov/28099287/) | *Anesthetic Outcomes of Children With Arthrogryposis Syndromes: No Evidence of Hyperthermia* | Human clinical, case-control | 45 AMC and 16 DAS patients, 369 anaesthetics. No malignant hyperthermia signal; difficult IV access OR 7.1. Supports sections 11 and 12 |
| [42951736](https://pubmed.ncbi.nlm.nih.gov/42951736/) | *Comparing outcomes of conservative rehabilitation protocols for camptodactyly and distal arthrogryposis* | Human clinical cohort | 95 children; conservative treatment significantly improved PIP contracture in camptodactyly but not in distal arthrogryposis, with higher soft-tissue deficiency in DA. Challenges a simple "conservative management works" claim for DA12 |
| [30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/) | *Freeman-Burian syndrome* | Review, human clinical | Fibrous tissue replacement of muscle and the warning about operating without accounting for it. Analogy for sections 6 and 12 |
| [12792532](https://pubmed.ncbi.nlm.nih.gov/12792532/) | *Surgical management of the hand in Freeman-Sheldon syndrome* | Human clinical case series | 15 of 18 hands operated: 5 good, 10 fair, no useless hands. The only quantified hand surgery outcome in this disease family |
| [7039311](https://pubmed.ncbi.nlm.nih.gov/7039311/) | *The distal arthrogryposes: delineation of new entities* | Human clinical, nosology | The founding DA classification from 44 patients, proposing similar underlying defects of abnormal tendon attachments, which anticipates the DA12 connective-tissue mechanism |
| [25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/) | *Genotype-phenotype relationships in Freeman-Sheldon syndrome* | Human clinical, 46 families | MYH3 mutations in 43/46 kindreds with severity varying by genotype (P = 0.0055). The contrast case: DA2A has enough patients for genotype-phenotype analysis, DA12 does not |
| [41562327](https://pubmed.ncbi.nlm.nih.gov/41562327/) | *Biallelic MYH3 Variants Cause Distal Arthrogryposis* | Human clinical | Recessive inheritance also occurs in MYH3-related DA, so a recessive pedigree does not by itself point to ADAMTS15 |
| [42499216](https://pubmed.ncbi.nlm.nih.gov/42499216/) | *Arthrogryposis With CNS Involvement in AFF3-Related KINSSHIP Syndrome* | Human clinical case report | More than 400 genes are implicated in AMC. CNS involvement separates KINSSHIP from DA12, where intellectual disability is excluded at 0/5 |
| [29914754](https://pubmed.ncbi.nlm.nih.gov/29914754/) | *Arthrogryposis in children: etiological assessments* | Human clinical, 42 patients | The general diagnostic protocol. Neurological causes predominate at 19.1%, myopathic at 9.5%, which sets the prior against which a connective-tissue cause is unusual |
| [17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) | *A new distal arthrogryposis syndrome characterized by plantar flexion contractures* | Human clinical | DA10 delineation; names the five sarcomeric genes (TNNI2, TNNT3, MYH3, MYH8, TPM2) that defined the group before ADAMTS15 |
| [17434305](https://pubmed.ncbi.nlm.nih.gov/17434305/) | *Hereditary myosin myopathies* | Review | MYH3 and MYH8 mutations cause DA with no or minor muscle weakness, the sarcomeric contrast to the ADAMTS15 mechanism |
| [8423615](https://pubmed.ncbi.nlm.nih.gov/8423615/) | *Arthrogryposis, ophthalmoplegia, and retinopathy* | Human clinical case report | Describes contractures with diminished or absent phalangeal creases and a rigid trunk, the same crease and axial combination seen in DA12 |
| [7762579](https://pubmed.ncbi.nlm.nih.gov/7762579/) | *Dominant distal arthrogryposis in a Maori family* | Human clinical | Documents marked intrafamilial variability in DA, a caution against over-reading the DA12 phenotype from 5 individuals |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The clinical description rests on 5 patients in one paper.** Frequencies, penetrance, expressivity and genotype-phenotype correlation cannot be estimated from this. The 12 DA12-exclusive HPO terms may partly reflect the depth of phenotyping in a single careful study rather than true specificity, and the absence of camptodactyly and short stature may be an annotation gap. The Maori family report ([PMID: 7762579](https://pubmed.ncbi.nlm.nih.gov/7762579/)) documents how wide intrafamilial variability can be in this disease family.

<i class="fa-solid fa-triangle-exclamation"></i> **No functional assay has been performed on any DA12 allele.** The pathogenicity of p.Gly761Ser and p.Cys905Trp is assigned from domain position and cross-species conservation, not from measured enzyme activity, secretion or substrate cleavage.

<i class="fa-solid fa-triangle-exclamation"></i> **GTEx samples adult postmortem tissue.** It contains no fetal limb, tendon or embryonic connective tissue, so the adult skeletal muscle value of 1.35 TPM does not exclude a transient embryonic myogenic requirement. Bulk TPM cannot separate fibro-adipogenic progenitors from myofibres within the muscle sample, and the 1.35 TPM signal likely originates in the former.

<i class="fa-solid fa-triangle-exclamation"></i> **The carrier frequency and incidence estimates count only high-confidence pLoF alleles.** They exclude pathogenic missense and splice alleles that gnomAD cannot classify, which raises the true figure, and they assume Hardy-Weinberg equilibrium, which consanguinity violates in precisely the populations where the disease occurs. The pLoF-only calculation is a floor, not a point estimate.

<i class="fa-solid fa-triangle-exclamation"></i> **The sensory branch of the mechanism has no experimental support.** Tibial nerve expression of 10.9 TPM is the only evidence for it. Hypoesthesia at 3/5 and acroparesthesia at 1/5 are the most distinctive features of DA12 and the least explained.

<i class="fa-solid fa-triangle-exclamation"></i> **The LOEUF inheritance-mode test is underpowered.** With 9 dominant against 3 recessive DA genes (p = 0.241) it rules out a large effect only.

<i class="fa-solid fa-triangle-exclamation"></i> **No DA12 biopsy, electrophysiology study, imaging series, outcome measurement, quality-of-life instrument or clinical trial exists.** Every statement in sections 11, 12 and 13 is extrapolated from the distal arthrogryposis group and is labelled as such.

<i class="fa-solid fa-triangle-exclamation"></i> **Fetal akinesia in human DA12 is assumed, not observed.** No fetal movement data exist for the five reported patients. Step 6a of the causal chain is the largest inferred link between the demonstrated biochemistry and the observed clinical endpoint.

---

## Proposed follow-up experiments and actions

1. <i class="fa-solid fa-arrow-right"></i> **Identify more families through GeneMatcher and Matchmaker Exchange.** This is the highest-value action, because almost every limitation above traces to n = 5. A second independent cohort would allow penetrance, expressivity and genotype-phenotype analysis of the kind already possible for DA2A with 46 families ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)).

2. <i class="fa-solid fa-flask"></i> **Functional assay of the two missense alleles.** Express p.Gly761Ser and p.Cys905Trp in a secretion-competent system, measure secretion, furin processing at RAKR212, and versican V1 cleavage at 441E-A442 against wild type and a catalytically dead control. This converts PP3-by-conservation into PS3 and tests the exosite hypothesis directly. Predicted outcome: both alleles fail to cleave versican, with Cys905Trp showing a secretion defect and Gly761Ser a docking defect.

3. <i class="fa-solid fa-dna"></i> **RNA sequencing of patient fibroblasts** to confirm the splicing consequence of c.1903-2A>G and c.1903-2A>C and assign PVS1 strength properly. Both alleles hit the same acceptor dinucleotide, so a single experiment settles two variants.

4. <i class="fa-solid fa-flask"></i> **Build a compound mutant mouse.** *Adamts15;Adamts5* double knockout, or an Osr1-Cre or Prrx1-Cre limb-mesenchyme conditional double deletion, assayed across E11.5 to E15.5. Readouts: versican DPEAAE441 neoepitope immunostaining, myotube number and size, hyaluronan content of limb interstitium, fetal limb movement by ultrasound, and joint contracture at birth. This is the direct test of the redundancy explanation for F7 and is the only route to a model with a phenotype to rescue.

5. <i class="fa-solid fa-heart-pulse"></i> **Nerve conduction studies in affected individuals.** Cheap, non-invasive, and the only way to test whether branch 5c of the causal chain is real. If sensory conduction is abnormal, the hypoesthesia has a peripheral basis and ADAMTS15 acquires a documented function in nerve development. If normal, the sensory features need a different explanation.

6. <i class="fa-solid fa-vial"></i> **Versican neoepitope immunohistochemistry** on any DA12 tissue that becomes available, using the G1-DPEAAE441 antibodies validated in [PMID: 26752747](https://pubmed.ncbi.nlm.nih.gov/26752747/). This is the direct test of step 3 in human disease and would move the central mechanistic claim from in vitro to human in vivo evidence.

7. <i class="fa-solid fa-magnifying-glass"></i> **Add ADAMTS15 to arthrogryposis gene panels and reanalyse panel-negative recessive cases.** The gene is absent from many existing panels designed around the sarcomeric genes, so cases diagnosed before 2022 and panel-negative cases since are an immediate reanalysis cohort.

8. <i class="fa-solid fa-chart-line"></i> **Test ADAMTS1 dosage as a modifier** in any expanded cohort. ADAMTS1 exceeds ADAMTS15 by 10 to 30-fold in every tissue and is pLI 1.000, so common regulatory variation in ADAMTS1 is the most plausible source of severity variation in DA12. This remains a hypothesis with no supporting data.

---

## Supported and refuted hypotheses

**<i class="fa-solid fa-circle-check"></i> Supported**

1. DA12 is caused by biallelic loss of ADAMTS15 function (5 homozygous patients, 5 ClinVar P/LP alleles, pLI 0.016).
2. The mechanism runs through failure to cleave versican V1 at 441E-A442, with persistence of a hyaluronan and versican-rich provisional matrix (PMID 24220035, 23233679, 32354091).
3. DA12 is a connective-tissue arthrogryposis (GTEx skeletal muscle rank 37/54 at 1.35 TPM against >20 TPM in adipose and artery; Osr1 co-expression without muscle or joint markers; DA12-exclusive phenotypes are axial and sensory).
4. DA12 is phenotypically separable from every other distal arthrogryposis subtype (maximum Jaccard 0.154 across 17 subtypes, 12 exclusive HPO terms).
5. Paralogue redundancy explains the absence of a mouse phenotype (ADAMTS1 10 to 30-fold excess, PMID 25101296 compensation, PMID 23233679 cross-rescue, constraint gradient).
6. The disease arises almost entirely in consanguineous families (carrier frequency 1 in 3,416, outbred incidence near 1 in 46.7 million, 4/4 families consanguineous).
7. The two missense residues are under strong purifying selection across vertebrates despite the gene having no missense constraint (Gly761 100% of 188, P = 0.041; Cys905 99.4% of 181).

**<i class="fa-solid fa-circle-xmark"></i> Refuted or not supported**

1. **The Adamts15 single-knockout mouse models DA12.** Refuted. No limb, skeletal, craniofacial or nervous-system phenotype on the IMPC pipeline across six alleles.
2. **Missense constraint can support PP3 for ADAMTS15 variants.** Refuted. Missense o/e is 1.004 with z = -0.063, exactly neutral.
3. **Loss-of-function constraint distinguishes dominant from recessive distal arthrogryposis genes.** Not supported. Mann-Whitney one-sided p = 0.241 (n = 9 against 3). Low power means only a large effect is excluded.
4. **ADAMTS15 is predominantly a muscle gene.** Refuted. Rank 37 of 54 GTEx tissues at 1.35 TPM.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Distal_Arthrogryposis_Type_12-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 26 |
| On topic | 4 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28099287` *(abstract only)*: "no significant difference in intraoperative hyperthermia or hypermetabolic events (odds ratio [OR], 0.94; 95% confidence interval [CI], 0.36-2.47; P = .90)"
  - closest text in source: "no significant difference in intraoperative hyperthermia or hypermetabolic events (odds ratio [OR], 0.94; 95% confidence interval [CI], 0.36-2.47; P = .90)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:39682243` (4 mentions) - Versican Proteolysis by ADAMTS: Understanding Versikine Expression in Canine Spontaneous Mammary Carcinomas.
  - shared terms: human, versican

Weighed against this report's own most characteristic terms: `da12`, `adamts15`, `class`, `fa-solid`, `arthrogryposis`, `distal`, `tissue`, `allele`, `disease`, `gene`, `muscle`, `contracture`, `limb`, `exist`, `recessive`, `variant`, `mechanism`, `human`, `joint`, `versican`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 106 |
| Resolved | 99 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 5 |
| Terms whose name was checked | 28 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C92953` (1 mention) - the report calls it "Serial casting (Ponseti-type)"; NCIT calls it **Allergen Unit for Ambrosia artemisiifolia**
- `NCIT:C51771` (1 mention) - the report calls it "Percutaneous Achilles tenotomy"; NCIT calls it **Total Laryngectomy**
- `NCIT:C51692` (1 mention) - the report calls it "Tendon lengthening or release"; NCIT calls it **Skin Biopsy**
- `NCIT:C15300` (1 mention) - the report calls it "Osteotomy"; NCIT calls it **Photodynamic Therapy**
- `NCIT:C51714` (1 mention) - the report calls it "Spinal fusion"; NCIT calls it **RXRA wt Allele**
- `NCIT:C51830` (1 mention) - the report calls it "Orchiopexy"; NCIT calls it **Laboratory Technologist**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:C51703` (1 mention), reported as "Herniorrhaphy" - NCIT does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MP:0001925` (1 mention) - the report calls it "Male infertility (gross findings, male)"; MP calls it **male infertility**
- `MP:0004738` (1 mention) - the report calls it "Abnormal auditory brainstem response (18 kHz threshold)"; MP calls it **abnormal auditory brainstem response**
- `MP:0002079` (1 mention) - the report calls it "Increased circulating insulin (males)"; MP calls it **increased circulating insulin level**
- `GO:0007520` (4 mentions) - the report calls it "impedes myoblast fusion"; GO calls it **myoblast fusion**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MedGen:1847896` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `MGI`.