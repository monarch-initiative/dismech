---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T19:51:23.935486'
end_time: '2026-12-05T20:43:12.932006'
duration_seconds: 3109.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: GCM2-Related Familial Isolated Hyperparathyroidism
  mondo_id: MONDO:0024570
  category: Mendelian
  causal_genes: GCM2
  omim_id: OMIM:617343
  synonyms: hyperparathyroidism type 4; GCM2 familial isolated hyperparathyroidism;
    familial isolated hyperparathyroidism caused by mutation in GCM2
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
provider_job_id: 9c447f68-95b0-4f3e-af37-eaed6c2902c4
provider_job_url: https://www.openscientist.io/job/9c447f68-95b0-4f3e-af37-eaed6c2902c4
run_metadata:
  job_id: 9c447f68-95b0-4f3e-af37-eaed6c2902c4
citation_count: 57
reference_validation:
  total_references: 58
  verified: 58
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 52
  quotes_valid: 49
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:15657585
  - PMID:25249461
  relevance_assessed: 58
  on_topic: 34
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 29
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0024570
    reported_labels:
    - MONDO
    ontology_label: hyperparathyroidism 4
  - term_id: MEDGEN:1386327
    reported_labels:
    - MedGen
    ontology_label: Acute abdomen
  - term_id: NCIT:C94830
    reported_labels:
    - NCIT
    ontology_label: Hereditary Isolated Hyperparathyroidism
  - term_id: HP:0008205
    reported_labels:
    - Parathyroid hyperplasia (multigland disease)
    ontology_label: Insulin-dependent but ketosis-resistant diabetes
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - NCBIGene
  - MGI
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 18
artifact_sources:
  openscientist_artifacts_zip: 18
artifacts:
- filename: final_report.html
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_gcm2_clinvar.csv
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_clinvar.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gcm2 clinvar
- filename: provenance_gcm2_gnomad_v4.csv
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_gnomad_v4.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gcm2 gnomad v4
- filename: provenance_gcm2_pop_af.csv
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_pop_af.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist gcm2 pop af
- filename: provenance_plot_1.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GCM2-Related Familial Isolated Hyperparathyroidism
- **MONDO ID:** MONDO:0024570 (if available)
- **Causal gene(s):** GCM2
- **OMIM:** OMIM:617343
- **Synonyms:** hyperparathyroidism type 4; GCM2 familial isolated hyperparathyroidism; familial isolated hyperparathyroidism caused by mutation in GCM2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GCM2-Related Familial Isolated Hyperparathyroidism** covering all of the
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

# GCM2-related familial isolated hyperparathyroidism (hyperparathyroidism 4)

**MONDO:0024570 | OMIM:617343 | Causal gene: GCM2 (HGNC:4198, NCBI Gene 9247, 6p24.2)**

---

## Summary

GCM2-related familial isolated hyperparathyroidism, also called hyperparathyroidism 4 (HPT4), is an autosomal dominant endocrine disorder caused by germline gain-of-function missense variants in **GCM2**, the gene encoding the parathyroid-specific transcription factor GCM2 (glial cells missing homolog 2, also called GCMB) at chromosome 6p24.2. The disease accounts for 17 to 20 percent of familial isolated hyperparathyroidism kindreds that lack mutations in MEN1, CASR and CDC73 ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/), [PMID: 30848815](https://pubmed.ncbi.nlm.nih.gov/30848815/), [PMID: 29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/)). Carriers develop primary hyperparathyroidism with hypercalcaemia, raised parathyroid hormone, kidney stones and reduced bone mineral density, and the disease is separated from sporadic primary hyperparathyroidism by its involvement of all four glands.

The disease alleles concentrate in a single short regulatory motif. The C-terminal conserved inhibitory domain (CCID) spans residues 379 to 395, 17 of the 506 residues of the protein, which is 3.4 percent of the sequence. Four of the six reported hyperparathyroidism-associated missense variants (p.Val382Met, p.Ile383Thr, p.Lys388Glu, p.Tyr394Ser) fall inside it, a 19.8-fold enrichment with one-sided exact binomial p = 1.81e-5. Losing the CCID brake raises GCM2 transactivation in luciferase reporter assays ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)). Because GCM2 is expressed in human tissue essentially only in parathyroid lineage cells ([PMID: 14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/)), a germline activating allele present in every cell of the body produces disease only in the parathyroid chief cell (CL:0000446). That is the mechanistic reason the phenotype is four-gland and bilateral instead of a single clonal adenoma, and the reason a scan-directed focused parathyroidectomy fails more often here than in sporadic disease.

Three results from this investigation cut against the standard high-penetrance Mendelian framing. The alleles are common and weakly penetrant: p.Tyr394Ser reaches gnomAD v4.1 allele frequency 1.267 percent in Ashkenazi Jews (about 1 heterozygote in 39) against 0.0227 percent in non-Finnish Europeans, a 55.8-fold founder enrichment, yet its measured penetrance is 1.33 percent for sporadic multigland disease and 1.04 percent for familial primary hyperparathyroidism ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)). ClinVar therefore classifies none of the activating alleles as Pathogenic. The CRISPR knock-in mouse carrying the orthologous activating substitution (Gcm2+/Y392S) has normal serum calcium, normal PTH, normal gland histology, normal proliferation and normal gland size ([PMID: 37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/)), so no animal currently models the gain-of-function arm of GCM2 biology. The one well-characterised natural hereditary isolated hyperparathyroidism in animals, autosomal dominant disease in Keeshond dogs, maps to SIRT6 p.Arg65Gly and not to GCM2 ([PMID: 41134522](https://pubmed.ncbi.nlm.nih.gov/41134522/)). The phenotype converges through a different node.

The clinical consequence of a GCM2 genotype is prognostic and surgical. In the NIH cohort of 18 germline GCM2 carriers against 457 sporadic primary hyperparathyroidism patients, multigland disease occurred in 78 percent against 14.3 percent (P < .001), intact PTH was 239 ± 394 against 136 ± 113 pg/mL (P = .005), parathyroid carcinoma in 5 percent against 0 percent (P = .04), and biochemical cure fell to 86 percent against 99 percent (P < .001) ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). A carrier identified before surgery should go to bilateral neck exploration with subtotal (3.5 gland) or total parathyroidectomy plus autotransplantation, with intraoperative PTH monitoring. No drug targets GCM2, and no interventional trial has enrolled GCM2 carriers.

---

## 1. Disease information

### Overview

Hyperparathyroidism 4 is one of six recognised familial hyperparathyroid syndromes ([PMID: 29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/)). It belongs to the familial isolated hyperparathyroidism (FIHP) group, meaning parathyroid overactivity occurs without the extra-parathyroid tumours of multiple endocrine neoplasia type 1, type 2A, type 4 or the jaw tumours of hyperparathyroidism-jaw tumour syndrome. The MONDO definition names the gene: "Any familial isolated hyperparathyroidism in which the cause of the disease is a mutation in the GCM2 gene."

Within the family of parathyroid syndromes, the distinction that matters is tissue growth versus secretion set-point. Marx and Lourenço state it directly: "Five of the PHPT syndromes reflect overgrowth of parathyroid tissue; in contrast, familial hypocalciuric hypercalcemia reflects dysregulation of PTH secretion with little or no parathyroid overgrowth" ([PMID: 29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/)). GCM2 disease sits in the overgrowth group, and the overgrowth affects all four glands.

### Identifiers

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0024570 | hyperparathyroidism 4 |
| OMIM (disease) | 617343 | HYPERPARATHYROIDISM 4; HRPT4 |
| OMIM (gene) | 603716 | GCM2 |
| Orphanet | ORPHA:99879 (ORDO:99879) | Familial isolated hyperparathyroidism |
| MedGen | MEDGEN:1386327 | Hyperparathyroidism 4 |
| UMLS | C4479229 | Hyperparathyroidism 4 |
| GARD | GARD:0018256 | Hyperparathyroidism 4 |
| NCIT | NCIT:C94830 | Hereditary Isolated Hyperparathyroidism |
| NCIT (gene allele) | NCIT:C217307 | GCM2 wt Allele |
| ICD-10 | E21.0 | Primary hyperparathyroidism (no GCM2-specific code) |
| ICD-11 | 5A51.0 | Primary hyperparathyroidism (no GCM2-specific code) |
| MeSH | D049950 | Hyperparathyroidism, Primary (no GCM2-specific descriptor) |
| HGNC | HGNC:4198 | GCM2 |
| NCBI Gene | 9247 | GCM2 |
| Ensembl | ENSG00000124827 | GCM2 |
| UniProt | O75603 | GCMB_HUMAN |

MONDO asserted parents retrieved from EBI OLS4: MONDO:0015027 familial isolated hyperparathyroidism, MONDO:0019060 bone neoplasm, MONDO:0023603 hereditary disorder of connective tissue, MONDO:0800096 abnormal mineralization disorder. The bone-neoplasm and connective-tissue parents come from automated classification over the parathyroid carcinoma and osteopenia annotations and do not reflect the disease biology.

### Synonyms

Hyperparathyroidism type 4; HRPT4; FIH2; GCM2 familial isolated hyperparathyroidism; familial isolated hyperparathyroidism caused by mutation in GCM2; GCMB-related familial isolated hyperparathyroidism.

### Source of information

<i class="fa-solid fa-database"></i> All content in this report comes from aggregated disease-level resources (OMIM, MONDO, HPO, ClinVar, gnomAD v4.1, NCBI Datasets, IMPC, Alliance of Genome Resources, EBI OLS4) and from published cohort studies. No electronic health record or individual-patient dataset was available to this investigation. The largest clinical series available are retrospective surgical cohorts of 18 carriers ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)) and 205 patients with a family history of primary hyperparathyroidism ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)).

---

## 2. Etiology

### Causal factors

The disease is Mendelian and monogenic. The cause is a heterozygous germline missense substitution in GCM2 that increases, rather than reduces, the transcriptional output of the protein. Guan and colleagues performed exome sequencing on 8 FIHP index cases and screened 32 further kindreds, 40 in total, and found three rare GCM2 missense variants: "Two of the three rare variants were recurrent, located in the GCM2 CCID, and found in seven of the 40 (18%) kindreds with FIHP. These two rare variants acted as gain-of-function mutations that increased the transcriptional activity of GCM2, suggesting that GCM2 is a parathyroid proto-oncogene" ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)).

The same proportion appears independently: "Newest concepts of FIHP focus on kindreds without mutation of the MEN1, CASR, or CDC73 genes; 17% have germline activating mutation of the gene for the GCM2 transcription factor" ([PMID: 30848815](https://pubmed.ncbi.nlm.nih.gov/30848815/)). A third source puts the figure at 20 percent ([PMID: 29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/)).

No infectious, toxic or metabolic cause is known or implicated.

### Genetic risk factors

The activating alleles are themselves the risk factors, and they behave as low-penetrance susceptibility alleles. Vincze and colleagues measured this directly: "Compared with the general population, Y282D was enriched 5.9-fold in multigland disease, but its penetrance was very low (0.02%). Y394S was enriched 79-fold in sporadic multigland disease and 93-fold in familial PHPT, but its penetrance was low (1.33% and 1.04%, respectively)" ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)).

The same alleles are enriched in apparently sporadic solitary adenomas: "Activating GCM2 CCID variants (p.V382M and p.Y394S) were identified in six of 396 adenomas (1.52%), and a hyperparathyroidism-associated GCM2 non-CCID activating variant (p.Y282D) was found in 20 adenomas (5.05%)" ([PMID: 30624640](https://pubmed.ncbi.nlm.nih.gov/30624640/)).

Ashkenazi Jewish ancestry is a population-level risk factor for carrying p.Tyr394Ser, with a heterozygote frequency near 1 in 39.

<i class="fa-solid fa-circle-question"></i> No modifier gene has been identified. No GWAS locus has been reported as a modifier of GCM2 disease severity. Given a penetrance near 1 percent, modifiers almost certainly exist, but none has been mapped.

### Environmental risk factors

<i class="fa-solid fa-triangle-exclamation"></i> No environmental risk factor specific to GCM2 disease has been identified. For primary hyperparathyroidism generally, age and female sex are the dominant demographic risk factors, with 88.9 percent female predominance in a Russian regional registry of parathyroid disease at a prevalence of 73.4 per 100,000 ([PMID: 42545318](https://pubmed.ncbi.nlm.nih.gov/42545318/)). The GCM2 cohort does not show this: age at diagnosis, sex distribution, race and ethnicity, and preoperative serum calcium did not differ between the 18 GCM2 carriers and the 457 sporadic cases ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). A family history of primary hyperparathyroidism is the strongest clinical risk factor for carrying any germline mutation: among 205 patients with such a family history, 123 (60 percent) had a germline mutation, of which 18 were GCM2 ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)).

### Protective factors

<i class="fa-solid fa-circle-question"></i> No genetic protective variant or protective modifier allele has been reported for this disease. No dietary or lifestyle factor has been shown to reduce penetrance in carriers. The low measured penetrance (about 1.33 percent) implies that most carriers are protected by something, whether a genetic modifier, a stochastic second-hit requirement or an unmeasured environmental factor, and the protective factor has not been identified.

### Gene-environment interactions

<i class="fa-solid fa-circle-question"></i> None documented. The Comparative Toxicogenomics Database holds no GCM2 gene-environment interaction relevant to hyperparathyroidism. Calcium and vitamin D intake modulate PTH secretion through the calcium-sensing receptor and vitamin D receptor, and GCMB expression itself responds to extracellular calcium in primary parathyroid culture, where "the level of GCMB mRNA expression was down-regulated with lower extracellular CaCl2 concentration (P < .005)" ([PMID: 15657585](https://pubmed.ncbi.nlm.nih.gov/15657585/)). Whether dietary calcium modifies penetrance in carriers has not been tested.

---

## 3. Phenotypes

### Official HPO annotation set

The HPO/JAX annotation set for OMIM:617343 contains exactly 7 terms, all without frequency or onset metadata, and the medicalActions field is empty.

| HPO term | Label | Category | Frequency in HPO |
|---|---|---|---|
| HP:0008200 | Primary hyperparathyroidism | Endocrine | not recorded |
| HP:0003072 | Hypercalcemia | Metabolism / laboratory | not recorded |
| HP:0000787 | Nephrolithiasis | Genitourinary | not recorded |
| HP:0000938 | Osteopenia | Skeletal | not recorded |
| HP:0006780 | Parathyroid carcinoma | Neoplasm | not recorded |
| HP:0003581 | Adult onset | Clinical course | not recorded |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | not applicable |

The linked gene field returns a single entry, NCBIGene:9247 GCM2.

### Literature-supported phenotypes absent from HPO

Twelve further terms are supported by the primary GCM2 and primary hyperparathyroidism literature yet absent from the OMIM:617343 annotation set, giving an annotation coverage of 7 of 19, which is 37 percent.

| HPO term | Label | Evidence | Frequency |
|---|---|---|---|
| HP:0008205 | Parathyroid hyperplasia (multigland disease) | [PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/) | 78% of 18 carriers vs 14.3% of 457 sporadic, P < .001 |
| HP:0003165 | Elevated circulating parathyroid hormone | [PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/) | iPTH 239 ± 394 vs 136 ± 113 pg/mL, P = .005 |
| HP:0002897 | Parathyroid adenoma | [PMID: 30624640](https://pubmed.ncbi.nlm.nih.gov/30624640/) | CCID variants in 1.52% of 396 adenomas |
| HP:0000121 | Nephrocalcinosis | PHPT general | not quantified in GCM2 carriers |
| HP:0000939 | Osteoporosis | [PMID: 42816221](https://pubmed.ncbi.nlm.nih.gov/42816221/) | 34% of 245 PHPT surgical patients |
| HP:0002653 | Bone pain | [PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/) | 44% primary presenting symptom in elderly PHPT |
| HP:0012622 | Chronic kidney disease | [PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/) | part of the 51.3% end-organ damage at diagnosis |
| HP:0002150 | Hypercalciuria | PHPT general | common |
| HP:0012378 | Fatigue | [PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/) | 12% primary presenting symptom |
| HP:0002019 | Constipation | PHPT general | common |
| HP:0100543 | Cognitive impairment | [PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/) | confusion 6% in octogenarian series |
| HP:0001733 | Pancreatitis | PHPT general | uncommon |

{{figure:plot_4.png|caption=HPO annotation coverage for OMIM:617343. The official set holds 7 terms against 12 further terms supported by the primary literature, giving 37 percent coverage. The largest omission is HP:0008205 parathyroid hyperplasia, the feature that most separates GCM2 carriers from sporadic primary hyperparathyroidism.}}

### Phenotype characteristics

**Type.** The phenotype mixes laboratory abnormalities (hypercalcaemia HP:0003072, raised intact PTH HP:0003165, hypercalciuria HP:0002150), clinical signs from end-organ damage (nephrolithiasis HP:0000787, osteopenia HP:0000938, osteoporosis HP:0000939) and symptoms (fatigue, bone pain, constipation, cognitive dulling). There is no behavioural phenotype in the DSM or RDoC sense. Neuropsychiatric symptoms in primary hyperparathyroidism are secondary to hypercalcaemia.

**Age of onset.** Adult onset (HP:0003581) is the official annotation. Hereditary hyperparathyroidism in general "typically presents at an earlier age than the sporadic variants" ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)), and age 45 years or younger independently predicted a positive germline test in a cohort of 205 patients with a family history ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)). In the NIH surgical cohort, age at diagnosis did not differ between GCM2 carriers and sporadic cases ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)), so earlier onset is a feature of the hereditary class rather than a demonstrated feature of GCM2 specifically. No congenital, neonatal or paediatric presentation has been reported.

**Severity.** Variable, running from biochemically detected asymptomatic hypercalcaemia to parathyroid carcinoma. Biochemical severity is greater than in sporadic disease at the level of PTH (239 vs 136 pg/mL) and not at the level of serum calcium, which did not differ.

**Progression.** Chronic and slowly progressive once established, with episodic recurrence after incomplete surgery. The European Society of Endocrine Surgeons describes the pattern: "Parathyroid multiple gland involvement is common, but in some variants, it may occur metachronously often with long disease-free intervals, simulating a single-gland involvement" ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)). That metachronous pattern is why apparent cure can be followed by recurrence years later.

**Frequency among affected individuals.** Multigland disease 78 percent, parathyroid carcinoma 5 percent, raised PTH essentially universal by definition, failure of biochemical cure 14 percent ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)).

### Quality of life

<i class="fa-solid fa-triangle-exclamation"></i> No quality-of-life instrument has been applied to a GCM2 carrier cohort. The nearest data come from primary hyperparathyroidism generally. In 50 patients aged 80 or older undergoing parathyroidectomy and assessed with the SF-36, "greater than 60% reported improved physical functioning, social functioning, and/or mental health, and reduction of bodily pain" ([PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/)). Because GCM2 carriers have a lower cure rate, the expected quality-of-life gain from surgery is correspondingly smaller, and this has not been measured. Suitable instruments for future use are SF-36, EQ-5D and PROMIS physical function.

---

## 4. Genetic and molecular information

### Causal gene

| Attribute | Value |
|---|---|
| Symbol | GCM2 (aliases GCMB, hGCMb, FIH2, HRPT4) |
| HGNC | HGNC:4198 |
| NCBI Gene | 9247 |
| Ensembl | ENSG00000124827 |
| UniProt | O75603 |
| OMIM (gene) | 603716 |
| Locus | 6p24.2 |
| GRCh38 coordinates | chr6:10,873,223-10,882,041, minus strand |
| Canonical transcript | ENST00000379491 / RefSeq NM_004752.4 |
| Protein length | 506 amino acids |
| DNA-binding domain | residues 19-174, Pfam PF03615, InterPro IPR003902 / IPR036115 / IPR039791 / IPR043020 / IPR043021 |
| C-terminal conserved inhibitory domain (CCID) | residues 379-395 |
| Structure | no experimental PDB entry; AlphaFoldDB O75603 is the only model |

### Pathogenic variants and the domain partition

The two GCM2 diseases separate cleanly in protein space. Hyperparathyroidism-associated variants sit in the CCID; hypoparathyroidism-associated variants sit in the DNA-binding domain.

| Variant | cDNA | dbSNP | Domain | Direction | gnomAD v4.1 global AF | ClinVar germline |
|---|---|---|---|---|---|---|
| p.Val382Met | c.1144G>A | rs371918069 | CCID | gain of function | 1.00e-4 | Uncertain significance |
| p.Ile383Thr | c.1148T>C | not assigned | CCID | gain of function | not observed | Likely pathogenic (single submitter) |
| p.Lys388Glu | c.1162A>G | rs759712994 | CCID | gain of function | 8.7e-6 (highest East Asian 0.027%) | Uncertain significance |
| p.Tyr394Ser | c.1181A>C | rs142287570 | CCID | gain of function | 4.35e-4 (AJ 1.267%) | Conflicting classifications |
| p.Tyr282Asp | c.844T>G | rs61734277 | outside CCID | weak gain of function | 1.04e-2 | Benign / Likely benign |
| p.Tyr416Cys | c.1247A>G | rs771107707 | outside CCID | uncertain | 3.1e-5 | Uncertain significance |
| p.Arg39Ter | c.115C>T | - | DNA-binding | loss of function | rare | Pathogenic |
| p.Arg47Leu | c.140G>T | - | DNA-binding | loss of function | rare | Pathogenic |
| p.Arg110Trp | c.328C>T | - | DNA-binding | loss of function | rare | Pathogenic |

The enrichment statistic: the CCID is 17 of 506 residues (3.4 percent of the protein), and 4 of the 6 hyperparathyroidism-associated missense variants fall inside it. A one-sided exact binomial test gives p = 1.81e-5 with a 19.8-fold enrichment over the expectation from protein length alone.

{{figure:plot_3.png|caption=GCM2 domain map with the two opposing variant classes. Hyperparathyroidism variants concentrate in the 17-residue C-terminal conserved inhibitory domain (residues 379-395), while familial isolated hypoparathyroidism variants hit the GCM DNA-binding domain (residues 19-174). One-sided exact binomial p = 1.81e-5, 19.8-fold enrichment.}}

The loss-of-function side was characterised functionally: "the R39X mutant failed to localize to the nucleus; the R47L and R110W mutants both lost DNA-binding ability; and the I298fsX307 mutant had reduced transactivational ability" ([PMID: 20190276](https://pubmed.ncbi.nlm.nih.gov/20190276/)). Homozygous loss causes a different disease entirely: "homozygous loss of function of the GCMB gene impairs normal parathyroid gland embryology and is responsible for isolated hypoparathyroidism in a subset of patients with this disease" ([PMID: 11602629](https://pubmed.ncbi.nlm.nih.gov/11602629/)).

### Variant class

All reported hyperparathyroidism-associated GCM2 variants are missense. No frameshift, nonsense, splice-site or structural variant has been associated with hyperparathyroidism 4. The truncating and splice alleles in GCM2 (p.Glu8Ter, p.Arg39Ter, p.Tyr136Ter, p.Gln350Ter, p.Cys366Ter, p.Arg406Ter, p.Ile298fs, p.His465fs, p.Pro467fs, c.90+2T>G) and the whole-gene deletions are all loss-of-function alleles annotated to hypoparathyroidism.

### Allele frequency and the ClinVar classification gap

A direct query of the gnomAD v4.1 GraphQL API (GRCh38, exomes plus genomes, 3.24 million alleles) gives the ancestry breakdown for p.Tyr394Ser: global AC 1408 / AN 3,238,328, AF 4.35e-4; Ashkenazi Jewish 375/29,606 = 1.267 percent; non-Finnish European 268/1,180,022 = 0.0227 percent, a ratio of 55.8; zero alleles observed in East Asian, South Asian, Finnish and Middle Eastern populations. p.Tyr282Asp is a common polymorphism at global AF 1.04 percent (33,674/3,241,604), Ashkenazi Jewish 1.77 percent, non-Finnish European 1.19 percent, East Asian 0.0089 percent, giving an Ashkenazi to non-Finnish European ratio of only 1.49.

{{figure:plot_1.png|caption=Ancestry-stratified gnomAD v4.1 allele frequencies for the GCM2 hyperparathyroidism variants. p.Tyr394Ser reaches 1.267 percent in Ashkenazi Jews against 0.0227 percent in non-Finnish Europeans and is absent from East Asian, South Asian, Finnish and Middle Eastern populations, the signature of a founder haplotype.}}

{{figure:plot_2.png|caption=Ashkenazi to non-Finnish European enrichment ratio by variant. p.Tyr394Ser shows 55.8-fold founder enrichment while p.Tyr282Asp shows 1.49-fold, consistent with p.Tyr282Asp being a common polymorphism rather than a founder disease allele.}}

A full ClinVar retrieval via NCBI E-utilities returned 353 GCM2 records. The germline classification distribution is: Uncertain significance 189, Likely benign 55, Pathogenic 38, Benign 28, Likely pathogenic 16, Conflicting 13, Benign/Likely benign 13. Trait annotation: 85 records tagged Hyperparathyroidism 4, 93 tagged Hypoparathyroidism familial isolated 2, 55 Familial hypoparathyroidism, 20 GCM2-related disorder. Of the 83 records annotated to Hyperparathyroidism 4, only 1 is Pathogenic and 6 Likely pathogenic, against 63 Uncertain significance. Among the Pathogenic and Likely pathogenic small variants the consequence classes are nonsense 7, missense 7, frameshift 5, splice 2, plus 28 large 6p copy-number events.

<i class="fa-solid fa-triangle-exclamation"></i> **Two practical consequences.** No published activating GCM2 variant reaches Pathogenic in ClinVar, because ACMG/AMP frequency criteria (BA1 and BS1) and segregation criteria exclude alleles this common with penetrance near 1 percent. The problem is stated plainly in the source literature: "as these previously reported GCM2 variants occur at relatively high frequencies in the population, understanding their potential clinical utility will require both additional penetrance data and functional evidence relevant to tumorigenicity" ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)). ClinVar also propagates both trait labels onto truncating alleles, so a record tagged "Hyperparathyroidism 4" with a Likely pathogenic classification is often a nonsense variant whose real disease association is hypoparathyroidism. A knowledge base built from ClinVar trait tags alone will mis-assign the HPT4 variant set. Direction of effect, inferred from domain position, has to be the discriminator.

### Somatic versus germline

The disease alleles are germline. Somatic GCM2 mutation is not a common driver of sporadic parathyroid adenoma: sequencing all coding exons and exon-intron borders of GCMB in 30 sporadic parathyroid adenomas found one novel heterozygous c.1144G>A (V382M), and functional work on that allele was negative, with the authors concluding "mutations in the transcription factor GCMB do not seem to play a major role in the pathogenesis of PHPT" ([PMID: 21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/)). A parathyroid carcinoma in a MEN1 patient was screened for somatic change in CDC73, GCM2, TP53, RB1, AKT1, MTOR, PIK3CA and CCND1 and none was found ([PMID: 37410092](https://pubmed.ncbi.nlm.nih.gov/37410092/)).

### Functional consequence

Gain of function through loss of autoinhibition. Guan and colleagues defined the mechanism: "Functional characterization of the GCM2 variants and deletion analyses revealed a small C-terminal conserved inhibitory domain (CCID) in GCM2" ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)). Substitutions in the CCID raise transactivation in luciferase reporter assays while leaving DNA binding intact. The opposite direction, loss of DNA binding or loss of nuclear localisation, gives hypoparathyroidism.

The Drosophila ortholog gives a precedent for how substitutions outside the DNA-binding domain change GCM protein output: the hypoparathyroidism-associated R59L substitution "alters Drosophila Gcm (Gcm) protein stability, rendering it unstable, and hyperubiquitinated via the ubiquitin-proteasome system (UPS)" ([PMID: 28051179](https://pubmed.ncbi.nlm.nih.gov/28051179/)). Whether the human CCID variants act partly through altered protein turnover has not been tested.

### Modifier genes

<i class="fa-solid fa-circle-question"></i> None identified. Candidates on biological grounds are CASR, VDR, KLOTHO and CCND1, all of which modulate parathyroid set-point and growth, and no modifier analysis has been performed in a GCM2 cohort.

### Epigenetic information

<i class="fa-solid fa-circle-question"></i> No DNA methylation, histone modification or chromatin accessibility data exist for GCM2-related hyperparathyroidism. ENCODE and Roadmap Epigenomics have no parathyroid gland sample, which is the direct reason this gap exists: the parathyroid is small, rarely sampled and absent from the reference epigenome panels. The relevant GO cellular component terms for GCM2 are GO:0005634 nucleus and GO:0000785 chromatin.

### Chromosomal abnormalities

ClinVar holds 28 large copy-number events at 6p that include GCM2. These are contiguous-gene deletions associated with loss of function and hypoparathyroidism, not with hyperparathyroidism 4. <i class="fa-solid fa-circle-xmark"></i> No aneuploidy, translocation or inversion causes hyperparathyroidism 4, and chromosomal microarray has no diagnostic role in this disease.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable as a disease cause.** Hyperparathyroidism 4 is a germline Mendelian disorder with no documented environmental contribution to its occurrence.

For completeness on the three sub-topics requested:

**Environmental factors.** Therapeutic neck irradiation is a recognised risk factor for sporadic parathyroid adenoma and for primary hyperparathyroidism in general. No study has examined whether irradiation interacts with GCM2 genotype. Lithium therapy raises the PTH set-point and can unmask primary hyperparathyroidism, again with no GCM2-specific data.

**Lifestyle factors.** Dietary calcium and vitamin D status affect PTH secretion, and GCMB mRNA expression itself is calcium-responsive in primary parathyroid culture ([PMID: 15657585](https://pubmed.ncbi.nlm.nih.gov/15657585/)). Smoking, alcohol and exercise have no established relationship to this disease.

**Infectious agents.** <i class="fa-solid fa-circle-xmark"></i> None. No bacterium, virus, fungus or parasite causes or triggers GCM2-related hyperparathyroidism, and the disease has no zoonotic dimension.

---

## 6. Mechanism and pathophysiology

### The ordered causal chain

1. A germline heterozygous missense variant arises in the GCM2 C-terminal conserved inhibitory domain, residues 379-395 (p.Tyr394Ser c.1181A>C, p.Val382Met c.1144G>A, p.Lys388Glu c.1162A>G, p.Ile383Thr c.1148T>C). **Demonstrated.** 4 of 6 reported disease alleles lie inside 3.4 percent of the 506-residue protein, one-sided exact binomial p = 1.81e-5, 19.8-fold enrichment.

2. The substitution **relieves** CCID-mediated autoinhibition of the GCM2 transcription activator, which **leads to** higher transactivation capacity per molecule of protein. **Demonstrated in vitro** by luciferase reporter assay ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)).

3. Raised transactivation **results in** sustained excess GCM2 transcriptional output confined to parathyroid chief cells, the only human cell type expressing GCM2. **Demonstrated.** Twenty-two human thymus samples expressed neither PTH nor GCMA, while 16 intrathymic PTH-secreting adenomas expressed PTH and GCMB ([PMID: 14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/)).

4. Excess GCM2 output **leads to** raised expression of GCM2 target genes in the chief cell, including PTH and CASR. <i class="fa-solid fa-triangle-exclamation"></i> **Inferred.** The direct GCM2 target set in human chief cells has never been defined by chromatin immunoprecipitation. This step is asserted from the known promoter biology rather than measured.

5. Raised target-gene expression **results in** an upward shift of the calcium-PTH set point and in chief-cell proliferation across all four glands. <i class="fa-solid fa-triangle-exclamation"></i> **Inferred, and contradicted by the available model.** The Gcm2+/Y392S knock-in mouse that should test this step shows no change in serum calcium, PTH, histology, proliferation or gland size ([PMID: 37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/)).

6. Four-gland proliferation **produces** multigland hyperplasia or multiple adenomas, with a minority progressing to parathyroid carcinoma. **Demonstrated clinically.** Multigland disease 78 percent against 14.3 percent, P < .001; carcinoma 5 percent against 0 percent, P = .04 ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)).

7. The expanded and set-point-shifted parathyroid mass **causes** autonomous PTH hypersecretion. **Demonstrated.** Preoperative intact PTH 239 ± 394 against 136 ± 113 pg/mL, P = .005.

8. Excess circulating PTH **leads to** RANKL-mediated osteoclast activation in bone, raised calcium reabsorption in the distal nephron tubule and raised 1,25-dihydroxyvitamin D synthesis in the proximal tubule, which increases intestinal calcium absorption. **Established physiology.**

9. Those three inputs together **result in** hypercalcaemia with end-organ damage: nephrolithiasis, nephrocalcinosis, chronic kidney disease, osteopenia, osteoporosis and fracture. **Demonstrated** in primary hyperparathyroidism cohorts, where 51.3 percent of 43,399 patients had end-organ damage at diagnosis and a further 32.0 percent of those without it progressed after a median of 516 days ([PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/)).

### The branch at step 1

The same gene branches by domain. Variants in the GCM DNA-binding domain (residues 19-174, Pfam PF03615) cause the opposite disease, familial isolated hypoparathyroidism 2 (OMIM 146200 and 618883), because R47L and R110W lose DNA binding and R39X fails nuclear localisation ([PMID: 20190276](https://pubmed.ncbi.nlm.nih.gov/20190276/)). Dosage sets direction, and domain position predicts which way.

```dot
digraph gcm2_mechanism {
  rankdir=LR;
  node [shape=box, style=rounded];
  "GCM2 germline\nmissense variant" -> "CCID variant\nres 379-395" [label="branch A"];
  "GCM2 germline\nmissense variant" -> "DNA-binding variant\nres 19-174" [label="branch B"];

  "CCID variant\nres 379-395" -> "Loss of\nautoinhibition";
  "Loss of\nautoinhibition" -> "Excess GCM2\ntransactivation";
  "Excess GCM2\ntransactivation" -> "Raised target genes\nPTH, CASR" [style=dashed, label="inferred"];
  "Raised target genes\nPTH, CASR" -> "Set-point shift +\n4-gland proliferation" [style=dashed, label="inferred"];
  "Set-point shift +\n4-gland proliferation" -> "Multigland hyperplasia\n78% vs 14.3%";
  "Multigland hyperplasia\n78% vs 14.3%" -> "Parathyroid carcinoma\n5% vs 0%";
  "Multigland hyperplasia\n78% vs 14.3%" -> "Autonomous PTH\n239 vs 136 pg/mL";
  "Autonomous PTH\n239 vs 136 pg/mL" -> "RANKL osteoclast\nactivation";
  "Autonomous PTH\n239 vs 136 pg/mL" -> "Renal Ca reabsorption\nand 1,25(OH)2D";
  "RANKL osteoclast\nactivation" -> "Hypercalcaemia";
  "Renal Ca reabsorption\nand 1,25(OH)2D" -> "Hypercalcaemia";
  "Hypercalcaemia" -> "Nephrolithiasis\nOsteoporosis\nCKD";

  "DNA-binding variant\nres 19-174" -> "Loss of DNA binding\nor nuclear entry";
  "Loss of DNA binding\nor nuclear entry" -> "Parathyroid aplasia";
  "Parathyroid aplasia" -> "Familial isolated\nhypoparathyroidism 2";
}
```

{{figure:plot_6.png|caption=The nine-step causal chain from a GCM2 CCID variant to hypercalcaemia with end-organ damage, with the anatomical, cell-type and subcellular ontology terms resolved at each level. Steps 4 and 5 are the inferred links, where no ChIP data define the human GCM2 target set and the knock-in mouse is phenotypically silent.}}

### Upstream developmental context

GCM2 sits at the terminal step of a pharyngeal pouch transcriptional cascade, which is why the disease is confined to one tissue.

GATA3 is the direct upstream activator: "Electrophoretic mobility shift, luciferase reporter, and chromatin immunoprecipitation assays showed that GATA3 binds specifically to a functional double-GATA motif within the GCMB promoter. Thus, GATA3 is critical for the differentiation and survival of parathyroid progenitor cells and, with GCM2/B, forms part of a transcriptional cascade in parathyroid development and function" ([PMID: 20484821](https://pubmed.ncbi.nlm.nih.gov/20484821/)).

Further upstream, HOXA3 is required to sustain Gcm2: in the Hoxa3 null mouse "expression of parathyroid marker Gcm2 was initiated but was quickly downregulated and differentiation failed" ([PMID: 25249461](https://pubmed.ncbi.nlm.nih.gov/25249461/)). EZH2 within the Tbx1 expression domain is required for the parathyroid domain to appear at all: "in conditionally deleted embryos the third PP was hypoplastic, had reduced expression of Tbx1, lacked the expression of Gcm2, a gene that marks the parathyroid domain, but expressed FoxN1, a gene marking the thymic domain" ([PMID: 33608392](https://pubmed.ncbi.nlm.nih.gov/33608392/)). Germline Pxn mutation produces the same Gcm2-negative, FoxN1-positive third pouch ([PMID: 41588254](https://pubmed.ncbi.nlm.nih.gov/41588254/)). Sonic hedgehog signalling is required for the Gata3 and Gcm2 domain ([PMID: 27544844](https://pubmed.ncbi.nlm.nih.gov/27544844/)) and ectopic SHH is not sufficient to expand it: "ectopic SHH signaling was insufficient to expand the GCM2-positive parathyroid domain, indicating that multiple inputs, some of which might be independent of SHH signaling, are required for parathyroid fate specification" ([PMID: 27633995](https://pubmed.ncbi.nlm.nih.gov/27633995/)). BMP4 from the associated mesenchyme is required during a 24-hour window for thymic epithelium specification in avian embryos ([PMID: 22057081](https://pubmed.ncbi.nlm.nih.gov/22057081/)), and ectopic TBX1 suppresses Foxn1 without altering the Gcm2 domain ([PMID: 25053428](https://pubmed.ncbi.nlm.nih.gov/25053428/)).

GCM2 is at the end of this chain and cannot impose parathyroid identity on another tissue: "Expression of Gcm2 in the thymic rudiment does not activate a parathyroid-specific expression programme, even in the absence of Foxn1 activity" ([PMID: 35941210](https://pubmed.ncbi.nlm.nih.gov/35941210/)).

```dot
digraph cascade {
  rankdir=LR;
  node [shape=box, style=rounded];
  "HOXA3" -> "TBX1 / EZH2 / PXN";
  "SHH" -> "GATA3";
  "TBX1 / EZH2 / PXN" -> "GATA3";
  "BMP4\nmesenchyme" -> "TBX1 / EZH2 / PXN";
  "GATA3" -> "GCM2";
  "GCM2" -> "Parathyroid chief cell\nCL:0000446";
  "TBX1 / EZH2 / PXN" -> "FOXN1" [label="thymic branch"];
  "FOXN1" -> "Thymic epithelium";
}
```

### Molecular pathways, cellular processes and biochemistry

**Pathways.** The disease does not run through Wnt, MAPK, mTOR or PI3K-AKT. The affected pathway is the parathyroid hormone synthesis, secretion and action axis (KEGG hsa04928) together with calcium signalling (KEGG hsa04020). The upstream developmental input is Hedgehog signalling (KEGG hsa04340) through SHH to GATA3.

**Cellular processes.** Chief-cell proliferation (GO:0008283 cell population proliferation), regulated secretion of PTH from secretory granules (GO:0030141 secretory granule), transcription regulation by RNA polymerase II (GO:0006357). <i class="fa-solid fa-circle-xmark"></i> Apoptosis, autophagy and inflammation have no documented role in this disease.

**Protein dysfunction.** Gain of function by relief of autoinhibition, with DNA binding retained. No misfolding or aggregation is reported. No experimental structure of human GCM2 exists; AlphaFoldDB O75603 is the only model, so the structural basis of CCID autoinhibition is unresolved.

**Metabolic changes.** The metabolic phenotype is mineral. Raised serum calcium (CHEBI:29108 calcium(2+)), low-to-normal serum phosphate (CHEBI:18367 phosphate(3-)), raised 1,25-dihydroxyvitamin D (CHEBI:17823 calcitriol), raised urinary calcium. A non-elevated phosphate level with hypercalcaemia points to parathyroid autonomy, with a threshold rule of calcium > 2.60 mmol/L and phosphate < 1.46 mmol/L achieving corrected sensitivity 0.940 and specificity 0.993 ([PMID: 42771820](https://pubmed.ncbi.nlm.nih.gov/42771820/)).

**Immune involvement.** <i class="fa-solid fa-circle-xmark"></i> None. There is no autoimmunity, immunodeficiency or chronic inflammation in this disease. Thymic involvement is anatomical, through the shared third pharyngeal pouch origin and the resulting intrathymic ectopic parathyroid tissue, and is not immunological.

**Tissue damage mechanisms.** Bone loss through PTH-driven RANKL-mediated osteoclastic resorption. Renal damage through calcium deposition, stone formation and nephrocalcinosis leading to chronic kidney disease. Vascular risk: parathyroidectomy reduced major adverse cardiovascular events in 6,898 primary hyperparathyroidism patients (HR 0.72, 95% CI 0.57-0.90, P = 0.005), with a greater reduction above calcium 2.8 mmol/L ([PMID: 42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/)).

**Biochemical abnormalities.** The defect is transcriptional. No enzyme deficiency, no ion channel defect. The receptor that would normally restrain the system, CaSR, is intact in GCM2 disease, which is what makes calcimimetics pharmacologically available. Immunohistochemistry of 96 parathyroid tumours found strong CaSR expression in 95.8 percent and reduced VDR expression in 46.9 percent, with no correlation between either marker and hypercalcaemia severity ([PMID: 42651765](https://pubmed.ncbi.nlm.nih.gov/42651765/)).

### Molecular profiling

**Transcriptomics.** GCMB mRNA is raised in abnormal parathyroid tissue: "GCMB mRNA expression was lower in normal (0.4 +/- 0.1) parathyroid glands as compared to adenoma (3.5 +/- 1.7), hyperplasia (3.2 +/- 1.3 primary hyperparathyroidism and 7.6 +/- 4.8 secondary hyperparathyroidism), and cancer (3.6 +/- 1.3) (P = .001)", and expression is calcium-responsive, being "down-regulated with lower extracellular CaCl2 concentration (P < .005)" ([PMID: 15657585](https://pubmed.ncbi.nlm.nih.gov/15657585/)). That study used 3 normal, 16 hyperplastic, 19 adenoma and 8 cancer samples and does not separate GCM2 mutation carriers from non-carriers.

**Spatial transcriptomics.** The only in vivo omics readout of an activating GCM2 allele: "Using the 10x Genomics Visium platform, spatially resolved transcriptomic analysis was performed on formalin-fixed and paraffin-embedded (FFPE) tracheal tissue sections of Gcm2+/Y392S and WT mice to capture RNA from parathyroid glands together with other cell types in the tissue sections" ([PMID: 41025096](https://pubmed.ncbi.nlm.nih.gov/41025096/)). Eight clusters were resolved, with cluster 1 containing Pth- and Gcm2-expressing parathyroid cells, screened for transcripts differing more than twofold.

**Single-cell analysis.** <i class="fa-solid fa-circle-question"></i> No single-cell atlas of the human parathyroid gland from GCM2 carriers exists. The Human Cell Atlas has limited parathyroid coverage.

**Proteomics, metabolomics, lipidomics.** <i class="fa-solid fa-circle-xmark"></i> No PRIDE, MetaboLights, Metabolomics Workbench or LIPID MAPS dataset exists for this disease.

**Functional genomics screens.** <i class="fa-solid fa-circle-xmark"></i> No CRISPR or RNAi screen has been run in a parathyroid context. DepMap has no parathyroid cell line, because no immortalised human parathyroid chief cell line in common use retains PTH and GCM2 expression.

### Suggested GO and CL terms

| Term | Label | Role |
|---|---|---|
| GO:0060017 | parathyroid gland development | GCM2 core process |
| GO:0001228 | DNA-binding transcription activator activity, RNA polymerase II-specific | GCM2 molecular function |
| GO:1990837 | sequence-specific double-stranded DNA binding | GCM2 molecular function |
| GO:0006874 | intracellular calcium ion homeostasis | downstream |
| GO:0030643 | intracellular phosphate ion homeostasis | downstream |
| GO:0005634 | nucleus | GCM2 localisation |
| GO:0000785 | chromatin | GCM2 localisation |
| GO:0030141 | secretory granule | PTH storage and release |
| GO:0008283 | cell population proliferation | chief-cell expansion |
| CL:0000446 | chief cell of parathyroid gland | primary affected cell |
| CL:0002199 | oxyphil cell of parathyroid gland | secondary affected cell |
| CL:0000092 | osteoclast | downstream effector |
| CL:0000062 | osteoblast | downstream effector |

---

## 7. Anatomical structures affected

### Organ level

**Primary organ.** Parathyroid gland (UBERON:0001132). Involvement is bilateral and typically all four glands, which follows from the germline, lineage-wide nature of the lesion.

**Developmental origin.** Pharyngeal pouch 3 (UBERON:0007124) and pharyngeal pouch 4 (UBERON:0007125) in humans. The species difference matters for model interpretation: "The parathyroid develops from the third and fourth pharyngeal pouches except murine species in which the gland is derived from the third pouch only" ([PMID: 37410127](https://pubmed.ncbi.nlm.nih.gov/37410127/)).

**Ectopic sites.** Thymus (UBERON:0002370), mediastinum (UBERON:0003728), neck (UBERON:0000974), with thyroid gland (UBERON:0002046) as the adjacent structure. Ectopic intrathymic disease is a real clinical entity: 16 intrathymic PTH-secreting adenomas from patients with surgically cured primary hyperparathyroidism "expressed PTH and GCMB and not GCMA" ([PMID: 14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/)), which is how GCMB immunostaining establishes the parathyroid origin of a mediastinal mass. Ectopic glands occurred in 11 of 50 (22 percent) of an elderly parathyroidectomy series ([PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/)).

**Secondary organs.** Skeletal system (UBERON:0001434) and kidney (UBERON:0002113), specifically the nephron tubule (UBERON:0001231). Cardiovascular involvement is indirect, through the raised MACE risk reduced by parathyroidectomy ([PMID: 42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/)).

**Body systems.** Endocrine (primary), skeletal, urinary, gastrointestinal (constipation, pancreatitis), nervous (hypercalcaemic cognitive effects), cardiovascular (secondary risk).

### Tissue and cell level

The affected tissue is glandular endocrine epithelium of endodermal origin. The affected cell populations are the parathyroid chief cell (CL:0000446), which expresses GCM2 and secretes PTH, and the oxyphil cell (CL:0002199), which is mitochondria-rich and accounts for the heterogeneous antimitochondrial antibody staining seen in parathyroid tumours ([PMID: 42651765](https://pubmed.ncbi.nlm.nih.gov/42651765/)). Downstream effector cells in bone are the osteoclast (CL:0000092) and osteoblast (CL:0000062). Neural crest-derived mesenchyme surrounds the pharyngeal pouches and invades the parathyroid parenchyma during development ([PMID: 37410127](https://pubmed.ncbi.nlm.nih.gov/37410127/)).

### Subcellular level

GCM2 itself acts in the nucleus (GO:0005634) on chromatin (GO:0000785). The product of the pathway, PTH, is stored and released from the secretory granule (GO:0030141). Mitochondria are abundant in oxyphil cells and have no demonstrated mechanistic role in GCM2 disease.

### Lateralization

Bilateral, with all four glands at risk. This is the anatomical signature that separates the disease from sporadic primary hyperparathyroidism, where a single adenoma in one gland is the rule (multigland disease 14.3 percent of 457 sporadic cases against 78 percent of 18 GCM2 carriers, P < .001, [PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). Involvement can be asymmetric in gland size and can appear metachronously, which simulates single-gland disease and causes incomplete first operations ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)).

---

## 8. Temporal development

**Onset.** Adult onset (HP:0003581). No congenital or paediatric case has been reported. Onset is insidious and chronic, detected either biochemically on a routine calcium measurement or through a complication such as a kidney stone or fragility fracture. Hereditary hyperparathyroidism as a class presents earlier than sporadic disease ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)), and age 45 or younger independently predicted a positive germline test ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)), yet age at diagnosis did not differ between GCM2 carriers and sporadic cases in the NIH series ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)).

**Stages.** There is no formal staging system. A practical four-stage description: (1) biochemical, normocalcaemic or mildly hypercalcaemic with raised PTH and no end-organ damage; (2) symptomatic hypercalcaemia with fatigue, constipation and cognitive dulling; (3) end-organ damage with nephrolithiasis, nephrocalcinosis, osteopenia or osteoporosis; (4) parathyroid carcinoma, which occurs in about 5 percent of carriers.

**Progression rate.** Slow, over years. In a national cohort of 43,399 patients with a new biochemical diagnosis of primary hyperparathyroidism, 51.3 percent already had end-organ damage at diagnosis, and among the 21,120 without it at diagnosis, 6,762 (32.0 percent) progressed after a median of 516 days (IQR 166-1,125) ([PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/)). Those figures are for primary hyperparathyroidism generally and have not been measured separately in GCM2 carriers.

**Course pattern.** Chronic and lifelong without surgery. After incomplete surgery, the pattern is metachronous recurrence, because the remaining glands carry the same germline allele. The European Society of Endocrine Surgeons describes multiple gland involvement that "may occur metachronously often with long disease-free intervals, simulating a single-gland involvement" ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)).

**Remission.** Treatment-induced remission follows adequate parathyroidectomy, achieved in 86 percent of GCM2 carriers against 99 percent of sporadic cases ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). Spontaneous remission does not occur. One case report describes durable remission and anatomical regression of a presumed adenoma after six months of cinacalcet in a 68-year-old man ([PMID: 41909160](https://pubmed.ncbi.nlm.nih.gov/41909160/)), a single unexplained observation in a non-GCM2 case.

**Critical periods.** Two. The first is embryonic, during third and fourth pharyngeal pouch patterning, when GCM2 expression is established; the activating allele leaves this period grossly intact, since carriers have normally formed glands. The second is the postoperative window: because the disease is four-gland, the first operation is the point at which the long-term outcome is largely decided, and a focused single-gland excision at that moment produces the persistence seen in 14 percent of carriers.

---

## 9. Inheritance and population

### Epidemiology

<i class="fa-solid fa-triangle-exclamation"></i> No prevalence or incidence figure exists for hyperparathyroidism 4 specifically. The figures below are derived.

Primary hyperparathyroidism of all causes: global incidence rose 7.7-fold over 1998-2023 from 3.5 to 26.9 per 100,000 and prevalence from 4.2 to 245 per 100,000 in the TriNetX Global database, with normocalcaemic disease the fastest-growing phenotype, rising from under 1 to 16.2 per 100,000 ([PMID: 42541837](https://pubmed.ncbi.nlm.nih.gov/42541837/)). A Russian regional registry gives 73.4 cases per 100,000 with 88.9 percent female predominance ([PMID: 42545318](https://pubmed.ncbi.nlm.nih.gov/42545318/)). Parathyroid carcinoma is rare, with 296 incident cases against 6,837 non-cancer primary hyperparathyroidism cases in Korea over 2005-2020, the carcinoma share falling from 6.67 percent to 4.06 percent ([PMID: 42775915](https://pubmed.ncbi.nlm.nih.gov/42775915/)).

A rough derivation for HPT4: about 10 percent of primary hyperparathyroidism is hereditary ([PMID: 35586626](https://pubmed.ncbi.nlm.nih.gov/35586626/)), familial isolated hyperparathyroidism is a minority of that, and 17 to 20 percent of FIHP kindreds carry a GCM2 variant. Against a prevalence of 245 per 100,000 for all primary hyperparathyroidism, clinically recognised GCM2 disease is likely in the range of 1 to 5 per 100,000, with wide uncertainty. Orphanet lists familial isolated hyperparathyroidism (ORPHA:99879) without a separate GCM2 prevalence estimate.

### Inheritance

Autosomal dominant (HP:0000006), with the disease allele acting as a heterozygous gain of function. The allelic disorder, familial isolated hypoparathyroidism 2, is autosomal recessive when caused by biallelic loss of function ([PMID: 11602629](https://pubmed.ncbi.nlm.nih.gov/11602629/)) and autosomal dominant when caused by a dominant-negative allele.

### Penetrance

<i class="fa-solid fa-circle-check"></i> Incomplete and age-dependent, and very low in unselected populations. Measured penetrance for p.Tyr394Ser is 1.33 percent for sporadic multigland disease and 1.04 percent for familial primary hyperparathyroidism; for p.Tyr282Asp it is 0.02 percent ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)). Within ascertained FIHP kindreds the alleles co-segregate with disease, which is the ascertainment-driven appearance of a high-penetrance Mendelian allele. Both statements are true at once, and the resolution is that the alleles are common, weakly penetrant susceptibility variants that look Mendelian when a family is selected for having several affected members.

### Expressivity

Variable. The range runs from lifelong asymptomatic carriage through single-gland disease to four-gland hyperplasia and parathyroid carcinoma. Expressivity varies within kindreds, consistent with unidentified modifiers or with a required somatic second event.

### Anticipation

<i class="fa-solid fa-circle-xmark"></i> Not applicable. GCM2 disease is caused by missense substitutions, not repeat expansions, and no anticipation has been reported.

### Germline mosaicism

<i class="fa-solid fa-circle-question"></i> No case of germline mosaicism has been reported for GCM2. Given the low penetrance, a de novo or mosaic case would be hard to recognise.

### Founder effects

<i class="fa-solid fa-circle-check"></i> p.Tyr394Ser is an Ashkenazi Jewish founder allele. gnomAD v4.1 gives Ashkenazi Jewish AF 1.267 percent (375/29,606) against non-Finnish European 0.0227 percent (268/1,180,022), a 55.8-fold ratio, with zero alleles in East Asian, South Asian, Finnish and Middle Eastern populations. The absence from the East and South Asian populations alongside the Ashkenazi concentration is the signature of a founder haplotype. Approximate Ashkenazi heterozygote frequency is 2.5 percent, about 1 in 39.

p.Lys388Glu has a different geographic pattern, reaching its highest frequency in East Asians (0.027 percent) at a global AF of 8.7e-6, consistent with its appearance in a Chinese cohort where "The 2 cases carrying the p.K388E mutation had a pathology of carcinoma, and the case with the p.V382M mutation had atypical adenoma" ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)).

### Consanguinity

<i class="fa-solid fa-circle-xmark"></i> Not relevant for hyperparathyroidism 4, which is dominant. Consanguinity is relevant for the allelic recessive disorder, familial isolated hypoparathyroidism 2.

### Carrier frequency

Because the disease is dominant, "carrier" and "at-risk heterozygote" are the same. The at-risk heterozygote frequency for p.Tyr394Ser is about 1 in 39 in Ashkenazi Jews and about 1 in 2,200 in non-Finnish Europeans. p.Tyr282Asp, at a global allele frequency of 1.04 percent, is present in roughly 1 in 50 people of European or Ashkenazi ancestry and should not be reported as causative.

### Demographics

**Affected populations.** Ashkenazi Jewish ancestry carries the highest p.Tyr394Ser frequency. Disease has been reported in European, North American, Chinese ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)) and Korean ([PMID: 35586626](https://pubmed.ncbi.nlm.nih.gov/35586626/)) cohorts.

**Geographic distribution.** No endemic region. The variant-specific pattern is the Ashkenazi concentration of p.Tyr394Ser and the East Asian concentration of p.Lys388Glu.

**Sex ratio.** Race, ethnicity and sex distribution did not differ between GCM2 carriers and sporadic cases ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)), so the strong female predominance of sporadic primary hyperparathyroidism (88.9 percent in one registry, [PMID: 42545318](https://pubmed.ncbi.nlm.nih.gov/42545318/)) does not clearly apply. Male sex independently predicted a positive germline test among patients with a family history ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)), and all four Chinese GCM2 variant carriers were male ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)). <i class="fa-solid fa-scale-balanced"></i> The direction of any sex effect in GCM2 disease is unresolved on 22 carriers across two cohorts.

**Age distribution.** Adult, with most reported carriers diagnosed between the third and sixth decades.

---

## 10. Diagnostics

### Laboratory tests

The diagnosis of primary hyperparathyroidism is biochemical: raised albumin-corrected serum calcium with a PTH that is inappropriately normal or raised. A population-scale operational definition uses "an elevated PTH (>65 pg/mL) within 1 month after a second elevated calcium level (serum calcium >10.2 mg/dL or ionized calcium >1.3 mmol/L or >5.3 mg/dL)" ([PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/)).

| Test | LOINC | Expected finding in GCM2 disease |
|---|---|---|
| Calcium, serum | 17861-6 | raised; did not differ from sporadic PHPT |
| Calcium, ionized | 1994-3 | raised |
| Parathyroid hormone, intact | 2731-8 | raised; 239 ± 394 vs 136 ± 113 pg/mL, P = .005 |
| Phosphate, serum | 2777-1 | low to normal |
| 25-hydroxyvitamin D | 1989-3 | measured to exclude secondary hyperparathyroidism |
| Creatinine, serum | 2160-0 | for CKD staging |
| Calcium, 24-hour urine | 6874-2 | raised, and does not reliably exclude FHH |
| Calcium/creatinine clearance ratio | derived | below 0.01 in only 45% of FHH cases |
| Alkaline phosphatase | 6768-6 | raised with bone involvement |

### Biomarkers

Intact PTH is the disease-defining biomarker. <i class="fa-solid fa-circle-question"></i> No circulating protein, metabolite or microRNA biomarker distinguishes GCM2-mutant from non-mutant primary hyperparathyroidism. The only marker that does so is the germline genotype. GCMB immunohistochemistry on resected tissue identifies parathyroid origin and does not indicate mutation status ([PMID: 14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/)).

### Imaging

Standard preoperative localisation uses 99mTc-sestamibi scintigraphy with SPECT/CT and high-resolution neck ultrasound, with 4D-CT as a second-line study. <i class="fa-solid fa-triangle-exclamation"></i> Localisation imaging underperforms in GCM2 disease: four modestly enlarged glands produce a weaker and less focal sestamibi signal than one adenoma, so a negative or single-focus scan in a known carrier does not justify a focused operation.

Sestamibi SPECT/CT can be re-used opportunistically for bone health. In 81 primary hyperparathyroidism patients, adding the Hounsfield unit measurement of the T4 vertebra to a clinical model of age and body mass index raised the area under the ROC curve from 0.874 to 0.966 for identifying osteoporosis, with sensitivity 98.2 percent and specificity 85.7 percent, and an optimism-corrected AUROC of 0.949 (95% CI 0.882-1.000) after bootstrap validation ([PMID: 42979060](https://pubmed.ncbi.nlm.nih.gov/42979060/)).

Dual-energy X-ray absorptiometry at lumbar spine, hip and distal radius assesses skeletal involvement, and renal ultrasound or CT assesses stones and nephrocalcinosis.

### Functional tests, electrophysiology

<i class="fa-solid fa-circle-xmark"></i> Pulmonary function testing, cardiac stress testing, EEG, EMG and nerve conduction studies have no role. ECG can show a shortened QT interval in severe hypercalcaemia, which is a feature of hypercalcaemia and not of the genotype.

### Biopsy and pathology

Preoperative parathyroid biopsy is avoided because of the risk of parathyromatosis. Intraoperative frozen section and postoperative histopathology distinguish hyperplasia, adenoma, atypical adenoma and carcinoma. In GCM2 carriers the expected finding is chief-cell hyperplasia affecting multiple glands. Ultrasound-guided fine needle aspiration with PTH washout can confirm a lesion is parathyroid in reoperative cases ([PMID: 19290572](https://pubmed.ncbi.nlm.nih.gov/19290572/)). Immunohistochemistry for CaSR, VDR and antimitochondrial antibody does not stratify severity: in 96 parathyroidectomy specimens, "No significant differences in CaSR, VDR, or AMA expression were found across groups with different hypercalcemia severity" ([PMID: 42651765](https://pubmed.ncbi.nlm.nih.gov/42651765/)).

### Genetic testing

**Recommended approach.** A multigene panel covering MEN1, CASR, CDC73, RET, CDKN1B, GNA11, AP2S1 and GCM2, run on germline DNA. Single-gene GCM2 testing is reasonable only in an Ashkenazi kindred where p.Tyr394Ser is already known to segregate. <i class="fa-solid fa-dna"></i> Reporting requires direction-of-effect interpretation: a CCID missense variant supports hyperparathyroidism risk, while a truncating variant in the same gene points to the hypoparathyroidism disorder and is not an explanation for hypercalcaemia.

**Who to test.** "In multivariable analysis, age 45 years and younger, male sex, and multigland disease were independent factors associated with positive genetic testing" ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)). In that cohort of 205 patients with a family history, 123 (60 percent) carried a germline mutation. A parallel Korean series of 107 primary hyperparathyroidism patients found that 76.9 percent of those with a pathogenic or likely pathogenic result had at least one of: age under 40, family history, multiglandular disease, or recurrent disease ([PMID: 35586626](https://pubmed.ncbi.nlm.nih.gov/35586626/)). That study also identified a GCM2 c.1162A>G (p.Lys388Glu) variant.

| Modality | Utility in GCM2 disease |
|---|---|
| Gene panel | <i class="fa-solid fa-circle-check"></i> First-line. Covers GCM2 plus all differential-diagnosis genes in one test |
| Single-gene GCM2 | Appropriate for cascade testing of a known familial variant |
| Whole exome sequencing | Useful when a panel is negative in a convincing kindred; GCM2 was discovered by exome sequencing of 8 FIHP index cases ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)) |
| Whole genome sequencing | No established incremental yield; no deep intronic or regulatory GCM2 variant is known |
| Chromosomal microarray | <i class="fa-solid fa-circle-xmark"></i> No role. 6p deletions involving GCM2 cause hypoparathyroidism |
| Karyotype | <i class="fa-solid fa-circle-xmark"></i> No role |
| FISH | <i class="fa-solid fa-circle-xmark"></i> No role |
| Mitochondrial DNA testing | <i class="fa-solid fa-circle-xmark"></i> Not applicable |
| Repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> Not applicable |

A cautionary result on indiscriminate testing comes from MEN1: among 21 young patients with apparently sporadic primary hyperparathyroidism and no suspicious family history, only 1 (4.7 percent) had a MEN1 mutation, and the authors concluded that young age alone does not justify routine analysis ([PMID: 20058152](https://pubmed.ncbi.nlm.nih.gov/20058152/)). The same logic applies to GCM2: with penetrance near 1 percent, an incidental p.Tyr394Ser result in an unselected hypercalcaemic patient carries a low absolute risk.

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy have no established diagnostic role in this disease. No circulating tumour DNA assay exists for parathyroid carcinoma.

### Clinical criteria and differential diagnosis

There is no disease-specific diagnostic criterion set for hyperparathyroidism 4. The diagnosis combines biochemical primary hyperparathyroidism, a family history or multigland disease, and a GCM2 CCID variant.

| Differential | Gene / cause | Distinguishing feature |
|---|---|---|
| Familial hypocalciuric hypercalcaemia | CASR, GNA11, AP2S1 | Lifelong hypercalcaemia from birth, non-suppressed PTH, no parathyroid overgrowth; urinary indices unreliable |
| MEN1 | MEN1 | Pituitary and pancreatic islet tumours; asymmetric enlargement of 3-4 glands |
| MEN2A | RET | Medullary thyroid cancer and phaeochromocytoma dominate |
| MEN4 | CDKN1B | MEN1-like phenotype without a MEN1 mutation |
| Hyperparathyroidism-jaw tumour | CDC73 | Ossifying jaw fibromas; about 20 percent develop parathyroid cancer |
| Sporadic adenoma | somatic CCND1, MEN1 | Single gland, no family history, 99 percent cure rate |
| Secondary hyperparathyroidism | CKD, vitamin D deficiency | Low or normal calcium with raised PTH |
| Acromegaly-related mineral change | GH / IGF-I excess | Raised phosphate favours IGF-I effect; calcium > 2.60 mmol/L with phosphate < 1.46 mmol/L favours parathyroid autonomy |

Familial hypocalciuric hypercalcaemia is the first mimic to exclude, and the standard screen does not do it reliably. In a series of 25 FHH cases (20 FHH1, 1 FHH2, 4 FHH3), 24-hour urinary calcium often exceeded 100 and sometimes 200 mg/24 h, and the calcium to creatinine clearance ratio was below 0.01 in only 10 of 22 (45 percent). The conclusion is explicit: "Traditional methods of excluding FHH using 24-h urinary calcium and CCCR are not adequate to distinguish FHH and PHPT" ([PMID: 42038813](https://pubmed.ncbi.nlm.nih.gov/42038813/)). Molecular testing of CASR, GNA11 and AP2S1 is therefore warranted before parathyroid surgery. The picture is complicated further by CaSR variants coexisting with genuine adenomas ([PMID: 42035203](https://pubmed.ncbi.nlm.nih.gov/42035203/)).

### Screening

<i class="fa-solid fa-circle-xmark"></i> Newborn screening is not applicable, since the disease is adult-onset and has no neonatal manifestation.

Cascade testing of first-degree relatives of a known carrier is the appropriate approach, followed by periodic serum calcium measurement in relatives who carry the variant. <i class="fa-solid fa-triangle-exclamation"></i> Population carrier screening for p.Tyr394Ser in Ashkenazi Jews is not justified on current evidence. With a carrier frequency of 1 in 39 and a penetrance of 1.33 percent, screening would label about 2.5 percent of the population with a risk allele that almost never causes disease.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-solid fa-triangle-exclamation"></i> No survival figure exists for GCM2-related disease specifically. Benign primary hyperparathyroidism does not shorten life markedly, and it does carry measurable excess mortality. In the Korean national cohort, non-cancer primary hyperparathyroidism carried an adjusted hazard ratio of 1.22 (95% CI 1.09-1.35) for 10-year all-cause mortality against matched controls, while parathyroid carcinoma carried 2.29 (95% CI 1.53-3.43) ([PMID: 42775915](https://pubmed.ncbi.nlm.nih.gov/42775915/)). Both conditions also conferred modestly raised risks of atherosclerotic cardiovascular disease and new-onset type 2 diabetes.

The prognostically important number for GCM2 carriers is the 5 percent parathyroid carcinoma rate against 0 percent in 457 sporadic cases (P = .04) ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)), supported by the Chinese series in which both p.Lys388Glu carriers had carcinoma ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)). Life expectancy in a carrier who develops parathyroid carcinoma falls to that of the carcinoma, which carries the 2.29 hazard ratio above.

### Morbidity and function

End-organ damage is the dominant morbidity. In 43,399 patients with a new biochemical diagnosis of primary hyperparathyroidism, 22,279 (51.3 percent) already had osteoporosis, atraumatic fracture, kidney stones or stage 3 or worse chronic kidney disease at diagnosis, and 6,762 of the remaining 21,120 (32.0 percent) progressed to end-organ damage after a median 516 days. Across diagnosis and follow-up, 67 percent had end-organ damage, and "only 4442 patients (19.9%) with end-organ damage at diagnosis were treated with parathyroidectomy" ([PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/)).

Bone outcomes after surgery are partial. Among 305 parathyroidectomy patients, 103 of 245 with preoperative measurements (34 percent) had osteoporosis, and among those with a postoperative scan "86% still had osteoporosis", with a large positive effect on spine and hip bone mineral density and a small positive effect on the radius ([PMID: 42816221](https://pubmed.ncbi.nlm.nih.gov/42816221/)). Only 64 percent of osteoporotic patients had a repeat scan within five years.

<i class="fa-solid fa-circle-question"></i> No disability measure (ICF-coded or otherwise) has been applied to GCM2 carriers. No EQ-5D, SF-36 or PROMIS data exist for this genotype.

### Complications

Nephrolithiasis, nephrocalcinosis, chronic kidney disease, osteoporosis and fragility fracture, pancreatitis, peptic ulceration, neuropsychiatric symptoms, hypercalcaemic crisis, parathyroid carcinoma, and the surgical complications of reoperation. Reoperative neck surgery carries an increased risk of injury to the recurrent and superior laryngeal nerves and to residual normal parathyroid tissue, because "reoperative neck anatomy is distorted by fibrosis" ([PMID: 19290572](https://pubmed.ncbi.nlm.nih.gov/19290572/)). Permanent hypoparathyroidism is the specific risk of the total parathyroidectomy approach that the multigland phenotype demands.

### Recovery

Biochemical cure after adequate parathyroidectomy occurs in 86 percent of GCM2 carriers against 99 percent of sporadic cases (P < .001) ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). With proper preoperative, intraoperative and postoperative management, reoperative cure rates reach 96 percent ([PMID: 19290572](https://pubmed.ncbi.nlm.nih.gov/19290572/)). Cardiovascular risk improves: parathyroidectomy reduced major adverse cardiovascular events with HR 0.72 (95% CI 0.57-0.90, P = 0.005) in 6,898 primary hyperparathyroidism patients, with a greater reduction in those with calcium above 2.8 mmol/L (HR 0.64 against 0.72, interaction P = 0.047) ([PMID: 42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/)). Surgery remains safe in the very old: in 50 patients aged 80 or over, the cure rate was 98 percent with 2 complications (4 percent) ([PMID: 17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/)).

### Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| GCM2 CCID germline variant | <i class="fa-solid fa-arrow-trend-down"></i> worse: lower cure, more multigland disease, carcinoma risk | [PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/) |
| Multigland disease at operation | <i class="fa-solid fa-arrow-trend-down"></i> worse: predicts persistence or recurrence | [PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/) |
| Less than subtotal parathyroidectomy in hereditary disease | <i class="fa-solid fa-arrow-trend-down"></i> worse: up to 75% recurrence or persistence | [PMID: 19169472](https://pubmed.ncbi.nlm.nih.gov/19169472/) |
| Preoperative serum calcium above 2.8 mmol/L | greater cardiovascular benefit from surgery | [PMID: 42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/) |
| Preoperative osteoporosis | <i class="fa-solid fa-arrow-trend-down"></i> worse: 86% remain osteoporotic after surgery | [PMID: 42816221](https://pubmed.ncbi.nlm.nih.gov/42816221/) |
| Parathyroid carcinoma histology | <i class="fa-solid fa-arrow-trend-down"></i> worse: 10-year all-cause mortality HR 2.29 | [PMID: 42775915](https://pubmed.ncbi.nlm.nih.gov/42775915/) |

<i class="fa-solid fa-circle-question"></i> No prognostic molecular biomarker beyond the genotype has been validated. CaSR and VDR immunohistochemistry do not predict severity ([PMID: 42651765](https://pubmed.ncbi.nlm.nih.gov/42651765/)).

---

## 12. Treatment

<i class="fa-solid fa-triangle-exclamation"></i> No treatment trial has enrolled GCM2 carriers specifically, the HPO medicalActions field for OMIM:617343 is empty, and no registered interventional trial targets hyperparathyroidism 4. Everything below is extrapolated from hereditary and sporadic primary hyperparathyroidism and should be read that way.

### Surgery, the definitive treatment

**Operation of choice.** Bilateral neck exploration with subtotal (3.5 gland) parathyroidectomy, or total parathyroidectomy with heterotopic autotransplantation, under intraoperative PTH monitoring. NCIT:C51771 Parathyroidectomy; NCIT:C15215 Autotransplantation.

The rationale is the multigland phenotype. The European Society of Endocrine Surgeons consensus states: "Hereditary hyperparathyroidism typically presents at an earlier age than the sporadic variants. Gene penetrance and expressivity varies. Parathyroid multiple gland involvement is common, but in some variants, it may occur metachronously often with long disease-free intervals, simulating a single-gland involvement" ([PMID: 26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/)). The same conclusion was reached empirically in MEN1-positive familial isolated hyperparathyroidism, where "persistence/relapse of the disease was observed unless an extensive parathyroidectomy (excision of 3 1/2 glands) had been performed" ([PMID: 16430712](https://pubmed.ncbi.nlm.nih.gov/16430712/)), and in CDC73 kindreds, where there was "a high prevalence of recurrence (75%), or persistence after less than subtotal parathyroidectomy" ([PMID: 19169472](https://pubmed.ncbi.nlm.nih.gov/19169472/)).

<i class="fa-solid fa-triangle-exclamation"></i> A minimally invasive single-gland operation guided by a positive sestamibi scan carries a high risk of persistent disease in a GCM2 carrier. The 86 percent cure rate in carriers against 99 percent in sporadic disease is the measured size of that risk ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)).

**Reoperation.** For persistent or recurrent disease, preoperative localisation with sestamibi scintigraphy, high-resolution ultrasound, ultrasound-guided fine needle aspiration and selective venous sampling, combined with the intraoperative rapid PTH assay, achieves reoperative cure rates up to 96 percent ([PMID: 19290572](https://pubmed.ncbi.nlm.nih.gov/19290572/)).

**Timing.** Surgery is indicated for symptomatic hypercalcaemia, severe hypercalcaemia, nephrolithiasis, osteoporosis, reduced renal function and age under 50. Given the carcinoma risk and four-gland involvement, the threshold for operating on a known GCM2 carrier should be lower than for sporadic disease, and no trial supports a specific threshold.

### Pharmacotherapy

| Agent | Class / NCIT | Mechanism | Evidence in PHPT |
|---|---|---|---|
| Cinacalcet | calcimimetic, NCIT:C62490 | allosteric CaSR activator, suppresses PTH secretion | Lowers calcium and PTH, not curative |
| Evocalcet | calcimimetic | allosteric CaSR modulator | Lowers PTH-calcium set point in the cyclin D1 PC mouse |
| Alendronate / zoledronate | bisphosphonate | inhibits osteoclastic resorption | Skeletal protection; no GCM2 data |
| Denosumab | RANKL monoclonal antibody | blocks osteoclast differentiation | Skeletal protection; no GCM2 data |

Cinacalcet lowers serum calcium and PTH without removing tissue. In a retrospective comparison of 90 primary hyperparathyroidism patients, "PTX was curative and led to significantly greater reductions in calcium (P = 0.006) and PTH (P = 0.009)", while cinacalcet normalised calcium (P = 0.001) and lowered PTH (P = 0.001) with minimal side effects ([PMID: 42787866](https://pubmed.ncbi.nlm.nih.gov/42787866/)). Cinacalcet is a bridge or a substitute when surgery is refused or unsafe.

Evocalcet acts on parathyroid proliferation as well as secretion in a mouse model: it "significantly reduced the PTH-calcium setpoint in PC mice, restoring it to levels comparable to those observed in wild-type controls" and "markedly decreased the proportion of BrdU-positive parathyroid cells, indicating suppression of parathyroid cell proliferation", comparable to cinacalcet, with neither agent altering VDR or CaSR expression ([PMID: 41701341](https://pubmed.ncbi.nlm.nih.gov/41701341/)). That antiproliferative effect is the most interesting pharmacological lead for a disease defined by four-gland growth, and it has not been tested in a GCM2 model.

**Adverse events.** Cinacalcet causes hypocalcaemia and gastrointestinal intolerance, which forced discontinuation in one reported CaSR-variant case ([PMID: 42035203](https://pubmed.ncbi.nlm.nih.gov/42035203/)). In kidney transplant recipients with persistent hyperparathyroidism, cinacalcet 25 mg/day for 3 months reduced serum calcium (9.2 ± 0.7 against 10.1 ± 0.6 mg/dL, P < .001), raised phosphate (3.0 ± 0.6 against 2.7 ± 0.5 mg/dL, P = .006) and left tacrolimus trough levels stable (5.7 ± 1.3 against 5.9 ± 2.8 ng/mL, P = .68) ([PMID: 42265040](https://pubmed.ncbi.nlm.nih.gov/42265040/)), which is relevant to drug-interaction safety rather than to GCM2 disease directly.

### Pharmacogenomics

<i class="fa-solid fa-circle-xmark"></i> No pharmacogenomic marker exists for this disease. PharmGKB holds no GCM2 entry. GCM2 genotype is not known to affect cinacalcet response, and the relevant receptor, CaSR, is intact in GCM2 carriers, which argues that calcimimetic response should be normal.

### Advanced therapeutics

<i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy, RNA-based therapy, targeted small molecule or immunotherapy exists or is in development for hyperparathyroidism 4. The reason is structural: a transcription factor with a hyperactive 17-residue C-terminal inhibitory domain has no ligand pocket, so there is no obvious direct drug target. An allele-selective antisense oligonucleotide or siRNA against the mutant GCM2 transcript is conceivable and has never been attempted, and the delivery problem for a small, deeply seated endocrine gland is unsolved.

Parathyroid autotransplantation (NCIT:C15215) is the one cell-based intervention in routine use, and it is a surgical technique.

### Supportive care

Hydration and loop diuretics for acute severe hypercalcaemia, intravenous bisphosphonate for hypercalcaemic crisis, calcium and vitamin D replacement after total parathyroidectomy to manage hungry bone syndrome and postoperative hypocalcaemia, and avoidance of thiazide diuretics and lithium. Postoperative monitoring has shifted to the outpatient setting for uncomplicated minimally invasive parathyroidectomy ([PMID: 15608509](https://pubmed.ncbi.nlm.nih.gov/15608509/)), and a GCM2 carrier undergoing bilateral exploration needs closer calcium monitoring than that pathway assumes.

### Rehabilitation

<i class="fa-solid fa-circle-xmark"></i> No specific rehabilitation programme applies. Physical therapy after fragility fracture follows standard orthopaedic practice.

### Experimental treatments

<i class="fa-solid fa-circle-xmark"></i> No NCT identifier exists for a trial enrolling GCM2 carriers. ClinicalTrials.gov, the EU Clinical Trials Register and the WHO ICTRP hold no study of hyperparathyroidism 4. Trials in secondary hyperparathyroidism of chronic kidney disease (etelcalcetide, paricalcitol, tenapanor) are not applicable to this disease, which has a different cause and a surgical cure.

### Treatment algorithm

```dot
digraph treatment {
  rankdir=LR;
  node [shape=box, style=rounded];
  "Hypercalcaemia +\nraised PTH" -> "Exclude FHH\nCASR, GNA11, AP2S1";
  "Exclude FHH\nCASR, GNA11, AP2S1" -> "Multigene panel\nincluding GCM2";
  "Multigene panel\nincluding GCM2" -> "GCM2 CCID\nvariant found";
  "Multigene panel\nincluding GCM2" -> "No germline\nvariant";
  "GCM2 CCID\nvariant found" -> "Bilateral exploration\nsubtotal or total PTX\nplus autotransplant";
  "No germline\nvariant" -> "Scan-directed\nfocused excision";
  "Bilateral exploration\nsubtotal or total PTX\nplus autotransplant" -> "Intraoperative\nPTH monitoring";
  "Intraoperative\nPTH monitoring" -> "Lifelong calcium\nand PTH surveillance";
  "GCM2 CCID\nvariant found" -> "Cascade testing\nof relatives";
  "Bilateral exploration\nsubtotal or total PTX\nplus autotransplant" -> "Cinacalcet" [style=dashed, label="surgery refused\nor unsafe"];
  "Lifelong calcium\nand PTH surveillance" -> "Reoperation with\nSVS, FNA, rapid PTH" [style=dashed, label="recurrence"];
}
```

### Combination and personalised approaches

The personalised element is the operation. A GCM2 genotype known before the first operation changes the plan from a scan-directed focused excision to bilateral exploration with subtotal or total parathyroidectomy. Combination therapy in the sense used in secondary hyperparathyroidism (calcimimetic plus vitamin D analogue plus phosphate binder) has no application here.

**NCIT terms for this section:** NCIT:C94830 Hereditary Isolated Hyperparathyroidism, NCIT:C217307 GCM2 wt Allele, NCIT:C51771 Parathyroidectomy, NCIT:C15215 Autotransplantation, NCIT:C62490 Cinacalcet.

---

## 13. Prevention

### Primary prevention

<i class="fa-solid fa-circle-xmark"></i> Not possible. The cause is a germline variant present from conception. No vaccination, dietary change or exposure avoidance prevents the disease in a carrier.

The only interventions that prevent the occurrence of an affected child are reproductive: preimplantation genetic testing and prenatal diagnosis. <i class="fa-solid fa-triangle-exclamation"></i> Neither is appropriate for an adult-onset, surgically treatable condition with a penetrance near 1 percent, and offering them would be hard to justify.

### Secondary prevention

This is where the useful interventions sit. Cascade genetic testing of first-degree relatives of a known carrier, followed by periodic serum calcium and intact PTH measurement in those who carry the variant, detects disease before end-organ damage. The rationale is quantitative: 51.3 percent of patients already had end-organ damage at the time of biochemical diagnosis ([PMID: 42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/)), so surveillance that moves diagnosis earlier prevents real harm.

A reasonable surveillance schedule for an asymptomatic carrier, extrapolated and not trial-supported: annual serum calcium and intact PTH from early adulthood, with DXA and renal imaging when hypercalcaemia appears.

<i class="fa-solid fa-circle-xmark"></i> Population-based screening is not justified. Newborn screening is not applicable to an adult-onset condition. Ashkenazi carrier screening for p.Tyr394Ser would label 2.5 percent of the population with an allele that causes disease in about 1.33 percent of carriers.

### Tertiary prevention

Preventing complications in carriers who already have the disease: timely and adequate parathyroidectomy to prevent fracture, stones and chronic kidney disease, bone mineral density surveillance after surgery, and lifelong biochemical follow-up for metachronous recurrence in the remaining glands.

<i class="fa-solid fa-triangle-exclamation"></i> Postoperative bone surveillance is poor in current practice: only 64 percent of osteoporotic patients had a repeat bone mineral density scan within five years of parathyroidectomy, and 86 percent of those who did were still osteoporotic ([PMID: 42816221](https://pubmed.ncbi.nlm.nih.gov/42816221/)). Parathyroidectomy also reduces cardiovascular events (HR 0.72, 95% CI 0.57-0.90) ([PMID: 42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/)), so adequate surgery is itself a tertiary preventive measure.

### Immunization

<i class="fa-solid fa-circle-xmark"></i> Not applicable.

### Risk stratification

Within a kindred, risk stratification uses genotype (carrier or not) and the domain position of the variant (CCID or not). Across unselected patients, the clinical predictors of carrying any germline mutation are age 45 or younger, male sex and multigland disease ([PMID: 29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/)), or age under 40, family history, multiglandular disease and recurrent disease ([PMID: 35586626](https://pubmed.ncbi.nlm.nih.gov/35586626/)).

### Behavioural interventions

No lifestyle modification is known to reduce risk in carriers. Standard advice for hypercalcaemia applies: maintain hydration, avoid thiazide diuretics and lithium, avoid excessive calcium supplementation, and maintain vitamin D sufficiency to avoid compounding secondary hyperparathyroidism.

### Counselling

Genetic counselling should state four things, in this order. The inheritance is autosomal dominant with a 50 percent transmission risk per child. Penetrance is low, about 1.33 percent for p.Tyr394Ser ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)), so most carriers never develop the disease. The actionable consequence of a positive result is surgical: bilateral exploration if hyperparathyroidism develops. The same gene causes the opposite disease through a different domain, so a relative found to carry a truncating GCM2 variant is at risk of hypoparathyroidism and not hyperparathyroidism.

p.Tyr282Asp, with a global allele frequency of 1.04 percent, should not be reported as causative.

### Public health and environmental interventions

<i class="fa-solid fa-circle-xmark"></i> Not applicable. There is no sanitation, vector control or environmental exposure dimension to a germline Mendelian disorder.

### Prophylaxis

No prophylactic medication exists. Prophylactic parathyroidectomy in an asymptomatic normocalcaemic carrier is not indicated, because penetrance is low and the operation carries a risk of permanent hypoparathyroidism.

---

## 14. Other species and natural disease

### Taxonomy and orthologues

The NCBI Datasets v2 ortholog set for human GCM2 (NCBIGene:9247) returns **859 vertebrate species**. Identifiers for model and veterinary species:

| Species | NCBI Taxon | NCBI Gene | Symbol |
|---|---|---|---|
| *Mus musculus* (mouse) | 10090 | 107889 | Gcm2 |
| *Rattus norvegicus* (rat) | 10116 | 291047 | Gcm2 |
| *Danio rerio* (zebrafish) | 7955 | 449615 | gcm2 |
| *Gallus gallus* (chicken) | 9031 | 428478 | GCM2 |
| *Xenopus tropicalis* | 8364 | 100488293 | gcm2 |
| *Canis lupus familiaris* (dog) | 9615 | 488217 | GCM2 |
| *Felis catus* (cat) | 9685 | 101093605 | GCM2 |
| *Bos taurus* (cattle) | 9913 | 539454 | GCM2 |
| *Sus scrofa* (pig) | 9823 | 100738494 | GCM2 |
| *Equus caballus* (horse) | 9796 | 100051412 | GCM2 |
| *Ovis aries* (sheep) | 9940 | 101105538 | GCM2 |
| *Capra hircus* (goat) | 9925 | 102188817 | GCM2 |
| *Oryctolagus cuniculus* (rabbit) | 9986 | 100358264 | GCM2 |
| *Macaca mulatta* (rhesus macaque) | 9544 | 698614 | GCM2 |
| *Pan troglodytes* (chimpanzee) | 9598 | 462430 | GCM2 |
| *Monodelphis domestica* (opossum) | 13616 | 100026949 | GCM2 |
| *Ornithorhynchus anatinus* (platypus) | 9258 | 100082816 | GCM2 |
| *Latimeria chalumnae* (coelacanth) | 7897 | 102346665 | GCM2 |
| *Callorhinchus milii* (elephant shark) | 7868 | 103183394 | gcm2 |
| *Lepisosteus oculatus* (spotted gar) | 7918 | 102689327 | gcm2 |

No *Petromyzon marinus* or *Xenopus laevis* entry is present in that set.

### Evolutionary conservation

GCM2 is older than the parathyroid gland. Okabe and Graham showed that "Gcm-2 is present not only in tetrapods but also in teleosts and chondrichthyans, and that in these species, Gcm-2 is expressed within the pharyngeal pouches and internal gill buds that derive from them in zebrafish (Danio rerio), a teleost, and dogfish (Scyliorhinus canicula), a chondrichthyan", and "Gcm-2 is required for the formation of the internal gill buds in zebrafish" ([PMID: 15591343](https://pubmed.ncbi.nlm.nih.gov/15591343/)). Fish gills express PTH1 and PTH2 genes and the calcium-sensing receptor. The tetrapod parathyroid gland and the fish gill are the same structure redeployed, and GCM2 is its selector gene in both.

{{figure:plot_5.png|caption=GCM2 conservation across clades against the presence of a parathyroid gland, alongside the mouse Gcm2 allele and phenotype record counts. The gene is present in chondrichthyans and teleosts that have gills and no parathyroid gland, so GCM2 predates the organ it specifies in tetrapods.}}

That conservation has a mechanistic consequence for the human disease. The parathyroid chief cell is an old cell type at a new address, and GCM2 is the selector on which every chief cell depends. A gain-of-function change in a selector acts on the whole lineage, which is why the phenotype is four-gland and not clonal.

### Natural disease in other species

<i class="fa-solid fa-circle-xmark"></i> **No OMIA entry links GCM2 to any animal disease.** The OMIA API returns HTTP 404 for both "GCM2" and "hyperparathyroidism", which was treated as a genuine negative and corroborated independently through the canine literature.

The one well-characterised natural hereditary isolated hyperparathyroidism in animals is in the **Keeshond dog** (*Canis lupus familiaris*, NCBITaxon:9615; Vertebrate Breed Ontology breed Keeshond). Goldstein and colleagues analysed pedigrees of 1,647 Keeshonden including 219 with known phenotypes (69 affected) and concluded "PHPT is an autosomal dominant, genetically transmitted disease in Keeshonden", with possible age-dependent penetrance, and found no disease-associated coding or splice change in the canine homologues of MEN1, CASR, HRPT2/CDC73 or RET ([PMID: 17338170](https://pubmed.ncbi.nlm.nih.gov/17338170/)).

The causal locus was mapped in 2025: a GWAS in 27 affected and 42 unaffected Keeshonden across 30,896 markers localised the disease to canine chromosome 20 and identified **SIRT6 c.193A>G p.Arg65Gly**, absent from 1,987 other genotyped dogs. "Dogs of the Keeshond breed are predisposed to adenomas or hyperplasia of the parathyroid that lead to PHPT" ([PMID: 41134522](https://pubmed.ncbi.nlm.nih.gov/41134522/)).

### Comparative pathology

<i class="fa-solid fa-lightbulb"></i> The Keeshond result is a clean comparative-pathology negative with a useful message. Canine primary hyperparathyroidism phenocopies human familial isolated hyperparathyroidism closely: autosomal dominant inheritance, age-dependent penetrance, multiglandular involvement, and surgical failure. Thompson and Skelly found that "Keeshonden were significantly more likely to develop recurrence (6/12, 50 per cent) than non-Keeshonden dogs (1/15, 7 per cent) (P=0.024), and were significantly younger (median 108 v 126 months, P=0.043) at initial disease detection" ([PMID: 32690764](https://pubmed.ncbi.nlm.nih.gov/32690764/)). That 50 percent recurrence rate parallels the reduced cure rate in human GCM2 carriers.

The gene is different. The phenotype converges on a different node, SIRT6 rather than GCM2. Two consequences follow. Any veterinary cascade-screening programme in Keeshonden should use SIRT6 genotyping. GCM2 sequencing in dogs has no diagnostic yield on current evidence.

### Veterinary importance

Canine primary hyperparathyroidism is rare in general practice. A Brazilian meta-analysis of small-animal hospital and referral caseloads found hyperparathyroidism "consistently rare (0.01%-0.07%)" ([PMID: 42375456](https://pubmed.ncbi.nlm.nih.gov/42375456/)). Within the Keeshond breed it is common enough to justify breed-level screening.

### Transmission

<i class="fa-solid fa-circle-xmark"></i> No zoonotic potential and no cross-species transmission. This is a germline Mendelian disorder.

---

## 15. Model organisms

### What exists and what does not

<i class="fa-solid fa-circle-check"></i> The loss-of-function arm is modelled well. <i class="fa-solid fa-circle-xmark"></i> The gain-of-function arm, which is this disease, is not modelled at all.

| Model | Allele type | Phenotype | Models HPT4? |
|---|---|---|---|
| Gcm2 null mouse (conventional and conditional) | loss of function | perinatal lethality, hypocalcaemia, undetectable PTH, absent glands | <i class="fa-solid fa-circle-xmark"></i> No, models hypoparathyroidism |
| Gata3-/- and Gata3+/- mouse | upstream loss | no Gcm2 expression, no primordium; smaller glands, reduced Ki-67, lower PTH | <i class="fa-solid fa-circle-xmark"></i> No |
| **Gcm2+/Y392S knock-in mouse** | **gain of function, orthologue of human p.Tyr394Ser** | **normal calcium, PTH, histology, proliferation, gland size** | <i class="fa-solid fa-circle-xmark"></i> **No, phenotypically silent** |
| Zebrafish gcm2 knockdown | loss of function | no internal gill buds | <i class="fa-solid fa-circle-xmark"></i> No |
| *Drosophila* gcm R59L | hypoparathyroidism-associated | protein destabilised via ubiquitin-proteasome system | <i class="fa-solid fa-circle-xmark"></i> No, informative on GCM protein turnover |
| Cyclin D1 PC mouse | transgenic overexpression | primary hyperparathyroidism phenotype | Phenocopy only, wrong gene |
| Human iPSC parathyroid differentiation | in vitro | stalls at parathyroid-thymic primordium | <i class="fa-solid fa-circle-xmark"></i> No mature chief cell |
| HEK293 luciferase reporter | in vitro | measures transactivation of variant GCM2 | Assay, not a disease model |

### The loss-of-function arm

Conventional and conditional Gcm2 null mice reproduce human familial isolated hypoparathyroidism 2 faithfully: "The mice with conditional deletion of Gcm2 displayed phenotypes similar to those previously described for a conventional Gcm2 knockout, including perinatal lethality, hypocalemia, low or undetectable serum levels of parathyroid hormone, and absent parathyroid glands" ([PMID: 24736975](https://pubmed.ncbi.nlm.nih.gov/24736975/)). Removing a single selector removes the gland, and mouse and human agree on that.

### The gain-of-function arm

<i class="fa-solid fa-circle-xmark"></i> Parekh and colleagues made a CRISPR/Cas9 knock-in mouse carrying the orthologue of the human p.Tyr394Ser change. The result is negative: "Gcm2+/Y392S mice did not show any change compared to Gcm2+/+ mice in serum calcium and parathyroid hormone levels, parathyroid gland histology, cell proliferation, or parathyroid gland size" ([PMID: 37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/)), despite the same variant increasing transactivation in HEK293 reporter assays.

Three explanations fit and none is excluded. The mouse chief cell may buffer increased GCM2 transactivation through CaSR and vitamin D feedback that the two-year mouse lifespan never outlasts. The human phenotype may need decades of a modestly raised set point before adenomatous growth appears, which a mouse cannot provide. The heterozygous knock-in may need a second somatic hit in the parathyroid that occurs at human but not mouse rates. The human penetrance of about 1.33 percent ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)) also means that a single mouse genotype cohort is badly underpowered to see a rare event.

The current route to a subthreshold effect is spatial transcriptomics on the apparently normal knock-in gland ([PMID: 41025096](https://pubmed.ncbi.nlm.nih.gov/41025096/)).

### IMPC status

<i class="fa-solid fa-database"></i> The IMPC genotype-phenotype core returns **0 records** for marker_symbol "Gcm2" (MGI:1861438), with latest_production_centre, latest_phenotype_status, latest_es_cell_status and latest_mouse_status all null. Gcm2 has never entered the IMPC production pipeline, so no systematic knockout phenotyping data exist. The Alliance of Genome Resources allele endpoint for MGI:1861438 returns 462 entries, and these are almost entirely strain variant summaries keyed by rs identifiers with hasPhenotype false and hasDisease false. Only 12 models and 21 phenotype annotations are attached to the gene.

### Cellular and in vitro systems

Human iPSC-derived parathyroid differentiation does not reach the mature chief cell. Comparative transcriptomics against adult parathyroid adenoma showed that "the expression of mature parathyroid marker genes, such as PTH, GCM2, and the calcium-sensing receptor (CaSR), remained markedly lower than that in parathyroid adenoma", and that "current in vitro differentiation systems effectively induce the parathyroid-thymic primordium stage, while a developmental bottleneck at the transition from the primordium toward parathyroid lineage commitment remains" ([PMID: 42505362](https://pubmed.ncbi.nlm.nih.gov/42505362/)).

Functional assays of the disease alleles have therefore been done in HEK293 luciferase reporter systems ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/), [PMID: 21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/)), which measure transactivation outside the parathyroid chromatin context. That caveat matters: the V382M allele was functionally negative in DF-1 fibroblasts, where "Western blot analysis using mutant GCMB (GCMB-V382M) ... luciferase assays ... and electrophoretic mobility assays failed to reveal differences between wild-type and mutant GCMB in expression level, transactivational capacity, and DNA-binding ability" ([PMID: 21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/)). Cell context changes the answer.

### Research applications and limitations

What can be studied in current models: parathyroid gland development and the transcriptional cascade that specifies it; the consequences of GCM2 loss; the calcium-PTH set point and the antiproliferative effect of calcimimetics, in the cyclin D1 PC mouse ([PMID: 41701341](https://pubmed.ncbi.nlm.nih.gov/41701341/)).

<i class="fa-solid fa-triangle-exclamation"></i> What cannot be studied: the pathogenesis of GCM2 gain of function in vivo, the direct transcriptional targets of GCM2 in a human chief cell, and the preclinical efficacy of any GCM2-directed therapy. No preclinical system currently supports testing a treatment for this disease.

### Resources

MGI (MGI:1861438), Alliance of Genome Resources, IMPC (no line), ZFIN (zebrafish gcm2, NCBIGene:449615), FlyBase (*Drosophila* gcm and gcm2), RGD (rat Gcm2, NCBIGene:291047), IMSR and MMRRC for strain availability.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: the disease allele class is gain of function confined to a 17-residue motif

Germline heterozygous missense variants in the GCM2 C-terminal conserved inhibitory domain cause hyperparathyroidism 4. Exome sequencing of 8 FIHP index cases followed by screening of 32 further kindreds identified recurrent CCID variants in 7 of 40 (18 percent) kindreds, and luciferase assays showed increased transcriptional activity against wild type ([PMID: 27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/)). Independent review puts the proportion at 17 percent ([PMID: 30848815](https://pubmed.ncbi.nlm.nih.gov/30848815/)) and 20 percent ([PMID: 29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/)).

The quantitative statement from this investigation is the clustering. The CCID is 3.4 percent of the protein and holds 4 of the 6 reported hyperparathyroidism alleles, giving a 19.8-fold enrichment at one-sided exact binomial p = 1.81e-5. Loss-of-function hypoparathyroidism alleles sit in the DNA-binding domain instead ([PMID: 20190276](https://pubmed.ncbi.nlm.nih.gov/20190276/), [PMID: 11602629](https://pubmed.ncbi.nlm.nih.gov/11602629/)). Domain position therefore predicts direction of effect and which of two opposite diseases a novel GCM2 missense variant belongs to. This matters because standard in silico predictors do not encode the idea that a gain-of-function substitution in a short regulatory motif is the pathogenic class here.

### <i class="fa-solid fa-chart-column"></i> Finding 2: p.Tyr394Ser is an Ashkenazi founder allele with about 1 percent penetrance

gnomAD v4.1 across 3.24 million alleles gives p.Tyr394Ser an Ashkenazi Jewish frequency of 1.267 percent against 0.0227 percent in non-Finnish Europeans, a 55.8-fold ratio, with zero alleles in East Asian, South Asian, Finnish and Middle Eastern populations. The measured penetrance is 1.33 percent for sporadic multigland disease and 1.04 percent for familial primary hyperparathyroidism, against 79-fold and 93-fold enrichment in those groups ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)). p.Tyr282Asp is a common polymorphism at global allele frequency 1.04 percent with penetrance 0.02 percent and should not be reported as causative.

These are low-penetrance susceptibility alleles that look Mendelian when a family is ascertained for having several affected members. The same alleles turn up in apparently sporadic solitary adenomas at 1.52 percent for CCID variants and 5.05 percent for p.Tyr282Asp across 396 adenomas ([PMID: 30624640](https://pubmed.ncbi.nlm.nih.gov/30624640/)), which is what a susceptibility allele looks like.

### <i class="fa-solid fa-heart-pulse"></i> Finding 3: the clinical phenotype is four-gland, higher-PTH and harder to cure

The NIH surgical cohort compared 18 germline GCM2 carriers with 457 sporadic primary hyperparathyroidism patients: "The preoperative serum levels of intact parathyroid hormone was greater in patients with GCM2-associated primary hyperparathyroidism (239 ± 394 vs 136 ± 113, P = .005) as were rates of multigland disease and parathyroid carcinoma in the GCM2 group (78% vs 14.3%, P < .001 and 5% vs 0%, P = .04, respectively), but the biochemical cure rate was less in the GCM2 group (86% vs 99%, P < .001)" ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)). Age at diagnosis, sex, race, ethnicity and preoperative serum calcium did not differ.

The carcinoma signal is corroborated in a Chinese cohort of 232 primary hyperparathyroidism patients with a GCM2 gain-of-function variant frequency of 1.3 percent, where "The 2 cases carrying the p.K388E mutation had a pathology of carcinoma, and the case with the p.V382M mutation had atypical adenoma" ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)).

### <i class="fa-solid fa-circle-xmark"></i> Finding 4: no activating GCM2 variant reaches Pathogenic in ClinVar

Across all 353 ClinVar GCM2 records, p.Tyr394Ser is Conflicting, p.Tyr282Asp is Benign/Likely benign, p.Val382Met, p.Lys388Glu and p.Tyr416Cys are Uncertain significance, and only p.Ile383Thr reaches Likely pathogenic on a single submitter. Of 83 records annotated to Hyperparathyroidism 4, 1 is Pathogenic, 6 Likely pathogenic and 63 Uncertain significance. The Pathogenic tier is populated by truncating loss-of-function alleles and 6p copy-number events whose real disease association is hypoparathyroidism.

The cause is stated in the source literature: "as these previously reported GCM2 variants occur at relatively high frequencies in the population, understanding their potential clinical utility will require both additional penetrance data and functional evidence relevant to tumorigenicity" ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)). <i class="fa-solid fa-triangle-exclamation"></i> A knowledge base built from ClinVar trait tags alone will mis-assign the HPT4 variant set.

### <i class="fa-solid fa-microscope"></i> Finding 5: the tissue restriction of GCM2 explains the restriction of the disease

GCM2 sits at the terminal step of a pharyngeal pouch cascade. GATA3 binds a functional double-GATA motif in the GCMB promoter, and "GATA3 is critical for the differentiation and survival of parathyroid progenitor cells and, with GCM2/B, forms part of a transcriptional cascade in parathyroid development and function" ([PMID: 20484821](https://pubmed.ncbi.nlm.nih.gov/20484821/)). Above GATA3 sit HOXA3 ([PMID: 25249461](https://pubmed.ncbi.nlm.nih.gov/25249461/)), TBX1 with EZH2 ([PMID: 33608392](https://pubmed.ncbi.nlm.nih.gov/33608392/)), PXN ([PMID: 41588254](https://pubmed.ncbi.nlm.nih.gov/41588254/)) and SHH ([PMID: 27544844](https://pubmed.ncbi.nlm.nih.gov/27544844/), [PMID: 27633995](https://pubmed.ncbi.nlm.nih.gov/27633995/)).

GCM2 is at the end of the chain and cannot impose parathyroid identity elsewhere: "Expression of Gcm2 in the thymic rudiment does not activate a parathyroid-specific expression programme, even in the absence of Foxn1 activity" ([PMID: 35941210](https://pubmed.ncbi.nlm.nih.gov/35941210/)). In human tissue its expression is parathyroid-restricted: 22 thymus samples expressed neither PTH nor GCMA, while 16 intrathymic PTH-secreting adenomas "expressed PTH and GCMB and not GCMA" ([PMID: 14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/)).

This is why hyperparathyroidism 4 has no syndromic features. A germline allele in every cell produces disease only where the transcription factor is active.

### <i class="fa-solid fa-circle-xmark"></i> Finding 6: the gain-of-function mouse is phenotypically silent

Gcm2+/Y392S knock-in mice "did not show any change compared to Gcm2+/+ mice in serum calcium and parathyroid hormone levels, parathyroid gland histology, cell proliferation, or parathyroid gland size" ([PMID: 37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/)). The loss-of-function side is modelled faithfully: conditional Gcm2 deletion gives "perinatal lethality, hypocalemia, low or undetectable serum levels of parathyroid hormone, and absent parathyroid glands" ([PMID: 24736975](https://pubmed.ncbi.nlm.nih.gov/24736975/)). IMPC has 0 genotype-phenotype records for Gcm2 and no production line.

### <i class="fa-solid fa-dna"></i> Finding 7: GCM2 predates the parathyroid gland, and the natural animal disease maps elsewhere

GCM2 has orthologues in 859 vertebrate species. It is present in teleosts and chondrichthyans, expressed in pharyngeal pouches and internal gill buds, and required for internal gill bud formation in zebrafish ([PMID: 15591343](https://pubmed.ncbi.nlm.nih.gov/15591343/)). Hereditary primary hyperparathyroidism in Keeshond dogs is autosomal dominant ([PMID: 17338170](https://pubmed.ncbi.nlm.nih.gov/17338170/)) with 50 percent recurrence after curative parathyroidectomy against 7 percent in other breeds (P = 0.024) ([PMID: 32690764](https://pubmed.ncbi.nlm.nih.gov/32690764/)), and maps to SIRT6 p.Arg65Gly ([PMID: 41134522](https://pubmed.ncbi.nlm.nih.gov/41134522/)). No OMIA record links GCM2 to animal disease.

### <i class="fa-solid fa-table"></i> Finding 8: the HPO entry covers 37 percent of the documented phenotype and records no treatment

The OMIM:617343 annotation set holds 7 terms, none with frequency or onset metadata, with an empty medicalActions field and a single linked gene, NCBIGene:9247. Twelve further literature-supported terms are absent. The largest omission is HP:0008205 parathyroid hyperplasia, the feature that most separates carriers from sporadic cases. HP:0006780 parathyroid carcinoma sits in the set without a frequency even though it was seen in 1 of 18 carriers (5 percent), which risks overweighting a rare feature in any phenotype-matching tool that treats the 7 terms as equally certain.

---

## Mechanistic model

The disease has one organising idea: **a germline gain of function in a lineage selector produces organ-wide disease, while a somatic gain of function in a growth gene produces clonal disease.**

| Property | Sporadic primary hyperparathyroidism | GCM2-related hyperparathyroidism 4 |
|---|---|---|
| Lesion | somatic, in one cell (CCND1, MEN1 loss) | germline, in every cell |
| Target gene type | proliferation driver | lineage selector transcription factor |
| Glands involved | one (85.7 percent single-gland) | all four (78 percent multigland) |
| Preoperative PTH | 136 ± 113 pg/mL | 239 ± 394 pg/mL |
| Carcinoma rate | 0 percent of 457 | 5 percent of 18 |
| Correct operation | scan-directed focused excision | bilateral exploration, subtotal or total PTX |
| Biochemical cure | 99 percent | 86 percent |
| Recurrence source | none if adenoma removed | the three remaining glands carry the same allele |

The germline-selector model explains four observations at once. All four glands are affected, because every chief cell carries the allele and every chief cell depends on GCM2. There are no extra-parathyroid features, because GCM2 is expressed essentially nowhere else in humans. Focused surgery fails, because the three glands left behind are already predisposed. Recurrence is metachronous with long disease-free intervals, because the remaining glands take years to drift upward again.

The model also explains where the pharmacology has to sit. A transcription factor with a hyperactive 17-residue inhibitory domain has no ligand pocket, so the druggable node is downstream at CaSR. That is why calcimimetics are the only available drug class, and why the antiproliferative effect of evocalcet on parathyroid cells ([PMID: 41701341](https://pubmed.ncbi.nlm.nih.gov/41701341/)) is the most interesting pharmacological lead for a disease defined by four-gland growth.

<i class="fa-solid fa-triangle-exclamation"></i> The weakest links in the model are steps 4 and 5 of the causal chain. No chromatin immunoprecipitation or single-cell work has shown which genes GCM2 actually drives in a human chief cell, so the step from excess transactivation to raised PTH and CASR expression is asserted from promoter biology. The step from raised target expression to set-point shift and proliferation is contradicted by the only model that tests it: the Gcm2+/Y392S mouse is normal on every measured axis.

---

## Evidence base

### Primary GCM2 disease literature

| PMID | Study | What it supports | Evidence type |
|---|---|---|---|
| [27745835](https://pubmed.ncbi.nlm.nih.gov/27745835/) | *GCM2-Activating Mutations in Familial Isolated Hyperparathyroidism* | The CCID gain-of-function mechanism; 7 of 40 (18%) kindreds; defines the CCID | Human genetics plus in vitro |
| [29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/) | *Familial isolated primary hyperparathyroidism associated with germline GCM2 mutations is more aggressive and has a lesser rate of biochemical cure* | Every clinical effect size in this report: 78% vs 14.3%, 239 vs 136 pg/mL, 5% vs 0%, 86% vs 99% | Human clinical, retrospective, n=18 vs 457 |
| [34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/) | *GCM2 Variants in Familial and Multiglandular Primary Hyperparathyroidism* | Penetrance 1.33% and 1.04% for Y394S, 0.02% for Y282D; the ACMG classification problem | Human population genetics |
| [30624640](https://pubmed.ncbi.nlm.nih.gov/30624640/) | *Analysis of Activating GCM2 Sequence Variants in Sporadic Parathyroid Adenomas* | CCID variants in 1.52% and Y282D in 5.05% of 396 adenomas; susceptibility-allele model | Human clinical |
| [33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/) | *Germline GCM2 Mutation Screening in Chinese Primary Hyperparathyroidism Patients* | Carcinoma in both K388E carriers; 1.3% variant frequency in 232 patients | Human clinical |
| [29408534](https://pubmed.ncbi.nlm.nih.gov/29408534/) | *Probability of Positive Genetic Testing Results in Patients with Family History of Primary Hyperparathyroidism* | 60% mutation rate in 205 patients; age ≤45, male sex, multigland disease predict | Human clinical |
| [30848815](https://pubmed.ncbi.nlm.nih.gov/30848815/) | *New Concepts About Familial Isolated Hyperparathyroidism* | 17% of FIHP kindreds carry activating GCM2 | Review |
| [29136674](https://pubmed.ncbi.nlm.nih.gov/29136674/) | *Familial Hyperparathyroidism* | 20% figure; the six-syndrome classification; overgrowth vs set-point distinction | Review |
| [20190276](https://pubmed.ncbi.nlm.nih.gov/20190276/) | *Novel parathyroid-specific GCMB mutations in eight families with autosomal recessive hypoparathyroidism* | The opposite branch: R39X nuclear localisation, R47L and R110W DNA binding | Human genetics plus in vitro |
| [11602629](https://pubmed.ncbi.nlm.nih.gov/11602629/) | *Familial isolated hypoparathyroidism caused by a mutation in GCMB* | Homozygous loss of function causes hypoparathyroidism | Human genetics |
| [21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/) | *Mutational analysis of GCMB in parathyroid adenoma* | <i class="fa-solid fa-scale-balanced"></i> Challenges the model: V382M was functionally neutral in DF-1 cells; GCMB mutation is not a common somatic driver in 30 adenomas | In vitro, negative |
| [14715818](https://pubmed.ncbi.nlm.nih.gov/14715818/) | *Expression of GCMB by intrathymic PTH-secreting adenomas* | Parathyroid restriction of GCM2 expression; ectopic intrathymic disease | Human tissue |
| [15657585](https://pubmed.ncbi.nlm.nih.gov/15657585/) | *GCMB gene, a master regulator of parathyroid gland development* | GCMB mRNA raised in adenoma, hyperplasia and cancer vs normal (P = .001); calcium-responsive | Human tissue plus primary culture |

### Mechanism and development

| PMID | What it supports |
|---|---|
| [20484821](https://pubmed.ncbi.nlm.nih.gov/20484821/) | GATA3 binds the GCMB promoter; the GATA3-GCM2 cascade |
| [25249461](https://pubmed.ncbi.nlm.nih.gov/25249461/) | HOXA3 is required to sustain Gcm2 expression |
| [33608392](https://pubmed.ncbi.nlm.nih.gov/33608392/) | EZH2 in the Tbx1 domain; Gcm2-negative, FoxN1-positive third pouch |
| [41588254](https://pubmed.ncbi.nlm.nih.gov/41588254/) | PXN produces the same Gcm2-negative third pouch; Pxn-Tbx1 interaction |
| [27544844](https://pubmed.ncbi.nlm.nih.gov/27544844/) | Hedgehog required for the Gata3/Gcm2 domain |
| [27633995](https://pubmed.ncbi.nlm.nih.gov/27633995/) | Ectopic SHH insufficient to expand the GCM2-positive domain |
| [35941210](https://pubmed.ncbi.nlm.nih.gov/35941210/) | Gcm2 cannot impose parathyroid identity on thymic rudiment |
| [25053428](https://pubmed.ncbi.nlm.nih.gov/25053428/) | Ectopic Tbx1 suppresses Foxn1 without altering the Gcm2 domain |
| [22057081](https://pubmed.ncbi.nlm.nih.gov/22057081/) | BMP4 from mesenchyme during a 24-hour window in avian embryos |
| [22082362](https://pubmed.ncbi.nlm.nih.gov/22082362/) | Review of transcription factors in parathyroid development |
| [37410127](https://pubmed.ncbi.nlm.nih.gov/37410127/) | Human pouches 3 and 4 vs mouse pouch 3 only; CaSR, VDR, Klotho feedback |
| [28051179](https://pubmed.ncbi.nlm.nih.gov/28051179/) | *Drosophila* Gcm R59L destabilised via the ubiquitin-proteasome system |

### Models

| PMID | What it supports |
|---|---|
| [37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/) | <i class="fa-solid fa-circle-xmark"></i> Gcm2+/Y392S knock-in is phenotypically normal; the central negative result |
| [24736975](https://pubmed.ncbi.nlm.nih.gov/24736975/) | Conditional Gcm2 null: perinatal lethality, absent glands |
| [41025096](https://pubmed.ncbi.nlm.nih.gov/41025096/) | Visium spatial transcriptomics of Gcm2+/Y392S tracheal sections, 8 clusters |
| [15591343](https://pubmed.ncbi.nlm.nih.gov/15591343/) | Gcm-2 in teleosts and chondrichthyans; required for zebrafish gill buds |
| [42505362](https://pubmed.ncbi.nlm.nih.gov/42505362/) | Human iPSC parathyroid differentiation stalls at the primordium |
| [41701341](https://pubmed.ncbi.nlm.nih.gov/41701341/) | Evocalcet lowers the PTH-calcium set point and BrdU incorporation in PC mice |

### Comparative and veterinary

| PMID | What it supports |
|---|---|
| [17338170](https://pubmed.ncbi.nlm.nih.gov/17338170/) | Keeshond PHPT is autosomal dominant; MEN1, CASR, CDC73, RET excluded |
| [41134522](https://pubmed.ncbi.nlm.nih.gov/41134522/) | <i class="fa-solid fa-scale-balanced"></i> Maps canine PHPT to SIRT6 p.Arg65Gly, not GCM2 |
| [32690764](https://pubmed.ncbi.nlm.nih.gov/32690764/) | 50% vs 7% recurrence (P = 0.024), earlier onset (P = 0.043) |
| [42375456](https://pubmed.ncbi.nlm.nih.gov/42375456/) | Canine hyperparathyroidism rare in general caseloads (0.01-0.07%) |

### Clinical management and epidemiology

| PMID | What it supports |
|---|---|
| [26450137](https://pubmed.ncbi.nlm.nih.gov/26450137/) | ESES consensus: earlier onset, variable penetrance, metachronous multigland disease |
| [16430712](https://pubmed.ncbi.nlm.nih.gov/16430712/) | MEN1-FIHP requires 3.5-gland excision to avoid persistence or relapse |
| [19169472](https://pubmed.ncbi.nlm.nih.gov/19169472/) | 75% recurrence or persistence after less than subtotal parathyroidectomy in CDC73 kindreds |
| [19290572](https://pubmed.ncbi.nlm.nih.gov/19290572/) | Reoperative cure up to 96% with SVS, FNA and rapid PTH; fibrosis risk |
| [42787866](https://pubmed.ncbi.nlm.nih.gov/42787866/) | Parathyroidectomy beats cinacalcet on calcium (P = 0.006) and PTH (P = 0.009) |
| [42038813](https://pubmed.ncbi.nlm.nih.gov/42038813/) | Urinary indices inadequate to exclude FHH; molecular testing needed |
| [42035203](https://pubmed.ncbi.nlm.nih.gov/42035203/) | CaSR variants coexisting with genuine adenomas complicate the differential |
| [42525408](https://pubmed.ncbi.nlm.nih.gov/42525408/) | 51.3% end-organ damage at diagnosis; 32% progress at median 516 days; 19.9% operated |
| [42816221](https://pubmed.ncbi.nlm.nih.gov/42816221/) | 86% remain osteoporotic after parathyroidectomy; only 64% rescanned |
| [42557601](https://pubmed.ncbi.nlm.nih.gov/42557601/) | Parathyroidectomy reduces MACE, HR 0.72 (95% CI 0.57-0.90) |
| [42775915](https://pubmed.ncbi.nlm.nih.gov/42775915/) | Carcinoma mortality HR 2.29; benign PHPT HR 1.22 |
| [42541837](https://pubmed.ncbi.nlm.nih.gov/42541837/) | Global PHPT incidence 3.5 to 26.9 and prevalence 4.2 to 245 per 100,000 |
| [42545318](https://pubmed.ncbi.nlm.nih.gov/42545318/) | Regional prevalence 73.4 per 100,000, 88.9% female |
| [42979060](https://pubmed.ncbi.nlm.nih.gov/42979060/) | Opportunistic CT Hounsfield units from sestamibi SPECT/CT for osteoporosis, AUROC 0.966 |
| [17509264](https://pubmed.ncbi.nlm.nih.gov/17509264/) | 98% cure and SF-36 improvement in octogenarians; 22% ectopic glands |
| [35586626](https://pubmed.ncbi.nlm.nih.gov/35586626/) | 107 PHPT patients by NGS; GCM2 c.1162A>G identified; 76.9% had a clinical red flag |
| [20058152](https://pubmed.ncbi.nlm.nih.gov/20058152/) | Only 1 of 21 young apparently sporadic cases had a MEN1 mutation; against routine testing |
| [42651765](https://pubmed.ncbi.nlm.nih.gov/42651765/) | CaSR and VDR immunohistochemistry do not track hypercalcaemia severity in 96 tumours |
| [42771820](https://pubmed.ncbi.nlm.nih.gov/42771820/) | Calcium > 2.60 mmol/L with phosphate < 1.46 mmol/L identifies parathyroid autonomy |
| [15608509](https://pubmed.ncbi.nlm.nih.gov/15608509/) | Shift of parathyroidectomy nursing care to the outpatient setting |
| [42265040](https://pubmed.ncbi.nlm.nih.gov/42265040/) | Cinacalcet normalises calcium without affecting tacrolimus levels |
| [37410092](https://pubmed.ncbi.nlm.nih.gov/37410092/) | No somatic GCM2 change in a MEN1-associated parathyroid carcinoma |
| [41909160](https://pubmed.ncbi.nlm.nih.gov/41909160/) | Single case of sustained remission and lesion regression on cinacalcet |

### Conflicting evidence

<i class="fa-solid fa-scale-balanced"></i> Two papers push against the central model and are retained rather than discarded.

The V382M allele was functionally neutral in DF-1 fibroblasts on expression level, transactivation, DNA binding and half-life, leading to the conclusion that "mutations in the transcription factor GCMB do not seem to play a major role in the pathogenesis of PHPT" ([PMID: 21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/)). That study predates the definition of the CCID and used a different cell line from the later work, so the discrepancy may be cell-context dependent. It remains unresolved.

The Keeshond mapping result ([PMID: 41134522](https://pubmed.ncbi.nlm.nih.gov/41134522/)) shows that a close phenocopy of human familial isolated hyperparathyroidism arises from SIRT6 rather than GCM2. This does not challenge the human genetics, and it removes the only available natural animal model from the GCM2 pathway.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The clinical evidence base is 18 carriers.** Every quoted effect size for GCM2-specific phenotype comes from one retrospective NIH cohort of 18 germline carriers ([PMID: 29108698](https://pubmed.ncbi.nlm.nih.gov/29108698/)), supplemented by 4 Chinese carriers ([PMID: 33471711](https://pubmed.ncbi.nlm.nih.gov/33471711/)). The 5 percent carcinoma figure is 1 patient. Confidence intervals around every percentage are wide, and the sample is drawn from a tertiary surgical referral centre, which inflates severity.

<i class="fa-solid fa-triangle-exclamation"></i> **The GCM2 target set in human chief cells is unknown.** No ChIP-seq, CUT&RUN or single-cell experiment has defined which genes GCM2 drives in a human parathyroid chief cell. Step 4 of the causal chain is therefore inferred from promoter biology rather than measured, and the claim that activating GCM2 raises PTH transcription is an assumption.

<i class="fa-solid fa-triangle-exclamation"></i> **No in vivo model of the gain-of-function allele produces a phenotype.** The Gcm2+/Y392S knock-in is normal on calcium, PTH, histology, proliferation and gland size ([PMID: 37885910](https://pubmed.ncbi.nlm.nih.gov/37885910/)). Step 5 of the chain is contradicted by the only experiment that tests it. No preclinical system supports testing a therapy.

<i class="fa-solid fa-triangle-exclamation"></i> **Penetrance estimates rest on population database comparisons, not prospective follow-up.** The 1.33 percent figure ([PMID: 34967908](https://pubmed.ncbi.nlm.nih.gov/34967908/)) is derived from allele frequency ratios, not from following carriers forward. No longitudinal cohort of GCM2 carriers exists, so age-specific penetrance is unknown.

<i class="fa-solid fa-triangle-exclamation"></i> **No epigenomic data of any kind.** ENCODE and Roadmap Epigenomics have no parathyroid sample, so methylation, histone modification and chromatin accessibility in this tissue are unmeasured.

<i class="fa-solid fa-triangle-exclamation"></i> **No quality-of-life, disability or survival data for the genotype.** No EQ-5D, SF-36, PROMIS or ICF measurement has been made in a GCM2 cohort. Survival figures are borrowed from primary hyperparathyroidism and parathyroid carcinoma at large.

<i class="fa-solid fa-triangle-exclamation"></i> **No prevalence estimate for the disease.** Orphanet lists the parent category without a GCM2-specific figure. The 1 to 5 per 100,000 range in this report is a derivation from three nested proportions and should be treated as an order-of-magnitude estimate.

<i class="fa-solid fa-triangle-exclamation"></i> **Treatment evidence is entirely extrapolated.** No interventional trial has enrolled GCM2 carriers. The surgical recommendation rests on analogy with MEN1-FIHP ([PMID: 16430712](https://pubmed.ncbi.nlm.nih.gov/16430712/)) and CDC73 kindreds ([PMID: 19169472](https://pubmed.ncbi.nlm.nih.gov/19169472/)) and on the 86 percent cure rate observed in carriers.

<i class="fa-solid fa-triangle-exclamation"></i> **No modifier gene is known.** With penetrance near 1 percent, the determinants of who among carriers develops disease are the most important unknown in this disease, and none has been identified.

<i class="fa-solid fa-triangle-exclamation"></i> **Two citation snippets recorded during the investigation failed verbatim validation** (PMID:29108698 in the HPO finding and PMID:14715818 in the causal-chain finding) because the recorded quotes were paraphrases. The underlying claims are supported by verbatim quotes used elsewhere in this report, and the numerical values are unaffected.

---

## Proposed follow-up experiments and actions

### <i class="fa-solid fa-flask"></i> 1. Define the human GCM2 target set in parathyroid tissue

The single most valuable missing experiment. Run CUT&RUN or ChIP-seq for GCM2 on fresh parathyroid adenoma and hyperplastic tissue from genotyped patients, paired with RNA-seq, comparing CCID-variant carriers against non-carriers. The direct test is whether PTH and CASR are direct GCM2 targets and whether variant carriers show higher occupancy or higher target expression. This converts step 4 of the causal chain from inferred to demonstrated, or refutes it. Tissue is available from routine parathyroidectomy, so the practical barrier is low.

### <i class="fa-solid fa-microscope"></i> 2. Age and stress the Gcm2+/Y392S mouse

The published cohort was analysed at a standard age under standard conditions. Three manipulations would test the three competing explanations for the negative result: age the mice to 18-24 months, place them on a chronic low-calcium or vitamin D-deficient diet to force sustained parathyroid drive, and generate homozygous Gcm2 Y392S/Y392S animals to raise allele dose. Reading out serum calcium, intact PTH, gland weight and Ki-67 would establish whether the mouse is truly resistant or simply never pushed.

### <i class="fa-solid fa-chart-line"></i> 3. Measure age-specific penetrance prospectively

Recruit carriers of p.Tyr394Ser identified through biobank sequencing (UK Biobank, All of Us, the Ashkenazi-enriched cohorts) and measure serum calcium and intact PTH by decade. Current penetrance estimates come from allele frequency ratios. A direct measurement would give the age-specific figure that genetic counselling needs and would tell whether the 1.33 percent lifetime figure is really a 10 percent figure after age 70.

### <i class="fa-solid fa-dna"></i> 4. Search for modifiers in discordant carriers

Within kindreds that contain both affected and unaffected adult carriers, run whole genome sequencing and compare. Candidate-first analysis of CASR, VDR, KLOTHO, CCND1 and CDKN1B is cheaper and should be done at the same time. With penetrance near 1 percent, the modifier effect sizes should be large enough to detect in modest numbers of discordant pairs.

### <i class="fa-solid fa-vial"></i> 5. Re-test p.Val382Met in a parathyroid-relevant cell context

The DF-1 fibroblast result was negative on every axis ([PMID: 21642377](https://pubmed.ncbi.nlm.nih.gov/21642377/)), while the clustering statistic and the cohort enrichment place V382M with the activating alleles. Repeat the transactivation, DNA binding and protein half-life measurements in a parathyroid-relevant chromatin context, ideally an iPSC-derived parathyroid lineage cell even at the primordium stage ([PMID: 42505362](https://pubmed.ncbi.nlm.nih.gov/42505362/)). A negative result in the right cell type would reclassify V382M; a positive result would resolve the one direct conflict in the evidence base.

### <i class="fa-solid fa-pills"></i> 6. Test evocalcet against four-gland hyperplasia in a GCM2 context

Evocalcet lowers the PTH-calcium set point and suppresses BrdU incorporation in parathyroid cells of the cyclin D1 PC mouse ([PMID: 41701341](https://pubmed.ncbi.nlm.nih.gov/41701341/)). If an aged or diet-stressed Gcm2 Y392S model can be made to show a phenotype, calcimimetic suppression of four-gland growth is the first therapeutic question to ask, because a drug that prevents gland growth would change this disease from a surgical to a medical one.

### <i class="fa-solid fa-table"></i> 7. Curate the HPO and ClinVar entries

Two concrete database actions. Submit the 12 missing HPO terms for OMIM:617343 with frequency qualifiers, starting with HP:0008205 parathyroid hyperplasia at 78 percent and HP:0003165 elevated circulating PTH, and add a frequency qualifier to HP:0006780 parathyroid carcinoma so phenotype-matching tools stop weighting a 5 percent feature equally with a universal one. Separately, propose a ClinGen variant curation expert panel specification for GCM2 that uses domain position as a direction-of-effect criterion, so CCID missense variants can be evaluated against hyperparathyroidism and truncating variants against hypoparathyroidism rather than both being tagged to both.

### <i class="fa-solid fa-heart-pulse"></i> 8. Build a GCM2 carrier registry with surgical outcomes

Eighteen carriers is the entire clinical evidence base. A multicentre registry capturing genotype, number of glands removed, operative approach, intraoperative PTH, cure, recurrence, carcinoma and bone and renal outcomes would let the surgical recommendation move from analogy to evidence within a few years, and would supply the first quality-of-life data for this genotype.

---

## Conclusion of the evidence

GCM2-related familial isolated hyperparathyroidism is a disease of a transcription-factor brake. Four of six reported disease alleles sit in a 17-residue inhibitory motif that is 3.4 percent of the protein (one-sided exact binomial p = 1.81e-5, 19.8-fold), losing the brake raises transactivation, and because GCM2 is active only in parathyroid chief cells, the resulting disease is confined to that one cell type across all four glands. The clinical consequence is measurable and surgical: 78 percent multigland disease against 14.3 percent, PTH 239 against 136 pg/mL, carcinoma 5 percent against 0 percent, cure 86 percent against 99 percent. The genetic consequence is that these are common, weakly penetrant risk alleles, with p.Tyr394Ser carried by about 1 in 39 Ashkenazi Jews at a penetrance of 1.33 percent, which is why ClinVar classifies none of them as Pathogenic. The mechanistic gap is at steps 4 and 5: no experiment has defined the human GCM2 target set, and the mouse built to test the gain-of-function step is phenotypically silent.


## Artifacts

- [OpenScientist final report](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist gcm2 clinvar](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_clinvar.csv)
- [OpenScientist gcm2 gnomad v4](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_gnomad_v4.csv)
- [OpenScientist gcm2 pop af](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_gcm2_pop_af.csv)
- [OpenScientist plot 1](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](GCM2-Related_Familial_Isolated_Hyperparathyroidism-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 58 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 52 |
| Quoted claims found in source | 49 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 58 |
| On topic | 34 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15657585` *(abstract only)*: "the level of GCMB mRNA expression was down-regulated with lower extracellular CaCl2 concentration (P < .005)"
  - closest text in source: "The level of GCMB mRNA expression was down-regulated with lower extracellular CaCl 2 concentration ( P < .005)"
- `PMID:25249461` *(abstract only)*: "expression of parathyroid marker Gcm2 was initiated but was quickly downregulated and differentiation failed"
  - closest text in source: "Expression of the parathyroid marker Gcm2 was initiated but was quickly downregulated and differentiation failed; by contrast, thymus markers were delayed but achieved normal levels, concurrent with complete loss through apoptosis"
- `PMID:15657585` *(abstract only)*: "down-regulated with lower extracellular CaCl2 concentration (P < .005)"
  - closest text in source: "The level of GCMB mRNA expression was down-regulated with lower extracellular CaCl 2 concentration ( P < .005)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Terms whose name was checked | 36 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0024570` (2 mentions) - the report calls it "MONDO"; MONDO calls it **hyperparathyroidism 4**
- `MEDGEN:1386327` (1 mention) - the report calls it "MedGen"; MEDGEN calls it **Acute abdomen**
- `NCIT:C94830` (2 mentions) - the report calls it "NCIT"; NCIT calls it **Hereditary Isolated Hyperparathyroidism**
- `HP:0008205` (4 mentions) - the report calls it "Parathyroid hyperplasia (multigland disease)"; HP calls it **Insulin-dependent but ketosis-resistant diabetes**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C217307` (2 mentions) - the report calls it "NCIT (gene allele)"; NCIT calls it **GCM2 wt Allele**
- `HP:0000787` (2 mentions) - the report calls it "Nephrolithiasis"; HP calls it **Kidney stone**, and lists "Nephrolithiasis" among its other names
- `HP:0003165` (3 mentions) - the report calls it "Elevated circulating parathyroid hormone"; HP calls it **Elevated circulating parathyroid hormone level**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORDO:99879` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `NCBIGene`, `MGI`.