---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T02:38:03.208942'
end_time: '2026-12-05T03:27:19.187812'
duration_seconds: 2955.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 1C
  mondo_id: MONDO:0030847
  category: Mendelian
  causal_genes: MYL11
  omim_id: OMIM:619110
  synonyms: DA1C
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
provider_job_id: 06895e9a-3005-41ad-954f-69468fd8f44a
provider_job_url: https://www.openscientist.io/job/06895e9a-3005-41ad-954f-69468fd8f44a
run_metadata:
  job_id: 06895e9a-3005-41ad-954f-69468fd8f44a
citation_count: 36
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 36
  on_topic: 9
  off_topic: 3
  off_topic_references:
  - PMID:6091059
  - PMID:17897319
  - PMID:38975297
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 123
  verified: 118
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 82
  labels_matching: 59
  labels_mismatched: 11
  mislabelled_terms:
  - term_id: MONDO:0030847
    reported_labels:
    - all tagged MONDO:equivalentTo except GARD
    - MONDO
    ontology_label: arthrogryposis, distal, type 1C
  - term_id: DOID:0112190
    reported_labels:
    - DOID
    ontology_label: distal arthrogryposis type 1C
  - term_id: UBERON:0002240
    reported_labels:
    - Vertebral column
    ontology_label: spinal cord
  - term_id: UBERON:0000473
    reported_labels:
    - Testis and inguinal canal
    ontology_label: testis
  - term_id: NCIT:C15271
    reported_labels:
    - Gene therapy
    ontology_label: Liver Transplantation
  - term_id: NCIT:C142727
    reported_labels:
    - Gene editing
    ontology_label: Tabulation Dataset
  - term_id: NCIT:C1455
    reported_labels:
    - RNA therapy, ASO, siRNA
    ontology_label: Conjugate Vaccine
  - term_id: NCIT:C92720
    reported_labels:
    - Serial casting for recurrence
    ontology_label: Pregnancy Finding
  - term_id: NCIT:C51692
    reported_labels:
    - Talectomy
    ontology_label: Skin Biopsy
  - term_id: NCIT:C51746
    reported_labels:
    - Open reduction for hip dislocation
    ontology_label: Excision of Uvula
  - term_id: NCIT:C51757
    reported_labels:
    - Orchidopexy
    ontology_label: Excision of Soft Tissue
  labels_variant: 12
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_clinvar_myl11.csv
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_clinvar_myl11.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist clinvar myl11
- filename: provenance_hpo_da1c.csv
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_hpo_da1c.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist hpo da1c
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 1C
- **MONDO ID:** MONDO:0030847 (if available)
- **Causal gene(s):** MYL11
- **OMIM:** OMIM:619110
- **Synonyms:** DA1C
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 1C** covering all of the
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

# Distal arthrogryposis type 1C (MONDO:0030847, OMIM:619110): a MYL11 disease knowledge base entry

## Summary

Distal arthrogryposis type 1C (DA1C) is a congenital, non-progressive joint contracture syndrome caused by missense variants in **MYL11** (HGNC:29824, NCBI Gene 29895, Ensembl ENSG00000180209, UniProt Q96A32), the gene formerly symbolised **MYLPF**, which encodes the phosphorylatable regulatory light chain of fast-twitch (type II) skeletal muscle myosin. The disease was defined by Chong et al. in 2020 ([PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)) in ten persons from six consanguineous families plus two dominant kindreds. MYL11 sits at 16p11.2 (chr16:30,370,934-30,377,991, GRCh38) and encodes a 169-amino-acid EF-hand protein. DA1C is distinct from the other numbered distal arthrogryposes: DA1A is TNNI2, DA1B is MYBPC1, DA2A and DA2B are MYH3, TNNT3 and TPM2, DA3 and DA5 are PIEZO2, DA5D is ECEL1. Only the MONDO and OMIM identifiers, not the serial number in the name, point to MYL11.

Four pathogenic or likely pathogenic alleles are known, and they split cleanly by inheritance mode and by position in the folded protein. The two recessive alleles, c.469T>C p.(Cys157Arg) and c.470G>T p.(Cys157Phe), alter the single most buried residue in MYL11 (relative solvent accessibility 0.0%, 99th-percentile local packing on the AlphaFold model AF-Q96A32-F1), inserting 65 to 81 cubic angstroms of extra side-chain volume into a core with no solvent access. These act as fold-destabilising hypomorphs, which is why one wild-type copy is sufficient and the phenotype is recessive. The two dominant alleles, c.98C>T p.(Ala33Val) and c.487G>A p.(Gly163Ser), sit at partly exposed surface positions (RSA 31.5% and 29.1%) that the published homology models place at the myosin heavy chain interface. They act as dominant negatives, which is required because MYL11 haploinsufficiency is demonstrably tolerated: gnomAD gives pLI 0.18 and LOEUF 0.741 with 49 distinct pLoF alleles including a frameshift homozygote, and heterozygous Mylpf-null mice have histologically normal muscle ([PMID: 17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/)).

The clinical picture is a hand-and-foot-predominant congenital contracture syndrome. Across the 32 HPO terms annotated to OMIM:619110, camptodactyly of finger reaches 14/15 (93%), wrist flexion contracture 11/15 (73%), narrow mouth 10/15 (67%), talipes equinovarus 9/16 (56%), short stature 5/10 (50%), with proximal joints involved in a third to a half and orofacial clefting in about 14%. Congenital onset is 10/10. Heart, brain and smooth muscle are spared, which follows from the expression boundary of the gene: MYL11 runs at 2,511 TPM in GTEx skeletal muscle against a median of 0.49 TPM across the other 53 tissues and 0.29 TPM in left ventricle. There is no disease-modifying therapy, no gene-stratified trial, and no Orphanet or ICD code specific to DA1C. The recessive form depends almost entirely on consanguinity: a combined carrier frequency of 1 in 10,480 predicts one affected birth in 439,282,403 for unrelated parents against 1 in 335,105 for first cousins, a 1,311-fold difference.

---

## 1. Disease information

**What it is.** DA1C is one of the distal arthrogryposis syndromes, a group defined by congenital contractures of two or more body areas with distal predominance and without a primary neurological cause. DA1C is the MYL11-associated member of the group, characterised by camptodactyly, wrist and foot contractures, a narrow mouth, scoliosis and short stature, present at birth and non-progressive. Chong et al. described it as a segmental amyoplasia, meaning absence or hypoplasia of specific muscle groups rather than a generalised myopathy.

**Identifiers.** Retrieved from EBI OLS4 for MONDO:0030847 (all tagged MONDO:equivalentTo except GARD).

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | MONDO:0030847 | primary term, sole synonym "DA1C" |
| OMIM (phenotype) | 619110 | Arthrogryposis, distal, type 1C |
| OMIM (gene) | 609115 | MYL11 / MYLPF |
| DOID | DOID:0112190 | |
| UMLS | C5436834 | |
| MedGen | 1722257 | |
| GARD | 0016421 | |
| MalaCards | card present | |
| Orphanet | <i class="fa-triangle-exclamation"></i> none | captured under ORPHA:1143 distal arthrogryposis |
| ICD-10 | <i class="fa-triangle-exclamation"></i> none | parent Q74.3 arthrogryposis multiplex congenita |
| ICD-11 | <i class="fa-triangle-exclamation"></i> none | parent LB90.0 |
| MeSH | <i class="fa-triangle-exclamation"></i> none | parent D001176 Arthrogryposis |
| SNOMED CT | <i class="fa-triangle-exclamation"></i> none | |
| HGNC | HGNC:29824 (MYL11) | previous symbol MYLPF |
| RefSeq transcript | NM_013292.5 | |
| UniProt | Q96A32 | Myosin regulatory light chain 11, 169 aa |

**Synonyms.** DA1C; arthrogryposis, distal, type 1C; MYL11-related distal arthrogryposis; MYLPF-related distal arthrogryposis. "Segmental amyoplasia" is used in the original description but is a mechanistic descriptor, not a formal synonym.

**Source of information.** Every clinical statement in this report derives from aggregated disease-level resources (OMIM, HPO, ClinVar, gnomAD, GTEx, Alliance of Genome Resources) and from published case series. No EHR or individual patient record data was available. The entire human phenotype evidence base rests on two publications describing at most 16 patients.

---

## 2. Etiology

**Primary cause.** Germline missense variants in MYL11. DA1C is a monogenic Mendelian disease with no infectious, toxic or multifactorial contribution. Two inheritance modes operate through different allele classes, set out in section 4.

**Genetic risk factors.** The causal alleles are the only genetic risk factors identified. No susceptibility locus, GWAS signal or modifier gene has been reported for DA1C. The GWAS Catalog holds no entry for MYL11 in any arthrogryposis trait. The strongest demographic genetic risk factor is ancestry acting through the two founder alleles: p.Cys157Arg appears only in South Asian samples in gnomAD, p.Cys157Phe is European-weighted (section 9).

**Environmental risk factors.** <i class="fa-circle-xmark"></i> None identified. CTD holds no chemical-disease association for MYL11 or for DA1C. Fetal akinesia from external causes (maternal myasthenia gravis, oligohydramnios, uterine constraint, and in cattle and sheep plant teratogens and Akabane or Schmallenberg virus) produces phenocopies of arthrogryposis but has no demonstrated interaction with MYL11 genotype. Parental age, sex and occupational exposure have no reported effect.

**The one environmental factor that matters is social.** Consanguinity determines recessive DA1C incidence. The quantitative argument is in section 9: the gap between outbred and first-cousin expectation is three orders of magnitude, which makes cousin marriage close to a precondition for the biallelic form. Every reported biallelic family is consanguineous, including the most recent Indian case ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)): "We evaluated a 3-year-old boy from a consanguineous family presenting with features of distal arthrogryposis."

**Protective factors.** <i class="fa-circle-xmark"></i> No genetic or environmental protective factor is known. No modifier allele has been tested. The slow-twitch compensation seen in zebrafish, where "Slow-twitch muscle is spared, becoming larger and more active in the mutants" ([PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/)), is the only candidate protective mechanism, and it has not been studied in humans. The paralogous MYL12A and MYL12B and the cardiac MYL2 are not expressed at useful levels in fast-twitch fibres and are unlikely to substitute.

**Gene-environment interactions.** <i class="fa-circle-xmark"></i> None demonstrated. The only interaction with evidential support is genotype by mating structure: allele frequency times inbreeding coefficient sets the biallelic birth rate.

---

## 3. Phenotypes

All 32 HPO annotations for OMIM:619110 trace to [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/). Denominators of 5 to 16 are the complete published patient count, so Wilson 95% confidence intervals are wide and every percentage is provisional.

{{figure:plot_2.png|caption=Full HPO phenotype frequency profile for DA1C with Wilson 95% confidence intervals. Distal joints are affected in most patients, proximal joints in a third to a half. Denominators never exceed 16.}}

### Contractures and skeletal phenotypes

| HPO term | Label | Count | Frequency | Type |
|---|---|---|---|---|
| HP:0003577 | Congenital onset | 10/10 | 100% | onset |
| HP:0100490 | Camptodactyly of finger | 14/15 | 93% | physical manifestation |
| HP:0001239 | Wrist flexion contracture | 11/15 | 73% | physical manifestation |
| HP:0000160 | Narrow mouth | 10/15 | 67% | physical manifestation |
| HP:0001762 | Talipes equinovarus | 9/16 | 56% | physical manifestation |
| HP:0001838 | Rocker bottom foot | 5/10 | 50% | physical manifestation |
| HP:0004322 | Short stature | 5/10 | 50% | growth |
| HP:0000466 | Limited neck range of motion | 4/9 | 44% | clinical sign |
| HP:0003273 | Hip contracture | 6/15 | 40% | physical manifestation |
| HP:0006380 | Knee flexion contracture | 6/15 | 40% | physical manifestation |
| HP:0002650 | Scoliosis | 6/15 | 40% | physical manifestation |
| HP:0002987 | Elbow flexion contracture | 4/12 | 33% | physical manifestation |
| HP:0033357 | Limited head rotation | 4/15 | 27% | clinical sign |
| HP:0004325 | Decreased body weight | 3/14 | 21% | growth |
| HP:0000470 | Short neck | 2/10 | 20% | physical manifestation |
| HP:0001836 | Camptodactyly of toe | 2/13 | 15% | physical manifestation |
| HP:0003044 | Shoulder flexion contracture | 2/15 | 13% | physical manifestation |
| HP:0006070 | Metacarpophalangeal joint contracture | 2/15 | 13% | physical manifestation |
| HP:0001181 | Adducted thumb | 2/15 | 13% | physical manifestation |
| HP:0004209 | Clinodactyly of the 5th finger | 1/15 | 7% | physical manifestation |

### Craniofacial and other phenotypes

| HPO term | Label | Count | Frequency |
|---|---|---|---|
| HP:0000028 | Cryptorchidism | 3/5 males | 60% |
| HP:0000233 | Thin vermilion border | 2/8 | 25% |
| HP:0000175 | Cleft palate | 2/14 | 14% |
| HP:0410030 | Cleft lip | 2/14 | 14% |
| HP:0000205 | Pursed lips | 2/15 | 13% |
| HP:0000218 | High palate | 2/15 | 13% |
| HP:0000278 | Retrognathia | 2/15 | 13% |
| HP:0000193 | Bifid uvula | 1/8 | 13% |
| HP:0010880 | Increased nuchal translucency | 1/10 | 10% |
| HP:0000581 | Blepharophimosis | 1/15 | 7% |

Inheritance annotations list both HP:0000006 (autosomal dominant) and HP:0000007 (autosomal recessive).

### Additional features from the 2026 case report

[PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/) extends the spectrum in a homozygous c.470G>T boy: "He had distal joint contractures, camptodactyly, cutaneous syndactyly of the second and third toes, absent distal interphalangeal creases, left-sided inguinal hernia, facial dysmorphism, and short stature." The candidate additional terms are HP:0001159 syndactyly, abnormal finger flexion creases, HP:0000023 inguinal hernia, and HP:0001007 hirsutism.

### Phenotype characteristics

**Onset** is congenital in every case (HP:0003577, 10/10). The single report of increased nuchal translucency places the start of reduced fetal movement in the first trimester, which fits a muscle protein expressed from early myogenesis.

**Severity** is moderate and variable. No DA1C patient has required ventilation, and no death attributable to DA1C has been reported, which separates DA1C from the lethal fetal akinesia end of the arthrogryposis spectrum ([PMID: 38278647](https://pubmed.ncbi.nlm.nih.gov/38278647/)) and from the mouse null, which dies at birth.

**Progression** is static for the primary contractures. The phenotype is set in utero and does not worsen as a disease process. Scoliosis and acquired joint stiffness can progress with growth, and the 2026 report is titled *Phenotypic Evolution in a Boy with MYL11-Related Distal Arthrogryposis Type 1C*, indicating that the visible phenotype changes with age even when the underlying muscle defect is static.

**Quality of life.** <i class="fa-triangle-exclamation"></i> No DA1C-specific EQ-5D, SF-36 or PROMIS data exist. Class-level data from arthrogryposis multiplex congenita apply: in 256 children, the distal arthrogryposis subtype had better functional mobility than amyoplasia and CNS/syndromic AMC ([PMID: 41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/)), and each additional perinatal contracture cut the WeeFIM score by 3.1%. Per-phenotype impact can be assigned qualitatively: camptodactyly and wrist flexion contracture limit grip, writing and self-care; talipes equinovarus and rocker bottom foot limit ambulation and footwear; narrow mouth and cleft palate affect feeding and speech; scoliosis affects sitting balance and, if severe, pulmonary function.

---

## 4. Genetic and molecular information

### Causal gene

**MYL11** (HGNC:29824, previous symbol MYLPF; gene OMIM 609115; NCBI Gene 29895; Ensembl ENSG00000180209; transcript ENST00000322861 / NM_013292.5; UniProt Q96A32). Located at 16p11.2, chr16:30,370,934-30,377,991 (GRCh38). The protein is 169 amino acids with EF-hand lobes, phosphorylated at Ser15 by myosin light chain kinase, and binds the myosin heavy chain lever arm in fast-twitch fibres.

### Pathogenic variants

ClinVar (queried 2026-12-05, 64 records for MYL11/MYLPF) contains exactly four SNVs classified Pathogenic or Likely pathogenic with a MYL11-specific disease assertion. The remaining 60 records are 39 VUS SNVs, 1 likely benign SNV, and 24 large 16p11.2 or 16p copy-number events whose pathogenicity belongs to the contiguous-gene interval, not to MYL11.

| cDNA (NM_013292.5) | Protein | ClinVar class | Inheritance | Domain | RSA | gnomAD v4.1 AC | ACMG note |
|---|---|---|---|---|---|---|---|
| c.98C>T | p.(Ala33Val) | Pathogenic / Likely pathogenic | autosomal dominant | EF-hand 1 (res 25-60) | 31.5% | 0 | PM2 applies |
| c.469T>C | p.(Cys157Arg) | Pathogenic / Likely pathogenic | autosomal recessive | EF-hand 3 (res 131-166) | 0.0% | 12, all South Asian | PM2 not applicable |
| c.470G>T | p.(Cys157Phe) | Pathogenic / Likely pathogenic | autosomal recessive | EF-hand 3 | 0.0% | 63 exome + 2 genome | PM2 not applicable |
| c.487G>A | p.(Gly163Ser) | Likely pathogenic | autosomal dominant | EF-hand 3 | 29.1% | 0 | PM2 applies |

All four are missense and germline. <i class="fa-circle-xmark"></i> No truncating, splice-site or structural variant has ever been asserted pathogenic for DA1C. There is no somatic component; COSMIC holds no recurrent MYL11 driver.

{{figure:plot_1.png|caption=Variant map of MYL11 showing the four pathogenic alleles on the 169-residue protein, their gnomAD population allele frequencies, gene-level constraint metrics, and the consanguinity-adjusted expected homozygote frequency.}}

### Functional consequences

The mechanism splits by inheritance mode, as proposed in the original paper and quantified here by structural computation. Chong et al. state: "Mylpf protein models suggest that the residues associated with dominant DA interact with myosin whereas the residues altered in families with recessive DA only indirectly impair this interaction" ([PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)).

- **Cys157Arg and Cys157Phe: hypomorphic loss of function through fold destabilisation.** Cys157 is the most buried and most tightly packed residue in the protein. Substituting arginine (+65 Å³) or phenylalanine (+81 Å³) into a zero-accessibility core is a classic destabilising change. A light chain that folds poorly or is degraded gives reduced functional protein, one wild-type copy suffices, and the phenotype is recessive.
- **Ala33Val and Gly163Ser: dominant negative.** Both are surface residues. The mutant chain still folds, is still loaded onto the myosin heavy chain, and perturbs the lever arm. Gly163 carries an extra liability, because glycine at a partly exposed position often occupies a backbone conformation forbidden to any side chain, so Gly163Ser may also distort the loop.

Haploinsufficiency is excluded by three independent lines (section 6).

### Modifier genes, epigenetics, chromosomal abnormalities

<i class="fa-circle-xmark"></i> No modifier gene is known for DA1C. No DNA methylation, histone modification or chromatin study of DA1C patient muscle exists. A goat study reports that H3K27 lactylation represses RAP2C and upregulates MYLPF to promote glycolytic myofibre specification ([PMID: 42035639](https://pubmed.ncbi.nlm.nih.gov/42035639/)), which identifies an epigenetic input to MYLPF expression in a livestock species with no demonstrated relevance to human disease. MuRF1, MuRF2 and MuRF3 all directly ubiquitylate MYLPF in vitro ([PMID: 38283190](https://pubmed.ncbi.nlm.nih.gov/38283190/)), identifying a degradation route that could matter for destabilised Cys157 protein, as an untested hypothesis.

Chromosomal abnormalities involving MYL11 are the 16p11.2 microdeletions (for example GRCh37 chr16:29,974,415-30,596,982), classified in ClinVar as 16p11.2 microdeletion syndrome. These deletions span MYL11 and do not produce arthrogryposis, which is direct human evidence against haploinsufficiency.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> **Not applicable.** DA1C is a purely Mendelian disease with no environmental, lifestyle or infectious contribution.

- **Toxins, radiation, pollution, occupational exposure:** no CTD chemical-gene-disease association for MYL11 or DA1C. In vitro, EPA and DHA at 50 µM downregulate Mylpf and other muscle genes and suppress C2C12 myoblast differentiation ([PMID: 30669396](https://pubmed.ncbi.nlm.nih.gov/30669396/)). CHEBI:28364 (eicosapentaenoic acid) and CHEBI:28125 (docosahexaenoic acid) are the relevant chemical entities. This is a cell-line observation with no bearing on human disease risk.
- **Lifestyle factors:** none. Smoking, alcohol, diet and exercise have no reported effect on DA1C risk or severity.
- **Infectious agents:** none for DA1C. Viral causes of arthrogryposis in other species (Akabane virus, Schmallenberg virus in cattle and sheep) produce phenocopies through fetal motor neuron damage and are a differential rather than a cause.
- **CHEBI terms relevant to the pathophysiology:** CHEBI:29108 calcium(2+) (EF-hand ligand), CHEBI:30616 ATP, CHEBI:43474 hydrogenphosphate (Ser15 phosphorylation).

---

## 6. Mechanism and pathophysiology

### Causal chain

Each step names what it causes next. Labels mark whether the step is demonstrated in humans, demonstrated in a model organism, shown in vitro, computed, or inferred.

1. A germline missense variant arises in **MYL11** (HGNC:29824) on 16p11.2 and is transmitted biallelically (p.Cys157Arg, p.Cys157Phe) or monoallelically (p.Ala33Val, p.Gly163Ser). *(Demonstrated, human clinical, [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/))*

**Branch A: the recessive, fold-destabilising path**

2A. Homozygous substitution of Cys157, the most buried residue in MYL11 (relative solvent accessibility 0.0%, local packing at the 99th percentile), inserts a 65 Å³ arginine or an 81 Å³ phenylalanine side chain into a core with no solvent access, which **leads to** reduced thermodynamic stability of the folded light chain. *(Computational, AlphaFold AF-Q96A32-F1 with Shrake-Rupley SASA; the structural prediction matches the published homology-model inference in [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/))*

3A. Reduced stability **results in** misfolding and accelerated turnover of the mutant light chain, plausibly through the MuRF1/MuRF2/MuRF3 ubiquitylation route that acts on MYLPF in vitro, which **leads to** a reduced pool of functional regulatory light chain available for thick filament assembly. *(Inferred; the E3 ligase activity on MYLPF is demonstrated in vitro, [PMID: 38283190](https://pubmed.ncbi.nlm.nih.gov/38283190/), its operation on Cys157 mutants is untested)*

4A. A reduced functional light chain pool **results in** hypomorphic, dose-dependent loss of function, which is recessive because one wild-type allele supplies enough protein. The dosage relationship is demonstrated in zebrafish: "Fast-twitch myofibril width is restored in the mylpfa -/- mutant by transgenic expression of mylpfa-GFP, mylpfb-GFP, and by human MYLPF-GFP to a degree corresponding linearly with GFP brightness" *(Demonstrated, model organism, [PMID: 39345555](https://pubmed.ncbi.nlm.nih.gov/39345555/))*

**Branch B: the dominant, interface-poisoning path**

2B. Heterozygous substitution at the solvent-exposed residues Ala33 (RSA 31.5%) or Gly163 (RSA 29.1%) leaves the light chain folded and competent to assemble, which **leads to** incorporation of mutant protein into the myosin thick filament alongside wild-type protein. *(Inferred from the surface positions, computational; the interface location is the published modelling conclusion, [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/))*

3B. The mutant light chain at the myosin heavy chain interface **results in** impaired mechanical coupling of the lever arm, poisoning the mixed filament, which is dominant-negative. The functional counterpart is the failure of a DA-causing MYLPF variant to rescue: "The mylpfa-/- defects can be rescued by Mylpfa-GFP, Mylpfb-GFP, and by human MYLPF-GFP with equivalent efficiency, but not by a MYLPF protein variant that causes Distal Arthrogryposis" *(Demonstrated, model organism, [PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/))*

3B'. The alternative, haploinsufficiency, is excluded, because loss of one copy **does not lead to** disease. Heterozygous null mice are normal: "Heterozygotes containing an intronic neo cassette (RLC-/+) had approximately one-half of the amount of the RLC-f mRNA compared to wild-type (WT) mice but their muscles were histologically normal in both adults and neonates" *(Demonstrated, model organism, [PMID: 17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/); supported in humans by pLI 0.18, LOEUF 0.741, 49 pLoF alleles with one homozygote, and by non-arthrogrypotic 16p11.2 deletion carriers)*

**Branches converge**

4. Either reduced light chain supply (Branch A) or poisoned filaments (Branch B) **results in** defective myosin filament assembly and reduced actin-myosin filament sliding in fast-twitch fibres (GO:0033275 actin-myosin filament sliding, GO:0005859 muscle myosin complex, GO:0032982 myosin filament, GO:0030017 sarcomere). *(Demonstrated, model organism; zebrafish mylpfa mutants show decreased skeletal muscle contraction efficacy and decreased trunk contractility)*

5. Reduced sliding **leads to** reduced contractile force and, in the more severely affected muscles, fast-twitch myofibre degeneration with irregular fibre shape and reduced myotome height. Slow-twitch fibres are spared and compensate: "Slow-twitch muscle is spared, becoming larger and more active in the mutants" *(Demonstrated, model organism, [PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/))*

6. Loss of fast-twitch force in selected muscle groups **results in** segmental muscle hypoplasia or absence (segmental amyoplasia), which is severe enough in the complete-loss mouse to remove skeletal muscle altogether: "These RLC-f null mice died immediately after birth, presumably due to respiratory failure since their diaphragms lacked skeletal muscle" *(Demonstrated, model organism, [PMID: 17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/))*

7. Weak or absent muscle around developing joints **leads to** reduced fetal movement in the affected segments, beginning early enough in gestation to raise nuchal translucency in at least one patient (HP:0010880, 1/10). *(Inferred in humans from the clinical phenotype; demonstrated as pectoral fin paralysis and reduced startle response in zebrafish)*

8. Reduced fetal movement **results in** failure of normal joint cavitation and periarticular soft tissue modelling, because joint development requires mechanical loading. *(Inferred; this is the standard pathophysiology of the arthrogryposis group rather than a MYL11-specific demonstration)*

9. Failed joint modelling **leads to** fixed congenital contractures, distributed according to which muscles depend most on fast-twitch MYL11: fingers (93%), wrists (73%), feet (56%), with proximal joints involved less often (13% to 40%). *(Demonstrated, human clinical, [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/))*

10. Involvement of the fast-twitch facial muscles of expression **leads to** narrow mouth (67%), pursed lips, thin vermilion border, and in a minority cleft palate and cleft lip (14% each), because palatal shelf elevation and fusion depend on orofacial movement. *(Inferred from the phenotype distribution and the fast-twitch character of facial muscle)*

11. Axial muscle imbalance during growth **results in** scoliosis (40%) and limited neck movement (44%), and the overall growth deficit **results in** short stature (50%) and decreased body weight (21%). *(Demonstrated, human clinical)*

12. The chain terminates at skeletal muscle, with heart, brain and smooth muscle spared, because MYL11 is transcribed at 2,511 TPM in skeletal muscle against 0.29 TPM in left ventricle and a median of 0.49 TPM elsewhere, and because "The lack of skeletal muscle formation in the null mice did not affect the development of other organs including the heart." *(Demonstrated, human expression data plus model organism, [PMID: 17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/))*

```dot
digraph DA1C {
  rankdir=LR;
  "MYL11 missense\nvariant" -> "Biallelic Cys157Arg\nor Cys157Phe";
  "MYL11 missense\nvariant" -> "Heterozygous Ala33Val\nor Gly163Ser";

  "Biallelic Cys157Arg\nor Cys157Phe" -> "Buried core destabilised\nRSA 0.0%, +65 to +81 A^3";
  "Buried core destabilised\nRSA 0.0%, +65 to +81 A^3" -> "Misfolding and\naccelerated turnover" [style=dashed];
  "Misfolding and\naccelerated turnover" -> "Reduced functional\nlight chain pool";
  "Reduced functional\nlight chain pool" -> "Defective myosin filament\nassembly and sliding";

  "Heterozygous Ala33Val\nor Gly163Ser" -> "Folded mutant chain\nat myosin interface";
  "Folded mutant chain\nat myosin interface" -> "Poisoned lever arm\n(dominant negative)";
  "Poisoned lever arm\n(dominant negative)" -> "Defective myosin filament\nassembly and sliding";

  "Haploinsufficiency\npLI 0.18, Mylpf+/- normal" -> "Defective myosin filament\nassembly and sliding" [style=dashed, label="excluded"];

  "Defective myosin filament\nassembly and sliding" -> "Fast-twitch force loss\nslow fibres spared";
  "Fast-twitch force loss\nslow fibres spared" -> "Segmental amyoplasia";
  "Segmental amyoplasia" -> "Reduced fetal movement";
  "Reduced fetal movement" -> "Failed joint cavitation\nand modelling" [style=dashed];
  "Failed joint cavitation\nand modelling" -> "Camptodactyly 93%\nWrist contracture 73%";
  "Failed joint cavitation\nand modelling" -> "Talipes equinovarus 56%\nRocker bottom foot 50%";
  "Reduced fetal movement" -> "Narrow mouth 67%\nCleft palate 14%" [style=dashed];
  "Segmental amyoplasia" -> "Scoliosis 40%\nShort stature 50%";
  "MYL11 2511 TPM muscle\n0.29 TPM heart" -> "Heart, brain, smooth muscle\nspared";
}
```

### Molecular pathways and cellular processes

The affected process is the sarcomeric contractile cycle, not a signalling cascade. No Wnt, MAPK, mTOR or PI3K-AKT involvement has been shown. KEGG and Reactome place MYL11 in muscle contraction modules by paralogy; the directly annotated GO biological processes for Q96A32 (QuickGO) are GO:0006936 muscle contraction (IMP, [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)), GO:0007519 skeletal muscle tissue development (ISS/IBA/IEA), GO:0033275 actin-myosin filament sliding (ISS), GO:0060415 muscle tissue morphogenesis (ISS). Molecular functions: GO:0008307 structural constituent of muscle (TAS, [PMID: 6091059](https://pubmed.ncbi.nlm.nih.gov/6091059/)), GO:0005509 calcium ion binding, GO:0005515 protein binding (IPI, [PMID: 32814053](https://pubmed.ncbi.nlm.nih.gov/32814053/)).

The upstream regulatory input is MLCK (MYLK2) phosphorylation of Ser15, which modulates contractile sensitivity. <i class="fa-circle-xmark"></i> Ser15 itself is not mutated in any DA1C allele, so dysregulated phosphorylation is not the initiating lesion. The computed RSA at Ser15 is 41.4% in a low-confidence disordered N-terminal segment (pLDDT 50), consistent with an accessible, flexible phosphosite.

**Cellular processes:** myofibril assembly, sarcomere growth, fast-twitch myofibre degeneration. [PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/) is titled *Myosin light chain proteins cooperatively promote sarcomere growth in fast-twitch muscle* and documents that mylpfa mutant fast muscle cells degenerate and become irregularly shaped.

**Not involved:** apoptosis as a primary mechanism, autophagy, cell cycle, inflammation, autoimmunity, immunodeficiency, oxidative stress, ischaemia, fibrosis as an initiating process, metabolic enzyme deficiency, ion channel defect. DA1C is a structural protein disease.

**Immune system:** <i class="fa-circle-xmark"></i> not involved.

**Metabolic changes:** none reported in patients. The goat H3K27 lactylation work connects glycolytic metabolism to MYLPF expression during myoblast differentiation ([PMID: 42035639](https://pubmed.ncbi.nlm.nih.gov/42035639/)), a developmental regulatory link in a livestock species.

**Molecular profiling.** The only human omics layer applied to DA1C is exome sequencing. Transcriptomics is limited to GTEx bulk tissue (section 7). <i class="fa-circle-xmark"></i> No patient muscle RNA-seq, proteomics, metabolomics, lipidomics, single-cell or spatial transcriptomics study of DA1C exists. No CRISPR or RNAi screen has targeted MYL11 in a muscle differentiation context with results relevant to this disease.

---

## 7. Anatomical structures affected

### Organ and system level

**Primary organ: skeletal muscle (UBERON:0001134, UBERON:0011907).** The disease is a muscle disease whose visible manifestations are skeletal. Specifically affected muscle groups are the intrinsic and extrinsic hand muscles, forearm flexors, foot and lower leg muscles, facial muscles of expression, and paraspinal muscles.

**Secondary structures, consequences of muscle failure rather than of MYL11 expression:**

| Structure | UBERON | Manifestation |
|---|---|---|
| Interphalangeal joint of finger | UBERON:0003695 | camptodactyly 93% |
| Wrist joint | UBERON:0001485 | flexion contracture 73% |
| Pes / foot | UBERON:0002387 | talipes equinovarus 56%, rocker bottom foot 50% |
| Hip joint | UBERON:0001464 | contracture 40% |
| Knee joint | UBERON:0001465 | flexion contracture 40% |
| Elbow joint | UBERON:0001461 | flexion contracture 33% |
| Shoulder joint | UBERON:0001470 | flexion contracture 13% |
| Vertebral column | UBERON:0002240 | scoliosis 40% |
| Neck | UBERON:0000974 | limited range of motion 44%, short neck 20% |
| Mouth | UBERON:0000165 | narrow mouth 67%, pursed lips 13% |
| Secondary palate | UBERON:0001716 | cleft palate 14%, high palate 13% |
| Upper lip | UBERON:0001834 | cleft lip 14%, thin vermilion 25% |
| Mandible | UBERON:0001684 | retrognathia 13% |
| Testis and inguinal canal | UBERON:0000473 | cryptorchidism 3/5 males |

**Body systems involved:** musculoskeletal only. <i class="fa-circle-xmark"></i> Cardiovascular, nervous, digestive, respiratory, endocrine, renal and haematological systems are uninvolved. The absence of cardiac involvement is predicted by the expression data and confirmed by the mouse null, where other organs including the heart develop normally.

**Lateralization:** bilateral, with the degree of asymmetry between limbs not quantified in the published cases.

### Tissue and cell level

| Level | Term | Note |
|---|---|---|
| Tissue | UBERON:0001134 skeletal muscle tissue | fast-twitch (type II) subset |
| Cell | CL:0000190 striated muscle cell | |
| Cell | CL:0008002 skeletal muscle myofibre | the affected cell |
| Cell | CL:0002211 fast muscle cell | the specifically affected subtype |
| Cell | CL:0000515 skeletal muscle myoblast | the developmental precursor |
| Cell | CL:0000680 muscle precursor / satellite cell | not shown to be affected |

Slow-twitch fibres (CL:0002212) are spared and hypertrophy in compensation in the zebrafish model.

### Subcellular level

| GO CC term | Label | Evidence |
|---|---|---|
| GO:0005859 | muscle myosin complex | TAS, [PMID: 6179945](https://pubmed.ncbi.nlm.nih.gov/6179945/) |
| GO:0032982 | myosin filament | the thick filament |
| GO:0030017 | sarcomere | |
| GO:0030016 | myofibril | |
| GO:0005829 | cytosol | |
| GO:0005737 | cytoplasm | |
| GO:0005765 | lysosomal membrane | <i class="fa-triangle-exclamation"></i> HDA, single high-throughput proteomics experiment, [PMID: 17897319](https://pubmed.ncbi.nlm.nih.gov/17897319/), low confidence next to the myosin complex annotation |

### Expression basis for the anatomical boundary

{{figure:plot_3.png|caption=Left: Ala33, Cys157 and Gly163 are identical in all 10 vertebrate orthologues examined, spanning about 450 million years, in a protein only 82% identical between human and zebrafish. Right: GTEx median expression places MYL11 at 2,511 TPM in skeletal muscle against 0.49 TPM median across the other 53 tissues.}}

GTEx v8 medians for MYL11/MYLPF (ENSG00000180209.11): skeletal muscle 2,510.8 TPM, testis 6.60 TPM, minor salivary gland 4.38 TPM, tibial artery 1.52 TPM, heart left ventricle 0.29 TPM, heart atrial appendage 0.45 TPM, oesophagus muscularis 0.52 TPM, sigmoid colon 0.53 TPM, brain cortex 0.52 TPM. The ratio between skeletal muscle and the next tissue is 380-fold. The disease boundary is the expression boundary.

---

## 8. Temporal development

**Onset.** Congenital in every case (HP:0003577, 10/10). The onset pattern is insidious in utero: the lesion is present from first expression of MYL11 in developing fast-twitch muscle, and contractures accumulate over the fetal period as joints fail to model. The single report of increased nuchal translucency (HP:0010880, 1/10) places detectable fetal effect in the first trimester. Prenatal ultrasound detection of contractures and of abnormal facial profile is plausible from the second trimester, by analogy with the multiple congenital contracture cohort where abnormal facial profile was seen in 65% and increased nuchal translucency in 50% ([PMID: 38278647](https://pubmed.ncbi.nlm.nih.gov/38278647/)), though those were severe and often lethal phenotypes.

**Progression.** The primary muscle defect is static. DA1C is not a progressive myopathy: no patient has been reported to lose previously acquired motor function from muscle degeneration. What changes with time is the musculoskeletal consequence. Contractures stiffen with growth if untreated, scoliosis can progress during the adolescent growth spurt, and secondary deformities recur after correction. The 2026 case report follows a boy over 7 years ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)).

**Stages.** No formal staging system exists for DA1C or for distal arthrogryposis generally. A practical division: prenatal (reduced fetal movement, contracture formation), neonatal (diagnosis, feeding assessment, first casting), infancy to childhood (serial casting, splinting, physiotherapy, orthopaedic surgery, the window of greatest correction potential), adolescence (scoliosis surveillance, recurrence management, residual deformity surgery), adulthood (pain, reduced bone mineral density, fracture risk, functional plateau).

**Duration.** Chronic and lifelong. Not self-limited.

**Remission.** <i class="fa-circle-xmark"></i> Spontaneous remission does not occur. Treatment-induced improvement in joint range is real but partial and prone to recurrence: in arthrogrypotic clubfoot treated by the Ponseti method, initial correction was achieved in 13 of 19 feet (68.4%) and relapse occurred in 8 of 19 ([PMID: 37215511](https://pubmed.ncbi.nlm.nih.gov/37215511/)).

**Critical periods.** Two windows matter. The fetal period is the window of vulnerability, closed before birth and not accessible to any current intervention. Infancy and early childhood are the window of opportunity, when serial casting and surgery achieve the largest and most durable gains, because joint and bone remodelling capacity falls with age.

---

## 9. Inheritance and population

### Epidemiology

<i class="fa-triangle-exclamation"></i> **No prevalence or incidence estimate exists for DA1C.** The disease has no Orphanet code, so it has never received an Orphanet prevalence class. Fewer than 20 patients have been published worldwide. The whole distal arthrogryposis group is estimated at roughly 1 in 10,000 births, and DA1C is a small fraction of that. The one quantitative estimate that can be made comes from allele frequencies, under assumptions of full penetrance and no ascertainment bias.

### Inheritance pattern

Both autosomal dominant (HP:0000006) and autosomal recessive (HP:0000007), segregating with different alleles in the same gene. Recessive genotypes (homozygous Cys157Arg or Cys157Phe) were reported in 10 persons from 6 consanguineous families. Dominant genotypes segregated in a 7-member family with p.Ala33Val ("In an eighth family comprised of seven individuals with dominantly inherited DA, a c.98C>T (p.Ala33Val) variant segregated in all four persons tested", [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/)) and in a de novo father-son pair with p.Gly163Ser.

### Penetrance and expressivity

Penetrance appears complete in both modes, with the caveat of small numbers: the dominant allele segregated in all four tested individuals in the 7-member family, and no unaffected homozygote has been observed. Supporting this, zero homozygotes of either recessive allele exist among roughly 730,000 gnomAD individuals. Expressivity is variable, with contracture distribution and the presence of clefting, scoliosis and short stature differing between affected relatives.

**Anticipation:** <i class="fa-circle-xmark"></i> not applicable, this is not a repeat expansion disorder. **Germline mosaicism:** not reported. The p.Gly163Ser father-son pair is consistent with simple dominant transmission.

### Founder effects, consanguinity and carrier frequency

{{figure:plot_7.png|caption=Ancestry distribution of the two recessive DA1C alleles in gnomAD v4.1 and the dependence of expected biallelic birth frequency on the inbreeding coefficient F. p.Cys157Arg is confined to South Asian samples, p.Cys157Phe is European-weighted.}}

| Allele | rsID | Total AC | Ancestry distribution | AF in top ancestry | Homozygotes |
|---|---|---|---|---|---|
| c.469T>C p.Cys157Arg | rs748809300 | 12 | 12/12 South Asian (12/86,242); 0 in NFE (0/1,111,794), AFR, AMR, EAS, MID, ASJ, FIN | 1.39e-4 (SAS) | 0 |
| c.470G>T p.Cys157Phe | rs756765686 | 63 exome + 2 genome | 56 NFE (56/1,111,798), 3 FIN (3/53,378), 1 SAS, 1 AFR | 5.04e-5 (NFE) | 0 |
| c.98C>T p.Ala33Val | - | 0 | absent from all ancestries | 0 | 0 |
| c.487G>A p.Gly163Ser | - | 0 | absent from all ancestries | 0 | 0 |

Each recessive allele behaves as a population-specific founder allele. Combined recessive allele frequency q = 4.77e-5, giving a **carrier frequency of 9.54e-5, one in 10,480 people**.

Applying Wright's model f = q²(1-F) + qF:

| Parental relationship | F | Expected affected births | Fold increase over outbred |
|---|---|---|---|
| Unrelated | 0 | 1 in 439,282,403 | 1 |
| Second cousins | 1/64 | 1 in 1,337,360 | 328 |
| First cousins | 1/16 | 1 in 335,105 | 1,311 |

Allele-specific calculations are starker. For p.Cys157Arg in South Asians: 1 in 51.7 million with random mating against 1 in 114,750 for first cousins, a 450-fold increase. For p.Cys157Phe in non-Finnish Europeans: 1 in 394 million against 1 in 317,417.

<i class="fa-lightbulb"></i> The dominant alleles being absent from 1.6 million chromosomes while the recessive alleles sit at about 1e-4 is itself consistent with the mechanism split. A dominant-negative allele is removed by purifying selection in one generation. A recessive hypomorph is nearly invisible to selection and drifts.

### Gene-level constraint

| Metric | Value |
|---|---|
| pLI | 0.18 |
| o/e LoF | 0.437 (90% CI 0.270-0.741) |
| LOEUF | 0.741 |
| LoF Z | 2.28 |
| Observed / expected pLoF | 10 / 22.881 |
| o/e missense | 0.911 (CI 0.814-1.021) |
| missense Z | 0.578 |
| Distinct pLoF variants in gnomAD | 49, totalling 448 alleles, 1 homozygote |

A LOEUF of 0.741 places MYL11 well outside the haploinsufficient range (LOEUF < 0.35). <i class="fa-triangle-exclamation"></i> The two highest-count frameshifts, c.476del p.(Arg159Profs) at AC=238 and c.465del p.(Cys156Valfs) at AC=113, sit in the final coding exon of a GC-rich region, where escape from nonsense-mediated decay and sequencing artefact are both plausible. The conclusion does not depend on them: the mouse heterozygote and the 16p11.2 deletion carriers make the same point independently.

### Population demographics

**Affected populations:** South Asian families for p.Cys157Arg, European and South Asian families for p.Cys157Phe. The original cohort came from consanguineous South Asian and Middle Eastern families; the most recent case is Indian.

**Geographic distribution:** determined by the overlap of founder allele frequency and cousin-marriage prevalence, which concentrates recessive DA1C in South Asia and the Middle East. The dominant form has no geographic restriction and can arise de novo anywhere.

**Sex ratio:** no sex bias expected or reported for an autosomal gene. Cryptorchidism (3/5 males) is a male-specific manifestation, not a sex difference in risk.

**Age distribution:** all ages, since the condition is congenital and non-lethal. The published patients range from fetal and neonatal to adult.

---

## 10. Diagnostics

### Recommended approach

Exome or genome sequencing with deep phenotyping is the diagnostic route. The published recommendation for arthrogryposis generally applies directly ([PMID: 34876503](https://pubmed.ncbi.nlm.nih.gov/34876503/)): "We recommend a two-time diagnostic process: first, non-invasive investigations that aim at classifying patients into one of the three groups, and second, selected investigations targeting a subset of patients. The aetiological management for patients with AMC remains arduous. This process will be facilitated by the increasing use of next-generation sequencing combined with detailed phenotyping. Invasive investigations should be avoided because of their limited yield."

| Test | Utility for DA1C |
|---|---|
| Whole exome sequencing | <i class="fa-circle-check"></i> First line. All four pathogenic alleles are coding SNVs within NM_013292.5 |
| Whole genome sequencing | <i class="fa-circle-check"></i> Equivalent yield for known alleles, with added capacity for structural variants. Structural variants accounted for 11 of 65 solved neuromuscular cases in one cohort, 4 of which were undetectable by panel or exome ([PMID: 43019141](https://pubmed.ncbi.nlm.nih.gov/43019141/)) |
| Arthrogryposis gene panel | <i class="fa-circle-check"></i> Effective if MYL11 is on the panel. Check inclusion, since MYL11 joined the disease gene list only in 2020 |
| Single gene MYL11 testing | <i class="fa-circle-check"></i> Appropriate for a known family or a consanguineous family matching the phenotype |
| Exome reanalysis | <i class="fa-circle-check"></i> Important. The 2026 case was solved on reanalysis after 7 years: "On re-analysis after 7 years, we identified a homozygous NC_000016.10:g.30377860G>T; MYL11(NM_013292.5):c.470G>T; p.(Cys157Phe) variant, which causes DA1C" ([PMID: 42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/)) |
| Chromosomal microarray | <i class="fa-circle-xmark"></i> Low yield. Detects 16p11.2 deletions, which cause a different, non-arthrogrypotic syndrome |
| Karyotype, FISH | <i class="fa-circle-xmark"></i> No role |
| mtDNA testing | <i class="fa-circle-xmark"></i> Not applicable |
| Repeat expansion testing | <i class="fa-circle-xmark"></i> Not applicable |

### Variant interpretation: ACMG criteria

{{figure:plot_5.png|caption=Test of whether DA1C pathogenic residues occupy more buried and more missense-depleted positions than residues tolerating gnomAD variation. The burial difference does not reach significance (permutation p = 0.070), the 3D clustering does not (p = 0.104), and the lobe containing two of the three residues is the more missense-tolerant lobe (Fisher OR 4.30, p = 0.001).}}

<i class="fa-circle-xmark"></i> **PM1 does not apply to MYL11.** This is a negative result with direct curation consequences. gnomAD v4.1 lists 1,303 variants in MYL11, of which 319 are missense, affecting 136 of 169 residues (80%) with a summed allele count of 3,214. Testing whether the three DA1C residues sit in a distinctive structural context gives: median RSA 29.1% for pathogenic residues versus 39.4% for missense-tolerant residues (Mann-Whitney one-sided p = 0.056); a 20,000-draw permutation of random residue triples gives observed mean RSA 20.2% against a null of 40.6% (p = 0.070); mean pairwise CA-CA distance of the pathogenic triple is 16.5 Å against a null of 28.0 Å (p = 0.104). Regional constraint runs the opposite way to the disease: the C-terminal lobe (residues 90-169, containing Cys157 and Gly163) carries missense variants at 73 of 80 residues versus 63 of 89 in the N-terminal lobe, Fisher exact OR 4.30, p = 0.001.

PM1 requires a mutational hotspot or a well-studied functional domain without benign variation. Four fifths of MYL11 carries standing missense variation, the lobe holding two of three disease residues is the more tolerant lobe, and the residues are not significantly clustered. Classification of a new MYL11 missense variant must rest on PM2, segregation, phenotype fit and functional work, not on position.

**PM2** applies to c.98C>T p.(Ala33Val) and c.487G>A p.(Gly163Ser), both absent from gnomAD v4.1. <i class="fa-triangle-exclamation"></i> PM2 does not apply to the recessive alleles: c.469T>C is present at AF 1.39e-4 in South Asians and c.470G>T at 5.04e-5 in non-Finnish Europeans, which is expected for recessive founder alleles but means absence-from-controls cannot be invoked.

**PP3** is supported by conservation. Ala33, Cys157 and Gly163 are identical in all 10 vertebrate orthologues examined (human Q96A32, chimpanzee A0ACM8R5H4, mouse P97457, rat P04466, cow Q0P571, pig F6PS41, dog A0A8I3RY06, chicken P02609, *Xenopus tropicalis* Q6P7M8, zebrafish O93409), spanning about 450 million years, in a protein whose whole-sequence identity to human falls to 82% in zebrafish and 89% in chicken and frog.

**PS3** is available only for the specific alleles tested in zebrafish rescue.

### Other clinical tests

| Test | Finding in DA1C |
|---|---|
| Creatine kinase | Expected normal or mildly raised. Not reported for DA1C patients. Normal CK is characteristic of the DA group ([PMID: 17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) reports normal CK and EMG in DA10) |
| EMG and nerve conduction | Expected normal or myopathic without neurogenic features. Not systematically reported in DA1C |
| Muscle biopsy | <i class="fa-triangle-exclamation"></i> Not recommended. Low yield, and sequencing supersedes it. Would be expected to show segmental hypoplasia or absence of specific muscles with type II fibre abnormality. Not reported in DA1C patients |
| Radiographs | Document contracture severity, foot deformity, scoliosis Cobb angle, hip position |
| Muscle MRI or ultrasound | Candidate test to document segmental amyoplasia, the muscle-by-muscle pattern that defines the disease. Not published for DA1C |
| Prenatal ultrasound | Detects reduced fetal movement, contractures, increased nuchal translucency, abnormal facial profile |
| Echocardiography | <i class="fa-circle-xmark"></i> Normal expected. MYL11 is at 0.29 TPM in left ventricle; the mouse null has normal heart development |
| Biomarkers | <i class="fa-circle-xmark"></i> None. No circulating, imaging or molecular biomarker exists for DA1C |

### Diagnostic criteria and differential diagnosis

No society-issued diagnostic criteria exist for DA1C. The operational diagnosis is distal-predominant congenital contractures of two or more body areas, without a primary neurological cause, plus a MYL11 genotype.

| Differential | Gene | Distinguishing feature |
|---|---|---|
| DA1A | TNNI2 | Same contracture pattern, different gene. Genotype separates |
| DA1B | MYBPC1 | Genotype separates |
| DA2A (Freeman-Sheldon), DA2B (Sheldon-Hall) | MYH3, TNNT3, TPM2 | Whistling face, deep nasolabial folds, H-shaped chin dimple in DA2A |
| DA3 and DA5 | PIEZO2 | Dominant forms show ptosis, restricted eye movement, short stature, scoliosis, cleft palate ([PMID: 40674812](https://pubmed.ncbi.nlm.nih.gov/40674812/)) |
| DAIPT (recessive PIEZO2) | PIEZO2 | Impaired proprioception and touch, areflexia, sensory neuropathy on electrophysiology, neonatal respiratory distress, sensory ataxia ([PMID: 41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/), [PMID: 42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/)). Sensory testing separates it from DA1C |
| DA5D | ECEL1 | Fixed knee extension contractures with or without scoliosis is the early pointer; ptosis, micrognathia. A possible founder variant exists in an Indian cohort ([PMID: 38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/)), which matters because DA1C p.Cys157Arg is also South Asian |
| CLIFAHDD | NALCN | Neurodevelopmental delay in all patients, episodic ataxia, paroxysmal dystonia ([PMID: 40048676](https://pubmed.ncbi.nlm.nih.gov/40048676/)). Cognitive involvement separates it from DA1C |
| Recessive titinopathy | TTN | Decreased fetal movement 81.3%, arthrogryposis 45.8%, high perinatal mortality with 33.3% of live-born dying before age 5 ([PMID: 42279589](https://pubmed.ncbi.nlm.nih.gov/42279589/)). Severity separates it |
| Amyoplasia | sporadic, non-genetic | Symmetric severe limb involvement, internally rotated shoulders, midline facial haemangioma, no family history. Lower functional scores than distal arthrogryposis ([PMID: 41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/)) |
| 16p11.2 microdeletion syndrome | contiguous genes including MYL11 | Developmental delay, autism, obesity, no arthrogryposis |
| Lethal multiple congenital contractures | ACTC1, CHST14, DOK7, HSPG2, KLHL40, NEB, RAPSN and others ([PMID: 38278647](https://pubmed.ncbi.nlm.nih.gov/38278647/)) | Fetal hydrops, pterygia, CNS abnormality, lethality |

### Screening

<i class="fa-circle-xmark"></i> DA1C is not in any newborn screening panel and is not a candidate, since it is visible at birth and has no treatment that depends on presymptomatic detection. Population carrier screening cannot be justified at a carrier frequency of 1 in 10,480 with an outbred affected risk of one in hundreds of millions. Targeted carrier testing is proportionate for the partner in a known family and for consanguineous couples with a family history of congenital contractures. Cascade testing of at-risk relatives in a dominant family is appropriate.

---

## 11. Outcome and prognosis

**Survival.** <i class="fa-circle-check"></i> Normal life expectancy is expected. No death attributable to DA1C has been reported in any published patient. There is no respiratory, cardiac or neurological involvement to drive mortality. The gap to the mouse null, which dies at birth from diaphragmatic respiratory failure, is the gap between complete loss of function and the hypomorphic or dominant-negative human alleles. Five-year, ten-year and overall survival rates have not been formally calculated, because no death has occurred to calculate them from.

**Morbidity and function.** The burden is musculoskeletal and lifelong. Class-level evidence from arthrogryposis multiplex congenita gives the best available quantification and places distal arthrogryposis at the favourable end ([PMID: 41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/)): "Children with CNS/syndromic and amyoplasia subtypes demonstrated significantly lower WeeFIM scores (coefficients [Exp(B)]=0.74 and 0.85, respectively; both P<.05) and reduced odds of higher FAQ levels (adjusted odds ratio [AOR]=0.16 and 0.18, respectively; both P<.001) compared with those with distal arthrogryposis." Each additional perinatal contracture reduced the WeeFIM score by 3.1%, which gives a usable prognostic rule: contracture count at birth predicts functional independence.

Adult outcomes from the broader AMC group: the majority of adults with arthrogryposis are ambulatory but fewer than half are fully independent, and ongoing pain, particularly foot and back pain, limits ambulation and standing ([PMID: 31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/)).

**Bone health is a specific long-term complication.** In 51 adults with AMC ([PMID: 38589451](https://pubmed.ncbi.nlm.nih.gov/38589451/)): "The mean femoral neck (- 1.1 ± 1.1) and total hip (- 1.2 ± 1.2) BMD Z scores in patients with AMC were significantly lower than expected in the general population (p < 0.001)", with 49% reporting a fracture.

**Complications:** recurrent foot deformity after correction, progressive scoliosis, chronic pain, reduced hip and femoral neck bone mineral density with raised fracture risk, feeding and speech difficulty where cleft palate or narrow mouth is present, cryptorchidism requiring orchidopexy in affected males, and surgical complications including avascular necrosis after open hip reduction (31% in anterior-approach series, 13% in medial-approach, [PMID: 38975297](https://pubmed.ncbi.nlm.nih.gov/38975297/)).

**Recovery potential.** The underlying muscle defect is irreversible. Joint position and function improve substantially with treatment, with partial durability. Serial casting in 46 children with AMC improved ankle dorsiflexion and forefoot abduction in the short term (P<0.05) with return to baseline at 6 to 18 months (P=0.09), improved brace tolerance (P<0.05), and only 15% of feet required surgery at 10.3 ± 5.5 years of follow-up ([PMID: 36607928](https://pubmed.ncbi.nlm.nih.gov/36607928/)).

**Prognostic factors:** number of contractures at birth (quantified at 3.1% WeeFIM loss per contracture), presence and severity of hip and knee involvement, response to initial casting, presence of scoliosis, and access to specialist orthopaedic care. <i class="fa-circle-xmark"></i> No molecular prognostic biomarker exists. Genotype is a plausible prognostic variable (recessive Cys157 versus dominant Ala33Val or Gly163Ser), but the published numbers are too small to test it.

**Quality of life measures.** No DA1C-specific instrument. Measures used in AMC include WeeFIM, the Functional Assessment Questionnaire, the Pediatric Outcomes Data Collection Instrument, EQ-5D-5L and the Scoliosis Research Society-30. In a talectomy series for severe neuromuscular foot deformity, perceived health on a visual analogue scale was 54 out of 100 (95% CI 34-75) ([PMID: 38316372](https://pubmed.ncbi.nlm.nih.gov/38316372/)).

---

## 12. Treatment

<i class="fa-circle-xmark"></i> **There is no disease-modifying or gene-specific therapy for DA1C.** ClinicalTrials.gov v2 returns 4 studies for "distal arthrogryposis" and 7 for "arthrogryposis multiplex congenita". Every study mentioning distal arthrogryposis is observational: NCT01144741 (terminated), NCT03649919 (withdrawn), NCT05419245 (unknown status), NCT05137756 (completed), NCT05673265 (PARART registry). None is gene-stratified or interventional for a myopathic distal arthrogryposis. Management is standard arthrogryposis care, with an evidence base that exists only at the level of the whole AMC group.

### Pharmacotherapy

<i class="fa-circle-xmark"></i> None specific to DA1C. Analgesia for chronic pain (NCIT:C15632 pain management, NCIT:C1505 analgesic agent) and botulinum toxin as an adjunct to casting in selected cases (NCIT:C1551 botulinum toxin) are used in arthrogryposis generally without DA1C-specific evidence. **Pharmacogenomics:** no PharmGKB or CPIC entry involves MYL11. No genotype-guided drug choice applies.

### Advanced therapeutics

| Modality | Status for DA1C |
|---|---|
| Gene therapy (NCIT:C15271) | <i class="fa-circle-xmark"></i> None. The therapeutic window closes before birth, since contractures form in utero and are irreversible afterwards. AAV9 delivery to skeletal muscle is technically feasible but would need prenatal or very early postnatal timing to affect joint formation |
| Gene editing (NCIT:C142727) | <i class="fa-circle-xmark"></i> None. Allele-selective knockdown of a dominant-negative Ala33Val or Gly163Ser allele is the mechanistically rational target, untried |
| RNA therapy, ASO, siRNA (NCIT:C1455) | <i class="fa-circle-xmark"></i> None. Same rationale and same timing problem as editing |
| Cell therapy (NCIT:C15445) | <i class="fa-circle-xmark"></i> None |
| Targeted small molecule | <i class="fa-circle-xmark"></i> None. No druggable target has been proposed |
| Immunotherapy | <i class="fa-circle-xmark"></i> Not applicable, no immune component |

### Surgical and interventional

| Intervention | NCIT | Evidence |
|---|---|---|
| Serial casting, Ponseti method | NCIT:C92720 casting | 52.6% of arthrogrypotic clubfeet successfully treated by Ponseti alone, initial correction in 13/19 feet, tendoachilles tenotomy needed in all 19, relapse in 8/19, most relapses correctable by recasting ([PMID: 37215511](https://pubmed.ncbi.nlm.nih.gov/37215511/)). Mean Pirani score fell from 5.23 ± 0.5 to 2.37 ± 1.9, Dimeglio from 15.79 ± 2.4 to 8.26 ± 4.93, with an average of 11.3 casts. Recommended as first-line |
| Serial casting for recurrence | NCIT:C92720 | 46 children, 206 casting episodes: short-term improvement in ankle dorsiflexion and forefoot abduction (P<0.05), improved brace tolerance (P<0.05), only 15% requiring surgery at 10.3 years ([PMID: 36607928](https://pubmed.ncbi.nlm.nih.gov/36607928/)) |
| Percutaneous tendoachilles tenotomy | NCIT:C51714 tenotomy | Required in 100% of arthrogrypotic clubfeet in the Ponseti series |
| Soft tissue release | NCIT:C15329 surgical procedure | 35% of non-idiopathic feet required extensive release versus 2.4% of idiopathic ([PMID: 34798482](https://pubmed.ncbi.nlm.nih.gov/34798482/)) |
| Talectomy | NCIT:C51692 | Salvage for resistant equinovarus. 19 talectomies in 11 patients: all feet became plantigrade and pain-free, 9/19 good and 10/19 fair, 0/19 poor ([PMID: 38316372](https://pubmed.ncbi.nlm.nih.gov/38316372/)). Adding a simplified Ilizarov fixator improved Dimeglio scores significantly over casting alone in 42 feet ([PMID: 33218863](https://pubmed.ncbi.nlm.nih.gov/33218863/)) |
| Anterior distal tibial hemiepiphysiodesis | NCIT:C157825 epiphysiodesis | For recurrent equinus with flat-top talus. Mean ankle angle improved 25.5° (p < .0001), plantigrade foot in all but one patient with arthrogryposis ([PMID: 32131014](https://pubmed.ncbi.nlm.nih.gov/32131014/)) |
| Open reduction for hip dislocation | NCIT:C51746 | 59 children / 94 hips: 97% ambulators after anterior approach, 92% after medial approach. 47% and 36% required additional procedures. Avascular necrosis in 31% (anterior) and 13% (medial). Medial approach preferred under 6 months, anterior after ([PMID: 38975297](https://pubmed.ncbi.nlm.nih.gov/38975297/)) |
| Upper limb surgery | NCIT:C15329 | Elbow function improvement, wrist repositioning, thumb repositioning ([PMID: 31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/)) |
| Scoliosis surgery | NCIT:C51835 spinal fusion | For progressive curves. No DA1C-specific series |
| Orchidopexy | NCIT:C51757 | For cryptorchidism, affecting 3/5 reported males |
| Cleft palate repair | NCIT:C51814 palatoplasty | For the 14% with cleft palate |

### Supportive and rehabilitative

Physical therapy (NCIT:C15727), occupational therapy (NCIT:C15310), orthotic devices and splinting (NCIT:C50088), speech therapy (NCIT:C15491) where cleft palate affects articulation, nutritional support (NCIT:C15843) where narrow mouth affects feeding, and pain management (NCIT:C15632) in adulthood.

### Treatment strategy

The algorithm for DA1C is the arthrogryposis algorithm, with no genotype branch. Start conservative in the neonatal period with serial casting and splinting. Reserve surgery for failure of conservative management or for recurrence. Prefer minimally invasive methods and avoid arthrodesis in children, since repeated extensive surgery produces a stiffened foot and worse outcomes ([PMID: 31312267](https://pubmed.ncbi.nlm.nih.gov/31312267/)). Treat relapses by recasting with or without repeat tenotomy before escalating. Monitor the spine through growth. Assess bone mineral density in adulthood given the Z scores of -1.1 to -1.2 and the 49% fracture rate in AMC adults.

**Combination therapy** in the orthopaedic sense is standard: talectomy plus external fixation outperformed talectomy plus casting ([PMID: 33218863](https://pubmed.ncbi.nlm.nih.gov/33218863/)). **Personalised medicine:** <i class="fa-circle-xmark"></i> no genotype-guided treatment exists.

### Adverse events

Avascular necrosis after open hip reduction (31% anterior, 13% medial approach), superficial skin necrosis after extensive soft tissue expansion (3% in a 1,080-foot series, [PMID: 29453587](https://pubmed.ncbi.nlm.nih.gov/29453587/)), recurrence requiring repeat surgery, foot stiffness from repeated releases, and an increase in the pain subtest after serial casting (P<0.05, [PMID: 36607928](https://pubmed.ncbi.nlm.nih.gov/36607928/)).

---

## 13. Prevention

**Primary prevention** of DA1C occurrence is genetic, since there is no modifiable environmental cause. Three routes exist.

Genetic counselling (NCIT:C15285) is the main tool. For the dominant form, each child of an affected parent has a 50% recurrence risk. For the recessive form, each child of two carriers has a 25% risk, and the practical counselling point is that consanguinity raises the biallelic birth rate 1,311-fold over the outbred expectation for first-cousin unions. Counselling consanguineous couples with a family history of congenital contractures is the highest-yield prevention action for DA1C.

Prenatal diagnosis by chorionic villus sampling or amniocentesis with targeted variant testing (NCIT:C15180 prenatal diagnosis) is available once the familial variant is known. Preimplantation genetic testing for monogenic disease (NCIT:C116236) is technically straightforward for all four known alleles.

Targeted carrier testing of a reproductive partner in a known family is proportionate. <i class="fa-circle-xmark"></i> Population carrier screening is not justified at a carrier frequency of 1 in 10,480 with an outbred affected risk of 1 in 439 million.

**Secondary prevention.** Early diagnosis at birth and immediate referral to a specialist arthrogryposis service, so that serial casting starts in the neonatal window when correction potential is greatest. Prenatal ultrasound detection of contractures allows planned delivery at a centre with appropriate expertise.

**Tertiary prevention** is the main clinical activity: bracing to prevent recurrence after casting or surgery, physiotherapy to maintain range, scoliosis surveillance through the growth spurt, and bone health monitoring with calcium and vitamin D in adults given the hip BMD Z scores of -1.1 to -1.2 and the 49% fracture rate ([PMID: 38589451](https://pubmed.ncbi.nlm.nih.gov/38589451/)).

**Not applicable:** immunization, behavioural and lifestyle intervention, public health sanitation or vector control, environmental intervention, chemoprophylaxis. DA1C has no infectious, behavioural or environmental component to act on.

---

## 14. Other species and natural disease

**Naturally occurring disease:** <i class="fa-circle-xmark"></i> **None.** OMIA returns "No phene records found" for MYLPF across all species, with zero phene identifiers. No naturally occurring MYL11 disease has been documented in any companion animal, livestock species or wildlife population. An earlier regex match on MYLPF in the OMIA results page was an artefact of the echoed search URL, verified and excluded.

**Veterinary relevance.** Arthrogryposis in cattle and sheep is common and economically significant, with established causes being plant teratogens (lupine anagyrine, *Nicotiana* alkaloids, *Conium*), Akabane virus and Schmallenberg virus, and single-gene defects at other loci. None involves MYLPF. The connection between MYLPF and veterinary science is agricultural rather than pathological: MYLPF is a candidate gene for meat quality and muscle growth. Caprine MYLPF has 513 bp of coding sequence, two EF-hand domains, and expression concentrated in longissimus dorsi, gastrocnemius and abdominal muscle, decreasing with age ([PMID: 23277391](https://pubmed.ncbi.nlm.nih.gov/23277391/)). In pigs, MYH1 variants were modelled as altering the MYH1-MYLPF interaction with reduced interaction energy in mutant complexes ([PMID: 26847462](https://pubmed.ncbi.nlm.nih.gov/26847462/)), a computational study of growth performance in Jeju Native Pigs.

**Breed:** <i class="fa-circle-xmark"></i> no VBO breed association, since no natural disease exists.

**Orthologous genes** (Alliance of Genome Resources, one-to-one unless noted; NCBI Gene IDs):

| Species | NCBI Taxon | Gene | NCBI Gene ID | MOD ID | Confidence |
|---|---|---|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | MYL11 | 29895 | HGNC:29824 | reference |
| *Mus musculus* | NCBITaxon:10090 | Mylpf | 17907 | MGI:97273 | high, 10/10 methods |
| *Rattus norvegicus* | NCBITaxon:10116 | Myl11 | 24584 | RGD:3141 | high |
| *Danio rerio* | NCBITaxon:7955 | mylpfa | 30429 | ZDB-GENE-990712-15 | high, 10/10 methods |
| *Danio rerio* | NCBITaxon:7955 | mylpfb | 447930 | ZDB-GENE-040912-115 | high, 10/10 methods |
| *Xenopus tropicalis* | NCBITaxon:8364 | myl11 | 394763 | XB-GENE-969363 | high |
| *Xenopus laevis* | NCBITaxon:8355 | myl11.L, myl11.S | - | - | high |
| *Gallus gallus* | NCBITaxon:9031 | MYLPF | 776775 | - | high |
| *Bos taurus* | NCBITaxon:9913 | MYLPF | 514106 | - | high |
| *Sus scrofa* | NCBITaxon:9823 | MYLPF | 474162 | - | high |
| *Canis lupus familiaris* | NCBITaxon:9615 | MYLPF | 479772 | - | high |
| *Felis catus* | NCBITaxon:9685 | MYLPF | 101094812 | - | high |
| *Oryctolagus cuniculus* | NCBITaxon:9986 | MYLPF | 100009542 | - | high |
| *Capra hircus* | NCBITaxon:9925 | MYLPF | 100861163 | - | high |
| *Macaca mulatta* | NCBITaxon:9544 | MYLPF | 711778 | - | high |
| *Drosophila melanogaster* | NCBITaxon:7227 | Mlc2 | 43587 | FBgn0002773 | moderate |
| *Caenorhabditis elegans* | NCBITaxon:6239 | mlc-1, mlc-2 | 181775 | WBGene00003369/70 | moderate |

**Evolutionary conservation of the mechanism.** The three disease residues are invariant across 450 million years of vertebrate divergence in a protein only 82% identical between human and zebrafish, which is strong conservation at exactly the mutated positions. Functional conservation goes beyond sequence: human MYLPF rescues the zebrafish mutant, "Fast-twitch myofibril width is restored in the mylpfa -/- mutant by transgenic expression of mylpfa-GFP, mylpfb-GFP, and by human MYLPF-GFP to a degree corresponding linearly with GFP brightness" ([PMID: 39345555](https://pubmed.ncbi.nlm.nih.gov/39345555/)). The fibre-type restriction is conserved: "The two zebrafish Mylpf genes (mylpfa and mylpfb) are exclusively expressed in fast-twitch muscle, with mylpfa expressed more abundantly than mylpfb" ([PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/)).

**Comparative pathology.** Complete loss gives a far more severe phenotype in mouse than any human DA1C allele, which fixes the human alleles as partial loss of function. Zebrafish partial loss maps closely onto the human distal pattern.

**Transmission:** <i class="fa-circle-xmark"></i> not applicable. DA1C is a germline genetic disease with no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

{{figure:plot_4.png|caption=Relative solvent accessibility, AlphaFold pLDDT and side-chain volume change for the four DA1C substitutions. Cys157 is completely buried (RSA 0.0%) with 99th-percentile local packing; Ala33 and Gly163 are partly exposed at 31.5% and 29.1%.}}

### Mouse: *Mylpf* null (MGI:97273)

<i class="fa-dna"></i> **Type:** germline knockout, with a heterozygous intronic neo-cassette line. **Source:** [PMID: 17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/), *Fast skeletal muscle regulatory light chain is required for fast and slow skeletal muscle development*. Four phenotype annotations in Alliance, all from this paper: absent skeletal muscle, neonatal lethality with complete penetrance, respiratory failure, decreased body weight (30% below heterozygous or wild-type newborns).

The homozygous null phenotype: "These RLC-f null mice died immediately after birth, presumably due to respiratory failure since their diaphragms lacked skeletal muscle". The specificity of the lesion: "The lack of skeletal muscle formation in the null mice did not affect the development of other organs including the heart." The heterozygote result, which is the mechanistically decisive one: "Heterozygotes containing an intronic neo cassette (RLC-/+) had approximately one-half of the amount of the RLC-f mRNA compared to wild-type (WT) mice but their muscles were histologically normal in both adults and neonates".

**Phenotype recapitulation:** <i class="fa-circle-xmark"></i> poor as a DA1C model. The null is far more severe than any human patient and is lethal, which no human DA1C allele is. **Value:** it establishes gene function, demonstrates skeletal muscle specificity with cardiac sparing, and excludes haploinsufficiency as the dominant mechanism. **Missing models:** <i class="fa-circle-question"></i> no knock-in mouse carrying p.Cys157Arg, p.Cys157Phe, p.Ala33Val or p.Gly163Ser has been reported. No conditional, humanised or tissue-restricted allele exists. IMPC and KOMP hold no published DA1C-relevant phenotyping of Mylpf alleles.

### Zebrafish: *mylpfa* mutants (ZFIN:ZDB-GENE-990712-15)

<i class="fa-dna"></i> **Type:** three mutant alleles, oz30, oz43 and sa8583. **Source:** [PMID: 32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/), with follow-up in [PMID: 39345555](https://pubmed.ncbi.nlm.nih.gov/39345555/) and [PMID: 42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/). Thirteen phenotype annotations in Alliance:

| Zebrafish phenotype | Human counterpart |
|---|---|
| fast muscle cell degenerate | fast-twitch myofibre loss |
| fast muscle cell irregularly shaped | abnormal fibre morphology |
| myotome decreased height | segmental muscle hypoplasia |
| pectoral fin immobile | upper limb contracture (the pectoral fin is the pectoral appendage homologue) |
| pectoral fin paralysed | upper limb contracture |
| posterior hypaxial muscle abnormal, broken, degenerate | segmental amyoplasia |
| skeletal muscle contraction decreased efficacy | reduced contractile force |
| trunk musculature decreased contractility | axial weakness, scoliosis |
| startle response decreased | reduced fetal movement |
| slow muscle cell morphology normal | slow-fibre sparing |

**Phenotype recapitulation:** <i class="fa-circle-check"></i> good for the muscle-level and appendicular phenotype. The pectoral fin paralysis is the direct counterpart of human upper-limb contractures, and the slow-fibre sparing matches the human fibre-type restriction. **Limitations:** zebrafish do not form fixed joint contractures in the mammalian sense, so the terminal step of the causal chain (failed joint cavitation) is not modelled. There is no craniofacial, scoliosis or growth readout matching the human cleft palate, scoliosis and short stature. Duplicate paralogues (mylpfa and mylpfb) complicate dosage interpretation, though this has been turned into a strength in the dosage experiments. *mylpfb* has no phenotype or allele annotations in Alliance.

**Applications demonstrated:** rescue assay for variant function, with human MYLPF-GFP restoring the mutant and a DA-causing variant failing to do so, which is the only published functional assay for MYL11 variants; dose-response measurement of myofibril width against transgene expression; fibre-type-specific analysis.

### Cellular and in vitro models

C2C12 mouse myoblasts are the standard cell model for Mylpf expression and myogenic differentiation, used for the EPA and DHA experiments ([PMID: 30669396](https://pubmed.ncbi.nlm.nih.gov/30669396/)). Goat primary myoblasts were used for the H3K27 lactylation work ([PMID: 42035639](https://pubmed.ncbi.nlm.nih.gov/42035639/)). In vitro ubiquitylation assays established that MuRF1, MuRF2 and MuRF3 all directly ubiquitylate MYLPF alongside Titin A168-A170 and Desmin ([PMID: 38283190](https://pubmed.ncbi.nlm.nih.gov/38283190/)). <i class="fa-circle-xmark"></i> No patient-derived iPSC line, no iPSC-derived myotube model, and no organoid model of DA1C exists. No DA1C cell line is deposited in Cellosaurus or ATCC.

### Invertebrate models

*Drosophila* Mlc2 (FBgn0002773) and *C. elegans* mlc-1 and mlc-2 are moderate-confidence orthologues with no published DA1C-relevant study.

### Model resources

MGI (MGI:97273), ZFIN (ZDB-GENE-990712-15), RGD (RGD:3141), Alliance of Genome Resources, IMSR, IMPC, FlyBase (FBgn0002773), WormBase (WBGene00003369, WBGene00003370).

---

## Mechanistic model and interpretation

The disease has one gene, two mechanisms, and a tight anatomical boundary set by expression.

| Feature | Recessive form | Dominant form |
|---|---|---|
| Alleles | c.469T>C p.Cys157Arg, c.470G>T p.Cys157Phe | c.98C>T p.Ala33Val, c.487G>A p.Gly163Ser |
| Position in structure | buried core, RSA 0.0%, 99th-percentile packing | solvent-exposed, RSA 31.5% and 29.1% |
| Volume change | +65 Å³ (Arg), +81 Å³ (Phe) into a zero-access core | +51 Å³ (Val), +29 Å³ (Ser) at the surface |
| Protein-level effect | destabilised fold, reduced functional pool | folded, assembled, interferes at the myosin interface |
| Genetic mechanism | hypomorph, loss of function | dominant negative |
| gnomAD allele count | 12 (SAS) and 65 (NFE-weighted) | 0 and 0 |
| Selection signature | drifts, invisible to selection in heterozygotes | removed in one generation |
| ACMG PM2 | not applicable | applies |
| Families reported | 6 consanguineous, 10 persons | 1 seven-member kindred, 1 father-son pair |

The chain from variant to contracture passes through a single bottleneck: force production by fast-twitch skeletal muscle during fetal life. Two different molecular routes converge there, and everything downstream (segmental amyoplasia, reduced fetal movement, failed joint modelling, fixed contractures) is the shared consequence. The anatomical distribution of the contractures is the distribution of fast-twitch dependence: hands and feet most, proximal joints less, heart and brain not at all.

Three independent lines exclude haploinsufficiency, which is what makes the dominant-negative assignment more than a guess. The population genetics (pLI 0.18, LOEUF 0.741, 49 pLoF alleles with one homozygote), the mouse heterozygote with half the mRNA and histologically normal muscle, and human 16p11.2 deletion carriers who have developmental delay and obesity but not arthrogryposis all say the same thing from different directions.

<i class="fa-circle-xmark"></i> The negative structural result matters for practice. The intuition that disease residues in a small EF-hand protein should cluster in a constrained hotspot fails here. MYL11 carries 319 missense alleles over 136 of 169 residues, the lobe holding two of three disease residues is the more tolerant lobe (OR 4.30, p = 0.001), the 3D clustering is not significant (p = 0.104), and the burial trend reaches only p = 0.070. Anyone curating a new MYL11 missense variant has to use segregation, phenotype fit and functional testing, and should carry a low prior for pathogenicity on an incidental finding in this gene.

{{figure:plot_6.png|caption=HPO phenotype profile for OMIM:619110 with published denominators, alongside the OMIA query confirming no naturally occurring MYL11 disease exists in any animal species.}}

---

## Evidence base

| PMID | Study | Type | How it supports or challenges the findings |
|---|---|---|---|
| [32707087](https://pubmed.ncbi.nlm.nih.gov/32707087/) | *Mutations in MYLPF Cause a Novel Segmental Amyoplasia that Manifests as Distal Arthrogryposis* | human clinical + model organism | The defining paper. Source of all four alleles, all 32 HPO annotations, the dominant/recessive split, the homology-model mechanism, and the zebrafish mylpfa alleles |
| [42924046](https://pubmed.ncbi.nlm.nih.gov/42924046/) | *Phenotypic Evolution in a Boy with MYL11-Related Distal Arthrogryposis Type 1C: A Case Report* | human clinical | Independent confirmation of c.470G>T homozygosity, consanguinity, and exome reanalysis as the diagnostic route. Extends the phenotype with syndactyly, absent DIP creases, inguinal hernia |
| [17356007](https://pubmed.ncbi.nlm.nih.gov/17356007/) | *Fast skeletal muscle regulatory light chain is required for fast and slow skeletal muscle development* | model organism (mouse) | The haploinsufficiency exclusion (normal heterozygote muscle at half mRNA), the complete-loss severity, and the cardiac sparing |
| [42243126](https://pubmed.ncbi.nlm.nih.gov/42243126/) | *Myosin light chain proteins cooperatively promote sarcomere growth in fast-twitch muscle* | model organism (zebrafish) | Fibre-type restriction of mylpfa and mylpfb, slow-fibre sparing and compensation, and the failure of a DA-causing MYLPF variant to rescue |
| [39345555](https://pubmed.ncbi.nlm.nih.gov/39345555/) | *Fast-twitch myofibrils grow in proportion to Mylpf dosage in the zebrafish embryo* | model organism (zebrafish) | Functional conservation of human MYLPF and the linear dose-response that underpins the hypomorph model |
| [41475428](https://pubmed.ncbi.nlm.nih.gov/41475428/) | *Factors Associated With Functional Mobility in 256 Children With Arthrogryposis Multiplex Congenita* | human clinical | Functional prognosis by subtype, placing distal arthrogryposis ahead of amyoplasia and CNS/syndromic AMC, and the 3.1% WeeFIM loss per contracture |
| [38589451](https://pubmed.ncbi.nlm.nih.gov/38589451/) | *Bone mineral density in adults with arthrogryposis multiplex congenita* | human clinical | Adult bone health morbidity: hip BMD Z scores -1.1 and -1.2 (p < 0.001), 49% fracture rate |
| [34876503](https://pubmed.ncbi.nlm.nih.gov/34876503/) | *Diagnostic workup in children with arthrogryposis* | human clinical, guideline | The sequencing-plus-phenotyping diagnostic strategy and the recommendation against invasive testing |
| [37215511](https://pubmed.ncbi.nlm.nih.gov/37215511/) | *Effectiveness of Ponseti technique in management of arthrogrypotic clubfeet* | human clinical | Quantified casting outcomes: 52.6% success, 68.4% initial correction, 8/19 relapse |
| [36607928](https://pubmed.ncbi.nlm.nih.gov/36607928/) | *The Effectiveness of Serial Casting in the Treatment of Recurrent Equinovarus in Children With Arthrogryposis* | human clinical | 46 children, 206 casting episodes, short-term PROM gains, improved brace tolerance, 15% surgery at 10.3 years |
| [38975297](https://pubmed.ncbi.nlm.nih.gov/38975297/) | *Open reduction for hip dislocation in children with AMC: a systematic review* | systematic review | Hip surgery outcomes and avascular necrosis rates by approach |
| [38316372](https://pubmed.ncbi.nlm.nih.gov/38316372/) | *Simple Talectomy ... for Talipes Equinovarus and Other Severe Neuromuscular Foot Deformities* | human clinical | Talectomy as salvage, 10-year outcomes, EQ-5D VAS of 54/100 |
| [33218863](https://pubmed.ncbi.nlm.nih.gov/33218863/) | *Talectomy for the Management of Resistant Talipes Equinovarus Deformity* | human clinical | Talectomy plus Ilizarov outperforming talectomy plus casting in 42 arthrogrypotic feet |
| [31743218](https://pubmed.ncbi.nlm.nih.gov/31743218/) | *Orthopaedic care of the child with arthrogryposis: a 2020 overview* | review | Adult outcomes: mostly ambulatory, fewer than half fully independent, ongoing foot and back pain |
| [32131014](https://pubmed.ncbi.nlm.nih.gov/32131014/) | *Anterior Distal Hemiepiphysiodesis of Tibia* | human clinical | Guided growth for recurrent equinus, 25.5° mean improvement |
| [31312267](https://pubmed.ncbi.nlm.nih.gov/31312267/), [34798482](https://pubmed.ncbi.nlm.nih.gov/34798482/), [29453587](https://pubmed.ncbi.nlm.nih.gov/29453587/) | arthrogrypotic and complex clubfoot management | human clinical | Treatment strategy: avoid stiffening surgery, Ponseti first line for non-idiopathic feet, complication rates |
| [40674812](https://pubmed.ncbi.nlm.nih.gov/40674812/), [41780226](https://pubmed.ncbi.nlm.nih.gov/41780226/), [42496149](https://pubmed.ncbi.nlm.nih.gov/42496149/) | PIEZO2-related disorder cohorts | human clinical | Differential diagnosis: proprioception and touch impairment, areflexia and sensory neuropathy separate PIEZO2 disease from DA1C |
| [40048676](https://pubmed.ncbi.nlm.nih.gov/40048676/) | *Genotype-Phenotype Landscape of NALCN and UNC80-Related Disorders* | human clinical | Differential: CLIFAHDD has distal arthrogryposis in 76.5% but with universal neurodevelopmental delay |
| [42279589](https://pubmed.ncbi.nlm.nih.gov/42279589/) | *Prenatal-Onset Recessive Titinopathies* | human clinical | Differential: TTN arthrogryposis with 33.3% mortality before age 5 |
| [38568023](https://pubmed.ncbi.nlm.nih.gov/38568023/) | *ECEL1 related distal arthrogryposis 5D in an Indian cohort* | human clinical | Differential with a South Asian founder variant, relevant because DA1C p.Cys157Arg is also South Asian |
| [38278647](https://pubmed.ncbi.nlm.nih.gov/38278647/) | *Clinical and molecular characteristics of 26 fetuses with lethal multiple congenital contractures* | human clinical | Prenatal findings in the severe end of the contracture spectrum, and the gene list DA1C must be distinguished from |
| [43019141](https://pubmed.ncbi.nlm.nih.gov/43019141/) | *The hidden burden of structural variants in neurodegenerative and neuromuscular disorders* | human clinical | Supports genome sequencing: structural variants in 11 of 65 solved cases, 4 undetectable by panel or exome |
| [38283190](https://pubmed.ncbi.nlm.nih.gov/38283190/) | *Uncovering the mechanisms of MuRF1-induced ubiquitylation* | in vitro | MuRF1, MuRF2 and MuRF3 directly ubiquitylate MYLPF, giving a candidate degradation route for destabilised Cys157 protein |
| [23277391](https://pubmed.ncbi.nlm.nih.gov/23277391/), [26847462](https://pubmed.ncbi.nlm.nih.gov/26847462/), [42035639](https://pubmed.ncbi.nlm.nih.gov/42035639/), [30669396](https://pubmed.ncbi.nlm.nih.gov/30669396/) | caprine MYLPF cloning, porcine MYH1 docking, goat H3K27 lactylation, EPA and DHA in C2C12 | comparative, in vitro, computational | Comparative expression, the MYH1-MYLPF interaction, an epigenetic input to MYLPF expression, and a nutrient effect on Mylpf in myoblasts. None has demonstrated relevance to human DA1C |
| [17103435](https://pubmed.ncbi.nlm.nih.gov/17103435/) | *A new distal arthrogryposis syndrome characterized by plantar flexion contractures* | human clinical | Context for the DA classification and the expectation of normal CK and EMG in the DA group |

**Database sources** (queried 2026-12-05): ClinVar via NCBI E-utilities (64 MYL11 records), gnomAD v4.1 GraphQL (gene constraint and variant-level ancestry counts), GTEx v8 API (54 tissues, legacy symbol MYLPF), AlphaFold DB (AF-Q96A32-F1), HPO API (ontology.jax.org, OMIM:619110), EBI OLS4 (MONDO:0030847 cross-references), QuickGO (UniProtKB:Q96A32 annotations), NCBI Gene (ortholog IDs), Alliance of Genome Resources (orthology and model phenotypes), ClinicalTrials.gov API v2, OMIA advanced search.

---

## Hypotheses tested

| Hypothesis | Outcome | Evidence |
|---|---|---|
| <i class="fa-circle-check"></i> The recessive and dominant DA1C alleles act by different molecular mechanisms, separable by position in the folded protein | **Supported** | Cys157 at RSA 0.0% and 99th-percentile packing versus Ala33 and Gly163 at RSA 31.5% and 29.1%, matching the published interface modelling |
| <i class="fa-circle-check"></i> Dominant DA1C does not act by haploinsufficiency | **Supported** | pLI 0.18, LOEUF 0.741, 49 pLoF alleles with one homozygote, Mylpf+/- mice with normal muscle at half mRNA, non-arthrogrypotic 16p11.2 deletion carriers |
| <i class="fa-circle-check"></i> The anatomical restriction of DA1C follows the expression boundary of MYL11 | **Supported** | 2,511 TPM skeletal muscle versus 0.49 TPM median elsewhere, 380-fold above the next tissue, and normal heart development in the mouse null |
| <i class="fa-circle-check"></i> Recessive DA1C depends on consanguinity | **Supported** | q = 4.77e-5, 1 in 439 million outbred versus 1 in 335,105 for first cousins, 1,311-fold; all biallelic families consanguineous |
| <i class="fa-circle-check"></i> The two recessive alleles are population-partitioned founder alleles | **Supported** | p.Cys157Arg 12/12 alleles South Asian with zero in 1.11 million NFE chromosomes; p.Cys157Phe European-weighted |
| <i class="fa-circle-xmark"></i> The DA1C residues sit in a missense-depleted mutational hotspot (ACMG PM1) | **Refuted** | 319 missense across 136/169 residues; C-lobe more tolerant (OR 4.30, p = 0.001); clustering p = 0.104; burial p = 0.070 |
| <i class="fa-circle-xmark"></i> The MLCK phosphosite Ser15 is involved in the DA1C lesion | **Refuted** | No DA1C allele affects Ser15; the residue is at RSA 41.4% in a disordered segment and is unmutated |
| <i class="fa-circle-xmark"></i> Complete loss of MYL11 function causes human DA1C | **Refuted** | The mouse null is lethal at birth with absent skeletal muscle, far beyond any human DA1C phenotype; no human biallelic null genotype exists |
| <i class="fa-circle-xmark"></i> A naturally occurring MYL11 disease exists in another species | **Refuted** | OMIA returns "No phene records found" for MYLPF, zero phene identifiers |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **The human evidence base is 16 patients from two papers.** Every phenotype frequency in this report rests on denominators of 5 to 16 from a single publication, with one later case report. Wilson confidence intervals on a 14/15 observation run from 71% to 99%. Ascertainment bias is certain: the cohort came from consanguinity-enriched families recruited through an arthrogryposis research programme, which oversamples the recessive form and the severe end.

<i class="fa-triangle-exclamation"></i> **The mechanism is structurally inferred, not experimentally measured.** The recessive hypomorph and dominant-negative assignments rest on a predicted AlphaFold model plus homology modelling. No crystal or cryo-EM structure of human MYL11 exists. No thermodynamic stability measurement, no protein level quantification in patient muscle, and no co-assembly or thick-filament incorporation assay has been performed for any DA1C allele. The misfolding-and-degradation step (step 3A) is the weakest link in the chain.

<i class="fa-triangle-exclamation"></i> **No patient tissue has been studied.** No muscle biopsy, no RNA-seq, no proteomics, no imaging of the segmental amyoplasia pattern. The claim that specific muscles are absent or hypoplastic, which gives the disease its name, has not been documented by MRI in a single patient.

<i class="fa-triangle-exclamation"></i> **Only one DA1C allele has been functionally tested**, in the zebrafish rescue assay, and the publication does not state which. The other three carry no functional evidence.

<i class="fa-triangle-exclamation"></i> **The gnomAD pLoF count may overstate tolerance.** The two highest-count frameshifts sit in the final coding exon of a GC-rich region, where NMD escape and sequencing artefact are both plausible. The haploinsufficiency conclusion does not depend on them, since the mouse heterozygote and the 16p11.2 deletion carriers make the same point.

<i class="fa-triangle-exclamation"></i> **No treatment evidence is DA1C-specific.** Every outcome number in section 12 comes from mixed arthrogryposis cohorts in which DA1C patients, if present at all, were a handful.

**Open questions.** <i class="fa-circle-question"></i> Is there a genotype-phenotype correlation between the recessive and dominant forms, in severity or in distribution? <i class="fa-circle-question"></i> Which muscles are selectively absent, and does the pattern match fast-twitch dependence? <i class="fa-circle-question"></i> Do the recessive mutant proteins degrade, and through MuRF ligases? <i class="fa-circle-question"></i> Does slow-fibre compensation occur in human DA1C as it does in zebrafish, and if so, does it predict outcome? <i class="fa-circle-question"></i> How many unsolved distal arthrogryposis cases carry MYL11 variants that panels built before 2020 did not test?

---

## Proposed follow-up experiments and actions

<i class="fa-arrow-right"></i> **Build a DA1C patient registry through GeneMatcher and the distal arthrogryposis research networks.** The single thing that would improve every number in this report is more patients. A target of 40 to 50 would narrow the phenotype confidence intervals enough to test the recessive-versus-dominant severity question.

<i class="fa-flask"></i> **Measure protein stability directly.** Express wild-type MYL11 and each of the four mutants recombinantly and measure thermal and chemical denaturation midpoints. The prediction is a large destabilisation for Cys157Arg and Cys157Phe and minimal change for Ala33Val and Gly163Ser. This converts the central structural inference into measurement and takes weeks, not years.

<i class="fa-vial"></i> **Test the degradation hypothesis.** Co-express each mutant with MuRF1, MuRF2 and MuRF3 in the established in vitro ubiquitylation system ([PMID: 38283190](https://pubmed.ncbi.nlm.nih.gov/38283190/)) and measure ubiquitylation rate, then confirm in myotubes with and without proteasome inhibition. A positive result makes step 3A demonstrated rather than inferred and identifies a degradation-blocking therapeutic angle for the recessive form.

<i class="fa-flask"></i> **Complete the zebrafish allelic series.** Rescue the mylpfa mutant with human MYLPF-GFP carrying each of the four DA1C alleles, measuring myofibril width against GFP brightness as in [PMID: 39345555](https://pubmed.ncbi.nlm.nih.gov/39345555/). The predicted result is a reduced rescue slope for the recessive alleles and, for the dominant alleles, interference when co-expressed with wild-type. This is the single most informative experiment available, because the assay already exists and is quantitative.

<i class="fa-dna"></i> **Generate knock-in mice for p.Ala33Val and p.Cys157Phe.** The dominant knock-in heterozygote tests the dominant-negative model directly: if haploinsufficiency is excluded and the null heterozygote is normal, a phenotype in the knock-in heterozygote can only come from interference.

<i class="fa-microscope"></i> **Whole-body muscle MRI in DA1C patients.** Document which muscles are absent or hypoplastic and test whether the pattern follows fast-twitch dependence. This would validate the "segmental amyoplasia" designation, currently a clinical inference, and could become a diagnostic signature distinguishing DA1C from other distal arthrogryposes.

<i class="fa-database"></i> **Reanalyse unsolved distal arthrogryposis exomes for MYL11.** MYL11 entered the disease gene list in 2020. Any panel or filtered exome analysis before then would not have flagged it. The 2026 case was solved by reanalysis after 7 years. Systematic reanalysis of arthrogryposis cohorts is low cost and would expand the patient base directly.

<i class="fa-arrow-right"></i> **Submit a ClinGen gene-disease validity classification and a variant curation expert panel specification for MYL11.** The PM1 result in this report is actionable: the specification should explicitly disallow PM1 for MYL11, restrict PM2 to the dominant alleles, and set the weight of the zebrafish rescue assay for PS3.

<i class="fa-arrow-right"></i> **Request an Orphanet entry for DA1C.** The absence of an Orphanet code blocks prevalence estimation, European reference network coding and orphan designation. The disease has an OMIM number, a MONDO term and published patients, which is the usual threshold.

<i class="fa-lightbulb"></i> **Test slow-fibre compensation as a therapeutic axis.** Zebrafish slow muscle enlarges and becomes more active in mylpfa mutants. If slow-fibre hypertrophy is pharmacologically inducible, it offers a postnatal target in a disease where the prenatal window for correcting the primary defect is closed. This is speculative and would start in the zebrafish model.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist clinvar myl11](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_clinvar_myl11.csv)
- [OpenScientist hpo da1c](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_hpo_da1c.csv)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_1C-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 36 |
| On topic | 9 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:6091059` (3 mentions) - The nucleotide sequence of a rat myosin light chain 2 gene.
  - shared terms: gene
- `PMID:17897319` (3 mentions) - Integral and associated lysosomal membrane proteins.
  - shared terms: human, protein
- `PMID:38975297` (6 mentions) - Open reduction for hip dislocation in children with arthrogryposis multiplex congenital: Outcomes of a systematic review.
  - shared terms: arthrogryposis

Weighed against this report's own most characteristic terms: `class`, `da1c`, `myl11`, `muscle`, `allele`, `arthrogryposis`, `fa-circle-xmark`, `disease`, `contracture`, `recessive`, `phenotype`, `human`, `dominant`, `distal`, `exist`, `patient`, `gene`, `mylpf`, `variant`, `protein`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 123 |
| Resolved | 118 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 82 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 11 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030847` (4 mentions) - the report calls it "all tagged MONDO:equivalentTo except GARD", "MONDO"; MONDO calls it **arthrogryposis, distal, type 1C**
- `DOID:0112190` (1 mention) - the report calls it "DOID"; DOID calls it **distal arthrogryposis type 1C**
- `UBERON:0002240` (1 mention) - the report calls it "Vertebral column"; UBERON calls it **spinal cord**
- `UBERON:0000473` (1 mention) - the report calls it "Testis and inguinal canal"; UBERON calls it **testis**
- `NCIT:C15271` (1 mention) - the report calls it "Gene therapy"; NCIT calls it **Liver Transplantation**
- `NCIT:C142727` (1 mention) - the report calls it "Gene editing"; NCIT calls it **Tabulation Dataset**
- `NCIT:C1455` (1 mention) - the report calls it "RNA therapy, ASO, siRNA"; NCIT calls it **Conjugate Vaccine**
- `NCIT:C92720` (2 mentions) - the report calls it "Serial casting for recurrence"; NCIT calls it **Pregnancy Finding**
- `NCIT:C51692` (1 mention) - the report calls it "Talectomy"; NCIT calls it **Skin Biopsy**
- `NCIT:C51746` (1 mention) - the report calls it "Open reduction for hip dislocation"; NCIT calls it **Excision of Uvula**
- `NCIT:C51757` (1 mention) - the report calls it "Orchidopexy"; NCIT calls it **Excision of Soft Tissue**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000006` (2 mentions) - the report calls it "autosomal dominant"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names
- `HP:0000007` (2 mentions) - the report calls it "autosomal recessive"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names
- `CHEBI:28364` (1 mention) - the report calls it "eicosapentaenoic acid"; CHEBI calls it **all-cis-5,8,11,14,17-icosapentaenoic acid**, and lists "Eicosapentaenoic acid" among its other names
- `UBERON:0003695` (1 mention) - the report calls it "Interphalangeal joint of finger"; UBERON calls it **metacarpophalangeal joint**
- `UBERON:0001485` (1 mention) - the report calls it "Wrist joint"; UBERON calls it **knee joint**
- `UBERON:0002387` (1 mention) - the report calls it "Pes / foot"; UBERON calls it **pes**, and lists "foot" among its other names
- `UBERON:0001464` (1 mention) - the report calls it "Hip joint"; UBERON calls it **hip**, and lists "hip region" among its other names
- `UBERON:0001465` (1 mention) - the report calls it "Knee joint"; UBERON calls it **knee**, and lists "knee region" among its other names
- `UBERON:0001461` (1 mention) - the report calls it "Elbow joint"; UBERON calls it **elbow**, and lists "elbow region" among its other names
- `UBERON:0001470` (1 mention) - the report calls it "Shoulder joint"; UBERON calls it **glenohumeral joint**, and lists "shoulder joint" among its other names
- `NCIT:C15445` (1 mention) - the report calls it "Cell therapy"; NCIT calls it **Hormone Therapy**, and lists "Endocrine Therapy" among its other names
- `NCIT:C15329` (2 mentions) - the report calls it "Upper limb surgery"; NCIT calls it **Surgical Procedure**, and lists "Type of Surgery" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0030847` - called "all tagged MONDO:equivalentTo except GARD", "MONDO"
- `HGNC:29824` - called "MYL11", "A germline missense variant arises in **MYL11"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `RGD`.