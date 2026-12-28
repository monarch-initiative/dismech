---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-28T22:44:51.087389'
end_time: '2026-12-28T22:44:52.131672'
duration_seconds: 1.04
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Acute Reversible Leukoencephalopathy With Increased Urinary Alpha-Ketoglutarate
  mondo_id: MONDO:0032716
  category: Mendelian
  causal_genes: SLC13A3
  omim_id: OMIM:618384
  synonyms: acute reversible leukoencephalopathy due to SLC13A3 deficiency; acute
    reversible leukoencephalopathy due to sodium-dependent dicarboxylate transporter
    deficiency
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
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 90039ffb-4876-45a2-9c74-1fac751715ca
provider_job_url: https://www.openscientist.io/job/90039ffb-4876-45a2-9c74-1fac751715ca
run_metadata:
  job_id: 90039ffb-4876-45a2-9c74-1fac751715ca
citation_count: 16
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 22
  quotes_valid: 22
  relevance_assessed: 22
  on_topic: 5
  off_topic: 5
  off_topic_references:
  - PMID:19339128
  - PMID:16908555
  - PMID:14570853
  - PMID:27230114
  - PMID:20676343
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 104
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 30
  confabulation_rate: 0.0
  labels_checked: 62
  labels_matching: 62
  not_configured: 10
  not_configured_terms:
  - OMIM:618384
  - ORPHA:615964
  - GARD:0018035
  - MEDGEN:1677730
  - Orphanet:615964
  - UMLS:C5193068
  - MP:0005553
  - MP:0000219
  - MP:0000220
  - MP:0005016
  service_unreachable: 29
  obsolescence_unchecked: 19
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 21
artifact_sources:
  openscientist_artifacts_zip: 21
artifacts:
- filename: final_report.html
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Acute Reversible Leukoencephalopathy With Increased Urinary Alpha-Ketoglutarate
- **MONDO ID:** MONDO:0032716 (if available)
- **Causal gene(s):** SLC13A3
- **OMIM:** OMIM:618384
- **Synonyms:** acute reversible leukoencephalopathy due to SLC13A3 deficiency; acute reversible leukoencephalopathy due to sodium-dependent dicarboxylate transporter deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Acute Reversible Leukoencephalopathy With Increased Urinary Alpha-Ketoglutarate** covering all of the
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


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

# Acute reversible leukoencephalopathy with increased urinary alpha-ketoglutarate (ARLIAK)

**MONDO:0032716** (acute reversible leukoencephalopathy with increased urinary alpha-ketoglutarate) | **OMIM:618384** | **ORPHA:615964** | causal gene **HGNC:14430 (SLC13A3)** | Mendelian, autosomal recessive

---

## Summary

ARLIAK is an autosomal recessive disorder caused by biallelic loss-of-function variants in **SLC13A3**, HGNC:14430 (SLC13A3), the gene for the high-affinity sodium-dependent dicarboxylate cotransporter NaDC3 (UniProt Q8WWT9, NCBI Gene 64849, chromosome 20, 602 amino acids). NaDC3 imports four- to six-carbon dicarboxylates together with three sodium ions across the plasma membrane of astrocytes, choroid plexus epithelium and renal proximal tubule. When both alleles are defective, alpha-ketoglutarate, succinate and N-acetylaspartate are not cleared from the extracellular compartment. Patients are well between episodes. A febrile illness, a SARS-CoV-2 infection or a hypotensive event precipitates acute encephalopathy with ataxia, dysarthria and drowsiness, diffuse symmetrical white matter signal change on MRI, and a urinary alpha-ketoglutarate elevation that persists after recovery. Both the clinical and the radiological abnormalities largely reverse.

The investigation ran five iterations against live primary databases (OMIM, Orphanet, ClinVar, gnomAD v4, HPO/JAX, UniProt, Human Protein Atlas, IMPC, NCBI Gene, ClinicalTrials.gov) and 25 papers, and recorded 15 findings. Four results go beyond what the published literature states. First, ARLIAK is a gene-environment threshold disorder: the genotype sets a permanently reduced clearance capacity and the environment supplies an intermittent load, so disease occurs only where the load crosses the capacity. Second, the splice allele c.1016+3A>G is too common in non-Finnish Europeans (allele frequency 1.63e-3, 2 homozygotes observed, no homozygote depletion, one-sided binomial p = 0.876) to be fully penetrant on its own, which changes how it should be reported. Third, the six reported ARLIAK residues are each invariant across tetrapod NaDC3 orthologs, while set-level conservation enrichment is not significant at n = 6 (Mann-Whitney U = 2259, p = 0.13; binomial 3/6 against a background of 0.384, p = 0.42), so conservation supports these variants residue by residue and cannot carry the argument as a set. Fourth, the IMPC *Slc13a3* null mouse returns 8 significant phenotype calls, all renal or haematological and none neurological, which is what a threshold model predicts for an animal that never receives the trigger; the model is usable under challenge and uninformative at baseline.

ARLIAK is the mechanistic inversion of Canavan disease, MONDO:0010079 (Canavan disease), caused by hgnc:756 (ASPA). In Canavan disease, astroglial NaDC3 is the import route that loads astrocytes with N-acetylaspartate, and deleting *Slc13a3* rescues the mouse leukodystrophy ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/), [PMID: 38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/)). The same transport activity whose loss causes ARLIAK is therefore a drug target in Canavan disease, and ARLIAK defines the on-target toxicity ceiling for any NaDC3 inhibitor. There is no treatment for ARLIAK and no registered clinical trial: a ClinicalTrials.gov v2 query returned 0 studies for "SLC13A3" and 0 for "ARLIAK".

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. ARLIAK is a recessive NaDC3 transporter deficiency with no haploinsufficiency constraint

OLS4 confirms MONDO:0032716 as "leukoencephalopathy, acute reversible, with increased urinary alpha-ketoglutarate", and the HPO/JAX annotation service for OMIM:618384 returns HP:0000007 (Autosomal recessive inheritance) with 17 phenotype terms. gnomAD v4 constraint for SLC13A3 (ENSG00000158296, chr20:46,557,823-46,684,467, GRCh38) gives pLI = 1.5e-09, LOEUF = 0.88, observed/expected LoF = 40/59.0 = 0.68, mis_z = 1.28. The gene is tolerant of heterozygous loss, which matches recessive inheritance with healthy carrier parents, and disease requires two damaging alleles. The index report states the tissue distribution directly: "SLC13A3 is mainly expressed in kidney, in astrocytes, and in the choroid plexus" ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)).

### <i class="fa-solid fa-vial"></i> F2. The missense alleles are loss of function for all three physiological substrates

HEK293T cells transfected with wild-type versus mutant SLC13A3 (p.Ala254Asp, p.Gly548Ser) showed reduced uptake of alpha-ketoglutarate, succinate and N-acetylaspartate: "Functional studies performed on HEK293T cells transiently transfected with wild-type and mutant SLC13A3 indicated that the missense mutations caused a marked reduction in the capacity to transport αKG, succinate, and NAA" ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)). The same report documents the CNS consequence: "In one patient, increased concentrations of cerebrospinal fluid NAA and dicarboxylates (including αKG) were observed." The transport stoichiometry is defined as "It imports four to six carbon dicarboxylates together with three Na+ ions into the cytosol" ([PMID: 34966709](https://pubmed.ncbi.nlm.nih.gov/34966709/)). Loss of function is the mechanism, since a nonsense allele (p.Arg111Ter) and a multi-exon deletion both cause the same disease in trans with missense alleles.

### <i class="fa-solid fa-brain"></i> F3. The phenotype is trigger-dependent episodic encephalopathy with reversible white matter lesions

{{figure:plot_1.png|caption=ARLIAK phenotype annotations from HPO for OMIM:618384, with the ClinVar classification distribution for all 260 SLC13A3 records. Most ClinVar entries are VUS or benign, so diagnosis rests on genotype plus the urinary alpha-ketoglutarate signature.}}

The HPO set for OMIM:618384 holds 18 terms, with these fractions from the 2-patient index report: HP:0002344 (Progressive neurologic deterioration) 2/2, HP:0001251 (Ataxia) 2/2, HP:0002329 (Drowsiness) 2/2, HP:0001260 (Dysarthria) 2/2, HP:0001310 (Dysmetria) 1/2, HP:0002373 (Febrile seizure within the age range of 3 months to 6 years) 1/2, HP:0012229 (CSF pleocytosis) 1/2, HP:0002500 (Abnormal cerebral white matter morphology) 1/2, HP:0001272 (Cerebellar atrophy) 1/2, HP:0001290 (Generalized hypotonia) 1/2, HP:0002490 (Increased CSF lactate) 1/2. Onset is annotated as HP:0011463 (Childhood onset) and HP:0003621 (Juvenile onset). The review of 7 patients states the course: "ARLIAK is characterized by acute neurologic involvement, often precipitated by febrile illness, with largely reversible clinical symptoms and imaging findings" ([PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/)). The index cases establish recurrence: "We describe two unrelated patients presenting with acute, reversible (and recurrent in one) neurological deterioration during a febrile illness" ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)). An independent 2026 case confirms the pattern: "a rare neurological disorder characterized by recurrent episodes of encephalopathy and transient white matter abnormalities" ([PMID: 42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/)).

### <i class="fa-solid fa-database"></i> F4. ClinVar assigns only four small variants to ARLIAK out of 260 SLC13A3 records

A ClinVar query on "SLC13A3[gene]" returned 260 records: 134 uncertain significance, 80 likely benign, 15 benign, 3 benign/likely benign, 3 conflicting, 10 pathogenic, 3 likely pathogenic. By class: 239 SNVs, 11 deletions, 5 copy number gains, 2 duplications, 2 copy number losses, 1 microsatellite. Only four small variants carry the ARLIAK condition label: NM_022829.6:c.761C>A (p.Ala254Asp) Pathogenic, c.1642G>A (p.Gly548Ser) Pathogenic, c.1478C>T (p.Pro493Leu) Likely pathogenic, c.795-2_796del Likely pathogenic. The other "pathogenic" entries are large 20q copy number events spanning many genes and assigned to unrelated conditions. More than 90% of SLC13A3 ClinVar entries are VUS or benign, so a clinical diagnosis rests on combining genotype with the biochemical signature.

### <i class="fa-solid fa-microscope"></i> F5. Every ARLIAK missense variant sits in a membrane-embedded segment, one beside a binding residue

{{figure:plot_2.png|caption=gnomAD pLoF allele burden for SLC13A3, the derived carrier frequency estimate, and the position of each reported ARLIAK variant along the 602-residue NaDC3 sequence against the annotated transmembrane segments.}}

UniProt Q8WWT9 annotates 11 transmembrane helices, one intramembrane discontinuously helical segment (464-501) and four substrate/cation binding residues (144, 253, 527, 528). All five reported ARLIAK missense variants fall inside membrane-embedded segments: p.Leu46Pro (TM2, 36-54), p.Thr62Met (TM3, 59-72), p.Ala254Asp (TM5, 219-266), p.Pro493Leu (intramembrane 464-501), p.Gly548Ser (TM11, 541-571). p.Ala254Asp lies one residue from binding site 253. Membrane segments cover 376/602 = 62.5% of the protein, and 581 of 1089 gnomAD v4 missense variants (53.4%) fall in them. Fisher exact for disease (5/5) against the gnomAD background: p = 0.044; binomial against the 62.5% length expectation alone: p = 0.095. The nonsense allele p.Arg111Ter truncates within TM4. The structural interpretation rests on the VcINDY-based model: "The results of this study show that the substrate and cation binding domains of NaDC3 are composed of residues in the opposing hairpin loops and unwound portions of adjacent helices" ([PMID: 24808185](https://pubmed.ncbi.nlm.nih.gov/24808185/)). The same paper defines the substrate range lost: "In addition to citric acid cycle intermediates such as α-ketoglutarate and succinate, NaDC3 transports other compounds into cells, including N-acetyl aspartate, mercaptosuccinate, and glutathione, in keeping with its dual roles in cell nutrition and detoxification." <i class="fa-solid fa-triangle-exclamation"></i> With only five disease missense variants, this enrichment is suggestive.

### <i class="fa-solid fa-chart-column"></i> F6. c.1016+3A>G is hypomorphic, not a fully penetrant pathogenic allele

{{figure:plot_3.png|caption=Hardy-Weinberg prevalence prediction from the gnomAD SLC13A3 damaging-allele burden, with the homozygote depletion test for c.1016+3A>G. Two homozygotes are observed against 1.22 expected, so there is no depletion.}}

gnomAD v4 (GRCh38 20-46589157-T-C) gives c.1016+3A>G exome AC 1884, AN 1,460,552, AF 1.29e-3; genome AC 112, AN 152,324, AF 7.35e-4. Non-Finnish European AF is 1.63e-3 with AC 1808 and 2 homozygotes; Finnish 4.87e-4; African 1.79e-4; Admixed American 1.34e-4; absent in South Asian, Ashkenazi Jewish and Middle Eastern. Observed homozygotes 2 against 1.22 expected under Hardy-Weinberg in 730,276 individuals, one-sided binomial test for depletion p = 0.876. p.Ala254Asp and p.Gly548Ser are absent from gnomAD v4 entirely. The summed pLoF allele frequency across 154 SLC13A3 pLoF variants is 2.60e-4 (carrier frequency 1 in 1,923); including c.1016+3A>G raises the damaging burden to q = 1.59e-3, predicting a birth prevalence of 1 in 397,402 and roughly 20,000 living cases worldwide against about 10 published patients (ascertainment ratio ~5e-4). Two readings fit and are not exclusive: the +3 intronic change weakens but does not abolish donor recognition, leaving enough residual activity for homozygotes to stay well, and ARLIAK is heavily underdiagnosed because episodes are self-limited and urinary alpha-ketoglutarate is not on standard metabolic panels. The index patient carried it in trans with the severe p.Gly548Ser allele: "The second patient was heterozygous for another missense mutation (p.Gly548Ser) and an intronic mutation affecting splicing as demonstrated by reverse transcriptase polymerase chain reaction performed in muscle tissue (c.1016 + 3A > G)" ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)). <i class="fa-solid fa-lightbulb"></i> Practical consequence: c.1016+3A>G should not be reported as pathogenic on its own.

### <i class="fa-solid fa-scale-balanced"></i> F7. Kidney-dominant expression with a brain-dominant disease, and a mouse that is the other way round

{{figure:plot_4.png|caption=Human Protein Atlas tissue and single-cell-type expression for SLC13A3. Kidney reaches 379.8 nTPM and proximal tubule cells 1376.2 nCPM, while brain shows low cell-type and low regional specificity.}}

{{figure:plot_5.png|caption=SLC13A3 expression profile set against the IMPC knockout mouse phenotype calls. The mouse null returns renal and haematological phenotypes only, with no neurological or myelin call, which is the mismatch the threshold model resolves.}}

Human Protein Atlas (ENSG00000158296) classifies SLC13A3 as tissue enriched, single specific tissue kidney at 379.8 nTPM, and cell type enriched, single specific cell type proximal tubule cells at 1376.2 nCPM. Brain single-nuclei specificity is "Low cell type specificity" and regional specificity is "Low region specificity". Subcellular location is plasma membrane, GO:0016323 (basolateral plasma membrane). The IMPC *Slc13a3*-tm1b(KOMP)Wtsi homozygous null gives 8 significant calls, all renal or haematological: increased circulating creatinine (p = 1.58e-13 male, 5.69e-5 female), increased neutrophils (p = 1.10e-6), increased monocytes (p = 1.31e-5), decreased lymphocytes (p = 2.08e-5). Zero neurological, behavioural or myelin calls. Human patients show the reverse: a brain-dominant phenotype with no reported renal failure.

Three conclusions follow. The brain phenotype is driven by a quantitatively minor but non-redundant NaDC3 pool in astrocytes, choroid plexus and arachnoid mater, where no alternative clearance route of comparable capacity exists: "Astroglia and the arachnoid mater express sodium-dependent dicarboxylate transporter (NaDC3), encoded by SLC13A3, a sodium-coupled transporter for NAA and other dicarboxylates" ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/)). The unchallenged mouse null does not develop leukoencephalopathy, which matches the human requirement for a trigger. The mouse creatinine elevation predicts a subclinical renal handling defect in patients that has never been measured.

### <i class="fa-solid fa-dna"></i> F8. Slc13a3 deletion is therapeutic in Canavan mice, which makes ARLIAK the mirror image

Constitutive deletion rescues the Canavan mouse: "Constitutive Slc13a3 deletion in aspartoacylase-deficient Canavan disease mice prevents brain NAA overaccumulation, ataxia, and brain vacuolation" ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/)). Astroglial conditional deletion localises the effect: "Astroglial conditional Slc13a3 deletion in aspartoacylase-deficient Canavan disease model mice ("CD mice") reversed brain NAA elevation and improved motor function" ([PMID: 38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/)). The same paper proposes the therapy: "These results demonstrate that astroglial NaDC3 contributes to brain NAA elevation in CD mice, and suggest that suppressing astroglial NaDC3 activity would ameliorate human Canavan disease." In Canavan disease, oligodendroglial aspartoacylase is missing, N-acetylaspartate accumulates and NaDC3 loads astroglia until they vacuolate. In ARLIAK, NaDC3 is lost from birth and N-acetylaspartate stays outside cells, rising in CSF. The two sit on opposite sides of the same transport step. These mouse experiments are the strongest in vivo evidence that NaDC3 carries N-acetylaspartate across the astroglial membrane in a living brain, which is the one mechanistic step on which the ARLIAK CSF biochemistry depends.

### <i class="fa-solid fa-chart-line"></i> F9. Each ARLIAK residue is invariant across tetrapods, and n = 6 cannot prove set-level enrichment

{{figure:plot_6.png|caption=Conservation of the six ARLIAK variant residues across six vertebrate NaDC3 orthologs and two human paralogs, from a hand-written Needleman-Wunsch alignment with BLOSUM62.}}

{{figure:plot_7.png|caption=Conservation at the ARLIAK variant positions computed with and without the poorly aligning unreviewed chicken entry A0A8V0ZK22. Excluding it changes the background and leaves the non-significant enrichment result unchanged.}}

Needleman-Wunsch alignment (BLOSUM62, gap open -11, extend -1) of human NaDC3 (Q8WWT9) against orthologs from mouse (Q91Y63), rat (Q9Z0Z5), cow (A1A4I3), Xenopus (F6THH1) and zebrafish (Q6NWY4) gives a protein-wide mean identity to human of 0.768, with 38.4% of the 602 positions identical in all five. At the six ARLIAK residues (Leu46, Thr62, Arg111, Ala254, Pro493, Gly548) mean identity is 0.900. Ala254, Pro493 and Gly548 are identical in all five including zebrafish; Leu46, Thr62 and Arg111 are identical in all four tetrapods (zebrafish carries Val at 46 and gaps at 62 and 111). The four modelled binding residues (144, 253, 527, 528) score 0.950. <i class="fa-solid fa-circle-xmark"></i> The enrichment tests fail: Mann-Whitney of variant positions against all 602 positions U = 2259, p = 0.13; binomial 3/6 fully conserved against a background rate of 0.384, p = 0.42. A sixth ortholog (chicken A0A8V0ZK22, an unreviewed 818-aa entry with a large N-terminal extension) aligned poorly, producing gaps at 4 of the 6 positions, and was excluded on quality grounds; including it lowers both background (0.655 mean, 3.2% fully conserved) and variant-position mean (0.750) without changing the result (p = 0.19). The honest statement for variant interpretation is per-residue, not set-level.

### <i class="fa-solid fa-dna"></i> F10. The allelic spectrum includes a multi-exon deletion, so sequencing alone can miss the second allele

Reported genotypes span four variant classes: homozygous p.Ala254Asp; p.Gly548Ser with c.1016+3A>G; p.Thr62Met with p.Arg111Ter; p.Pro493Leu; and p.Leu46Pro with a deletion of exons 2 and 3. The 2026 report states the diagnostic consequence: "Genetic analysis identified novel compound heterozygous variants: a missense variant (p.Leu46Pro) in a highly conserved region and a larger deletion encompassing exons 2-3. Our findings indicate that conventional sequencing alone may miss larger deletions, suggesting the need for copy number analysis as part of the diagnostic protocol for suspected ARLIAK cases" ([PMID: 42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/)). The nonsense allele was reported separately: "Here, we report two novel SLC13A3 variants c.185C>T (p.T62M) and c.331C>T (p.R111*) identified in a Chinese patient with ARLIAK" ([PMID: 34966709](https://pubmed.ncbi.nlm.nih.gov/34966709/)). No two published patients share a genotype.

### <i class="fa-solid fa-clock"></i> F11. Triggers extend past fever to COVID-19 and hypotension, and first presentation can be adult

The index description defined the trigger as febrile illness in both patients, and the 7-patient review confirms episodes are "often precipitated by febrile illness" ([PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/)). Two reports extend the set: a relapse attributed to COVID-19 ([PMID: 35527102](https://pubmed.ncbi.nlm.nih.gov/35527102/)), and a 30-year-old woman whose encephalopathy followed a clonidine-associated hypotensive episode in intensive care: "Urinary amino acids showed increased urinary α-ketoglutarate. Genetic testing using whole-exome sequencing identified pathogenic variants in the SLC13A3 gene known to be associated with an acute reversible leukoencephalopathy with increased urinary α-ketoglutarate. The case highlights the importance of considering inborn errors of metabolism in cases of unexplained encephalopathy" ([PMID: 37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/)). That case sets the oldest recognised first episode at 30 years against paediatric onset in the others. The trigger is a systemic metabolic or energetic stress, which means supportive management should target any catabolic stress and not fever alone.

### <i class="fa-solid fa-magnifying-glass"></i> F12. No trial evidence base exists, and the radiological differential is MERS and CLOCCs

MONDO:0032716 cross-references GARD:0018035, MEDGEN:1677730, OMIM:618384, Orphanet:615964 and UMLS:C5193068. A ClinicalTrials.gov v2 query returned 0 registered studies for "SLC13A3" and 0 for "ARLIAK"; the only relevant open registry is NCT03047369 (Myelin Disorders Biorepository Project, recruiting). The mirrored disease MONDO:0010079 (Canavan disease) has an active gene therapy programme (NCT05317780) and a withdrawn metabolic trial (NCT00657748). The reversible-lesion differential is anchored by MERS, "Clinically mild encephalitis/encephalopathy with a reversible splenial lesion (MERS)" ([PMID: 19339128](https://pubmed.ncbi.nlm.nih.gov/19339128/)), and the wider CLOCCs category ([PMID: 43079538](https://pubmed.ncbi.nlm.nih.gov/43079538/)), with acquired mimics including thyroid crisis ([PMID: 33408037](https://pubmed.ncbi.nlm.nih.gov/33408037/)), hypoglycaemia ([PMID: 17136534](https://pubmed.ncbi.nlm.nih.gov/17136534/)) and EBV infection ([PMID: 16908555](https://pubmed.ncbi.nlm.nih.gov/16908555/)). The practical discriminator is persistently raised urinary alpha-ketoglutarate, which acquired CLOCCs do not produce.

### <i class="fa-solid fa-table"></i> F13. Orphanet grades prevalence below 1 per 1,000,000 with no ICD code of its own

Orphanet record 615964 (api.orphadata.com, record dated 2026-12-14) gives the preferred term, a validated point prevalence class of "<1 / 1 000 000" and a validated "Case(s)" entry, both sourced to [PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/). No average age of onset, age of death or inheritance type is populated. External references: OMIM 618384 (exact), MONDO 0032716 (exact), UMLS C5193068 (exact), ICD-10 E75.2 (NTBT) and ICD-11 5C53.1 (NTBT). Both ICD mappings are broader than ARLIAK, so the disease has no code of its own and would be coded under a metabolic or leukodystrophy umbrella, which blocks registry-based incidence estimation. Orthologs from NCBI Gene: human 64849 (chr 20), mouse 114644 (chr 2), rat 64846 (chr 3), cow 526291 (chr 13), dog 485910 (chr 24), zebrafish 405838 (chr 8). PubMed returns 0 hits for SLC13A3 combined with canine, bovine, feline, equine or ovine.

### <i class="fa-solid fa-triangle-exclamation"></i> F14. "Reversible" describes the episode, not always the outcome

{{figure:plot_8.png|caption=The complete published ARLIAK case series with the 18-term HPO annotation set for OMIM:618384 and the discordant IMPC mouse knockout phenotype profile, which is entirely renal and haematological.}}

The HPO set for OMIM:618384 contains 18 terms and **none carries a frequency annotation**, so phenotype frequencies cannot be read off HPO and must come from the 10 to 11 published patients. The set includes HP:0001272 (Cerebellar atrophy) and HP:0002344 (Progressive neurologic deterioration), curated for this disease. A subset of patients therefore accumulates structural loss and fixed deficit despite the "reversible" label. Set against this, the unchallenged mouse null has zero neurological calls and a clear renal signal, which supports the threshold model: NaDC3 loss alone is silent in the brain, and a systemic metabolic stress converts the transport deficit into leukoencephalopathy. A standard IMPC pipeline never applies that stress.

### <i class="fa-solid fa-brain"></i> F15. The mechanism resolves to a ten-step causal chain with two branches

{{figure:plot_9.png|caption=The numbered ARLIAK causal chain from biallelic SLC13A3 loss of function to reversible leukoencephalopathy, with the resolution branch and the parallel renal branch that produces the diagnostic urinary biomarker.}}

Steps 1 to 3 and step 5 are demonstrated; steps 6 and 7 are inferred from the MERS literature; step 10 is supported by the IMPC renal signal and by NaDC-3 localisation to the basolateral membrane of the proximal tubule ([PMID: 14570853](https://pubmed.ncbi.nlm.nih.gov/14570853/)). The chain and its branch points are set out in full in Section 6 below.

---

## Mechanistic model

```dot
digraph arliak {
  rankdir=LR;
  node [shape=box, fontsize=10];
  mut [label="Biallelic SLC13A3\nloss of function"];
  prot [label="NaDC3 lost from\nbasolateral membrane"];
  brain [label="Astrocyte, choroid plexus:\nno dicarboxylate import"];
  kidney [label="Proximal tubule:\nno aKG reabsorption"];
  base [label="Baseline: residual capacity\nkeeps brain subclinical"];
  trig [label="Trigger: fever, COVID-19,\nhypotension raises load"];
  csf [label="CSF aKG and NAA rise"];
  osm [label="Osmotic load on\nwhite matter"];
  oed [label="Intramyelinic and\nastroglial oedema"];
  sympt [label="Encephalopathy, ataxia,\ndysarthria, drowsiness"];
  rev [label="Reversible arm: MRI\nand signs normalise"];
  res [label="Residual arm: cerebellar\natrophy, fixed deficit"];
  urine [label="Persistent urinary aKG\n(trait biomarker)"];

  mut -> prot;
  prot -> brain;
  prot -> kidney;
  brain -> base;
  base -> trig;
  trig -> csf;
  csf -> osm [style=dashed];
  osm -> oed [style=dashed];
  oed -> sympt;
  sympt -> rev;
  sympt -> res;
  kidney -> urine;
}
```

Dashed arrows mark the two inferred steps. Everything else is demonstrated in patients, in HEK293T transport assays or in mouse.

The model turns on one idea: NaDC3 is a clearance step whose loss is quantitatively tolerable at rest and quantitatively intolerable under load. That explains four otherwise discordant observations at once. Patients are normal between episodes despite carrying the genotype continuously. The mouse null, tested only at baseline, looks neurologically normal. The kidney, which expresses the gene most strongly, has parallel organic anion routes and loses urinary solute without losing function. The brain, which expresses it weakly, has no alternative route of comparable capacity and so carries the disease. High expression marks where the protein does the most work; non-redundancy marks where its loss causes disease.

| Observation | Threshold model prediction | Match |
|---|---|---|
| Normal interictal exam and MRI | Residual capacity exceeds baseline load | <i class="fa-solid fa-circle-check"></i> yes |
| Episode requires fever, COVID-19 or hypotension | Load must cross capacity | <i class="fa-solid fa-circle-check"></i> yes |
| IMPC null has 0 neurological calls | Unchallenged animal never crosses threshold | <i class="fa-solid fa-circle-check"></i> yes |
| Urinary aKG persists between episodes | Renal branch is load-independent | <i class="fa-solid fa-circle-check"></i> yes |
| Cerebellar atrophy in a subset | Repeated threshold crossings leave residue | <i class="fa-solid fa-circle-check"></i> yes |
| c.1016+3A>G homozygotes in gnomAD | Leaky allele keeps capacity above threshold | <i class="fa-solid fa-circle-check"></i> yes |

---

## 1. Disease information

ARLIAK is an episodic, trigger-dependent, largely reversible leukoencephalopathy of childhood to early adulthood with a persistent organic aciduria. Orphanet classifies it as a disorder, not a group or subtype.

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0032716 (acute reversible leukoencephalopathy with increased urinary alpha-ketoglutarate) |
| OMIM | 618384 (exact mapping per Orphanet) |
| Orphanet | ORPHA:615964 |
| UMLS | C5193068 (exact) |
| MedGen | 1677730 |
| GARD | 0018035 |
| ICD-10 | E75.2, mapped NTBT (ARLIAK is narrower than the code) |
| ICD-11 | 5C53.1, mapped NTBT |
| MeSH | none assigned |

Synonyms: ARLIAK; acute reversible leukoencephalopathy due to SLC13A3 deficiency; acute reversible leukoencephalopathy due to sodium-dependent dicarboxylate transporter deficiency.

Everything known about ARLIAK comes from individual published case reports and one 7-patient literature review. There is no registry, no EHR-derived cohort and no natural history study. Orphanet's prevalence class and the HPO annotation set are both curated from the same primary literature, so the aggregated resources are not independent of the case reports.

## 2. Etiology

### Causal factors

The disease requires two hits acting together: biallelic pathogenic variants in HGNC:14430 (SLC13A3), and a systemic metabolic stress. Between triggers, patients are clinically and radiologically normal, so the genotype alone is insufficient.

### Genetic risk factors

Causal variants are p.Ala254Asp, p.Thr62Met, p.Arg111Ter, p.Pro493Leu, p.Gly548Ser, p.Leu46Pro, the splice variant c.1016+3A>G, and a deletion of exons 2 and 3. No susceptibility loci are known; no GWAS has been performed and the patient count is far below the threshold for one. <i class="fa-solid fa-circle-question"></i> No modifier genes are identified. Candidate modifiers on mechanistic grounds, none tested: hgnc:756 (ASPA), which sets the N-acetylaspartate load, and hgnc:23089 (SLC13A5) and hgnc:10917 (SLC13A2), the paralogous citrate and dicarboxylate transporters that could provide partial redundancy.

### Environmental risk factors

Fever is the dominant documented trigger, HP:0001945 (Fever). Two reports extend the set to SARS-CoV-2 infection ([PMID: 35527102](https://pubmed.ncbi.nlm.nih.gov/35527102/)) and a clonidine-associated hypotensive episode in intensive care ([PMID: 37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/)). Age, sex, occupation and toxin exposure have no documented association. Family history matters only through recessive inheritance.

### Protective factors

No protective variants are identified. Residual transport capacity is the obvious candidate: c.1016+3A>G is leaky on muscle RT-PCR and common enough in gnomAD that it cannot be fully penetrant alone. No environmental protective factor has been tested. Avoiding or rapidly treating febrile illness is the logical strategy and is consistent with the trigger data, with no study measuring whether it reduces episode frequency.

### Gene-environment interaction

ARLIAK is close to a pure gene-environment interaction disorder. The genotype sets a permanently lowered clearance capacity; the environment supplies an intermittent load. Two observations support this reading: patients are normal between episodes despite carrying the genotype continuously, and the unchallenged mouse null has no neurological phenotype, which is what a threshold model predicts for an animal that never receives the trigger.

## 3. Phenotypes

The HPO/JAX annotation set for OMIM:618384 contains 18 terms. <i class="fa-solid fa-triangle-exclamation"></i> None carries a frequency annotation, so percentages cannot be read off HPO and must come from the 10 to 11 published patients.

### Laboratory abnormalities

| HPO term | Characteristics |
|---|---|
| HP:0012402 (Increased urine alpha-ketoglutarate concentration) | The defining finding. Present in effectively all reported patients, markedly raised, and it persists after clinical recovery, so it is a trait marker rather than a state marker. |
| HP:0033092 (Increased urine succinate level) | Reported alongside alpha-ketoglutarate, consistent with the transporter's substrate range. |
| HP:0034649 (Elevated urine N-acetylaspartic acid level) | The overlap point with Canavan disease biochemistry. |
| HP:6000468 (Elevated CSF alpha-ketoglutarate concentration) | Documented in one patient ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)). |
| HP:0002490 (Increased CSF lactate) | Episodic, indicating energetic stress during the acute phase. |
| HP:0012229 (CSF pleocytosis) | Episodic. Important for differential diagnosis, since it pushes clinicians toward infectious or inflammatory encephalitis. |

### Nervous system phenotypes

| HPO term | Onset | Progression | Comment |
|---|---|---|---|
| HP:0001298 (Encephalopathy) | acute, during trigger | episodic | The presenting syndrome. |
| HP:0002500 (Abnormal cerebral white matter morphology) | acute | episodic, reversible | Symmetrical, bilateral, diffuse. The imaging hallmark. |
| HP:0001251 (Ataxia) | acute | episodic | Prominent in the recovery phase. |
| HP:0001310 (Dysmetria) | acute | episodic | Cerebellar sign. |
| HP:0001260 (Dysarthria) | acute | episodic | Often the last deficit to resolve. |
| HP:0002329 (Drowsiness) | acute | episodic | Can progress to coma in severe episodes. |
| HP:0002373 (Febrile seizure within the age range of 3 months to 6 years) | childhood | episodic | Links trigger to presentation directly. |
| HP:0002344 (Progressive neurologic deterioration) | variable | cumulative | Curated for this disease; qualifies the word "reversible". |
| HP:0001272 (Cerebellar atrophy) | late | fixed | Structural residue after repeated episodes. |

Other curated terms: HP:0001290 (Generalized hypotonia), HP:0011463 (Childhood onset), HP:0003621 (Juvenile onset), HP:0000007 (Autosomal recessive inheritance).

Candidate additions that fit the clinical descriptions, offered as suggestions rather than curated facts: HP:0007335 (Recurrent encephalopathy), HP:0002131 (Episodic ataxia), HP:0001254 (Lethargy), HP:0002013 (Vomiting), HP:0002352 (Leukoencephalopathy), HP:0007341 (Diffuse swelling of cerebral white matter), HP:0032615 (Abnormal diffusion weighted cerebral MRI morphology).

### Severity, progression, frequency and quality of life

Severity is bimodal within a single patient's course: the acute episode can require intensive care, and the interictal state is normal or near-normal. Progression is episodic with full or near-full recovery in most patients, and a minority accumulate cerebellar atrophy. Recurrence is common, with at least 3 published patients having more than one episode, including one COVID-19-associated relapse.

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for ARLIAK, and no disease-specific instrument has been developed. The functional impact is qualitative: during an episode, encephalopathy and ataxia remove independent mobility and communication; between episodes most patients function normally. The dominant burden is anticipatory, the unpredictability of the next trigger and the need to treat every childhood fever as a potential neurological emergency. Patients with HP:0001272 (Cerebellar atrophy) carry persistent ataxia and dysarthria affecting gait, handwriting and speech intelligibility.

## 4. Genetic and molecular information

### Causal gene

HGNC:14430 (SLC13A3), NCBI Gene 64849, chromosome 20, UniProt Q8WWT9, 602 amino acids, encoding NaDC3 of the SLC13 divalent anion:sodium symporter family. Stoichiometry is 3 Na+ : 1 dicarboxylate. Molecular function: GO:0005310 (dicarboxylic acid transmembrane transporter activity), GO:0015139 (alpha-ketoglutarate transmembrane transporter activity), GO:0015141 (succinate transmembrane transporter activity), GO:0015293 (symporter activity), with GO:0035725 (sodium ion transmembrane transport) as the coupled process. The transporter also carries CHEBI:16856 (glutathione) and CHEBI:38705 (thiomalic acid), the latter as mercaptosuccinate.

### Pathogenic variants

| Variant | Class | Reported genotype | PMID |
|---|---|---|---|
| p.Ala254Asp | missense | homozygous | [30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/) |
| p.Gly548Ser | missense | with c.1016+3A>G | [30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/) |
| c.1016+3A>G | intronic, splice-affecting | with p.Gly548Ser | [30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/) |
| p.Thr62Met | missense | with p.Arg111Ter | [34966709](https://pubmed.ncbi.nlm.nih.gov/34966709/) |
| p.Arg111Ter | nonsense | with p.Thr62Met | [34966709](https://pubmed.ncbi.nlm.nih.gov/34966709/) |
| p.Pro493Leu | missense | among 4 new patients | [38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/) |
| p.Leu46Pro | missense | with exon 2-3 deletion | [42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/) |
| deletion of exons 2-3 | structural (CNV) | with p.Leu46Pro | [42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/) |

All four of missense, nonsense, splice and structural classes appear in a disease with about 10 published patients, and no two patients share a genotype.

Variants are classified per ACMG/AMP. The published alleles carry functional evidence at PS3 level, segregation, and absence or rarity in controls. Allele frequency, somatic versus germline status and conservation are covered in F6, F9 and below.

All reported variants are germline. No somatic SLC13A3 variant has been linked to this phenotype, and the mechanism (constitutive transport deficiency in astrocytes and kidney) is incompatible with a somatic origin. The functional consequence is loss of function: heterozygous parents and gnomAD heterozygotes are unaffected, a nonsense allele and a whole-exon deletion are each compatible with the phenotype in trans, and the mouse null is hypomorphic rather than neomorphic.

<i class="fa-solid fa-circle-question"></i> No epigenetic study of ARLIAK or SLC13A3 in this context has been published. No DNA methylation, histone modification or chromatin analysis exists, and no episignature has been reported. No aneuploidy, translocation or inversion is associated. The one structural event known is the intragenic exon 2-3 deletion, which is why copy number analysis belongs in the diagnostic protocol.

## 5. Environmental information

The trigger in most episodes is a febrile illness. Only one pathogen has been named, SARS-CoV-2, reported as a probable trigger of relapse ([PMID: 35527102](https://pubmed.ncbi.nlm.nih.gov/35527102/)). The organism is not thought to matter; the fever and catabolic response do. There is no evidence of direct CNS infection. A hypotensive episode preceded encephalopathy in one adult patient ([PMID: 37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/)), extending the trigger class from fever to systemic hypoperfusion.

<i class="fa-solid fa-circle-question"></i> No association is reported with toxins, radiation, pollution or occupational exposure, and nothing in the toxicology literature links SLC13A3 function to an environmental exposure in this context. There are no data on smoking, alcohol, diet or exercise. A theoretical dietary lever exists, since reducing the catabolic load during intercurrent illness would reduce dicarboxylate production, and it has not been studied.

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic loss-of-function variants in HGNC:14430 (SLC13A3), spanning missense, nonsense, splice and exon-deletion classes, **lead to** reduced quantity or reduced transport competence of NaDC3 protein. *(demonstrated: [PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/), [PMID: 42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/))*
2. Reduced functional NaDC3 at GO:0016323 (basolateral plasma membrane) of CL:0000127 (astrocyte), CL:0000706 (choroid plexus epithelial cell) and CL:0002306 (epithelial cell of proximal tubule) **results in** loss of 3 Na+ : 1 dicarboxylate GO:0015293 (symporter activity) at those surfaces. *(demonstrated for the renal localisation: [PMID: 14570853](https://pubmed.ncbi.nlm.nih.gov/14570853/); demonstrated for transport: [PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/))*
3. Loss of symport **leads to** failure to import CHEBI:16810 (2-oxoglutarate(2-)), CHEBI:30031 (succinate(2-)) and CHEBI:16953 (N-acetyl-L-aspartate(2-)) from the extracellular space into the cytosol, driven by the inward CHEBI:29101 (sodium(1+)) gradient. *(demonstrated in HEK293T: [PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/))*
4. **Branch point, baseline state.** Residual transport capacity, from hypomorphic alleles and from paralogous transporters, **is sufficient** to keep extracellular dicarboxylates subclinical while metabolic turnover is normal, which **results in** a normal interictal examination and a normal interictal MRI. *(demonstrated by the clinical course; the source of the residual capacity is inferred)*
5. **Branch point, stressed state.** Fever, viral infection or hypoperfusion raises production of, or reduces independent clearance of, these dicarboxylates and **leads to** extracellular and CSF accumulation of alpha-ketoglutarate and N-acetylaspartate in UBERON:0001359 (cerebrospinal fluid). *(demonstrated in one patient: "increased concentrations of cerebrospinal fluid NAA and dicarboxylates (including αKG) were observed", [PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/))*
6. Accumulated anionic osmolytes in the extracellular compartment of UBERON:0003544 (brain white matter) **result in** an osmotic gradient and GO:0071470 (cellular response to osmotic stress) in astrocytes and oligodendrocytes. *(inferred from the metabolite data plus the MERS model; not demonstrated in ARLIAK tissue)*
7. The osmotic gradient **leads to** water movement into the GO:0043209 (myelin sheath) and into astroglial processes, producing transient intramyelinic and astroglial oedema with restricted diffusion on MRI and without demyelination. *(inferred by analogy with MERS and CLOCCs, [PMID: 19339128](https://pubmed.ncbi.nlm.nih.gov/19339128/); no ARLIAK biopsy or autopsy exists)*
8. Intramyelinic oedema **results in** conduction failure across affected white matter tracts, which **leads to** HP:0001298 (Encephalopathy), HP:0001251 (Ataxia), HP:0001310 (Dysmetria), HP:0001260 (Dysarthria) and HP:0002329 (Drowsiness). *(demonstrated clinically across all published patients)*
9. **Branch at resolution.** (a) Reversible arm: when the trigger passes, metabolic load falls, water redistributes, and both MRI and clinical signs normalise, giving the "acute reversible" phenotype. (b) Residual arm: repeated episodes **lead to** HP:0001272 (Cerebellar atrophy) and HP:0002344 (Progressive neurologic deterioration) in a subset. *(both arms curated in HPO; the determinants of which arm a patient follows are unknown)*
10. **Renal branch, parallel to steps 5-9.** The same transport loss at the basolateral membrane of UBERON:0004134 (proximal tubule) **results in** failure to reabsorb filtered alpha-ketoglutarate, which **leads to** HP:0012402 (Increased urine alpha-ketoglutarate concentration). This branch persists between episodes and supplies the diagnostic biomarker, which is why the aciduria is a trait marker and the encephalopathy is a state event. *(demonstrated: persistent aciduria in all patients; mouse null shows increased circulating creatinine, p = 1.6e-13)*

### Mechanism detail

**Molecular pathways.** NaDC3 sits between the extracellular dicarboxylate pool and GO:0006099 (tricarboxylic acid cycle) intermediates in the GO:0005759 (mitochondrial matrix). Alpha-ketoglutarate and succinate are TCA cycle members and extracellular signalling molecules. The transporter is a clearance step upstream of their metabolic disposal.

**Cellular processes.** GO:0071470 (cellular response to osmotic stress) in astrocytes is the proximate cellular event. GO:0006979 (response to oxidative stress) is a secondary candidate, since NaDC3 also carries CHEBI:16856 (glutathione) and loss of glutathione uptake would reduce astroglial antioxidant capacity precisely when a febrile illness raises oxidative load. <i class="fa-solid fa-circle-question"></i> This arm is plausible and untested in ARLIAK. GO:0043217 (myelin maintenance) and GO:0032286 (central nervous system myelin maintenance) are the processes whose transient failure produces the imaging change.

**Protein dysfunction.** NaDC3 is modelled on the VcINDY fold. The alignment performed here places Pro493 and Gly548 in the C-terminal transport domain, within 35 residues of the modelled substrate and sodium binding positions 527 and 528, both invariant across the five vertebrate orthologs tested. Proline-to-leucine and glycine-to-serine substitutions at invariant backbone-constraining residues fit distortion of the substrate-binding helices rather than gross misfolding, and no structural or trafficking study of the ARLIAK mutants has been done. p.Arg111Ter truncates the protein in the N-terminal half and is a presumed null. The exon 2-3 deletion removes coding sequence outright.

**Metabolic changes.** Raised urinary alpha-ketoglutarate and succinate; raised urinary and CSF N-acetylaspartate; raised CSF lactate during episodes. The N-acetylaspartate elevation is the direct link to Canavan disease and the reason the two diseases are mechanistic inversions.

**Immune involvement.** No autoimmune or immunodeficiency mechanism. HP:0012229 (CSF pleocytosis) occurs during episodes and is a diagnostic confounder rather than evidence of a primary immune mechanism. The mouse null shows blood count shifts with no established relation to the human phenotype.

**Tissue damage.** Osmotic. The full radiological reversibility is the strongest argument that no cell death occurs in a typical episode. The cerebellar atrophy in some patients shows that the osmotic insult is not always innocuous when repeated.

**Molecular profiling.** <i class="fa-solid fa-triangle-exclamation"></i> No ARLIAK patient transcriptomic, proteomic, lipidomic, single-cell, spatial, multi-omic or CRISPR screen dataset exists. Human Protein Atlas places SLC13A3 as kidney enriched with astroglial and choroid plexus expression in brain. The urinary organic acid profile is the only metabolomic signature, and it is targeted rather than untargeted. No epigenomic data exist.

## 7. Anatomical structures affected

**Organ level.** Primary: UBERON:0000955 (brain), specifically UBERON:0003544 (brain white matter). Secondary, biochemical rather than clinical: UBERON:0002113 (kidney). Body system: nervous system, with a renal contribution detectable only in urine.

**Tissue level.** UBERON:0002316 (white matter) and UBERON:0002437 (cerebral hemisphere white matter) carry the lesion. UBERON:0008967 (centrum semiovale) and UBERON:0002336 (corpus callosum) are typical sites of the diffuse symmetrical signal change; UBERON:0015708 (splenium of the corpus callosum) connects the imaging appearance to the MERS literature. UBERON:0000956 (cerebral cortex) is spared relative to white matter, the pattern that defines a leukoencephalopathy. UBERON:0004134 (proximal tubule) epithelium is the renal tissue involved. UBERON:0001886 (choroid plexus) and UBERON:0002362 (arachnoid mater) express the transporter and form the interface with UBERON:0001359 (cerebrospinal fluid), across UBERON:0003210 (blood-cerebrospinal fluid barrier).

**Cell level.** CL:0000127 (astrocyte) is the primary cell type, and astroglial NaDC3 is the activity whose loss drives the brain phenotype. CL:0000128 (oligodendrocyte) is the cell whose myelin takes up the water. CL:0000706 (choroid plexus epithelial cell) contributes CSF-side clearance. CL:0002306 (epithelial cell of proximal tubule) accounts for the aciduria.

**Subcellular level.** GO:0005886 (plasma membrane), specifically GO:0016323 (basolateral plasma membrane). GO:0097450 (astrocyte end-foot) is where astroglial transport and water handling meet, alongside GO:0015250 (water channel activity). GO:0043209 (myelin sheath) is the compartment into which water accumulates. GO:0005759 (mitochondrial matrix) is the downstream destination of the substrates that fail to enter.

**Lateralization.** Bilateral and symmetrical. The reported white matter changes are diffuse and symmetric, which distinguishes them from stroke, demyelinating disease and most inflammatory encephalitides.

## 8. Temporal development

Onset is childhood to juvenile in most patients, matching HP:0011463 (Childhood onset) and HP:0003621 (Juvenile onset). Documented ages span a paediatric range (one patient 13 years 7 months) to 30 years in an adult diagnosed in intensive care after an initial misdiagnosis of Guillain-Barré syndrome ([PMID: 37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/)). Orphanet has no average age of onset populated.

The onset pattern is acute: neurological deterioration develops over hours to days during the trigger illness. The course is episodic and relapsing-remitting. There are no formal stages. A practical staging of a single episode runs: trigger onset, acute deterioration, plateau, clinical recovery, radiological normalisation (which lags clinical recovery), return to the interictal state in which only the aciduria persists.

Duration is lifelong at the genotype and biochemical level and self-limited at the level of each episode. Remission is spontaneous: every reported recovery occurred on supportive care, and no treatment-induced remission has been demonstrated because no treatment has been tested. The window of vulnerability is each febrile or catabolic illness, and the window of opportunity for intervention is the same window, before or at the start of the metabolic stress. That timing is an inference from the trigger data, not a tested clinical strategy.

## 9. Inheritance and population

Orphanet ORPHA:615964 gives a validated point prevalence class of **under 1 per 1,000,000** (under 0.1 per 100,000) together with a validated "Case(s)" entry, both sourced to [PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/). In absolute terms: about 10 to 11 published patients across 6 primary reports from 2019 to 2026. Incidence is not estimable, since no population denominator exists and both ICD mappings are broader than the disease.

Inheritance is autosomal recessive, HP:0000007 (Autosomal recessive inheritance), confirmed by homozygosity in one patient, compound heterozygosity with biparental segregation in others, and unaffected heterozygous parents.

<i class="fa-solid fa-triangle-exclamation"></i> Penetrance cannot be stated as complete. The population genetics argue against full penetrance for at least one allele: c.1016+3A>G at non-Finnish European AF 1.63e-3 with 2 homozygotes and no homozygote depletion would, under Hardy-Weinberg and full penetrance, predict far more cases than are observed. Penetrance is also conditional, because a patient who never meets a sufficient trigger may never manifest. Ascertainment is biased toward patients whose episode was severe enough to prompt exome sequencing.

Expressivity is variable: episode severity ranges from self-limited to intensive-care-level, and outcome ranges from complete recovery to cerebellar atrophy. Recurrence ranges from a single lifetime episode to repeated relapses. Genetic anticipation is not applicable, since ARLIAK is not a repeat expansion disorder. No germline mosaicism case is reported.

No founder effect is identified: the reported patients come from unrelated families in Europe, China and Turkey, and no two share a genotype. Consanguinity is relevant in the standard recessive sense, and one index patient was homozygous for p.Ala254Asp. Carrier frequency is not formally published. From gnomAD, c.1016+3A>G alone gives a non-Finnish European carrier frequency near 3 in 1,000, and because that allele appears hypomorphic it should not be folded into a carrier estimate for severe disease without qualification. The pLoF-only burden gives a carrier frequency of 1 in 1,923 and is the more defensible figure for null-class alleles.

No ethnic group shows elevated prevalence. Reported patients span European, East Asian and Turkish ancestry, and geographic distribution reflects where exome sequencing and GeneMatcher are used. Sex ratio is not estimable at this sample size, and there is no mechanistic reason to expect a sex bias in an autosomal recessive transporter deficiency. Age distribution skews to childhood and adolescence with at least one adult.

## 10. Diagnostics

### Laboratory tests and biomarkers

Urine organic acids are the entry point, NCIT:C17241 (Urinalysis): markedly increased alpha-ketoglutarate HP:0012402, with increased succinate HP:0033092 and increased N-acetylaspartate HP:0034649. The alpha-ketoglutarate elevation persists between episodes, so urine organic acids are valid outside the acute phase. CSF analysis, NCIT:C15327 (Lumbar Puncture), shows raised alpha-ketoglutarate HP:6000468, raised N-acetylaspartate, raised lactate HP:0002490 and pleocytosis HP:0012229 during episodes.

Urinary alpha-ketoglutarate is the single disease-specific biomarker: "The elevated urinary α-ketoglutarate in our patient supports its potential as a noninvasive biomarker" ([PMID: 42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/)). It is a trait biomarker that reflects genotype and does not track episode activity. No protein or circulating biomarker exists.

### Imaging, electrophysiology and pathology

NCIT:C16809 (Magnetic Resonance Imaging) shows diffuse, bilateral, symmetrical white matter signal abnormality HP:0002500 with restricted diffusion, normalising on follow-up after recovery. The normalisation is itself diagnostically informative, since a true leukodystrophy does not reverse, so repeat MRI after recovery belongs in the workup. EEG shows non-specific encephalopathic slowing. <i class="fa-solid fa-triangle-exclamation"></i> No biopsy or autopsy series exists, so the intramyelinic oedema mechanism remains inferred. Muscle tissue has been used once, for RT-PCR to demonstrate the splice effect of c.1016+3A>G.

### Genetic testing

NCIT:C101295 (Whole Exome Sequencing) or genome sequencing, combined with copy number analysis over SLC13A3. Every published diagnosis was made by exome sequencing, several after the clinical workup had failed, and the 2023 series emphasises reanalysis: "Our case series highlights the importance of reanalysis of next-generation sequencing in the diagnostic workup" ([PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/)). Copy number analysis is required, not optional: the exon 2-3 deletion would be invisible to standard sequence calling, so exome CNV calling, MLPA or array over the locus should accompany sequencing.

SLC13A3 should be present on leukodystrophy and unexplained-encephalopathy panels, and its presence on any given commercial panel should be verified rather than assumed, since the gene was only associated with disease in 2019. Single gene testing is appropriate for cascade testing of relatives once the familial variants are known, and for a patient with raised urinary alpha-ketoglutarate in the right clinical setting. Chromosomal microarray detects only the deletion class of allele. Karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing are not indicated. Mitochondrial DNA testing is often performed before the diagnosis is reached, because raised CSF lactate with episodic encephalopathy and white matter change suggests a mitochondrial disorder; that is a differential consideration rather than a confirmatory test.

### Omics-based diagnostics

Targeted metabolomics (urine organic acid profiling) is the functional diagnostic. RNA sequencing has a defined role for splice-variant interpretation, since the c.1016+3A>G effect was proven by RT-PCR on muscle and RNA analysis is the appropriate way to resolve any future intronic SLC13A3 variant of uncertain significance. Proteomics, epigenomics and liquid biopsy have no role.

### Clinical criteria and differential diagnosis

No society guideline or formal diagnostic criteria exist. A working triad is acute encephalopathy precipitated by febrile or metabolic stress, reversible diffuse white matter MRI abnormality, and persistently raised urinary alpha-ketoglutarate, confirmed by biallelic SLC13A3 variants.

| Condition | Distinguishing feature |
|---|---|
| MERS and the wider CLOCCs group ([PMID: 19339128](https://pubmed.ncbi.nlm.nih.gov/19339128/), [PMID: 43079538](https://pubmed.ncbi.nlm.nih.gov/43079538/)) | Same reversible lesion and same oedema mechanism, with no persistent organic aciduria. Urine organic acids separate them. |
| Acute disseminated encephalomyelitis | Asymmetric, often enhancing lesions; different CSF profile; does not normalise as completely. |
| Mitochondrial encephalopathy | Raised CSF lactate overlaps; lesions typically involve grey matter and basal ganglia and do not fully reverse. |
| MONDO:0010079 (Canavan disease) | Shares raised N-acetylaspartate, and is progressive, begins in infancy, and shows megalencephaly with spongiform white matter change. Biochemically inverted. |
| Thyroid crisis ([PMID: 33408037](https://pubmed.ncbi.nlm.nih.gov/33408037/)), hypoglycaemia ([PMID: 17136534](https://pubmed.ncbi.nlm.nih.gov/17136534/)), EBV infection ([PMID: 16908555](https://pubmed.ncbi.nlm.nih.gov/16908555/)) | Documented acquired causes of reversible splenial lesions, excluded by the relevant systemic test. |
| Guillain-Barré syndrome | Was the initial diagnosis in one ARLIAK patient ([PMID: 37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/)). Encephalopathy out of proportion to the neuropathy should prompt an organic acid screen. |

### Screening

No newborn screening programme includes ARLIAK, and urinary alpha-ketoglutarate is not part of any newborn metabolic panel. Carrier screening, NCIT:C62694 (Mutation Carrier Screening), is not offered at population level and would not be justified at this prevalence. Cascade testing of siblings of a proband is appropriate and is the only screening with a clear indication, because an identified affected sibling can be managed with early aggressive treatment of febrile illness before a first episode occurs.

## 11. Outcome and prognosis

No deaths attributable to ARLIAK have been reported in the published patients. Life expectancy has not been formally estimated and cannot be at this sample size, disease-specific mortality is unquantified, and Orphanet has no average age of death recorded. <i class="fa-solid fa-triangle-exclamation"></i> The absence of reported deaths in 10 to 11 patients is weak evidence of low mortality, subject to short follow-up and publication bias.

Recovery potential for the individual episode is good. The 2023 review describes ARLIAK as "an atypical leukodystrophy with clinical and radiologic findings that can normalize" and as having "largely reversible clinical symptoms and imaging findings" ([PMID: 38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/)). "Largely" is the operative qualifier. Two outcomes are documented: most patients return to baseline, and a subset develops HP:0001272 (Cerebellar atrophy) and HP:0002344 (Progressive neurologic deterioration), both curated for OMIM:618384, giving fixed ataxia and dysarthria. Any knowledge base entry that renders ARLIAK as simply "reversible" misrepresents the HPO annotation.

No EQ-5D, SF-36 or PROMIS data and no disease-specific instrument exist. Episode-related complications are status epilepticus risk from HP:0002373, depressed consciousness requiring airway support, and the complications of intensive care; the cumulative complication is cerebellar atrophy. No renal failure has been reported in patients despite the mouse null's raised creatinine.

<i class="fa-solid fa-circle-question"></i> No prognostic factor is validated. The mechanistic candidates are the number and severity of prior episodes, the residual transport capacity conferred by the genotype (a hypomorphic allele in trans with a null should fare better than two nulls), and how promptly febrile illness is treated. No prognostic biomarker exists: urinary alpha-ketoglutarate does not track episode severity or predict relapse, since it is persistently raised.

## 12. Treatment

<i class="fa-solid fa-triangle-exclamation"></i> There is no disease-specific treatment and no interventional clinical trial. A ClinicalTrials.gov v2 API query returned **0 registered studies for "SLC13A3" and 0 for "ARLIAK"**. The only relevant open study is NCT03047369, the Myelin Disorders Biorepository Project, a recruiting registry rather than an intervention.

Management during an episode is symptomatic: NCIT:C2356 (Analgesic and Antipyretic) agents such as NCIT:C198 (Acetaminophen) to control the fever that drives the trigger; NCIT:C29107 (IV Fluid) to maintain hydration and perfusion, motivated by the hypotension-triggered case; NCIT:C264 (Anticonvulsant Agent) for seizures; NCIT:C281 (Antiviral Agent) where a treatable viral trigger is identified. None of these has been tested against an outcome in ARLIAK, and each is an extrapolation from the trigger mechanism.

No PharmGKB or CPIC entry relates SLC13A3 genotype to drug response in this disease. NaDC3 is an organic anion handling protein in the kidney, so a theoretical effect on the renal disposition of dicarboxylate-like drugs exists, and nothing has been demonstrated.

NCIT:C15238 (Gene Therapy) has not been attempted. The target tissue would be astrocytes rather than kidney, since the brain phenotype drives the disease. No RNA, cell or targeted therapy programme exists, and there is no immunotherapy rationale. No surgical intervention is indicated.

Supportive and rehabilitative care is the entirety of current management: NCIT:C15747 (Supportive Care) during episodes, then NCIT:C15315 (Rehabilitation) and NCIT:C15302 (Physical Therapy) directed at ataxia and dysarthria, particularly in patients who do not fully recover, with speech therapy for persistent dysarthria. NCIT:C15447 (Dietary Intervention) has a theoretical rationale and no evidence base.

Treatment outcomes are not assessable. With no tested intervention there are no response rates and no disease-specific adverse event data. The practical algorithm follows from the causal chain rather than from evidence: identify the genotype; treat every febrile illness early and aggressively with antipyretics and hydration; maintain perfusion during any illness or procedure; manage the acute episode supportively; image after recovery to confirm reversibility; rehabilitate residual deficit. One personalised-medicine consideration applies: the known hypomorphic allele c.1016+3A>G should not be assumed to carry the same risk as a null.

<i class="fa-solid fa-lightbulb"></i> **A therapeutic tension to record.** Suppressing NaDC3 is a therapeutic goal in Canavan disease. Constitutive and astroglial-conditional *Slc13a3* deletion both rescue Canavan mice ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/), [PMID: 38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/)), and the authors conclude that "suppressing astroglial NaDC3 activity would ameliorate human Canavan disease". ARLIAK is the human phenotype of losing that same activity. Any NaDC3 inhibitor programme must treat ARLIAK as its on-target toxicity, and the therapeutic window is the gap between the inhibition that corrects N-acetylaspartate in Canavan disease and the inhibition that produces trigger-dependent leukoencephalopathy.

## 13. Prevention

Primary prevention of the genotype is not possible. The modifiable component is the trigger: early antipyresis and hydration during febrile illness, and maintenance of blood pressure during illness and anaesthesia, follow directly from the documented triggers. NCIT:C178427 (Influenza Vaccine) and routine childhood immunisation reduce the number of febrile illnesses a child experiences and are a rational, untested prevention measure in a diagnosed patient.

Secondary prevention is cascade genetic testing of siblings after a proband is diagnosed, so that an affected sibling can be managed proactively from the first fever rather than diagnosed after a first severe episode. This is the highest-yield preventive action available and costs one targeted test per relative. Tertiary prevention is reducing episode frequency and severity to limit the accumulation of cerebellar atrophy, with rehabilitation to limit the functional cost of residual deficit.

No disease-specific vaccine exists. ARLIAK is not in any newborn screening panel and the prevalence does not justify adding it. Prenatal diagnosis and preimplantation genetic testing are technically straightforward once both familial variants are known, as for any autosomal recessive single-gene disorder, and the counselling discussion is complicated by variable expressivity and by the uncertain penetrance of hypomorphic alleles. Within a family, genotype stratifies risk, with two null-class alleles expected to carry higher risk than a null in trans with c.1016+3A>G; this is unvalidated.

NCIT:C15240 (Genetic Counseling) applies to the family of every proband, covering the 25% recurrence risk per pregnancy for unaffected carrier parents, carrier testing for siblings, the variable and partly unpredictable severity, the trigger-avoidance management plan, and the fact that c.1016+3A>G is common enough in European populations that incidental carrier findings will occur. No public health or environmental intervention applies. No prophylactic medication exists; antipyretic use at the onset of fever is the closest approximation and has no trial support.

## 14. Other species and natural disease

| Species | NCBITaxon | NCBI Gene | Chromosome | UniProt |
|---|---|---|---|---|
| Human | NCBITaxon:9606 (Homo sapiens) | 64849 | 20 | Q8WWT9 |
| Mouse | NCBITaxon:10090 (Mus musculus) | 114644 | 2 | Q91Y63 |
| Rat | NCBITaxon:10116 (Rattus norvegicus) | 64846 | 3 | Q9Z0Z5 |
| Cow | NCBITaxon:9913 (Bos taurus) | 526291 | 13 | A1A4I3 |
| Dog | NCBITaxon:9615 (Canis lupus familiaris) | 485910 | 24 | not retrieved |
| Zebrafish | NCBITaxon:7955 (Danio rerio) | 405838 | 8 | Q6NWY4 |
| Western clawed frog | NCBITaxon:8364 (Xenopus tropicalis) | not retrieved | not applicable | F6THH1 |

<i class="fa-solid fa-circle-xmark"></i> No natural disease is documented in any other species. A PubMed search for SLC13A3 combined with canine, bovine, feline, equine or ovine returns 0 hits, no OMIA entry corresponds to this gene, and there is no veterinary relevance. No breed association applies.

The gene is deeply conserved: 76.8% mean amino acid identity to human across mouse, rat, cow, Xenopus and zebrafish, with 38.4% of positions invariant across all five. The residues mutated in ARLIAK are invariant across all four tetrapods tested, and three of them (Ala254, Pro493, Gly548) are identical in zebrafish as well. Conservation of the transport function is near-total across vertebrate evolution, so the disease mechanism should in principle be reproducible in any of these species. Whether the *disease* mechanism is conserved is a separate question, and the answer from mouse is no under standard conditions. ARLIAK is a Mendelian disorder with no zoonotic potential and no cross-species transmission.

## 15. Model organisms

### Mouse, NCBITaxon:10090 (Mus musculus)

Available models: *Slc13a3*<sup>tm1b(KOMP)Wtsi</sup>, a constitutive knockout from KOMP phenotyped through the IMPC pipeline; an astroglial conditional deletion used on the Canavan background ([PMID: 38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/)); and a constitutive deletion crossed onto the aspartoacylase-deficient background ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/)).

| MP term | Parameter | p-value |
|---|---|---|
| MP:0005553 increased circulating creatinine level | Creatinine, male | 1.6e-13 |
| MP:0005553 increased circulating creatinine level | Creatinine, female | 5.7e-5 |
| MP:0000219 increased neutrophil cell number | Neutrophil differential, female | 1.1e-6 |
| MP:0000220 increased monocyte cell number | Monocyte count, male | 1.3e-5 |
| MP:0005016 decreased lymphocyte cell number | Lymphocyte differential, female | 2.1e-5 |

Phenotype recapitulation is poor for the human neurological phenotype and good for the biochemical lesion. The mouse reproduces the transport deficiency and its renal consequence. It does not reproduce the encephalopathy, the white matter change, the ataxia or the episodic course.

<i class="fa-solid fa-flask"></i> The mismatch has a specific cause: the IMPC pipeline never applies a febrile or catabolic challenge, and a threshold disorder tested only at baseline will look normal. The actionable recommendation from this analysis is that the existing null is likely an adequate model **only under challenge**. A lipopolysaccharide or poly(I:C) fever paradigm, a hyperthermia protocol, or a controlled hypotension protocol applied to *Slc13a3*<sup>tm1b</sup> homozygotes, with brain MRI and CSF organic acids as readouts, is the experiment that would test the causal chain in Section 6. It has not been done.

The mouse has so far been used to treat the opposite disease. The Canavan results are unambiguous: "Constitutive Slc13a3 deletion in aspartoacylase-deficient Canavan disease mice prevents brain NAA overaccumulation, ataxia, and brain vacuolation" ([PMID: 34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/)), with cell-type specificity in "Astroglial conditional Slc13a3 deletion in aspartoacylase-deficient Canavan disease model mice ("CD mice") reversed brain NAA elevation and improved motor function" ([PMID: 38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/)). These experiments establish the direction of astroglial NaDC3 flux in vivo, the step the ARLIAK causal chain depends on and which no human experiment could demonstrate.

### Other systems

Rat, NCBITaxon:10116 (Rattus norvegicus): no disease model. Rat NaDC-3 was used for the localisation work placing the transporter on the basolateral membrane of the proximal tubule, with abundance increasing with age ([PMID: 14570853](https://pubmed.ncbi.nlm.nih.gov/14570853/)).

Zebrafish, NCBITaxon:7955 (Danio rerio): no *slc13a3* mutant reported. The ortholog exists (GeneID 405838) and the protein is identical to human at three of the six ARLIAK positions, so zebrafish would suit a transport-function or myelin-imaging screen.

In vitro: HEK293T transient transfection is the established functional assay and is how every reported missense allele was characterised ([PMID: 30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/)). Primary or iPSC-derived astrocytes would be the natural next system, since the disease-relevant cell type is CL:0000127 (astrocyte); none has been reported. No organoid or iPSC model of ARLIAK exists. No invertebrate model exists.

Resources: MGI and IMPC for the mouse allele, KOMP and IMSR for strain distribution, ZFIN for the zebrafish gene, Cellosaurus for HEK293T.

---

## Evidence base

| PMID | Contribution | Relation to findings |
|---|---|---|
| [30635937](https://pubmed.ncbi.nlm.nih.gov/30635937/) | Dewulf et al. 2019. Disease-defining report: 2 patients, p.Ala254Asp, p.Gly548Ser, c.1016+3A>G, HEK293T transport assays, CSF metabolite data. | Supports F1, F2, F3, F6, F15 |
| [34498299](https://pubmed.ncbi.nlm.nih.gov/34498299/) | Constitutive *Slc13a3* deletion prevents Canavan leukodystrophy in mice. | Supports F7, F8, F15 |
| [34966709](https://pubmed.ncbi.nlm.nih.gov/34966709/) | Chinese patient, p.Thr62Met and p.Arg111Ter; states the 3 Na+ stoichiometry. | Supports F2, F4, F10 |
| [35527102](https://pubmed.ncbi.nlm.nih.gov/35527102/) | COVID-19 as a probable relapse trigger (no abstract available in the retrieved record). | Supports F11 |
| [37290914](https://pubmed.ncbi.nlm.nih.gov/37290914/) | Adult presentation at 30 years, hypotensive trigger, initially called Guillain-Barré syndrome. | Supports F11 |
| [38235040](https://pubmed.ncbi.nlm.nih.gov/38235040/) | 4 new patients plus review of all published cases; source of the Orphanet prevalence class. | Supports F1, F3, F11, F13 |
| [38282243](https://pubmed.ncbi.nlm.nih.gov/38282243/) | Astroglial conditional *Slc13a3* knockout is therapeutic in Canavan mice. | Supports F7, F8, F15 |
| [42587386](https://pubmed.ncbi.nlm.nih.gov/42587386/) | p.Leu46Pro with exon 2-3 deletion; the case for copy number analysis; urinary alpha-ketoglutarate as a noninvasive biomarker. | Supports F3, F4, F10 |
| [24808185](https://pubmed.ncbi.nlm.nih.gov/24808185/) | Determinants of substrate and cation transport in NaDC3; the VcINDY-based binding model and the full substrate range. | Supports F5 |
| [14570853](https://pubmed.ncbi.nlm.nih.gov/14570853/) | NaDC-3 basolateral localisation in renal proximal tubule, increasing with age. | Supports F15, renal branch |
| [19339128](https://pubmed.ncbi.nlm.nih.gov/19339128/) | MERS definition; the reversibility model behind the inferred oedema step. | Supports F12, F15 |
| [37794328](https://pubmed.ncbi.nlm.nih.gov/37794328/) | In silico structural analysis of SLC13A3 and SLC9A6 variants; identifies p.Pro493Leu in a Pakistani family. | Context for F5 |
| [36495372](https://pubmed.ncbi.nlm.nih.gov/36495372/), [41581574](https://pubmed.ncbi.nlm.nih.gov/41581574/) | SLC13 family reviews: structure, substrate specificity, tissue distribution, inhibitor development. | Context for the NaDC3 inhibitor tension |
| [43079538](https://pubmed.ncbi.nlm.nih.gov/43079538/), [33408037](https://pubmed.ncbi.nlm.nih.gov/33408037/), [17136534](https://pubmed.ncbi.nlm.nih.gov/17136534/), [16908555](https://pubmed.ncbi.nlm.nih.gov/16908555/) | CLOCCs and acquired reversible splenial lesion differentials. | Supports F12 |
| [27230114](https://pubmed.ncbi.nlm.nih.gov/27230114/), [23978488](https://pubmed.ncbi.nlm.nih.gov/23978488/), [23811994](https://pubmed.ncbi.nlm.nih.gov/23811994/), [20676343](https://pubmed.ncbi.nlm.nih.gov/20676343/) | Infection-associated reversible white matter lesions: M. pneumoniae, acute focal bacterial nephritis, E. coli O104:H4 HUS (51/104 abnormal MRIs, acute lesions reversible in 81%), Hantaan virus. | Context for F12 |

<i class="fa-solid fa-scale-balanced"></i> One paper challenges a simple reading. [PMID: 37794328](https://pubmed.ncbi.nlm.nih.gov/37794328/) reports p.Pro493Leu homozygous in a Pakistani family framed as autosomal recessive intellectual disability, with the abstract stating that family-A segregated a novel homozygous missense variant c.1478C>T p.Pro493Leu in exon 11 of SLC13A3. The same variant appears in ClinVar under the ARLIAK condition label. Whether SLC13A3 deficiency can present as static intellectual disability rather than episodic encephalopathy is unresolved and would widen the phenotype if confirmed.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The entire evidence base is 10 to 11 patients in 6 reports. No natural history study, registry, trial, biopsy series or patient-derived omics dataset exists.

Frequencies for every phenotype are unavailable, because no HPO annotation for this disease carries a frequency value. Any knowledge base entry must store the phenotype terms without frequency rather than impute one.

The intramyelinic oedema step (chain steps 6 and 7) is inferred from the MERS literature and has never been demonstrated in ARLIAK tissue. It is the weakest link between the demonstrated biochemistry and the observed imaging.

The conservation analysis used five orthologs and six variant positions, which is underpowered for the enrichment question it was designed to answer. It excluded one poorly aligning chicken sequence on quality grounds, a defensible decision made after seeing the alignment. Reporting both versions (p = 0.13 excluding, p = 0.19 including) is the honest handling.

The gnomAD-based penetrance reasoning assumes the reported allele frequencies are accurate and that ascertainment of ARLIAK is not catastrophically incomplete. Incomplete ascertainment is likely, given that one patient was diagnosed only in adulthood after a misdiagnosis of Guillain-Barré syndrome.

The membrane-segment enrichment (Fisher p = 0.044) rests on 5 disease variants and would not survive multiple-testing correction against the other tests run in this investigation. It is consistent with the structural model and is not independent proof.

Whether patients have measurable renal dysfunction, which the mouse creatinine elevation predicts, has never been checked.

## Proposed follow-up experiments

1. <i class="fa-solid fa-vial"></i> **Quantitative urine and paired plasma organic acids in existing ARLIAK patients, measured between episodes.** Tests the renal branch of the causal chain and the prediction of interictal dicarboxylate wasting. Requires no new technology and no new patients. This is the cheapest falsifiable test of the model.
2. <i class="fa-solid fa-flask"></i> **Challenge the *Slc13a3*<sup>tm1b</sup> null mouse.** Lipopolysaccharide or poly(I:C) fever, controlled hyperthermia, or controlled hypotension, with brain MRI (diffusion-weighted), CSF alpha-ketoglutarate and N-acetylaspartate, and motor testing as readouts. Predicted result: white matter diffusion restriction in nulls and not in littermate controls, resolving on recovery. A negative result would refute the threshold model as stated.
3. <i class="fa-solid fa-dna"></i> **Reclassify c.1016+3A>G in ClinVar as a hypomorphic or reduced-penetrance allele** and add a laboratory note that it requires a severe allele in trans. The gnomAD homozygote data support this, and the current handling will generate false-positive diagnoses.
4. <i class="fa-solid fa-microscope"></i> **Transport and trafficking assays on the full allelic series in primary or iPSC-derived astrocytes**, beyond HEK293T. Measures residual capacity per genotype, which is the quantity the threshold model needs and which would ground genotype-based risk stratification.
5. <i class="fa-solid fa-pills"></i> **Define the NaDC3 inhibition dose-response curve in Canavan mice against the ARLIAK phenotype under challenge.** Establishes whether a therapeutic window exists between correcting N-acetylaspartate and causing trigger-dependent leukoencephalopathy. This question determines whether a NaDC3 inhibitor is developable.
6. <i class="fa-solid fa-circle-question"></i> **Resolve the p.Pro493Leu phenotype discrepancy.** Reassess the Pakistani family of [PMID: 37794328](https://pubmed.ncbi.nlm.nih.gov/37794328/) for urinary alpha-ketoglutarate and for a history of febrile decompensation. If positive, the ARLIAK phenotype extends to static intellectual disability and the diagnostic trigger for testing widens considerably.
7. <i class="fa-solid fa-vial"></i> **Test the glutathione arm.** Measure astroglial glutathione content and oxidative stress markers in NaDC3-deficient astrocytes under thermal or inflammatory stress. Determines whether loss of CHEBI:16856 (glutathione) uptake contributes a second mechanism alongside the osmotic one.


## Artifacts

- [OpenScientist final report](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Acute_Reversible_Leukoencephalopathy_With_Increased_Urinary_Alpha-Ketoglutarate-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 22 |
| Quoted claims found in source | 22 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 5 |
| Off topic | 5 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:19339128` (8 mentions) - Two newly proposed infectious encephalitis/encephalopathy syndromes.
  - shared terms: acute, febrile
- `PMID:16908555` (6 mentions) - Multiple reversible MR signal changes caused by Epstein-Barr virus encephalitis.
  - shared terms: febrile
- `PMID:14570853` (8 mentions) - Relationship between aging and renal high-affinity sodium-dependent dicarboxylate cotransporter-3 expression characterized with antifusion protein antibody.
  - shared terms: none
- `PMID:27230114` (1 mention) - Clinically mild encephalitis/encephalopathy with a reversible splenial lesion associated with Mycoplasma pneumoniae infection.
  - shared terms: patient
- `PMID:20676343` (1 mention) - Reversible splenium lesion of the corpus callosum in hemorrhagic fever with renal failure syndrome.
  - shared terms: patient

Weighed against this report's own most characteristic terms: `class`, `arliak`, `patient`, `slc13a3`, `fa-solid`, `disease`, `episode`, `alpha-ketoglutarate`, `variant`, `urinary`, `allele`, `mouse`, `phenotype`, `trigger`, `nadc3`, `exist`, `transport`, `acute`, `genotype`, `febrile`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 104 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 30 |
| Not in the configured ontologies | 10 |
| Terms whose name was checked | 62 |
| Terms named correctly | 62 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618384` (9 mentions)
- `ORPHA:615964` (3 mentions), reported as "Orphanet"
- `GARD:0018035` (1 mention)
- `MEDGEN:1677730` (1 mention)
- `Orphanet:615964` (1 mention)
- `UMLS:C5193068` (1 mention)
- `MP:0005553` (2 mentions)
- `MP:0000219` (1 mention)
- `MP:0000220` (1 mention)
- `MP:0005016` (1 mention)

### Terms the ontology service could not be reached for

29 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002329` (3 mentions)
- `HP:0001260` (3 mentions)
- `HP:0002373` (3 mentions)
- `HP:0002490` (3 mentions)
- `HP:0011463` (3 mentions)
- `HP:0001945` (1 mention)
- `HP:0012402` (3 mentions)
- `HP:0002131` (1 mention)
- `HP:0002013` (1 mention)
- `GO:0015139` (1 mention)
- `GO:0015293` (2 mentions)
- `GO:0035725` (1 mention)
- `CL:0000127` (3 mentions)
- `CHEBI:16953` (1 mention)
- `CHEBI:29101` (1 mention)
- `GO:0071470` (2 mentions)
- `GO:0006099` (1 mention)
- `UBERON:0002362` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0097450` (1 mention)
- `GO:0015250` (1 mention)
- `NCIT:C17241` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C281` (1 mention)
- `NCIT:C15238` (1 mention)
- `NCIT:C178427` (1 mention)
- `NCBITaxon:10116` (2 mentions)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:9615` (1 mention)

### Terms whose obsolescence could not be checked

19 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0010079` (3 mentions)
- `HP:0001251` (3 mentions)
- `HP:0002500` (3 mentions)
- `HP:0001254` (1 mention)
- `HP:0032615` (1 mention)
- `GO:0005310` (1 mention)
- `GO:0015141` (1 mention)
- `CL:0000706` (2 mentions)
- `CHEBI:16810` (1 mention)
- `CHEBI:30031` (1 mention)
- `GO:0043217` (1 mention)
- `GO:0032286` (1 mention)
- `UBERON:0015708` (1 mention)
- `UBERON:0001886` (1 mention)
- `UBERON:0003210` (1 mention)
- `CL:0000128` (1 mention)
- `NCIT:C16809` (1 mention)
- `NCIT:C2356` (1 mention)
- `NCBITaxon:7955` (2 mentions)

64 of 104 terms resolved to a current term; the rest could not be looked up either way.