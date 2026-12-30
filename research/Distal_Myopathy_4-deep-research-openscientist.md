---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T23:25:05.051999'
end_time: '2026-12-04T23:30:10.479123'
duration_seconds: 305.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Myopathy 4
  mondo_id: MONDO:0013550
  category: Mendelian
  causal_genes: FLNC
  omim_id: OMIM:614065
  synonyms: myopathy, distal, type 4; distal ABD-filaminopathy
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
provider_job_id: f7edb474-eb6c-429c-b725-b45e3570d87f
provider_job_url: https://www.openscientist.io/job/f7edb474-eb6c-429c-b725-b45e3570d87f
run_metadata:
  job_id: f7edb474-eb6c-429c-b725-b45e3570d87f
citation_count: 39
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 27
  quotes_valid: 27
  relevance_assessed: 42
  on_topic: 16
  off_topic: 2
  off_topic_references:
  - PMID:34297413
  - PMID:36171660
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 37
  not_found: 1
  obsolete: 1
  unverifiable: 11
  confabulation_rate: 0.026
  labels_checked: 32
  labels_matching: 16
  labels_mismatched: 10
  mislabelled_terms:
  - term_id: MONDO:0013550
    reported_labels:
    - MONDO ID
    ontology_label: distal myopathy with posterior leg and anterior hand involvement
  - term_id: HP:0002460
    reported_labels:
    - Defining feature
    ontology_label: Distal muscle weakness
  - term_id: HP:0009005
    reported_labels:
    - Usually presenting complaint
    ontology_label: Weakness of the intrinsic hand muscles
  - term_id: HP:0003431
    reported_labels:
    - Common
    ontology_label: Decreased motor nerve conduction velocity
  - term_id: HP:0003693
    reported_labels:
    - Accompanies weakness
    ontology_label: Distal amyotrophy
  - term_id: HP:0003236
    reported_labels:
    - Variable
    ontology_label: Elevated circulating creatine kinase activity
  - term_id: HP:0003458
    reported_labels:
    - 9/9 tested
    ontology_label: 'EMG: myopathic abnormalities'
  - term_id: HP:0003557
    reported_labels:
    - Common
    ontology_label: Increased variability in muscle fiber diameter
  - term_id: UBERON:0011907
    reported_labels:
    - Soleus
    ontology_label: gastrocnemius medialis
  - term_id: NCIT:C2985
    reported_labels:
    - targeted therapy
    ontology_label: Diabetes Mellitus
  labels_variant: 6
  unresolved_terms:
  - HP:0008996
  obsolete_terms:
  - term_id: HP:0002355
    ontology_label: obsolete Difficulty walking
    replaced_by: HP:0001288
  unresolvable_prefixes:
  - ORPHA
  service_unreachable: 9
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 32
artifact_sources:
  openscientist_artifacts_zip: 32
artifacts:
- filename: final_report.html
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_flnc_abd_conservation.csv
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_abd_conservation.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist flnc abd conservation
- filename: provenance_flnc_clinvar_plp.csv
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_clinvar_plp.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist flnc clinvar plp
- filename: provenance_flnc_clinvar_plp_annotated.csv
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_clinvar_plp_annotated.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist flnc clinvar plp annotated
- filename: provenance_plot_1.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_12.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_12.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_12.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_12.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 12
- filename: provenance_plot_13.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_13.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 13
- filename: provenance_plot_13.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_13.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 13
- filename: provenance_plot_2.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Myopathy 4
- **MONDO ID:** MONDO:0013550 (if available)
- **Causal gene(s):** FLNC
- **OMIM:** OMIM:614065
- **Synonyms:** myopathy, distal, type 4; distal ABD-filaminopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Myopathy 4** covering all of the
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

# Distal myopathy 4 (MONDO:0013550, OMIM 614065): disease characteristics research report

## Summary

**Distal myopathy 4 (MPD4), also called distal ABD-filaminopathy, is caused by heterozygous missense variants in the N-terminal actin-binding domain (ABD) of FLNC**, the gene encoding filamin C (HGNC:3756, NCBI Gene 2318, UniProt Q14315, chromosome 7q32.1, 2725 amino acids, transcript NM_001458.5). Four causal alleles are published across five families and 26 affected individuals worldwide: p.Ala193Thr, p.Cys203Tyr, p.Met222Val and p.Met251Thr. Every one of these residues lies in the second calponin-homology subdomain (CH2, residues 163 to 270). The clinical picture is adult-onset, symmetric, slowly progressive weakness and wasting of the anterior upper limb and posterior lower limb muscles, with sparing of tibialis anterior even in advanced disease, preserved ambulation in all published patients, creatine kinase normal to mildly raised, and no cardiac or respiratory involvement ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)).

Position within FLNC determines which of three diseases occurs. ABD missense variants give MPD4. Rod-domain and Ig24 dimerization-domain variants give myofibrillar myopathy 5 (OMIM 609524), with proximal weakness, desmin and myotilin aggregates, and cardiac and respiratory failure. Truncating variants anywhere in the gene give arrhythmogenic and dilated cardiomyopathy through haploinsufficiency. The mechanism that separates MPD4 from the other two is a gain of function: the ABD substitutions **increase** filamin C affinity for F-actin rather than destroying it ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)). Structural analysis performed for this report places all four residues in the buried core of CH2 and not at the CH1-CH2 interface, which identifies CH2 fold destabilization as the shared initiating lesion.

Ten findings were recorded over five iterations, five of them original quantitative analyses rather than literature synthesis. A ClinVar audit of all 1,418 pathogenic/likely pathogenic FLNC records showed that 92.8% carry composite trait sets naming three diseases at once, so variant databases cannot establish the domain-phenotype rule and the report sources it from segregating family studies instead. A conservation and population-frequency analysis found all four residues invariant across 40 vertebrate orthologs and absent from 1.45 million gnomAD alleles. A structured phenotype comparison of 5 ABD cohorts (26 individuals) against 5 rod cohorts (46 individuals) identified aggregate-free myopathology as the feature that statistically separates the two diseases (1/4 vs 5/5, Fisher p = 0.0476), with cardiac and respiratory sparing at p = 0.0079 each. An AlphaFold structural test refuted the CH1-CH2 interface hypothesis (p = 0.398) and supported a core-packing hypothesis (p = 0.0266). An epidemiological bound from a 219-patient genotyped distal myopathy cohort in which FLNC was absent places MPD4 prevalence below 0.65 per million. A ClinicalTrials.gov query found zero interventional trials in any FLNC-related myopathy.

---

## Section 1. Disease information

<i class="fa-database"></i> MPD4 is an autosomal dominant Mendelian myopathy of adult onset. The clinical description is **patient-derived**, resting on a small number of primary family reports. The gene-level, variant-level and structural information is **aggregated** from ClinVar, gnomAD v4, UniProt and AlphaFold DB. The mechanistic information mixes in vitro biochemistry on recombinant ABD fragments, cell culture, non-human model organisms, and computational inference; these sources are labelled separately throughout.

| Field | Value |
|---|---|
| Preferred name | Distal myopathy 4 |
| MONDO ID | MONDO:0013550 |
| OMIM | 614065 (phenotype); FLNC gene entry 102565 |
| Orphanet | ORPHA:603 "Distal myopathy" (parent term). MPD4 has no separate ORPHA code |
| ICD-10 | G71.0 (muscular dystrophy). No MPD4-specific code |
| ICD-11 | 8C70.Y "Other specified muscular dystrophy". No MPD4-specific code |
| MeSH | D049288 "Distal Myopathies"; D020966 "Muscular Dystrophies". No MPD4 descriptor |
| MedGen | C3279249 |
| Synonyms | Myopathy, distal, type 4; MPD4; distal ABD-filaminopathy; distal filaminopathy; filamin C-related distal myopathy; Williams distal myopathy |
| Category | Mendelian, autosomal dominant |
| Causal gene | FLNC (filamin C), HGNC:3756, NCBI Gene 2318 |

### Disambiguation from similarly numbered diseases

<i class="fa-triangle-exclamation"></i> The serial name "distal myopathy, type 4" is easy to confuse with other numbered distal myopathies that have different causal genes. MPD1 is *MYH7* (Laing distal myopathy, OMIM 160500). MPD2 is *MATR3* (OMIM 606070). MPD3 maps to 8p22-q11 and 12q13-q22 without a confirmed gene. MPD5 and MPD6 involve *ACTN2*. Only MPD4, OMIM 614065, MONDO:0013550, is FLNC. Every clinical statement in this report is sourced to a family carrying a confirmed FLNC ABD variant. Part of the difficulty is that FLNC itself causes several distinct diseases, which is addressed in Section 4.

---

## Section 2. Etiology

### Disease causal factors

A single heterozygous missense substitution in the FLNC N-terminal actin-binding domain. The complete published allelic series:

| cDNA (NM_001458.5) | Protein | Subdomain | Family | n affected | PMID |
|---|---|---|---|---|---|
| c.752T>C | p.Met251Thr | CH2 | Australian kindred | 14 | [15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/), [21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/) |
| c.577G>A | p.Ala193Thr | CH2 | Italian family | 5 | [21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/) |
| c.664A>G | p.Met222Val | CH2 | Italian family | 4 | [30685713](https://pubmed.ncbi.nlm.nih.gov/30685713/) |
| c.608G>A | p.Cys203Tyr | CH2 | French | 1 | [32607581](https://pubmed.ncbi.nlm.nih.gov/32607581/) |
| c.577G>A | p.Ala193Thr | CH2 | Japanese siblings, independent | 2 | [41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/) |

All four residues lie within CH2 (163 to 270). No MPD4 allele has been reported in CH1 (43 to 150). The founding study established linkage in the Australian kindred to a single 18.6 Mbp region of chromosome 7 containing 151 genes, then sequenced FLNC: "*Sequencing of FLNC cDNA identified a c.752T>C (p.Met251Thr) mutation in the N-terminal actin-binding domain (ABD); this mutation segregated with the disease and was absent in 200 controls. We identified an Italian family with the same phenotype and found a c.577G>A (p.Ala193Thr) filamin C ABD mutation that segregated with the disease*" ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)).

The p.Cys203Tyr allele is explicitly assigned to this OMIM entry: "*A novel heterozygous missense variant c.608G>A, p.(Cys203Tyr) in the actin binding domain of FLCN was found to cause an upper limb distal myopathy (MIM #614065)*" ([PMID: 32607581](https://pubmed.ncbi.nlm.nih.gov/32607581/)). The p.Met222Val allele was reported as "*a novel mutation in exon 3 of FLNC gene (c.A664G:p.M222V), within the N-terminal actin-binding (ABD) domain*" ([PMID: 30685713](https://pubmed.ncbi.nlm.nih.gov/30685713/)).

### Genetic risk factors beyond the causal variant

<i class="fa-circle-question"></i> None established. No modifier locus has been mapped for MPD4. Genetic background effects are plausible given that the same p.Ala193Thr allele produces distal onset in an Italian family and proximal onset in Japanese siblings, but with 26 published patients no modifier study has been possible.

### Environmental risk factors

<i class="fa-circle-xmark"></i> None identified. No toxin, drug, infection or occupational exposure is implicated. Age is a determinant of expression rather than a risk factor, since onset is in the fourth decade on average. Sex shows no reported effect.

### Protective factors

<i class="fa-circle-xmark"></i> None identified, genetic or environmental.

### Gene-environment interactions

<i class="fa-lightbulb"></i> One mechanistically motivated and partly supported interaction exists: contractile activity. In zebrafish lacking filamin C, muscle fibres form normally and then dissolve in an activity-dependent manner, establishing that damage requires mechanical load rather than failure of developmental specification ([PMID: 22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/)). The human prediction, that high-load eccentric exercise accelerates MPD4 progression while the low-load tibialis anterior is spared, is untested. A parallel observation in a different filaminopathy context is that strenuous treadmill exercise significantly increased sarcomeric lesion density in heterozygous R349P desmin knock-in mice and their wild-type siblings, with the authors concluding "*Eccentric and high-intensity physical activity may exhibit a disease-promoting effect on skeletal muscles in desminopathy*" ([PMID: 40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/)).

---

## Section 3. Phenotypes

The canonical description comes from the Australian kindred and is reproduced in the Italian and French families: "*Affected patients had a slowly progressive condition with symmetric, distal weakness and wasting of the anterior upper and posterior lower limbs, with sparing of tibialis anterior, even in advanced disease. All patients remained ambulant and there was no evidence of cardiac or respiratory muscle involvement*" ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)).

| Phenotype | Type | Onset | Severity | Progression | Frequency | HPO term |
|---|---|---|---|---|---|---|
| Distal muscle weakness | Clinical sign | Adult, mean 32.5 y | Mild to moderate | Progressive over decades | Defining feature | HP:0002460 |
| Hand and forearm weakness and wasting | Clinical sign | Adult | Moderate | Progressive | Usually presenting complaint | HP:0009005 |
| Posterior calf weakness | Clinical sign | Adult | Mild to moderate | Progressive | Common | HP:0003431 |
| Tibialis anterior sparing | Clinical sign | Throughout | n/a | Persists into advanced disease | Discriminating sign | contrast HP:0008996 |
| Distal amyotrophy | Physical manifestation | Adult | Moderate | Progressive | Accompanies weakness | HP:0003693 |
| Preserved ambulation | Clinical sign | Lifelong | n/a | Stable | 5/5 ABD cohorts | contrast HP:0002355 |
| Elevated creatine kinase | Laboratory abnormality | Adult | Mild, normal to 2.5-4.5 × ULN | Stable | Variable | HP:0003236 |
| Myopathic EMG | Laboratory abnormality | Adult | n/a | n/a | 9/9 tested | HP:0003458 |
| Increased fibre size variation | Laboratory abnormality | Adult | Non-specific | n/a | Common | HP:0003557 |
| Absent cardiac involvement | Negative finding | n/a | n/a | n/a | 0/5 ABD cohorts | contrast HP:0001638 |
| Absent respiratory involvement | Negative finding | n/a | n/a | n/a | 0/5 ABD cohorts | contrast HP:0002747 |
| Absent protein aggregates | Negative pathology | n/a | n/a | n/a | 3/4 biopsied cohorts | contrast HP:0003557 |

### Quantified frequency against the comparator disease

<i class="fa-chart-column"></i> A phenotype matrix was built covering every primary report of an FLNC ABD variant (5 cohorts, 26 individuals) and FLNC rod/Ig-domain cohorts (5 cohorts, 46 individuals). Cohort-level Fisher exact tests, permissive coding:

| Feature | ABD | Rod/Ig24 | Odds ratio | Fisher p |
|---|---|---|---|---|
| Pathological protein aggregates on biopsy | 1/4 | 5/5 | 0 | **0.0476** |
| Cardiac involvement | 0/5 | 4/4 | 0 | **0.0079** |
| Respiratory muscle weakness | 0/5 | 4/4 | 0 | **0.0079** |
| Distal weakness at onset | 4/5 | 1/5 | 16 | 0.206 |
| Hand or anterior upper-limb involvement | 4/5 | 1/5 | 16 | 0.206 |
| Ambulation preserved | 5/5 | 1/3 | inf | 0.107 |

Onset age does not separate the groups: ABD mean 32.5 years (range 25 to 45, 4 cohorts) versus rod mean 36.2 years (range 5 to 50, 5 cohorts), Mann-Whitney U = 6.5, one-sided p = 0.229.

{{figure:plot_8.png|caption=Phenotype matrix of every published FLNC actin-binding-domain cohort against FLNC rod and Ig-domain cohorts, with Fisher exact tests on the discriminating features. Aggregate-free myopathology separates the two diseases at p = 0.0476; cardiac and respiratory sparing at p = 0.0079 each; clinical distribution of weakness does not reach significance.}}

A strict sensitivity analysis recoded cardiac and respiratory status as missing wherever the primary report did not explicitly assess the organ. The aggregate contrast is unchanged at 1/4 vs 5/5, p = 0.0476. Cardiac falls to 0/2 vs 4/4, p = 0.067, and respiratory to 0/1 vs 4/4, p = 0.20.

{{figure:plot_9.png|caption=Sensitivity analysis recoding cardiac and respiratory status as missing where the primary report did not explicitly assess the organ. The aggregate-free myopathology contrast survives at p = 0.0476; the organ-sparing contrasts rest on a single explicitly assessed kindred and weaken to p = 0.067 and p = 0.20.}}

<i class="fa-triangle-exclamation"></i> The apparent sparing of heart and diaphragm, which is the practically important difference from rod-domain disease for surveillance planning, survives only in the one kindred where it was explicitly sought. It should be reported as "not observed in 14 explicitly assessed individuals" rather than as established organ sparing, and ABD carriers still warrant a baseline cardiac assessment.

### Two cohorts that break the distal rule

<i class="fa-scale-balanced"></i> Reported here rather than smoothed over. The p.Met222Val family had myofibrillar changes on biopsy: "*Muscle biopsy, performed in one subject, identified relevant myofibrillar abnormalities*" ([PMID: 30685713](https://pubmed.ncbi.nlm.nih.gov/30685713/)). The Japanese p.Ala193Thr siblings began proximally in their 40s, and "*The younger brother was initially suspected to have spinal muscular atrophy based on electromyography findings*" ([PMID: 41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/)). The serial name "distal myopathy 4" names the modal presentation of the Australian and Italian kindreds. A proximal-onset FLNC-ABD patient is still MPD4.

### Quality of life impact

<i class="fa-circle-question"></i> Not available as a measured quantity. No formal instrument (EQ-5D, SF-36, PROMIS, INQoL, ACTIVLIM) has been applied to an MPD4 cohort. Reported impact is on manual dexterity, grip and fine motor tasks, and secondarily on walking endurance.

---

## Section 4. Genetic and molecular information

### Gene and protein

FLNC, 7q32.1, 48 exons spanning 29 kb, canonical transcript NM_001458.5, protein NP_001449.3, 2725 amino acids. Domain architecture: N-terminal 1 to 42, CH1 43 to 150, CH2 163 to 270 (CH1 plus CH2 constitute the ABD, InterPro IPR001715), ROD1 comprising Ig-like repeats 1 to 15 up to residue 1761, hinge 1 at 1762 to 1793, ROD2 comprising repeats 16 to 23 up to 2600, and the Ig24 dimerization domain 2601 to 2725. The ABD is encoded by exons 2 to 5 and constitutes 270/2725 = 9.9% of the protein.

{{figure:plot_7.png|caption=FLNC domain map showing distal myopathy 4 actin-binding-domain variants, myofibrillar myopathy 5 rod and dimerization-domain variants, and the alleles carried by every existing animal model. No model carries a patient ABD allele.}}

### Variant classification under ACMG/AMP

| Criterion | Evidence |
|---|---|
| **PM2** absent from population databases | gnomAD v4: c.608G>A p.Cys203Tyr allele count 0 of 1,447,158 exome alleles; c.577G>A p.Ala193Thr absent entirely |
| **PM1** critical functional domain | ABD is a defined functional domain with a specific disease association; FLNC missense constraint is high (missense Z = 6.57, o/e missense 0.750) |
| **PP3** computational support | All four residues invariant in 40/40 vertebrate FLNC orthologs; conserved in paralogs FLNA (P21333) and FLNB (O75369) |
| **PP1** co-segregation | Demonstrated in the Australian and both Italian kindreds |

ClinVar GRCh38 coordinates: p.Ala193Thr = chr7:128835550, classified Pathogenic/Likely pathogenic with multiple submitters and no conflicts; p.Cys203Tyr = chr7:128837166, Likely pathogenic.

### Conservation and constraint

<i class="fa-dna"></i> 40 FLNC orthologous sequences (2500 to 2900 aa) spanning primates, rodents, carnivores, cetaceans, bats, monotremes (*Ornithorhynchus anatinus*), reptiles (*Podarcis muralis*, *Pogona vitticeps*, *Chrysemys picta*), amphibians (*Leptobrachium leishanense*, *Microcaecilia unicolor*) and teleosts (*Lates calcarifer*, *Oncorhynchus kisutch*) were retrieved from UniProt and residues mapped to human Q14315 by unique flanking k-mer anchoring. Ala193, Cys203, Met222 and Met251 are identical in 40/40 orthologs (100%). Arg269 is conserved in 35/36 (97%, lysine in *Microcaecilia unicolor*). The same four residues occupy the aligned positions in human FLNA and FLNB.

{{figure:plot_6.png|caption=Conservation of the five FLNC CH2 residues mutated in distal myopathy 4 across all available vertebrate FLNC orthologs and the FLNA and FLNB paralogs. Ala193, Cys203, Met222 and Met251 are invariant in 40 of 40 orthologs.}}

{{figure:plot_5.png|caption=k-mer anchored cross-species and cross-paralog conservation of the FLNC CH2 residues. Unique flanking k-mer anchoring replaced an earlier hand-written alignment that a mouse-ortholog sanity check showed to be unreliable.}}

{{figure:plot_4.png|caption=Earlier Needleman-Wunsch alignment of filamin actin-binding domains, retained to document the methodological correction. A sanity check against the mouse ortholog revealed errors in this alignment, which motivated the k-mer anchoring approach used for the final conservation call.}}

Gene-level constraint from gnomAD: pLI = 0.99999954, o/e LoF = 0.358 (90% CI 0.302 to 0.426), LoF Z = 8.69, missense Z = 6.57, o/e missense = 0.750. <i class="fa-triangle-exclamation"></i> The near-complete intolerance to loss of function is relevant to the separate truncating-variant cardiomyopathy phenotype, not to MPD4, which is a gain of function.

### Variant type and origin

Missense, single nucleotide substitution, germline. No somatic MPD4 variant is reported. No MPD4 case is attributable to a repeat expansion, aneuploidy, translocation or inversion, so karyotype, FISH and chromosomal microarray are uninformative. One structural variant has recently been described in FLNC causing distal myopathy, an insertion of two inverted fragments from intron 2 into exon 3 producing a frameshift, identified by family-based genome sequencing in a family where two relatives had initially been given referral diagnoses of Charcot-Marie-Tooth disease and amyotrophic lateral sclerosis ([PMID: 42244138](https://pubmed.ncbi.nlm.nih.gov/42244138/)). That variant is a frameshift and therefore falls into the truncating class rather than the ABD missense class, but it maps to the ABD-encoding exons and widens the mutational spectrum of FLNC distal disease.

### Functional consequence: gain of function

<i class="fa-circle-check"></i> "*The two filamin C ABD mutations increase actin-binding affinity in a manner similar to filamin A and filamin B ABD mutations*" ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)). This is the single most important mechanistic fact about MPD4. Cell-culture expression of the p.Met251Thr ABD also showed reduced nuclear localization. The gain-of-function direction means gene replacement or FLNC upregulation is mechanistically inappropriate as a therapy.

Structural precedent exists in the paralog filamin B, where disease substitutions in CH2 raise actin affinity without collapsing the fold: "*The conservation of tertiary structure in the presence of these mutations shows that the compact ABD conformation is stable to the sequence substitutions*" ([PMID: 19505475](https://pubmed.ncbi.nlm.nih.gov/19505475/)). The homologous FLNB substitutions W148R and M202V lower melting temperature by 6 to 7 degrees C while retaining the compact CH1-CH2 arrangement.

### Genotype-phenotype correlation by domain

| FLNC region | Variant class | Disease | OMIM | Mechanism |
|---|---|---|---|---|
| ABD (CH1-CH2, 43 to 270) | Missense | Distal myopathy 4 | 614065 | Gain of F-actin affinity |
| ROD1, ROD2, Ig24 | Missense, in-frame | Myofibrillar myopathy 5 | 609524 | Ig misfolding, aggregation |
| Anywhere | Truncating (nonsense, frameshift, splice) | Arrhythmogenic / dilated cardiomyopathy | 617047 | Haploinsufficiency |

A review covering the full filaminopathy spectrum states the distinction directly: FLNC mutations "*were also found in families with a distal myopathy phenotype, caused either by mutations in the actin-binding domain of FLNc that result in increased actin-binding and non-specific myopathic abnormalities without myofibrillar myopathy pathology, or a nonsense mutation in the rod domain that leads to RNA instability, haploinsufficiency*" ([PMID: 23109048](https://pubmed.ncbi.nlm.nih.gov/23109048/)).

### <i class="fa-circle-xmark"></i> ClinVar cannot demonstrate this rule

All 1,418 pathogenic/likely pathogenic FLNC records were retrieved via NCBI E-utilities and parsed for protein position, variant class and trait set. 1,316 of 1,418 (92.8%) carry a composite trait set naming distal myopathy, myofibrillar myopathy and cardiomyopathy together. Only 4 variants are annotated distal myopathy exclusively, 92 cardiomyopathy exclusively, 4 myofibrillar exclusively. Using the composite annotations, the apparent ABD share did not differ between "distal myopathy annotated" and "cardiomyopathy annotated" sets (Fisher OR = 1.56, p = 0.555). Using the phenotype-exclusive subsets the comparison is underpowered (n = 4 vs 74; missense share 75% vs 29.7%, OR = 7.09, p = 0.094), directionally consistent with the published rule but not significant. Separately, missense and truncating P/LP variants distribute across FLNC in proportion to domain length, with no ABD enrichment of missense over truncating (63/685 = 9.2% vs 49/508 = 9.6%, OR = 0.95, p = 0.841).

{{figure:plot_1.png|caption=Test of whether ClinVar FLNC variants annotated with distal myopathy cluster in the actin-binding domain relative to cardiomyopathy-annotated variants. Composite trait sets destroy the phenotype signal: Fisher OR = 1.56, p = 0.555.}}

{{figure:plot_2.png|caption=Restricting ClinVar FLNC pathogenic variants to phenotype-exclusive trait sets. Only 4 variants are distal-myopathy-exclusive against 74 cardiomyopathy-exclusive, leaving the comparison underpowered at p = 0.094 despite a directionally correct odds ratio of 7.09.}}

{{figure:plot_3.png|caption=Composition of the 1,418 pathogenic and likely pathogenic ClinVar FLNC records: trait-set composition, variant classes, and positional distribution relative to the actin-binding domain. Missense and truncating variants distribute in proportion to domain length with no ABD enrichment (OR = 0.95, p = 0.841).}}

<i class="fa-triangle-exclamation"></i> Practical consequence for anyone populating a knowledge base: ClinVar classification is evidence of pathogenicity only, not of which FLNC phenotype a variant produces. Most of the 74 ABD missense P/LP variants in ClinVar are not demonstrated MPD4 alleles. A laboratory report naming all three diseases for an ABD missense variant should not be read as predicting cardiac disease.

### Modifier genes

<i class="fa-circle-question"></i> None established for MPD4. Candidates on mechanistic grounds, all untested in this disease: *BAG3*, *CRYAB*, *HSPB7*, *HSPB8*, *SYNPO2*, *XIRP1*, *XIRP2*, *PGM5* (aciculin).

### Epigenetic information and chromosomal abnormalities

<i class="fa-circle-xmark"></i> Not available and not applicable respectively. No methylation, histone or chromatin study of MPD4 muscle exists. No large-scale genetic change causes MPD4.

---

## Section 5. Environmental information

<i class="fa-circle-xmark"></i> **Environmental factors.** None implicated. No toxin, radiation, pollutant or occupational exposure is associated with MPD4 in any report.

**Lifestyle factors.** Mechanical loading is the only candidate, supported by activity-dependent fibre dissolution in filamin C-deficient zebrafish ([PMID: 22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/)) and by exercise-induced lesion formation in a related myofibrillar myopathy mouse model ([PMID: 40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/)). No human exercise study exists in MPD4. Statins and other myotoxic drugs are a general confounder in any myopathy workup and should be excluded at diagnosis; no statin-MPD4 interaction is documented.

**Infectious agents.** <i class="fa-circle-xmark"></i> Not applicable. No pathogen causes or triggers MPD4.

---

## Section 6. Mechanism and pathophysiology

### 6.1 The causal chain

Evidence type is given for every step. Steps marked **[INFERRED]** have no direct experimental demonstration in MPD4 and are stated as hypotheses.

1. **A heterozygous missense variant arises in FLNC exons 3 to 5**, substituting Ala193, Cys203, Met222 or Met251. *Evidence: human genetics, segregation in 5 families ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/), [30685713](https://pubmed.ncbi.nlm.nih.gov/30685713/), [32607581](https://pubmed.ncbi.nlm.nih.gov/32607581/), [41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/)).*
   → This **results in** step 2.

2. **The substitution replaces a buried core-packing residue of the CH2 subdomain.** Burial counts of 22, 24, 22 and 21 neighbouring residues within 10 Å against a CH2 median of 18.5 (Mann-Whitney U = 339.5, one-sided p = 0.0266). Each substitution imposes a large volume change (A193T +28 Å³, C203Y +85 Å³, M222V -23 Å³, M251T -47 Å³) and, in three of four, a large hydropathy drop (-2.5, -3.8, -2.6). *Evidence: computational, this work (AlphaFold AF-Q14315-2-F1-model_v6).*
   → This **leads to** step 3.

3. **Core repacking destabilizes the CH2 fold, loosening the closed, autoinhibited CH1-CH2 arrangement.** **[INFERRED]** *No thermodynamic or hydrogen-deuterium exchange measurement on mutant FLNC CH2 has been published. The inference follows the established model for tandem CH domains in which CH2 occludes the CH1 actin-binding surface, and the measured 6 to 7 degree C melting-temperature drop for homologous FLNB CH2 substitutions ([PMID: 19505475](https://pubmed.ncbi.nlm.nih.gov/19505475/)).*
   → This **results in** step 4.

4. **The exposed CH1 surface raises filamin C affinity for F-actin.** *Evidence: in vitro co-sedimentation with recombinant mutant ABD ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)). This is a measured gain of function.*
   → This **leads to** steps 5 and 5b.

5. **Higher-affinity binding slows filamin C exchange at the Z-disc.** **[INFERRED]** *No FRAP or turnover measurement in MPD4 muscle exists.*

   **5b. The ABD pool available to the nucleus falls.** *Evidence: reduced nuclear localization of the mutant ABD in cultured cells ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)). The downstream consequence of losing nuclear filamin C is unknown and supports no clinical claim here.*
   → Step 5 **causes** step 6.

6. **Impaired detach-and-reattach cycling degrades the mechanical coupling between the Z-disc, the thin filament, and the sarcolemmal integrin and sarcoglycan complexes.** **[INFERRED]** *The necessity of the actin link is demonstrated: "F93A/L98E mutations completely disrupted FLNC-actin interaction while preserving FLNC's ability to interact with other binding partners ITGB1 (β1 integrin) and γ-SAG (γ-sarcoglycan), as well as maintaining FLNC subcellular localization" and "Loss of FLNC-actin interaction in embryonic cardiomyocytes resulted in embryonic lethality and cardiac developmental defects" ([PMID: 37492967](https://pubmed.ncbi.nlm.nih.gov/37492967/)). That allele removes actin binding whereas MPD4 increases it, so it establishes necessity of the interaction, not the MPD4 mechanism.*
   → This **results in** step 7.

7. **Repeated contraction produces cumulative myofibrillar injury without misfolded-Ig aggregation.** *Evidence: activity-dependent fibre dissolution in filamin C-null zebrafish ([PMID: 22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/)); aggregate-free human ABD pathology, "The second variant associated with mutations in the actin-binding domain of filamin C is characterized by weakness of distal muscles and morphologically by non-specific myopathic features" ([PMID: 22961544](https://pubmed.ncbi.nlm.nih.gov/22961544/)); 1/4 vs 5/5 aggregates, Fisher p = 0.0476, this work.*
   → This **causes** step 8.

8. **The muscles under the highest sustained mechanical load fail first: anterior forearm and intrinsic hand muscles, and the posterior calf, with tibialis anterior spared.** *Evidence: human clinical, 14-member kindred ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)). The load explanation for the specific muscle selectivity is **[INFERRED]**: no load measurement or fibre-type analysis across MPD4-affected and MPD4-spared muscles has been done.*
   → This **produces** step 9.

9. **Slowly progressive distal myopathy with preserved ambulation, CK normal to mildly raised, and no cardiac or respiratory failure.** *Evidence: human clinical ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/), [21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)).*

{{figure:plot_13.png|caption=Causal chain for distal myopathy 4 from the CH2 core packing defect to hand and posterior-leg weakness. Demonstrated steps are distinguished from inferred steps, and the branches to rod-domain myofibrillar myopathy 5 and truncating-variant cardiomyopathy are shown.}}

```dot
digraph mpd4 {
  rankdir=TB;
  "FLNC missense\nexons 3-5" -> "Buried CH2\ncore-packing residue\nreplaced";
  "Buried CH2\ncore-packing residue\nreplaced" -> "CH2 fold\ndestabilised" [style=dashed];
  "CH2 fold\ndestabilised" -> "CH1 actin surface\nexposed" [style=dashed];
  "CH1 actin surface\nexposed" -> "Increased F-actin\naffinity";
  "Increased F-actin\naffinity" -> "Slowed Z-disc\nexchange" [style=dashed];
  "Increased F-actin\naffinity" -> "Reduced nuclear\nABD pool";
  "Slowed Z-disc\nexchange" -> "Impaired\nmechanotransduction" [style=dashed];
  "Impaired\nmechanotransduction" -> "Contraction-dependent\ninjury, no aggregates";
  "Contraction-dependent\ninjury, no aggregates" -> "Hand, forearm,\nposterior calf weakness";
  "Hand, forearm,\nposterior calf weakness" -> "Distal myopathy 4\nambulation preserved";

  "FLNC rod / Ig24\nmissense" -> "Ig fold\ndestabilised";
  "Ig fold\ndestabilised" -> "Desmin + myotilin\naggregates";
  "Desmin + myotilin\naggregates" -> "HSPB7 loss,\nCASA failure";
  "HSPB7 loss,\nCASA failure" -> "Myofibrillar myopathy 5\ncardiac + respiratory";

  "FLNC truncating\nvariant" -> "Nonsense-mediated\ndecay";
  "Nonsense-mediated\ndecay" -> "Haploinsufficiency";
  "Haploinsufficiency" -> "Arrhythmogenic /\ndilated cardiomyopathy";
}
```

### 6.2 Structural evidence for step 2, and two refuted alternatives

<i class="fa-microscope"></i> Computational analysis on the AlphaFold model of human filamin C (AF-Q14315-2-F1-model_v6, 2692 residues). Numbering was verified against canonical Q14315 by confirming Ala193, Cys203, Met222, Met251 and Arg269 at the expected positions before any inference was drawn. Model confidence at the four sites is high (pLDDT 90.9, 84.9, 94.3, 93.6; ABD mean 85.1 against 75.1 for the whole model). Arg269 sits in the disordered CH2-ROD1 linker at pLDDT 48.4 and was excluded.

**Test 1, three-dimensional clustering.** Mean pairwise Cβ distance among the four sites is 14.13 Å (maximum 20.98 Å). Against 20,000 random quartets drawn from the whole ABD this is significant (p = 0.0238, null mean 25.12 Å). Against 20,000 random quartets drawn from CH2 alone it is not (p = 0.185, null mean 17.11 Å). <i class="fa-circle-xmark"></i> The apparent clustering is explained entirely by all four residues lying in CH2. They do not form a discrete surface patch.

**Test 2, the CH1-CH2 interface hypothesis.** Minimum distance to any CH1 residue is 16.25 Å (Ala193), 19.25 Å (Cys203), 12.38 Å (Met222) and 6.67 Å (Met251), against a CH2 background median of 15.24 Å (IQR 10.3 to 18.5). Mann-Whitney one-sided U = 199.0, p = 0.398. <i class="fa-circle-xmark"></i> The variant sites are not closer to CH1 than CH2 residues in general. Only Met251 makes interface contact.

{{figure:plot_10.png|caption=AlphaFold structural analysis of the filamin C actin-binding domain. After verifying residue numbering, the four distal myopathy 4 sites show no CH2-specific three-dimensional clustering (p = 0.185 against CH2 quartets) and no proximity to the CH1-CH2 interface (p = 0.398), refuting the simplest version of the interface hypothesis.}}

**Test 3, the burial hypothesis.** Neighbours with Cβ within 10 Å number 22, 24, 22 and 21 for the four sites, against a CH2 background median of 18.5 (IQR 13 to 21, range 3 to 29), placing them at the 75th, 86th, 75th and 64th percentiles. Mann-Whitney one-sided U = 339.5, p = 0.0266. <i class="fa-circle-check"></i> Every wild-type residue is hydrophobic or a thiol (Kyte-Doolittle +1.8, +2.5, +1.9, +1.9), and each substitution either over-stuffs the core (A193T +28 Å³, C203Y +85 Å³) or hollows it (M222V -23 Å³, M251T -47 Å³). Both directions destabilize a folded domain.

{{figure:plot_11.png|caption=The four distal myopathy 4 residues are buried in the CH2 hydrophobic core, at the 64th to 86th percentile of CH2 burial (Mann-Whitney p = 0.0266). Local fold destabilization, not direct CH1 contact, is the shared initiating lesion.}}

This explains why MPD4 produces no protein aggregates. A destabilized CH2 within an otherwise intact 2725-residue protein that still localizes to the Z-disc is a different lesion from a destabilized Ig domain in the rod that becomes an aggregation seed. CH2 is also the shared mutational target across the filamin family: in filamin B, "*Primary variants in FLNB mostly occur in the domain (CH2) and surrounding the hinge-1 region*" ([PMID: 33255942](https://pubmed.ncbi.nlm.nih.gov/33255942/)).

### 6.3 Branches to the other FLNC diseases

**Branch A, rod and Ig24 missense or in-frame variants.** These destabilize an individual Ig-like fold. The misfolded repeat seeds aggregation that recruits desmin, myotilin and other Z-disc proteins. Biophysical work on the C-terminal fragment shows the mechanism directly: the ΔPGL and W2710X mutations "*exposed a hydrophobic groove in the 24th domain thereby reducing their interaction with HspB7*", and W2710X "*formed either monomers or aggregates*" where wild type formed dimers ([PMID: 40564978](https://pubmed.ncbi.nlm.nih.gov/40564978/)). In the W2711X knock-in mouse, "*the expression of heat shock protein beta-7 (HSPB7) is almost completely abolished*" ([PMID: 32887649](https://pubmed.ncbi.nlm.nih.gov/32887649/)). Clinically this gives proximal onset, aggregates, and cardiac and respiratory failure: "*Slowly progressive muscle weakness was mostly pronounced proximally, initially affecting the lower extremities and involving the upper extremities in the course of disease progression*" and "*Patients frequently developed respiratory muscle weakness. About one-third of the patients showed cardiac abnormalities comprising conduction blocks, tachycardia, diastolic dysfunction and left ventricular hypertrophy*" ([PMID: 18055494](https://pubmed.ncbi.nlm.nih.gov/18055494/)).

**Branch B, truncating variants anywhere in FLNC.** Nonsense-mediated decay gives haploinsufficiency and arrhythmogenic or dilated cardiomyopathy. "*New evidence indicates that loss-of-function mutations in filamin C (FLNC) contribute to DCM and portend high risk of ventricular arrhythmia*" ([PMID: 33040239](https://pubmed.ncbi.nlm.nih.gov/33040239/)). In a 534-patient multicentre DCM cohort, "*FLNC, LMNA, DSP, and PLN variants were linked to arrhythmias*" and "*LMNA, FLNC, and BAG3 variants had the highest risk for heart failure and arrhythmogenic adverse outcomes*" ([PMID: 40938777](https://pubmed.ncbi.nlm.nih.gov/40938777/)). This is the commonest clinical context in which FLNC is sequenced today and explains why ClinVar trait annotations are dominated by cardiomyopathy.

### 6.4 Molecular pathways and cellular processes

| Process | GO term | Relevance to MPD4 |
|---|---|---|
| Actin filament binding | GO:0051015 | Directly altered, gain of affinity |
| Actin filament bundle assembly | GO:0051017 | Downstream of altered cross-linking |
| Z disc | GO:0030018 | Primary localization of filamin C |
| Actin filament | GO:0005884 | Binding partner |
| Structural constituent of muscle | GO:0008307 | Molecular function of filamin C |
| Structural molecule activity conferring elasticity | GO:0097493 | Mechanical function |
| Cell-matrix adhesion | GO:0007160 | Via ITGB1 and sarcoglycan links |
| Chaperone-mediated autophagy | GO:0061684 | Central to branch A, hypothetical in MPD4 |

The chaperone-assisted selective autophagy (CASA) pathway, mediated by BAG3, HSPB8 and HSPA8, maintains filamin C turnover under mechanical stress. BAG3 functions as a scaffold linking Hsp70 and small heat shock proteins to signalling components, and the Hsp70-BAG3 module "*serves as a sensor of a mechanical force during mechanotransduction*" ([PMID: 34297413](https://pubmed.ncbi.nlm.nih.gov/34297413/)). HSPB7 controls actin filament assembly through filamin C ([PMID: 36171660](https://pubmed.ncbi.nlm.nih.gov/36171660/)). SYNPO2 isoforms act as adapters engaged in filamin C proteostasis under mechanical stress, with SYNPO2e dynamically transferred into filamin C-containing myofibrillar lesions and recruiting BAG3 into them, data that provide "*evidence for a role of myofibrillar lesions as a transient quality control compartment essential to prevent and repair contraction-induced myofibril damage in muscle*" ([PMID: 34637763](https://pubmed.ncbi.nlm.nih.gov/34637763/)). Aciculin (PGM5) interacts with filamin C and Xin, colocalizes at intercalated discs and myotendinous junctions, and its knockdown in myotubes "*led to failure in myofibril assembly, alignment and membrane attachment, and a massive reduction in myofibril number*" ([PMID: 24963132](https://pubmed.ncbi.nlm.nih.gov/24963132/)). Filamin C is also a substrate of the cardiac-enriched F-box protein Fbxl22 for proteasome-dependent degradation ([PMID: 22972877](https://pubmed.ncbi.nlm.nih.gov/22972877/)).

<i class="fa-triangle-exclamation"></i> None of this pathway biology has been shown to be perturbed in MPD4. It is the mechanism of branch A, where aggregates form. In MPD4 there are no aggregates to clear.

### 6.5 Other mechanism categories

**Protein dysfunction.** Altered binding affinity of a structural cross-linker. Not enzymatic loss, not catalytic.

**Metabolic changes.** <i class="fa-circle-xmark"></i> None characterised in MPD4. Not available.

**Immune system involvement.** <i class="fa-circle-xmark"></i> Absent. Biopsies show no inflammatory infiltrate ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)).

**Tissue damage mechanisms.** Mechanical injury with fibre size variation, internal nuclei, increased endomysial connective tissue and fatty replacement. No oxidative stress, ischaemia or necrosis mechanism documented in MPD4.

**Biochemical abnormalities.** Serum creatine kinase normal to roughly 2.5 to 4.5 times the upper limit of normal, lower than in most dystrophies.

**Epigenetic changes.** <i class="fa-circle-xmark"></i> Not studied. Not available.

### 6.6 Molecular profiling and advanced technologies

<i class="fa-circle-xmark"></i> **No MPD4-specific dataset exists in any omics modality.** No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or multi-omic study has been performed on MPD4 muscle. No CRISPR or RNAi screen has used FLNC ABD variants as a readout.

Informative by contrast, proteomic work on the related diseases exists. An iPSC-derived myogenic platform carrying two truncating FLNc variants (p.Q1662X, p.Y2704X) shows "*poor sarcomeric organization and hallmarks of filaminopathies, including protein aggregation and proteostatic dysfunction, marked by elevated aggresome formation and an increased basal autophagic flux*", with three-dimensional musculoids identifying new disease-associated proteins in ER stress and protein folding such as DNAJC10 ([PMID: 41680819](https://pubmed.ncbi.nlm.nih.gov/41680819/)). Laser capture microdissection of myotendinous junctions has identified filamin C among the z-disc costameric ligands enriched there ([PMID: 25071420](https://pubmed.ncbi.nlm.nih.gov/25071420/)).

<i class="fa-lightbulb"></i> Because MPD4 selects specific muscles and spares tibialis anterior, spatial or single-nucleus profiling of affected and spared muscle from the same patient is the single most informative omics experiment not yet performed.

---

## Section 7. Anatomical structures affected

| Level | Structure | Ontology term | Status |
|---|---|---|---|
| Organ system | Musculoskeletal system | UBERON:0002204 | Affected |
| Organ | Skeletal muscle | UBERON:0001134 | Affected |
| Tissue | Forearm muscle, anterior compartment | UBERON:0001500 | Affected, early |
| Tissue | Intrinsic hand muscles | UBERON:0001497 | Affected, early |
| Tissue | Gastrocnemius | UBERON:0001388 | Affected |
| Tissue | Soleus | UBERON:0011907 | Affected |
| Tissue | Tibialis anterior | UBERON:0001385 | **Spared** |
| Tissue | Myocardium | UBERON:0002349 | Not involved in ABD families |
| Tissue | Diaphragm | UBERON:0001103 | Not involved in ABD families |
| Cell | Skeletal muscle fibre | CL:0000188 | Primary target |
| Cell | Skeletal muscle myoblast / satellite cell | CL:0000515 / CL:0000594 | Not characterised |
| Subcellular | Z disc | GO:0030018 | Primary localization |
| Subcellular | Sarcomere | GO:0030017 | Affected |
| Subcellular | Myotendinous junction | GO:0005927 | Filamin C relocalizes here in branch A |
| Subcellular | Costamere | GO:0043034 | Mechanical coupling |
| Subcellular | Sarcolemma | GO:0042383 | Via ITGB1, sarcoglycan |
| Subcellular | Nucleus | GO:0005634 | Reduced mutant ABD localization |

**Secondary organ involvement.** None in MPD4. This is the practical difference from branch A, where cardiac conduction disease, diastolic dysfunction and respiratory muscle weakness are common.

**Lateralization.** Bilateral and symmetric in all reported families ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)). <i class="fa-triangle-exclamation"></i> Asymmetric weakness argues against MPD4 and toward an acquired cause, particularly inclusion body myositis.

---

## Section 8. Temporal development

**Onset age.** Adult. Mean 32.5 years across the five ABD families, range 25 to 45. The latest reported onset is in the fifth decade (Japanese siblings, [PMID: 41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/)). No congenital or childhood-onset ABD case is published.

**Onset pattern.** Insidious and chronic. Patients typically notice reduced grip or difficulty with fine manipulation over months to years.

**Disease stages.** <i class="fa-circle-question"></i> No formal staging system exists. An informal description from the family reports:

1. Presymptomatic, with possible mild CK elevation.
2. Early: hand weakness, reduced grip, difficulty with fine manipulation; calf wasting sometimes noticed first.
3. Established: visible wasting of forearms and calves, reduced walking endurance, independent ambulation preserved.
4. Advanced: marked distal wasting with tibialis anterior still functioning, so foot drop is uncharacteristic. No published patient has progressed beyond preserved ambulation.

**Progression rate.** Slow, over decades. <i class="fa-circle-xmark"></i> No quantitative natural history study with repeated strength or MRI measurement exists. This is one of three major gaps identified in this report.

**Course pattern.** Chronic progressive. No relapsing, remitting, episodic or fluctuating pattern reported.

**Duration.** Chronic and lifelong.

**Remission.** <i class="fa-circle-xmark"></i> None reported, spontaneous or treatment-induced. Not applicable.

**Critical periods.** <i class="fa-clock"></i> None identified in humans. In zebrafish, filamin C is dispensable for fibre specification and becomes necessary once contractile activity begins ([PMID: 22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/)), which suggests the vulnerable window opens with mechanical loading rather than during myogenesis. If this transfers to humans, the window for intervention is the presymptomatic adult decades, which is long.

---

## Section 9. Inheritance and population

### Epidemiology

<i class="fa-chart-column"></i> No direct prevalence estimate exists. Two independent bounds were computed for this report and agree on an order of magnitude below 1 per million.

**Cohort-based bound.** In a Spanish neuromuscular reference-centre series of 219 distal myopathy patients, "*Suspected pathogenic variants were identified in 68.7% of patients across 19 genes, but 85% concentrated in 8: MYH7, ANO5, DYSF, TTN, MYOT, HSPB1, GNE and HNRNPDL*" ([PMID: 39775307](https://pubmed.ncbi.nlm.nih.gov/39775307/)). FLNC is absent from that list, giving zero FLNC-ABD cases. Clopper-Pearson one-sided 97.5% upper bounds: 2.43% of molecularly diagnosed cases, 1.67% of all distal myopathy. The same study reports "*We found a minimum prevalence of MPDs of 3.9 per 100,000 individuals*", giving an MPD4 prevalence upper bound of **0.065 per 100,000, that is 0.65 per million**.

**Case-count bound.** 26 published individuals across 5 families. Against a world population of 8.1 billion this gives 0.032 per million at 10-fold under-ascertainment, 0.32 per million at 100-fold and 1.6 per million at 500-fold.

{{figure:plot_12.png|caption=Upper bound on the prevalence of distal myopathy 4 derived from a 219-patient genotyped distal myopathy cohort in which FLNC was absent, and from the global published case count. Both approaches place prevalence below 1 per million, three to four orders of magnitude below the Orphanet rare-disease threshold of 500 per million.}}

**Incidence.** <i class="fa-circle-xmark"></i> Not estimable. Not available.

### Genetic epidemiology

| Parameter | Value for MPD4 |
|---|---|
| Inheritance pattern | Autosomal dominant, segregation demonstrated over three generations in the Australian kindred |
| Penetrance | Appears high; no non-penetrant adult carrier reported. <i class="fa-triangle-exclamation"></i> Pedigrees too small for age-corrected estimation |
| Expressivity | Variable. Identical p.Ala193Thr allele gives distal onset in Italy and proximal onset with neurogenic EMG in Japan |
| Anticipation | Not reported. No repeat expansion mechanism, so not expected |
| Germline mosaicism | Not reported for any FLNC-ABD variant |
| Founder effects | None. p.Ala193Thr arose independently in Italian and Japanese populations, so it is recurrent rather than founder |
| Consanguinity | Not relevant to a dominant disorder; no consanguineous MPD4 family reported |
| Carrier frequency | Not applicable (dominant, affected heterozygotes). Population allele frequency zero in gnomAD v4 |

### Population demographics

**Affected populations.** Australian of European descent, two independent Italian families, one French patient, one Japanese sibling pair. No ethnic predilection can be inferred from five families.

**Geographic distribution.** Australia, Italy, France, Japan. This reflects reporting centres rather than true disease distribution.

**Variant geography.** p.Met251Thr Australia only; p.Ala193Thr Italy and Japan independently; p.Met222Val Italy; p.Cys203Tyr France.

**Sex ratio.** Approximately 1:1. Both sexes affected in the Australian and Italian kindreds with no reported severity difference. <i class="fa-triangle-exclamation"></i> The sample is far too small to exclude a modest sex effect.

**Age distribution.** All reported patients are adults. The youngest symptomatic patient was 25 at onset; the oldest at onset was in the fifth decade.

---

## Section 10. Diagnostics

### Clinical tests

**Laboratory tests.** Serum creatine kinase (LOINC 2157-6), normal to roughly 2.5 to 4.5 times the upper limit. <i class="fa-triangle-exclamation"></i> A normal CK does not exclude MPD4.

**Biomarkers.** <i class="fa-circle-xmark"></i> None validated. No serum, imaging or molecular biomarker tracks MPD4 presence or progression.

**Imaging.** <i class="fa-microscope"></i> Muscle MRI is the most useful non-genetic test. The expected pattern is fatty infiltration of the posterior calf compartment and forearm flexors with preservation of tibialis anterior, which inverts the pattern of most other distal myopathies. In the allelic rod-domain filaminopathy, the MRI pattern is distinct and well characterised: "*In filaminopathy, the biceps femoris and semitendinosus were at least equally affected as the sartorius muscle, and the medial gastrocnemius was more affected than the lateral gastrocnemius. The semimembranosus mostly showed more alterations than the adductor magnus (sensitivity 88%, specificity 96%)*" ([PMID: 18765652](https://pubmed.ncbi.nlm.nih.gov/18765652/)). A recent multicentre study of 165 patients across 19 disease genes found that "*Disease-specific muscle MRI patterns showed high diagnostic accuracy*", with an XGBoost classifier reaching 69% balanced accuracy across 11 genetic entities ([PMID: 42961653](https://pubmed.ncbi.nlm.nih.gov/42961653/)). Quantitative MRI at 3 T and 7 T has been applied to filamin C-related distal myopathy, finding "*Marked fatty replacement of peroneus muscles was also present in DES-related MFM and FLNC-related distal myopathy*" ([PMID: 41854206](https://pubmed.ncbi.nlm.nih.gov/41854206/)).

**Functional tests.** Grip dynamometry, timed hand-function tasks, 6-minute walk. <i class="fa-circle-xmark"></i> None validated specifically for MPD4.

**Electrophysiology.** EMG is myopathic, documented in 9 of 9 tested in the Australian kindred ([PMID: 15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/)). <i class="fa-triangle-exclamation"></i> Important caveat: the Japanese siblings showed neurogenic features that prompted a spinal muscular atrophy workup ([PMID: 41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/)). Nerve conduction studies are normal and serve to exclude distal neuropathy, the main clinical mimic.

**Biopsy and pathology.** <i class="fa-vial"></i> Non-specific myopathic change: fibre size variation, internal nuclei, increased connective tissue, sometimes end-stage change. The discriminating finding is a **negative** one: absence of desmin and myotilin aggregates, cytoplasmic bodies and rimmed vacuoles. Biopsy in 4 of the Australian kindred showed end-stage or non-specific myopathic change without inflammation or vacuoles. Immunostaining should include desmin, myotilin, alphaB-crystallin and filamin C.

### Genetic testing

| Modality | Utility for MPD4 |
|---|---|
| Multi-gene distal myopathy / LGMD panel | <i class="fa-circle-check"></i> First-line in practice. FLNC is on all current panels |
| Whole exome sequencing | <i class="fa-circle-check"></i> Effective; the ABD is well covered |
| Single-gene FLNC sequencing | Appropriate with a characteristic MRI pattern or a known family variant |
| Whole genome sequencing | Adds little over WES for known MPD4 alleles, but detected a complex FLNC structural variant in exon 3 missed by other methods ([PMID: 42244138](https://pubmed.ncbi.nlm.nih.gov/42244138/)) |
| RNA sequencing | Useful only to resolve a candidate splice variant |
| Chromosomal microarray | <i class="fa-circle-xmark"></i> Uninformative. Not applicable |
| Karyotyping, FISH | <i class="fa-circle-xmark"></i> Uninformative. Not applicable |
| Mitochondrial DNA testing | <i class="fa-circle-xmark"></i> Uninformative except to exclude a mimic |
| Repeat expansion testing | <i class="fa-circle-xmark"></i> Uninformative. Not applicable |

<i class="fa-triangle-exclamation"></i> Because FLNC is absent from the 19 genes diagnostic in a 219-patient distal myopathy series, FLNC-ABD disease will almost always be found by broad panel, exome or genome sequencing rather than by targeted testing driven by clinical suspicion. A clinician who recognises the Australian-kindred pattern is working from a 14-person description.

### Omics-based diagnostics

<i class="fa-circle-xmark"></i> Not available. No proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for MPD4.

### Clinical criteria

<i class="fa-circle-question"></i> No formal diagnostic criteria exist. A working definition from the primary literature: adult-onset, symmetric, slowly progressive distal weakness of hands and posterior calves with tibialis anterior sparing; myopathic EMG; CK normal to mildly raised; no cardiac or respiratory involvement; biopsy without protein aggregates; and a heterozygous FLNC ABD missense variant with segregation or absence from population databases.

### Differential diagnosis

| Condition | Gene | Distinguishing feature |
|---|---|---|
| Myofibrillar myopathy 5 | FLNC rod/Ig24 | Proximal onset, desmin aggregates, cardiac and respiratory involvement |
| Laing distal myopathy (MPD1) | MYH7 | Tibialis anterior affected first, the inverse pattern |
| GNE myopathy | GNE | Quadriceps-sparing, tibialis anterior involved, rimmed vacuoles |
| Welander distal myopathy | TIA1 | Hand extensors, Scandinavian |
| Tibial muscular dystrophy (Udd) | TTN | Anterior tibial, onset after 35 ([PMID: 8503797](https://pubmed.ncbi.nlm.nih.gov/8503797/)) |
| MATR3 distal myopathy (MPD2) | MATR3 | Vocal cord and pharyngeal involvement |
| Dysferlinopathy | DYSF | Calf involvement, much higher CK, recessive |
| ANO5 myopathy | ANO5 | Calf involvement, high CK, recessive |
| Inclusion body myositis | acquired | Asymmetric, finger flexors and quadriceps, inflammatory infiltrate |
| Charcot-Marie-Tooth, dHMN | various | Abnormal nerve conduction, neurogenic EMG |

### Screening

<i class="fa-circle-xmark"></i> No population or newborn screening exists or is justified at a prevalence below 1 per million. Cascade testing of at-risk adult relatives after a proband variant is identified is appropriate.

---

## Section 11. Outcome and prognosis

**Survival and life expectancy.** <i class="fa-circle-check"></i> Not reduced. No MPD4-attributed death is reported. The absence of cardiac and respiratory involvement removes the two mechanisms that shorten life in rod-domain filaminopathy.

**Mortality.** No disease-specific mortality documented. 5-year and 10-year survival are not applicable concepts for this disease.

**Morbidity and disability.** Confined to motor function. The dominant disability is loss of hand dexterity and grip, which affects writing, fastening, tool use and fine manipulation. Reduced walking endurance follows calf wasting, but foot clearance is preserved because tibialis anterior is spared, so foot drop and the associated fall risk are uncharacteristic. 23 of 26 published individuals have never lost ambulation, and the other 3 are from the Japanese and French reports where ambulatory status was not explicitly stated.

**Quality of life measures.** <i class="fa-circle-xmark"></i> Not measured in any MPD4 cohort. Not available.

**Complications.** No cardiomyopathy, arrhythmia, respiratory insufficiency or dysphagia reported in ABD families. Secondary musculoskeletal complications (contractures, tendon shortening) are plausible but not systematically reported.

**Recovery potential.** <i class="fa-circle-xmark"></i> None. The course is progressive and no treatment alters it.

**Prognostic factors.** <i class="fa-circle-check"></i> Domain position is the strongest available prognostic variable. An ABD variant predicts preserved ambulation, no cardiac disease and no respiratory disease; a rod or Ig24 variant predicts the opposite (cardiac 0/5 vs 4/4, p = 0.0079; respiratory 0/5 vs 4/4, p = 0.0079). This should be stated at the time of genetic counselling because it changes the surveillance plan.

**Prognostic biomarkers.** <i class="fa-circle-xmark"></i> None validated. CK does not track progression.

<i class="fa-triangle-exclamation"></i> With 26 published individuals, no survival analysis, quality-of-life measurement or natural-history endpoint exists. The case count sets a hard ceiling on what can ever be claimed about prognosis in this disease without new cohort assembly.

---

## Section 12. Treatment

### Current state, established by direct query

<i class="fa-circle-xmark"></i> A ClinicalTrials.gov API v2 search on 2026-12-04 across the terms FLNC, filamin C, filaminopathy, myofibrillar myopathy and distal myopathy returned 63 unique studies and **zero interventional trials in any FLNC-related myopathy**.

| Search term | Studies returned | FLNC-relevant interventional |
|---|---|---|
| FLNC | 3 | 0 |
| filamin C | 1 | 0 |
| filaminopathy | 0 | 0 |
| myofibrillar myopathy | 9 | 0 |
| distal myopathy | 50 | 0 |

The only FLNC-related registrations are observational and cardiological: NCT06446271 (Bio-SCOTCH cardiomyopathy genotype registry, recruiting, n = 750) and NCT05450783 (PET-MRI in arrhythmogenic cardiomyopathy, recruiting, n = 80), both with phase "NA". Two further hits were keyword false positives (NCT06807515 "FL Nourish" capsules in cancer; NCT03033953 whey supplementation). The only Phase 3 trials returned under "distal myopathy" treat GNE myopathy: NCT04671472 (NPC-09, completed) and NCT02377921 (aceneuramic acid extended release in GNEM/HIBM, completed).

### Treatment modalities

| Modality | Status for MPD4 | NCIT concept |
|---|---|---|
| Pharmacotherapy | <i class="fa-circle-xmark"></i> None approved or investigational | NCIT:C15632 (pharmacotherapy) |
| Pharmacogenomics | <i class="fa-circle-xmark"></i> Not applicable | n/a |
| Gene therapy | <i class="fa-circle-xmark"></i> Not attempted; mechanistically inappropriate | NCIT:C15431 (gene therapy) |
| Cell therapy | <i class="fa-circle-xmark"></i> Not attempted | NCIT:C15445 (cell therapy) |
| RNA-based therapy | <i class="fa-circle-xmark"></i> Not attempted; the rational candidate | NCIT:C180278 (RNA interference therapy) |
| Targeted therapy | <i class="fa-circle-xmark"></i> None | NCIT:C2985 (targeted therapy) |
| Immunotherapy | <i class="fa-circle-xmark"></i> Not applicable, no inflammatory component | NCIT:C15262 (immunotherapy) |
| Surgical intervention | None specific; tendon transfer case by case | NCIT:C17173 (surgical procedure) |
| Supportive care | Orthoses, adaptive devices for hand function | NCIT:C15285 (supportive care) |
| Rehabilitation | Physiotherapy, occupational therapy | NCIT:C15635 (physical therapy); NCIT:C15560 (occupational therapy) |

<i class="fa-lightbulb"></i> **Why gene replacement is the wrong approach here.** MPD4 is a gain of F-actin binding affinity, so adding wild-type FLNC would not remove the mutant protein. This contrasts with the truncating-variant cardiomyopathy, where replacement is exactly right and is under active preclinical development: a triple-AAV split-intein strategy restored full-length FLNC in cardiomyocyte-specific Flnc-knockout mice, where "*A total vector dose of 1 × 1013 genome copies/kg restored FLNC to approximately endogenous abundance, preserved systolic function and ventricular dimensions, limited cardiac enlargement, attenuated fibrotic remodeling, and prevented premature death*" ([PMID: 42900537](https://pubmed.ncbi.nlm.nih.gov/42900537/)). That therapy addresses a different allele class with the opposite mechanism and would not help MPD4.

<i class="fa-lightbulb"></i> **The mechanistically matched approach is allele-selective silencing.** Proof of concept exists for a different dominant gain-of-function myofibrillar myopathy. In Ldb3 Ala165Val knock-in mice, "*A single intramuscular-injection of an AAV9-delivered microRNA-based shRNA produced substantial knockdown of mutant Ldb3 transcripts and protein in Ldb3 Ala165Val/+ knock-in mice treated either before or after the onset of pathology. Treatment after disease onset reduced filamin-C and CASA protein aggregates and improved muscle strength, whereas early intervention prevented development of molecular and histological features of myopathy*" ([PMID: 42388791](https://pubmed.ncbi.nlm.nih.gov/42388791/)). Precise correction of a splice-level FLNC defect has also been shown in iPSC-derived cardiomyocytes using an intron-targeting microexon platform ([PMID: 42779617](https://pubmed.ncbi.nlm.nih.gov/42779617/)). Neither approach has been attempted for an MPD4 allele.

**Proteostasis-directed therapy** is discussed for rod-domain filaminopathy where aggregates form, and is not expected to help MPD4, which has no aggregates. Modulators of BAG3-mediated autophagy including 5-azacytidine and cantharidin have been tested in a pulmonary fibrosis context ([PMID: 35834635](https://pubmed.ncbi.nlm.nih.gov/35834635/)), establishing the druggability of the pathway without establishing its relevance here.

**Rehabilitation and exercise prescription.** <i class="fa-scale-balanced"></i> Physiotherapy and occupational therapy focused on hand function, grip and fine motor tasks. Exercise prescription is genuinely uncertain: activity-dependent damage in filamin C-deficient zebrafish ([PMID: 22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/)) and exercise-induced lesion formation in desminopathy mice ([PMID: 40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/)) argue for avoiding maximal eccentric loading, while deconditioning is a real competing risk. Human data from a different FLNC allele class points the other way: in 45 FLNC truncating-variant carriers followed for 4.9 years, "*high-intensity exercise did not appear to be associated with an increased risk of LTA or structural cardiac disease in FLNCtv carriers*" ([PMID: 40866082](https://pubmed.ncbi.nlm.nih.gov/40866082/)). Moderate aerobic activity with avoidance of maximal eccentric loading is the pragmatic position, resting on model-organism inference.

**Treatment outcomes, response rates and adverse events.** <i class="fa-circle-xmark"></i> Not applicable. No treatment has been trialled.

### Treatment strategy

A realistic plan for a newly diagnosed patient:

1. Confirm the domain position of the variant and the segregation evidence.
2. Perform a baseline cardiac assessment (ECG and echocardiogram) once, to document the expected normal result and to cover the small chance of a second variant.
3. Do not commit to lifelong cardiac surveillance on the basis of a composite ClinVar trait annotation alone. Domain position, not the trait field, drives the surveillance decision.
4. Establish baseline whole-body muscle MRI and grip dynamometry.
5. Refer to physiotherapy and occupational therapy for hand function.
6. Offer genetic counselling and cascade testing of adult relatives.
7. Register the patient in a filaminopathy natural-history cohort.

<i class="fa-triangle-exclamation"></i> With under 30 published patients across 5 families on 4 alleles, a conventional randomised trial is not feasible. An n-of-1 or natural-history-controlled design is the realistic route for any future intervention.

---

## Section 13. Prevention

**Primary prevention.** <i class="fa-circle-xmark"></i> Not possible for a dominantly inherited germline variant. Reproductive options for a known carrier are preimplantation genetic testing and prenatal diagnosis, both technically straightforward once the familial variant is known. Both concern a late-onset, non-life-shortening condition, which makes this a counselling discussion rather than a medical recommendation.

**Secondary prevention.** Cascade genetic testing of adult at-risk relatives allows early identification and baseline assessment. Because the disease is adult-onset and not life-threatening, predictive testing of minors is not indicated.

**Tertiary prevention.** Physiotherapy and occupational therapy to maintain hand function and prevent contractures. Avoidance of maximal eccentric loading on mechanistic grounds. Fall prevention, although fall risk is lower than in distal myopathies that affect tibialis anterior.

**Immunization.** <i class="fa-circle-xmark"></i> No disease-specific vaccination requirement. Standard adult immunisation applies.

**Screening programs.** <i class="fa-circle-xmark"></i> None exist and none is justified at a prevalence below 1 per million.

**Genetic screening.** Targeted familial variant testing only. No population carrier screening.

**Risk stratification.** <i class="fa-circle-check"></i> Domain position is the stratifier:

| Variant class | Predicted course | Surveillance |
|---|---|---|
| ABD missense | Skeletal only, ambulation preserved | Baseline cardiac assessment once; muscle MRI; grip strength |
| Rod / Ig24 missense | Proximal, aggregates, cardiac and respiratory | Annual cardiac and respiratory function |
| Truncating anywhere | Arrhythmogenic / dilated cardiomyopathy | ICD risk assessment, arrhythmia monitoring |

<i class="fa-triangle-exclamation"></i> Applying the truncating-variant cardiac protocol to an ABD missense carrier is an overtreatment error, and a realistic one given how FLNC variants are annotated in ClinVar.

**Behavioral interventions.** Maintenance of moderate physical activity; avoidance of myotoxic agents where alternatives exist.

**Genetic counselling.** 50% transmission risk per pregnancy. Counselling should state the domain-specific prognosis explicitly, including that ABD variants in the published families have not caused cardiac or respiratory disease and have not cost ambulation.

**Public health and environmental interventions.** <i class="fa-circle-xmark"></i> Not applicable at this prevalence with no environmental contribution.

**Prophylaxis.** <i class="fa-circle-xmark"></i> None available.

---

## Section 14. Other species and natural disease

### Taxonomy and orthologs

| Species | NCBI Taxon | FLNC ortholog, NCBI Gene |
|---|---|---|
| *Homo sapiens* | 9606 | FLNC, 2318 |
| *Mus musculus* | 10090 | Flnc, 68794 |
| *Rattus norvegicus* | 10116 | Flnc, 300024 |
| *Danio rerio* | 7955 | flnca 558744; flncb 334157 |
| *Gallus gallus* | 9031 | FLNC, 396445 |
| *Canis lupus familiaris* | 9615 | FLNC, 486638 |
| *Bos taurus* | 9913 | FLNC, 540780 |
| *Sus scrofa* | 9823 | FLNC, 100157055 |

<i class="fa-dna"></i> Zebrafish carry two co-orthologs, flnca and flncb, from the teleost genome duplication. Single-gene zebrafish mutants are partially compensated and double targeting is required for a full phenotype.

### Breed

<i class="fa-circle-xmark"></i> No VBO breed-associated FLNC myopathy is catalogued. Not applicable.

### Natural disease in other species

<i class="fa-circle-xmark"></i> **No naturally occurring animal disease corresponding to MPD4 is recorded. OMIA has no entry for FLNC ABD myopathy in any species.** This is a genuine negative rather than an unsearched gap: the dog and cat genetic myopathy literature, which has produced natural models for dystrophin and SGCA among others, has not produced an FLNC ABD model. For comparison, a naturally occurring porcine myopathy caused by a de novo germline MYH7 mutation has been characterised as a large animal model of human distal myopathy type 1, the disease most often confused with MPD4 by name ([PMID: 23153285](https://pubmed.ncbi.nlm.nih.gov/23153285/)).

**Veterinary relevance.** None established.

### Comparative biology

**Comparative pathology.** The W2711X knock-in mouse reproduces branch A, not MPD4. Homozygotes show drastically reduced FLNc protein, relocalization of mutant FLNc from Z-discs to myotendinous junctions and myofibrillar lesions, lesions lacking BAG3, and near-complete loss of HSPB7 ([PMID: 32887649](https://pubmed.ncbi.nlm.nih.gov/32887649/)). Both heterozygous and homozygous W2711X filamin-C knock-in mice carry xirp 1/2- and filamin-C-positive sarcomeric lesions in soleus ([PMID: 40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/)). <i class="fa-circle-xmark"></i> No animal reproduces the MPD4 distal, aggregate-free phenotype.

Separately, mice carrying biallelic FLNC mutations in the Ig22-23 region behave unexpectedly: homozygous FlncAGA/AGA and FlncGA/GA animals are embryonically lethal, but compound heterozygous FlncGA/AGA mice "*are viable, develop normally, reach puberty and it was verified by ECG and Eco-CG that their cardiac muscle is functionally normal*", and in fact "*demonstrated better results in the grip strength physiological test in comparison to WT animals*" ([PMID: 40003875](https://pubmed.ncbi.nlm.nih.gov/40003875/)). This warns that FLNC genotype-phenotype relationships in mouse do not map simply onto allele severity.

**Evolutionary conservation.** Strong. Ala193, Cys203, Met222 and Met251 are identical in 40 of 40 vertebrate FLNC orthologs, spanning roughly 450 million years from teleosts to primates. Arg269 is conserved in 35 of 36. All four residues are present at the aligned positions in FLNA and FLNB, so the CH2 core is conserved across the whole filamin family. The tandem calponin-homology fold (InterPro IPR001715) is shared with alpha-actinin, spectrin, dystrophin and utrophin. <i class="fa-lightbulb"></i> This argues that the CH2 element in question is a general filamin actin-binding regulatory element. Tissue specificity of MPD4 comes from FLNC being the striated-muscle filamin, not from the residue. The parallel is direct: FLNA and FLNB ABD mutations cause otopalatodigital spectrum and Larsen/atelosteogenesis skeletal dysplasias through the same gain-of-actin-affinity route.

**Zoonotic potential and cross-species susceptibility.** <i class="fa-circle-xmark"></i> None. Not applicable.

---

## Section 15. Model organisms

### <i class="fa-circle-xmark"></i> The central finding: no model of MPD4 exists

An allele-class audit of all published in vivo FLNC models gives: Ig24 dimerization domain 3, whole-gene loss of function 2, engineered ABD loss of actin binding 1, and **patient ABD missense gain of affinity 0**.

| Model | Species / type | Allele class | Phenotype | Models MPD4? | PMID |
|---|---|---|---|---|---|
| *stretched out* (sot) + flnca MO | Zebrafish, LOF mutant | Whole-gene LOF | Fibres specify normally then dissolve, activity-dependent | <i class="fa-circle-xmark"></i> No | [22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/) |
| flncb morphant | Zebrafish, knockdown | Whole-gene LOF | Abnormal cardiac contractile function and ultrastructure | <i class="fa-circle-xmark"></i> No | [28008423](https://pubmed.ncbi.nlm.nih.gov/28008423/) |
| Tg FLNC W2710X | Zebrafish, transgenic | Ig24 truncation | Z-disk localization, BAG3 recruited to aggregates, CASA fails | <i class="fa-circle-xmark"></i> No | [26969713](https://pubmed.ncbi.nlm.nih.gov/26969713/) |
| FLNC W2711X knock-in | Mouse | Ig24 truncation | Reduced FLNc, MTJ relocalization, BAG3-free lesions, HSPB7 loss | <i class="fa-circle-xmark"></i> No | [32887649](https://pubmed.ncbi.nlm.nih.gov/32887649/) |
| W2711X, soleus analysis | Mouse | Ig24 truncation | xirp 1/2-positive lesions in het and hom | <i class="fa-circle-xmark"></i> No | [40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/) |
| FLNC F93A/L98E knock-in | Mouse | Engineered ABD, **loss** of actin binding | Embryonic lethal, ventricular wall malformation | <i class="fa-circle-xmark"></i> Reverse direction | [37492967](https://pubmed.ncbi.nlm.nih.gov/37492967/) |
| FlncAGA, FlncGA | Mouse, CRISPR | Ig22-23 | Hom lethal; compound het viable and normal | <i class="fa-circle-xmark"></i> No | [40003875](https://pubmed.ncbi.nlm.nih.gov/40003875/) |

<i class="fa-scale-balanced"></i> The F93A/L98E mouse deserves specific comment because it is the only ABD knock-in and could be mistaken for an MPD4 model. It is an informative negative control. It establishes that the filamin C to F-actin linkage is required for cardiac development, placing a floor on how much actin binding a cell can lose, but says nothing about the consequence of binding actin too tightly. That the engineered loss-of-binding allele is embryonic lethal in heart while MPD4 patients have no reported cardiac disease is itself consistent evidence that the patient variants are not loss-of-actin-binding alleles.

### Cellular and in vitro models

Recombinant ABD fragments for co-sedimentation assays established the gain of actin affinity, and cultured cells transfected with mutant ABD showed reduced nuclear localization ([PMID: 21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/)). iPSC-derived myogenic cells and human skeletal muscle organoids are an available platform for FLNC work, demonstrated for truncating variants with 2D myotubes and 3D musculoids ([PMID: 41680819](https://pubmed.ncbi.nlm.nih.gov/41680819/)), but have not been applied to an MPD4 allele. iPSC-derived cardiomyocytes have been used to compare FLNC missense variants with distinct clinical phenotypes ([PMID: 39315490](https://pubmed.ncbi.nlm.nih.gov/39315490/)) and to model FLNC loss ([PMID: 38761081](https://pubmed.ncbi.nlm.nih.gov/38761081/)), again in the cardiac rather than the distal-myopathy context.

### Phenotype recapitulation and limitations

<i class="fa-circle-xmark"></i> **No existing model shows distal, aggregate-free, cardiac-sparing weakness.** Specific limitations:

- Zebrafish gene duplication (flnca and flncb) requires double targeting and complicates loss-of-function interpretation.
- Mouse hindlimb anatomy and quadrupedal loading do not map onto the human hand-and-posterior-calf pattern, so even a correct knock-in may not reproduce the muscle selectivity.
- All existing models test loss of function or aggregation. MPD4 is a gain of binding affinity, so none addresses the relevant mechanism.
- Model readouts (desmin and filamin aggregates, CASA failure, xirp 1/2 lesions) are precisely the features MPD4 lacks.
- Short rodent lifespan relative to a disease taking decades to manifest in humans.
- Heterozygous W2711X mice are mildly affected, which suggests an MPD4 knock-in may need ageing or exercise challenge to express a phenotype, even though human MPD4 is dominant at heterozygous dosage.

### Research applications and resources

<i class="fa-flask"></i> The missing reagent is a Flnc p.Met251Thr or p.Ala193Thr knock-in, heterozygous to match human dosage, phenotyped with load-matched analysis of forelimb against hindlimb muscles.

**Resources.** MGI (Flnc, MGI:95557), ZFIN (flnca, flncb), IMPC, IMSR, EMMA, MMRRC, Alliance of Genome Resources, AlphaFold DB (AF-Q14315-2-F1), UniProt Q14315, ClinVar, gnomAD v4.

<i class="fa-triangle-exclamation"></i> Technical note for anyone reusing the structural analysis: the AlphaFold entry for FLNC is isoform Q14315-2 at 2692 residues, not the 2725-residue canonical isoform. Residue identity at positions 193, 203, 222, 251 and 269 was verified as A, C, M, M, R before any inference was drawn, confirming the 33-residue difference lies downstream of the ABD.

---

## Mechanistic model

The full mechanistic picture places MPD4 as one of three diseases arising from one gene by domain position, each with a distinct molecular lesion.

```dot
digraph flnc_three_diseases {
  rankdir=LR;
  "FLNC\n2725 aa" -> "ABD\nCH1 43-150\nCH2 163-270";
  "FLNC\n2725 aa" -> "ROD1 / ROD2 / Ig24\n271-2725";
  "FLNC\n2725 aa" -> "Any position";

  "ABD\nCH1 43-150\nCH2 163-270" -> "Missense in buried\nCH2 core";
  "Missense in buried\nCH2 core" -> "CH2 destabilised\n→ gain of F-actin affinity";
  "CH2 destabilised\n→ gain of F-actin affinity" -> "Distal myopathy 4\nOMIM 614065\nno aggregates\nno cardiac disease";

  "ROD1 / ROD2 / Ig24\n271-2725" -> "Missense / in-frame";
  "Missense / in-frame" -> "Ig fold destabilised\n→ aggregation seed";
  "Ig fold destabilised\n→ aggregation seed" -> "Myofibrillar myopathy 5\nOMIM 609524\ndesmin aggregates\ncardiac + respiratory";

  "Any position" -> "Truncating";
  "Truncating" -> "NMD → haploinsufficiency";
  "NMD → haploinsufficiency" -> "Arrhythmogenic /\ndilated cardiomyopathy\nOMIM 617047";
}
```

The three branches are distinguishable in principle by domain position, by biopsy (aggregates present or absent), and by organ involvement. They are not distinguishable by ClinVar trait annotation, which conflates all three in 92.8% of records.

---

## Evidence base

| PMID | Role in this report | Supports or challenges |
|---|---|---|
| [15824355](https://pubmed.ncbi.nlm.nih.gov/15824355/) | Canonical clinical phenotype, 14-member Australian kindred, 7q32 linkage, explicit absence of cardiac and respiratory involvement | Supports Sections 3, 7, 8, 11 |
| [21620354](https://pubmed.ncbi.nlm.nih.gov/21620354/) | FLNC ABD variants identified; gain of F-actin affinity; reduced nuclear localization; explicit contrast with rod-domain disease | Supports Sections 2, 4, 6. The anchor paper |
| [30685713](https://pubmed.ncbi.nlm.nih.gov/30685713/) | p.Met222Val family | Supports the allelic series; **challenges** the aggregate-free rule (myofibrillar abnormalities on biopsy) |
| [32607581](https://pubmed.ncbi.nlm.nih.gov/32607581/) | p.Cys203Tyr, explicitly tagged MIM #614065 | Supports the MONDO/OMIM assignment |
| [41139502](https://pubmed.ncbi.nlm.nih.gov/41139502/) | Japanese p.Ala193Thr siblings | Supports allele recurrence; **challenges** the distal-onset rule and the reliability of EMG |
| [27816332](https://pubmed.ncbi.nlm.nih.gov/27816332/) | Three patients with predominantly proximal myopathy from p.A193T | **Challenges** the distal rule independently; one patient lacked typical myofibrillar histology |
| [22961544](https://pubmed.ncbi.nlm.nih.gov/22961544/) | ABD variants give non-specific myopathic features; rod-domain MRI pattern | Supports Sections 3, 6, 10 |
| [23109048](https://pubmed.ncbi.nlm.nih.gov/23109048/) | Review stating the ABD / rod / truncating trichotomy directly | Supports Section 4 |
| [18055494](https://pubmed.ncbi.nlm.nih.gov/18055494/) | 31 German p.Trp2710X patients, proximal weakness, respiratory and cardiac rates | Supplies the comparator arm of the phenotype matrix |
| [18765652](https://pubmed.ncbi.nlm.nih.gov/18765652/) | Muscle imaging patterns across 46 myofibrillar myopathy patients | Supports Section 10 differential imaging |
| [19505475](https://pubmed.ncbi.nlm.nih.gov/19505475/) | FLNB ABD crystal structures: enhanced actin binding without structural collapse | Supports the structural model in Section 6, step 3 |
| [33255942](https://pubmed.ncbi.nlm.nih.gov/33255942/) | FLNB variants concentrate in CH2 | Supports CH2 as the family-wide mutational target |
| [22706277](https://pubmed.ncbi.nlm.nih.gov/22706277/) | Zebrafish filamin C, activity-dependent fibre dissolution | Supports steps 7 and the gene-environment interaction |
| [28008423](https://pubmed.ncbi.nlm.nih.gov/28008423/) | flncb morphant cardiac phenotype, FLNC splice mutations in DCM | Supports the haploinsufficiency branch |
| [26969713](https://pubmed.ncbi.nlm.nih.gov/26969713/) | Tg FLNC W2710X, BAG3 recruitment, CASA failure | Defines branch A; shows what MPD4 lacks |
| [32887649](https://pubmed.ncbi.nlm.nih.gov/32887649/) | W2711X knock-in mouse, HSPB7 loss | Defines branch A in mouse |
| [40947309](https://pubmed.ncbi.nlm.nih.gov/40947309/) | xirp 1/2 lesion quantification; exercise increases lesions | Supports the mechanical-load hypothesis indirectly |
| [37492967](https://pubmed.ncbi.nlm.nih.gov/37492967/) | F93A/L98E ABD knock-in, embryonic lethal | **Challenges** the assumption that an ABD mouse models MPD4; direction of effect is reversed |
| [40003875](https://pubmed.ncbi.nlm.nih.gov/40003875/) | Biallelic Ig22-23 mice, compound het viable and stronger than WT | **Challenges** simple allele-severity mapping in mouse |
| [40564978](https://pubmed.ncbi.nlm.nih.gov/40564978/) | C-terminal FLNC fragment biophysics, HspB7 interaction lost | Supports the branch A mechanism |
| [39775307](https://pubmed.ncbi.nlm.nih.gov/39775307/) | 219-patient Spanish distal myopathy series, FLNC absent, 3.9 per 100,000 | Supplies both terms of the prevalence bound |
| [42244138](https://pubmed.ncbi.nlm.nih.gov/42244138/) | Complex FLNC structural variant in exon 3 found by genome sequencing | Widens the mutational spectrum; supports WGS utility |
| [42961653](https://pubmed.ncbi.nlm.nih.gov/42961653/) | 165-patient muscle MRI study with machine learning classification | Supports Section 10 imaging |
| [41854206](https://pubmed.ncbi.nlm.nih.gov/41854206/) | Quantitative 3 T and 7 T MRI including FLNC-related distal myopathy | Supports Section 10 |
| [42900537](https://pubmed.ncbi.nlm.nih.gov/42900537/) | Triple-AAV FLNC replacement in Flnc-knockout mice | Supports the haploinsufficiency therapy route; **shows why it does not apply to MPD4** |
| [42388791](https://pubmed.ncbi.nlm.nih.gov/42388791/) | AAV-RNAi against mutant Ldb3 reverses myofibrillar myopathy | Proof of concept for the mechanistically matched MPD4 approach |
| [42779617](https://pubmed.ncbi.nlm.nih.gov/42779617/) | Microexon incorporation corrects an FLNC splice defect in iPSC-CMs | Alternative correction route |
| [41680819](https://pubmed.ncbi.nlm.nih.gov/41680819/) | iPSC skeletal muscle organoid model of truncating FLNC variants | Available platform, not yet applied to MPD4 |
| [33040239](https://pubmed.ncbi.nlm.nih.gov/33040239/), [40938777](https://pubmed.ncbi.nlm.nih.gov/40938777/) | FLNC truncating variants and arrhythmia risk in DCM | Define the truncating branch |
| [40866082](https://pubmed.ncbi.nlm.nih.gov/40866082/) | Exercise intensity in 45 FLNC truncating-variant carriers | **Challenges** a blanket exercise restriction |
| [34637763](https://pubmed.ncbi.nlm.nih.gov/34637763/), [24963132](https://pubmed.ncbi.nlm.nih.gov/24963132/), [34297413](https://pubmed.ncbi.nlm.nih.gov/34297413/), [36171660](https://pubmed.ncbi.nlm.nih.gov/36171660/), [22972877](https://pubmed.ncbi.nlm.nih.gov/22972877/) | SYNPO2, aciculin, BAG3, small HSPs, Fbxl22 in filamin C proteostasis | Pathway context; none demonstrated perturbed in MPD4 |
| [23153285](https://pubmed.ncbi.nlm.nih.gov/23153285/) | Naturally occurring porcine MYH7 myopathy | Comparator for Section 14; shows what a natural large-animal model looks like, and that none exists for FLNC |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **Sample size.** The entire clinical evidence base is 26 individuals in 5 families carrying 4 alleles. Every clinical frequency in this report has a wide confidence interval. The Fisher tests comparing ABD with rod cohorts treat cohorts, not individuals, as the unit of analysis, which is conservative but low-powered: the significant results survive, but distal onset at OR = 16 does not reach p < 0.05 with 5 cohorts per arm.

<i class="fa-triangle-exclamation"></i> **Organ sparing rests on one kindred.** Cardiac and respiratory sparing drops from p = 0.0079 to p = 0.067 and p = 0.20 under strict coding, because only the Australian kindred explicitly assessed and reported these organs. This should be stated as "not observed in 14 explicitly assessed individuals".

<i class="fa-triangle-exclamation"></i> **Publication and ascertainment bias.** Families are reported because they are informative. Milder or atypical ABD carriers are probably undiagnosed, and the absence of FLNC from a 219-patient unselected distal myopathy cohort shows MPD4 is either genuinely rare or systematically missed.

<i class="fa-triangle-exclamation"></i> **The structural analysis is computational.** Burial and interface results come from an AlphaFold model. Residue identity was verified before use and Arg269 was excluded for low confidence (pLDDT 48.4 in a disordered linker), but a predicted structure is not an experimental one. No mutant structure or stability measurement exists for any MPD4 allele.

<i class="fa-triangle-exclamation"></i> **Step 3 of the causal chain is unmeasured.** CH2 destabilization is the hinge of the whole mechanism and has never been measured directly for these four alleles. The supporting evidence is a 6 to 7 degree C melting-temperature drop in the homologous FLNB substitutions, not FLNC.

<i class="fa-triangle-exclamation"></i> **Steps 5, 6 and the load explanation for muscle selectivity are inferred.** No FRAP or turnover measurement in MPD4 muscle; no mechanotransduction assay; no load measurement across affected and spared muscles.

<i class="fa-triangle-exclamation"></i> **Aggregated databases carry composite annotations.** ClinVar FLNC trait fields conflate three distinct diseases in 92.8% of pathogenic records, which is why they were audited rather than used as evidence.

<i class="fa-circle-xmark"></i> **No omics data of any kind exist for MPD4 muscle.** No transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset.

<i class="fa-circle-xmark"></i> **No model organism carries a patient MPD4 allele**, and **no interventional trial has ever enrolled an FLNC myopathy patient.**

---

## Proposed follow-up experiments

<i class="fa-flask"></i> Ranked by how directly each tests a currently inferred step.

1. **Measure CH2 thermodynamic stability for A193T, C203Y, M222V and M251T** by differential scanning fluorimetry and hydrogen-deuterium exchange on recombinant ABD fragments. This is the direct test of step 3, the weakest link in the causal chain, and the cheapest experiment on this list. A predicted result: all four lower the CH2 melting temperature, with C203Y (+85 Å³) the largest effect.

2. **Generate a heterozygous Flnc knock-in mouse carrying the human-equivalent Met251Thr allele** and phenotype forelimb against hindlimb muscles under matched load, with ageing and treadmill challenge. This fills the single largest reagent gap. Design note: heterozygous W2711X mice are mildly affected, so ageing or exercise challenge is likely to be required to express a phenotype.

3. **Perform spatial or single-nucleus transcriptomics on affected (gastrocnemius) and spared (tibialis anterior) muscle from the same MPD4 patient.** This is the direct human test of the load-selectivity hypothesis at step 8, and it requires only a single consenting patient with two biopsies.

4. **Establish a prospective natural history cohort** with annual quantitative muscle MRI (proton density fat fraction and water T2, following the protocol validated at 3 T and 7 T in [PMID: 41854206](https://pubmed.ncbi.nlm.nih.gov/41854206/)) and grip dynamometry. No progression rate has ever been measured, and no future trial can define an endpoint without this.

5. **Test allele-selective silencing in patient iPSC-derived myotubes and skeletal muscle organoids**, using the platform demonstrated for truncating FLNC variants ([PMID: 41680819](https://pubmed.ncbi.nlm.nih.gov/41680819/)) and the AAV-microRNA-shRNA approach proven for mutant Ldb3 ([PMID: 42388791](https://pubmed.ncbi.nlm.nih.gov/42388791/)). This is the mechanistically matched therapeutic strategy for a gain-of-affinity variant.

6. **Reannotate FLNC in ClinVar by domain**, so that laboratory reports predict the correct phenotype and the correct surveillance plan. The audit in this report quantifies the problem: 1,316 of 1,418 pathogenic records name three diseases at once.

7. **Reclassify FLNC-ABD variants already sitting in exome data as VUS.** The invariance across 40 orthologs, the absence from 1.45 million gnomAD alleles, and the core-packing evidence all support upgrading specific CH2 missense variants. This is the practical route to a larger cohort without waiting for new families to present.


## Artifacts

- [OpenScientist final report](Distal_Myopathy_4-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Myopathy_4-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist flnc abd conservation](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_abd_conservation.csv)
- [OpenScientist flnc clinvar plp](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_clinvar_plp.csv)
- [OpenScientist flnc clinvar plp annotated](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_flnc_clinvar_plp_annotated.csv)
- [OpenScientist plot 1](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 12](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_12.json)
![OpenScientist plot 12](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_12.png)
- [OpenScientist plot 13](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_13.json)
![OpenScientist plot 13](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_13.png)
- [OpenScientist plot 2](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](Distal_Myopathy_4-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 27 |
| Quoted claims found in source | 27 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 42 |
| On topic | 16 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:34297413` (4 mentions) - The role of Bag3 in cell signaling.
  - shared terms: filamin, domain
- `PMID:36171660` (4 mentions) - Role of Small Heat Shock Proteins in the Remodeling of Actin Microfilaments.
  - shared terms: filamin

Weighed against this report's own most characteristic terms: `class`, `mpd4`, `flnc`, `distal`, `disease`, `abd`, `variant`, `myopathy`, `fa-circle-xmark`, `muscle`, `filamin`, `cardiac`, `patient`, `allele`, `domain`, `exist`, `gene`, `phenotype`, `fa-triangle-exclamation`, `aggregate`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 11 |
| Terms whose name was checked | 32 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 10 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013550` (3 mentions) - the report calls it "MONDO ID"; MONDO calls it **distal myopathy with posterior leg and anterior hand involvement**
- `HP:0002460` (1 mention) - the report calls it "Defining feature"; HP calls it **Distal muscle weakness**
- `HP:0009005` (1 mention) - the report calls it "Usually presenting complaint"; HP calls it **Weakness of the intrinsic hand muscles**
- `HP:0003431` (1 mention) - the report calls it "Common"; HP calls it **Decreased motor nerve conduction velocity**
- `HP:0003693` (1 mention) - the report calls it "Accompanies weakness"; HP calls it **Distal amyotrophy**
- `HP:0003236` (1 mention) - the report calls it "Variable"; HP calls it **Elevated circulating creatine kinase activity**
- `HP:0003458` (1 mention) - the report calls it "9/9 tested"; HP calls it **EMG: myopathic abnormalities**
- `HP:0003557` (2 mentions) - the report calls it "Common"; HP calls it **Increased variability in muscle fiber diameter**
- `UBERON:0011907` (1 mention) - the report calls it "Soleus"; UBERON calls it **gastrocnemius medialis**
- `NCIT:C2985` (1 mention) - the report calls it "targeted therapy"; NCIT calls it **Diabetes Mellitus**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0008996` (1 mention) - HP does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002355` (obsolete Difficulty walking) (1 mention) - replaced by `HP:0001288`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001134` (1 mention) - the report calls it "Skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `UBERON:0001500` (1 mention) - the report calls it "Forearm muscle, anterior compartment"; UBERON calls it **muscle of manus**, and lists "muscle organ of manus" among its other names
- `UBERON:0001497` (1 mention) - the report calls it "Intrinsic hand muscles"; UBERON calls it **muscle of pelvic girdle**, and lists "pelvic girdle muscle" among its other names
- `CL:0000188` (1 mention) - the report calls it "Skeletal muscle fibre"; CL calls it **cell of skeletal muscle**, and lists "skeletal muscle cell" among its other names
- `GO:0005927` (1 mention) - the report calls it "Myotendinous junction"; GO calls it **muscle tendon junction**, and lists "myotendinous junction" among its other names
- `NCIT:C17173` (1 mention) - the report calls it "surgical procedure"; NCIT calls it **Surgery**, and lists "Surgical Profession" among its other names

### Terms the ontology service could not be reached for

9 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `GO:0043034` (1 mention)
- `NCIT:C15632` (1 mention)
- `NCIT:C15431` (1 mention)
- `NCIT:C15445` (1 mention)
- `NCIT:C180278` (1 mention)
- `NCIT:C15262` (1 mention)
- `NCIT:C15285` (1 mention)
- `NCIT:C15560` (1 mention)
- `MGI:95557` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `NCIT:C2985` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.