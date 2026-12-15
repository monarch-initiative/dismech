---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T23:51:16.991982'
end_time: '2026-11-29T00:38:58.758223'
duration_seconds: 2861.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Pancreatic Lipase Deficiency
  mondo_id: MONDO:0013700
  category: Mendelian
  causal_genes: PNLIP
  omim_id: OMIM:614338
  synonyms: pancreatic triglyceride lipase deficiency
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
provider_job_id: 86b7ed4c-6f8b-40c8-bdf9-a386870436e8
provider_job_url: https://www.openscientist.io/job/86b7ed4c-6f8b-40c8-bdf9-a386870436e8
run_metadata:
  job_id: 86b7ed4c-6f8b-40c8-bdf9-a386870436e8
citation_count: 27
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 25
  quotes_valid: 23
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:37926600
  - PMID:37270400
  relevance_assessed: 27
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 73
  not_found: 0
  obsolete: 2
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 6
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0013700
    reported_labels:
    - Mondo
    ontology_label: pancreatic triacylglycerol lipase deficiency
  - term_id: HP:0031108
    reported_labels:
    - Decreased fecal elastase
    ontology_label: Triceps weakness
  labels_variant: 3
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  - term_id: NCIT:C29693
    ontology_label: Skin Test Vaccine
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - ORPHA
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 21
artifact_sources:
  openscientist_artifacts_zip: 21
artifacts:
- filename: final_report.html
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Pancreatic Lipase Deficiency
- **MONDO ID:** MONDO:0013700 (if available)
- **Causal gene(s):** PNLIP
- **OMIM:** OMIM:614338
- **Synonyms:** pancreatic triglyceride lipase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Pancreatic Lipase Deficiency** covering all of the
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

# Congenital pancreatic lipase deficiency (MONDO:0013700, PNLIP, OMIM:614338)

## Summary

Congenital pancreatic lipase deficiency is an autosomal recessive, monoenzymatic failure of the exocrine pancreas caused by biallelic variants in **PNLIP** (HGNC:9155, NCBIGene:5406, UniProt P16233, Ensembl ENSG00000175535, chromosome 10q25.3, GRCh38 chr10:116,545,931-116,567,855, 13 exons, RefSeq NM_000936.4), the gene encoding pancreatic triglyceride lipase. Loss of this one enzyme removes the main colipase-dependent triacylglycerol hydrolase from the duodenal lumen. Children pass bulky oily stools and lose fat-soluble vitamins while digesting protein and starch normally, growing normally, and having a structurally normal pancreas. Treatment is pancreatic enzyme replacement with fat-soluble vitamin supplementation, and life expectancy is normal.

Five iterations of database analysis and literature work produced thirteen recorded findings. Three of them change how the disease should be entered in a knowledge base. First, the lesion is at the secretion stage. Mapping all 21 reported PNLIP disease alleles onto PDB 1LPB puts them 2.2 to 46.5 Å from the catalytic triad Ser169/Asp193/His280, and only 3 of 10 missense alleles sit within 5 Å, while p.Trp419Ter retains 90% of the protein and the complete triad yet still abolishes secretion. Second, onset is set by development. PNLIP holds 81.9% of the adult colipase-dependent lipase pool (GTEx v8 median TPM: PNLIP 31,393, PNLIPRP2 4,113, PNLIPRP1 2,825) but its transcription starts only at the suckling-weanling transition, while PLRP2, bile salt-stimulated lipase and gastric lipase carry infancy, so the disease has a built-in grace period and the HP:0003623 neonatal-onset annotation on OMIM:614338 is wrong. Third, the standard pancreatic function test is blind to the disease: the fecal elastase-1 ELISA is specific for CELA3, a gene product PNLIP mutation leaves intact, and has pooled specificity of 0.69 at the 200 µg/g cut-off.

Two quantitative results fill gaps in existing resources. Orphanet lists the prevalence of ORPHA:309031 as unknown; gnomAD v4 gives a carrier frequency of 1 in 2,009 and a predicted random-mating birth prevalence of 6.2e-8 (1 in 16.1 million, 0.0062 per 100,000), so essentially every reported case comes from consanguinity or a founder population. ClinVar holds 278 PNLIP small variants of which 240 (86.3%) are VUS or benign-leaning, all 18 pathogenic/likely pathogenic records are predicted nulls, and exactly one record carries the disease name at 0-star review status, while the functionally proven Amish allele p.Ser290Asn is absent entirely. This report is built from aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, GTEx, Human Protein Atlas, Alliance of Genome Resources, PDB) and from the small number of primary case reports. No individual patient records or EHR data were used. Fewer than 20 patients have been described worldwide since 1975, so several sections rest on single families.

---

## Key findings

### <i class="fa-circle-check"></i> Finding 1. PNLIP is unconstrained for heterozygous loss of function

gnomAD v4 gives 49 observed predicted loss-of-function (pLoF) alleles against 57.1 expected, an observed/expected ratio of 0.86 with a 90% confidence interval of 0.68 to 1.09. LOEUF is 1.09, pLI is 0.000 (an earlier pull returned 7.1e-15), the missense Z score is 1.20 and observed/expected missense is 0.88. A LOEUF above 1.0 places PNLIP in the least constrained decile of human genes. Across 2,819 PNLIP variants in the dataset, 123 distinct pLoF alleles appear and none is homozygous; the expected number of homozygotes under Hardy-Weinberg in roughly 800,000 individuals is 0.07, so the absence of homozygotes carries no information about embryonic lethality.

Heterozygous PNLIP loss carries no measurable fitness cost. That is the population-genetic signature expected of a recessive condition whose carrier state is asymptomatic, and it matches the family data directly. Behar et al. measured serum lipase across an affected pedigree and found that "a clear segregation between the genotype state and the serum PNLIP activity was evident" ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)), with carriers at intermediate activity and no symptoms. Kamal et al. report that in their family "Her parents and two siblings were carriers for the same mutation" and were clinically well ([PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/)). The constraint data argue against haploinsufficiency and against a dominant-negative mechanism for the deficiency phenotype, and they separate the deficiency mechanism from the protease-sensitive missense alleles whose claimed heterozygous pancreatitis risk works through an acquired proteotoxic property rather than through loss of lipase output.

### <i class="fa-circle-check"></i> Finding 2. Predicted birth prevalence is about 1 in 12 to 16 million, with carrier frequency about 1 in 2,000

Orphanet records the prevalence of ORPHA:309031 as unknown, and the primary literature offers only the qualitative statement that the disease affects "a few dozens of individuals world-wide" ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)). Summing the allele frequencies of the 94 PASS high-confidence pLoF variants in gnomAD v4 gives a cumulative pathogenic allele frequency q of 2.49e-4 (allele count 364 out of 1,461,888 alleles). Hardy-Weinberg then gives a carrier frequency of 2q(1-q) = 4.98e-4, or 1 in 2,009, and a predicted birth prevalence of q² = 6.2e-8, which is 1 in 16.1 million, or 0.0062 per 100,000. An earlier calculation that also included three functionally validated missense alleles (p.Thr221Met, p.Arg188Cys, p.Ser290Asn) gave q = 2.87e-4, a carrier frequency of 1 in 1,743 and a birth prevalence of 8.23e-8, or 1 in 12.2 million. The two estimates bracket the random-mating expectation at roughly one affected birth per 12 to 16 million.

Ancestry stratification spans a fourfold range in carrier frequency, from 1 in 1,094 in African and African American samples to 1 in 4,452 in Finnish samples. The gap between a carrier frequency near 1 in 2,000 and a birth prevalence below 1 in 10 million is the operative number for curation: under random mating this disease would essentially never be observed, so every affected child reported in the literature comes from consanguinity or from a genetic isolate. The documented instance is the Old Order Amish, where Curry et al. found that "Six children from four Amish families exhibited CPLD symptoms" carrying "A novel homozygous PNLIP variant, c.869G>A (p.S290N)" ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)). These estimates are floors: they exclude missense secretion-null alleles and they assume random mating, so they understate the true figure in consanguineous populations by an unknown factor.

{{figure:plot_1.png|caption=Ancestry-stratified carrier frequency and predicted birth prevalence of congenital pancreatic lipase deficiency from gnomAD v4 pathogenic allele frequencies under Hardy-Weinberg equilibrium.}}

{{figure:plot_8.png|caption=Recomputed gnomAD v4 PNLIP constraint and ancestry-stratified epidemiology. Carrier frequency is 1 in 2,009 overall and highest in African and African American ancestry at 1 in 1,094, while predicted random-mating birth prevalence stays below 1 in 10 million in every group.}}

### <i class="fa-circle-check"></i> Finding 3. Disease alleles do not cluster at the catalytic site, which places the lesion at folding and secretion

All 21 reported PNLIP disease alleles were verified against UniProt P16233 and the 10 missense alleles were mapped onto PDB 1LPB, the human pancreatic lipase-procolipase complex at 2.46 Å. The catalytic triad was located geometrically rather than by assumed numbering: in chain B the Ser-OG to His-NE2 and His-ND1 to Asp-OD contacts are both under 3.6 Å, which fixes the triad at Ser152/Asp176/His263 in mature numbering and Ser169/Asp193/His280 in the precursor numbering used by UniProt, an offset of 17. Minimum heavy-atom distances from each substitution to the triad span 2.2 to 46.5 Å. Only 3 of 10 missense alleles fall within 5 Å (p.Thr221Met at 2.2 Å, p.Gly233Glu at 3.3 Å, p.Ala174Pro at 4.9 Å). Mean distance to the triad is 8.1 Å for the recessive deficiency alleles and 19.3 Å for the chronic-pancreatitis alleles. Distances to bound colipase range from 3.1 to 32.9 Å. Eight of the 12 verified alleles lie in the N-terminal alpha/beta hydrolase domain and 4 in the C-terminal PLAT domain.

The discriminating case is p.Trp419Ter, which truncates only the last 47 residues, retains 418 of 465 residues (90% of the protein) and leaves the complete catalytic triad intact, yet still abolishes lipase secretion. If the disease arose mainly from damage to the catalytic machinery, pathogenic alleles would concentrate within a few Ångström of the triad. They do not. The in vitro work agrees: Toldi et al. found that p.Arg188Cys and p.Trp419Ter "demonstrated secretion defects, which correlated with their misfolding and accumulation in detergent-insoluble aggregates" ([PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/)), and Szabó et al. found that A174P, G233E, C254R and V454F were undetectable in the medium, formed intracellular aggregates and raised BiP with spliced XBP1 ([PMID: 34373204](https://pubmed.ncbi.nlm.nih.gov/34373204/)). Molecular dynamics gives the atomic cause: "The C254R mutation abolished the native Cys254-Cys278 disulfide bond and instead formed an alternative salt bridge destabilizing the lid region" ([PMID: 42300974](https://pubmed.ncbi.nlm.nih.gov/42300974/)), with all four simulated alleles converging on Glu270.

{{figure:plot_3.png|caption=PNLIP disease alleles mapped onto PDB 1LPB after geometric identification of the catalytic triad. Distances from each substitution to Ser169, Asp193 and His280 span 2.2 to 46.5 Å, and only 3 of 10 missense alleles fall within 5 Å of the triad, which places the lesion at the folding and secretion stage.}}

{{figure:plot_2.png|caption=Structural separation of the two PNLIP allelic series. CPLD alleles average 8.1 Å from the catalytic triad and chronic pancreatitis alleles 19.3 Å, while the alleles closest to bound colipase sit in the C-terminal PLAT domain.}}

### <i class="fa-circle-check"></i> Finding 4. PNLIP expression is confined to the pancreas, which bounds the disease to one cell type

GTEx v8 median expression puts PNLIP at 31,393 TPM in pancreas. The second-ranked tissue is ectocervix at 4.59 TPM, followed by fallopian tube at 4.29, ovary at 3.68, spleen at 3.58 and uterus at 3.37. The pancreas exceeds the next tissue by 6,841-fold, and 28 of 54 tissues sit below 1 TPM. Within the pancreas PNLIP occupies 3.14% of the entire transcriptome, running 212.7-fold above GAPDH, 77.6-fold above ACTB, 13.5-fold above INS and 477-fold above CFTR. The Human Protein Atlas consensus value is 419,356 nTPM in pancreas with an RNA tissue specificity score of 4,835.

There is no plausible extra-pancreatic site of PNLIP action, so a loss-of-function allele can only produce disease through the pancreatic acinar cell (CL:0002064) and the enzyme it secretes into the duodenal lumen. That constrains the phenotype: no neurological, cardiac, renal, haematological or immune involvement is mechanistically available, which matches the clinical picture of a child who is healthy apart from oily stools. The same number explains why a misfolding allele is proteotoxic in the second allelic series. A protein that occupies 3% of a cell's transcriptome cannot misfold quietly in the endoplasmic reticulum; the synthetic load guarantees that a retained mutant accumulates fast.

{{figure:plot_4.png|caption=GTEx v8 tissue distribution of PNLIP and the pancreatic lipase repertoire. PNLIP expression is confined to the pancreas, which fixes the anatomical scope of the disease to the acinar cell and its secreted product in the duodenal lumen.}}

### <i class="fa-circle-check"></i> Finding 5. Developmental lipase substitution sets the age of onset and contradicts the HPO annotation

In the adult pancreas PNLIP holds 81.9% of the colipase-dependent lipase pool: GTEx v8 median TPM of 31,393 for PNLIP against 4,113 for PNLIPRP2 and 2,825 for PNLIPRP1, a 7.6-fold margin over the nearest paralog, which the Human Protein Atlas widens to 51-fold on its consensus scale. In the newborn the ordering reverses. Payne et al. showed in mouse that "Pancreatic lipase-related protein 2 mRNA appears before birth and persists into adulthood, whereas PTL mRNA first appears at the suckling-weanling transition" ([PMID: 11099796](https://pubmed.ncbi.nlm.nih.gov/11099796/)). In the human newborn the substituting enzymes are the same ones: "The dominant lipases aiding fat digestion in the newborn small intestine are therefore pancreatic lipase-related protein 2 and bile salt-stimulated lipase from both the exocrine pancreas and milk" ([PMID: 32987285](https://pubmed.ncbi.nlm.nih.gov/32987285/)), and Lindquist and Hernell add the third: "the PTL-related protein 2 and bile salt-stimulated lipase (BSSL) are the key enzymes secreted from pancreas, which in concerted action with gastric lipase operate to achieve efficient fat absorption during infancy" ([PMID: 20179589](https://pubmed.ncbi.nlm.nih.gov/20179589/)). Hamosh states the consequence plainly: "Newborn infants are, however, able to digest fat efficiently through the activities of gastric lipase and the exogenous digestive lipase of human milk, which compensate for the low activity of pancreatic lipase" ([PMID: 7610016](https://pubmed.ncbi.nlm.nih.gov/7610016/)).

The disease therefore has a developmental grace period built into it. A PNLIP-null infant is covered by PLRP2, bile salt-stimulated lipase and gastric lipase while the diet is milk, and declares only when the handover to PNLIP coincides with a diet of long-chain triglyceride from solid food. The published onsets match. Kamal et al. describe "A 3-year-old girl presented with abundant greasy diarrhea started at the age of 2 years" ([PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/)), and Curry et al. describe the disease as "presenting in late infancy with steatorrhea, fat-soluble vitamin deficiency, and low pancreatic lipase activity" ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)). The HPO annotation of HP:0003623 neonatal onset for OMIM:614338 is inherited from the single 2-patient source report and conflicts with both the developmental argument and the later cases. It should be revised to HP:0011463 childhood onset or HP:0003593 infantile onset.

{{figure:plot_5.png|caption=PNLIP abundance in adult human pancreas and its share of the colipase-dependent lipase pool. PNLIP is 3.14% of the pancreatic transcriptome and 81.9% of the colipase-dependent lipase capacity, 7.6-fold above PNLIPRP2.}}

### <i class="fa-circle-xmark"></i> Finding 6. The Pnlip-null mouse reproduces the cholesterol and growth phenotypes but not the steatorrhoea

Of 6 human disease features, the Pnlip-null mouse reproduces 2, fails to reproduce 1 (the defining one), and adds 3 with no human counterpart. The Alliance of Genome Resources returns 11 MP terms for mouse Pnlip: abnormal intestinal lipid absorption, decreased intestinal cholesterol absorption, increased faeces cholesterol level, decreased circulating cholesterol level, abnormal bile salt homeostasis, decreased percent body fat, increased lean body mass, decreased susceptibility to diet-induced obesity, decreased liver weight, decreased circulating insulin level and insulin resistance. Steatorrhoea and fat malabsorption are not among them. Huggins et al. state the negative result directly: "comparison of fecal fat content revealed similar overall fat absorption efficiency between PTL+/+ and PTL-/- mice", while "The PTL-/- mice grew normally and displayed similar body weight as their PTL+/+ littermates" ([PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/)). The same study found a large cholesterol absorption defect: plasma labelled cholesterol 75% lower at 4 hours (p < 0.0005) and faecal labelled cholesterol 45% higher over 24 hours (p < 0.0004).

The discordance has a stated cause. Xiao et al. found that "mPLRP2 appears capable of compensating for mPTL deficiency" and concluded that "extrapolation of dietary fat digestion in mice to humans should be done with care" ([PMID: 21382969](https://pubmed.ncbi.nlm.nih.gov/21382969/)). D'Agostino et al. showed that "PLRP2 is the major colipase-dependent lipase in the pancreas of newborns" ([PMID: 14704305](https://pubmed.ncbi.nlm.nih.gov/14704305/)). Mouse PLRP2 stays abundant into adulthood, so the Pnlip-null mouse remains permanently inside the developmental grace period that human children grow out of at weaning. This is the same mechanism identified in Finding 5, seen from the other side, and it has a direct experimental consequence: a faithful model of the human disease requires Pnlip and Pnliprp2 to be disrupted together. The mouse cholesterol data are still useful, because they supply the quantitative mechanism for the hypocholesterolemia seen in human patients, where no tracer study has ever been done.

{{figure:plot_6.png|caption=Cross-species phenotype concordance between human congenital pancreatic lipase deficiency and the Pnlip-null mouse. Two of six human features are reproduced, the defining steatorrhoea is not, and three mouse phenotypes have no human counterpart.}}

### <i class="fa-triangle-exclamation"></i> Finding 7. Fecal elastase-1 measures CELA3 and can be normal in this disease

The commercial fecal elastase-1 (FE-1) ELISA is the standard screening test for exocrine pancreatic insufficiency, and it does not test for the enzyme that is missing here. Weiss et al. determined the target of the assay antisera: "Transiently expressed GFP fusion protein of elastase isoform CELA3A (CELA3A-GFP), but not CELA2A (CELA2A-GFP) could be precipitated from HEK-293 cell lysates with the elastase antisera", and the antisera showed no cross-reactivity with porcine pancreatin ([PMID: 27459204](https://pubmed.ncbi.nlm.nih.gov/27459204/)). CELA3A and CELA3B are separate genes on chromosome 1 whose products are unaffected by a PNLIP mutation. A patient with isolated pancreatic lipase deficiency secretes normal CELA3 and can return a normal FE-1 result while passing frankly oily stools.

The assay is also an imperfect rule-out for generalised insufficiency. A 2025 meta-analysis of 13 studies and 888 patients reports that "Fecal elastase-1 at a cut-off of 200 μg/g showed a pooled sensitivity and specificity of 0.94 and 0.69, respectively, with a DOR of 35.27. Lowering the cut-off to 100 μg/g improved specificity to 0.82 but decreased sensitivity to 0.88" ([PMID: 40569793](https://pubmed.ncbi.nlm.nih.gov/40569793/)). At the 200 µg/g cut-off, 31% of people without exocrine insufficiency test positive. That figure settles an apparent anomaly in the Amish series, where 2 of 6 tested children had low fecal elastase despite a pure lipase defect. Under a 31% false-positive rate, the probability of seeing 2 or more low results among 6 tested children is 0.56 by the binomial, so the observation is fully consistent with assay false positives and with dilution of stool by fatty watery output. No additional proteolytic deficiency needs to be invoked. The practical consequence for diagnosis is a single sentence: **a normal fecal elastase does not exclude congenital pancreatic lipase deficiency**, and a child with persistent oily stools, normal sweat chloride and normal fecal elastase should go on to direct measurement of serum or duodenal lipase activity.

### <i class="fa-circle-xmark"></i> Finding 8. ClinVar carries almost no disease-labelled evidence for PNLIP

A full pull of PNLIP[gene] from ClinVar on 2026-11-29 returned 312 records: 278 PNLIP small variants and 34 large chromosome 10q copy-number variants that span the locus and cause distal trisomy 10q or distal 10q deletion syndrome rather than isolated lipase deficiency. Among the 278 small variants, 129 are uncertain significance, 110 likely benign, 14 benign, 3 benign/likely benign and 2 conflicting, giving 240 of 278 (86.3%) in the VUS or benign-leaning categories. Fourteen are pathogenic and 4 likely pathogenic. All 18 pathogenic or likely pathogenic records are predicted nulls: 8 nonsense, 5 frameshift, 4 canonical splice and 1 missense. Exactly one record carries the disease name, NM_000936.4(PNLIP):c.662C>T (p.Thr221Met), classified Pathogenic for "Pancreatic triacylglycerol lipase deficiency" at "no assertion criteria provided", which is 0-star review status. The other 17 are filed under the condition "not provided" with one submitter each, a pattern consistent with bulk application of the null-variant rule rather than with disease ascertainment.

The archive therefore classifies computationally predicted nulls as pathogenic while leaving experimentally proven disease alleles unclassified. The Amish allele p.Ser290Asn is absent from ClinVar entirely, despite complete loss of activity with a secretion defect in transfected cells. p.Ala174Pro, p.Gly233Glu and p.Cys254Arg are absent. p.Val454Phe, p.Phe300Leu and p.Ile265Arg sit at uncertain significance despite published functional data. PNLIP has no ClinGen variant curation expert panel. Because the missense deficiency alleles act by blocking secretion, which is functionally equivalent to a null allele, the published secretion and activity assays supply well-established functional evidence under ACMG criterion PS3, and several of these variants should move to likely pathogenic on existing data alone.

{{figure:plot_7.png|caption=ClinVar coverage of PNLIP. The classification spectrum is dominated by uncertain significance and likely benign calls, the pathogenic and likely pathogenic set consists entirely of predicted-null alleles, and the functionally proven disease alleles from the primary literature are either absent or classified as uncertain significance.}}

### <i class="fa-scale-balanced"></i> Finding 9. PNLIP carries two separable allelic series, and the second one is contested

The recessive deficiency series contains p.Ser290Asn (homozygous in 6 Amish children from 4 families), p.Thr221Met, p.Ala174Pro, p.Gly233Glu, p.Cys254Arg, p.Val454Phe, p.Arg188Cys and p.Trp419Ter, all with demonstrated secretion defects and ER stress markers in transfected cells. The second series is heterozygous and protease-sensitive. Lasher et al. found p.Phe300Leu and p.Ile265Arg in 5 of 373 probands (1.3%) with familial chronic pancreatitis, segregating in 3 families including one with an autosomal dominant pattern, and reported that the variants "showed normal secretion but increased sensitivity to proteolytic degradation" ([PMID: 37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/)). A German case-control comparison gave 8 of 429 cases against 2 of 600 controls, an odds ratio of 5.7 (95% CI 1.1 to 38.9, p = 0.02), with French replication at 5 of 632 against 1 of 957, odds ratio 7.6 (95% CI 0.9 to 172.9, p = 0.04) ([PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/)).

Both confidence intervals are wide and the French interval crosses 1. The association then failed to replicate in the largest cohort tested: in 1,082 Chinese chronic pancreatitis patients against 1,196 controls, "The variant carrier frequency did not differ between the groups" ([PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/)). The mouse evidence for the mechanism is strong where the human genetic evidence is weak. Homozygous and heterozygous Pnlip p.Thr221Met knock-in mice show "the hallmarks of human CP ... including progressive pancreatic atrophy, acinar cell loss, fibrosis, fatty change, immune cell infiltration and reduced exocrine function" ([PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)), and transcriptomic comparison with the Cpa1 N256K misfolding model showed "early activation of both intrinsic and extrinsic apoptosis pathways elicited through multiple mechanisms" ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)). The curation consequence is firm regardless of how the association resolves: the pancreatitis entity is not MONDO:0013700 and must be recorded as a separate disease, or a knowledge base will present recurrent acute pancreatitis as a feature of congenital lipase deficiency, which no patient with the recessive disease has been reported to have.

---

## Mechanistic model

### The ordered causal chain

**Branch A, the recessive deficiency chain (MONDO:0013700).**

1. A biallelic PNLIP variant (nonsense, frameshift, splice or secretion-defective missense) **leads to** either no PNLIP protein or a PNLIP polypeptide that cannot fold correctly in the acinar endoplasmic reticulum.
2. For missense alleles, misfolding **results in** retention in the ER lumen (GO:0005788) and accumulation in the detergent-insoluble fraction instead of entry into the secretory pathway (in vitro evidence: PMID 40840699, 34373204, 37926600).
3. Failure of secretion **leads to** absence of active pancreatic triglyceride lipase from the zymogen granule (GO:0042588) and from the pancreatic juice delivered to the duodenal lumen (UBERON:0001199).
4. Absence of luminal lipase **results in** failure of colipase-anchored, interfacially activated hydrolysis of dietary triacylglycerol (CHEBI:17855) at the sn-1 and sn-3 positions, so 2-monoacylglycerol (CHEBI:17408) and free fatty acid (CHEBI:35366) are not generated (GO:0019433, GO:0004806, GO:0044241).
5. Loss of lipolytic products **leads to** failure of mixed-micelle formation with bile salts (CHEBI:36277), because 2-monoacylglycerol and fatty acid are the amphipathic components that make micelles competent to deliver lipid to the enterocyte brush border.
6. Micellar failure **results in** two parallel effects.
   - 6a. Undigested triacylglycerol passes into the colon, **leading to** steatorrhoea with bulky oily stools (HP:0002570) and loss of caloric fat.
   - 6b. Impaired micellar solubilisation **leads to** reduced uptake of micelle-dependent lipophiles: cholesterol (CHEBI:16113) and vitamins A (CHEBI:17336), D (CHEBI:28940), E (CHEBI:33234) and K (CHEBI:28433). Quantified in mouse: plasma labelled cholesterol 75% lower at 4 h (p < 0.0005), faecal labelled cholesterol 45% higher over 24 h (p < 0.0004) ([PMID: 12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/)).
7. Reduced cholesterol uptake **results in** hypocholesterolemia (HP:0003146), observed in 2 of 2 patients and concordant with the mouse.
8. Reduced vitamin uptake **results in** fat-soluble vitamin deficiency, with reduced bone mineralisation from vitamin D loss, coagulopathy from vitamin K loss and neuro-axonal dysfunction from prolonged vitamin E loss. <i class="fa-circle-question"></i> **Inferred step**: these organ consequences follow general nutritional physiology and are prevented by supplementation; sustained untreated deficiency has not been documented in this disease.
9. **The timing gate.** Steps 3 to 6 are bypassed before weaning, because PLRP2, bile salt-stimulated lipase from pancreas and milk, and gastric lipase hydrolyse dietary triacylglycerol independently of PNLIP (PMID 11099796, 20179589, 32987285, 7610016). The dietary shift to solid long-chain triglyceride **leads to** unmasking of the defect and clinical onset in late infancy to early childhood.
10. **The containment.** PNLIP is 3.14% of the pancreatic transcriptome and is expressed nowhere else (GTEx pancreas 31,393 TPM against 4.59 TPM in the next tissue), so the chain **results in** no effect on proteolysis, amylolysis, ductal bicarbonate secretion or islet function. Growth is preserved because protein and carbohydrate absorption are intact.

**Branch B, the proteotoxic chain, which is a different disease.**

1. A heterozygous misfolding or protease-sensitive PNLIP missense allele **leads to** accumulation of insoluble mutant lipase inside the acinar cell (CL:0002064).
2. Aggregate accumulation **results in** ER stress with dilated ER, raised BiP/HSPA5 and increased XBP1 mRNA splicing (GO:0034976, GO:0030968) ([PMID: 34373204](https://pubmed.ncbi.nlm.nih.gov/34373204/), [PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)).
3. Sustained unfolded protein response **leads to** activation of intrinsic and extrinsic apoptosis (GO:0006915) ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)).
4. Acinar apoptosis **results in** progressive acinar cell loss, inflammation, fibrosis and fatty replacement, which is chronic pancreatitis, demonstrated in homozygous and heterozygous Pnlip p.Thr221Met knock-in mice ([PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)).
5. <i class="fa-circle-question"></i> **Unresolved in humans.** Genetic support is inconsistent: odds ratio 5.7 in a German cohort ([PMID: 30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/)) against no difference in 1,082 Chinese cases and 1,196 controls ([PMID: 38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/)).

The branch point is dose and destination. A misfolded lipase that is retained injures the acinar cell that made it. An absent lipase injures nothing and leaves triacylglycerol undigested. Why patients with recessive missense secretion-null alleles do not uniformly develop pancreatitis is open; the inferred answer is that several deficiency alleles are frank nulls with no protein left to aggregate, and that p.Thr221Met, the one allele proven to do both, sits at the junction of the two series.

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  "Biallelic PNLIP\nvariant" -> "No protein\n(null alleles)";
  "Biallelic PNLIP\nvariant" -> "Misfolded protein\n(missense alleles)";
  "Misfolded protein\n(missense alleles)" -> "ER retention,\ninsoluble aggregate";
  "No protein\n(null alleles)" -> "No luminal\nlipase";
  "ER retention,\ninsoluble aggregate" -> "No luminal\nlipase";
  "No luminal\nlipase" -> "TAG not hydrolysed\nto 2-MAG + FFA";
  "TAG not hydrolysed\nto 2-MAG + FFA" -> "Mixed micelles\nfail to form";
  "Mixed micelles\nfail to form" -> "Steatorrhoea\nHP:0002570";
  "Mixed micelles\nfail to form" -> "Hypocholesterolemia\nHP:0003146";
  "Mixed micelles\nfail to form" -> "Vitamin A D E K\ndeficiency";
  "PLRP2, CEL,\ngastric lipase" -> "No luminal\nlipase" [label="blocks until weaning", style=dashed];
  "ER retention,\ninsoluble aggregate" -> "BiP up,\nXBP1 splicing up";
  "BiP up,\nXBP1 splicing up" -> "Acinar apoptosis";
  "Acinar apoptosis" -> "Chronic pancreatitis\n(branch B, contested)" [style=dashed];
}
```

### The model in layers

| <i class="fa-table"></i> Layer | Statement | Evidence |
|---|---|---|
| Genetic | Biallelic PNLIP loss, carriers healthy, pLI 0.000, LOEUF 1.09 | gnomAD v4; family segregation (PMID 24262094, 35284057) |
| Protein | Misfolding and ER retention, catalytic machinery mostly intact | 1LPB mapping; secretion assays (PMID 37926600, 34373204, 42300974) |
| Cellular | No lipase in the zymogen granule or the duodenal lumen | transfection secretion assays |
| Luminal | Triacylglycerol not hydrolysed, mixed micelles do not form | enzymology; mouse cholesterol tracer (PMID 12915407) |
| Clinical | Steatorrhoea, low cholesterol, vitamin ADEK loss, normal growth | PMID 24262094, 40840699, 35284057 |
| Timing | Silent until weaning because PLRP2, CEL and gastric lipase substitute | PMID 11099796, 20179589, 32987285, 7610016 |
| Diagnostic | Fecal elastase measures CELA3 and can be normal | PMID 27459204, 40569793 |
| Curation | 86.3% of ClinVar PNLIP variants are VUS or benign, 1 disease-labelled record | ClinVar audit, 2026-11-29 |

{{figure:plot_9.png|caption=Four strands of the model in one figure: PNLIP is pancreas restricted, substituting lipases carry infancy so onset follows weaning, ClinVar classifies almost no PNLIP variant against the disease, and the carrier state is common while predicted birth prevalence stays below 1 in 10 million.}}

---

## Disease characteristics template

### Disease information

| <i class="fa-database"></i> Resource | Identifier |
|---|---|
| Mondo | MONDO:0013700 |
| OMIM | 614338 (phenotype); PNLIP gene 246600 |
| Orphanet | ORPHA:309031 |
| Gene | HGNC:9155, NCBIGene:5406, Ensembl ENSG00000175535, UniProt P16233 |
| Reference transcript | NM_000936.4 / NP_000927.2 |
| Structure | PDB 1LPB (human pancreatic lipase with procolipase, 2.46 Å) |
| ICD-10 | K86.8, other specified diseases of pancreas; no dedicated code |
| ICD-11 | DC32.Y, other specified disorders of the exocrine pancreas; no dedicated code |
| MeSH | no dedicated descriptor; indexed under Exocrine Pancreatic Insufficiency (D010188) and Lipase (D008050) |

**Synonyms**: pancreatic triglyceride lipase deficiency; pancreatic triacylglycerol lipase deficiency (the ClinVar condition label); congenital isolated pancreatic lipase deficiency; PNLIP deficiency; CPLD; PTL deficiency. Older literature uses "congenital lipase deficiency" and "isolated pancreatic lipase deficiency". Behar et al. define it as "a rare monoenzymatic form of exocrine pancreatic failure characterized by decreased absorption of dietary fat and greasy voluminous stools, but apparent normal development and an overall good state of health" ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)). Category: Mendelian.

**Information provenance**: aggregated disease-level resources plus primary case reports. No EHR or individual patient-record data were used.

### Etiology

The genotype is the disease. Biallelic PNLIP loss-of-function variants cause it, by absence of protein or by a missense substitution that misfolds in the ER and is never secreted. There is no infectious, toxic or multifactorial contribution. Carrier parents are healthy with roughly half-normal serum lipase. Consanguinity and founder-population membership are the dominant risk factors for being born affected, because the carrier state is about 1 in 2,000 while random-mating birth prevalence is under 1 in 10 million.

<i class="fa-lightbulb"></i> **Modifier genes.** PNLIPRP2 (PLRP2) is the leading candidate, because it encodes the lipase that carries infant fat digestion and because it harbours a common nonsense polymorphism, rs4751995 (p.Trp382Ter), that abolishes the protein in a large fraction of people. A PNLIP-null child who is also PLRP2-null would be predicted to declare earlier and more severely. CEL and LIPF are candidates by the same logic. This prediction has no patient data behind it and is flagged as inferred.

**Protective factors.** Breastfeeding during infancy, because human milk supplies bile salt-stimulated lipase directly ([PMID: 7610016](https://pubmed.ncbi.nlm.nih.gov/7610016/)). Medium-chain triglyceride substitution at any age, because MCT is absorbed without lipase-dependent micellar processing. No protective genetic variant is known.

**Gene-environment interaction.** Genotype by diet by age. A PNLIP-null genotype produces no phenotype while the diet is milk and the substituting lipases are expressed, and produces steatorrhoea once the diet shifts to long-chain triglyceride from solids.

### Phenotypes

The HPO annotation set for OMIM:614338 contains 5 phenotype terms, all sourced to a single 2-patient report ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)), plus HP:0000007 autosomal recessive inheritance and one linked medical action, MAXO:0001135 fat soluble vitamin supplementation.

| Phenotype | HPO term | Type | Onset | Severity | Course | Frequency | Source |
|---|---|---|---|---|---|---|---|
| Steatorrhoea, oily stools | HP:0002570 | symptom | late infancy to early childhood | moderate | chronic, diet-dependent | all reported patients | PMID 24262094, 40840699 |
| Fat malabsorption | HP:0002630 | laboratory | as above | moderate | chronic | 2/2 in HPO | PMID 24262094 |
| Hypocholesterolemia | HP:0003146 | laboratory | childhood | mild | stable | 2/2 | PMID 24262094 |
| Decreased pancreatic lipase activity | no exact term; nearest HP:0003138 | laboratory | from birth | severe | stable | all tested patients | PMID 24262094 |
| Fat-soluble vitamin deficiency | HP:0100502, HP:0100512, HP:0008166 | laboratory | childhood | mild to moderate | correctable | Amish series | PMID 40840699 |
| Decreased fecal elastase | HP:0031108 | laboratory | childhood | mild | variable | 2 of 6 tested, likely assay artefact | PMID 40840699 |
| Chronic greasy diarrhoea | HP:0002028 | symptom | from 2 years in the reported case | moderate | chronic | case-level | PMID 35284057 |
| Normal growth and weight | absence of HP:0001508 | clinical sign | throughout | not applicable | stable | typical | PMID 24262094, 35284057 |
| Elevated sweat chloride | HP:0012236 | laboratory | not applicable | not applicable | not applicable | **0/2, explicit negative** used to exclude cystic fibrosis | PMID 24262094 |

<i class="fa-triangle-exclamation"></i> Two corrections the knowledge base should carry. The onset qualifier HP:0003623 neonatal onset conflicts with every later case and with the developmental argument in Finding 5, and should become HP:0011463 childhood onset or HP:0003593 infantile onset. The annotation set omits reduced serum and duodenal lipase activity, which is the defining laboratory abnormality, and omits fat-soluble vitamin deficiency. Every frequency currently reads "2/2", which carries no useful precision and should be recorded qualitatively until a case series is pooled.

**Quality-of-life impact.** No EQ-5D, SF-36 or PROMIS data exist for this disease. Not available. Reported impact is on daily functioning through stool frequency, urgency, oil leakage, flatulence and dietary restriction, with nutrition, growth, development and life expectancy preserved. The condition is socially burdensome and physiologically mild, which is the opposite balance from most exocrine pancreatic insufficiency.

### Genetic and molecular information

PNLIP has 13 exons and encodes a 465-residue precursor with a 16-residue signal peptide, giving a 449-residue mature enzyme. The N-terminal alpha/beta hydrolase domain (residues 17-354 in precursor numbering) carries the catalytic triad Ser169, Asp193 and His280, equivalent to Ser152, Asp176 and His263 in PDB 1LPB mature numbering. The C-terminal PLAT beta-sandwich domain (355-465) binds colipase. A mobile lid covers the active site and opens on interfacial activation. The Cys254-Cys278 disulfide was verified geometrically in 1LPB.

**Variant classes in disease**: nonsense, frameshift, canonical splice and secretion-defective missense. Of the 12 verified disease alleles, 8 lie in the N-terminal hydrolase domain and 4 in the C-terminal PLAT domain. Origin is germline in all reported cases. There is no somatic mechanism; COSMIC lists PNLIP only as a passenger in pancreatic tumour sequencing. No chromosomal mechanism is specific to this disease: large 10q gains and losses in ClinVar span PNLIP but cause distal trisomy 10q or distal 10q deletion syndrome.

| Allele | Series | ClinVar status | Functional evidence |
|---|---|---|---|
| c.869G>A p.Ser290Asn | recessive CPLD, Amish | **absent** | complete loss of activity, secretion defect, insoluble aggregates, BiP up, Xbp1 splicing up (PMID 40840699) |
| c.662C>T p.Thr221Met | recessive CPLD and misfolding | Pathogenic, 0-star | misfolds with ER stress in vitro; knock-in mouse develops chronic pancreatitis (PMID 25862608, 36631248) |
| p.Ala174Pro | misfolding | absent | undetectable in medium, aggregates, UPR (PMID 34373204) |
| p.Gly233Glu | misfolding | absent | as above |
| p.Cys254Arg | misfolding | absent | as above; abolishes the Cys254-Cys278 disulfide (PMID 42300974) |
| c.1360G>T p.Val454Phe | misfolding | **VUS** | as above; allosteric effect from the PLAT domain (PMID 42300974) |
| c.900C>A p.Phe300Leu | protease-sensitive, pancreatitis | **VUS** | normal secretion, increased proteolytic sensitivity (PMID 37270400) |
| c.794T>G p.Ile265Arg | protease-sensitive, pancreatitis | **VUS** | as above |
| p.Ala433Thr | protease-sensitive, pancreatitis | absent | single relevant variant in the Chinese cohort (PMID 38485544) |
| p.Arg188Cys | recessive CPLD | VUS | secretion defect, misfolding, insoluble aggregates, raised BiP (PMID 37926600) |
| c.1257G>A p.Trp419Ter | recessive CPLD | Pathogenic | as above; retains 90% of the protein and the full triad (PMID 37926600, 35284057) |

**Allele frequencies in gnomAD v4**: p.Thr221Met AC 7 (AF 4.3e-6), p.Trp419Ter AC 2, p.Trp102Ter AC 2, p.Arg188Cys AC 40 (2.5e-5), p.Ser290Asn AC 36 (2.2e-5), p.Ala433Thr AC 1, p.Ile265Arg AC 106 (6.6e-5), p.Phe300Leu absent. No homozygotes for any allele.

**Functional consequence**: loss of function in both deficiency mechanisms, with no haploinsufficiency (carriers have half-normal serum lipase and no symptoms). The protease-sensitive alleles of the second series are not loss of function for lipase output; they act through an acquired proteotoxic property.

**Epigenetics**: no methylation, histone or chromatin mechanism is reported for this disease. Not available. PNLIP sits in an acinar-specific regulatory domain controlled by PTF1A, RBPJL and MIST1 (BHLHA15), and loss of PTF1A complex activity reduces PNLIP transcription during acinar dedifferentiation, which belongs to pancreatitis and cancer biology rather than to the Mendelian disease.

**Chromosomal abnormalities**: none specific. Not applicable.

### Environmental information

Not applicable as a cause. Environmental factors modulate expression only: dietary long-chain triacylglycerol sets the magnitude of steatorrhoea; breast milk supplies bile salt-stimulated lipase and reduces symptoms in infancy ([PMID: 7610016](https://pubmed.ncbi.nlm.nih.gov/7610016/)); medium-chain triglyceride bypasses the defect; gastric acid inactivates orally administered lipase, so acid suppression modifies treatment response ([PMID: 16288483](https://pubmed.ncbi.nlm.nih.gov/16288483/)). No toxin, radiation, occupational exposure or infectious agent is implicated. Not applicable: infectious agents, zoonotic transmission, vector exposure.

### Mechanism and pathophysiology

The ordered causal chain and the branch structure are given in the **Mechanistic model** section above. Supporting detail follows.

**Molecular pathways**: Reactome R-HSA-8963678 intestinal lipid absorption and R-HSA-192456 digestion of dietary lipid; KEGG hsa00561 glycerolipid metabolism, hsa04975 fat digestion and absorption, hsa04972 pancreatic secretion. Branch B adds Reactome R-HSA-381119 unfolded protein response and R-HSA-381070 IRE1alpha activates chaperones.

**Cellular processes**: regulated exocytosis (GO:0045055), protein secretion (GO:0009306) and zymogen granule packaging in branch A; ER stress, unfolded protein response, apoptosis, acinar-to-ductal metaplasia and stellate cell activation in branch B.

**Protein dysfunction**: A174P disrupts helix-stabilising hydrogen bonds, G233E introduces local hydrogen bonds and distortion, C254R abolishes the Cys254-Cys278 disulfide and destabilises the lid, and V454F in the C-terminal PLAT domain acts allosterically on the N-terminal domain, with all four converging on Glu270 ([PMID: 42300974](https://pubmed.ncbi.nlm.nih.gov/42300974/)). Ser290 is highly conserved across species and the Ser290Asn substitution causes steric hindrance ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)).

**Metabolic changes**: reduced luminal 2-monoacylglycerol and free fatty acid, reduced chylomicron assembly, low serum cholesterol, low fat-soluble vitamins, elevated faecal fat. Increased colonic delivery of triacylglycerol produces the oily stool and contributes to flatulence through bacterial fermentation.

**Immune involvement**: none in branch A. The disease is not inflammatory, not autoimmune and not an immunodeficiency. Branch B involves immune cell infiltration of the pancreas ([PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)).

**Tissue damage**: none in branch A. The pancreas is structurally normal on imaging in reported patients, with no fibrosis, necrosis or atrophy, which separates this disease from every other cause of exocrine pancreatic insufficiency.

**Biochemical abnormality**: a single enzyme deficiency, EC 3.1.1.3 colipase-dependent triacylglycerol lipase, absent from the duodenal lumen. Proteases, amylase, phospholipase A2 and bicarbonate output are intact.

**Molecular profiling**: GTEx v8 and the Human Protein Atlas establish acinar restriction and abundance. RNA-seq of the Pnlip T221M mouse shows early apoptosis pathway activation converging with the Cpa1 N256K model by 3 months ([PMID: 40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/)). No human patient transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial or CRISPR-screen data exist. Not available.

**Ontology suggestions.** Biological process: GO:0019433 triglyceride catabolic process, GO:0044241 lipid digestion, GO:0006629 lipid metabolic process, GO:0009306 protein secretion, GO:0030299 intestinal cholesterol absorption, GO:0034976 response to endoplasmic reticulum stress, GO:0030968 IRE1-mediated unfolded protein response, GO:0006915 apoptotic process. Molecular function: GO:0004806 triglyceride lipase activity, GO:0004620 phospholipase activity, GO:0008047 enzyme activator binding. Cell type: CL:0002064 pancreatic acinar cell, CL:0000584 enterocyte.

### Anatomical structures affected

**Organ**: pancreas (UBERON:0001264), specifically the exocrine pancreas (UBERON:0000017). Secondary by functional consequence rather than by pathology: duodenum (UBERON:0002114), small intestine (UBERON:0002108) and colon (UBERON:0001155). Body system: digestive system (UBERON:0001007). Skeletal and haematological systems are affected only through untreated vitamin D and vitamin K deficiency.

**Not affected**: islets of Langerhans (UBERON:0000006) and endocrine function, confirmed by normal glucose handling in reported patients; pancreatic ducts, which separates the disease from cystic fibrosis; bone marrow, which separates it from Shwachman-Diamond and Pearson syndromes.

**Tissue and cell**: pancreatic acinus (UBERON:0001263), glandular epithelium, and the single expressing cell type, the pancreatic acinar cell (CL:0002064). The downstream cell that fails to receive substrate is the enterocyte (CL:0000584) of the duodenal and jejunal villus. Expression figures are given in Finding 4.

**Subcellular**: rough endoplasmic reticulum and ER lumen (GO:0005788) as the site of retention; ER-to-Golgi transport vesicle (GO:0030134); zymogen granule (GO:0042588) and zymogen granule membrane (GO:0042589) as the normal destination; extracellular space (GO:0005615) and extracellular region (GO:0005576) as the site of normal function. In disease the protein is diverted from the last of these to the first.

**Lateralization**: the pancreas is a single midline organ and the disease is diffuse within it. Not applicable.

### Temporal development

Onset is late infantile to early childhood and insidious, for the developmental reason set out in Finding 5. Progression is absent: the enzyme deficit is fixed from birth and does not worsen, so the course is stable with diet-dependent fluctuation. No staging system exists or is needed. Not applicable: disease stages, progression rate as a prognostic variable. Duration is chronic and lifelong with no spontaneous remission; symptom control is treatment-induced and reverses on stopping enzyme replacement. <i class="fa-clock"></i> Weaning is the window of vulnerability, because it is when symptoms appear and when diagnosis becomes possible. Childhood and adolescence are the window of opportunity, because fat-soluble vitamin replacement during growth prevents the only complications the disease can cause.

### Inheritance and population

Autosomal recessive (HP:0000007). Penetrance appears complete for the biallelic genotype, with the qualification that onset is age-dependent and no biallelic individual has been reported to remain asymptomatic on a normal adult diet. Expressivity varies in degree of steatorrhoea, largely driven by dietary fat. No anticipation, since this is not a repeat expansion disorder. Not applicable: anticipation, germline mosaicism (none reported).

| Ancestry | Carrier frequency | Predicted birth prevalence per 100,000 |
|---|---|---|
| African / African American | 1 in 1,094 | 0.0209 |
| South Asian | 1 in 1,876 | 0.0071 |
| Non-Finnish European | 1 in 1,931 | 0.0067 |
| Admixed American | 1 in 2,796 | 0.0032 |
| Middle Eastern | 1 in 2,885 | 0.0030 |
| East Asian | 1 in 3,309 | 0.0023 |
| Ashkenazi Jewish | 1 in 4,357 | 0.0013 |
| Finnish | 1 in 4,452 | 0.0013 |

**Founder effects and consanguinity**: the Old Order Amish p.Ser290Asn allele in 6 children from 4 families ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)); an Arab family with p.Thr221Met ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/)); a Saudi family with p.Trp419Ter ([PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/)).

**Demographics**: no sex bias expected or reported, since the gene is autosomal and the mechanism is not sex-dependent; expect 1:1. Diagnosed in childhood and lifelong thereafter. Geographic distribution follows founder and consanguinity structure. The highest carrier frequency is in African and African American samples, where no case has been reported, which points to ascertainment bias.

### Diagnostics

<i class="fa-magnifying-glass"></i> **The central trap is fecal elastase-1**, for the reasons given in Finding 7. A normal fecal elastase does not exclude this disease.

**Laboratory tests that do work.** Serum pancreatic lipase activity (LOINC 3040-3), markedly reduced in patients with gene-dosage reduction in carriers. Duodenal aspirate lipase activity after secretin or CCK stimulation, showing absent lipase with normal trypsin, chymotrypsin, amylase and bicarbonate, which is the definitive demonstration of a monoenzymatic defect. 72-hour quantitative faecal fat and coefficient of fat absorption (LOINC 2273-1) on a measured fat intake, the reference standard for steatorrhoea. Serum cholesterol (low), vitamins A, D and E, and prothrombin time or INR for vitamin K status. Sweat chloride (LOINC 2075-0), normal, to exclude cystic fibrosis. Full blood count with absolute neutrophil count, normal, to exclude Shwachman-Diamond and Pearson.

**Biomarkers**: no FDA-qualified biomarker exists. The disease-defining biomarker is lipase activity in serum or duodenal fluid. Not available: circulating protein, metabolite or liquid-biopsy biomarkers.

**Imaging**: pancreatic ultrasound, CT and MRI/MRCP are normal, and their purpose is to exclude chronic pancreatitis, pancreatic hypoplasia or agenesis and ductal obstruction. Normal imaging in a child with steatorrhoea supports an enzymatic diagnosis. RadLex: pancreas RID170.

**Biopsy**: pancreatic biopsy is not indicated and is not performed; acinar architecture is normal where tissue has been examined. Duodenal biopsy is normal and serves to exclude coeliac disease. Not applicable as a positive test.

**Functional and electrophysiological tests**: not applicable, since there is no pulmonary, cardiac or neurophysiological involvement. The carbon-13 mixed triglyceride breath test is abnormal by construction but does not localise the defect to PNLIP.

<i class="fa-dna"></i> **Genetic testing.** Single-gene PNLIP sequencing of all 13 exons and flanking intronic sequence when the phenotype is a pure lipase defect with normal sweat chloride and normal neutrophils, or when a family or founder allele is known; targeted c.869G>A testing suffices in the Amish. An exocrine pancreatic insufficiency and hereditary pancreatitis panel including PNLIP, CFTR, SBDS, EFL1, DNAJC21, SRP54, UBR1, CELA3B, CPA1, CTRC, PRSS1 and SPINK1 plus the mitochondrial deletion assay is the usual first-line test, because the differential is broad at presentation. Whole exome sequencing works well, since PNLIP is well covered, and is how most recent cases were solved. Whole genome sequencing adds little unless a deep intronic or structural allele is suspected. Chromosomal microarray, karyotype and FISH are not indicated, and are relevant only with dysmorphism or developmental delay suggesting a 10q contiguous-gene syndrome. Mitochondrial DNA testing is used only to exclude Pearson syndrome. Repeat expansion testing: not applicable. Interpretation caveat from Finding 8: most PNLIP missense findings return as VUS, so a functional secretion and activity assay in transfected cells, together with segregation and the biochemical demonstration of low lipase with normal proteases, carries the diagnosis.

**Omics-based diagnostics**: not established. RNA sequencing from blood cannot demonstrate a splice consequence, because PNLIP is not expressed in blood, so functional confirmation requires a transfection model. Proteomics, metabolomics, epigenomics and liquid biopsy: not applicable.

**Clinical criteria**: no society criteria exist. A practical definition: chronic fat malabsorption with steatorrhoea; absent or markedly reduced pancreatic lipase activity in serum or duodenal fluid; normal pancreatic proteases, amylase and bicarbonate; normal sweat chloride and normal neutrophil count; normal pancreatic imaging; biallelic PNLIP variants.

| <i class="fa-scale-balanced"></i> Differential diagnosis | Gene | Distinguishing feature |
|---|---|---|
| Cystic fibrosis | CFTR | elevated sweat chloride, lung disease, generalised enzyme loss, low fecal elastase |
| Shwachman-Diamond syndrome | SBDS, EFL1, DNAJC21, SRP54 | neutropenia, metaphyseal dysplasia, pancreatic lipomatosis |
| Johanson-Blizzard syndrome | UBR1 | aplasia of the alae nasi, scalp defects, deafness, dental anomalies |
| Pearson marrow-pancreas syndrome | mtDNA deletion | sideroblastic anaemia, lactic acidosis, multisystem disease |
| Congenital enterokinase deficiency | TMPRSS15 | protein malabsorption with hypoproteinaemia and oedema |
| Isolated colipase deficiency | CLPS | biochemically near-identical, separable only by gene testing |
| Combined lipase-colipase deficiency | historical reports | both activities absent |
| Abetalipoproteinaemia, chylomicron retention disease | MTTP, SAR1B | acanthocytosis, very low LDL and apoB, lipid-laden enterocytes |
| Coeliac disease, giardiasis, bile acid deficiency | not applicable | abnormal duodenal biopsy, serology or biliary findings |

**Screening**: no newborn screening programme includes this disease and none is warranted, because immunoreactive trypsinogen is normal here and the disease is neither lethal nor time-critical. Carrier screening is not on general expanded panels. Cascade testing of siblings after a proband is identified is the effective measure, and is the main practical use of genetic testing in founder communities.

### Outcome and prognosis

Life expectancy is normal and no disease-specific mortality is reported. Not applicable: 5-year and 10-year survival. Morbidity is low and dominated by stool symptoms with social and dietary restriction, while growth and development are normal ([PMID: 24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/), [PMID: 35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/)). Untreated fat-soluble vitamin deficiency is the only route to organ-level morbidity, through rickets and reduced bone mineral density, coagulopathy, and ataxia with peripheral neuropathy from prolonged vitamin E deficiency; these are preventable and no case series documents them as established outcomes. Quality of life: not available. Fibrosing colonopathy is a complication of high-dose enzyme therapy rather than of the disease ([PMID: 10937471](https://pubmed.ncbi.nlm.nih.gov/10937471/)). Full symptomatic correction with enzyme replacement is expected by analogy with exocrine insufficiency of other causes, where "Appropriate pancreatic enzyme replacement therapy will achieve normal or near-normal absorption in most people with cystic fibrosis" ([PMID: 16288483](https://pubmed.ncbi.nlm.nih.gov/16288483/)). No recovery of endogenous lipase is possible. Prognostic factors are adherence, dietary fat load and vitamin status; genotype class is a candidate prognostic factor for the pancreatitis question, since a frank null has nothing to aggregate while a retained misfolding allele is proteotoxic in cells and mice. No prognostic biomarker is validated.

### Treatment

<i class="fa-pills"></i> **Pancreatic enzyme replacement therapy** is the mainstay: enteric-coated, pH-sensitive porcine pancrelipase microspheres with every fat-containing meal and snack (Creon, Zenpep, Pancreaze, Pertzye, Viokace, Ultresa). NCIT:C29693 pancrelipase, NCIT:C1131 enzyme replacement therapy, NCIT:C98283 pancreatic enzyme; MAXO:0000376; ATC A09AA02. Dosing is extrapolated from cystic fibrosis guidance because no disease-specific trial exists: 500 to 1,000 lipase units/kg/meal in children, or 2,000 to 4,000 units per gram of dietary fat, with a ceiling of 10,000 lipase units/kg/day ([PMID: 16288483](https://pubmed.ncbi.nlm.nih.gov/16288483/), [PMID: 10937471](https://pubmed.ncbi.nlm.nih.gov/10937471/), [PMID: 10365346](https://pubmed.ncbi.nlm.nih.gov/10365346/)). Infant dosing rests on thin evidence: "The current recommendations for dosing of pancreatic enzyme replacement therapy (PERT) in infants with cystic fibrosis (CF) were made using a limited evidence base" ([PMID: 23809508](https://pubmed.ncbi.nlm.nih.gov/23809508/)). Adverse events are abdominal pain, nausea, constipation, perianal irritation and hyperuricosuria, with fibrosing colonopathy the serious one, associated with very high doses and the Eudragit L30 D55 copolymer coating ([PMID: 10937471](https://pubmed.ncbi.nlm.nih.gov/10937471/)).

**Adjunctive acid suppression** (NCIT:C1898 proton pump inhibitor, or an H2 blocker) raises duodenal pH when response is incomplete: "For patients not responding to 10,000 IU lipase/kg/day, review of adherence to treatment, change of enzyme preparation, variation of the time of administration and reduction in gastric acid may improve absorption" ([PMID: 10937471](https://pubmed.ncbi.nlm.nih.gov/10937471/)).

**Fat-soluble vitamin supplementation** with vitamins A (CHEBI:17336), D (CHEBI:28940), E (CHEBI:33234) and K (CHEBI:28433) in water-miscible formulations with periodic serum monitoring. NCIT:C1505 vitamin supplement, NCIT:C944, NCIT:C2295, NCIT:C2096, NCIT:C940; MAXO:0001135.

**Dietary management**: partial substitution of long-chain triglyceride with medium-chain triglyceride, and dietitian-led fat counting to match enzyme dose to meal fat content. NCIT:C15311 dietary intervention, NCIT:C15700 nutritional support.

**Pharmacogenomics**: none established. No CPIC guideline, no PharmGKB annotation, no FDA pharmacogenomic biomarker for pancrelipase. Not applicable.

**Advanced therapeutics**: none exist for this disease. Gene therapy has no programme and no trial; the acinar cell is a plausible AAV target and the 1.4 kb coding sequence is small, but the disease is mild and well managed, so the risk-benefit case is weak. Not applicable: RNA therapies, cell therapy, targeted therapy, immunotherapy. <i class="fa-lightbulb"></i> A mechanistically relevant alternative not yet applied to this disease: in an exocrine-insufficient piglet model fed infant formula, bacterial or fungal lipase supplementation produced "a 30% increase in the coefficient of fat absorption" ([PMID: 25348808](https://pubmed.ncbi.nlm.nih.gov/25348808/)). Microbial lipases are acid-stable and colipase independent, which fits a disease in which only the colipase-dependent enzyme is missing. Chemical and pharmacological chaperones to rescue secretion of misfolded PNLIP follow from the ER-retention mechanism and have not been tested.

**Surgical, interventional and rehabilitative treatment**: not applicable. **Experimental treatments**: no registered trial is specific to this disease and no NCT identifier applies.

**Treatment algorithm**: confirm the diagnosis biochemically and genetically; start enzyme replacement with every fat-containing meal, titrating to stool character, symptoms and growth; add fat-soluble vitamins with annual monitoring of A, D, E and INR; if response is incomplete, review adherence and timing before raising the dose, then add acid suppression, then consider MCT substitution; keep total lipase below 10,000 units/kg/day.

### Prevention

Primary prevention is not possible in an affected individual. At family and community level the measures are genetic counselling and reproductive options: carrier testing of partners in founder communities and consanguineous families, prenatal diagnosis by chorionic villus sampling or amniocentesis, and preimplantation genetic testing for monogenic disease once the familial variants are known. Recurrence risk is 25% per pregnancy for a couple who have had an affected child, and carrier risk for an unaffected sibling is 2 in 3. Secondary prevention rests on cascade testing of siblings rather than on any screening programme, since immunoreactive trypsinogen is normal here; in the Amish setting targeted testing for c.869G>A identifies affected children before nutritional consequences develop. Tertiary prevention is adherence to enzyme replacement, vitamin supplementation with serum monitoring, bone density awareness where vitamin D has been low, INR monitoring, and keeping the lipase dose below 10,000 units/kg/day. Immunization: not applicable. Counselling should state the general-population carrier frequency of about 1 in 2,000 for truncating alleles, so the risk to the offspring of an affected individual mating outside a founder community is about 1 in 4,000, and should compute the risk from community-specific allele frequencies in consanguineous unions and in the Amish.

### Other species and natural disease

| Species | NCBI Taxon | Gene | Database ID |
|---|---|---|---|
| Mus musculus | NCBITaxon:10090 | Pnlip | MGI:97722, NCBIGene:69060 |
| Rattus norvegicus | NCBITaxon:10116 | Pnlip | RGD:3360, NCBIGene:24903 |
| Xenopus tropicalis | NCBITaxon:8364 | pnlip | Xenbase:XB-GENE-6054594 |
| Drosophila melanogaster | NCBITaxon:7227 | CG5966 | FB:FBgn0029831 |

Species with well-characterised pancreatic lipase include Sus scrofa (NCBITaxon:9823), Canis lupus familiaris (NCBITaxon:9615), Bos taurus (NCBITaxon:9913) and Equus caballus (NCBITaxon:9796). Porcine pancreatic lipase is the enzyme in pancrelipase preparations, so the pig ortholog is the therapeutic agent for the human disease. The lipase gene family (PNLIP, PNLIPRP1, PNLIPRP2, PNLIPRP3) arose by tandem duplication, so orthology is many-to-many in amphibians and insects. The catalytic triad and the colipase-binding PLAT domain are conserved across vertebrates, and Ser290 is highly conserved across species ([PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/)), which is the conservation argument behind the Amish allele.

**Natural disease in other species**: OMIA records no naturally occurring PNLIP-deficiency phenotype in any domestic animal. Not available. The veterinary counterpart of exocrine pancreatic insufficiency has a different mechanism: pancreatic acinar atrophy in the German Shepherd Dog and the Rough Collie (VBO breed terms apply), an immune-mediated destruction of acinar tissue causing loss of all enzymes, treated with the same porcine pancrelipase used in humans. Feline exocrine pancreatic insufficiency follows chronic pancreatitis. No breed-specific PNLIP variant is recorded. Transmission: not applicable, since the disease is not communicable and has no zoonotic dimension.

### Model organisms

The Pnlip-null mouse (MGI:97722) and its partial phenotype recapitulation are covered in Finding 6, with the double-mutant recommendation that follows from it.

| <i class="fa-microscope"></i> Human feature | Mouse Pnlip-/- | Verdict |
|---|---|---|
| Steatorrhoea, triglyceride malabsorption | absent; faecal fat and overall fat absorption efficiency unchanged | <i class="fa-circle-xmark"></i> discordant |
| Low circulating cholesterol (HP:0003146) | present | <i class="fa-circle-check"></i> concordant |
| Normal growth and body weight | present; grew normally with similar body weight to littermates | <i class="fa-circle-check"></i> concordant |
| Cholesterol malabsorption | plasma label 75% lower at 4 h (p < 0.0005), faecal label 45% higher at 24 h (p < 0.0004) | mouse-only; explains the human hypocholesterolemia |
| Bile salt homeostasis | abnormal | mouse-only |
| Body composition and insulin | reduced fat, increased lean mass, insulin resistance | mouse-only |

The **Pnlip p.Thr221Met knock-in mouse** models the proteotoxic branch rather than the deficiency, reproducing progressive pancreatic atrophy, acinar cell loss, fibrosis, fatty change, immune cell infiltration and reduced exocrine function in homozygotes, with slower progression in heterozygotes ([PMID: 36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/)). Use it for chronic pancreatitis mechanism, not for lipase deficiency. Other models: Pnliprp2-null and Clps-null mice bear on compensation and colipase dependence ([PMID: 14704305](https://pubmed.ncbi.nlm.nih.gov/14704305/)); Cel-null mice constrain the micellar model, since "cholesterol esterase is responsible for mediating intestinal absorption of cholesteryl esters but does not play a primary role in free cholesterol absorption" ([PMID: 8636157](https://pubmed.ncbi.nlm.nih.gov/8636157/)); the surgically induced exocrine-insufficient piglet is the best available model of lipase-deficient fat digestion in a milk-fed newborn ([PMID: 25348808](https://pubmed.ncbi.nlm.nih.gov/25348808/)).

<i class="fa-vial"></i> **In vitro models carry most of the human-allele evidence**: HEK-293 and other mammalian cell lines transfected with wild-type and mutant PNLIP, assayed for secretion into conditioned medium, lipase activity, partition into the detergent-insoluble fraction, BiP protein and XBP1 mRNA splicing ([PMID: 34373204](https://pubmed.ncbi.nlm.nih.gov/34373204/), [PMID: 40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/), [PMID: 37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/), [PMID: 25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/)). This is the assay that should supply PS3 evidence for ACMG reclassification. **Computational models**: molecular dynamics of A174P, G233E, C254R and V454F ([PMID: 42300974](https://pubmed.ncbi.nlm.nih.gov/42300974/)), with PDB 1LPB as the structural reference. No zebrafish, Drosophila, C. elegans, yeast, organoid or iPSC model of this disease exists. Not available. **Resources**: MGI (MGI:97722), IMPC/KOMP, IMSR, MMRRC, EMMA, RGD (RGD:3360), Alliance of Genome Resources, Cellosaurus.

---

## Evidence base

| PMID | Contribution | Evidence type | Relation to findings |
|---|---|---|---|
| [24262094](https://pubmed.ncbi.nlm.nih.gov/24262094/) | p.Thr221Met in two brothers; gene-dosage segregation of serum lipase; "a few dozens of individuals world-wide" | human clinical | sole source of all current HPO annotations; supports Findings 1, 2 and 5 |
| [40840699](https://pubmed.ncbi.nlm.nih.gov/40840699/) | Amish p.Ser290Asn, 6 children from 4 families; complete loss of activity with secretion defect and insoluble aggregates | human clinical and in vitro | supports Findings 2, 3 and 9; documents the ClinVar gap in Finding 8 |
| [35284057](https://pubmed.ncbi.nlm.nih.gov/35284057/) | p.Trp419Ter family; onset at age 2; unaffected heterozygous carriers | human clinical | supports Finding 1 and the onset correction in Finding 5 |
| [37926600](https://pubmed.ncbi.nlm.nih.gov/37926600/) | p.Arg188Cys and p.Trp419Ter misfold, accumulate as detergent-insoluble aggregates and raise BiP | in vitro | the discriminating evidence for Finding 3 |
| [25862608](https://pubmed.ncbi.nlm.nih.gov/25862608/) | p.Thr221Met misfolds and aggregates; loss of secretion explains the clinical phenotype | in vitro | supports Finding 3 |
| [34373204](https://pubmed.ncbi.nlm.nih.gov/34373204/) | A174P, G233E, C254R, V454F undetectable in medium, intracellular aggregates, spliced XBP1 and raised BiP | in vitro | supports Findings 3 and 9 |
| [42300974](https://pubmed.ncbi.nlm.nih.gov/42300974/) | Molecular dynamics; C254R abolishes the Cys254-Cys278 disulfide and destabilises the lid | computational | atomic cause for Finding 3 |
| [37270400](https://pubmed.ncbi.nlm.nih.gov/37270400/) | Protease-sensitive p.Phe300Leu and p.Ile265Arg in 5 of 373 familial pancreatitis probands, segregating in 3 families | human genetic | defines the second series in Finding 9 |
| [30789418](https://pubmed.ncbi.nlm.nih.gov/30789418/) | German cohort 8 of 429 against 2 of 600, OR 5.7 (95% CI 1.1-38.9, p = 0.02) | human genetic | effect size for the second series |
| [38485544](https://pubmed.ncbi.nlm.nih.gov/38485544/) | 1,082 Chinese chronic pancreatitis cases against 1,196 controls, carrier frequency did not differ | human genetic, negative | <i class="fa-scale-balanced"></i> challenges the second-series claim |
| [36631248](https://pubmed.ncbi.nlm.nih.gov/36631248/) | Pnlip T221M knock-in mice develop atrophy, acinar loss, fibrosis, fatty change and immune infiltration | model organism | branch B of the mechanism |
| [40992738](https://pubmed.ncbi.nlm.nih.gov/40992738/) | Cpa1 N256K and Pnlip T221M converge on intrinsic and extrinsic apoptosis | model organism | branch B step 3 |
| [12915407](https://pubmed.ncbi.nlm.nih.gov/12915407/) | PTL-/- mice grow normally with unchanged faecal fat; cholesterol absorption 75% lower at 4 h | model organism | Finding 6; explains the human hypocholesterolemia |
| [21382969](https://pubmed.ncbi.nlm.nih.gov/21382969/) | mPLRP2 compensates for mPTL deficiency; extrapolation to humans needs care | model organism | explains the Finding 6 discordance |
| [14704305](https://pubmed.ncbi.nlm.nih.gov/14704305/) | PLRP2 is the major colipase-dependent lipase in newborn mouse pancreas | model organism | supports Finding 5 |
| [11099796](https://pubmed.ncbi.nlm.nih.gov/11099796/) | PLRP2 mRNA appears before birth, PTL mRNA at the suckling-weanling transition | model organism | the timing gate in Finding 5 |
| [20179589](https://pubmed.ncbi.nlm.nih.gov/20179589/) | PLRP2, BSSL and gastric lipase achieve efficient fat absorption in infancy | review, human | Finding 5 |
| [32987285](https://pubmed.ncbi.nlm.nih.gov/32987285/) | PLRP2 and BSSL dominate newborn small-intestinal fat digestion | human clinical | Finding 5 |
| [7610016](https://pubmed.ncbi.nlm.nih.gov/7610016/) | Newborns digest fat efficiently despite low pancreatic lipase | review, human | Finding 5 and the protective effect of breastfeeding |
| [27459204](https://pubmed.ncbi.nlm.nih.gov/27459204/) | Fecal elastase antisera precipitate CELA3A but not CELA2A, with no pancreatin cross-reactivity | in vitro | Finding 7 |
| [40569793](https://pubmed.ncbi.nlm.nih.gov/40569793/) | Fecal elastase pooled sensitivity 0.94 and specificity 0.69 at 200 µg/g | meta-analysis, human | Finding 7 |
| [16288483](https://pubmed.ncbi.nlm.nih.gov/16288483/) | Enzyme replacement achieves normal or near-normal absorption in most cystic fibrosis patients | clinical guideline | treatment and prognosis |
| [10937471](https://pubmed.ncbi.nlm.nih.gov/10937471/) | 10,000 IU lipase/kg/day ceiling; Eudragit L30 D55 and fibrosing colonopathy | clinical guideline | treatment safety |
| [10365346](https://pubmed.ncbi.nlm.nih.gov/10365346/) | Australian dosing guidance per gram of dietary fat | clinical guideline | dosing |
| [23809508](https://pubmed.ncbi.nlm.nih.gov/23809508/) | Infant enzyme dosing rests on a limited evidence base | commentary | dosing caveat |
| [25348808](https://pubmed.ncbi.nlm.nih.gov/25348808/) | Bacterial or fungal lipase raised the coefficient of fat absorption by 30% in exocrine-insufficient piglets | model organism | alternative therapy |
| [8636157](https://pubmed.ncbi.nlm.nih.gov/8636157/) | Cel-null mice absorb free cholesterol normally but not cholesteryl esters | model organism | constrains step 6b of the chain |

Evidence by type across the 13 recorded findings: human clinical (case reports and series) supports onset, phenotype and carrier status; human genetic (cohort association) supports the second allelic series and is where the contradiction sits; in vitro transfection supports the secretion-defect mechanism and supplies PS3 evidence; model organism supports the cholesterol mechanism and the compensation explanation; computational supports the structural cause of misfolding; database analysis of gnomAD, GTEx, ClinVar and HPA supplies the epidemiology, tissue restriction and curation audit.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> The clinical evidence base is fewer than 20 patients across five decades, and the entire HPO annotation set for OMIM:614338 rests on one 2-patient report. Frequencies recorded as "2/2" carry no useful precision, and any frequency statement in this report should be read as qualitative.

No quality-of-life, prognosis or treatment-response data specific to this disease exist. The treatment section borrows dosing evidence from cystic fibrosis, where the enzyme defect is generalised, so the expected response to enzyme replacement in congenital pancreatic lipase deficiency is an inference rather than a measurement.

The epidemiological estimate counts only predicted-null alleles, excludes missense secretion-null alleles such as p.Ser290Asn and p.Thr221Met, and assumes random mating. It is a floor, and it understates prevalence in consanguineous and founder populations by an unknown factor. Ascertainment is uneven: carrier frequency is highest in African and African American samples, where no case has been reported.

<i class="fa-circle-question"></i> The proposed PNLIPRP2 modifier effect is a prediction with no patient data behind it. Whether patients with the recessive disease who carry retained misfolding alleles develop chronic pancreatitis is unresolved: the mouse and in vitro evidence says yes for p.Thr221Met, while the human genetic association was weak in the French cohort and absent in the Chinese cohort.

No mouse model reproduces human steatorrhoea, so the defining symptom of this disease has never been studied in an animal. Step 8 of the causal chain, the organ consequences of untreated vitamin deficiency, is inferred from general nutritional physiology rather than documented in this disease. No human patient omics data of any kind exist: no transcriptomics, proteomics, metabolomics, lipidomics, single-cell or spatial data.

---

## Proposed follow-up experiments and actions

<i class="fa-flask"></i> **Generate a Pnlip/Pnliprp2 double-mutant mouse.** This is the single most useful experiment the analysis points to. It tests the compensation hypothesis directly and should be the first model to show human-type steatorrhoea. Predicted outcome: faecal fat elevated in the double mutant on a long-chain triglyceride diet and unchanged in either single mutant, with the effect emerging at weaning.

<i class="fa-dna"></i> **Deposit the published functional alleles in ClinVar and apply PS3.** p.Ser290Asn, p.Ala174Pro, p.Gly233Glu and p.Cys254Arg are absent from the archive; p.Val454Phe is an uncertain-significance record. The secretion and activity assays in PMID 40840699, 34373204 and 37926600 supply well-established functional evidence, which would move several of these alleles to likely pathogenic on existing data. Establishing a ClinGen variant curation expert panel for PNLIP would set the framework and would also separate the two allelic series at the point of classification.

<i class="fa-arrow-right"></i> **Revise the HPO annotation for OMIM:614338.** Change the onset qualifier from HP:0003623 neonatal onset to HP:0011463 childhood onset or HP:0003593 infantile onset. Add terms for reduced serum and duodenal pancreatic lipase activity, HP:0100502 vitamin deficiency, HP:0031108 decreased fecal elastase and HP:0002028 chronic diarrhoea. Record the "2/2" frequencies qualitatively until a case series is pooled.

<i class="fa-vial"></i> **Genotype PNLIPRP2 rs4751995 in the existing patient cohorts.** The six Amish children share one PNLIP genotype and a largely shared diet and environment, which makes them a natural test of whether PLRP2 status predicts age at onset and severity.

<i class="fa-clock"></i> **Follow the Amish cohort longitudinally for pancreatitis.** p.Ser290Asn is both a deficiency allele and a proven inducer of ER stress, so this cohort decides the open question of whether retained misfolding alleles carry long-term acinar injury risk in people.

<i class="fa-heart-pulse"></i> **Measure the response to enzyme replacement with a coefficient of fat absorption before and on treatment.** This disease has never had a documented treatment-response measurement. A lipase-only defect should correct more completely than generalised insufficiency, and the measurement would convert the current inference into evidence.

<i class="fa-pills"></i> **Test acid-stable microbial lipase in a lipase-only defect.** The piglet result of a 30% increase in the coefficient of fat absorption suggests that a colipase-independent, acid-stable enzyme fits this disease better than porcine pancrelipase, which also supplies proteases and amylase the patient does not need.


## Artifacts

- [OpenScientist final report](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Congenital_Pancreatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 23 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 27 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37926600`: "demonstrated secretion defects, which correlated with their misfolding and accumulation in detergent-insoluble aggregates"
  - closest text in source: "Notably, the p.R188C and p.W419∗ variants induced misfolding of PNLIP and accumulated as detergent-insoluble aggregates resulting in elevated BiP at both protein and mRNA levels indicating increased ER stress"
- `PMID:37270400` *(abstract only)*: "showed normal secretion but increased sensitivity to proteolytic degradation"
  - Text part not found as substring: 'showed normal secretion but increased sensitivity to proteolytic degradation' (note: only abstract available for PMID:37270400, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 73 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 8 |
| Terms whose name was checked | 11 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013700` (4 mentions) - the report calls it "Mondo"; MONDO calls it **pancreatic triacylglycerol lipase deficiency**
- `HP:0031108` (2 mentions) - the report calls it "Decreased fecal elastase"; HP calls it **Triceps weakness**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`
- `NCIT:C29693` (Skin Test Vaccine) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002570` (2 mentions) - the report calls it "Steatorrhoea, oily stools"; HP calls it **Steatorrhea**
- `HP:0003146` (3 mentions) - the report calls it "Reduced cholesterol uptake **results in** hypocholesterolemia", "Hypocholesterolemia", "Low circulating cholesterol"; HP calls it **Hypocholesterolemia**
- `HP:0002028` (2 mentions) - the report calls it "Chronic greasy diarrhoea"; HP calls it **Chronic diarrhea**, and lists "Chronic diarrhoea" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0003146` - called "Reduced cholesterol uptake **results in** hypocholesterolemia", "Hypocholesterolemia", "Low circulating cholesterol"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `ORPHA`, `MGI`, `RGD`.