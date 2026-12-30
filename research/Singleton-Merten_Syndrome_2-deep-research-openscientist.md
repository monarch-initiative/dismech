---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T21:49:16.888223'
end_time: '2026-11-28T22:35:28.287046'
duration_seconds: 2771.4
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Singleton-Merten Syndrome 2
  mondo_id: MONDO:0014575
  category: Mendelian
  causal_genes: RIGI
  omim_id: OMIM:616298
  synonyms: singleton-Merten syndrome type 2; DDX58 singleton-Merten dysplasia; singleton-Merten
    dysplasia caused by mutation in DDX58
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
provider_job_id: 61718055-149c-43e6-aa11-8de94f58645a
provider_job_url: https://www.openscientist.io/job/61718055-149c-43e6-aa11-8de94f58645a
run_metadata:
  job_id: 61718055-149c-43e6-aa11-8de94f58645a
citation_count: 41
reference_validation:
  total_references: 41
  verified: 41
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 32
  quotes_valid: 32
  relevance_assessed: 41
  on_topic: 28
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 89
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 53
  labels_matching: 25
  labels_mismatched: 19
  mislabelled_terms:
  - term_id: MONDO:0014575
    reported_labels:
    - <i class="fa-database"></i> MONDO
    ontology_label: Singleton-Merten syndrome 2
  - term_id: HP:0000685
    reported_labels:
    - Dental dysplasia
    ontology_label: Hypoplasia of teeth
  - term_id: GO:0039529
    reported_labels:
    - IDA
    ontology_label: RIG-I signaling pathway
  - term_id: GO:0002753
    reported_labels:
    - IDA
    ontology_label: cytoplasmic pattern recognition receptor signaling pathway
  - term_id: GO:0032728
    reported_labels:
    - IDA
    ontology_label: positive regulation of interferon-beta production
  - term_id: GO:0032727
    reported_labels:
    - IDA
    ontology_label: positive regulation of interferon-alpha production
  - term_id: GO:0051607
    reported_labels:
    - IDA
    ontology_label: defense response to virus
  - term_id: GO:0071360
    reported_labels:
    - IMP
    ontology_label: cellular response to exogenous dsRNA
  - term_id: GO:0034344
    reported_labels:
    - TAS
    ontology_label: regulation of type III interferon production
  - term_id: GO:0016887
    reported_labels:
    - IMP
    ontology_label: ATP hydrolysis activity
  - term_id: GO:0003725
    reported_labels:
    - IDA
    ontology_label: double-stranded RNA binding
  - term_id: GO:0038187
    reported_labels:
    - IDA
    ontology_label: pattern recognition receptor activity
  - term_id: GO:0005829
    reported_labels:
    - IDA, HPA
    - site of the mutant receptor
    ontology_label: cytosol
  - term_id: MP:0001529
    reported_labels:
    - p = 2.1e-13, 1.2e-7, 1.9e-6 across pipelines
    ontology_label: abnormal vocalization
  - term_id: UBERON:0002894
    reported_labels:
    - Trabecular meshwork
    ontology_label: olfactory cortex
  - term_id: GO:0005741
    reported_labels:
    - MAVS platform
    ontology_label: mitochondrial outer membrane
  - term_id: GO:0005776
    reported_labels:
    - branch 7a
    ontology_label: autophagosome
  - term_id: GO:0005634
    reported_labels:
    - ISGF3 transcription
    ontology_label: nucleus
  - term_id: NCIT:C129974
    reported_labels:
    - JAK inhibition
    ontology_label: Inosine Triphosphatase Deficiency
  labels_variant: 9
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - UMLS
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
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Singleton-Merten Syndrome 2
- **MONDO ID:** MONDO:0014575 (if available)
- **Causal gene(s):** RIGI
- **OMIM:** OMIM:616298
- **Synonyms:** singleton-Merten syndrome type 2; DDX58 singleton-Merten dysplasia; singleton-Merten dysplasia caused by mutation in DDX58
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Singleton-Merten Syndrome 2** covering all of the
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

# Singleton-Merten syndrome 2 (MONDO:0014575, OMIM:616298, gene RIGI): disease characteristics report

## Summary

Singleton-Merten syndrome 2 (SMS2, SGMRT2) is an autosomal dominant type I interferonopathy caused by heterozygous gain-of-function missense variants in **RIGI** (previously named *DDX58*, HGNC:19102, NCBI Gene 23586, UniProt O95786, chromosome 9p21.1), which encodes the cytosolic RNA sensor RIG-I. This is a different gene from the one causing Singleton-Merten syndrome 1 (*IFIH1*, MDA5), and the two forms share a single Orphanet code, so published statements about "Singleton-Merten syndrome" frequently pool both. The causal variants sit inside the ATPase module of the RIG-I helicase. They break the ATP-driven kinetic proofreading step that normally lets the receptor eject host RNA faster than viral RNA. The receptor then signals through MAVS without any virus present, interferon beta is produced constitutively, and a systemic interferon-stimulated gene (ISG) signature follows.

Four organ branches follow from that signature. Juvenile open-angle or congenital glaucoma (HP:0000501, 10/11 in the HPO-curated cohort) arises from IFN-beta driving RSAD2-dependent autophagy in trabecular meshwork cells. Psoriasiform skin disease (HP:0025526, 7/11) arises from keratinocyte and fibroblast ISG activation feeding an IL-23/IL-17A circuit. Osteolysis of the hand phalanges (HP:0009771, 8/8) and osteopenia arise from MAVS- and IFNAR1-dependent suppression of bone turnover. Aortic valve and arterial calcification (HP:0004380, 5/7) is the branch that carries the mortality risk, and it is the one with no direct mechanistic demonstration in any RIGI system; it is inferred from interferon-to-BMP2-to-RUNX2 osteogenic switching in vascular smooth muscle studied in other settings.

Three independent lines establish gain of function rather than haploinsufficiency: *RIGI* is loss-of-function tolerant in gnomAD v4 (o/e LoF 0.90, pLI 2.1e-28), every reported pathogenic variant falls in the ATP binding site, DECH box or HEL2i gate, and the IMPC *Rigi* knockout mouse shows only abnormal vocalization and coat pigmentation while a transgenic expressing human RIG-I p.Glu373Ala develops spontaneous psoriasiform disease. Roughly 25-35 individuals with a RIGI variant have been reported worldwide. There is no prevalence estimate, no natural history study, no survival data, no quality-of-life measurement and no interventional clinical trial. Treatment is off-label JAK inhibition supported by mouse data and by case reports in the IFIH1 form, plus organ-directed surgery for glaucoma, valve disease and femoral head necrosis.

---

## Key findings

### <i class="fa-dna"></i> Finding 1: the SMS2 variants are gain-of-function and cluster in the ATPase proofreading module

gnomAD v4 constraint data for *RIGI* (ENSG00000107201, chr9:32,455,302-32,526,208) show 92 observed loss-of-function variants against 102.0 expected, giving o/e LoF = 0.90 (90% CI 0.76-1.07), pLI = 2.1e-28 and LoF Z = 0.84. Missense constraint is similarly absent (o/e 0.90, Z 1.39). A gene that tolerates heterozygous truncation in the general population cannot produce a dominant disease through haploinsufficiency, so the mechanism has to be gain of function.

The mutational spectrum agrees. ClinVar holds 909 *RIGI* records, of which only three single-nucleotide variants are classified pathogenic or likely pathogenic for Singleton-Merten syndrome 2: c.803G>T p.Cys268Phe (pathogenic), c.1118A>C p.Glu373Ala (pathogenic) and c.1529A>T p.Glu510Val (likely pathogenic). The other 76 P/LP entries at this locus are large chromosome 9p copy-number gains that happen to span the gene and are not RIGI-specific. A fourth variant, p.Asp550Ala, comes from a family with childhood glaucoma reported separately ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)).

Mapped onto UniProt O95786 (925 aa), Cys268 lies in the Walker A P-loop ATP binding site (residues 264-271), Glu373 in the DECH box motif II (372-375) of the Hel1 ATP-binding domain (251-430), and Glu510 and Gln517 in the HEL2i insertion domain. All four positions sit inside the ATP-hydrolysis-driven RNA proofreading machinery.

{{figure:plot_1.png|caption=Reported Singleton-Merten syndrome 2 variants mapped onto the RIG-I domain architecture. All pathogenic positions fall inside the helicase ATPase module (ATP binding site 264-271, DECH box 372-375, HEL2i gate), while annotated benign polymorphisms sit outside it.}}

The original report of the gene stated the structural logic directly: "Cys268 and Glu373 residues of DDX58 belong to ATP-binding motifs I and II, respectively, and these residues are predicted to be located closer to the ADP and RNA molecules than other nonpathogenic missense variants by protein structure analysis" ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/)). The HEL2i variants work by a related route: "We showed that the mutations cause a loosened latch-gate engagement in apo RIG-I, which in turn gradually dampens its self RNA (Cap2 moiety:m7G cap and N1-2-2'-O-methylation RNA) proofreading ability, leading to increased immunopathy" ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/)).

### <i class="fa-chart-column"></i> Finding 2: glaucoma is the most consistent feature; dental dysplasia is variable and gene-independent

Tallying across seven published RIGI kindreds, counting only kindreds where a feature was explicitly assessed:

| Feature | HPO term | Kindreds affected | Proportion |
|---|---|---|---|
| Juvenile open-angle glaucoma | HP:0012109 | 6/6 | 100% |
| Skeletal abnormality | HP:0011842 | 5/6 | 83% |
| Psoriasiform rash | HP:0025526 | 3/4 | 75% |
| Aortic or arterial calcification | HP:0004380 | 4/6 | 67% |
| Dental dysplasia | HP:0000685 | 2/5 | 40% |
| Arthropathy | HP:0003040 | 2/2 | 100% (n=2) |
| Tendon rupture | HP:0100550 | 1/1 | 100% (n=1) |

{{figure:plot_2.png|caption=Genotype-phenotype matrix across published RIGI Singleton-Merten syndrome 2 kindreds. Glaucoma appears in every kindred in which it was assessed; dental involvement appears in a minority and does not track with any single variant.}}

The denominators are one to six kindreds per feature, so these percentages carry wide uncertainty. The clinical point they establish is variable expressivity on a fixed genotype: "Patients in these families have widely variable phenotypic features and different ethnic background, with some being severely affected by systemic features and others solely with glaucoma. JOAG was present in all individuals affected with the syndrome" ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)).

The "atypical versus classic" split that has followed this disease since 2015 describes individual presentations and is not a property of the gene. The founding kindreds had normal teeth, which is why the entity was called atypical: "Unlike subjects with classic SMS, affected individuals showed normal dentition, suggesting atypical SMS" ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/)). A later RIGI kindred had the full classic picture: "DDX58 mutations may be associated with the classic features of Singleton-Merten syndrome including dental dysplasia, tendon rupture, and severe cardiac sequela" ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)). Variant position inside the HEL2i gate partly predicts severity: "Individuals with RIG-IE510V and RIG-IQ517H mutations have increased susceptibility to Singleton-Merten syndrome (SMS) defects, resulting in tissue-specific (mild) and classic (severe) phenotypes" ([PMID: 35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/)).

### <i class="fa-table"></i> Finding 3: HPO curation gives quantified frequencies, all traceable to one 2015 cohort

The HPO annotation set for OMIM:616298 contains 16 terms, every one sourced to [PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/) with n = 11 annotated individuals from the two founding kindreds.

| Phenotype | HPO | Frequency | Type | Onset | Course |
|---|---|---|---|---|---|
| Osteolytic defects of the phalanges of the hand | HP:0009771 | 8/8 (100%) | radiographic sign | childhood | progressive |
| Hyperkeratosis | HP:0000962 | 1/1 (100%) | physical manifestation | childhood | chronic |
| Glaucoma | HP:0000501 | 10/11 (90.9%) | clinical sign | congenital to juvenile | progressive |
| Aortic valve calcification | HP:0004380 | 5/7 (71.4%) | imaging sign | juvenile | progressive |
| Psoriasiform lesion | HP:0025526 | 7/11 (63.6%) | physical manifestation | childhood | chronic, fluctuating |
| Short stature | HP:0004322 | 2/11 (18.2%) | physical manifestation | childhood | static |
| Aortic valve stenosis | HP:0001650 | 1/7 (14.3%) | clinical sign | juvenile to adult | progressive |
| Osteopenia | HP:0000938 | 1/8 (12.5%) | radiographic sign | childhood | progressive |
| Joint subluxation | HP:0032153 | 1/11 (9.1%) | clinical sign | juvenile | progressive |
| Abnormality of the dentition | HP:0000164 | 0/11 | explicit negative | | |
| Scoliosis | HP:0002650 | 0/11 | explicit negative | | |
| Arrhythmia | HP:0011675 | 0/11 | explicit negative | | |

Onset annotations: childhood HP:0011463 5/11 (45.5%), juvenile HP:0003621 4/11 (36.4%), young adult HP:0011462 2/11 (18.2%). Inheritance: autosomal dominant HP:0000006.

{{figure:plot_3.png|caption=Full HPO annotation set with curated frequencies for Singleton-Merten syndrome 2 (OMIM:616298). The three terms at 0/11 are recorded negatives from the founding cohort, not missing data.}}

<i class="fa-triangle-exclamation"></i> Because every annotation traces to one publication, these frequencies are not independent estimates and will shift as the later RIGI families ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/), [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/), [PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/), [PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)) are curated, especially for dentition, tendon rupture and arthropathy.

Phenotypes from case reports not yet in the HPO set: congenital glaucoma HP:0001087 with intraocular pressure 45 and 47 mm Hg at age 2 ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)), high myopia HP:0011003 and hypoplastic nails HP:0001792 in the same case, aortoiliac and superior mesenteric artery narrowing HP:0004950 at age 8 ([PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)), femoral head necrosis HP:0005743 at 38 ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)), and systemic lupus erythematosus features HP:0002725 with positive ANA, anti-dsDNA, anti-Sm and low C4 ([PMID: 35755559](https://pubmed.ncbi.nlm.nih.gov/35755559/)).

### <i class="fa-flask"></i> Finding 4: the two founding variants break proofreading by different routes

Transient-state kinetics established the general principle: ATP binding without hydrolysis "makes RIG-I promiscuous, explaining the constitutive signaling by Singleton-Merten syndrome-linked mutants that bind ATP without hydrolysis" ([PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/)). Hydrogen/deuterium exchange mass spectrometry then separated the two founding alleles mechanistically: "C268F mutation renders a more tethered ring architecture and results in constitutive CARDs signaling in an ATP-independent manner" ([PMID: 30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/)), whereas p.Glu373Ala locks the receptor in the ATP-bound state with enhanced Cap1-helicase engagement. The gating element they disable is an intrinsically disordered linker: "Because the helicase itself lacks RNA specificity, mechanisms to proofread RNAs entering the helicase domain must exist" ([PMID: 35437807](https://pubmed.ncbi.nlm.nih.gov/35437807/)).

The self-RNA ligand has been identified: "ATPase deficient RIG-I constitutively signals through endogenous RNA and co-purifies with self-RNA even from virus infected cells. Biochemical studies and cryo-electron microscopy identify a 60S ribosomal expansion segment as a dominant self-RNA that is stably bound by ATPase deficient RIG-I" ([PMID: 26609812](https://pubmed.ncbi.nlm.nih.gov/26609812/)). A second route to the same activated state exists for the P-loop variant: "a different, mechanistically unexplained SMS variant, C268F, which is localized in the ATP-binding P-loop, can signal independently of ATP but is still dependent on RNA" ([PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/)).

<i class="fa-lightbulb"></i> The ATP-dependence split generates an untested therapeutic prediction: a drug aimed at the ATPase cycle would be expected to help p.Glu373Ala carriers and not p.Cys268Phe carriers.

### <i class="fa-dna"></i> Finding 5: both founding variants are absent from 1.46 million gnomAD alleles, verified against a positive control

Querying gnomAD v4 with GRCh38 coordinates taken from the dbSNP SPDI records: p.Cys268Phe (rs786204848, 9-32488884-C-A) and p.Glu373Ala (rs786204847, 9-32488039-T-G) both return no record. The benign same-gene control p.Arg7Cys (rs10813831, 9-32526148-G-A) returns exome AC 359,703 / AN 1,459,568, AF 0.2464 and genome AC 35,178 / AN 151,716, AF 0.2319. A second benign control, p.Asp580Glu (rs17217280), sits at exome AF 0.129 (AC 187,427 / AN 1,457,604). dbSNP lists both SMS2 variants with clinical significance "pathogenic" and an empty `global_mafs` array across all 27 contributing population studies.

<i class="fa-circle-check"></i> The control proves the query mechanism was working rather than failing silently, so the absence is real. ACMG criteria met: PM2 (absent from population databases), PS3 (functional studies show constitutive interferon induction), PM1 (clustering in the ATPase hotspot), PP1 (segregation across multigenerational kindreds), PP3 (computational support). Classification: pathogenic.

All reported SMS2 alleles are heterozygous germline missense SNVs. No frameshift, nonsense, splice-site or structural variant has been reported as causal, and no somatic occurrence is described. RCSB holds 44 PDB entries mapped to O95786 (including 2YKG, 3LRN, 4AY2, 5E3H, 7JL1, 8DVR, 9KTW), so both variant positions are structurally resolved.

### <i class="fa-microscope"></i> Finding 6: three of four organ branches are mechanistically demonstrated

**Eye.** In a RIGI p.Asp550Ala family with childhood glaucoma, ISG expression and IFN-beta were raised; IFN-beta reduced trabecular meshwork cell viability by activating autophagy; anterior chamber injection of IFN-beta raised intraocular pressure in mice and chloroquine attenuated it; microarray identified RSAD2 (viperin) as required, and RSAD2 siRNA knockdown reduced autophagic flux. "Our findings suggest that DDX58 mutation leads to the overproduction of IFN-β, which elevates IOP by modulating autophagy through RSAD2 in TM cells" ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)).

**Skin.** Transgenic mice expressing human RIG-I p.Glu373Ala spontaneously develop psoriasis-like lesions with epidermal hyperplasia and neutrophil, dendritic cell and T cell infiltration, with high IL-23/IL-17 axis cytokines. "IL-17A deficiency abolished the skin phenotype, and treatment using the JAK inhibitor tofacitinib not only prevented onset, but also improved the skin manifestations even after onset" ([PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/)).

**Bone.** In the sister-gene model, "These abnormalities were not observed in Ifih1gs/+ ・Mavs-/- and Ifih1gs/+ ・Ifnar1-/- mice, indicating the critical role of type I IFNs induced by MDA5/MAVS-dependent signaling in the bone pathogenesis of Ifih1gs/+ mice, affecting bone turnover" ([PMID: 31366715](https://pubmed.ncbi.nlm.nih.gov/31366715/)). That epistasis places the skeletal lesion downstream of MAVS and IFNAR1.

**Vessel and valve.** <i class="fa-circle-question"></i> No RIGI system has been tested. The inferred route runs through type III interferon and JAK2/STAT3: "IL-29 promoted the calcification of rat vascular smooth muscle cells and their osteogenic transdifferentiation in vitro as well as the rat aortic ring calcification ex vivo, induced by the calcification medium or osteogenic medium" ([PMID: 36537334](https://pubmed.ncbi.nlm.nih.gov/36537334/)). Supporting mediators elevated in interferonopathy also drive osteogenic genes: "the BMP6 autocrine stimulation in IP-10/IL-17 co-treated HCASMCs could upregulate the smad1/5-runx2 signaling activation, thus increasing the expression of bone matrix-related proteins, i.e., osteopontin, osteocalcin, and alkaline phosphatase" ([PMID: 32190286](https://pubmed.ncbi.nlm.nih.gov/32190286/)). Human tissue data link ISGs to calcification: "Analysis of the Athero-Express carotid endarterectomy cohort further shows that interferon-stimulated gene expression correlates with SMC modulation, plaque instability and calcification" ([PMID: 40958051](https://pubmed.ncbi.nlm.nih.gov/40958051/)).

{{figure:plot_6.png|caption=Mechanistic causal chain for Singleton-Merten syndrome 2: six shared steps from the RIGI ATPase variant to the systemic interferon-stimulated gene signature, then a four-way branch into eye, skin, vessel and bone. The vessel branch is labelled inferred because no RIGI model reproduces calcification.}}

### <i class="fa-magnifying-glass"></i> Finding 7: the ontology scaffold contains no non-immune function for RIG-I

UniProt O95786 carries 39 GO annotations: 22 biological process, 10 molecular function, 7 cellular component. Every experimentally supported biological process is a positive regulator of interferon or cytokine output: RIG-I signaling pathway GO:0039529 (IDA), cytoplasmic pattern recognition receptor signaling GO:0002753 (IDA), positive regulation of interferon-beta production GO:0032728 (IDA), positive regulation of interferon-alpha production GO:0032727 (IDA), defense response to virus GO:0051607 (IDA), cellular response to exogenous dsRNA GO:0071360 (IMP), positive regulation of IL-6 GO:0032755, IL-8 GO:0032757 and TNF GO:0032760 production, regulation of type III interferon production GO:0034344 (TAS). Molecular function includes ATP hydrolysis activity GO:0016887 (IMP), double-stranded RNA binding GO:0003725 (IDA), pattern recognition receptor activity GO:0038187 (IDA) and zinc ion binding GO:0008270. Cellular component is dominated by cytosol GO:0005829 (IDA, HPA).

Nothing in that set touches bone, tooth, vessel or eye biology. <i class="fa-circle-xmark"></i> This rules out a tissue-specific loss-of-function explanation and forces the mechanism through interferon excess, which is what patient blood shows: "We demonstrate a DDX58 autosomal dominant gain-of-function mutation, with constitutive upregulation of type I interferon" ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)). Tissue selectivity in SMS2 is a downstream property of which cells respond to interferon.

### <i class="fa-vial"></i> Finding 8: diagnosis is a two-step test, interferon score then targeted sequencing

In 46 patients with clinical or genetic features of type I interferonopathy, "IFN signature was evaluable in 34 of 46 patients and positive in 31 of 34 (91%); median IFN score was higher in patients (P < 0.0001). CXCL10 levels were higher in patients and correlated with IFN scores (rs = 0.4994, P = 0.0026)" ([PMID: 42328836](https://pubmed.ncbi.nlm.nih.gov/42328836/)). Whole exome sequencing gave a molecular diagnosis in 37 of 46 (80%) in that same cohort. The standard assay is defined: "The IFN signature is composed of 6 IFN stimulated genes (ISGs) and has a strong predictive value for the diagnosis of type I interferonopathies" ([PMID: 30413290](https://pubmed.ncbi.nlm.nih.gov/30413290/)). Dried blood spot proteomics detecting IFIT5, ISG15 and OAS2 can identify affected neonates presymptomatically, but chronic granulomatous disease also scores high, which limits specificity ([PMID: 40319946](https://pubmed.ncbi.nlm.nih.gov/40319946/)).

{{figure:plot_5.png|caption=Left: diagnostic performance of the interferon signature and exome sequencing in genetically characterised interferonopathy cohorts (31/34 interferon score positive, 37/46 solved by WES). Right: anatomical sites of vascular and tissue involvement in Singleton-Merten syndrome 2 with UBERON identifiers.}}

Three practical constraints come from the case literature. Tonometry is mandatory because external signs can be absent: "Despite her lack of buphthalmia, her clear corneas, and absence of Haab's striae, she was found to have an intraocular pressure of 45 mm Hg in the right eye and 47 mm Hg in the left eye and significant optic nerve cupping" ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)). Vascular imaging must extend below the diaphragm: "We report an 8-year-old boy with a DDX58 mutation associated SMS who presented with difficulty walking and ankle pain, found to have extensive aortoiliac and mesenteric artery narrowing" ([PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)). Skin biopsy must sample lesional tissue: "Single cell RNA sequencing of patient lesional skin revealed a cellular activation of interferon-stimulated gene expression in keratinocytes and fibroblasts but not in neighbouring healthy skin" ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)).

### <i class="fa-database"></i> Finding 9: Orphanet pools both genes, prevalence is unmeasured, and the case count is under 40

An Orphanet API query (api.orphacode.org, 2026-11-28) for "Singleton-Merten" returns exactly one active clinical entity, ORPHA:85191 "Singleton-Merten dysplasia", typology "Malformation syndrome", preferential parent ORPHA:93419 "Rare bone disease". There is no gene-specific code, so SMS1 (IFIH1) and SMS2 (RIGI) share one entry. The EpidemiologicalData and NaturalHistory endpoints both return HTTP 404 for this code: Orphanet holds no prevalence estimate and no age-of-onset record. The Orphanet definition instead reports that the disease "has been reported in four unrelated patients (male and female) and in a family with multiple affected members (male)".

ICD mappings: ICD-10 Q78.8 (other specified osteochondrodysplasias), relation NTBT, attributed, validated; ICD-11 LD24.KY, relation NTBT, index term, validated. Both are broader than the disease, so administrative data cannot identify these patients. MeSH: supplementary concept UID 67537343. MONDO:0014575 cross-references OMIM:616298, MedGen C4225380/907372, GARD:0016078 and UMLS:C4225380.

Counting RIGI-specific published individuals: 11 annotated from the two founding kindreds ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/)), two p.Glu510Val kindreds ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)), one p.Asp550Ala family ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)), one classic kindred ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)), one girl with congenital glaucoma ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)) and one boy with aortoiliac disease ([PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)): roughly 25-35 individuals worldwide. The primary literature agrees: "Few families have been described and the genotypic and phenotypic spectrum is poorly defined, with variants in DDX58 (DExD/H-box helicase 58) being one of two identified causes, classified as SGMRT2" ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)). GTR lists 33 records for RIGI[GENE], so testing is widely available despite the rarity.

### <i class="fa-scale-balanced"></i> Finding 10: no survival data exists, and the "milder DDX58" claim is contradicted

No cohort, registry or natural history study reports survival, life expectancy or cause-specific mortality for Singleton-Merten syndrome of either genetic type. Prognosis has to be read from individual case outcomes.

The claim that the RIGI form is milder originated with the dental observation and was explicitly refuted in the report that raised it: "DDX58 mutations may be associated with the classic features of Singleton-Merten syndrome including dental dysplasia, tendon rupture, and severe cardiac sequela" ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)). <i class="fa-circle-xmark"></i> This dichotomy should not be used in counselling.

Outcome data points that do exist: transcatheter aortic valve replacement for severe aortic regurgitation ([PMID: 30343025](https://pubmed.ncbi.nlm.nih.gov/30343025/)); femoral head necrosis at 38 treated by core decompression where "A six-month post-operative follow-up revealed complete recovery with the absence of the initial symptoms and ability to resume normal daily activities" ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)), with histology showing osteopenia, widened medullary cavity and thin cortical bone; goniotomy, trabeculotomy and bilateral Baerveldt implants by age 2 for congenital glaucoma ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)).

{{figure:plot_7.png|caption=Natural history timeline of Singleton-Merten syndrome 2 assembled from HPO onset annotations and published case ages, from congenital glaucoma at intraocular pressure 45-47 mm Hg through childhood skin disease and arterial narrowing to aortic valve replacement and femoral head necrosis at 38.}}

### <i class="fa-microscope"></i> Finding 11: knockout mice are near-normal, gain-of-function transgenics get sick, no natural animal disease exists

IMPC genotype-phenotype data for *Rigi*^em1(IMPC)J^ (MGI:2442858, GeneID 230073) homozygotes return 6 significant calls covering two MP terms only: abnormal vocalization MP:0001529 (p = 2.1e-13, 1.2e-7, 1.9e-6 across pipelines) and abnormal coat/hair pigmentation MP:0002075 (p = 2.3e-11, 1.2e-7, 5.1e-5). No ocular, cardiovascular, dental, skeletal or skin inflammatory phenotype is called.

By contrast, "We report the spontaneous development of psoriasis-like skin lesions as an SMS-like symptom in transgenic mice harboring one of the RIG-I SMS variants, E373A" ([PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/)). The sister-gene model covers the cardiovascular gap: "hM-R822Q transgenic (Tg) mice developed SMS-like heart fibrosis, aortic valve enlargement, and aortic calcification with a systemic IFN-stimulated gene signature resulting in the activation of the adaptive immune response" ([PMID: 36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/)).

{{figure:plot_4.png|caption=How well the available mouse models reproduce Singleton-Merten syndrome 2 features. The Rigi knockout reproduces none; the RIG-I p.Glu373Ala transgenic reproduces the skin branch; the MDA5 p.Arg822Gln model covers cardiovascular and skeletal features through a different gene in the same pathway.}}

A direct OMIA search (omia.org, 2026-11-28) returned no phene record matching RIGI, DDX58 or Singleton-Merten. There is no naturally occurring animal counterpart.

---

## Mechanistic model

### Causal chain

1. A heterozygous missense variant in the *RIGI* ATPase module (p.Cys268Phe in the Walker A ATP binding site 264-271, p.Glu373Ala in the DECH box 372-375, p.Glu510Val and p.Asp550Ala in the helicase/HEL2i gate) **alters** the nucleotide-binding and translocation machinery of RIG-I. *Demonstrated: human genetics plus in vitro biochemistry ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/), [PMID: 30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/)).*
2. The altered ATPase **abolishes** ATP-driven kinetic proofreading, the step that normally ejects host RNA faster than viral 5'-triphosphate RNA. *Demonstrated: transient-state kinetics ([PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/)).*
   - Molecular branch: p.Glu373Ala **locks** the ATP-bound state, whereas p.Cys268Phe **produces** a tethered ring architecture and signals ATP-independently ([PMID: 30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/)). Both converge downstream.
3. Loss of proofreading **results in** persistent engagement of host RNA, including a 60S ribosomal expansion segment and incompletely 2'-O-methylated Cap1/Cap2 cellular mRNA, and **releases** the CARD2:HEL2i autoinhibitory interface guarded by the disordered CARDs-helicase linker. *Demonstrated: cryo-EM, HDX-MS ([PMID: 26609812](https://pubmed.ncbi.nlm.nih.gov/26609812/), [PMID: 35437807](https://pubmed.ncbi.nlm.nih.gov/35437807/)).*
4. Free CARDs **oligomerise and activate** MAVS on the mitochondrial outer membrane, which **recruits** TBK1 and IKK-epsilon. *Established pathway biology; GO:0039529, GO:0002753.*
5. TBK1/IKK-epsilon **phosphorylate** IRF3 and IRF7, which **drive** IFN-beta transcription (GO:0032728), with NF-kB driving IL-6, IL-8 and TNF. *Demonstrated in patient blood ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)).*
6. Secreted interferon **binds** IFNAR1/IFNAR2, **activates** JAK1 and TYK2, **assembles** ISGF3 and **produces** a systemic ISG signature. *Demonstrated: whole blood and single-cell RNA-seq ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/), [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)).*

The chain then branches by tissue:

7a. **Eye.** IFN-beta **activates** RSAD2-dependent autophagy in trabecular meshwork cells (CL:0002367), which **reduces** outflow and **raises** intraocular pressure, **causing** glaucoma. *Demonstrated in a RIGI system ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)).*

7b. **Skin.** ISG activation in keratinocytes (CL:0000312) and fibroblasts (CL:0000057) **feeds** the IL-23/IL-17A axis, which **recruits** neutrophils, dendritic cells and T cells and **produces** psoriasiform plaques. *Demonstrated: RIG-I p.Glu373Ala transgenic plus human lesional scRNA-seq ([PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/), [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)).*

7c. **Vessel and valve.** Sustained interferon signalling **is inferred to drive** osteogenic transdifferentiation of vascular smooth muscle cells (CL:0000359) through JAK2/STAT3 to BMP2 to RUNX2, **producing** hydroxyapatite deposition. <i class="fa-triangle-exclamation"></i> *Inferred, never tested in a RIGI system ([PMID: 36537334](https://pubmed.ncbi.nlm.nih.gov/36537334/), [PMID: 32190286](https://pubmed.ncbi.nlm.nih.gov/32190286/), [PMID: 40958051](https://pubmed.ncbi.nlm.nih.gov/40958051/)).*

7d. **Bone.** Type I interferon **suppresses** bone turnover, **reducing** osteoclast number (CL:0000092) and bone formation rate (CL:0000062), **producing** osteopenia and phalangeal osteolysis. *Demonstrated in the sister-gene model, inferred for RIGI ([PMID: 31366715](https://pubmed.ncbi.nlm.nih.gov/31366715/)).*

```dot
digraph sms2 {
  rankdir=LR;
  node [shape=box, style=rounded];
  "RIGI missense\nin ATPase module" -> "ATP proofreading\nfails";
  "ATP proofreading\nfails" -> "Host Cap1 RNA\nstays bound";
  "Host Cap1 RNA\nstays bound" -> "CARD2:HEL2i\nlatch released";
  "CARD2:HEL2i\nlatch released" -> "MAVS filament\non mitochondria";
  "MAVS filament\non mitochondria" -> "TBK1/IKKe\nIRF3/IRF7";
  "TBK1/IKKe\nIRF3/IRF7" -> "IFN-beta";
  "IFN-beta" -> "IFNAR1/2, JAK1/TYK2\nISGF3";
  "IFNAR1/2, JAK1/TYK2\nISGF3" -> "RSAD2 autophagy\nin trabecular meshwork";
  "RSAD2 autophagy\nin trabecular meshwork" -> "Glaucoma\n10/11";
  "IFNAR1/2, JAK1/TYK2\nISGF3" -> "IL-23/IL-17A\nin skin";
  "IL-23/IL-17A\nin skin" -> "Psoriasiform rash\n7/11";
  "IFNAR1/2, JAK1/TYK2\nISGF3" -> "Reduced osteoclast\nand osteoblast activity";
  "Reduced osteoclast\nand osteoblast activity" -> "Phalangeal osteolysis\n8/8";
  "IFNAR1/2, JAK1/TYK2\nISGF3" -> "JAK2/STAT3, BMP2,\nRUNX2 in VSMC" [style=dashed];
  "JAK2/STAT3, BMP2,\nRUNX2 in VSMC" -> "Aortic valve and\narterial calcification\n5/7" [style=dashed];
}
```

### Evidence status by branch

| Branch | Effector | Evidence source | Status |
|---|---|---|---|
| Eye (glaucoma) | IFN-beta to RSAD2 to autophagy | human TM cells plus mouse IOP, RIGI p.Asp550Ala | <i class="fa-circle-check"></i> demonstrated in RIGI |
| Skin (psoriasiform) | ISG to IL-23/IL-17A | RIG-I p.Glu373Ala transgenic mouse plus human scRNA-seq | <i class="fa-circle-check"></i> demonstrated in RIGI |
| Bone (osteolysis) | type I IFN to reduced bone turnover | MDA5 gain-of-function mouse, MAVS/IFNAR1 epistasis | <i class="fa-scale-balanced"></i> demonstrated for the pathway, not for RIGI |
| Vessel (calcification) | IFN to JAK2/STAT3 to BMP2 to RUNX2 | IL-29 in rat VSMC, IP-10/IL-17 in human coronary SMC, Athero-Express correlation | <i class="fa-circle-question"></i> inferred only |

---

## Report by template section

### 1. Disease information

A Mendelian multisystem disorder of innate immunity in which a cytosolic viral RNA receptor is constitutively active. Described by Singleton and Merten in 1973 as a skeletal and dental syndrome with aortic calcification, reassigned to the type I interferonopathies in 2015 when the causal genes were found ([PMID: 25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/), [PMID: 26363997](https://pubmed.ncbi.nlm.nih.gov/26363997/)).

| Resource | Identifier |
|---|---|
| <i class="fa-database"></i> MONDO | MONDO:0014575 |
| OMIM | 616298 (disease), 609631 (gene RIGI) |
| Orphanet | ORPHA:85191 (pooled with SMS1, no gene-specific code) |
| ICD-10 | Q78.8 (NTBT) |
| ICD-11 | LD24.KY (NTBT) |
| MeSH | supplementary concept UID 67537343 |
| MedGen | C4225380, 907372 |
| GARD | GARD:0016078 |
| UMLS | C4225380 |
| Gene | HGNC:19102, NCBI Gene 23586, Ensembl ENSG00000107201, UniProt O95786 |

Synonyms: SGMRT2; Singleton-Merten syndrome type 2; DDX58 Singleton-Merten dysplasia; atypical Singleton-Merten syndrome (historical and now inaccurate).

Information source: disease-level and case-level published literature only. There is no EHR cohort, patient registry or biobank series. The entire HPO frequency set derives from one publication (n = 11).

### 2. Etiology

**Primary cause.** A single heterozygous germline missense variant in *RIGI*. Monogenic, requiring no environmental trigger. Both founding variants show vertical transmission; de novo occurrence is reported.

**Genetic risk factors.** The four reported variants listed in Finding 1 and Finding 5. No susceptibility locus, GWAS signal or polygenic contribution has been described for SMS2. *RIGI* polymorphisms associate with other autoimmune phenotypes, and the common p.Asp580Glu variant is non-pathogenic ([PMID: 37342449](https://pubmed.ncbi.nlm.nih.gov/37342449/)).

**Modifier genes.** <i class="fa-triangle-exclamation"></i> **Not available.** No modifier has been mapped. The extreme intrafamilial variability on a single p.Glu510Val allele ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)) implies modifiers exist but none has been identified. Untested candidates from pathway logic: *ADAR*, *IFIH1*, *MAVS*, *IFNAR1*, *RSAD2* and IL-23/IL-17 axis genes. The ADAR1 link has independent support: deleting one *Adar* allele on a chronic dsRNA background produces "a severe disease that resembles interferonopathies caused by MDA5 gain-of-function protein mutations", with stunted growth, poorly developed teeth and skeletal abnormalities ([PMID: 40693792](https://pubmed.ncbi.nlm.nih.gov/40693792/)).

**Environmental risk factors.** **Not available.** Age is the only demonstrated modifier of expression: manifestations accumulate from infancy into adult life. No sex effect; both sexes are affected and transmit.

**Protective factors.** **Not available.** No protective allele or exposure identified. The only demonstrated protective interventions are pharmacological and in model systems: *Mavs* or *Ifnar1* deletion abolishes the skeletal lesion ([PMID: 31366715](https://pubmed.ncbi.nlm.nih.gov/31366715/)), chloroquine attenuates IFN-beta-driven IOP rise ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)), tofacitinib prevents skin disease onset ([PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/)).

**Gene-environment interaction.** Mechanistically predicted, not demonstrated in patients. Mutant RIG-I both signals without ligand and responds excessively to poly(I:C) ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)), so an RNA virus infection would be expected to superimpose an acute interferon surge on a raised baseline. No clinical series has tested this.

### 3. Phenotypes

Covered in Finding 3 with the full HPO table, frequencies, onset and course.

**Quality of life.** <i class="fa-triangle-exclamation"></i> **Not available as measured data.** No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to any SMS patient of either genetic type. Qualitative impact from case descriptions: glaucoma threatens vision and requires repeated surgery from toddlerhood; psoriasiform disease is chronic and visible; phalangeal osteolysis and joint subluxation impair hand function; femoral head necrosis caused loss of normal daily activity until surgically treated ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)). In the IFIH1 form, dental disease carries documented quality-of-life cost: "An early diagnosis is essential to prevent teeth loss and to improve the quality of life of these patients" ([PMID: 35754802](https://pubmed.ncbi.nlm.nih.gov/35754802/)).

### 4. Genetic and molecular information

Causal gene, variants, ACMG classification, allele frequency, somatic versus germline origin and functional consequence are covered in Findings 1, 4 and 5.

**Epigenetics.** <i class="fa-triangle-exclamation"></i> **Not available.** No DNA methylation, histone modification, chromatin accessibility or episignature study has been performed in SMS2, and none is listed in ENCODE, Roadmap or DiseaseMeth for this disease.

**Chromosomal abnormalities.** **Not applicable.** A naive ClinVar query at this locus returns 76 pathogenic chromosome 9p copy-number gains, none of which causes SMS2; they are large regional events spanning the gene. Karyotype, FISH and chromosomal microarray have no diagnostic role.

### 5. Environmental information

**Environmental factors.** **Not available.** No toxin, radiation, pollutant or occupational exposure has been linked to SMS2. CTD holds chemical-gene interactions for *DDX58* but none relates to this disease.

**Lifestyle factors.** **Not available.** No diet, smoking, alcohol or exercise association reported. General cardiovascular risk-factor control is reasonable in a patient with progressive arterial calcification, extrapolated from general cardiology.

**Infectious agents.** No pathogen causes SMS2. The relationship runs the other way: RIG-I senses 5'-triphosphate viral RNA, and the mutant receptor responds excessively to poly(I:C) as well as signalling without ligand ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)). A viral trigger for flares is plausible and clinically undocumented.

### 6. Mechanism and pathophysiology

Presented above as the numbered causal chain, the Graphviz diagram and the evidence-status table.

**Molecular pathways.** RIG-I-like receptor signalling (KEGG hsa04622), cytosolic RNA sensing, type I interferon signalling, JAK-STAT, NF-kB, IL-23/IL-17, BMP-SMAD (branches 7c and 7d).

**Cellular processes.** Chronic sterile inflammation, autophagy (7a), osteogenic transdifferentiation (7c), suppressed osteoclastogenesis and osteoblast activity (7d), keratinocyte hyperproliferation (7b).

**Protein dysfunction.** Gain of function by loss of ligand discrimination. No misfolding or aggregation. 44 PDB entries map to O95786, so both mutated positions are structurally resolved.

**Metabolic and biochemical.** No primary metabolic defect. The biochemical lesion is an ATPase whose hydrolysis step is uncoupled from substrate discrimination.

**Immune involvement.** Autoinflammation from constitutive innate signalling, with secondary autoimmunity in some patients (ANA, anti-dsDNA, anti-Sm positive SLE, [PMID: 35755559](https://pubmed.ncbi.nlm.nih.gov/35755559/)).

**Molecular profiling available.** Transcriptomics: blood ISG signature ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/)), lesional skin single-cell RNA-seq ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)), microarray of IFN-beta-treated and p.Asp550Ala trabecular meshwork cells identifying RSAD2 ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)). Proteomics: dried blood spot IFIT5, ISG15, OAS2 ([PMID: 40319946](https://pubmed.ncbi.nlm.nih.gov/40319946/)). Metabolomics, lipidomics, spatial transcriptomics, multi-omics integration and CRISPR screens in SMS2: **not available.**

**Ontology terms.** Process GO:0039529, GO:0002753, GO:0032728, GO:0032727, GO:0051607, GO:0071360, GO:0034344. Function GO:0016887, GO:0003725, GO:0038187, GO:0003724, GO:0008270. Component GO:0005829, GO:1990904. Chemicals ATP CHEBI:30616, ADP CHEBI:456216, zinc(2+) CHEBI:29105, hydroxyapatite CHEBI:52254, chloroquine CHEBI:3638.

### 7. Anatomical structures affected

**Organ level, primary:** eye UBERON:0000970, skin UBERON:0002097, aortic valve UBERON:0002137, thoracic aorta UBERON:0001515, phalanges of the hand UBERON:0003221, teeth UBERON:0001091 in some families.

**Organ level, secondary:** aortoiliac segment UBERON:0001508 and superior mesenteric artery UBERON:0001182 ([PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)); left ventricle through valve-related overload; femoral head UBERON:0001500 ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)); kidney through renal hypertension in one case ([PMID: 35755559](https://pubmed.ncbi.nlm.nih.gov/35755559/)); skeletal muscle with weakness and atrophy.

**Body systems:** visual, integumentary, cardiovascular, skeletal, immune. The nervous system is involved only indirectly through optic neuropathy; basal ganglia calcification is a feature of the IFIH1 form ([PMID: 28605144](https://pubmed.ncbi.nlm.nih.gov/28605144/)) and is not established in RIGI disease.

| Structure | UBERON | Cell type | CL | Lesion |
|---|---|---|---|---|
| Trabecular meshwork | UBERON:0002894 | trabecular meshwork cell | CL:0002367 | autophagy, cell loss, outflow failure |
| Epidermis | UBERON:0001003 | keratinocyte | CL:0000312 | ISG activation, hyperplasia |
| Dermis | UBERON:0002067 | fibroblast | CL:0000057 | ISG activation |
| Skin infiltrate | UBERON:0002097 | neutrophil, dendritic cell, T cell | CL:0000775, CL:0000451, CL:0000084 | inflammatory infiltrate |
| Aortic valve, arterial media | UBERON:0002137, UBERON:0004695 | vascular smooth muscle cell | CL:0000359 | inferred osteogenic transdifferentiation |
| Bone | UBERON:0001474 | osteoclast, osteoblast | CL:0000092, CL:0000062 | reduced number and activity |
| Tooth | UBERON:0001091 | odontoblast | CL:0000060 | dysplasia in classic presentations |

**Subcellular:** cytosol GO:0005829 (site of the mutant receptor), mitochondrial outer membrane GO:0005741 (MAVS platform), autophagosome GO:0005776 (branch 7a), nucleus GO:0005634 (ISGF3 transcription).

**Lateralization:** bilateral and broadly symmetric. Glaucoma is bilateral (IOP 45 and 47 mm Hg in the two eyes of one patient); phalangeal osteolysis is bilateral; skin disease is distributed. Arterial calcification is regionally patchy, favouring the aortic root, thoracic aorta and aortoiliac bifurcation.

### 8. Temporal development

**Onset.** Pediatric. HPO onset annotations (n = 11): childhood 5/11, juvenile 4/11, young adult 2/11. Earliest documented onset is congenital glaucoma presenting by age 2 ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)). Onset is insidious: the interferon signature is constitutive from birth, and each organ lesion becomes apparent when accumulated damage crosses a threshold.

**Progression.** Chronic, lifelong and progressive for the structural lesions. Skin disease fluctuates and remits with treatment. No stage classification exists. Three functional stages are visible in the literature: presymptomatic with a raised interferon score; organ-specific presentation, usually ocular or cutaneous, in childhood; accumulated structural damage with valve dysfunction, arterial stenosis and skeletal complications in adult life.

**Rate.** <i class="fa-triangle-exclamation"></i> **Not available.** Serial imaging or IOP data across a cohort have never been published.

**Remission.** No spontaneous remission of structural lesions. Treatment-induced remission of skin disease is documented: ruxolitinib cleared psoriatic lesions within days in SMS1 ([PMID: 35410415](https://pubmed.ncbi.nlm.nih.gov/35410415/)); tofacitinib improved lesions with recurrence on withdrawal and response on rechallenge ([PMID: 40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/)). Calcification does not reverse.

**Critical periods.** Inferred. The first decade is the window in which glaucoma can be detected before optic nerve loss, and the window in which aortic calcification is presumed to begin. Whether starting JAK inhibition in that window prevents calcification is untested.

### 9. Inheritance and population

Prevalence, incidence and case count are covered in Finding 9.

**Inheritance.** Autosomal dominant HP:0000006, with vertical transmission across multiple generations. De novo variants occur.

**Penetrance.** Near-complete for at least one manifestation; JOAG was present in all affected individuals in two p.Glu510Val kindreds ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)). Penetrance for any individual feature is incomplete and age-dependent.

**Expressivity.** Highly variable, including within a single family on a single allele, ranging from isolated glaucoma to severe multisystem disease.

**Anticipation.** **Not applicable.** A missense disease, not a repeat expansion; no generational increase in severity reported.

**Germline mosaicism.** **Not reported** and not formally excluded. Counselling for apparently de novo cases should acknowledge the residual possibility.

**Founder effects.** None. The recurrent variants recur because the ATPase module is a functional hotspot; the p.Glu510Val kindreds have "different ethnic background" ([PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)).

**Consanguinity.** **Not applicable** to a dominant disorder.

**Carrier frequency.** Effectively zero. Both founding variants are absent from gnomAD v4 and from all 27 dbSNP population studies, against a working positive control at AF 0.246 in the same gene.

**Population demographics.** No ethnic or geographic clustering. Reported families span North American, European, Brazilian and Middle Eastern ancestries. Sex ratio approximately 1:1. Age of reported individuals runs from 2 to 38 years, which reflects ascertainment and not the true distribution.

### 10. Diagnostics

Laboratory testing, biomarkers, imaging, histopathology and the genetic testing route are covered in Finding 8.

**Genetic testing, by utility.** A type I interferonopathy or autoinflammatory panel including *RIGI*, *IFIH1*, *TREX1*, *RNASEH2A/B/C*, *SAMHD1*, *ADAR*, *STING1*, *COPA*, *PSMB8*, *ISG15*; whole exome sequencing (80% diagnostic yield in a suspected interferonopathy cohort); single-gene *RIGI* sequencing where the phenotype is characteristic. Whole genome sequencing adds little over exome for a coding missense disease. <i class="fa-circle-xmark"></i> Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat expansion testing have no role. Variant interpretation should weight location: residues 250-560 spanning the ATP binding site, DECH box and HEL2i gate carry the established mechanism, while variants in the CARDs or the C-terminal RNA-binding domain do not fit it.

**Clinical criteria.** No consensus diagnostic criteria or society guideline exists. The practical operational definition is a RIGI gain-of-function variant plus at least one characteristic manifestation from the glaucoma, psoriasiform skin, vascular calcification or phalangeal osteolysis set, usually with a raised interferon score.

**Differential diagnosis.**

| Condition | Gene | Distinguishing features |
|---|---|---|
| Singleton-Merten syndrome 1 | *IFIH1* | Same clinical spectrum; separable only by sequencing. Basal ganglia calcification and Jaccoud-like arthropathy more typical ([PMID: 28605144](https://pubmed.ncbi.nlm.nih.gov/28605144/)) |
| Aicardi-Goutieres syndrome | *TREX1*, *RNASEH2A/B/C*, *SAMHD1*, *ADAR*, *IFIH1*, *RNU7-1* | Early encephalopathy, intracranial calcification, CSF lymphocytosis; vascular calcification and glaucoma are not features |
| SAVI | *STING1* | Interstitial lung disease, acral vasculopathy and ulceration |
| COPA syndrome | *COPA* | Interstitial lung disease from early childhood, arthritis, systemic inflammation ([PMID: 42340344](https://pubmed.ncbi.nlm.nih.gov/42340344/)) |
| ISG15 deficiency | *ISG15* | Inflammatory skin lesions, interstitial pneumonia, basal ganglia calcification ([PMID: 40318816](https://pubmed.ncbi.nlm.nih.gov/40318816/)) |
| Spondyloenchondrodysplasia | *ACP5* | Platyspondyly, immune deficiency, monogenic lupus ([PMID: 39560632](https://pubmed.ncbi.nlm.nih.gov/39560632/)) |
| Generalised arterial calcification of infancy | *ENPP1*, *ABCC6* | Neonatal arterial calcification without interferon signature, glaucoma or psoriasis |
| Primary congenital glaucoma | *CYP1B1*, *LTBP2* | Isolated ocular disease, normal interferon score |

**Screening.** Cascade predictive testing of first-degree relatives of a known carrier is the only screening with established value, because an asymptomatic carrier child needs tonometry. Newborn screening and population carrier screening are **not applicable** given the rarity.

### 11. Outcome and prognosis

Survival, mortality and the refuted severity claim are covered in Finding 10.

<i class="fa-triangle-exclamation"></i> **Survival rate, life expectancy, mortality rate and disease-specific mortality: not available.** These fields should be recorded as unknown rather than estimated.

**Morbidity by organ.** Vision is the dominant early morbidity, and outcome depends on detection before optic nerve loss. Cardiovascular disease is the mortality risk: progressive valve and arterial calcification leading to stenosis or regurgitation, with TAVR performed for severe aortic regurgitation ([PMID: 30343025](https://pubmed.ncbi.nlm.nih.gov/30343025/)) and aortoiliac/mesenteric narrowing causing claudication-type symptoms in childhood ([PMID: 41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/)). Skeletal morbidity includes osteolysis, osteopenia, joint subluxation, tendon rupture and femoral head necrosis, which responded to core decompression ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)). Skin disease is chronic, visible and treatment-responsive.

**Quality of life measures: not available.**

**Prognostic factors and biomarkers.** The interferon score and the extent of vascular calcification on CT are the obvious candidates; neither has been validated against any outcome in this disease. Genotype is not currently prognostic, since the same allele produces isolated glaucoma in one carrier and multisystem disease in another.

### 12. Treatment

<i class="fa-triangle-exclamation"></i> There is no approved therapy and no interventional clinical trial for SMS2. A ClinicalTrials.gov query (2026-11-28) for "Singleton-Merten syndrome" returns one study, NCT05204771, a completed prenatal ultrasound study where the SMS tag is incidental. All pharmacotherapy is off-label and extrapolated.

<i class="fa-pills"></i> **JAK inhibition** (NCIT:C129974) acts at step 6 of the causal chain.

| Drug | NCIT | Target | Evidence |
|---|---|---|---|
| Tofacitinib | C116876 | JAK1/JAK3 | Prevented onset and improved established skin lesions in RIG-I p.Glu373Ala transgenic mice ([PMID: 33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/)); improved psoriatic lesions in an IFIH1 AGS7/SMS1 patient with recurrence on withdrawal and response on rechallenge ([PMID: 40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/)) |
| Ruxolitinib | C71722 | JAK1/JAK2 | In SMS1, "Within days of treatment, psoriatic skin lesions resolved completely and the IFN signature normalized" ([PMID: 35410415](https://pubmed.ncbi.nlm.nih.gov/35410415/)) |
| Baricitinib | C116639 | JAK1/JAK2 | Controlled refractory chilblains and skin ulcers in AGS-SMS overlap while reducing ISG overexpression ([PMID: 40116369](https://pubmed.ncbi.nlm.nih.gov/40116369/)) |
| Anifrolumab | C106247 | anti-IFNAR1 antibody | Sustained IFN score suppression in SAVI, allowing JAK inhibitor discontinuation ([PMID: 40007227](https://pubmed.ncbi.nlm.nih.gov/40007227/)) |

<i class="fa-scale-balanced"></i> Benefit is partial and organ-dependent. In a retrospective comparison of 12 treated versus 20 untreated AGS-gene interferonopathy patients, "Treatment showed improvement in immunological and dermatological symptoms, while the impact on neurological manifestations was limited and heterogeneous, with greater benefits in patients with mild or intermediate phenotypes and earlier treatment initiation" ([PMID: 41871482](https://pubmed.ncbi.nlm.nih.gov/41871482/)). Class adverse events include infection, with five herpes zoster infections among nine infected patients in a juvenile dermatomyositis cohort treated with JAK inhibitors, plus weight gain in three ([PMID: 40411753](https://pubmed.ncbi.nlm.nih.gov/40411753/)). Baricitinib has also been discontinued for persistent and worsening adverse effects in one AGS case ([PMID: 39748568](https://pubmed.ncbi.nlm.nih.gov/39748568/)).

**Experimental agents in type I interferonopathy** (none SMS-specific): IMSB301 phase 1b open-label monotherapy, 28 days twice daily, n = 6, recruiting (NCT07364513); BI 3000202 phase 1, n = 16, 4 weeks low dose then 36 weeks high dose, enrolling AGS, COPA syndrome and familial chilblain lupus, active not recruiting (NCT06878365); a 500-patient European natural history cohort (NCT07040774); an iPSC and gene-editing platform study, n = 6 (NCT07889947).

**Surgical and interventional.** Glaucoma: goniotomy, trabeculotomy and Baerveldt implant, with medical IOP lowering first line ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)). Aortic valve: transcatheter aortic valve replacement NCIT:C102778 ([PMID: 30343025](https://pubmed.ncbi.nlm.nih.gov/30343025/)). Hip: core decompression ([PMID: 34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/)). Joint deformity in AGS-SMS overlap responded to soft tissue release of hip and knee ([PMID: 40116369](https://pubmed.ncbi.nlm.nih.gov/40116369/)). Dental rehabilitation with implant-retained prostheses is documented in the IFIH1 form ([PMID: 40197712](https://pubmed.ncbi.nlm.nih.gov/40197712/)).

**Supportive care.** Topical therapy and standard psoriasis management; physiotherapy and occupational therapy for hand function and joint subluxation; low-vision support; dental restoration in classic presentations.

**Gene therapy, cell therapy, RNA therapeutics, pharmacogenomics: not available** for this disease. <i class="fa-lightbulb"></i> Allele-selective silencing of the mutant *RIGI* transcript is theoretically attractive because the knockout mouse is near-normal, meaning the wild-type allele is dispensable. This has not been tried. Allogeneic HSCT has been performed once in a different interferonopathy (SAVI) with resolution of skin lesions and stable lung disease at 12 months ([PMID: 42137281](https://pubmed.ncbi.nlm.nih.gov/42137281/)), which establishes a precedent and not an indication.

**Treatment strategy.** No validated algorithm exists. The defensible approach: confirm the genotype, measure the interferon score, treat present organ lesions with established organ-specific intervention, and consider a JAK inhibitor where inflammatory disease is active, using the interferon score to monitor.

### 13. Prevention

**Primary prevention: not applicable** for a germline variant present from conception. The only primary prevention is reproductive: preimplantation genetic testing for monogenic disease or prenatal diagnosis by chorionic villus sampling or amniocentesis, both technically straightforward once the familial variant is known.

**Secondary prevention.** Cascade predictive testing of first-degree relatives followed by surveillance in carriers. The case for ocular surveillance is strong because a 2-year-old had sight-threatening pressure with no external sign ([PMID: 37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/)). A reasonable schedule extrapolated from case reports, with <i class="fa-triangle-exclamation"></i> no published evidence-based protocol: tonometry and optic disc examination from infancy and at least annually; echocardiography at diagnosis and periodically; cross-sectional vascular imaging where symptoms or murmurs appear; hand radiographs if symptomatic.

**Tertiary prevention.** IOP control to prevent optic nerve loss; valve surveillance to time intervention before ventricular decompensation; interferon suppression for skin and systemic inflammation; standard cardiovascular risk-factor management.

**Genetic counselling.** Autosomal dominant, 50% recurrence risk per pregnancy for an affected parent. Counselling must convey that expressivity is extreme and unpredictable, that the same variant can give isolated glaucoma in one relative and multisystem disease in another, and that severity in an at-risk child cannot be predicted from the proband.

**Immunization, public health interventions, environmental interventions, behavioural interventions, prophylaxis: not applicable.** Routine childhood immunisation follows national schedules, with the standard caution for live vaccines in a patient on a JAK inhibitor.

### 14. Other species and natural disease

**Natural disease in animals: none known.** A direct OMIA search returned no phene record matching RIGI, DDX58 or Singleton-Merten. No veterinary relevance, no affected breed (no VBO term applicable), no zoonotic potential and no cross-species transmission. All animal disease in this area is engineered.

| Species | NCBI Taxon | Gene | Identifier |
|---|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | *Rigi* | MGI:2442858, GeneID 230073 |
| *Rattus norvegicus* | NCBITaxon:10116 | *Rig1* | RGD:1309460, GeneID 297989 |
| *Danio rerio* | NCBITaxon:7955 | *rigi* | ZDB-GENE-090821-7, GeneID 100333797 |
| *Xenopus tropicalis* | NCBITaxon:8364 | *rigi* | |
| *Sus scrofa* | NCBITaxon:9823 | *RIGI* | GeneID 396723 |
| *Bos taurus* | NCBITaxon:9913 | *RIGI* | GeneID 504760 |
| *Canis lupus familiaris* | NCBITaxon:9615 | *RIGI* | GeneID 100855560 |
| *Caenorhabditis elegans* | NCBITaxon:6239 | *drh-1*, *drh-3* | divergent paralogs |

*Gallus gallus* has no *RIGI* gene record in NCBI Gene (count = 0), consistent with the known loss of RIG-I in chicken, so avian models are unavailable.

**Comparative biology.** The RIG-I to MAVS to interferon axis is conserved across vertebrates. The *C. elegans drh-1* branch functions in antiviral RNA interference, since invertebrates lack interferon entirely, so the disease mechanism cannot be modelled in invertebrates.

### 15. Model organisms

Covered in Finding 11 with the IMPC statistics and the transgenic comparison.

**Cellular and in vitro models.** HEK293 and HEK293T type I interferon promoter luciferase reporters transfected with wild-type or mutant *DDX58*, with or without poly(I:C), are the standard functional assay for new variants ([PMID: 30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/), [PMID: 33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/)). Primary human trabecular meshwork cells carrying p.Asp550Ala, with IFN-beta treatment, autophagy flux measurement, RSAD2 siRNA knockdown and microarray, model the ocular branch ([PMID: 38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/)). Purified recombinant RIG-I with transient-state kinetics and HDX-MS resolves the ATPase defect ([PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/), [PMID: 30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/)). An iPSC and gene-editing platform for type I interferonopathies is recruiting (NCT07889947).

**Model limitations.** No single model reproduces the full syndrome. No RIGI knock-in mouse carrying a patient allele at the endogenous locus has been reported; the existing transgenic is overexpression-based. No model has reproduced glaucoma from a RIGI mutation in vivo, only from exogenous IFN-beta injection. No dental phenotype has been modelled. The absence of a calcification phenotype in any RIGI model is why branch 7c remains inferred.

**Resources.** MGI, IMPC, IMSR, EMMA, MMRRC for mouse; RGD for rat; ZFIN for zebrafish; WormBase for *drh-1/drh-3*; Alliance of Genome Resources for ortholog and phenotype integration; Cellosaurus and ATCC for cell lines.

---

## Evidence base

| PMID | Paper | How it supports or challenges the findings |
|---|---|---|
| [25620203](https://pubmed.ncbi.nlm.nih.gov/25620203/) | *Mutations in DDX58, which encodes RIG-I, cause atypical Singleton-Merten syndrome* | Founding report. Establishes the gene, the ATP-motif location of both variants, constitutive activation, and the normal dentition that produced the "atypical" label. Sole source of every HPO frequency |
| [33495304](https://pubmed.ncbi.nlm.nih.gov/33495304/) | *DDX58(RIG-I)-related disease is associated with tissue-specific interferon pathway activation* | Two p.Glu510Val kindreds; JOAG in all affected individuals with otherwise extreme variability; lesional-only ISG activation by single-cell RNA-seq |
| [30574673](https://pubmed.ncbi.nlm.nih.gov/30574673/) | *DDX58 and Classic Singleton-Merten Syndrome* | Challenges the mild-RIGI claim: a RIGI kindred with dental dysplasia, tendon rupture and severe cardiac sequelae. Also confirms constitutive type I interferon in patient blood |
| [35580046](https://pubmed.ncbi.nlm.nih.gov/35580046/) | *A loosened gating mechanism of RIG-I leads to autoimmune disorders* | HEL2i variants p.Glu510Val and p.Gln517His degrade self-RNA proofreading by loosening the latch-gate, giving mild and severe phenotypes respectively |
| [30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/) | *RIG-I uses an ATPase-powered translocation-throttling mechanism for kinetic proofreading* | The core mechanistic step: ATP binding without hydrolysis makes RIG-I promiscuous |
| [30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/) | *HDX-MS reveals dysregulated checkpoints that compromise discrimination against self RNA* | Separates p.Glu373Ala (ATP-locked) from p.Cys268Phe (ATP-independent, tethered ring) |
| [26609812](https://pubmed.ncbi.nlm.nih.gov/26609812/) | *ATP hydrolysis by the viral RNA sensor RIG-I prevents unintentional recognition of self-RNA* | Identifies the 60S ribosomal expansion segment as the bound self-RNA |
| [30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) | *Unified mechanisms for self-RNA recognition by RIG-I Singleton-Merten syndrome variants* | Second route to the activated conformation for the P-loop variant |
| [35437807](https://pubmed.ncbi.nlm.nih.gov/35437807/) | *The intrinsically disordered CARDs-helicase linker in RIG-I is a molecular gate for RNA proofreading* | Establishes that proofreading is a required safeguard, so its loss suffices to cause self-RNA signalling |
| [38752537](https://pubmed.ncbi.nlm.nih.gov/38752537/) | *DDX58 variant triggers IFN-beta-induced autophagy in trabecular meshwork and influences intraocular pressure* | The ocular branch, demonstrated in a RIGI system with RSAD2 as the effector |
| [33119735](https://pubmed.ncbi.nlm.nih.gov/33119735/) | *Psoriasis-like skin disorder in transgenic mice expressing a RIG-I Singleton-Merten syndrome variant* | The skin branch and the only RIG-I SMS mouse; IL-17A required, tofacitinib effective |
| [31366715](https://pubmed.ncbi.nlm.nih.gov/31366715/) | *Singleton-Merten syndrome-like skeletal abnormalities in mice with constitutively activated MDA5* | MAVS and IFNAR1 epistasis placing the bone lesion downstream of interferon |
| [36426976](https://pubmed.ncbi.nlm.nih.gov/36426976/) | *Double-stranded RNA induces mortality in an MDA5-mediated type I interferonopathy model* | Only model reproducing the cardiovascular features, via MDA5 |
| [36537334](https://pubmed.ncbi.nlm.nih.gov/36537334/) | *Interleukin-29 accelerates vascular calcification via JAK2/STAT3/BMP2 signaling* | Supplies the inferred interferon-to-osteogenic-switch step for branch 7c |
| [32190286](https://pubmed.ncbi.nlm.nih.gov/32190286/) | *Serum IP-10 and IL-17 from Kawasaki disease patients induce calcification-related genes* | Links CXCL10 and IL-17, both elevated in interferonopathy, to SMAD1/5-RUNX2 in coronary smooth muscle |
| [40958051](https://pubmed.ncbi.nlm.nih.gov/40958051/) | *Smooth muscle expression of RNA editing enzyme ADAR1 controls activation of the RNA sensor MDA5 in atherosclerosis* | Human tissue evidence that ISG expression tracks with plaque calcification |
| [42328836](https://pubmed.ncbi.nlm.nih.gov/42328836/) | *From interferon signature to the clinical picture: type I interferonopathies* | Diagnostic performance: 31/34 interferon score positive, 37/46 solved by WES, CXCL10 correlation rs = 0.4994 |
| [30413290](https://pubmed.ncbi.nlm.nih.gov/30413290/) | *Comparison of RT-qPCR and Nanostring in the measurement of blood interferon response* | Defines the 6-gene ISG panel |
| [40319946](https://pubmed.ncbi.nlm.nih.gov/40319946/) | *Dried blood spot proteome identifies subclinical interferon signature in neonates* | Presymptomatic detection, with CGD cross-reactivity limiting specificity |
| [37769987](https://pubmed.ncbi.nlm.nih.gov/37769987/) | *Glaucoma in a patient with Singleton-Merten syndrome* | Sight-threatening IOP at 45 and 47 mm Hg without external signs; also records abnormal dentition in a RIGI case |
| [41536870](https://pubmed.ncbi.nlm.nih.gov/41536870/) | *Aortoiliac and superior mesenteric artery narrowing and calcification in Singleton-Merten syndrome* | Defines the required extent of vascular imaging |
| [34189824](https://pubmed.ncbi.nlm.nih.gov/34189824/) | *Singleton-Merten syndrome: a rare cause of femoral head necrosis* | Adult skeletal complication with complete recovery after core decompression |
| [30343025](https://pubmed.ncbi.nlm.nih.gov/30343025/) | *Transcatheter aortic valve replacement for severe aortic regurgitation in Singleton-Merten syndrome* | Documents the cardiac endpoint and its intervention |
| [35410415](https://pubmed.ncbi.nlm.nih.gov/35410415/) | *Precision treatment of Singleton-Merten syndrome with ruxolitinib* | Rapid clinical and biomarker response to JAK inhibition in SMS, IFIH1 form |
| [40176112](https://pubmed.ncbi.nlm.nih.gov/40176112/) | *Tofacitinib treatment for psoriatic skin lesions associated with AGS7/SMS1* | Withdrawal-rechallenge evidence of causality for JAK inhibition |
| [41871482](https://pubmed.ncbi.nlm.nih.gov/41871482/) | *Efficacy of JAK1/2 inhibitors in AGS gene-related interferonopathies* | 12 treated vs 20 untreated: improvement is organ-dependent and partial |
| [40007227](https://pubmed.ncbi.nlm.nih.gov/40007227/) | *Sustained interferon signature suppression with anifrolumab in SAVI* | IFNAR1 blockade as the upstream alternative when JAK inhibition fails |
| [28605144](https://pubmed.ncbi.nlm.nih.gov/28605144/) | *Musculoskeletal disease in MDA5-related type I interferonopathy* | Defines the IFIH1 differential, including basal ganglia calcification and glaucoma |
| [40693792](https://pubmed.ncbi.nlm.nih.gov/40693792/) | *ADAR1 haploinsufficiency and sustained picornaviral RdRp dsRNA synthesis synergize* | Supports ADAR1 as a candidate modifier: Adar+/- on a dsRNA background gives an SMS-like disease |
| [26363997](https://pubmed.ncbi.nlm.nih.gov/26363997/) | *Type I interferonopathies* | Places SMS within the interferonopathy class and its treatment logic |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **Single-cohort dependency in every frequency.** All 16 HPO annotations trace to one 2015 paper with n = 11 from two kindreds. Every percentage in Finding 3 carries a wide and uncomputed confidence interval, and the three 0/11 negatives (dentition, scoliosis, arrhythmia) are already contradicted by later case reports that have not been curated.

<i class="fa-triangle-exclamation"></i> **The calcification mechanism has never been tested in a RIGI system.** Branch 7c is assembled from IL-29, CXCL10/IL-17 and ADAR1 work in atherosclerosis, chronic kidney disease and Kawasaki disease. This is the part of the disease that kills people, and it is the part with the weakest mechanistic support.

<i class="fa-triangle-exclamation"></i> **No natural history, survival or quality-of-life data exist.** Orphanet returns HTTP 404 for both epidemiology and natural history on ORPHA:85191. Sections on progression rate, life expectancy and disability outcomes are declarations of absence.

<i class="fa-triangle-exclamation"></i> **No prevalence measurement is possible.** Orphanet pools SMS1 and SMS2 under one code, and ICD-10 Q78.8 and ICD-11 LD24.KY are both broader than the disease, so administrative data cannot identify these patients. The under-1-per-1,000,000 figure is an upper bound from case counting.

<i class="fa-triangle-exclamation"></i> **Modifier genes, epigenetics and gene-environment interaction have no published data** for this disease, despite intrafamilial variability on a single allele that demands a modifier explanation.

<i class="fa-triangle-exclamation"></i> **No RIGI knock-in mouse at the endogenous locus exists.** The one RIG-I SMS mouse is an overexpression transgenic, which inflates the signal and reproduces only the skin branch. No model reproduces glaucoma from the mutation itself, dental disease or calcification.

<i class="fa-triangle-exclamation"></i> **All therapy is extrapolated.** No SMS2 patient has been reported in a prospective treatment study. The efficacy evidence comes from one mouse model, from the IFIH1 form of the same syndrome, and from other interferonopathies.

---

## Proposed follow-up experiments and actions

<i class="fa-arrow-right"></i> **Build a RIGI knock-in mouse at the endogenous locus** carrying p.Glu373Ala or p.Cys268Phe, with longitudinal tonometry, echocardiography, micro-CT calcium scoring and bone histomorphometry from weaning to 12 months. This is the single experiment that would convert branch 7c from inferred to demonstrated or refute it. Crossing onto *Mavs*-null and *Ifnar1*-null backgrounds would localise the calcification lesion the way [PMID: 31366715](https://pubmed.ncbi.nlm.nih.gov/31366715/) localised the bone lesion.

<i class="fa-arrow-right"></i> **Test the calcification mechanism directly in vitro** by differentiating patient or isogenic gene-edited iPSC-derived vascular smooth muscle cells carrying p.Glu373Ala, measuring RUNX2, BMP2, alkaline phosphatase and calcium deposition, with and without JAK2/STAT3 inhibition. The iPSC platform study NCT07889947 provides a route.

<i class="fa-arrow-right"></i> **Assemble an international natural history cohort** with serial interferon scores, tonometry and CT calcium scoring. This would produce the first progression rates, the first validated prognostic marker and the first survival estimate. NCT07040774, the 500-patient European interferonopathy cohort, could absorb SMS2 patients if RIGI is in its inclusion criteria.

<i class="fa-flask"></i> **Test the ATP-dependence prediction.** p.Glu373Ala is ATP-locked while p.Cys268Phe signals without ATP ([PMID: 30560918](https://pubmed.ncbi.nlm.nih.gov/30560918/)). A RIG-I ATPase-site inhibitor should suppress interferon output in p.Glu373Ala cells and not in p.Cys268Phe cells. A negative result would mean the two alleles converge earlier than the HDX-MS data imply.

<i class="fa-arrow-right"></i> **Re-curate the HPO annotation set** to include the post-2015 RIGI families, which would change the dentition, tendon rupture and arthropathy frequencies and remove the misleading 0/11 dentition negative. Request a gene-specific Orphanet code to separate RIGI from IFIH1 disease.

<i class="fa-arrow-right"></i> **Prospective trial of early JAK inhibition with vascular calcium as the primary endpoint.** The open question is whether calcification is JAK2/STAT3-dependent downstream of interferon, in which case early treatment would prevent it, or seeded in a developmental window that closes before diagnosis, in which case it would not. Resolving that question changes when treatment should start.

<i class="fa-lightbulb"></i> **Evaluate allele-selective silencing of the mutant *RIGI* transcript.** The IMPC knockout data show the wild-type allele is dispensable in mouse, so an allele-specific siRNA or ASO would be expected to be tolerated. No such reagent has been reported for this gene.


## Artifacts

- [OpenScientist final report](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Singleton-Merten_Syndrome_2-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 41 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 32 |
| Quoted claims found in source | 32 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 41 |
| On topic | 28 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 89 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Terms whose name was checked | 53 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 19 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014575` (3 mentions) - the report calls it "<i class="fa-database"></i> MONDO"; MONDO calls it **Singleton-Merten syndrome 2**
- `HP:0000685` (1 mention) - the report calls it "Dental dysplasia"; HP calls it **Hypoplasia of teeth**
- `GO:0039529` (3 mentions) - the report calls it "IDA"; GO calls it **RIG-I signaling pathway**
- `GO:0002753` (3 mentions) - the report calls it "IDA"; GO calls it **cytoplasmic pattern recognition receptor signaling pathway**
- `GO:0032728` (3 mentions) - the report calls it "IDA"; GO calls it **positive regulation of interferon-beta production**
- `GO:0032727` (2 mentions) - the report calls it "IDA"; GO calls it **positive regulation of interferon-alpha production**
- `GO:0051607` (2 mentions) - the report calls it "IDA"; GO calls it **defense response to virus**
- `GO:0071360` (2 mentions) - the report calls it "IMP"; GO calls it **cellular response to exogenous dsRNA**
- `GO:0034344` (2 mentions) - the report calls it "TAS"; GO calls it **regulation of type III interferon production**
- `GO:0016887` (2 mentions) - the report calls it "IMP"; GO calls it **ATP hydrolysis activity**
- `GO:0003725` (2 mentions) - the report calls it "IDA"; GO calls it **double-stranded RNA binding**
- `GO:0038187` (2 mentions) - the report calls it "IDA"; GO calls it **pattern recognition receptor activity**
- `GO:0005829` (3 mentions) - the report calls it "IDA, HPA", "site of the mutant receptor"; GO calls it **cytosol**
- `MP:0001529` (1 mention) - the report calls it "p = 2.1e-13, 1.2e-7, 1.9e-6 across pipelines"; MP calls it **abnormal vocalization**
- `UBERON:0002894` (1 mention) - the report calls it "Trabecular meshwork"; UBERON calls it **olfactory cortex**
- `GO:0005741` (1 mention) - the report calls it "MAVS platform"; GO calls it **mitochondrial outer membrane**
- `GO:0005776` (1 mention) - the report calls it "branch 7a"; GO calls it **autophagosome**
- `GO:0005634` (1 mention) - the report calls it "ISGF3 transcription"; GO calls it **nucleus**
- `NCIT:C129974` (1 mention) - the report calls it "JAK inhibition"; NCIT calls it **Inosine Triphosphatase Deficiency**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0025526` (3 mentions) - the report calls it "Psoriasiform rash", "Psoriasiform lesion"; HP calls it **Psoriasiform lesion**
- `HP:0004380` (3 mentions) - the report calls it "Aortic or arterial calcification", "Aortic valve calcification"; HP calls it **Aortic valve calcification**
- `HP:0012109` (1 mention) - the report calls it "Juvenile open-angle glaucoma"; HP calls it **Angle closure glaucoma**, and lists "Narrow angle glaucoma" among its other names
- `HP:0011842` (1 mention) - the report calls it "Skeletal abnormality"; HP calls it **Abnormal skeletal morphology**
- `CL:0000359` (2 mentions) - the report calls it "vascular smooth muscle cell"; CL calls it **vascular associated smooth muscle cell**, and lists "vascular smooth muscle cell" among its other names
- `UBERON:0002097` (2 mentions) - the report calls it "Skin infiltrate"; UBERON calls it **skin of body**, and lists "skin" among its other names
- `UBERON:0001091` (2 mentions) - the report calls it "Tooth"; UBERON calls it **calcareous tooth**, and lists "tooth" among its other names
- `UBERON:0001003` (1 mention) - the report calls it "Epidermis"; UBERON calls it **skin epidermis**, and lists "epidermis" among its other names
- `UBERON:0001474` (1 mention) - the report calls it "Bone"; UBERON calls it **bone element**, and lists "bone" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0025526` - called "Psoriasiform rash", "Psoriasiform lesion"
- `HP:0004380` - called "Aortic or arterial calcification", "Aortic valve calcification"
- `GO:0005829` - called "IDA, HPA", "site of the mutant receptor"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `UMLS`, `MGI`, `RGD`.