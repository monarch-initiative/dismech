---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-12T18:44:44.802770'
end_time: '2026-12-12T19:00:29.896085'
duration_seconds: 945.09
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fatty Acid Hydroxylase-Associated Neurodegeneration
  mondo_id: MONDO:0017999
  category: Genetic
  causal_genes: FA2H
  omim_id: not recorded
  synonyms: FAHN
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
provider_job_id: 5b66792d-28ce-4f08-a884-1d009668d71c
provider_job_url: https://www.openscientist.io/job/5b66792d-28ce-4f08-a884-1d009668d71c
run_metadata:
  job_id: 5b66792d-28ce-4f08-a884-1d009668d71c
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 33
reference_validation:
  total_references: 34
  verified: 33
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.029
  relevance_assessed: 33
  on_topic: 19
  unresolved_references:
  - PMID:33215680
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 117
  verified: 108
  not_found: 0
  obsolete: 1
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 69
  labels_matching: 17
  labels_mismatched: 40
  mislabelled_terms:
  - term_id: HP:0000648
    reported_labels:
    - laboratory/imaging
    ontology_label: Optic atrophy
  - term_id: HP:0001260
    reported_labels:
    - symptom
    ontology_label: Dysarthria
  - term_id: HP:0001268
    reported_labels:
    - behavioral/cognitive
    ontology_label: Mental deterioration
  - term_id: HP:0001272
    reported_labels:
    - imaging
    ontology_label: Cerebellar atrophy
  - term_id: HP:0002505
    reported_labels:
    - physical manifestation
    ontology_label: Loss of ambulation
  - term_id: HP:0002478
    reported_labels:
    - clinical sign
    ontology_label: Progressive spastic quadriplegia
  - term_id: HP:0002015
    reported_labels:
    - symptom
    ontology_label: Dysphagia
  - term_id: HP:0000605
    reported_labels:
    - clinical sign
    ontology_label: Supranuclear gaze palsy
  - term_id: HP:0007302
    reported_labels:
    - behavioral change
    ontology_label: Bipolar affective disorder
  - term_id: HP:0000716
    reported_labels:
    - behavioral change
    ontology_label: Depression
  - term_id: HP:0009830
    reported_labels:
    - laboratory abnormality
    ontology_label: Peripheral neuropathy
  - term_id: HP:0006827
    reported_labels:
    - imaging
    ontology_label: Atrophy of the spinal cord
  - term_id: HP:0001250
    reported_labels:
    - clinical sign
    ontology_label: Seizure
  - term_id: HP:0001249
    reported_labels:
    - behavioral/cognitive
    ontology_label: Intellectual disability
  - term_id: HP:0006978
    reported_labels:
    - imaging
    ontology_label: Dysmyelinating leukodystrophy
  - term_id: HP:0002518
    reported_labels:
    - imaging
    ontology_label: Abnormal periventricular white matter morphology
  - term_id: HP:0000020
    reported_labels:
    - symptom
    ontology_label: Urinary incontinence
  - term_id: HP:0001285
    reported_labels:
    - clinical sign
    ontology_label: Spastic tetraparesis
  - term_id: HP:0011448
    reported_labels:
    - clinical sign
    ontology_label: Ankle clonus
  - term_id: HP:0000639
    reported_labels:
    - clinical sign
    ontology_label: Nystagmus
  - term_id: HP:0000544
    reported_labels:
    - clinical sign
    ontology_label: External ophthalmoplegia
  - term_id: HP:0001310
    reported_labels:
    - clinical sign
    ontology_label: Dysmetria
  - term_id: HP:0002075
    reported_labels:
    - clinical sign
    ontology_label: Dysdiadochokinesis
  - term_id: HP:0001251
    reported_labels:
    - clinical sign
    ontology_label: Ataxia
  - term_id: HP:0001288
    reported_labels:
    - clinical sign
    ontology_label: Gait disturbance
  - term_id: HP:0001347
    reported_labels:
    - clinical sign
    ontology_label: Hyperreflexia
  - term_id: HP:0003621
    reported_labels:
    - onset modifier
    ontology_label: Juvenile onset
  - term_id: GO:0032286
    reported_labels:
    - myelin that forms normally and then fails to be maintained
    ontology_label: central nervous system myelin maintenance
  - term_id: GO:0044857
    reported_labels:
    - loss of interlamellar hydrogen bonding and reduced membrane raft order in the
      sheath
    ontology_label: plasma membrane raft organization
  - term_id: GO:0006682
    reported_labels:
    - absence of 2-hydroxy galactosylceramide and 2-hydroxy sulfatide from myelin
    ontology_label: galactosylceramide biosynthetic process
  - term_id: CL:0000128
    reported_labels:
    - Oligodendrocyte
    - primary
    ontology_label: oligodendrocyte
  - term_id: HP:0002078
    reported_labels:
    - clinical sign
    ontology_label: Truncal ataxia
  - term_id: HP:0002454
    reported_labels:
    - imaging
    ontology_label: Eye of the tiger anomaly of globus pallidus
  - term_id: HP:0002213
    reported_labels:
    - physical manifestation
    ontology_label: Fine hair
  - term_id: HP:0100678
    reported_labels:
    - physical manifestation
    ontology_label: Premature skin wrinkling
  - term_id: CL:0000540
    reported_labels:
    - secondary axonal degeneration
    ontology_label: neuron
  - term_id: CL:0000129
    reported_labels:
    - presumed secondary, unquantified
    ontology_label: microglial cell
  - term_id: NCIT:C61741
    reported_labels:
    - Baclofen, oral or intrathecal
    ontology_label: Edetate Disodium
  - term_id: NCIT:C581
    reported_labels:
    - Botulinum toxin
    ontology_label: Therapeutic Insulin
  - term_id: NCIT:C1278
    reported_labels:
    - Levodopa trial
    ontology_label: Venlafaxine
  labels_variant: 12
  obsolete_terms:
  - term_id: CL:0000320
    ontology_label: obsolete megasporocyte
    replaced_by: PO:0000431
  unresolvable_prefixes:
  - Orphanet
  - UMLS
  - GARD
  - NANDO
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fatty Acid Hydroxylase-Associated Neurodegeneration
- **MONDO ID:** MONDO:0017999 (if available)
- **Causal gene(s):** FA2H
- **OMIM:** not recorded
- **Synonyms:** FAHN
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fatty Acid Hydroxylase-Associated Neurodegeneration** covering all of the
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

# Fatty acid hydroxylase-associated neurodegeneration (FAHN), MONDO:0017999

## Summary

Fatty acid hydroxylase-associated neurodegeneration is an ultra-rare autosomal recessive neurodegenerative disease caused by biallelic loss-of-function variants in **FA2H** (HGNC:21197, Entrez 79152, ENSG00000103089, UniProt Q7L5A8, OMIM gene 611026, 16q23.1), which encodes the endoplasmic reticulum enzyme fatty acid 2-hydroxylase. FA2H is the only route to 2-hydroxylated sphingolipids, which supply the 2-hydroxy fatty acyl chains of galactosylceramide and sulfatide and make up roughly half the galactolipid fatty acid pool of mature myelin. Losing the enzyme produces myelin that is built correctly and then fails to be maintained, so children develop progressive spastic tetraparesis, truncal instability, dysarthria, dysphagia, cerebellar ataxia, optic atrophy and cognitive decline from about age 4 and lose ambulation a median of 7 years later ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/), [PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/)).

The same FA2H disease carries two ontology identities. MONDO:0017999 (FAHN) holds Orphanet:329308, MeSH C580102, MedGen:777150, UMLS:C3668943, GARD:0010810 and NANDO:1200541. OMIM 612319 sits on the parallel entry MONDO:0012866, spastic paraplegia 35. A third historical label is leukodystrophy with spasticity and dystonia. These are one continuum ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/), [PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)), and the two ontology entries share only 6 of 57 HPO terms, Jaccard 0.105, so a knowledge base built from a single identifier captures about half the phenotype.

This investigation ran five iterations over aggregated disease-level resources (ClinVar, gnomAD v4, UniProt, QuickGO, Reactome, Human Protein Atlas, HPO, ClinicalTrials.gov, NCBI Datasets, EBI OLS4) combined with individual patient data extracted from 64 published papers. No electronic health record data and no primary patient dataset were available. Twelve findings were recorded. Four are original quantitative results that are not stated anywhere in the source literature: a gnomAD-derived birth incidence of about 1 in 3.5 million, the identification of the twelve FA2H catalytic histidines as an unapplied ACMG PM1 hotspot, the demonstration that the only proposed blood biomarker measures a cell type in which FA2H is not detected, and a flat differential diagnosis profile in which the closest mimic, MPAN, reaches only Jaccard 0.210.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. FA2H pathogenic allele burden predicts a birth incidence near 1 in 3.5 million

Orphanet records FAHN prevalence as unknown. Intersecting ClinVar pathogenic and likely pathogenic calls with gnomAD v4 allele frequencies produces a direct estimate.

ClinVar (queried 2026-12-12) holds 512 FA2H germline records: 59 Pathogenic, 16 Pathogenic/Likely pathogenic, 26 Likely pathogenic (101 P/LP total), 196 VUS, 40 conflicting, 170 benign or likely benign. Among P/LP records the molecular classes are 42 SNVs, 21 deletions, 9 duplications, 1 indel, 3 microsatellite, plus 25 large copy-number events on 16q, the last being contiguous-gene CNVs rather than FA2H-specific alleles. gnomAD v4 contains 2,962 FA2H variants; 131 are predicted loss of function with cumulative allele frequency 1.56e-4, and 43 alleles match ClinVar P/LP c. nomenclature with cumulative AF 4.32e-4.

| Quantity | Value |
|---|---|
| Cumulative pathogenic allele frequency q | 5.372e-4 |
| Carrier frequency 2q | 1.07e-3, about 1 in 930 |
| Birth incidence q² | 2.886e-7, about 1 in 3,465,175 |
| Birth incidence per 100,000 | 0.0289 |
| Homozygotes observed in gnomAD v4 | 0 for every pathogenic allele |

gnomAD constraint confirms the recessive model: obs/exp LoF 0.490, LOEUF 0.700, LoF z 2.896, pLI 0.0052, with 22 observed against 44.87 expected pLoF alleles. FA2H is not haploinsufficient and heterozygous carriers are healthy.

<i class="fa-solid fa-triangle-exclamation"></i> The highest-frequency single allele, c.1A>G p.Met1? at AF 2.37e-4, appears only in the genome callset (AC 36 / AN 152,212, absent from 730k exomes), so it is likely a technical artefact or a very localised allele. Excluding it roughly halves q and doubles the predicted rarity. The estimate also assumes Hardy-Weinberg equilibrium, no founder structure and no undiagnosed burden.

Regional ascertainment shifts the apparent rank substantially. Frequency analysis of 31 AR-HSP families and 55 sporadic cases found that *"SPG35 is the second most common subtype of AR-HSP in China"* ([PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/)).

{{figure:plot_1.png|caption=FA2H pathogenic allele burden from ClinVar and gnomAD v4. Cumulative pathogenic allele frequency q = 5.37e-4 gives a carrier frequency of about 1 in 930 and a Hardy-Weinberg birth incidence of about 1 in 3.47 million. Zero homozygotes are observed for any pathogenic allele.}}

### <i class="fa-solid fa-database"></i> F2. One disease, two ontology identities, 10.5% annotation overlap

Querying the HPO annotation API, OMIM:612319 carries 32 HPO terms and ORPHA:329308 carries 31. Only 6 are shared: HP:0000486 strabismus, HP:0000648 optic atrophy, HP:0001260 dysarthria, HP:0001268 mental deterioration, HP:0001272 cerebellar atrophy, HP:0002079 hypoplasia of the corpus callosum. The union is 57 terms and the Jaccard index is 0.105. All 63 annotations lack frequency and onset modifiers.

The split is not random. The FAHN entry alone holds the disability and progression terms (HP:0002505 loss of ambulation, HP:0002478 progressive spastic quadriplegia, HP:0002015 dysphagia, HP:0007325 generalized dystonia, HP:0000605 supranuclear gaze palsy, HP:0007302 bipolar affective disorder, HP:0000716 depression, HP:0009830 peripheral neuropathy, HP:0006827 atrophy of the spinal cord). The SPG35 entry alone holds HP:0001250 seizure, HP:0001249 intellectual disability, HP:0006978 dysmyelinating leukodystrophy, HP:0033725 thin corpus callosum, HP:0002518 abnormal periventricular white matter morphology, HP:0000020 urinary incontinence, HP:0001285 spastic tetraparesis, HP:0003487 Babinski sign, HP:0011448 ankle clonus, HP:0000639 nystagmus, HP:0000544 external ophthalmoplegia, HP:0001310 dysmetria, HP:0002075 dysdiadochokinesis.

{{figure:plot_2.png|caption=HPO annotation fragmentation between the two ontology entries for the same FA2H disease. OMIM:612319 (SPG35) and ORPHA:329308 (FAHN) share 6 of 57 union terms, Jaccard 0.105, and neither entry carries frequency or onset modifiers.}}

### <i class="fa-solid fa-dna"></i> F3. The FA2H catalytic histidine cluster is an unrecognised PM1 hotspot

191 unique FA2H missense variants were parsed from the 512 ClinVar records: 24 P/LP, 132 VUS, 8 B/LB, 27 conflicting or other. UniProt Q7L5A8 annotates FA2H (372 aa) as a cytochrome b5 heme-binding domain at residues 8-86, four helical transmembrane segments at 168-188, 213-233, 268-288 and 290-310, and a fatty acid hydroxylase domain at 219-361. Twelve metal-coordinating residues are annotated and **all twelve are histidine**: H43 and H69 are the axial heme ligands of the cytochrome b5 domain; H234, H239, H257, H260, H261, H315, H319, H336, H339 and H340 form the di-iron cluster.

Domain-level enrichment tests were negative at current sample sizes.

| Test | Statistic | p |
|---|---|---|
| Region (cyt-b5 / TM / loop) × class (P/LP vs B/LB) | chi² = 3.048, dof 2 | 0.218 |
| Cytochrome b5 domain, 7 P/LP vs 0 B/LB against 17 vs 8 | Fisher exact | 0.150 |
| Transmembrane, 5 P/LP vs 2 B/LB | OR 0.79 | 1.0 |
| Residue position P/LP vs B/LB, medians 160 vs 202 | Mann-Whitney U = 72.0, Cliff's delta -0.25 | 0.306 |
| P/LP at a metal-binding residue, 1/24 vs VUS 8/132 | Fisher OR 0.67 | 1.0 |
| Binomial against uniform 3.2% expectation (12/372 residues) | binomial | 0.545 |

The residue-level test is negative as posed, and the reason is the finding. Enumerating every ClinVar missense on the twelve catalytic histidines gives ten variants, of which **eight are VUS**, one is conflicting and one is likely pathogenic:

| Variant | Domain role | ClinVar classification |
|---|---|---|
| p.His43Gln | heme axial ligand | VUS |
| p.His69Gln | heme axial ligand | <i class="fa-solid fa-circle-check"></i> Likely pathogenic |
| p.His69Tyr | heme axial ligand | VUS |
| p.His234Pro | di-iron | VUS |
| p.His239Pro | di-iron | VUS |
| p.His257Tyr | di-iron | VUS |
| p.His261Arg | di-iron | Conflicting |
| p.His319Arg | di-iron | VUS |
| p.His319Gln | di-iron | VUS |
| p.His336Asp | di-iron | VUS |

No benign or likely benign variant occurs at any of the twelve. ACMG criterion PM1 (mutational hot spot or well-studied functional domain without benign variation) is satisfied and is not being applied, in a gene where VUS outnumber P/LP missense calls 132 to 24.

A second, separable gap: four variants with published enzyme-activity measurements are absent from ClinVar entirely. p.Val149Leu and p.His260Gln, whose *"enzyme activities ... were 60%-80% and almost 0%, respectively"* ([PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/)), and p.Leu130Phe and p.Leu77Arg, where *"Measurement of enzymatic functions revealed a significant reduction in the enzymatic activity of FA2H associated with p.L130F and p.L77R"* ([PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/)). PS3 evidence that already exists is invisible to every diagnostic laboratory that queries ClinVar. p.His319Arg, carried by patient hiPSC line AKOSi010-A ([PMID: 35843022](https://pubmed.ncbi.nlm.nih.gov/35843022/)), is present but classified VUS.

{{figure:plot_3.png|caption=ClinVar FA2H missense variants mapped onto the UniProt Q7L5A8 domain architecture. Pathogenic and likely pathogenic variants show no significant clustering in the cytochrome b5 domain or the transmembrane segments at current sample sizes (chi-square p = 0.218, position Mann-Whitney p = 0.306).}}

{{figure:plot_4.png|caption=Pathogenic FA2H missense variants do not preferentially strike the annotated heme and di-iron binding residues as currently classified (1 of 24 P/LP versus 8 of 132 VUS, Fisher p = 1.0), shown alongside the synthesised FAHN phenotype frequency profile.}}

{{figure:plot_5.png|caption=Every ClinVar missense variant striking an FA2H catalytic histidine, with its classification. Eight of ten are VUS and one is conflicting; no benign variant occurs at any of the twelve metal-coordinating residues. Four variants with published enzyme assays are absent from ClinVar entirely.}}

### <i class="fa-solid fa-circle-xmark"></i> F4. Residual enzyme activity does not predict severity

p.Val149Leu retains 60-80% activity and p.His260Gln almost none, in the same compound heterozygous patient, and *"there was no definite relationship between the disease severity and residual enzyme activity measured using a similar method"* ([PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/)). An independent series reached the same conclusion from structural modelling: *"Three-dimensional modeling of the mutated proteins was helpful to elucidate the role of the site of mutations and the correlation with the residual enzyme activity as determined in cultured skin fibroblasts"* ([PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/)) without producing a severity predictor.

This is consistent with the threshold model that the mouse data imply: above some low activity level the sphingolipid pool is adequate, below it the sheath fails, and the timing is set by factors other than precise enzyme output. The practical consequence is that FAHN prognosis cannot be read from genotype, and any therapy that raises residual activity has no genotype-stratified target population. Patient selection would need a pharmacodynamic biomarker, which is why F8 matters.

### <i class="fa-solid fa-clock"></i> F5. A stereotyped course with unusually little variability

The largest in-depth cohort is 19 patients with biallelic FA2H mutations ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/)): *"FAHN/SPG35 manifests with early childhood onset predominantly lower limb spastic tetraparesis and truncal instability, dysarthria, dysphagia, cerebellar ataxia, and cognitive deficits, often accompanied by exotropia and movement disorders. The disease is rapidly progressive with loss of ambulation after a median of 7 years after disease onset and demonstrates little interindividual variability."*

Individual case data agree on the onset window. A Japanese boy had spastic gait from age 5 and was cane-dependent by 8 ([PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/)). A Chinese sibling pair both had gait disturbance from age 5 ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)). A German patient had childhood cognitive impairment with gait disturbance from age 15 ([PMID: 38275596](https://pubmed.ncbi.nlm.nih.gov/38275596/)). Two Italian brothers were alive at 24 and 17 at last follow-up ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)).

<i class="fa-solid fa-lightbulb"></i> The tight time-to-loss-of-ambulation distribution makes historical controls defensible as a trial comparator, which is how ultra-rare neurodegenerative trials are usually powered.

### <i class="fa-solid fa-dna"></i> F6. Uniparental disomy of chromosome 16 in 4 of 4 non-consanguineous families

In four non-consanguineous families with homozygous FA2H mutations found by exome sequencing or an HSP panel, only one parent carried the variant in every case, and MLPA excluded a compensating macrodeletion. *"Finally, a microsatellite array revealed uniparental disomy (UPD) in all 4 families leading to homozygous FA2H mutations"* ([PMID: 27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/)), confirmed by microarray and methylation profiling. FA2H maps to 16q23.1, inside the UPD16 segment.

The counselling consequence is explicit in the source: *"This finding may bear major repercussion for genetic counseling, given the markedly reduced risk of recurrence for affected families"*, with the recommendation *"we recommend segregation analysis especially in nonconsanguineous homozygous index cases to unravel UPD as mutational mechanism"*.

Three routes produce the biallelic genotype:

| Route | Example | Recurrence risk |
|---|---|---|
| UPD16 | 4 of 4 non-consanguineous families ([PMID: 27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/)) | Near population background |
| Consanguinity | homozygous c.270+3A>T, Italian family ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)) | 25% |
| Compound heterozygosity | p.Val149Leu / p.His260Gln ([PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/)) | 25% |

A non-consanguineous Chinese family carried *"a homozygous deletion in the region of FA2H exon 1, spanning from chr16:74807867 to chr16: 74810391"* ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)), exactly the configuration in which UPD testing is indicated. A non-SNP microarray cannot detect isodisomy, so a SNP array or microsatellite panel is the correct test.

### <i class="fa-solid fa-brain"></i> F7. Myelin is built correctly and then lost

This is the discriminating mechanistic fact and it is demonstrated, not inferred. In Fa2h-null mice, oligodendrocyte differentiation by PLP and PDGFRalpha in situ hybridisation was unaltered, the myelination time course was unaltered, sciatic nerve conduction velocity showed no significant difference, and myelin thickness and g-ratios were normal with normal ultrastructure to 5 months. *"These results show that structurally and functionally normal myelin can be formed in the absence of 2-hydroxylated sphingolipids but that its long-term maintenance is strikingly impaired"* ([PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/)). The lipid phenotype is complete: *"FA2H-deficient (FA2H(-/-)) mice lacked 2-hydroxylated sphingolipids in the brain and in peripheral nerves. In contrast, nonhydroxylated galactosylceramide was increased in FA2H(-/-) mice."* Degeneration appears late: *"Aged (18-month-old) FA2H(-/-) mice, however, exhibited scattered axonal and myelin sheath degeneration in the spinal cord and an even more pronounced loss of stainability of myelin sheaths in sciatic nerves."*

A second independent line showed *"significant demyelination, profound axonal loss, and abnormally enlarged axons in the CNS of Fa2h(-/-) mice at 12 months of age, while structure and function of peripheral nerves were largely unaffected"* ([PMID: 21491498](https://pubmed.ncbi.nlm.nih.gov/21491498/)), with the oligodendrocyte and Schwann-cell-restricted Cnp1-Cre conditional reproducing the cerebellar deficit.

Disease-blind expression data corroborate the cell type. Human Protein Atlas assigns FA2H to **"Cluster 3: Oligodendrocytes - Myelination"** for tissue and **"Cluster 30: White matter - Myelination"** for brain, with tissue-enriched expression confined to brain (182.4 nTPM) and stomach (57.6 nTPM), and lists sebaceous gland cells of skin among five enriched cell types. An atlas that never saw the disease names the three compartments the phenotype implicates.

{{figure:plot_6.png|caption=FA2H cell-type expression from the Human Protein Atlas with the ordered FAHN causal chain. Unbiased clustering assigns FA2H to an oligodendrocyte myelination cluster and a white matter cluster, and names sebaceous gland cells among five enriched cell types.}}

### <i class="fa-solid fa-circle-xmark"></i> F8. The only proposed blood biomarker measures a cell type that does not express the gene

Human Protein Atlas records FA2H RNA blood cell specificity as **"Not detected in immune cells"**. Peripheral blood mononuclear cells appear in none of the five enriched cell-type populations (breast glandular progenitors, cholangiocytes, alveolar type 2 cells, skin sebaceous gland cells, gastric mucous cells).

The only candidate peripheral biomarker in this disease is PBMC lipidomics from a single SPG35 pedigree with a homozygous FA2H exon 1 deletion: *"Lipidomic analysis revealed significant differences in 102 metabolites compared with healthy controls, with 62 metabolites increased and 40 metabolites decreased"*, including 19 sphingolipid species of which only 3 had been reported before, and *"This is the first study of lipid metabolism in the blood of patients with SPG35"* ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)). The authors state that *"The use of lipidomics of patient pedigree peripheral blood mononuclear cells further substantiated alterations in lipid metabolism attributable to the FA2H exon 1 deletion."*

An altered lipid profile in a cell type that does not express the deficient enzyme cannot be a cell-autonomous readout of enzyme deficiency. Three alternatives remain untested: systemic remodelling of circulating lipid pools taken up from plasma, residual expression below the HPA detection threshold, or confounding, since the design is one pedigree against unmatched controls with no reported correction for family batch, diet, relatedness or multiple testing.

<i class="fa-solid fa-arrow-right"></i> Plasma or serum sphingolipids, fed by tissues that do express FA2H, and sebum lipid composition, sampled non-invasively from a compartment the Fa2h-null mouse shows is directly altered, are the defensible alternatives.

### <i class="fa-solid fa-magnifying-glass"></i> F9. The differential diagnosis is flat, which dictates the test

HPO annotation overlap between the merged FAHN reference set (union of OMIM:612319 and ORPHA:329308, 57 terms) and 15 candidate differentials:

| Differential | Gene | Jaccard | Shared / union |
|---|---|---|---|
| MPAN | C19orf12 | 0.210 | 17 / 41 |
| SPG11 | SPG11 | 0.202 | 17 / 44 |
| SPG7 | SPG7 | 0.193 | 17 / 48 |
| PKAN | PANK2 | 0.188 | 18 / 57 |
| SPG15 | ZFYVE26 | 0.178 | 13 / 29 |
| Pelizaeus-Merzbacher | PLP1 | 0.178 | 16 / 49 |
| SPG5A | CYP7B1 | 0.156 | 12 / 32 |
| Metachromatic leukodystrophy | ARSA | 0.154 | 12 / 33 |
| INAD/PLAN | PLA2G6 | 0.134 | 11 / 36 |
| Neuroferritinopathy | FTL | 0.113 | 9 / 32 |
| SPG4 | SPAST | 0.111 | 8 / 23 |
| BPAN | WDR45 | 0.103 | 8 / 29 |
| Krabbe | GALC | 0.072 | 6 / 32 |
| X-linked adrenoleukodystrophy | ABCD1 | 0.071 | 6 / 33 |
| Aceruloplasminemia | CP | 0.042 | 3 / 17 |

The maximum is 0.210, so no candidate shares even a quarter of the phenotype space. The top five span 0.178 to 0.210, a range of 0.032, and cross three nosological categories: two NBIA subtypes, two recessive complicated spastic paraplegias and one hypomyelinating leukodystrophy, with MPAN and SPG11 separated by 0.008.

The 17 terms shared with MPAN are the generic complicated-HSP core and none discriminates: HP:0000007 autosomal recessive inheritance, HP:0000648 optic atrophy, HP:0000716 depression, HP:0001251 ataxia, HP:0001260 dysarthria, HP:0001268 mental deterioration, HP:0001272 cerebellar atrophy, HP:0001288 gait disturbance, HP:0001332 dystonia, HP:0001347 hyperreflexia, HP:0002180 neurodegeneration, HP:0002505 loss of ambulation, HP:0003487 Babinski sign, HP:0003621 juvenile onset, HP:0003676 progressive.

<i class="fa-solid fa-triangle-exclamation"></i> HPO annotation depth varies from 17 terms (aceruloplasminemia) to 57 (PKAN), and Jaccard penalises unequal set sizes. The overlap coefficient, normalised by the smaller set, reorders the top slightly (SPG15 0.448, MPAN 0.415) without changing the conclusion that no mimic exceeds about 45% containment.

{{figure:plot_7.png|caption=FAHN differential diagnosis ranked by HPO annotation overlap against NBIA subtypes, complicated spastic paraplegias and leukodystrophies. The profile is flat: MPAN tops the list at Jaccard 0.210 and the top five span only 0.032, crossing all three disease categories.}}

### <i class="fa-solid fa-microscope"></i> F10. A non-neural sebaceous and hair phenotype gives FAHN a bedside sign

FA2H expression in mouse skin is confined to sebaceous glands: *"Expression of FA2H in murine skin was restricted to the sebaceous glands, where it was required for synthesis of 2-hydroxylated glucosylceramide and a fraction of type II wax diesters. Absence of FA2H resulted in hyperproliferation of sebocytes and enlarged sebaceous glands during hair follicle morphogenesis and anagen (active growth phase) in adult mice"* ([PMID: 21628453](https://pubmed.ncbi.nlm.nih.gov/21628453/)). Sebum blocks the hair canal and delays hair fibre exit, producing cycling alopecia.

The human counterpart is documented: *"The hair of FAHN/SPG35 patients shows a bristle-like appearance; scanning electron microscopy of patient hair shafts reveals deformities (longitudinal grooves) as well as plaque-like adhesions to the hair, likely caused by an abnormal sebum composition also described in a mouse model of FA2H deficiency"* ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/)). HPA independently confirms sebaceous gland cell enrichment in human tissue.

This costs nothing to check and has no counterpart in MPAN, SPG11 or PKAN.

### <i class="fa-solid fa-pills"></i> F11. Zero interventional trials have ever been run in FAHN

ClinicalTrials.gov API v2 (queried 2026-12-12): searching "FA2H", "fatty acid hydroxylase-associated neurodegeneration" and "SPG35" each returns exactly one study, the same one: **NCT05522374**, the TIRCON International NBIA Registry, observational, recruiting. There is no interventional trial of any kind.

The broader NBIA query returns 24 studies and every interventional one is in PKAN: deferiprone NCT01741532 (phase 3, completed), NCT02174848 (long-term phase 3), NCT02635841 (compassionate use, no longer available), fosmetpantotenate RE-024 NCT03041116 (phase 3, terminated), CoA-Z NCT04182763 (completed), NCT00907283 (phase 2 ferrochelating treatment). The HSP query returns 61 studies, with gene therapy precedent only in other subtypes: MELPIDA AAV9-AP4M1 for SPG50 (NCT05518188 phase 1/2, NCT06692712 phase 3) and evolocumab for SPG5 (NCT04101643).

Two pathway-specific pharmacological leads exist. *"Nimodipine but not nifedipine increases FA2H protein levels and also significantly increases mRNA levels of FA2H in both undifferentiated and differentiated Neuro2a cells"* ([PMID: 28467360](https://pubmed.ncbi.nlm.nih.gov/28467360/)). And *"the PGRMC1 inhibitor AG-205 significantly reduced synthesis of hydroxylated ceramide and glucosylceramide in FA2H-expressing cells. This suggests that PGRMC1 may regulate FA2H activity, possibly through its heme chaperone activity"* ([PMID: 29438993](https://pubmed.ncbi.nlm.nih.gov/29438993/)), implying PGRMC1 agonism as a route to raise residual activity.

### <i class="fa-solid fa-dna"></i> F12. Deep conservation and a GO annotation gap

NCBI Datasets returns **865 vertebrate orthologs** of FA2H (Entrez 79152) spanning mammals, birds, reptiles, amphibians, bony and cartilaginous fish. Human FA2H is 36% identical and 46% similar to the yeast ceramide 2-hydroxylase Fah1p, from which the gene was identified: *"Data base searches revealed a human homologue of the yeast ceramide 2-hydroxylase gene (FAH1), which we named FA2H. The FA2H gene encodes a 372-amino-acid protein with 36% identity and 46% similarity to yeast Fah1p"* ([PMID: 15337768](https://pubmed.ncbi.nlm.nih.gov/15337768/)). The *Drosophila* dfa2h null *"revealed behavioral abnormalities, including motor impairment and flying disability, in addition to a shortened lifespan. Furthermore, alterations in mitochondrial dynamics, and autophagy were identified"* and is rescued by human FA2H ([PMID: 36589738](https://pubmed.ncbi.nlm.nih.gov/36589738/)), demonstrating functional conservation across roughly 700 million years.

QuickGO returns 60 annotations for UniProtKB:Q7L5A8. **GO:0032286 central nervous system myelin maintenance**, the single GO biological process term that captures the disease mechanism, carries evidence code **IBA only**, an electronic phylogenetic inference, despite direct mouse experimental evidence from 2008 ([PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/)) that would support IMP. GO:0044857 plasma membrane raft organization and GO:0006682 galactosylceramide biosynthetic process rest on ISS. The GO annotation set lags the published experimental evidence by about fifteen years.

---

## Mechanistic model

### Causal chain

1. **Biallelic FA2H loss of function at 16q23.1** (missense, splice-site, frameshift, exon 1 deletion, or UPD16 unmasking a single parental allele) **leads to**
2. **loss of fatty acid 2-hydroxylase activity in the endoplasmic reticulum membrane** (GO:0080132 acting in GO:0005789), the only enzymatic route to 2-hydroxy fatty acyl ceramide. *Demonstrated*: p.His260Gln almost 0% and p.Val149Leu 60-80% residual activity ([PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/)); p.Leu130Phe and p.Leu77Arg significantly reduced ([PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/)). This **leads to**
3. **absence of 2-hydroxy galactosylceramide and 2-hydroxy sulfatide from myelin** (GO:0006682), with non-hydroxylated galactosylceramide rising as a partial substitute. *Demonstrated in mouse* ([PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/)). This **leads to**
4. **loss of interlamellar hydrogen bonding and reduced membrane raft order in the sheath** (GO:0044857). *Partly inferred*: the 2-hydroxyl group adds a hydrogen bond donor at the ceramide-water interface, and divalent-cation complexation experiments show *"HFA species of CBS and GalCer formed more stable complexes than NFA species"* ([PMID: 10388759](https://pubmed.ncbi.nlm.nih.gov/10388759/)). In human cerebral cortex *"the composition ratios of non-hydroxylated/hydroxylated STs are clearly reversed at the border between white and gray matter; the hydroxylated group is the dominant ST species in the gray matter"* ([PMID: 21802498](https://pubmed.ncbi.nlm.nih.gov/21802498/)), so these species are regionally patterned. This **results in**
5. **myelin that forms normally and then fails to be maintained** (GO:0032286). *Demonstrated, not inferred* ([PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/)). This **leads to**
6. **sheath splitting and demyelination in CNS white matter and peripheral nerve**, affecting oligodendrocytes (CL:0000128) and Schwann cells (CL:0002573), which **results in**
7. **secondary degeneration of the longest axons**: corticospinal, spinocerebellar and optic pathways. *Demonstrated in mouse spinal cord; inferred in humans* from MRI atrophy of cerebellum, brainstem and spinal cord ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)), producing
8. **progressive spastic tetraparesis, ataxia, dysarthria, dysphagia, optic atrophy and cognitive decline** from about age 4, with loss of ambulation a median of 7 years later ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/)).

**Branch at step 3, extra-neural.** Sebaceous gland cells lose 2-hydroxy glucosylceramide and a fraction of type II wax diesters, **which leads to** sebocyte hyperproliferation and enlarged glands, **which results in** sebum that blocks the hair canal, **producing** bristle-like hair with longitudinal grooves ([PMID: 21628453](https://pubmed.ncbi.nlm.nih.gov/21628453/) mouse, [PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/) human).

**Branch after step 6, iron.** Globus pallidus iron accumulation appears in about half of patients and is downstream of the lipid lesion. *Inferred*, since patients with the full neurological syndrome can have little or no pallidal iron ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/), [PMID: 37410270](https://pubmed.ncbi.nlm.nih.gov/37410270/)).

**Branch, signalling.** 2-hydroxy ceramide is a signalling species as well as a structural one: *"the effective concentration of 2'-hydroxy ceramide that induces apoptosis is significantly lower compared to non-hydroxy ceramide, and cells die much more rapidly"* ([PMID: 24139861](https://pubmed.ncbi.nlm.nih.gov/24139861/)). FA2H also regulates the cell cycle: *"Partial silencing of FA2H in D6P2T cells resulted in 60-70% reduction of hFA-dihydroceramide and hFA-ceramide, with no effect on nonhydroxy dihydroceramide and ceramide"* ([PMID: 19171550](https://pubmed.ncbi.nlm.nih.gov/19171550/)), blocking cAMP-induced cell cycle exit and p21/p27 upregulation. Whether this contributes to FAHN pathology in vivo is *untested*.

**Branch, proteostasis.** Patient hiPSC neuron-oligodendrocyte cocultures show *"reduced myelination, shortened internodes, and disrupted formation of the nodes of Ranvier. Additionally, we identified autophagy defects ... including reduced p62 expression, elevated LC3B levels, and impaired fusion of autophagosomes with lysosomes"* ([PMID: 40862740](https://pubmed.ncbi.nlm.nih.gov/40862740/)). Downstream myelin protein turnover is altered: *"Western blot analysis revealed an almost 6-fold increase of Opalin in myelin of Fa2h-/- mice aged 21-23 months. A concurrent unaltered Opalin gene expression suggested a decreased turnover of the Opalin protein in Fa2h-/- mice"* ([PMID: 33215680](https://pubmed.ncbi.nlm.nih.gov/33215680/)).

```dot
digraph fahn {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  a [label="Biallelic FA2H\nloss of function"];
  b [label="No FA2H activity\nin ER membrane"];
  c [label="No 2-OH GalCer\nor 2-OH sulfatide"];
  d [label="Loss of interlamellar\nH-bonding, raft order"];
  e [label="Myelin forms normally,\nmaintenance fails"];
  f [label="Demyelination:\noligodendrocytes,\nSchwann cells"];
  g [label="Long axon\ndegeneration"];
  h [label="Spastic tetraparesis,\nataxia, optic atrophy,\ncognitive decline"];
  i [label="Sebocyte hyperplasia,\naltered wax diesters"];
  j [label="Bristle-like hair,\nblocked hair canal"];
  k [label="Globus pallidus\niron, ~50%"];
  l [label="Altered 2-OH ceramide\nsignalling"];
  m [label="Autophagosome-lysosome\nfusion block"];
  a -> b -> c;
  c -> d [style=dashed];
  d -> e -> f -> g -> h;
  c -> i -> j;
  f -> k [style=dashed];
  c -> l [style=dashed];
  c -> m [style=dashed];
}
```

### Why the maintenance distinction decides strategy

| Consequence | Because myelin forms normally |
|---|---|
| Therapeutic goal | Preservation of existing myelin |
| Intervention window | First decade of life, before major white matter loss |
| Target cell | Oligodendrocyte (CL:0000128), defined and accessible to AAV |
| Species timing | Mouse fails at 18 months, human at age 4, because human internodes are longer and axonal distances greater, so the same lipid defect reaches threshold proportionally sooner |
| Newborn screening | Not justified now at 1 in 3.5 million with no therapy; the calculus changes if a therapy appears, since a presymptomatic window exists |

---

## The 15 template sections

### 1. Disease information

FAHN is a childhood-onset, relentlessly progressive disorder of myelin maintenance caused by FA2H deficiency.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0017999 (FAHN); parallel entry MONDO:0012866 (SPG35) |
| OMIM | 612319 (attached to the SPG35 entry); gene 611026 |
| Orphanet | ORPHA:329308 |
| MeSH | C580102 |
| MedGen | 777150 |
| UMLS | C3668943 |
| GARD | 0010810 |
| NANDO | 1200541 |
| ICD-10 | G11.4 or G31.8; no FAHN-specific code |
| ICD-11 | 8A41 hereditary spastic paraplegia, or 8C72 NBIA group |
| Gene | FA2H, HGNC:21197, Entrez 79152, ENSG00000103089, UniProt Q7L5A8, 16q23.1, chr16:74,712,955-74,774,837 minus strand |

Synonyms: FAHN; spastic paraplegia 35, autosomal recessive; SPG35; FA2H-related leukodystrophy; leukodystrophy with spasticity and dystonia; fatty acid hydroxylase deficiency. Gene synonyms in HPA: FAAH, FAXDC1, FLJ25287, SPG35.

All information here comes from aggregated disease-level resources and published case series. No EHR or individual-patient dataset was available.

### 2. Etiology

**Causal factor.** Biallelic loss of function in FA2H, fully penetrant in the published literature. There is no infectious, toxic or multifactorial contribution.

**Genetic risk factors.** Carriage of two pathogenic FA2H alleles, reached by UPD16, consanguinity or compound heterozygosity (F6). gnomAD constraint (pLI 0.0052, LOEUF 0.700) confirms heterozygotes are unaffected.

**Modifier genes.** <i class="fa-solid fa-circle-question"></i> None identified. PGRMC1 is a candidate regulator, since it binds FA2H and its inhibitor AG-205 lowers hydroxylated ceramide synthesis ([PMID: 29438993](https://pubmed.ncbi.nlm.nih.gov/29438993/)), but PGRMC1 variation has not been tested as a modifier.

**Environmental risk factors.** None identified. Sex is not a risk factor; the case literature contains both sexes without apparent bias.

**Protective factors.** None identified. Residual enzyme activity, the obvious candidate, fails (F4).

**Gene-environment interactions.** None reported. CTD contains no FA2H chemical-disease interaction relevant to FAHN pathogenesis.

### 3. Phenotypes

The merged 57-term HPO set with frequencies synthesised across published cohorts ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/) n=19, [PMID: 41798181](https://pubmed.ncbi.nlm.nih.gov/41798181/) n=8, [PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/), [PMID: 31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/), [PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/), [PMID: 38275596](https://pubmed.ncbi.nlm.nih.gov/38275596/), [PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)). All are progressive unless stated. Onset is early childhood. Severity is severe for the motor core.

| Phenotype | Type | HPO | Frequency |
|---|---|---|---|
| Spastic tetraparesis, lower-limb predominant | clinical sign | HP:0001285 | ~100% |
| Gait disturbance | clinical sign | HP:0001288 | ~100% |
| Progressive spastic quadriplegia | clinical sign | HP:0002478 | high by second decade |
| Loss of ambulation | physical manifestation | HP:0002505 | high, median 7 y from onset |
| Hyperreflexia | clinical sign | HP:0001347 | frequent |
| Babinski sign | clinical sign | HP:0003487 | frequent |
| Ankle clonus | clinical sign | HP:0011448 | frequent |
| Truncal instability | clinical sign | HP:0002078 | ~85% |
| Dysarthria | symptom | HP:0001260 | ~95% |
| Cerebellar ataxia | clinical sign | HP:0001251 | ~90% |
| Dysphagia | symptom | HP:0002015 | ~70% |
| Dysmetria | clinical sign | HP:0001310 | frequent |
| Dysdiadochokinesis | clinical sign | HP:0002075 | frequent |
| Exotropia / strabismus | physical manifestation | HP:0000577 / HP:0000486 | ~65% |
| Optic atrophy | laboratory/imaging | HP:0000648 | ~55% |
| Nystagmus | clinical sign | HP:0000639 | variable |
| Supranuclear gaze palsy | clinical sign | HP:0000605 | variable |
| External ophthalmoplegia | clinical sign | HP:0000544 | variable |
| Mental deterioration | behavioral/cognitive | HP:0001268 | ~85% |
| Intellectual disability | behavioral/cognitive | HP:0001249 | variable, often severe |
| Generalized dystonia | clinical sign | HP:0007325 / HP:0001332 | ~60% |
| Seizures | clinical sign | HP:0001250 | ~20% |
| Depression | behavioral change | HP:0000716 | reported |
| Bipolar affective disorder | behavioral change | HP:0007302 | reported |
| Urinary incontinence | symptom | HP:0000020 | reported |
| Peripheral neuropathy | laboratory abnormality | HP:0009830 | reported |
| Cerebellar atrophy | imaging | HP:0001272 | frequent |
| Thin corpus callosum | imaging | HP:0033725 / HP:0002079 | frequent |
| Abnormal periventricular white matter | imaging | HP:0002518 | frequent, can be absent |
| Dysmyelinating leukodystrophy | imaging | HP:0006978 | frequent |
| Abnormal globus pallidus (iron) | imaging | HP:0002454 | ~50% |
| Atrophy of the spinal cord | imaging | HP:0006827 | reported |
| Abnormal hair morphology | physical manifestation | HP:0002213 | reported |
| Abnormality of the sebaceous glands | physical manifestation | HP:0100678 | reported |
| Juvenile onset | onset modifier | HP:0003621 | annotated |
| Autosomal recessive inheritance | inheritance | HP:0000007 | obligate |

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for FAHN and no disease-specific instrument has been developed. Impact must be inferred from functional milestones: loss of independent ambulation within about 7 years of onset, dysarthria affecting communication in ~95%, dysphagia affecting nutrition and airway protection in ~70%, cognitive decline in ~85%. Together these place affected individuals in severe dependency by the second decade.

### 4. Genetic and molecular information

**Causal gene.** FA2H only. No locus heterogeneity is recognised for this MONDO entry.

**Protein architecture** (UniProt Q7L5A8, 372 aa): cytochrome b5 heme-binding domain 8-86 with axial ligands H43 and H69; transmembrane helices 168-188, 213-233, 268-288, 290-310; fatty acid hydroxylase domain 219-361; di-iron coordinating residues H234, H239, H257, H260, H261, H315, H319, H336, H339, H340. *"FA2H also contains the iron-binding histidine motif conserved among membrane-bound desaturases/hydroxylases"* ([PMID: 15337768](https://pubmed.ncbi.nlm.nih.gov/15337768/)). Catalysis requires NADPH and NADPH:cytochrome P450 reductase.

**Variant classification and type.** See F3 for the full ClinVar breakdown. All variant types occur: missense, nonsense, frameshift, splice-site and structural. c.506+6C>G causes skipping of exon 3 ([PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/)). A homozygous exon 1 deletion spans chr16:74807867-74810391 ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)).

**Allele frequencies.** Highest-frequency pathogenic alleles in gnomAD v4: c.1A>G p.Met1? AF 2.37e-4 (genome-only, likely artefact), c.620C>T p.Thr207Met 5.7e-5, c.443C>T p.Pro148Leu 2.7e-5, c.429_433del p.Glu143AspfsTer18 1.7e-5, plus c.371T>C p.Val124Ala, c.159_176del p.Arg53_Ile58del, c.589C>T p.Arg197Ter, c.131C>A p.Pro44Gln. Zero homozygotes for any pathogenic allele.

**Functional consequence.** Loss of function in every characterised case. *"Measurement of enzyme activity in vitro revealed significantly reduced enzymatic function of FA2H associated with these mutations"* ([PMID: 20104589](https://pubmed.ncbi.nlm.nih.gov/20104589/)). No gain of function and no dominant negative mechanism has been reported. No aggregation or misfolding toxicity has been reported.

**Somatic versus germline.** Germline only. COSMIC holds no recurrent somatic FA2H driver relevant to this disease. No somatic mosaicism and no germline mosaicism have been reported in FAHN.

**Epigenetic information.** <i class="fa-solid fa-circle-question"></i> Not available for this disease. No disease-specific DNA methylation, histone modification or chromatin signature has been described. Methylation profiling appears in the FAHN literature only as a confirmatory assay for UPD ([PMID: 27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/)).

**Chromosomal abnormalities.** UPD16 is the one recurrent chromosome-scale abnormality (F6). Copy number changes within FA2H are present among the ClinVar P/LP set. No translocation or inversion involving FA2H has been reported.

### 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Environmental factors:** none identified. No toxin, radiation, pollutant or occupational exposure is associated with FAHN onset or severity.

<i class="fa-solid fa-circle-xmark"></i> **Lifestyle factors:** none identified. No dietary, smoking, alcohol or exercise variable has been studied in relation to FAHN. Rehabilitation affects function and sits under treatment.

<i class="fa-solid fa-circle-xmark"></i> **Infectious agents:** not applicable. FAHN is monogenic with no infectious trigger.

This section is genuinely empty rather than under-researched: a fully penetrant recessive enzyme deficiency leaves little room for environmental causation.

### 6. Mechanism and pathophysiology

The ordered causal chain, with its branches and its Graphviz diagram, is presented above under **Mechanistic model**. Supporting detail follows.

**Molecular pathway.** Reactome places FA2H in R-HSA-1660661 sphingolipid de novo biosynthesis. There is no canonical signalling cascade involvement (no Wnt, MAPK, mTOR or PI3K-AKT). The lesion is a single committed biosynthetic step.

**Metabolic context.** 2-hydroxy galactolipids rise from about 8% of brain galactolipids at postnatal day 2 to a 6- to 8-fold higher proportion by day 30, tracking myelination ([PMID: 16998236](https://pubmed.ncbi.nlm.nih.gov/16998236/)). In rat sciatic nerve, 2-hydroxy fatty acids reach *"60% in GalCer and to 35% in sulfatides at 60 days of age"* ([PMID: 17901466](https://pubmed.ncbi.nlm.nih.gov/17901466/)). Compact myelin can still form when the sphingolipid composition is radically altered: Fa2h-/-/Cgt-/- double knockouts form compact myelin with non-hydroxylated sphingomyelin as the predominant sphingolipid ([PMID: 21366909](https://pubmed.ncbi.nlm.nih.gov/21366909/)).

**GO annotations** (QuickGO, UniProtKB:Q7L5A8, 60 annotations):

| Aspect | Term | Evidence |
|---|---|---|
| MF | GO:0080132 fatty acid 2-hydroxylase activity | IBA, IDA, IEA, IMP, TAS |
| MF | GO:0120520 free fatty acid 2-hydroxylase activity | IDA, IEA |
| MF | GO:0120521 4-hydroxysphinganine ceramide fatty acyl 2-hydroxylase activity | IDA |
| MF | GO:0020037 heme binding | IEA |
| MF | GO:0005515 protein binding | IPI |
| BP | GO:0046513 ceramide biosynthetic process | IBA, IDA, IEA |
| BP | GO:0030148 sphingolipid biosynthetic process | TAS |
| BP | GO:0006682 galactosylceramide biosynthetic process | IEA, ISS |
| BP | GO:0006679 glucosylceramide biosynthetic process | IEA, ISS |
| BP | GO:0044857 plasma membrane raft organization | IEA, ISS |
| BP | GO:0032286 CNS myelin maintenance | <i class="fa-solid fa-triangle-exclamation"></i> IBA only |
| BP | GO:0061436 establishment of skin barrier | IMP |
| BP | GO:0006629 lipid metabolic process; GO:0006631 fatty acid metabolic process | IEA |
| CC | GO:0005789 endoplasmic reticulum membrane | IEA, TAS |
| CC | GO:0005783 endoplasmic reticulum | IBA, IEA |
| CC | GO:0016020 membrane | IDA, IEA |

**CHEBI entities.** ceramide CHEBI:17761, galactosylceramide CHEBI:36498, sulfatide CHEBI:18318, glucosylceramide CHEBI:18368, sphingolipid CHEBI:26739, 2-hydroxy fatty acid CHEBI:35841, heme CHEBI:30413, iron CHEBI:18248, NADPH CHEBI:16474.

**Immune involvement.** None. FA2H is not detected in immune cells (F8). There is no autoimmune, immunodeficiency or primary neuroinflammatory component. Secondary microglial activation around degenerating myelin is expected and has not been quantified in human FAHN tissue.

**Protein dysfunction.** No experimental structure exists in the PDB. Structural inference rests on homology modelling ([PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/), [PMID: 38275596](https://pubmed.ncbi.nlm.nih.gov/38275596/)) and AlphaFold.

**Molecular profiling.** Transcriptomics: no FAHN-specific patient dataset in GEO. Proteomics: none specific to FAHN; in the mouse model, Cadm4, Mpp6/Pals2 and band 4.1G rise in sciatic nerve myelin with an increased number of Schmidt-Lanterman incisures at 17 but not 4-6 months ([PMID: 35445918](https://pubmed.ncbi.nlm.nih.gov/35445918/)). Metabolomics and lipidomics: one PBMC study ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)), with the caveat in F8. Single-cell and spatial transcriptomics: none published for FAHN. Functional genomics screens: FA2H is not a common essential gene in DepMap and no FAHN-directed CRISPR screen has been reported.

### 7. Anatomical structures affected

**Organ level.** Central nervous system (UBERON:0001017) is primary, peripheral nervous system (UBERON:0000010) secondary, skin (UBERON:0002097) affected through its sebaceous component. No cardiac, renal, hepatic, pulmonary or endocrine involvement.

| Structure | UBERON | Involvement |
|---|---|---|
| White matter | UBERON:0002316 | primary, periventricular and posterior-dominant |
| Corpus callosum | UBERON:0002336 | thinning, frequent |
| Cerebellum | UBERON:0002037 | atrophy, frequent |
| Globus pallidus | UBERON:0001875 | iron accumulation in ~50% |
| Brainstem | UBERON:0002298 | atrophy |
| Spinal cord | UBERON:0002240 | atrophy, corticospinal tract degeneration |
| Optic nerve | UBERON:0000941 | atrophy in ~55% |
| Peripheral nerve | UBERON:0001323 | myelin loss in mouse, neuropathy reported in patients |
| Sebaceous gland | UBERON:0001820 | enlarged, altered secretion |
| Hair follicle | UBERON:0002073 | blocked canal, abnormal shaft |

**Cell level.** Oligodendrocyte CL:0000128 (primary), Schwann cell CL:0002573, projection neuron CL:0000540 (secondary axonal degeneration), sebaceous gland cell CL:0000320, microglial cell CL:0000129 (presumed secondary, unquantified).

**Subcellular level.** GO:0005789 endoplasmic reticulum membrane is where the enzyme acts. HPA gives the main immunofluorescence location as nuclear membrane, which is continuous with the ER. The downstream structural targets are GO:0043209 myelin sheath and GO:0043218 compact myelin. Mitochondria appear in the *Drosophila* model ([PMID: 36589738](https://pubmed.ncbi.nlm.nih.gov/36589738/)) and have not been confirmed in mammals.

**Lateralization.** Bilateral and broadly symmetric. No consistent asymmetry is reported.

### 8. Temporal development

**Onset.** Early childhood, typically ages 4 to 6, insidious rather than acute, presenting as gait disturbance. HP:0003621 juvenile onset is annotated.

**Stages.**

| Stage | Timing | Features |
|---|---|---|
| Early | onset to ~3 y | spastic gait, mild ataxia, exotropia, cognition relatively preserved |
| Intermediate | ~3 to 7 y from onset | walking aids, dysarthria, cerebellar signs, dystonia and cognitive decline emerge, white matter change and pallidal iron appear |
| Advanced | beyond ~7 y | loss of ambulation, spastic tetraparesis, dysphagia, optic atrophy, severe cognitive impairment, dependency |

**Progression rate.** Rapid for a recessive neurodegenerative disease, and consistent (F5).

**Course.** Chronic, lifelong, uniformly progressive. No episodic or relapsing-remitting pattern. No spontaneous or treatment-induced remission has ever been reported.

**Critical period.** The first decade of life, before major white matter loss, following directly from the maintenance mechanism.

### 9. Inheritance and population

**Inheritance.** Autosomal recessive, HP:0000007. Carriers unaffected.

**Epidemiology.** Orphanet records prevalence as unknown. The gnomAD-derived estimate is carrier frequency about 1 in 930 and birth incidence 2.886e-7, that is 0.0289 per 100,000 or about 1 in 3.47 million (F1). Observed prevalence will be lower than birth incidence given mortality, and higher in consanguineous populations.

**Penetrance.** Complete in the published literature. No unaffected biallelic individual has been reported. Zero homozygotes in gnomAD v4.

**Expressivity.** Consistent for the motor core, variable for accessory features. Pallidal iron (~50%), seizures (~20%) and optic atrophy (~55%) vary. There is no genotype-severity relationship (F4).

**Genetic anticipation.** Not applicable. FA2H disease is not caused by repeat expansion.

**Germline mosaicism.** Not documented.

**Founder effects.** No FA2H founder allele has been established. The variant spectrum is private and family-specific in most reports.

**Consanguinity.** Contributes, as in the Italian consanguineous family with c.270+3A>T ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)), and is the expected route in populations with high consanguinity rates.

**Uniparental disomy.** The notable inheritance finding, F6.

**Population demographics.** No ethnic group has a demonstrated higher prevalence. One regional ascertainment signal exists: SPG35 is the second most common AR-HSP subtype in China ([PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/)). Reported cases come from Germany, Belgium, Italy, Spain, Austria, Czechia, Romania, Mali, Pakistan, Turkey, Iran, India, Japan and China. Sex ratio is approximately 1:1 with no reported bias (6 of 8 female in the Indian cohort is within binomial noise, exact p = 0.29). The oldest reported follow-up in the cases reviewed is age 30 ([PMID: 30446360](https://pubmed.ncbi.nlm.nih.gov/30446360/)).

### 10. Diagnostics

**Genetic testing is the diagnostic test.** There is no biochemical screening assay in routine use.

Recommended approach, in order:

1. **Exome or genome sequencing**, or a combined HSP plus NBIA plus leukodystrophy panel, justified by the flat differential (F9). This matches how FA2H cases are actually found: *"we describe 4 novel homozygous FA2H mutations in 4 nonconsanguineous families detected by whole-exome sequencing or a targeted gene panel analysis providing high coverage of all known hereditary spastic paraplegia genes"* ([PMID: 27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/)); trio exome ([PMID: 38275596](https://pubmed.ncbi.nlm.nih.gov/38275596/)); NGS ([PMID: 38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/)); targeted MPS of an HSP panel ([PMID: 30446360](https://pubmed.ncbi.nlm.nih.gov/30446360/)).
2. **Segregation analysis in every homozygous proband.** If only one parent carries the variant, test for UPD16 by SNP array or microsatellite panel before quoting recurrence risk (F6). A non-SNP microarray cannot detect isodisomy.
3. **MLPA or CNV analysis** if sequencing finds only one pathogenic allele, since exon-level deletions occur.
4. **Enzyme assay in cultured fibroblasts**, available in research settings ([PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/), [PMID: 24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/), method in [PMID: 15863841](https://pubmed.ncbi.nlm.nih.gov/15863841/)). It can support PS3 for a VUS and does not predict severity.

Karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no role.

**Imaging.** Brain MRI. The signature is summarised by the **WHAT** acronym: white matter changes, hypointensity of the globus pallidus, atrophy of the cerebellum, thin corpus callosum ([PMID: 31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/)). <i class="fa-solid fa-triangle-exclamation"></i> Imaging is not obligate: a series reports *"the possible absence of white matter lesions even after a long neuroimaging follow-up"* ([PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/)), and pallidal involvement can be subtle or absent ([PMID: 21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/)). *"FAHN is an uncommon variant of NBIA that may manifest as spastic paraparesis without signs of iron buildup on brain imaging"* ([PMID: 37410270](https://pubmed.ncbi.nlm.nih.gov/37410270/)). A normal MRI does not exclude FAHN. Susceptibility-weighted imaging or quantitative susceptibility mapping is the appropriate sequence for pallidal iron.

**Electrophysiology.** Nerve conduction studies may show peripheral involvement (HP:0009830), though Fa2h-null mice had normal sciatic conduction velocity, so a normal study is uninformative. EEG is indicated where seizures occur (~20%). Visual evoked potentials support optic atrophy.

**Clinical examination.** Inspect the hair (F10).

**Biomarkers.** None validated. The only candidate has the expression problem described in F8.

**Biopsy and pathology.** Skin biopsy for fibroblast enzyme assay is the main tissue use. Nerve or brain biopsy has no diagnostic role.

**Clinical criteria.** No society diagnostic criteria exist. Diagnosis rests on biallelic pathogenic FA2H variants in a consistent clinical context. The differential is quantified in F9; the generic shared core is captured by *"Spastic paraplegia 35 (SPG35) is a recessive condition characterized by childhood onset, progressive course, complicated by dystonia, dysarthria, cognitive impairment, and epilepsy"* ([PMID: 29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/)).

**Screening.** No newborn screening programme includes FA2H and none is justified at this incidence with no available treatment. FA2H appears on some expanded carrier screening panels. Cascade testing of at-risk relatives after a proband diagnosis is appropriate, with the UPD caveat applied.

### 11. Outcome and prognosis

**Survival and mortality.** <i class="fa-solid fa-triangle-exclamation"></i> No survival curve, life expectancy figure or disease-specific mortality rate has been published for FAHN. Individual follow-up reaches age 30 ([PMID: 30446360](https://pubmed.ncbi.nlm.nih.gov/30446360/)). Death is expected from complications of advanced spastic tetraparesis, principally aspiration pneumonia secondary to dysphagia (~70%). This is an explicit gap: an ultra-rare disease with a registry (NCT05522374) and no published survival analysis.

**Morbidity and disability.** Severe and predictable. Loss of independent ambulation at a median of 7 years from onset, so most patients are wheelchair-dependent in the second decade. GBD does not report FAHN separately.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data and no disease-specific instrument.

**Complications.** Aspiration pneumonia, nutritional failure requiring gastrostomy, contractures and pressure injury from immobility, neurogenic bladder with urinary incontinence, seizures in ~20%, and depression and bipolar affective disorder as reported psychiatric comorbidity.

**Recovery potential.** None. No remission has been reported.

**Prognostic factors.** None validated. Residual enzyme activity fails as a predictor (F4). Age at onset is weakly informative given the narrow onset window. No prognostic biomarker exists.

### 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> There is no disease-modifying therapy and no interventional trial has ever been run (F11).

Current management is entirely symptomatic. *"Current management is primarily symptomatic, including physical therapy and spasticity modulation with botulinum toxin or intrathecal baclofen"* ([PMID: 40797390](https://pubmed.ncbi.nlm.nih.gov/40797390/)).

| Intervention | NCIT | Target |
|---|---|---|
| Baclofen, oral or intrathecal | NCIT:C61741 | spasticity |
| Botulinum toxin | NCIT:C581 | focal spasticity and dystonia |
| Tizanidine | NCIT:C29502 | spasticity |
| Trihexyphenidyl | anticholinergic class | dystonia |
| Levodopa trial | NCIT:C1278 | dystonia, generally unhelpful here |
| Antiepileptic therapy | NCIT:C264 | seizures in ~20% |
| Physical therapy | NCIT:C15415 | contracture prevention, gait |
| Occupational therapy | NCIT:C15316 | function and adaptation |
| Speech and language therapy | NCIT:C15451 | dysarthria, dysphagia |
| Gastrostomy | NCIT:C15345 | nutrition when dysphagia advances |
| Orthopaedic surgery | NCIT:C15329 | contracture release, scoliosis |

Robot-assisted gait training (NCT06728787) and transcutaneous spinal cord stimulation (NCT07417943) are under study in HSP generally.

<i class="fa-solid fa-triangle-exclamation"></i> **Iron chelation has no FAHN evidence base** and weak rationale, since pallidal iron is present in about half of patients and is downstream of the lipid lesion. It should not be offered outside a trial.

Rational therapeutic routes, none yet in a patient:

1. <i class="fa-solid fa-dna"></i> **AAV gene replacement to oligodendrocytes.** The strongest route mechanistically: FA2H is a small single-subunit enzyme, loss of function is the mechanism, and the target cell is defined. Precedent exists within HSP (MELPIDA AAV9-AP4M1 for SPG50, NCT05518188 and NCT06692712). The maintenance mechanism means early intervention targets structurally intact myelin.
2. <i class="fa-solid fa-pills"></i> **Pharmacological upregulation of residual FA2H** with nimodipine ([PMID: 28467360](https://pubmed.ncbi.nlm.nih.gov/28467360/)), an approved drug with a known paediatric safety profile. It would only help genotypes with residual activity.
3. <i class="fa-solid fa-pills"></i> **PGRMC1 modulation** ([PMID: 29438993](https://pubmed.ncbi.nlm.nih.gov/29438993/)).
4. <i class="fa-solid fa-circle-question"></i> **Substrate supplementation** with 2-hydroxylated fatty acids, untested.

**Pharmacogenomics.** No FA2H pharmacogenomic interaction is recorded in PharmGKB or CPIC.

**Personalised medicine.** Not currently possible, because residual activity does not predict severity (F4), so there is no genotype-stratified target population. Any activity-raising therapy would need a pharmacodynamic biomarker rather than an allele to select patients.

### 13. Prevention

**Primary prevention.** Not possible for the affected individual. Prevention operates at the level of reproductive choice.

**Genetic counselling.** The core preventive intervention, with a FAHN-specific rule: default recurrence risk for carrier parents is 25%, but if the proband is homozygous and the parents are not consanguineous, test for UPD16 before quoting that figure ([PMID: 27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/)). Background carrier frequency for counselling is about 1 in 930.

**Secondary prevention.** Prenatal diagnosis by chorionic villus sampling or amniocentesis, and preimplantation genetic testing for monogenic disease (PGT-M), both available once the familial variants are known. Cascade carrier testing of relatives is appropriate.

**Tertiary prevention.** Where most practical benefit lies: swallowing assessment and timely gastrostomy to prevent aspiration pneumonia, spasticity management and stretching to prevent fixed contractures, scoliosis surveillance, pressure injury prevention once ambulation is lost, seizure management, vision and hearing support, and screening for depression.

**Newborn screening.** Not indicated at 1 in 3.5 million with no disease-modifying therapy. This would change if an effective therapy appeared, because the maintenance mechanism gives a presymptomatic window.

**Immunization, behavioural intervention, public health and environmental intervention.** Not applicable, since there is no environmental or infectious contribution to prevent. Routine childhood immunisation should follow standard schedules, with attention to respiratory protection given aspiration risk.

### 14. Other species and natural disease

**Orthologs.** 865 vertebrate orthologs (F12).

| Species | NCBI Taxon | Gene | Gene ID |
|---|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | Fa2h | 338521 |
| *Rattus norvegicus* | NCBITaxon:10116 | Fa2h | 307855 |
| *Danio rerio* | NCBITaxon:7955 | fa2h | 792257 |
| *Xenopus tropicalis* | NCBITaxon:8364 | fa2h | 595069 |
| *Gallus gallus* | NCBITaxon:9031 | FA2H | 415687 |
| *Canis lupus familiaris* | NCBITaxon:9615 | FA2H | 610417 |
| *Felis catus* | NCBITaxon:9685 | FA2H | 101089563 |
| *Bos taurus* | NCBITaxon:9913 | FA2H | 516891 |
| *Macaca mulatta* | NCBITaxon:9544 | FA2H | 710403 |

Invertebrate and fungal orthologs sit outside the vertebrate set: *Drosophila melanogaster* dfa2h and yeast FAH1/SCS7.

**Breed.** <i class="fa-solid fa-circle-xmark"></i> No breed-associated FA2H variant exists, so there are no VBO identifiers to report.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None. OMIA has no FA2H entry. No naturally occurring FA2H disease has been described in companion animals, livestock or wildlife. FAHN has no veterinary counterpart and no veterinary importance. All animal models are engineered.

**Comparative pathology.** The mouse reproduces the lipid biochemistry, the late myelin failure and the sebaceous and hair phenotype. It differs in timing (18 months in mouse against age 4 in humans, relative to lifespan) and does not reproduce the cognitive, dystonic or pallidal iron components. The *Drosophila* model adds motor impairment, flying disability, shortened lifespan and altered mitochondrial dynamics and autophagy, and is rescued by human FA2H, demonstrating functional conservation across roughly 700 million years.

**Transmission.** Not applicable. FAHN is non-infectious with no zoonotic potential and no cross-species susceptibility.

### 15. Model organisms

| Model | Type | Phenotype recapitulation | Limitations |
|---|---|---|---|
| Constitutive Fa2h-/- ([PMID: 18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/), [PMID: 21491498](https://pubmed.ncbi.nlm.nih.gov/21491498/)) | mammalian, in vivo | complete absence of 2-OH sphingolipids with compensatory non-hydroxy GalCer; normal myelination and g-ratios to 5 months; demyelination, axonal loss and enlarged axons at 12 months; spinal cord and sciatic degeneration at 18 months; cerebellar dysfunction from 7 months, spatial learning deficits from 4 months | late onset relative to human childhood onset; no reported dystonia or pallidal iron |
| Fa2h flox/flox; Cnp1-Cre ([PMID: 21491498](https://pubmed.ncbi.nlm.nih.gov/21491498/)) | conditional, oligodendrocyte and Schwann cell | reproduces the cerebellar deficit, establishing cell autonomy | restricted to myelinating glia by design |
| Fa2h-/- ; Cgt-/- ([PMID: 21366909](https://pubmed.ncbi.nlm.nih.gov/21366909/)) | double knockout | compact myelin forms with sphingomyelin predominant; dissects lipid compensation between the hydroxylation and galactosylation branches | not a disease model |
| Skin and hair model ([PMID: 21628453](https://pubmed.ncbi.nlm.nih.gov/21628453/)) | mammalian, in vivo | sebaceous-restricted expression, loss of 2-OH glucosylceramide and type II wax diesters, sebocyte hyperproliferation, cycling alopecia; predicted the human hair sign | extra-neural only |
| *Drosophila* dfa2h null ([PMID: 36589738](https://pubmed.ncbi.nlm.nih.gov/36589738/)) | invertebrate, in vivo | motor impairment, flying disability, shortened lifespan, mitochondrial and autophagy changes; rescued by human FA2H | no myelin, cannot model the central lesion |
| Yeast FAH1/SCS7 ([PMID: 15337768](https://pubmed.ncbi.nlm.nih.gov/15337768/)) | unicellular | enzyme-activity complementation | no tissue context |
| AKOSi010-A p.Gly45Arg/p.His319Arg ([PMID: 35843022](https://pubmed.ncbi.nlm.nih.gov/35843022/)) | human iPSC | patient genotype, pluripotent, normal karyotype | requires differentiation to be informative |
| AKOSi011-A and AKOSi012-A ([PMID: 37573804](https://pubmed.ncbi.nlm.nih.gov/37573804/)) | human iPSC | two further patient genotypes | as above |
| hiPSC neuron-oligodendrocyte coculture ([PMID: 40862740](https://pubmed.ncbi.nlm.nih.gov/40862740/)) | human in vitro | reduced myelination, shortened internodes, disrupted nodes of Ranvier, autophagy block | in vitro myelination differs from in vivo |
| D6P2T schwannoma ([PMID: 19171550](https://pubmed.ncbi.nlm.nih.gov/19171550/), [PMID: 17901466](https://pubmed.ncbi.nlm.nih.gov/17901466/)) | immortalised cell line | selective depletion of 2-OH species on FA2H silencing; cell cycle exit blocked | transformed line |
| Neuro2a ([PMID: 28467360](https://pubmed.ncbi.nlm.nih.gov/28467360/)) | immortalised cell line | FA2H expression pharmacology | neuronal, not oligodendroglial |

<i class="fa-solid fa-circle-question"></i> **Not available:** no zebrafish fa2h mutant, no rat model, no humanised mouse, no conditional knock-in of a specific patient missense variant, and no brain organoid model.

**Resources.** MGI (Fa2h, MGI:1923024), RGD, ZFIN, FlyBase, SGD, Cellosaurus and hPSCreg for the iPSC lines, IMSR, EMMA and MMRRC for mouse strain availability.

---

## Evidence base

| PMID | What it establishes | Relation to findings |
|---|---|---|
| [18815260](https://pubmed.ncbi.nlm.nih.gov/18815260/) | Fa2h-/- mice form normal myelin and lose it late | Supports F7, the central mechanism; the direct evidence that GO:0032286 lacks |
| [21491498](https://pubmed.ncbi.nlm.nih.gov/21491498/) | Independent Fa2h-/- line, CNS-predominant demyelination at 12 months; Cnp1-Cre conditional | Supports F7 and cell autonomy |
| [31135052](https://pubmed.ncbi.nlm.nih.gov/31135052/) | 19-patient cohort: natural history, WHAT MRI acronym, hair sign | Supports F2, F5, F9, F10 |
| [27316240](https://pubmed.ncbi.nlm.nih.gov/27316240/) | UPD16 in 4 of 4 non-consanguineous families | Supports F6 and F9 |
| [31837835](https://pubmed.ncbi.nlm.nih.gov/31837835/) | p.Val149Leu 60-80%, p.His260Gln almost 0%; no severity relationship | Supports F3 (PM1 at H260) and F4 |
| [24359114](https://pubmed.ncbi.nlm.nih.gov/24359114/) | p.L130F and p.L77R reduce activity; SPG35 second most common AR-HSP in China | Supports F3 (missing PS3) and F1 |
| [29423566](https://pubmed.ncbi.nlm.nih.gov/29423566/) | Three SPG35 patients without white matter lesions; 3D modelling of mutations | Challenges the radiological definition; supports F4 and F9 |
| [38306901](https://pubmed.ncbi.nlm.nih.gov/38306901/) | Homozygous exon 1 deletion, PBMC lipidomics, 102 altered metabolites | Supports F6; the biomarker claim challenged by F8 |
| [21628453](https://pubmed.ncbi.nlm.nih.gov/21628453/) | Sebaceous-restricted FA2H expression and the hair phenotype in mouse | Supports F10 and the extra-neural branch |
| [21592092](https://pubmed.ncbi.nlm.nih.gov/21592092/) | Italian consanguineous family, FA2H spectrum as one continuum | Supports the nosology conclusion and the iron caveat |
| [37410270](https://pubmed.ncbi.nlm.nih.gov/37410270/) | FAHN without iron on imaging | Challenges iron as a diagnostic requirement |
| [20853438](https://pubmed.ncbi.nlm.nih.gov/20853438/) | FA2H implicated in NBIA | Establishes one of the three historical labels |
| [20104589](https://pubmed.ncbi.nlm.nih.gov/20104589/) | FA2H causes complicated HSP; reduced enzyme activity | Establishes SPG35 and the loss-of-function mechanism |
| [15337768](https://pubmed.ncbi.nlm.nih.gov/15337768/) | FA2H is the human homologue of yeast FAH1; iron-binding histidine motif | Supports F3 and F12 |
| [28467360](https://pubmed.ncbi.nlm.nih.gov/28467360/) | Nimodipine raises FA2H mRNA and protein | The only published FA2H-raising agent, F11 |
| [29438993](https://pubmed.ncbi.nlm.nih.gov/29438993/) | PGRMC1 regulates FA2H; AG-205 lowers hydroxylated ceramide | Candidate modifier and drug target, F11 |
| [40862740](https://pubmed.ncbi.nlm.nih.gov/40862740/) | Patient hiPSC coculture: reduced myelination, nodal disruption, autophagy block | Human evidence for the proteostasis branch |
| [36589738](https://pubmed.ncbi.nlm.nih.gov/36589738/) | *Drosophila* dfa2h null, rescued by human FA2H | Cross-species conservation, F12 |
| [33215680](https://pubmed.ncbi.nlm.nih.gov/33215680/) | Opalin accumulates 6-fold with unchanged gene expression | Links the lipid defect to myelin protein turnover |
| [35445918](https://pubmed.ncbi.nlm.nih.gov/35445918/) | Cadm4, Mpp6, band 4.1G rise at 17 but not 4-6 months | Age-dependent membrane skeletal change |
| [24139861](https://pubmed.ncbi.nlm.nih.gov/24139861/) | 2-OH ceramide is more potently pro-apoptotic than non-hydroxy ceramide | Supports the signalling branch |
| [19171550](https://pubmed.ncbi.nlm.nih.gov/19171550/) | FA2H silencing selectively depletes 2-OH species, blocks cell cycle exit | In vitro specificity of the lesion |
| [21802498](https://pubmed.ncbi.nlm.nih.gov/21802498/) | Hydroxylated/non-hydroxylated sulfatide ratio reverses at the grey-white border | Human tissue evidence for step 4 |
| [10388759](https://pubmed.ncbi.nlm.nih.gov/10388759/) | HFA species form more stable divalent-cation complexes than NFA species | Biophysical support for step 4 |
| [21366909](https://pubmed.ncbi.nlm.nih.gov/21366909/) | Fa2h-/-/Cgt-/- forms compact myelin with sphingomyelin predominant | Constrains the compensation model |
| [16998236](https://pubmed.ncbi.nlm.nih.gov/16998236/) | 2-OH galactolipids rise 6- to 8-fold during postnatal myelination | Developmental timing of the substrate |
| [17901466](https://pubmed.ncbi.nlm.nih.gov/17901466/) | 2-OH fatty acids reach 60% of GalCer in rat sciatic nerve by day 60 | Quantifies the PNS lipid pool |
| [41798181](https://pubmed.ncbi.nlm.nih.gov/41798181/) | Eight Indian patients, pyramidal and callosal involvement throughout, iron in 4 of 8 | Frequency source for section 3 and the iron caveat |
| [38275596](https://pubmed.ncbi.nlm.nih.gov/38275596/) | Novel c.75C>G p.Cys25Trp in the cytochrome b5 domain, trio exome | Variant spectrum and diagnostic route |
| [37573804](https://pubmed.ncbi.nlm.nih.gov/37573804/), [35843022](https://pubmed.ncbi.nlm.nih.gov/35843022/) | Patient hiPSC lines AKOSi010-A, AKOSi011-A, AKOSi012-A | Model systems for F3 and section 15 |
| [40797390](https://pubmed.ncbi.nlm.nih.gov/40797390/) | Symptomatic HSP management framework | Treatment standard of care, F11 |
| [30446360](https://pubmed.ncbi.nlm.nih.gov/30446360/) | Czech patient, homozygous c.130C>T p.P44S, age 30 | Longest reported follow-up |
| [15863841](https://pubmed.ncbi.nlm.nih.gov/15863841/) | GC-MS method for in vitro FA2H activity | The assay that generates PS3 evidence |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No primary patient data.** This analysis used public databases and published case series. The largest in-depth cohort available anywhere is 19 patients, so all frequency estimates carry wide and mostly unquantifiable uncertainty.

<i class="fa-solid fa-triangle-exclamation"></i> **Phenotype frequencies are synthesised, not measured.** HPO carries no frequency modifiers for either FAHN entry, so the percentages in section 3 come from small cohorts and should be treated as approximate.

<i class="fa-solid fa-triangle-exclamation"></i> **The epidemiological estimate depends on ClinVar classification quality**, which this same analysis shows is incomplete. It assumes Hardy-Weinberg equilibrium, no founder structure and no undiagnosed burden, and it is sensitive to one probably artefactual allele that accounts for roughly half of q.

<i class="fa-solid fa-triangle-exclamation"></i> **The differential-diagnosis ranking depends on HPO annotation depth**, which varies from 17 to 57 terms across the compared diseases. Jaccard penalises unequal annotation size; the overlap coefficient reorders the top slightly without changing the conclusion.

<i class="fa-solid fa-triangle-exclamation"></i> **Domain-level statistics are underpowered.** With 8 benign or likely benign missense variants in the whole gene, the cytochrome b5 Fisher test (7 P/LP vs 0 B/LB, p = 0.150) cannot reach significance even if the effect is real. The negative domain results constrain nothing about biology; they record that ClinVar does not yet contain enough benign calls to test it.

<i class="fa-solid fa-triangle-exclamation"></i> **Mechanistic steps 4 and 7 are partly inferred.** Membrane biophysics in intact human myelin and the human axon-degeneration step have not been directly demonstrated.

<i class="fa-solid fa-circle-question"></i> **Genuinely empty sections**, recorded as absence rather than failure to search: modifier genes, epigenetic signatures, environmental and lifestyle factors, infectious agents, gene-environment interactions, protective factors, genetic anticipation, germline mosaicism, founder effects, formal QoL instrument data, survival and mortality statistics, VBO breed identifiers, and OMIA natural disease.

---

## Proposed follow-up experiments and actions

1. <i class="fa-solid fa-dna"></i> **Reclassify the catalytic histidine variants.** Apply ACMG PM1 to the twelve-residue metal-coordinating set and deposit the published enzyme-activity data for p.Val149Leu, p.His260Gln, p.Leu130Phe and p.Leu77Arg in ClinVar as PS3 evidence. Achievable now, and it converts eight VUS into actionable calls in a gene where VUS outnumber pathogenic missense 132 to 24.
2. <i class="fa-solid fa-database"></i> **Merge the two MONDO entries**, or at minimum propagate the union of 57 HPO terms to both with frequency and onset modifiers taken from the published cohorts.
3. <i class="fa-solid fa-flask"></i> **Test nimodipine in patient iPSC-derived oligodendrocytes** (AKOSi010-A, AKOSi011-A, AKOSi012-A), measuring 2-hydroxy sphingolipid species by GC-MS or LC-MS as the readout. The cheapest testable therapeutic hypothesis in the disease, using an approved drug with a paediatric safety profile.
4. <i class="fa-solid fa-vial"></i> **Replace the PBMC biomarker with plasma sphingolipid or sebum lipid profiling**, compartments fed by or containing FA2H-expressing cells. Sebum is sampled non-invasively and the Fa2h-null mouse shows it is directly altered.
5. <i class="fa-solid fa-chart-line"></i> **Publish survival and disability trajectories from the TIRCON registry** (NCT05522374). The low interindividual variability means a modest number of patients would produce a usable historical-control curve.
6. <i class="fa-solid fa-dna"></i> **Develop AAV gene replacement targeting oligodendrocytes**, following the SPG50 MELPIDA precedent. The maintenance mechanism means presymptomatic or early-symptomatic delivery acts on structurally intact myelin.
7. <i class="fa-solid fa-magnifying-glass"></i> **Make UPD16 testing standard** in every non-consanguineous homozygous FA2H proband before recurrence risk is quoted, using a SNP array or microsatellite panel rather than a non-SNP microarray.
8. <i class="fa-solid fa-book-open"></i> **Update GO:0032286** from IBA to IMP for FA2H using the 2008 mouse evidence, and add the corresponding experimental codes to GO:0044857 and GO:0006682.
9. <i class="fa-solid fa-flask"></i> **Build a conditional knock-in mouse carrying a patient missense allele with partial residual activity** (for example the p.Val149Leu equivalent) to test directly whether the absence of a genotype-severity relationship reflects a threshold effect, which no current model addresses.


## Artifacts

- [OpenScientist final report](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Fatty_Acid_Hydroxylase-Associated_Neurodegeneration-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 33 |
| On topic | 19 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:33215680` (4 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 117 |
| Resolved | 108 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 8 |
| Terms whose name was checked | 69 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 40 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000648` (3 mentions) - the report calls it "laboratory/imaging"; HP calls it **Optic atrophy**
- `HP:0001260` (3 mentions) - the report calls it "symptom"; HP calls it **Dysarthria**
- `HP:0001268` (3 mentions) - the report calls it "behavioral/cognitive"; HP calls it **Mental deterioration**
- `HP:0001272` (3 mentions) - the report calls it "imaging"; HP calls it **Cerebellar atrophy**
- `HP:0002505` (3 mentions) - the report calls it "physical manifestation"; HP calls it **Loss of ambulation**
- `HP:0002478` (2 mentions) - the report calls it "clinical sign"; HP calls it **Progressive spastic quadriplegia**
- `HP:0002015` (2 mentions) - the report calls it "symptom"; HP calls it **Dysphagia**
- `HP:0000605` (2 mentions) - the report calls it "clinical sign"; HP calls it **Supranuclear gaze palsy**
- `HP:0007302` (2 mentions) - the report calls it "behavioral change"; HP calls it **Bipolar affective disorder**
- `HP:0000716` (3 mentions) - the report calls it "behavioral change"; HP calls it **Depression**
- `HP:0009830` (3 mentions) - the report calls it "laboratory abnormality"; HP calls it **Peripheral neuropathy**
- `HP:0006827` (2 mentions) - the report calls it "imaging"; HP calls it **Atrophy of the spinal cord**
- `HP:0001250` (2 mentions) - the report calls it "clinical sign"; HP calls it **Seizure**
- `HP:0001249` (2 mentions) - the report calls it "behavioral/cognitive"; HP calls it **Intellectual disability**
- `HP:0006978` (2 mentions) - the report calls it "imaging"; HP calls it **Dysmyelinating leukodystrophy**
- `HP:0002518` (2 mentions) - the report calls it "imaging"; HP calls it **Abnormal periventricular white matter morphology**
- `HP:0000020` (2 mentions) - the report calls it "symptom"; HP calls it **Urinary incontinence**
- `HP:0001285` (2 mentions) - the report calls it "clinical sign"; HP calls it **Spastic tetraparesis**
- `HP:0011448` (2 mentions) - the report calls it "clinical sign"; HP calls it **Ankle clonus**
- `HP:0000639` (2 mentions) - the report calls it "clinical sign"; HP calls it **Nystagmus**
- `HP:0000544` (2 mentions) - the report calls it "clinical sign"; HP calls it **External ophthalmoplegia**
- `HP:0001310` (2 mentions) - the report calls it "clinical sign"; HP calls it **Dysmetria**
- `HP:0002075` (2 mentions) - the report calls it "clinical sign"; HP calls it **Dysdiadochokinesis**
- `HP:0001251` (2 mentions) - the report calls it "clinical sign"; HP calls it **Ataxia**
- `HP:0001288` (2 mentions) - the report calls it "clinical sign"; HP calls it **Gait disturbance**
- `HP:0001347` (2 mentions) - the report calls it "clinical sign"; HP calls it **Hyperreflexia**
- `HP:0003621` (3 mentions) - the report calls it "onset modifier"; HP calls it **Juvenile onset**
- `GO:0032286` (5 mentions) - the report calls it "myelin that forms normally and then fails to be maintained"; GO calls it **central nervous system myelin maintenance**
- `GO:0044857` (4 mentions) - the report calls it "loss of interlamellar hydrogen bonding and reduced membrane raft order in the sheath"; GO calls it **plasma membrane raft organization**
- `GO:0006682` (4 mentions) - the report calls it "absence of 2-hydroxy galactosylceramide and 2-hydroxy sulfatide from myelin"; GO calls it **galactosylceramide biosynthetic process**
- `CL:0000128` (3 mentions) - the report calls it "Oligodendrocyte", "primary"; CL calls it **oligodendrocyte**
- `HP:0002078` (1 mention) - the report calls it "clinical sign"; HP calls it **Truncal ataxia**
- `HP:0002454` (1 mention) - the report calls it "imaging"; HP calls it **Eye of the tiger anomaly of globus pallidus**
- `HP:0002213` (1 mention) - the report calls it "physical manifestation"; HP calls it **Fine hair**
- `HP:0100678` (1 mention) - the report calls it "physical manifestation"; HP calls it **Premature skin wrinkling**
- `CL:0000540` (1 mention) - the report calls it "secondary axonal degeneration"; CL calls it **neuron**
- `CL:0000129` (1 mention) - the report calls it "presumed secondary, unquantified"; CL calls it **microglial cell**
- `NCIT:C61741` (1 mention) - the report calls it "Baclofen, oral or intrathecal"; NCIT calls it **Edetate Disodium**
- `NCIT:C581` (1 mention) - the report calls it "Botulinum toxin"; NCIT calls it **Therapeutic Insulin**
- `NCIT:C1278` (1 mention) - the report calls it "Levodopa trial"; NCIT calls it **Venlafaxine**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0000320` (obsolete megasporocyte) (1 mention) - replaced by `PO:0000431`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003487` (3 mentions) - the report calls it "clinical sign"; HP calls it **Babinski sign**
- `HP:0000007` (3 mentions) - the report calls it "inheritance"; HP calls it **Autosomal recessive inheritance**
- `UBERON:0000941` (1 mention) - the report calls it "Optic nerve"; UBERON calls it **cranial nerve II**, and lists "optic nerve" among its other names
- `UBERON:0001323` (1 mention) - the report calls it "Peripheral nerve"; UBERON calls it **tibial nerve**
- `UBERON:0001820` (1 mention) - the report calls it "Sebaceous gland"; UBERON calls it **sweat gland**
- `NCIT:C29502` (1 mention) - the report calls it "Tizanidine"; NCIT calls it **Tolazamide**
- `NCIT:C264` (1 mention) - the report calls it "Antiepileptic therapy"; NCIT calls it **Anticonvulsant Agent**, and lists "antiepileptic" among its other names
- `NCIT:C15415` (1 mention) - the report calls it "Physical therapy"; NCIT calls it **Hyperthermia Treatment**, and lists "Hyperthermia Therapy" among its other names
- `NCIT:C15316` (1 mention) - the report calls it "Occupational therapy"; NCIT calls it **Relaxation Therapy**
- `NCIT:C15451` (1 mention) - the report calls it "Speech and language therapy"; NCIT calls it **Prior Anthracycline Therapy**
- `NCIT:C15345` (1 mention) - the report calls it "Gastrostomy"; NCIT calls it **Ureterostomy**
- `NCIT:C15329` (1 mention) - the report calls it "Orthopaedic surgery"; NCIT calls it **Surgical Procedure**, and lists "SURGERY" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:329308` - called "FAHN", "Orphanet"
- `CL:0000128` - called "Oligodendrocyte", "primary"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Orphanet`, `UMLS`, `GARD`, `NANDO`, `OMIM`, `ORPHA`, `MGI`.