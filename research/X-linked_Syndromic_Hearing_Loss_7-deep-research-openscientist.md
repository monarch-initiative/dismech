---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T03:31:57.924280'
end_time: '2026-12-07T04:23:24.600321'
duration_seconds: 3086.68
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: X-linked Syndromic Hearing Loss 7
  mondo_id: MONDO:0044702
  category: Genetic
  causal_genes: not recorded
  omim_id: OMIM:301018
  synonyms: DFNX7; deafness, X-linked 7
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
provider_job_id: e1090a05-e64e-4f76-82ad-3ec9ad4d9f83
provider_job_url: https://www.openscientist.io/job/e1090a05-e64e-4f76-82ad-3ec9ad4d9f83
run_metadata:
  job_id: e1090a05-e64e-4f76-82ad-3ec9ad4d9f83
citation_count: 25
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 14
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25175280
  relevance_assessed: 31
  on_topic: 10
  off_topic: 3
  off_topic_references:
  - PMID:25706089
  - PMID:20693822
  - PMID:20102549
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 89
  verified: 82
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 32
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0044702
    reported_labels:
    - MONDO
    ontology_label: X-linked external auditory canal atresia-dilated internal auditory
      canal-facial dysmorphism syndrome
  - term_id: DOID:0111738
    reported_labels:
    - DOID
    ontology_label: X-linked deafness 7
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - ORPHA
  - GARD
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
artifacts:
- filename: final_report.html
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_2.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** X-linked Syndromic Hearing Loss 7
- **MONDO ID:** MONDO:0044702 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:301018
- **Synonyms:** DFNX7; deafness, X-linked 7
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **X-linked Syndromic Hearing Loss 7** covering all of the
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

# X-linked syndromic hearing loss 7 (DFNX7, MONDO:0044702, OMIM:301018): a GPRASP2 disease report

## Summary

**The causal gene is GPRASP2** (G protein-coupled receptor associated sorting protein 2, HGNC:25169, Xq22.1, NCBI Gene 114928, Ensembl ENSG00000158301, UniProt Q96D09, gene OMIM 300969, MANE Select NM_001004051.4). The disease name does not say this. "DFNX7" and the OMIM title "deafness, X-linked 7" are serial labels in a series whose other members are different genes (PRPS1/DFNX1, POU3F4/DFNX2, SMPX/DFNX4, AIFM1/DFNX5, COL4A6/DFNX6). Two independent routes confirm the assignment for this specific MONDO/OMIM pair: the HPO annotation file for OMIM:301018 lists NCBIGene:114928 as the single associated gene, and Orphanet 500188 records "Disease-causing germline mutation(s) in" GPRASP2 with validation source PMID 28096187. The MONDO label is more informative than the serial name: **"X-linked external auditory canal atresia-dilated internal auditory canal-facial dysmorphism syndrome."**

The entire human evidence base is one five-generation Chinese pedigree: 4 hemizygous affected males and 2 heterozygous carrier females, all carrying the 2-bp missense change c.1717_1718GC>AA (p.Ala573Asn), reported in 2017 ([PMID: 28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/)) and not replicated by any independent group in the nine years since. Orphanet records a point prevalence below 1 per 1,000,000 with 4 cases worldwide and classifies the condition as a malformation syndrome. The phenotype is congenital bilateral mixed or conductive hearing loss (HP:0000365, 6/6) with external auditory canal atresia (HP:0000413, 4/4), telecanthus (HP:0000506, 4/4), wide nasal bridge, thick eyebrows and ptosis (each 3/4), a dilated internal auditory canal, and normal cognition (intellectual disability 0/4).

The mechanism splits into two branches with different evidence weights. The **cochlear branch** is supported by four experimental studies: GPRASP2 loss increases lysosomal degradation of SMO, which lowers GLI1 and beta-catenin and reduces supporting-cell proliferation and hair-cell formation ([PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/), [PMID: 34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/)); a parallel arm runs through AMPK and DRP1 to spiral ganglion apoptosis ([PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/)); a third runs through NCAM1 loss to ferritinophagy in hair cells ([PMID: 41688572](https://pubmed.ncbi.nlm.nih.gov/41688572/)). The **canal atresia branch**, which carries the larger part of the measured hearing deficit, has no demonstrated mechanism. This investigation located it developmentally: the atretic plate must form during the meatal plate closure and reopening programme of human gestational weeks 6-13, a periderm-dependent process controlled by Grhl3 in mouse ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/)), and no GPRASP2 study has examined any surface ectoderm derivative.

Three computational results constrain the gene-disease assertion and should be carried into any knowledge base entry. gnomAD v4 contains **9 hemizygous adult males carrying truncating GPRASP2 alleles** outside NMD-escape positions, 4 of them passing all filters, which is inconsistent with a fully penetrant simple loss-of-function model despite a pLI of 0.993. GPRASP2 shows **no missense depletion in its folded regions** (188 observed against 193.9 expected, ratio 0.97, one-sided binomial p = 0.33), so AlphaFold structure carries no classification weight here. The independent IMPC Gprasp2 null mouse ran **1,143 statistical tests across 18 procedures and never measured auditory brainstem response**, so the auditory phenotype has never been reproduced outside the discovery group.

---

## 1. Disease information

<i class="fa-solid fa-dna"></i> DFNX7 is an ultra-rare X-linked recessive syndromic hearing loss in which congenital bilateral mixed or conductive deafness occurs with malformation of the external auditory canal, dilation of the internal auditory canal, and periorbital and midface dysmorphism. Cognition is normal. Vestibular symptoms are absent. The MedGen definition, sourced from OMIM, reads: "X-linked deafness-7 (DFNX7) is a congenital form of bilateral mixed or conductive hearing loss, which may be progressive. It is not associated with vestibular symptoms (Xing et al., 2017)."

### Identifiers

| Resource | Identifier | Label or note |
|---|---|---|
| MONDO | MONDO:0044702 | X-linked external auditory canal atresia-dilated internal auditory canal-facial dysmorphism syndrome |
| OMIM (phenotype) | 301018 | Deafness, X-linked 7 |
| OMIM (gene) | 300969 | GPRASP2 |
| Orphanet | ORPHA:500188 | Malformation syndrome typology |
| DOID | DOID:0111738 | |
| MedGen | C4746975 (CUI 1648389) | |
| GARD | GARD:0017926 | |
| UMLS | C4746975 | |
| ICD-10 | H91.8 | Broader attributed code (NTBT) |
| ICD-11 | LD2H.Y | Broader attributed code (NTBT) |
| HGNC | HGNC:25169 | GPRASP2 |
| UniProt | Q96D09 | 838 aa, 93,773 Da |
| Ensembl | ENSG00000158301 | MANE ENST00000483720.7 |
| NCBI Gene | 114928 | chrX:102,712,445-102,717,733 (GRCh38) |

### Synonyms

DFNX7; deafness, X-linked 7; deafness, X-linked 7, X-linked recessive; X-linked external auditory canal atresia-dilated internal auditory canal-facial dysmorphism syndrome (MONDO and Orphanet preferred form).

### Data provenance

<i class="fa-solid fa-triangle-exclamation"></i> All clinical information is derived from a single published pedigree, not from EHR data, a registry, or an aggregated cohort. Every HPO frequency for this disease has a denominator of 4 or 6. No individual-patient data source (DECIPHER, a national rare disease registry, an EHR phenotyping study) contains independent DFNX7 cases. The aggregated resources (OMIM, Orphanet, MedGen, HPO) all trace back to the same report.

---

## 2. Etiology

### Causal factors

The cause is genetic and monogenic: a hemizygous missense variant in GPRASP2 on the X chromosome, maternally transmitted. No environmental, infectious, toxic or multifactorial contribution is reported or plausible given the pedigree structure.

### Genetic risk factors

The only reported causal variant is **c.1717_1718GC>AA, p.Ala573Asn**, a 2-base substitution producing a single amino acid change. It cosegregated with phenotype across four affected males and two carrier females.

> "A 2-bp missense mutation (c.1717_1718GC>AA, p.A573N) in the G protein-coupled receptor associated sorting protein 2 (GPRASP2) gene was identified in four hemizygous male patients and two heterozygous female carriers, which was cosegregated with the clinical phenotypes in this family." ([PMID: 28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/))

Male sex is the dominant risk factor, as expected for an X-linked recessive condition: hemizygous males are affected, and carrier females transmit. Family history is the only usable clinical risk indicator. No susceptibility locus, GWAS signal, or modifier gene has been identified for this disease. No PheGenI or GWAS Catalog entry exists for GPRASP2 in relation to hearing.

### Environmental risk factors

<i class="fa-solid fa-circle-xmark"></i> None identified. CTD, TOXNET and the EPA databases contain no GPRASP2 disease-relevant exposure association. The phenotype is congenital and fully determined at birth, which leaves no postnatal exposure window in which an environmental factor could act on disease occurrence.

### Protective factors

<i class="fa-solid fa-circle-xmark"></i> No genetic or environmental protective factor is known. The one relevant population observation runs in the opposite direction and is informative: 9 hemizygous adult males in gnomAD v4 carry truncating GPRASP2 alleles outside the NMD-escape zone without any recorded severe phenotype. Whether an unidentified modifier protects them, or the alleles simply do not cause the disease, cannot be resolved with the available data.

### Gene-environment interactions

<i class="fa-solid fa-circle-xmark"></i> Not applicable and not reported. One interaction is relevant to management rather than causation: the dilated internal auditory canal creates a surgical hazard (perilymph gusher at stapes surgery, facial nerve stimulation after cochlear implantation), so an iatrogenic intervention interacts with the genetic anatomy. That is covered in sections 10 and 12.

---

## 3. Phenotypes

{{figure:plot_1.png|caption=Phenotype frequency profile of DFNX7 from the HPO annotation set for OMIM:301018. All 13 terms derive from a single pedigree, so denominators are 4 (affected males) or 6 (all variant carriers). Hearing impairment and congenital onset are the only terms scored in all 6.}}

### Full HPO annotation set

| HPO term | Label | Frequency | Type |
|---|---|---|---|
| HP:0000365 | Hearing impairment | 6/6 | Clinical sign, physiological measure |
| HP:0003577 | Congenital onset | 6/6 | Onset modifier |
| HP:0000413 | Atresia of the external auditory canal | 4/4 | Physical malformation |
| HP:0000506 | Telecanthus | 4/4 | Physical malformation, dysmorphism |
| HP:0000431 | Wide nasal bridge | 3/4 | Physical malformation, dysmorphism |
| HP:0000574 | Thick eyebrow | 3/4 | Physical manifestation |
| HP:0000508 | Ptosis | 3/4 | Clinical sign |
| HP:0000402 | Stenosis of the external auditory canal | 2/4 | Physical malformation |
| HP:0000358 | Posteriorly rotated ears | 1/4 | Physical malformation |
| HP:0011480 | Unilateral microphthalmos | 1/4 | Physical malformation |
| HP:0001249 | Intellectual disability | 0/4 | Behavioral and cognitive, absent |
| HP:0001263 | Global developmental delay | 0/4 | Behavioral and cognitive, absent |
| HP:0001419 | X-linked recessive inheritance | n/a | Inheritance modifier |

Additional terms applicable from the clinical description and imaging: HP:0000405 conductive hearing impairment, HP:0000407 sensorineural hearing impairment, HP:0012712 mixed hearing impairment.

### Phenotype characteristics

**Onset** is congenital in all 6 variant carriers (HP:0003577, 6/6). The malformations (canal atresia, telecanthus, microphthalmos) are structural and present at birth by definition. The hearing loss is detectable from the newborn period.

**Severity** cannot be stated as audiometric thresholds, because the published data do not provide a per-patient threshold table in a form reproducible here. The loss is bilateral and mixed or conductive, consistent with an atretic or stenotic canal (6 of 8 ears affected across the 4 males when atresia and stenosis are combined). An atretic external canal alone produces a maximal conductive loss of roughly 50-60 dB.

**Progression**: the MedGen/OMIM definition states the loss "may be progressive," which implies a sensorineural component that worsens with time superimposed on a fixed conductive component. The malformation features are static.

**Frequency confidence**: <i class="fa-solid fa-triangle-exclamation"></i> with n = 4, a 4/4 observation has a Wilson 95% confidence interval of approximately 0.51-1.00, and a 0/4 observation has an upper bound near 0.60. No frequency in this table excludes a substantially different population value.

### Quality of life impact

No EQ-5D, SF-36, PROMIS or disease-specific quality of life instrument has been applied to DFNX7. Per-phenotype impact is inferred from the general literature on the component phenotypes: congenital bilateral hearing loss without early amplification impairs speech and language acquisition and educational attainment; an atretic canal prevents conventional air-conduction amplification and has cosmetic consequences; the facial dysmorphism (telecanthus, ptosis, wide nasal bridge) carries psychosocial impact, and ptosis can restrict the superior visual field. Normal cognition (0/4 intellectual disability) predicts good functional outcome where hearing is habilitated early.

---

## 4. Genetic and molecular information

{{figure:plot_2.png|caption=GPRASP2 population constraint and the composition of its ClinVar evidence. The gene strongly depletes loss-of-function variants (pLI 0.993, LOEUF 0.47) but tolerates missense (o/e 0.86). The 80 Pathogenic ClinVar records are almost entirely large X-chromosome copy number events that overlap the locus.}}

### Causal gene

**GPRASP2**, G protein-coupled receptor associated sorting protein 2, aliases GASP2 and FLJ37327. Cytoband Xq22.1. Gene OMIM 300969. Protein Q96D09, 838 residues, 93,773 Da. InterPro assigns IPR043374 (GPCR-associated sorting protein 1-3) plus armadillo-repeat domains IPR006911, IPR011989 and IPR016024.

### Pathogenic variants

| Variant | Type | Classification | Population frequency | Note |
|---|---|---|---|---|
| c.1717_1718GC>AA, p.Ala573Asn | Missense (2 bp) | Disease-causing in the index family | Absent from gnomAD v4 | The only DFNX7 variant on record |
| NM_001004051.4:c.2363G>T, p.Ser788Ile | Missense | Likely pathogenic (ClinVar, 1 record) | Absent from gnomAD v4 | Not linked to a published DFNX7 case |
| c.789G>C, p.Gln263His | Missense | Conflicting (ClinVar) | AC 50/1,098,224, AF 4.55e-05, 20 hemizygotes | <i class="fa-solid fa-circle-xmark"></i> Too frequent with too many hemizygotes to be pathogenic |
| c.802T>C, p.Ser268Pro | Missense | Conflicting (ClinVar) | AC 45/1,098,240, AF 4.10e-05, 9 hemizygotes | <i class="fa-solid fa-circle-xmark"></i> Same conclusion |

ClinVar returns 283 records for GPRASP2[gene]. Of the 200 summarised: Uncertain significance 85, Pathogenic 80, Likely benign 20, Benign 8, Conflicting 3, Likely pathogenic 2, Benign/Likely benign 1. Inspection of the Pathogenic set shows 44 copy-number losses and 36 copy-number gains spanning tens of megabases of the X chromosome, for example "GRCh37/hg19 Xq21.1-24(chrX:77574432-106660031)x1". These are contiguous-region calls that overlap GPRASP2, not gene-level assertions. **No independently curated pathogenic small variant supports the DFNX7 gene-disease relationship beyond the index family's missense.**

All variants discussed are **germline**. No somatic GPRASP2 variant is relevant to this disease. A separate literature exists on the paralogue GASP-1 as a breast cancer biomarker ([PMID: 21791203](https://pubmed.ncbi.nlm.nih.gov/21791203/)), which concerns a different gene and a different disease and is listed here to prevent conflation.

### Population constraint

gnomAD v4 for ENSG00000158301: observed loss-of-function 10 against 35.97 expected, o/e 0.278 (90% CI 0.172-0.472, LOEUF 0.47), pLI 0.993, LoF Z 3.67. Missense is unconstrained: observed 538 against 626.7 expected, o/e 0.859, missense Z 1.51. Synonymous Z 0.45 confirms the model is calibrated.

{{figure:plot_3.png|caption=Truncating GPRASP2 alleles in gnomAD v4 along the 838-residue protein, with hemizygous male carrier counts. Nine hemizygous males carry truncations outside the last 50 codons, four of them in filter-passing alleles. The DFNX7 index variant p.Ala573Asn is absent from gnomAD.}}

<i class="fa-solid fa-scale-balanced"></i> The constraint statistic and the individual-level data conflict. Among 1,150 retrieved variants (732 missense, 276 synonymous, 18 frameshift, 17 stop-gained), predicted loss of function comprises 35 distinct alleles, total AC 51, with 17 hemizygous male carriers. Restricting to truncations outside the last 50 codons (removing NMD-escape positions such as p.Gln837Ter and p.Ser838ValfsTer20) leaves 29 alleles, AC 34, and **9 hemizygous males**: p.Asn30Ter, p.Glu216Ter, p.Glu396ArgfsTer68, p.Glu438Ter, p.Arg509Ter, p.Arg631Ter, p.His664IlefsTer4, p.Val691TrpfsTer7, p.Ile716TyrfsTer28. Four of these pass all gnomAD filters with no AS_VQSR flag (p.Glu396ArgfsTer68, p.Glu438Ter, p.Arg509Ter, p.Arg631Ter).

Three readings are consistent with the data and are not separable with what exists: DFNX7 penetrance is incomplete; p.Ala573Asn acts by a mechanism other than simple haploinsufficiency (altered GPCR-tail binding specificity rather than absent protein); or the gene-disease assertion rests on a coincidental cosegregating variant in a small pedigree.

### Functional consequence

The published cellular work models GPRASP2 **loss of function** (CRISPR knockout, shRNA knockdown, gene-deficient mouse), and the rescue experiments restore the gene, which supports a loss-of-function mechanism at the cellular level. Whether p.Ala573Asn produces loss of function has never been tested: no functional assay of the index variant exists.

### Modifier genes

<i class="fa-solid fa-circle-xmark"></i> None identified. No modifier screen or second-family comparison has been performed.

### Epigenetic information

No DNA methylation, histone modification or chromatin study of GPRASP2 in relation to this disease exists in ENCODE, Roadmap Epigenomics, MethBase or DiseaseMeth. One epigenetic mechanism is directly relevant and untested: **X-chromosome inactivation skewing in carrier females** (section 9).

### Chromosomal abnormalities

Large Xq21-Xq24 deletions and duplications that span GPRASP2 are recorded in ClinVar and are associated with intellectual disability in neurodevelopmental cohorts. DFNX7 males have normal cognition (HP:0001249 0/4), which separates the single-gene disease from the contiguous-gene deletion phenotype. A study of an apparently balanced t(X;1) carrier with hearing loss mapped the breakpoint about 87 kb upstream of POU3F4 with highly skewed X-inactivation ([PMID: 30289920](https://pubmed.ncbi.nlm.nih.gov/30289920/)), which is a position-effect mechanism at a neighbouring X-linked deafness locus rather than a GPRASP2 observation.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Not applicable.** DFNX7 is a monogenic congenital malformation syndrome.

No environmental factor (toxin, radiation, pollution, occupational exposure) is reported or mechanistically plausible as a cause. CTD contains no disease-relevant GPRASP2 chemical interaction for this phenotype. No lifestyle factor (smoking, diet, exercise, alcohol) has been examined, and none can act on a phenotype that is complete at birth. No infectious agent is implicated; NCBI Taxonomy, ViPR and GIDEON are not applicable here.

One qualification for completeness: the conductive component of hearing loss in a child with an atretic or stenotic canal can be worsened by middle ear effusion and recurrent otitis media, which are environmentally modulated. That is a general paediatric otology consideration, not a DFNX7-specific finding, and it has not been documented in this family.

---

## 6. Mechanism and pathophysiology

### The causal chain

Each step names what it causes next and states its evidence grade.

1. A hemizygous 2-bp missense variant at GPRASP2 residue Ala573 (c.1717_1718GC>AA, Xq22.1) is transmitted from a carrier mother, which **leads to** a single altered GASP2 protein in every cell of an affected male. *Demonstrated by segregation in one family ([PMID: 28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/)); no de novo case and no second family confirm it.*

2. Ala573 sits inside one of the six folded segments of an otherwise 67% disordered protein (residues 562-577, pLDDT 87.6, 87th percentile), so the substitution **is inferred to** alter the folded C-terminal module that GASP proteins use to bind GPCR cytoplasmic tails. *Inferred from AlphaFold AF-Q96D09-F1 and from the GASP C-terminal binding domain mapping of [PMID: 15452121](https://pubmed.ncbi.nlm.nih.gov/15452121/); no structural or binding assay of Ala573Asn exists.*

3. Altered GASP2 function **results in** defective post-endocytic sorting of its client G protein-coupled receptors. *Demonstrated for the GASP family as a class ([PMID: 12142540](https://pubmed.ncbi.nlm.nih.gov/12142540/)); assumed for the Ala573Asn protein specifically.*

4. For the receptor Smoothened, GPRASP2 deficiency **results in** increased lysosomal degradation of SMO protein. *Demonstrated in mouse cochlear organoids ([PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/)). This step contains a paradox: loss of a lysosome-targeting adaptor increases rather than decreases degradation of its client, so GPRASP2 stabilizes SMO rather than degrading it. The biochemistry is shown; the structural basis is not.*

**The chain branches here.**

#### Branch A, the sensorineural component

5A. Reduced SMO protein **leads to** reduced Hedgehog pathway output, with lower GLI1, GLI2 and beta-catenin. *Demonstrated in Gprasp2-knockout HEI-OC1 auditory cells and in cochlear organoids ([PMID: 34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/), [PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/)).*

6A. Reduced Hedgehog output **results in** reduced supporting-cell proliferation and reduced hair-cell formation. *Demonstrated in mouse cochlear organoids ([PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/)).*

7A. In parallel, GPRASP2 deficiency **results in** increased AMPK phosphorylation and activation of the AMPK/DRP1 axis, which **leads to** mitochondrial fission, abnormal mitochondrial membrane potential and apoptosis of spiral ganglion cells. *Demonstrated in primary mouse spiral ganglion cells with shRNA knockdown and rescued by the fission inhibitor Mdivi-1 ([PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/)).*

8A. In a third parallel arm, GPRASP2 binds NCAM1, and its loss **results in** reduced NCAM1, which **leads to** enhanced ferritinophagy and iron-dependent damage in cochlear hair cells. *Demonstrated in Gprasp2-deficient mice ([PMID: 41688572](https://pubmed.ncbi.nlm.nih.gov/41688572/)).*

9A. Hair cell loss and spiral ganglion apoptosis together **lead to** the sensorineural component of the hearing loss and its progression over time. *Demonstrated in mouse; inferred for the human patients, in whom no temporal bone histology exists.*

#### Branch B, the conductive component

5B. By an undemonstrated route, the GPRASP2 variant **leads to** failure of the external auditory canal developmental programme. *Inferred solely from cosegregation. No GPRASP2 study has examined any surface ectoderm derivative.*

6B. The external auditory canal forms in two parts: a superficial primary canal that closes and reopens, and a deeper solid meatal plate that opens later. Closure depends on loss of the periderm, and reopening is triggered by terminal differentiation of the epithelium in a wave. Disruption of either phase **results in** an atretic or stenotic canal. *Demonstrated in mouse genetics and explant culture ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/)); the mouse serial-section anatomy of the meatal plate and fundal extension plate is mapped across 124 ears from E11 to P100 ([PMID: 1927971](https://pubmed.ncbi.nlm.nih.gov/1927971/)).*

7B. In human timing, the first pharyngeal groove appears at week 3.5, the meatal plate forms at weeks 6-9, closure runs at weeks 9-13 and recanalisation from week 15 into the third trimester, so the DFNX7 atretic plate **is fixed within gestational weeks 6-13**. *Inferred from the staged mouse programme mapped onto human embryology; no human DFNX7 embryo has been examined.*

8B. The atretic or stenotic canal **results in** a maximal conductive hearing loss of roughly 50-60 dB, present from birth and static thereafter, and the facial and periorbital dysmorphism **is coincident in time** because telecanthus, wide nasal bridge, ptosis and microphthalmos arise from overlapping midface patterning in the same window. *The conductive physics is standard otology; the shared patterning window is inferred, not demonstrated.*

9. Branch A and Branch B **converge on** the clinical presentation: congenital bilateral mixed hearing loss, 6/6, with the conductive fraction fixed and the sensorineural fraction potentially progressive. *Demonstrated clinically in 4 males ([PMID: 28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/)).*

{{figure:plot_11.png|caption=The DFNX7 causal chain with each step graded by evidence type. Branch B, which carries the larger part of the clinical deficit, has no demonstrated mechanism linking it to GPRASP2.}}

```dot
digraph dfnx7 {
  rankdir=LR;
  "GPRASP2\np.Ala573Asn" -> "Altered folded\nC-terminal module" [style=dashed];
  "Altered folded\nC-terminal module" -> "Defective GPCR\npost-endocytic sorting" [style=dashed];
  "Defective GPCR\npost-endocytic sorting" -> "SMO lysosomal\ndegradation up";
  "SMO lysosomal\ndegradation up" -> "GLI1, GLI2,\nbeta-catenin down";
  "GLI1, GLI2,\nbeta-catenin down" -> "Supporting cell\nproliferation down";
  "Supporting cell\nproliferation down" -> "Hair cell\nformation down";
  "Defective GPCR\npost-endocytic sorting" -> "AMPK-P up,\nDRP1 active";
  "AMPK-P up,\nDRP1 active" -> "Mitochondrial fission,\nSGN apoptosis";
  "Defective GPCR\npost-endocytic sorting" -> "NCAM1 down";
  "NCAM1 down" -> "Ferritinophagy up\nin hair cells";
  "Hair cell\nformation down" -> "Sensorineural\ncomponent";
  "Mitochondrial fission,\nSGN apoptosis" -> "Sensorineural\ncomponent";
  "Ferritinophagy up\nin hair cells" -> "Sensorineural\ncomponent";
  "GPRASP2\np.Ala573Asn" -> "Meatal plate closure /\nreopening failure\n(wk 6-13)" [style=dashed];
  "Meatal plate closure /\nreopening failure\n(wk 6-13)" -> "External canal\natresia or stenosis";
  "External canal\natresia or stenosis" -> "Conductive\ncomponent";
  "Sensorineural\ncomponent" -> "Congenital bilateral\nmixed hearing loss";
  "Conductive\ncomponent" -> "Congenital bilateral\nmixed hearing loss";
}
```

### Molecular pathways

Hedgehog/Smoothened signalling (GO:0007224, KEGG hsa04340) is the demonstrated pathway, acting through SMO protein stability rather than transcriptional regulation. Wnt/beta-catenin is downstream in the organoid data. G protein-coupled receptor signalling (GO:0007186) is the family-level pathway. AMPK signalling feeding mitochondrial fission through DRP1 is the second arm. Ferritinophagy, the selective autophagy of ferritin, is the third.

### Cellular processes

Apoptotic process (GO:0006915) and its positive regulation (GO:0043065) are the dominant demonstrated processes in auditory cells and spiral ganglion neurons. Supporting-cell proliferation is reduced. Post-endocytic receptor sorting, lysosome against recycling endosome, is the molecular function being disturbed. Keratinocyte differentiation (GO:0030216) and programmed cell death in an epithelial cavitation programme (GO:0060662, salivary gland cavitation, the nearest annotated analogue) are the processes implicated in Branch B.

### Protein dysfunction

{{figure:plot_5.png|caption=AlphaFold per-residue confidence across GPRASP2 (AF-Q96D09-F1). The protein is 67% predicted-disordered with six folded segments covering 26.5% of residues, all in the C-terminal half. The DFNX7 index residue Ala573 falls inside the segment at 562-577.}}

The AlphaFold model AF-Q96D09-F1 v6 gives a mean pLDDT of 49.9 across 838 residues: 558 residues (66.6%) below 50, 53 (6.3%) between 50 and 70, 151 (18.0%) between 70 and 90, and 76 (9.1%) at or above 90. Six contiguous segments of at least 8 residues reach pLDDT 70, totalling 222 aa (26.5%), all in the C-terminal half: 562-577, 582-609, 613-625, 630-647, 678-797, 802-828. Ala573 lies in the first of these (pLDDT 87.6, 87.1st percentile). The ClinVar likely-pathogenic residue Ser788 lies in the largest segment (pLDDT 84.6, 82.9th percentile). Both frequency-benign residues lie in disorder: Gln263 at pLDDT 36.4 (46.7th percentile), Ser268 at 33.1 (27.8th percentile).

{{figure:plot_6.png|caption=Negative result. GPRASP2 missense sites from gnomAD v4 show no depletion in predicted-folded regions (188 observed against 193.9 expected, ratio 0.97, one-sided binomial p = 0.33). AlphaFold structure carries no variant classification weight in this gene.}}

<i class="fa-solid fa-circle-xmark"></i> The population-level test is negative. Across all 732 gnomAD missense sites mapped to the model, 188 fall in folded segments against 193.9 expected (ratio 0.97, one-sided binomial p = 0.33). Recurrent missense sites (AC >= 5, n = 153, median pLDDT 35.5) are not significantly less structured than singletons (AC = 1, n = 362, median pLDDT 37.0), Mann-Whitney one-sided p = 0.108. The descriptive observation that both disease-candidate residues sit in the top 15% of the protein by pLDDT while both benign residues sit in disorder is n = 2 per group and would arise by chance roughly a quarter of the time given that 26.5% of residues are folded. It is a weak orthogonal reason to retain p.Ala573Asn as the best candidate, not evidence.

A 67%-disordered protein with a folded C-terminal module fits the GASP family role: the disordered bulk gives low-affinity multivalent contact with GPCR tails, while the folded C-terminal region corresponds to the domain shown to bind receptor tails.

> "Of the two proteins proposed to target receptors for lysosomal degradation, sorting nexin 1 (SNX1) bound 10 and the C-terminal domain of G protein-coupled receptor-associated sorting protein bound 23 of the 59 tail proteins." ([PMID: 15452121](https://pubmed.ncbi.nlm.nih.gov/15452121/))

### Metabolic, immune and biochemical changes

Iron homeostasis is the one metabolic process directly implicated: enhanced ferritinophagy in Gprasp2-deficient mouse hair cells releases iron and damages the cells ([PMID: 41688572](https://pubmed.ncbi.nlm.nih.gov/41688572/)). Mitochondrial energy metabolism is implicated indirectly through abnormal membrane potential and AMPK activation, which is itself an energy-sensing response ([PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/)). No immune or inflammatory mechanism is reported. No enzyme deficiency or ion channel defect is involved; the biochemical lesion is in a trafficking adaptor.

### Tissue damage mechanisms

Apoptosis is the demonstrated mode of cell loss in both hair cells and spiral ganglion neurons, with mitochondrial damage visible on TEM and Bcl2/Bax/caspase-3 changes in the knockout cell line. Iron-mediated oxidative damage follows ferritinophagy. The conductive lesion is developmental failure, not tissue damage.

### Molecular profiling

{{figure:plot_7.png|caption=GPRASP2 single-cell expression from the Human Protein Atlas alongside the size of the DFNX7 evidence base. Expression is neuron-enriched and broadly distributed; the clinical evidence base is 4 affected individuals.}}

RNA-seq of Gprasp2-knockout HEI-OC1 cells showed apoptosis pathway enrichment with downregulation of Smo, Gli1 and Gli2 ([PMID: 34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/)). Human Protein Atlas for ENSG00000158301 records low tissue specificity and detection in many tissues, with single-cell classification "Group enriched" (specificity score 4): other brain neurons 43.2 nCPM, brain inhibitory neurons 27.1, brain excitatory neurons 21.9, oligodendrocyte progenitor cells 11.4; neuronal cells 43.2 against glial cells 11.4. Within brain, single-nuclei specificity is low with detection in all cell types. UniProt records brain expression for Q96D09. Mouse Gprasp2 is highly expressed in multiple cochlear structures ([PMID: 28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/)) with specific high expression in the spiral ganglion ([PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/)).

<i class="fa-solid fa-triangle-exclamation"></i> No proteomics, metabolomics, lipidomics, spatial transcriptomics, multi-omics or CRISPR screen dataset exists for this disease. No human reference atlas samples fetal branchial arch or otic tissue, so the absence of craniofacial expression signal is uninformative rather than contradictory.

### Suggested ontology terms for this section

GO biological process: GO:0007186 G protein-coupled receptor signaling pathway, GO:0007224 smoothened signaling pathway, GO:0006915 apoptotic process, GO:0043065 positive regulation of apoptotic process, GO:0042472 inner ear morphogenesis, GO:0060122 inner ear receptor cell stereocilium organization, GO:0030216 keratinocyte differentiation, GO:0060662 salivary gland cavitation.

CL cell types: CL:0000589 cochlear inner hair cell, CL:0000601 cochlear outer hair cell, CL:0000855 sensory hair cell, CL:0002490 organ of Corti supporting cell, CL:0011113 spiral ganglion neuron, CL:0000078 peridermal cell, CL:0000312 keratinocyte, CL:0000540 neuron.

CHEBI: CHEBI:63053 purmorphamine, CHEBI:7507 neomycin.

---

## 7. Anatomical structures affected

### Organ level

The **ear** (UBERON:0001690) is the primary organ affected, across all three divisions. The external ear contributes the atretic or stenotic **external acoustic meatus** (UBERON:0001352) and posteriorly rotated pinnae. The middle ear (UBERON:0001756) with its auditory ossicles (UBERON:0001686, stapes UBERON:0001687) and tympanic membrane (UBERON:0002364) carries the conductive transmission that an atretic canal interrupts. The inner ear contributes the dilated **internal acoustic meatus** (UBERON:0011859), the cochlea (UBERON:0001844), cochlear labyrinth (UBERON:0002499), cochlear duct (UBERON:0001855), spiral organ of Corti (UBERON:0002227) and cochlear ganglion (UBERON:0000395).

Secondary structures: the orbit and periorbital soft tissue (telecanthus, ptosis, unilateral microphthalmos), the nasal bridge and the eyebrow. The developmental origins are the **1st arch pharyngeal cleft** (UBERON:0005872) and the otic placode (UBERON:0003069).

Body systems: sensory (auditory) and craniofacial/skeletal. The nervous system is involved at the level of the cochlear ganglion. The vestibular system is spared.

### Tissue and cell level

Epithelial tissue is implicated in two places: the surface-ectoderm-derived **periderm** (UBERON:0003055) with its peridermal cells (CL:0000078) and keratinocytes (CL:0000312), which control canal closure and reopening; and the sensory epithelium of the organ of Corti. Neural tissue is affected in the spiral ganglion. Bone is affected in the atresia plate and in the walls of the dilated internal auditory canal.

Cell populations: cochlear inner hair cells (CL:0000589), cochlear outer hair cells (CL:0000601), organ of Corti supporting cells (CL:0002490), spiral ganglion neurons (CL:0011113).

### Subcellular level

GO cellular components relevant to GPRASP2 function: lysosome (GO:0005764), early endosome (GO:0005769), plasma membrane (GO:0005886), mitochondrion (GO:0005739), dendrite (GO:0030425), synapse (GO:0045202). The lysosome and early endosome are where the sorting decision is made; the mitochondrion is where the DRP1 fission arm acts.

### Localization and lateralization

The hearing loss is **bilateral** in all affected males. Canal involvement is bilateral when atresia and stenosis are counted together (6 of 8 ears). Microphthalmos is **unilateral** in the one patient showing it (HP:0011480, 1/4), which makes the ocular involvement asymmetric in a condition that is otherwise symmetric.

---

## 8. Temporal development

{{figure:plot_10.png|caption=Human ear development timeline in weeks of gestation, with the week 6-13 window shaded in which the DFNX7 external canal atresia must arise. The published GPRASP2 functional studies all address post-mitotic cochlear cell biology outside this window.}}

### Onset

**Congenital** (HP:0003577, 6/6). The onset pattern is structural and fixed at birth. There is no acute, subacute or insidious phase. The hearing loss is detectable on newborn screening.

### Progression

Two components behave differently. The conductive component from canal atresia is **static** from birth, since the atresia plate is a formed structure. The sensorineural component "may be progressive" per the OMIM/MedGen definition, which matches a mechanism of ongoing hair cell and spiral ganglion loss. No longitudinal audiometry series has been published for this family, so progression rate is not quantified.

Disease duration is **chronic and lifelong**. There are no stages in the oncological or degenerative sense, and no staging system applies. No remission occurs spontaneously; the only improvement available is treatment-induced through amplification, implantation or surgical canal reconstruction.

### Critical periods

| Window | Process | Relevance |
|---|---|---|
| Week 3.5 | First pharyngeal groove appears | Earliest point at which the canal lineage is specified |
| Weeks 6-9 | Meatal plate forms | <i class="fa-solid fa-clock"></i> Within the window in which DFNX7 atresia is fixed |
| Weeks 9-13 | Primary canal closure, periderm loss | Grhl3-dependent in mouse; the demonstrated control point |
| Week 15 to third trimester | Recanalisation by terminal epithelial differentiation | Failure here gives stenosis rather than full atresia |
| Birth to about 6 months | Auditory habilitation window | <i class="fa-solid fa-arrow-right"></i> The only clinically actionable window |

> "The more superficial part of the canal forms from an open primary canal that closes and then reopens. In contrast, the deeper part of the canal forms from an extending solid meatal plate that opens later." ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/))

> "Closure and fusion of the primary canal was linked to loss of periderm, with failure in periderm formation in Grhl3 mutant mice associated with premature closure of the canal. Conversely, inhibition of cell death in the periderm resulted in an arrest of closure. Once closed, re-opening of the canal occurred in a wave, triggered by terminal differentiation of the epithelium." ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/))

<i class="fa-solid fa-triangle-exclamation"></i> Any gene therapy aimed at the conductive component would need to act before week 13 of gestation, which is outside any realistic therapeutic window. A successful GPRASP2 gene replacement could address at most the sensorineural fraction of the loss.

---

## 9. Inheritance and population

### Epidemiology

Orphanet 500188 records a **point prevalence class of below 1 per 1,000,000**, worldwide, validated, and a case count of 4 (prevalence type "Cases/families", qualification "Case(s)", ValMoy 4.0, source PMID 28096187). Incidence has never been estimated and cannot be from a single pedigree. Orphanet classifies the typology as "Malformation syndrome", which matches the canal atresia and facial dysmorphism and indicates the primary lesion is developmental patterning of the ear rather than degeneration.

### Inheritance

**X-linked recessive** (HP:0001419) per the HPO annotation and OMIM. Affected individuals are hemizygous males; mothers are obligate carriers.

<i class="fa-solid fa-lightbulb"></i> **The HPO denominator structure suggests manifesting carrier females.** Exactly two of the 13 HPO terms carry a denominator of 6: hearing impairment (6/6) and congenital onset (6/6). The other ten all carry a denominator of 4. The pedigree comprises 4 affected males and 2 carrier females, so 6 and 4 map onto those two groups exactly. The reading is that hearing was assessed in all 6 variant carriers and was abnormal in all 6, while the malformation and dysmorphism features were scored only in the 4 males. If correct, the 2 carrier females have hearing impairment without canal atresia or facial features, which makes DFNX7 an X-linked condition with manifesting heterozygotes and means the HP:0001419 recessive annotation understates carrier risk for genetic counselling.

This inference comes from denominator arithmetic, not from a sex-stratified statement in the annotation file, and needs confirmation against the primary clinical table. A mechanism exists in comparable X-linked craniofacial-deafness conditions:

> "Carrier females were asymptomatic and presented with skewed X-chromosome inactivation, indicating silencing of the pathogenic allele." ([PMID: 37277488](https://pubmed.ncbi.nlm.nih.gov/37277488/), Gustavson syndrome, RBMX)

> "Segregation analysis and X-inactivation studies in carrier females provided supportive evidence that the GPC4 variants caused the condition." ([PMID: 30982611](https://pubmed.ncbi.nlm.nih.gov/30982611/), Keipert syndrome, GPC4)

Skewing toward the mutant allele in cochlear tissue would produce hearing loss in a heterozygote. No X-inactivation study has been published for GPRASP2.

### Penetrance and expressivity

<i class="fa-solid fa-scale-balanced"></i> Penetrance within the pedigree is complete for hearing impairment (6/6) and for canal atresia among males (4/4). Across the population it cannot be complete for simple loss of function, because 9 hemizygous males in gnomAD v4 carry truncating alleles outside the NMD-escape zone. Expressivity is variable for the dysmorphic features (wide nasal bridge 3/4, ptosis 3/4, posteriorly rotated ears 1/4, microphthalmos 1/4) and consistent for hearing impairment and telecanthus.

Genetic anticipation: not applicable; this is not a repeat expansion disorder. Germline mosaicism: not reported. Founder effect: none identified; the index variant is absent from gnomAD v4 entirely. Consanguinity: not a factor in X-linked recessive transmission and not reported in this family.

**Carrier frequency**: the index variant has a population frequency of zero in gnomAD v4 (over 1,098,000 alleles). Any gene-level carrier frequency estimate would be meaningless given that the only pathogenic allele on record is a private family variant.

### Population demographics

One family of Chinese ancestry is the entire reported population. Sex ratio among affected individuals in that family is 4 males to 0 fully affected females, consistent with X-linked recessive expectation, with 2 carrier females whose hearing status is discussed above. No geographic clustering, ethnic predisposition or variant-specific geographic distribution can be stated. Age distribution spans a five-generation pedigree, but the condition is congenital, so prevalence does not vary with age, and there is no reported mortality effect.

---

## 10. Diagnostics

### Clinical tests

| Test | Role in DFNX7 | NCIT |
|---|---|---|
| Pure tone and bone conduction audiometry | Establishes the mixed pattern and quantifies the air-bone gap | NCIT:C60916 Bone Conduction Assessment |
| Auditory brainstem response | Threshold estimation in neonates and infants | NCIT:C184949 Auditory Brainstem Response |
| High resolution temporal bone CT | <i class="fa-solid fa-microscope"></i> The diagnostic imaging test: shows the atresia plate, canal stenosis, ossicular status and the dilated internal auditory canal | NCIT:C17204 Computed Tomography |
| MRI internal auditory canal | Cochlear nerve presence, inner ear morphology | |
| Otoscopy | Documents atresia or stenosis directly | |
| Vestibular testing | <i class="fa-solid fa-circle-xmark"></i> Expected normal; abnormality points away from DFNX7 | |

<i class="fa-solid fa-circle-xmark"></i> **No laboratory test, biomarker, enzyme assay, biopsy or pathology finding is diagnostic.** No circulating or tissue biomarker exists for DFNX7. No histopathology has been reported from any affected individual. Electrophysiology outside ABR (EEG, EMG, ECG, nerve conduction) has no role.

### Genetic testing

<i class="fa-solid fa-dna"></i> **The recommended route is whole exome or whole genome sequencing with a hearing-loss virtual panel**, interpreted against the imaging and dysmorphology. GPRASP2 is present on X-exome and large hearing-loss panels and absent from small targeted panels, so a negative small-panel result does not exclude the diagnosis.

Yield data for the testing route:

> "48% (50/105) of patients were genetically diagnosed. We identified pathogenic and likely pathogenic variants in 26 different genes, and the most frequently mutated genes were GJB2, USH2A and STRC." ([PMID: 38224868](https://pubmed.ncbi.nlm.nih.gov/38224868/))

In that cohort of bilateral congenital or early-onset sensorineural hearing loss, 40% of the diagnoses were syndromic. A Portuguese cohort using WES targeted to a 158-gene hearing loss panel reached 21.1% (15/71) causative plus 8.5% (6/71) presumptive ([PMID: 35580552](https://pubmed.ncbi.nlm.nih.gov/35580552/)), which brackets the realistic yield range.

**Single gene testing** of GPRASP2 is appropriate only for cascade testing within a family with a known variant. **Chromosomal microarray** has a defined negative role: it detects the large Xq21-Xq24 deletions that overlap GPRASP2 and cause intellectual disability, which is a different phenotype, and it will not detect the 2-bp missense that causes DFNX7. **Karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing** have no role.

<i class="fa-solid fa-triangle-exclamation"></i> Variant interpretation caution for this gene: GPRASP2 tolerates missense (o/e 0.86) and carries hemizygous truncations in healthy adult males. A truncating GPRASP2 variant found incidentally should not be reported as causing DFNX7 without matching ear malformation and dysmorphism. Any GPRASP2 allele above roughly 1e-5 with hemizygotes, such as p.Gln263His and p.Ser268Pro, should be classified benign, which resolves those two ClinVar conflicts.

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> Not applicable. No RNA sequencing, proteomic, metabolomic, epigenomic or liquid biopsy diagnostic exists or is in development for this disease.

### Clinical criteria and differential diagnosis

No formal diagnostic criteria exist. The practical criteria are: congenital bilateral mixed or conductive hearing loss in a male, external auditory canal atresia or stenosis, dilated internal auditory canal on CT, telecanthus and midface dysmorphism, normal cognition, normal vestibular function, and a hemizygous GPRASP2 variant with maternal transmission.

**The principal differential is DFNX2 (POU3F4, Xq21, OMIM 304400)**, which is far more common and shares congenital mixed hearing loss in males with a dilated internal auditory canal.

| Feature | DFNX7 (GPRASP2) | DFNX2 (POU3F4) |
|---|---|---|
| Hearing loss | Congenital mixed or conductive | Congenital mixed, SNHL component progressive |
| External auditory canal | <i class="fa-solid fa-circle-check"></i> Atretic or stenotic (6/8 ears) | Normal |
| Internal auditory canal | Dilated | Dilated lateral IAC |
| Cochlear modiolus | Not reported absent | Absent, with IAC-cochlea communication |
| Facial dysmorphism | <i class="fa-solid fa-circle-check"></i> Telecanthus 4/4, wide nasal bridge, thick eyebrows, ptosis | Absent |
| Vestibular function | Normal | Dysfunction, with delayed motor milestones |
| Cognition | Normal (0/4 ID) | Normal |
| Stapes gusher risk | Anatomically plausible, not reported | Documented |

The DFNX2 imaging signature in 4 patients comprised absent cochlear modiolus, direct communication between the internal auditory canal and the cochlear inner cavity, dilated lateral IAC, enlarged labyrinthine facial nerve canal and superior vestibular nerve canal, hypertrophic Bill's bar, thickened stapes footplate and absent fissura ante fenestram:

> "The absence of a cochlear modilous with a dilated lateral IAC and thickened stapes footplate were the remarkable features observed with imaging these in X-linke" ([PMID: 25175280](https://pubmed.ncbi.nlm.nih.gov/25175280/))

> "The consequence of these anomalies is a congenital mixed hearing loss, the sensorineural component of which progresses over time. Affected males can also present with vestibular dysfunction that is associated with delayed developmental motor milestones." ([PMID: 16365218](https://pubmed.ncbi.nlm.nih.gov/16365218/))

Carrier females in DFNX2 show milder versions of the same imaging features ([PMID: 24424552](https://pubmed.ncbi.nlm.nih.gov/24424552/)), and a POU3F4 missense has been used for prenatal diagnosis in a Chinese family with the typical DFNX2 phenotype ([PMID: 21193157](https://pubmed.ncbi.nlm.nih.gov/21193157/)). <i class="fa-solid fa-arrow-right"></i> Clinically: test POU3F4 first in a boy with congenital mixed loss and a dilated IAC. Consider DFNX7 when the external canal is atretic or stenotic, midface and periorbital dysmorphism is present, and vestibular function is normal. Genotype makes the final distinction.

Other conditions to exclude: isolated congenital aural atresia and microtia (non-syndromic, no X-linked transmission); Treacher Collins syndrome and other first and second arch syndromes (mandibular hypoplasia present); branchio-oto-renal syndrome (renal involvement, branchial fistulae); contiguous Xq22 deletion syndromes (intellectual disability present); X-linked syndromes with facial dysmorphism and deafness such as Ohdo syndrome (MED12, intellectual disability and blepharophimosis present, [PMID: 38655688](https://pubmed.ncbi.nlm.nih.gov/38655688/)) and ATRX-related mental retardation-hypotonic facies syndrome (severe intellectual disability, [PMID: 35962714](https://pubmed.ncbi.nlm.nih.gov/35962714/)).

### Screening

Universal newborn hearing screening detects the hearing loss. No DFNX7-specific newborn or carrier screening programme exists, and none is justified at a prevalence below 1 per 1,000,000. Cascade testing of at-risk female relatives in a known family is appropriate.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-solid fa-circle-check"></i> **DFNX7 does not affect survival.** No mortality, reduced life expectancy or disease-specific death has been reported. The pedigree spans five generations, which is itself evidence of normal reproductive survival and transmission. No survival rate, mortality rate or life expectancy figure is applicable.

### Morbidity and function

Morbidity is confined to sensory disability and its developmental consequences. Without early habilitation, congenital bilateral hearing loss impairs speech and language acquisition, literacy and educational attainment. With early amplification, outcomes are governed by the degree of residual sensorineural loss, because the conductive component is largely correctable. Normal cognition (0/4 intellectual disability, 0/4 global developmental delay) is the strongest positive prognostic feature.

<i class="fa-solid fa-circle-xmark"></i> No EQ-5D, SF-36, PROMIS, ICF or disease-specific quality of life measure has been applied to DFNX7 or to any GPRASP2 carrier.

### Disease course and complications

The conductive component is static. The sensorineural component "may be progressive" per the OMIM/MedGen definition, with no quantified rate. Recognised complications relate to the anatomy and to intervention rather than to the disease progressing on its own: an atretic canal predisposes to difficulty with cerumen and to cholesteatoma in a stenotic canal; a dilated internal auditory canal creates the perilymph gusher hazard at stapes surgery and the facial nerve stimulation hazard after cochlear implantation.

Recovery potential: the conductive loss is substantially recoverable with bone conduction amplification or successful canal reconstruction. The sensorineural loss is not recoverable with current treatment and is addressed by amplification or implantation.

### Prediction

Age at habilitation is the dominant modifiable prognostic factor. The size of the sensorineural fraction of the loss determines the ceiling of benefit from conductive correction. Middle ear and ossicular anatomy on CT determines whether atresiaplasty is feasible. <i class="fa-solid fa-circle-xmark"></i> No prognostic biomarker exists, molecular or otherwise.

---

## 12. Treatment

<i class="fa-solid fa-triangle-exclamation"></i> **No DFNX7-specific therapy exists.** No clinical trial, approved drug or published treatment series addresses this disease. The single clinical report describes genetics and phenotype, not intervention. Management is the generic pathway for congenital mixed hearing loss with aural atresia, and the ordering below is driven by the anatomy.

### Treatment pathway

| Intervention | Rationale in DFNX7 | NCIT term |
|---|---|---|
| Bone conduction hearing device, bone-anchored | <i class="fa-solid fa-arrow-right"></i> First line. An atretic canal makes an air-conduction aid useless | NCIT:C185117 Bone-anchored Hearing Aid |
| Conventional hearing aid | Only where the canal is patent or after successful canaloplasty | NCIT:C183182 Hearing Aid |
| Canaloplasty or atresiaplasty | Considered where CT shows favourable middle ear and ossicular anatomy | NCIT:C15329 Surgical Procedure |
| Cochlear implantation | Reserved for a severe or progressive sensorineural component | NCIT:C157820 Cochlear Implant |
| Cochlear implant revision | For electrode misplacement or facial nerve stimulation | NCIT:C219863 Cochlear Implant Revision Surgery |
| Speech and language therapy | Standard for congenital hearing loss | |
| Genetic counselling | X-linked risk assessment, carrier testing, family planning | NCIT:C15240 Genetic Counseling |
| Gene therapy | <i class="fa-solid fa-circle-xmark"></i> Preclinical only, mouse explants | NCIT:C15238 Gene Therapy |

### Surgical cautions

Two cautions transfer from DFNX2 on anatomical grounds, since the dilated internal auditory canal is the shared substrate. Neither has been reported in a DFNX7 patient.

> "Because of the risks of stapes surgery in X-linked deafness, recognition of the characteristic imaging features of these disorders is important." ([PMID: 24424552](https://pubmed.ncbi.nlm.nih.gov/24424552/))

> "Computed tomography was performed revealing a dilated internal auditory meatus and the cochlear implant electrode was found to be protruding into the fallopian canal at the level of the geniculate ganglion." ([PMID: 27863625](https://pubmed.ncbi.nlm.nih.gov/27863625/))

Management of that complication was straightforward: "Inactivation of electrodes 1 and 19-21 successfully abated facial nerve stimulation." ([PMID: 27863625](https://pubmed.ncbi.nlm.nih.gov/27863625/))

<i class="fa-solid fa-arrow-right"></i> Avoid stapes surgery. Obtain preoperative CT before any middle ear procedure. Anticipate facial nerve stimulation after implantation and plan electrode mapping accordingly.

### Pharmacotherapy and pharmacogenomics

<i class="fa-solid fa-circle-xmark"></i> No drug treats DFNX7. No pharmacogenomic interaction involving GPRASP2 is recorded in PharmGKB or CPIC, and GPRASP2 is not an FDA pharmacogenomic biomarker. The GASP family interacts with antipsychotic-induced receptor degradation: GASP-1 binds the 5-HT7 receptor and regulates clozapine- and olanzapine-mediated degradation ([PMID: 25706089](https://pubmed.ncbi.nlm.nih.gov/25706089/)). That concerns the paralogue and has no established DFNX7 relevance.

### Experimental and preclinical

Three rescue agents have worked in cell or explant models, all targeting the cochlear arm only.

> "In neomycin-treated mouse cochlear explant, the smoothened agonist (SAG) recured the HC loss and further facilitated AAV-ie-Gprasp2 to promote the proliferation of SCs and formation of HCs." ([PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/))

Purmorphamine, a smoothened agonist (CHEBI:63053), rescued apoptosis in Gprasp2-knockout HEI-OC1 cells ([PMID: 34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/)). Mdivi-1, a mitochondrial fission inhibitor, rescued spiral ganglion cell apoptosis ([PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/)).

Inner ear AAV gene replacement has reached clinical trials for other deafness genes but not GPRASP2:

> "novel strategies such as adeno-associated virus (AAV)-based gene replacement therapy, CRISPR/Cas-mediated gene editing systems, and lipid nanoparticle (LNP)-delivered mRNA therapeutics have demonstrated partial restoration of auditory function in animal models of hereditary hearing impairment involving genes such as TMC1, OTOF, and GJB2, with some approaches having advanced to clinical trial stages" ([PMID: 42503939](https://pubmed.ncbi.nlm.nih.gov/42503939/))

<i class="fa-solid fa-triangle-exclamation"></i> Even a successful GPRASP2 gene therapy would address at most the sensorineural fraction of the loss. It would not correct an already-formed atresia plate, which is fixed by gestational week 13.

No NCT identifier exists for any DFNX7 trial. No cell therapy, RNA-based therapy, targeted therapy or immunotherapy applies. No treatment response rate or adverse event profile can be given, because no treatment series has been published.

---

## 13. Prevention

### Primary prevention

<i class="fa-solid fa-circle-xmark"></i> **Not available for the genetic cause.** A germline X-linked variant transmitted from a carrier mother cannot be prevented by risk factor modification, vaccination, diet, behaviour or environmental intervention. The only primary prevention available to a family with a known GPRASP2 variant is reproductive: preimplantation genetic testing for monogenic disorders (PGT-M), prenatal diagnosis by chorionic villus sampling or amniocentesis, donor gametes, or the decision not to have biological children. All require that the family variant is already identified. The precedent for prenatal diagnosis in an analogous X-linked deafness family exists in the POU3F4 literature ([PMID: 21193157](https://pubmed.ncbi.nlm.nih.gov/21193157/)).

### Secondary prevention

Universal newborn hearing screening is the operative secondary prevention measure. It detects the hearing loss in the first days of life and triggers the diagnostic pathway, which allows habilitation within the window in which speech and language outcomes are determined. No DFNX7-specific screening programme exists or is warranted at this prevalence.

### Tertiary prevention

Preventing complications in a diagnosed individual means: early and consistent amplification to prevent language delay; preoperative CT before any middle ear procedure to prevent a perilymph gusher; awareness of facial nerve stimulation risk at cochlear implant mapping; surveillance of a stenotic canal for cholesteatoma; and audiological follow-up to detect progression of the sensorineural component.

### Genetic screening and counselling

<i class="fa-solid fa-dna"></i> Cascade carrier testing of at-risk female relatives is the standard action once a family variant is known. Counselling points for an X-linked recessive condition: a carrier mother has a 50% chance of transmitting to each child, giving a 50% risk of an affected son and a 50% risk of a carrier daughter; an affected father transmits the variant to all daughters (obligate carriers) and no sons.

<i class="fa-solid fa-triangle-exclamation"></i> The counselling must be qualified by the manifesting-carrier question raised in section 9. If the HPO denominator reading is correct and both carrier females in the index family have hearing impairment, carrier daughters should receive audiological assessment rather than reassurance, and the standard X-linked recessive script understates their risk. This qualification rests on denominator arithmetic and needs confirmation against the primary clinical table.

### Not applicable

Immunization, public health interventions (sanitation, vector control, health education), environmental interventions, behavioural interventions and prophylactic medication have no role in a monogenic congenital malformation syndrome.

---

## 14. Other species and natural disease

{{figure:plot_9.png|caption=GPRASP2 ortholog amino acid identity classified by NCBI lineage membership in Mammalia (taxid 40674). Mammals (n = 74) have median 81.1% identity; non-mammalian Ensembl calls (n = 74) have median 19.4%, Mann-Whitney one-sided p = 2.9e-25. The low-identity calls are armadillo-fold matches, not GASP-family orthologs.}}

{{figure:plot_8.png|caption=GPRASP2 ortholog sequence identity across vertebrate groups from Ensembl Compara, with model organism options for DFNX7. The identity gap between insectivores (68.6%) and ray-finned fishes (19.5%) marks the boundary of the GASP family.}}

### Taxonomy and orthology

<i class="fa-solid fa-circle-check"></i> **GPRASP2 orthologs exist only in mammals.** Ensembl Compara returns 148 orthology calls for ENSG00000158301 across 141 species (71 one2one, 70 one2many, 7 many2many). Classifying every species by NCBI lineage membership in Mammalia (taxid 40674) resolved all 141: mammalian calls (n = 74) have median 81.1% amino acid identity to human GPRASP2 (range 59.5-99.2, none below 50%), non-mammalian calls (n = 74) have median 19.4% (range 4.3-80.7, only 2 above 50%), Mann-Whitney one-sided p = 2.9e-25, U = 5429.

| Group (NCBI blast_name) | n | Median identity to human |
|---|---|---|
| Primates | 19 | 95.7% |
| Whales and dolphins | 6 | 82.8% |
| Rabbits and hares | 1 | 81.8% |
| Carnivores | 10 | 81.3% |
| Even-toed ungulates | 9 | 80.7% |
| Odd-toed ungulates | 2 | 80.0% |
| Rodents | 16 | 76.8% |
| Bats | 5 | 74.7% |
| Insectivores | 2 | 68.6% |
| Ray-finned fishes | 66 | 19.5% |
| Lampreys | 1 | 18.6% |
| Frogs and toads | 2 | 18.3% |
| Chimaeras | 1 | 17.9% |
| Nematodes | 1 | 15.9% |
| Hagfishes | 1 | 4.3% |

Named orthologs with NCBI Taxon IDs: chimpanzee *Pan troglodytes* (NCBITaxon:9598) 99.2%, rhesus macaque *Macaca mulatta* (NCBITaxon:9544) 96.2%, pig *Sus scrofa* (NCBITaxon:9823) 82.5%, dog *Canis lupus familiaris* (NCBITaxon:9615) 81.5%, cattle *Bos taurus* (NCBITaxon:9913) 80.7%, cat *Felis catus* (NCBITaxon:9685) 80.0%, rat *Rattus norvegicus* (NCBITaxon:10116) 76.0%, mouse *Mus musculus* (NCBITaxon:10090) 75.1%.

**No ortholog is called in opossum (*Monodelphis domestica*), platypus (*Ornithorhynchus anatinus*) or chicken (*Gallus gallus*).** NCBI Datasets returns 175 GPRASP2 orthologs, every one a mammal, with no zebrafish, chicken, Xenopus, Drosophila or C. elegans entry. The low-identity non-mammalian calls (*Xenopus tropicalis* 20.1%, zebrafish 18.6%, *C. elegans* 15.9%, all one2many) match the shared armadillo fold (IPR006911, IPR011989, IPR016024) and not the GASP-family domain IPR043374. The GASP family is a eutherian innovation on the X chromosome.

### Mouse ortholog identifier

**Gprasp2**, NCBI GeneID 245607, ENSMUSG00000072966, chromosome X 134,739,396-134,745,480, **MGI:2442071**.

<i class="fa-solid fa-triangle-exclamation"></i> Identifier correction recorded during this investigation: MGI:1920591, used at an earlier stage, is a different gene. Its MGI description concerns lymphocyte counts and B and T cell proliferation. That identifier is withdrawn.

### Natural disease in other species

<i class="fa-solid fa-circle-xmark"></i> **OMIA contains no GPRASP2 entry.** Three routes were attempted: OLS4 search with ontology=omia returned 0 hits for GPRASP2 and Gprasp2, and NCBI E-utilities rejected db=omia as an invalid database name. No naturally occurring GPRASP2-associated disease is recorded in any companion animal, livestock species or wildlife population. No breed association exists, so no VBO identifier applies. The veterinary relevance of this gene is zero on current evidence.

### Comparative biology

Comparative pathology cannot be assessed, because the only animal phenotype on record is in engineered mouse lines, and the two existing lines disagree (section 15). Evolutionary conservation of the mechanism is bounded by the orthology result: whatever GASP2 does for mammalian hearing, it cannot be studied in any non-mammalian system, because no non-mammalian system has the gene.

### Transmission

<i class="fa-solid fa-circle-xmark"></i> Not applicable. DFNX7 is a germline genetic disease with no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

{{figure:plot_4.png|caption=IMPC phenotyping coverage for the Gprasp2 null mouse line. Eighteen procedures and 1,143 statistical tests were run. Auditory brainstem response was never performed, so the auditory phenotype was never directly measured in the independent line.}}

### Available models

| Model | Type | Source | Phenotype |
|---|---|---|---|
| Gprasp2 em1(IMPC)J mouse | Null, CRISPR-derived | IMPC / KOMP | Decreased bone mineral content, increased alkaline phosphatase. No ABR performed |
| Gprasp2-deficient mouse | Gene-deficient | [PMID: 41688572](https://pubmed.ncbi.nlm.nih.gov/41688572/) | Hearing loss, depression-like behaviour, disordered cochlear hair cell rows, reduced NCAM1, enhanced ferritinophagy |
| Gprasp2-knockout HEI-OC1 cells | CRISPR/Cas9 cell line | [PMID: 34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/) | Apoptosis enrichment, Smo/Gli1/Gli2 down, mitochondrial damage on TEM |
| Primary mouse spiral ganglion cells, Gprasp2 shRNA | Knockdown, primary culture | [PMID: 39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/) | Increased apoptosis, reduced viability, abnormal mitochondrial morphology and membrane potential |
| Mouse cochlear organoids | Overexpression and deficiency | [PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/) | Hedgehog-dependent supporting cell proliferation, beta-catenin-dependent hair cell formation |

<i class="fa-solid fa-circle-xmark"></i> **Zebrafish, chick, Drosophila, C. elegans and yeast cannot model this gene**, because none carries a GASP-family ortholog (section 14). Mouse and rat are the only tractable systems, and only mouse has targeted alleles. No rat model, no iPSC-derived model and no human organoid model of DFNX7 exists. No induced (drug, surgical, environmental) model applies.

### The IMPC negative result

<i class="fa-solid fa-circle-xmark"></i> The independent IMPC line generated 1,143 statistical results across 18 procedures: Acoustic Startle and PPI, Body Composition DEXA, Body Weight, Clinical Chemistry, Combined SHIRPA and Dysmorphology, ECG, Electroretinography, Eye Morphology, Fear Conditioning, Grip Strength, Gross Pathology, Heart Weight, Hematology, IPGTT, Light-Dark, Open Field and X-ray. **Auditory brainstem response was not among them: 0 ABR results.**

The only two significant genotype-phenotype calls are decreased bone mineral content relative to body weight (p = 9.2e-06) and increased circulating alkaline phosphatase (p = 3.6e-07), both in homozygotes. Acoustic startle and prepulse inhibition were measured in both hemizygotes and homozygotes across 11 parameters with none reaching significance (lowest p = 0.169 for PPI3 in hemizygotes; global PPI p = 0.40 and 0.61 in homozygotes). SHIRPA and dysmorphology produced no significant craniofacial call.

**What this does and does not establish.** It does not refute the hearing phenotype, because thresholds were never measured and prepulse inhibition is a coarse proxy insensitive to a mild-to-moderate conductive loss. It does rule out, on a standardized pipeline, a gross craniofacial or outer ear malformation in the null mouse, which is exactly the part of the human phenotype that the published cochlear mechanisms do not explain.

<i class="fa-solid fa-lightbulb"></i> The two positive IMPC calls point at bone turnover. The human phenotype includes a bony atresia plate and a dilated bony internal auditory canal. That link is a hypothesis generated in this investigation, not a demonstrated one.

### Phenotype recapitulation

| Human feature | Mouse recapitulation |
|---|---|
| Hearing impairment | <i class="fa-solid fa-scale-balanced"></i> Reported in the discovery group's line; never measured in the independent IMPC line |
| External auditory canal atresia | <i class="fa-solid fa-circle-xmark"></i> Not reported in either line; IMPC dysmorphology negative |
| Telecanthus, midface dysmorphism | <i class="fa-solid fa-circle-xmark"></i> Not reported; IMPC dysmorphology negative |
| Dilated internal auditory canal | <i class="fa-solid fa-circle-question"></i> Not assessed; would require micro-CT |
| Disordered hair cell rows | <i class="fa-solid fa-circle-check"></i> Demonstrated in the discovery line |
| Normal cognition | Consistent; IMPC fear conditioning and open field negative |
| Depression-like behaviour | <i class="fa-solid fa-triangle-exclamation"></i> Reported in mouse, not reported in human patients |

### Model limitations

The mouse models capture the cochlear cell biology and none of the external ear or craniofacial phenotype that defines the syndrome in the MONDO label. The two mouse lines disagree on the auditory phenotype, and the disagreement cannot be resolved because the line that is negative never ran the test. No model reproduces the human p.Ala573Asn missense; all are knockouts or knockdowns, which model loss of function in a gene whose disease mechanism is a missense change of unknown functional consequence.

### Research applications

What the existing models can study: post-endocytic GPCR sorting in auditory cells, Hedgehog-dependent supporting cell proliferation and hair cell regeneration, mitochondrial dynamics in spiral ganglion neurons, iron handling in hair cells, and AAV-mediated cochlear gene delivery. What they cannot currently study: the external canal, the craniofacial phenotype, the missense mechanism, and carrier female biology.

### Resources

MGI (MGI:2442071), IMPC, KOMP, IMSR for strain availability, EMMA and MMRRC for distribution. Alliance of Genome Resources aggregates the mouse annotations. <i class="fa-solid fa-triangle-exclamation"></i> IMSR strain-level counts could not be retrieved during this investigation, because findmice.org/fetch returned HTML rather than JSON despite format=json, so the resource is cited without a count.

---

## Mechanistic model and interpretation

The coherent reading of all 14 findings is that **DFNX7 is named after the wrong feature, and the literature has followed the name.** The serial label "deafness, X-linked 7" points at a cochlear deafness gene. All four functional studies went to the cochlea. The feature present in 4 of 4 affected males, and the feature that gives the disease its MONDO label, is a canal that failed to open.

That misdirection has a measurable consequence. The sensorineural branch of the mechanism has four papers, three cell systems, a mouse line and three rescue agents. The conductive branch, which contributes the larger share of the clinical hearing deficit, has no experiment at all. Its developmental window (gestational weeks 6-13), its tissue (surface ectoderm periderm), its control genes in mouse (Grhl3) and its cellular programme (closure by periderm loss, reopening by terminal differentiation in a wave) are all characterised in the ear development literature ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/), [PMID: 1927971](https://pubmed.ncbi.nlm.nih.gov/1927971/)), and GPRASP2 has never been placed in any of them.

Six independent lines of evidence push in the same direction, toward caution about the gene-disease assertion itself.

| Test | Result | Reading |
|---|---|---|
| Hemizygous truncations in gnomAD v4 | 9 males outside NMD escape, 4 filter-passing | <i class="fa-solid fa-triangle-exclamation"></i> Simple LoF is not fully penetrant |
| Missense depletion in folded regions | 188 obs / 193.9 exp, ratio 0.97, p = 0.33 | <i class="fa-solid fa-circle-xmark"></i> No structural constraint signal; AlphaFold adds no classification weight |
| ClinVar "Pathogenic" composition | 80 records, 44 CN losses + 36 CN gains spanning Xq21-Xq24 | <i class="fa-solid fa-triangle-exclamation"></i> The count is an artefact of large CNVs overlapping the locus |
| IMPC auditory testing | 1,143 tests, 0 ABR | <i class="fa-solid fa-circle-question"></i> The phenotype has never been independently reproduced |
| Ortholog distribution | Mammals only, p = 2.9e-25 | Mouse and rat are the only options; no rapid developmental model |
| HPO denominators | 2 terms at /6, 10 at /4 | <i class="fa-solid fa-lightbulb"></i> Carrier females may manifest hearing loss |

None of these refutes GPRASP2 as the causal gene. Together they define it as a **limited-evidence gene-disease assertion**: one family, one variant, nine years without replication, a missense change in a missense-tolerant gene, with healthy hemizygous nulls in the population. The ACMG case rests heavily on cosegregation in a pedigree of six, with supporting functional work that models a different variant class (knockout) in a different tissue (cochlea) from the defining phenotype (canal atresia).

The counterweight is real and should not be understated. Mouse Gprasp2 is highly expressed in cochlear structures and specifically in the spiral ganglion. Four separate experimental systems from the discovery group converge on apoptosis and Hedgehog disruption in auditory cells. The index residue Ala573 falls in one of only six folded islands in a 67%-disordered protein, in the same C-terminal region that binds GPCR tails. Those are coherent, and they explain a sensorineural phenotype well.

### Upstream and downstream

Upstream: the missense variant, the altered folded C-terminal module, and defective post-endocytic GPCR sorting. The sorting defect is the single branch point from which everything else follows. Midstream: SMO protein stability, AMPK phosphorylation and NCAM1 levels, which are three parallel client-level consequences. Downstream: Hedgehog transcriptional output, mitochondrial fission, ferritinophagy, and the apoptotic and proliferative changes they produce in hair cells, supporting cells and spiral ganglion neurons. The conductive branch has no identified midstream step, which is the shape of the gap.

### The paradox worth recording

GPRASP2 is a lysosomal sorting adaptor. Its loss **increases** lysosomal degradation of SMO rather than decreasing it ([PMID: 39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/)). For this client, GPRASP2 stabilizes the receptor rather than degrading it, which inverts the canonical GASP function established for the delta opioid receptor:

> "Disruption of the DOR-GASP interaction through receptor mutation or overexpression of a dominant negative fragment of GASP inhibited receptor trafficking to lysosomes and promoted recycling." ([PMID: 12142540](https://pubmed.ncbi.nlm.nih.gov/12142540/))

The biochemistry is demonstrated; the structural basis of the inversion is not. It matters for therapeutic design, because a strategy built on the assumption that GPRASP2 degrades its clients would push SMO in the wrong direction.

---

## Evidence base

### Primary disease and gene papers

| PMID | How it supports or challenges the findings |
|---|---|
| [28096187](https://pubmed.ncbi.nlm.nih.gov/28096187/) | <i class="fa-solid fa-book-open"></i> The source of every clinical fact, every HPO annotation and every Orphanet record for this disease. Establishes GPRASP2 as causal by cosegregation in 4 males and 2 carriers. *"This study presented a novel X-linked SHL combined with unique and unrecognised clinical features, and a missense variation of GPRASP2 was first identified to be implicated in X-linked SHL."* The single-family design is also the principal limitation. Human clinical |
| [34418635](https://pubmed.ncbi.nlm.nih.gov/34418635/) | Confirms the gene assignment within the same group and establishes the Hedgehog arm: *"The key molecules in Hh signaling pathway (Smo, Gli1, Gli2) were detected to be down-regulated in Gprasp2-KO HEI-OC1 cells."* In vitro, auditory cell line |
| [39675768](https://pubmed.ncbi.nlm.nih.gov/39675768/) | Gives the molecular step from adaptor to pathway: *"GPRASP2 deficiency resulted in increased lysosomal degradation of SMO protein, leading to decreased expression of β-catenin and the Hedgehog pathway transcription factor GLI1."* Also the only gene replacement experiment, confined to mouse explants. Model organism and ex vivo |
| [39253164](https://pubmed.ncbi.nlm.nih.gov/39253164/) | Defines the mitochondrial arm: *"Our study further revealed that this deficiency resulted in increased phosphorylation of AMPK and activation of the AMPK/DRP1 pathway, promoting SGCs apoptosis."* Primary mouse cells |
| [41688572](https://pubmed.ncbi.nlm.nih.gov/41688572/) | Defines the iron arm and supplies the only whole-animal auditory phenotype: *"GPRASP2 binds to NCAM1. Gprasp2 deficiency decreased NCAM1 level and further enhanced ferritinophagy in cochlear hair cells."* and *"we generated Gprasp2-deficient mice and found that they exhibited a hearing loss phenotype and depression-like behaviors."* Also quantifies how thin this disease category is: *"The GPRASP2 gene mutation is one of only three deafness genes identified to be implicated in X-linked recessive syndromic hearing loss (SHL) to date."* Model organism |

### GASP family function

| PMID | Contribution |
|---|---|
| [12142540](https://pubmed.ncbi.nlm.nih.gov/12142540/) | Establishes the canonical family function that GPRASP2 belongs to, the upstream molecular role in the chain: *"Disruption of the DOR-GASP interaction through receptor mutation or overexpression of a dominant negative fragment of GASP inhibited receptor trafficking to lysosomes and promoted recycling."* In vitro |
| [15452121](https://pubmed.ncbi.nlm.nih.gov/15452121/) | Localises receptor-tail binding to the C-terminal domain, which is the folded region containing both Ala573 and Ser788: *"the C-terminal domain of G protein-coupled receptor-associated sorting protein bound 23 of the 59 tail proteins."* In vitro |
| [20693822](https://pubmed.ncbi.nlm.nih.gov/20693822/) | Reviews GASP-1-dependent sorting of 7TM GPCRs to the lysosomal pathway, notes that GASP-1 directly affects signalling capacity, and that in vivo relevance has begun to be verified in animal models. Review |
| [17635908](https://pubmed.ncbi.nlm.nih.gov/17635908/) | Shows that alteration of receptor C termini exposes determinants with affinity for GASP binding and consequently targets receptors for degradation, the family-level analogue of a change in sorting specificity. In vitro |
| [20174469](https://pubmed.ncbi.nlm.nih.gov/20174469/) | Dysbindin co-immunoprecipitates with GASP-1 and with HRS, a core ESCRT component, placing the family in the lysosomal sorting machinery. In vitro |
| [20102549](https://pubmed.ncbi.nlm.nih.gov/20102549/) | GASP-1 regulates both post-endocytic trafficking and signalling of the viral GPCR US28, showing the family affects signalling output and not only receptor fate. In vitro |
| [25706089](https://pubmed.ncbi.nlm.nih.gov/25706089/) | GASP-1 binds the 5-HT7 receptor and regulates clozapine-mediated degradation. Paralogue; no established DFNX7 relevance |
| [21791203](https://pubmed.ncbi.nlm.nih.gov/21791203/) | GASP-1 as a breast cancer serum and tumour biomarker. Different gene, different disease; listed to prevent conflation |

### Differential diagnosis and clinical management

| PMID | Contribution |
|---|---|
| [25175280](https://pubmed.ncbi.nlm.nih.gov/25175280/) | The POU3F4/DFNX2 imaging signature that overlaps with DFNX7 and must be distinguished from it. Human clinical, n = 4 |
| [16365218](https://pubmed.ncbi.nlm.nih.gov/16365218/) | Establishes progressive mixed loss plus vestibular dysfunction in DFNX2, the latter being the discriminating feature absent in DFNX7. Human clinical |
| [24424552](https://pubmed.ncbi.nlm.nih.gov/24424552/) | States the perilymph gusher caution for X-linked deafness with dilated internal auditory canals and documents carrier female imaging findings. Human clinical |
| [27863625](https://pubmed.ncbi.nlm.nih.gov/27863625/) | Documents facial nerve stimulation after cochlear implantation into a dilated internal auditory meatus and its management by electrode deactivation. Human clinical, case report |
| [21193157](https://pubmed.ncbi.nlm.nih.gov/21193157/) | Prenatal diagnosis in a Chinese POU3F4 family with the typical DFNX2 phenotype, the reproductive precedent for an X-linked deafness family. Human clinical |
| [38224868](https://pubmed.ncbi.nlm.nih.gov/38224868/) | Quantifies the diagnostic route: *"48% (50/105) of patients were genetically diagnosed."* with 40% of diagnoses syndromic. Human clinical |
| [35580552](https://pubmed.ncbi.nlm.nih.gov/35580552/) | A 158-gene WES panel reached 21.1% (15/71) causative in a Portuguese cohort, bracketing the yield range. Human clinical |
| [42503939](https://pubmed.ncbi.nlm.nih.gov/42503939/) | Places GPRASP2 behind the gene therapy frontier: TMC1, OTOF and GJB2 have reached clinical trials. Review |

### Ear canal development

| PMID | Contribution |
|---|---|
| [33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/) | <i class="fa-solid fa-lightbulb"></i> The decisive paper for Branch B. Defines the two-part canal programme and names periderm loss and Grhl3 as the demonstrated control point. Model organism, mouse genetics and explant culture |
| [1927971](https://pubmed.ncbi.nlm.nih.gov/1927971/) | Maps the meatal plate and fundal extension plate across 124 mouse ears from E11 to P100, giving the anatomical substrate and the zone structure of canal and tympanic membrane epithelium. Model organism |
| [1743874](https://pubmed.ncbi.nlm.nih.gov/1743874/) | Traces human tympanic membrane epithelial migration pathways to the first branchial groove fundus and to the growth of the meatal plate. Human and mouse developmental anatomy |

### X-linked carrier mechanism comparators

| PMID | Contribution |
|---|---|
| [37277488](https://pubmed.ncbi.nlm.nih.gov/37277488/) | Gustavson syndrome, RBMX: *"Carrier females were asymptomatic and presented with skewed X-chromosome inactivation, indicating silencing of the pathogenic allele."* The mechanism test not yet done in DFNX7 |
| [30982611](https://pubmed.ncbi.nlm.nih.gov/30982611/) | Keipert syndrome, GPC4: *"Segregation analysis and X-inactivation studies in carrier females provided supportive evidence that the GPC4 variants caused the condition."* The comparator study design |
| [38655688](https://pubmed.ncbi.nlm.nih.gov/38655688/) | X-linked Ohdo syndrome, MED12, with blepharophimosis, cleft palate and deafness; the X chromosome carrying the mutant allele was 100% inactivated in carrier mothers. Differential diagnosis and carrier mechanism |
| [35962714](https://pubmed.ncbi.nlm.nih.gov/35962714/) | ATRX mental retardation-hypotonic facies syndrome, characterised by severe intellectual disability, dysmorphic facies and a skewed X-inactivation pattern in carrier women. Differential diagnosis |
| [30289920](https://pubmed.ncbi.nlm.nih.gov/30289920/) | A t(X;1) carrier with hearing loss, highly skewed X-inactivation and a breakpoint about 87 kb upstream of POU3F4, showing a long-range position effect mechanism at a neighbouring X-linked deafness locus |
| [33281559](https://pubmed.ncbi.nlm.nih.gov/33281559/) | TBC1D24 genotype-phenotype correlation inferred from spatial proximity of affected residues in a structural model, the methodological analogue of the pLDDT analysis performed here. Human clinical plus computational |
| [26978271](https://pubmed.ncbi.nlm.nih.gov/26978271/) | DUX4 transgenic mice with impaired hearing above 8 kHz, an X-linked mouse model precedent for measuring hearing by frequency rather than by startle proxy. Model organism |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **One family is the entire human evidence base.** Four affected males and two carrier females, reported in 2017, with no independent replication in nine years. Every phenotype frequency has a denominator of 4 or 6, so every 95% confidence interval spans most of the 0-1 range. A 4/4 observation has a lower bound near 0.51; a 0/4 observation has an upper bound near 0.60, which means the 0/4 for intellectual disability does not exclude a low-frequency cognitive phenotype.

<i class="fa-solid fa-triangle-exclamation"></i> **The index variant has never been functionally tested.** No binding assay, no sorting assay, no knock-in mouse carries p.Ala573Asn. All functional work models knockout or knockdown. A missense in a missense-tolerant gene (o/e 0.86, missense Z 1.51) is weak ACMG evidence on its own. The cDNA notation should be read from the primary report rather than restated from secondary sources; it was not independently verified in this investigation.

<i class="fa-solid fa-triangle-exclamation"></i> **Nine hemizygous males in gnomAD v4 carry truncating GPRASP2 alleles** outside the NMD-escape zone, four of them in filter-passing alleles, which is inconsistent with a fully penetrant simple loss-of-function model. gnomAD excludes severe paediatric disease but does not exclude congenital hearing loss with normal cognition, so these individuals could plausibly be affected and unascertained. That possibility cannot be tested without phenotype data that gnomAD does not provide.

<i class="fa-solid fa-triangle-exclamation"></i> **Branch B has no demonstrated mechanism.** The external auditory canal atresia, present in 4 of 4 affected males and named in the MONDO label, is linked to GPRASP2 by cosegregation alone. No GPRASP2 study has examined the first pharyngeal groove, the periderm, the meatal plate or any surface ectoderm derivative. Human Protein Atlas shows no craniofacial or ectodermal enrichment, though no human reference atlas samples fetal branchial arch tissue, so that absence is uninformative rather than contradictory.

<i class="fa-solid fa-triangle-exclamation"></i> **The independent mouse never had its hearing measured.** The IMPC line ran 1,143 tests across 18 procedures with 0 ABR results. The discovery group's separate line reports hearing loss. The disagreement is unresolvable with current data, because the negative line did not run the test, and prepulse inhibition is too coarse a proxy for a mild-to-moderate conductive loss.

<i class="fa-solid fa-triangle-exclamation"></i> **The manifesting-carrier conclusion is an inference from denominator arithmetic**, not from a sex-stratified statement in the HPO annotation file. It needs confirmation against the primary clinical table in PMID 28096187. No X-inactivation study has been performed in any GPRASP2 carrier.

<i class="fa-solid fa-triangle-exclamation"></i> **No audiometric thresholds, no longitudinal data, no quality of life measure, no treatment series.** Progression rate is asserted qualitatively ("may be progressive") with no supporting numbers. No DFNX7 patient's response to any intervention has been published.

**Data retrieval failures recorded for transparency.** OMIA was unreachable by three routes (OLS4 with ontology=omia returned 0 hits; NCBI E-utilities rejected db=omia as invalid), so "OMIA contains no GPRASP2 entry" is a conclusion by absence. The IMPC allele2 Solr core returned a JSON decode error, so allele-level detail came from the genotype-phenotype and statistical-result cores instead. IMSR findmice.org/fetch returned HTML despite format=json, so no strain counts are given.

<i class="fa-solid fa-triangle-exclamation"></i> **Ontology identifier caution for knowledge base population.** All 54 candidate identifiers assembled for this entry resolve in OLS4 as live, non-obsolete terms, but label inspection exposed six that are semantically wrong for their intended slot: NCIT:C15190 is Needle Biopsy (hearing aid intended), NCIT:C15313 is Radiation Therapy (cochlear implant intended), NCIT:C50113 is Power Lamp Device (bone conduction device intended), NCIT:C15325 is Skin Transplantation (canaloplasty intended), UBERON:0005427 is corneal primordium (first pharyngeal cleft intended), CL:0002252 is epithelial cell of esophagus (periderm intended). Four of eleven guessed NCIT identifiers were wrong in this way. An existence check validates all of them. Identifiers must be resolved by label search, not guessed.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Measure ABR in the IMPC Gprasp2 null mouse.** This is the cheapest decisive experiment available, and it remains undone nine years after the disease was described. The line exists, the colony infrastructure exists, and ABR is a standard IMPC pipeline procedure that was simply not run. A positive result reproduces the auditory phenotype in an independent laboratory and converts a single-group claim into a replicated one. A negative result with adequate power is equally informative about the gene-disease assertion. The DUX4 transgenic study ([PMID: 26978271](https://pubmed.ncbi.nlm.nih.gov/26978271/)) shows the frequency-resolved design to use, since an X-linked model there showed loss confined to frequencies above 8 kHz.

<i class="fa-solid fa-microscope"></i> **2. Examine the external auditory canal of Gprasp2 null mice at E13 to E18 and at P0.** Serial sectioning of the meatal plate region, with periderm markers and Grhl3 expression, tests Branch B directly. The mouse canal programme is mapped in detail across 124 ears ([PMID: 1927971](https://pubmed.ncbi.nlm.nih.gov/1927971/)) and the genetic control points are defined ([PMID: 33093151](https://pubmed.ncbi.nlm.nih.gov/33093151/)). IMPC dysmorphology is a gross external assessment and would miss a deep canal stenosis entirely. Add micro-CT of the temporal bone to test for a dilated internal auditory canal, which has never been assessed in any mouse.

<i class="fa-solid fa-dna"></i> **3. Build a p.Ala573Asn knock-in mouse.** Every existing model is a knockout. A knock-in tests whether the actual human variant produces the phenotype, which matters because the gnomAD hemizygous truncations suggest simple loss of function is not the mechanism. If the knock-in is affected and the knockout is not, the variant acts by altered binding specificity, which would explain the population data.

<i class="fa-solid fa-vial"></i> **4. Assay p.Ala573Asn directly.** Co-immunoprecipitation of mutant and wild-type GASP2 against SMO and NCAM1, plus a sorting assay measuring SMO lysosomal degradation in cells expressing each allele. This is a weeks-long in vitro experiment that supplies the PS3 functional evidence the ACMG case currently lacks. The C-terminal tail library approach of [PMID: 15452121](https://pubmed.ncbi.nlm.nih.gov/15452121/) gives a ready-made panel against which to compare mutant and wild-type binding breadth.

<i class="fa-solid fa-magnifying-glass"></i> **5. Find a second family.** Query GeneMatcher, DECIPHER, the 100,000 Genomes Project and large hearing-loss sequencing cohorts for rare GPRASP2 variants in males with congenital aural atresia and mixed hearing loss. A single additional unrelated proband with a matching phenotype would move the assertion from limited to moderate evidence. Reciprocally, the phenotype description should be circulated to otology clinics, since congenital aural atresia with telecanthus in a male with a maternal family history is a recognisable presentation.

<i class="fa-solid fa-heart-pulse"></i> **6. Re-examine the two carrier females.** Formal audiometry, temporal bone CT and X-inactivation analysis on blood and, if obtainable, buccal tissue. This tests the manifesting-carrier inference drawn from the HPO denominators and changes the genetic counselling script if confirmed. The study design precedent exists in GPC4-related Keipert syndrome ([PMID: 30982611](https://pubmed.ncbi.nlm.nih.gov/30982611/)) and RBMX-related Gustavson syndrome ([PMID: 37277488](https://pubmed.ncbi.nlm.nih.gov/37277488/)).

<i class="fa-solid fa-table"></i> **7. Reclassify the two ClinVar conflicting variants.** p.Gln263His (AF 4.55e-05, 20 hemizygotes) and p.Ser268Pro (AF 4.10e-05, 9 hemizygotes) are too frequent with too many hemizygous carriers to be pathogenic for an ultra-rare condition. Submitting a benign classification with the hemizygote counts resolves both conflicts and removes two false leads from clinical reporting pipelines.

<i class="fa-solid fa-chart-column"></i> **8. Test the bone turnover hypothesis.** The two significant IMPC calls are decreased bone mineral content (p = 9.2e-06) and increased alkaline phosphatase (p = 3.6e-07). The human phenotype includes a bony atresia plate and a dilated bony internal auditory canal. Micro-CT of the temporal bone in the null mouse, with osteoblast and osteoclast markers, tests whether a bone phenotype rather than an epithelial one produces the canal findings. This is a hypothesis generated in this investigation with no supporting evidence beyond the coincidence of the two observations.

---

## Appendix: validated ontology term set

All identifiers below were checked against OLS4 and resolve to live, non-obsolete terms with the labels given.

**Phenotype (HPO):** HP:0000365 hearing impairment, HP:0000405 conductive hearing impairment, HP:0000407 sensorineural hearing impairment, HP:0012712 mixed hearing impairment, HP:0000413 atresia of the external auditory canal, HP:0000402 stenosis of the external auditory canal, HP:0000506 telecanthus, HP:0000431 wide nasal bridge, HP:0000574 thick eyebrow, HP:0000508 ptosis, HP:0000358 posteriorly rotated ears, HP:0011480 unilateral microphthalmos, HP:0003577 congenital onset, HP:0001419 X-linked recessive inheritance.

**Anatomy (UBERON):** UBERON:0001690 ear, UBERON:0001352 external acoustic meatus, UBERON:0005872 1st arch pharyngeal cleft, UBERON:0002364 tympanic membrane, UBERON:0001756 middle ear, UBERON:0001686 auditory ossicle bone, UBERON:0001687 stapes bone, UBERON:0011859 internal acoustic meatus, UBERON:0001844 cochlea, UBERON:0002499 cochlear labyrinth, UBERON:0001855 cochlear duct, UBERON:0002227 spiral organ of cochlea, UBERON:0000395 cochlear ganglion, UBERON:0003069 otic placode, UBERON:0003055 periderm.

**Cell types (CL):** CL:0000589 cochlear inner hair cell, CL:0000601 cochlear outer hair cell, CL:0000855 sensory hair cell, CL:0002490 organ of Corti supporting cell, CL:0011113 spiral ganglion neuron, CL:0000078 peridermal cell, CL:0000312 keratinocyte, CL:0000540 neuron.

**Cellular components (GO):** GO:0005764 lysosome, GO:0005769 early endosome, GO:0005886 plasma membrane, GO:0005739 mitochondrion, GO:0030425 dendrite, GO:0045202 synapse.

**Biological processes (GO):** GO:0007186 G protein-coupled receptor signaling pathway, GO:0007224 smoothened signaling pathway, GO:0006915 apoptotic process, GO:0043065 positive regulation of apoptotic process, GO:0042472 inner ear morphogenesis, GO:0060122 inner ear receptor cell stereocilium organization, GO:0030216 keratinocyte differentiation, GO:0060662 salivary gland cavitation.

**Chemicals (CHEBI):** CHEBI:63053 purmorphamine, CHEBI:7507 neomycin.

**Interventions (NCIT):** NCIT:C183182 Hearing Aid, NCIT:C185117 Bone-anchored Hearing Aid, NCIT:C157820 Cochlear Implant, NCIT:C219863 Cochlear Implant Revision Surgery, NCIT:C15329 Surgical Procedure, NCIT:C15240 Genetic Counseling, NCIT:C15238 Gene Therapy, NCIT:C184949 Auditory Brainstem Response, NCIT:C17204 Computed Tomography, NCIT:C101295 Whole Exome Sequencing, NCIT:C60916 Bone Conduction Assessment.

**Disease:** MONDO:0044702 X-linked external auditory canal atresia-dilated internal auditory canal-facial dysmorphism syndrome.

**Withdrawn after label inspection:** NCIT:C15190 (Needle Biopsy), NCIT:C15313 (Radiation Therapy), NCIT:C50113 (Power Lamp Device), NCIT:C15325 (Skin Transplantation), UBERON:0005427 (corneal primordium), CL:0002252 (epithelial cell of esophagus), MGI:1920591 (an unrelated gene).

---

## Figure index

| Figure | Content |
|---|---|
| plot_1.png | DFNX7 phenotype frequency profile from HPO |
| plot_2.png | GPRASP2 constraint and ClinVar evidence composition |
| plot_3.png | Hemizygous truncating alleles in gnomAD v4 |
| plot_4.png | IMPC phenotyping coverage, ABR not performed |
| plot_5.png | AlphaFold pLDDT profile of GPRASP2 |
| plot_6.png | Missense sites against pLDDT, negative depletion test |
| plot_7.png | Single-cell expression and evidence base size |
| plot_8.png | Ortholog identity by vertebrate group |
| plot_9.png | Mammal against non-mammal ortholog identity |
| plot_10.png | Human ear development timeline with the week 6-13 window |
| plot_11.png | The graded causal chain |

## Evidence source summary

| Evidence type | Papers | Count |
|---|---|---|
| Human clinical | 28096187, 25175280, 16365218, 24424552, 27863625, 21193157, 38224868, 35580552, 37277488, 30982611, 38655688, 35962714, 30289920, 33281559 | 14 |
| Model organism | 41688572, 39675768, 39253164, 33093151, 1927971, 26978271 | 6 |
| In vitro | 34418635, 12142540, 15452121, 17635908, 20174469, 20102549, 25706089, 21791203 | 8 |
| Review | 42503939, 20693822 | 2 |
| Developmental anatomy, human and mouse | 1743874 | 1 |
| Computational (performed in this investigation) | gnomAD v4 constraint and hemizygote counts; AlphaFold pLDDT analysis; Ensembl Compara with NCBI lineage orthology; IMPC Solr query; OLS4 ontology validation | 5 analyses |


## Artifacts

- [OpenScientist final report](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 2](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](X-linked_Syndromic_Hearing_Loss_7-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 31 |
| On topic | 10 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25175280` *(abstract only)*: "The absence of a cochlear modilous with a dilated lateral IAC and thickened stapes footplate were the remarkable features observed with imaging these in X-linke"
  - closest text in source: "CONCLUSIONS: The absence of a cochlear modilous with a dilated lateral IAC and thickened stapes footplate were the remarkable features observed with imaging these in X-linked non-syndromic deafness patients with a POU3F4 mutation"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:25706089` (4 mentions) - Downregulation of 5-HT7 Serotonin Receptors by the Atypical Antipsychotics Clozapine and Olanzapine. Role of Motifs in the C-Terminal Domain and Interaction with GASP-1.
  - shared terms: cell
- `PMID:20693822` (1 mention) - G protein-coupled receptor-associated sorting protein 1 regulates the postendocytic sorting of seven-transmembrane-spanning G protein-coupled receptors.
  - shared terms: cell
- `PMID:20102549` (1 mention) - The G-protein coupled receptor associated sorting protein GASP-1 regulates the signalling and trafficking of the viral chemokine receptor US28.
  - shared terms: none

Weighed against this report's own most characteristic terms: `gprasp2`, `class`, `fa-solid`, `loss`, `hearing`, `canal`, `dfnx7`, `auditory`, `phenotype`, `mouse`, `cochlear`, `cell`, `gene`, `carrier`, `disease`, `variant`, `x-linked`, `family`, `exist`, `atresia`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 89 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 34 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0044702` (3 mentions) - the report calls it "MONDO"; MONDO calls it **X-linked external auditory canal atresia-dilated internal auditory canal-facial dysmorphism syndrome**
- `DOID:0111738` (1 mention) - the report calls it "DOID"; DOID calls it **X-linked deafness 7**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001419` - called "X-linked recessive inheritance", "X-linked recessive"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `ORPHA`, `GARD`, `MGI`.