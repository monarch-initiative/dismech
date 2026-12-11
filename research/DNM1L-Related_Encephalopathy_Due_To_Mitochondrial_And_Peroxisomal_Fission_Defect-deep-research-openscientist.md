---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T09:09:18.914115'
end_time: '2026-12-07T10:04:24.173024'
duration_seconds: 3305.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DNM1L-Related Encephalopathy Due To Mitochondrial And Peroxisomal
    Fission Defect
  mondo_id: MONDO:0013726
  category: Mendelian
  causal_genes: DNM1L
  omim_id: OMIM:614388
  synonyms: DNM1L-associated encephalopathy due to peroxisomal and mitochondrial fission
    defect; lethal encephalopathy due to mitochondrial and peroxisomal fission defect
provider_config:
  timeout: 6900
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
    timeout: 6900
provider_instance_url: https://www.openscientist.io
provider_job_id: cf72f854-f52c-4669-8321-46bc5f6d8985
provider_job_url: https://www.openscientist.io/job/cf72f854-f52c-4669-8321-46bc5f6d8985
run_metadata:
  job_id: cf72f854-f52c-4669-8321-46bc5f6d8985
citation_count: 32
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 37
  on_topic: 25
  validator_version: 0.8.0
term_validation:
  total_terms: 211
  verified: 205
  not_found: 1
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.005
  labels_checked: 50
  labels_matching: 30
  labels_mismatched: 17
  mislabelled_terms:
  - term_id: MONDO:0013726
    reported_labels:
    - MONDO
    ontology_label: encephalopathy, lethal, due to defective mitochondrial peroxisomal
      fission 1
  - term_id: HP:0002529
    reported_labels:
    - Sustained status epilepticus **leads to** excitotoxic neuronal loss
    - Neuronal loss in central nervous system
    ontology_label: Neuronal loss in central nervous system
  - term_id: DOID:0070347
    reported_labels:
    - Disease Ontology
    ontology_label: encephalopathy due to defective mitochondrial and peroxisomal
      fission 1
  - term_id: HP:0000648
    reported_labels:
    - Frequent, Orphanet
    ontology_label: Optic atrophy
  - term_id: HP:0000639
    reported_labels:
    - Frequent
    ontology_label: Nystagmus
  - term_id: HP:0000486
    reported_labels:
    - Occasional
    ontology_label: Strabismus
  - term_id: HP:0010553
    reported_labels:
    - Occasional
    ontology_label: Oculogyric crisis
  - term_id: HP:0003202
    reported_labels:
    - Occasional
    ontology_label: Skeletal muscle atrophy
  - term_id: HP:0002650
    reported_labels:
    - Occasional
    ontology_label: Scoliosis
  - term_id: HP:0012707
    reported_labels:
    - Frequent
    ontology_label: Elevated brain lactate level by MRS
  - term_id: HP:0012103
    reported_labels:
    - Very frequent 99-80%, the only term in that class
    ontology_label: Abnormality of the mitochondrion
  - term_id: HP:0012569
    reported_labels:
    - Occasional
    ontology_label: Delayed menarche
  - term_id: HP:0002381
    reported_labels:
    - Occasional
    ontology_label: Aphasia
  - term_id: HP:0001288
    reported_labels:
    - Occasional
    ontology_label: Gait disturbance
  - term_id: HP:0410263
    reported_labels:
    - Frequent
    ontology_label: Brain imaging abnormality
  - term_id: GO:0048471
    reported_labels:
    - where clustered nucleoids accumulate
    ontology_label: perinuclear region of cytoplasm
  - term_id: HP:0000006
    reported_labels:
    - de novo missense, the large majority
    ontology_label: Autosomal dominant inheritance
  labels_variant: 3
  unresolved_terms:
  - CHEBI:28342
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 25
artifact_sources:
  openscientist_artifacts_zip: 25
artifacts:
- filename: final_report.html
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_10.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_10.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_10.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_10.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 10
- filename: provenance_plot_11.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_11.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_11.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_11.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 11
- filename: provenance_plot_2.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_9.json
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_9.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
- filename: provenance_plot_9.png
  path: DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_9.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 9
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DNM1L-Related Encephalopathy Due To Mitochondrial And Peroxisomal Fission Defect
- **MONDO ID:** MONDO:0013726 (if available)
- **Causal gene(s):** DNM1L
- **OMIM:** OMIM:614388
- **Synonyms:** DNM1L-associated encephalopathy due to peroxisomal and mitochondrial fission defect; lethal encephalopathy due to mitochondrial and peroxisomal fission defect
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DNM1L-Related Encephalopathy Due To Mitochondrial And Peroxisomal Fission Defect** covering all of the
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

# DNM1L-related encephalopathy due to mitochondrial and peroxisomal fission defect (EMPF1)

**MONDO:0013726 | OMIM:614388 | ORPHA:330050 | causal gene DNM1L (HGNC:2973)**

A disease knowledge-base report built from five iterations of computational analysis over ClinVar, gnomAD, HPO, Orphanet, UniProt, the RCSB Protein Data Bank, Ensembl and the Human Protein Atlas, combined with 56 papers from PubMed.

---

## Summary

The causal gene is **DNM1L**, at 12p11.21, which encodes dynamin-related protein 1 (DRP1, UniProt O00429, EC 3.6.5.5), the large GTPase that severs both mitochondria and peroxisomes. Most patients carry a de novo heterozygous missense variant. That variant produces a subunit that still folds, still oligomerises through its stalk, and still reaches the outer mitochondrial membrane, but cannot complete the GTP-driven constriction cycle. Incorporated into the DRP1 helix, it poisons the wild-type copies. Mitochondria and peroxisomes stay as continuous, unsevered tubules.

Four quantitative results from this investigation define the disease. First, the pathogenic burden concentrates on the GTP pocket: of ClinVar missense variants falling in the 23 residues of the G1-G5 nucleotide-binding motifs, 9 of 15 (60.0%) are pathogenic or likely pathogenic, against 5 of 119 (4.2%) elsewhere in the GTPase domain, Fisher exact OR = 34.20, exact conditional 95% CI 7.22 to 168, p = 2.746e-07. Second, the dominant disease allele is a poison and not a null: gnomAD missense Z = 5.78 (observed 485 of 888.8 expected) exceeds the loss-of-function constraint (LOEUF 0.475, LoF obs/exp 0.356), so missense is purged from the population harder than truncation. Third, the peroxisomal half of the disease name does not appear in blood: pooling curated HPO assessments, mitochondrial markers were abnormal in 10 of 18 (55.6%) and peroxisomal markers in 1 of 10 (10.0%), Fisher OR = 11.25, p = 0.0407. Fourth, brain selectivity has no expression explanation, since DNM1L is detected in all tissues with low brain-region specificity.

Prognosis is poor. In the largest published cohort (n = 18), epilepsy occurred in 88.9%, super-refractory status epilepticus in 72.2%, and 83.3% reached modified Rankin 4 or worse. No disease-modifying therapy exists, and every pharmacological agent developed against DRP1 to date is an inhibitor of fission, the wrong direction for a disease of insufficient fission. The mechanism established here points at allele-selective silencing of the mutant transcript as the intervention that fits the lesion, supported by the fact that heterozygous *Dnm1l* knockout mice are phenotypically normal.

{{figure:plot_9.png|caption=Consolidated summary of the quantitative evidence. Panel A: gnomAD missense Z for DNM1L against eight comparator genes of the fission and fusion machinery. Panel B: the G1-G5 motif hotspot. Panel C: percentage of pathogenic or likely pathogenic missense by DRP1 domain. Panel D: clinical burden in the 18-patient cohort with Wilson 95% confidence intervals.}}

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: pathogenic missense clusters in the GTPase and middle domains of DRP1

All 950 ClinVar records for DNM1L were downloaded through NCBI E-utilities, of which 334 were unique missense variants mappable to a DRP1 domain on NP_036192.2 (736 aa). The classification counts by domain are tabulated below.

| Domain (residues) | P/LP | VUS | B/LB | Conflicting | % P/LP of classified |
|---|---|---|---|---|---|
| GTPase (1-320) | 14 | 120 | 0 | 4 | 10.1 |
| Middle, stalk (321-490) | 18 | 48 | 1 | 1 | 26.5 |
| Variable B-insert (491-600) | 1 | 59 | 1 | 2 | 1.6 |
| GED (601-736) | 3 | 59 | 0 | 1 | 4.8 |

Combining GTPase with middle and comparing against B-insert with GED gives Fisher exact OR = 5.61, exact conditional 95% CI 1.91 to 22.3, p = 2.34e-04, Cramer's V = 0.196, n = 332. The middle domain carries the highest pathogenic density at 26.5% of classified missense. No benign or likely benign missense variant is recorded anywhere in the GTPase domain.

The GTPase domain hydrolyses GTP and the middle domain mediates self-assembly into helical oligomers. Missense in these two regions produces an assembly-competent but function-dead subunit. The variable B-insert is a flexible regulatory loop whose substitutions are tolerated, which is why it carries almost no pathogenic variants. For variant interpretation this supports applying PM1 to missense in residues 1-490 and withholding it in residues 491-600.

{{figure:plot_1.png|caption=ClinVar DNM1L missense variants mapped onto DRP1 domains. Pathogenic and likely pathogenic variants concentrate in the GTPase and middle (stalk) domains and are nearly absent from the variable B-insert.}}

### <i class="fa-solid fa-chart-column"></i> Finding 2: gnomAD constraint separates dominant negative from haploinsufficiency

gnomAD constraint for DNM1L (ENSG00000087470, MANE NM_012062 / ENST00000549701): missense Z = 5.7767 (observed 485, expected 888.81, obs/exp 0.546), pLI = 0.9944, LoF obs/exp = 0.3555 (33 observed, 92.83 expected), LOEUF = 0.4753, lof_z = 5.268, synonymous Z = 0.7163 as internal control (near zero, as expected).

Benchmarked against the rest of the fission and fusion machinery, DNM1L is the most missense-constrained member by a wide margin:

| Gene | Missense Z | Role |
|---|---|---|
| DNM1L | 5.78 | fission GTPase |
| DNM1 | 6.79 | paralogous presynaptic dynamin |
| MFN2 | 3.14 | outer membrane fusion |
| OPA1 | 2.55 | inner membrane fusion |
| MIEF1 (MiD51) | 1.26 | DRP1 adaptor |
| MIEF2 (MiD49) | 0.94 | DRP1 adaptor |
| MFF | 0.42 | DRP1 adaptor |
| PEX11B | 0.35 | peroxisome elongation |
| FIS1 | -0.22 | DRP1 adaptor |

Missense substitutions in DRP1 are removed from the population far more efficiently than DRP1 truncations. Thirty-three heterozygous loss-of-function alleles are present in gnomAD, so simple haploinsufficiency is largely survivable and non-penetrant for EMPF1. The severe dominant phenotype requires a missense allele that still assembles into the DRP1 helix and poisons it. The adaptors that recruit DRP1 are essentially unconstrained for missense, which places the disease bottleneck on DRP1 itself. Clinically this predicts that a heterozygous truncating DNM1L variant should not be reported as causing EMPF1 unless it is biallelic, which matches the two reported recessive cases with a frameshift in trans with a missense change.

{{figure:plot_2.png|caption=gnomAD missense constraint for DNM1L against other mitochondrial and peroxisomal fission and fusion genes. The dashed line marks the conventional constrained threshold at Z = 3.09.}}

### <i class="fa-solid fa-brain"></i> Finding 3: two clinical tiers, neonatal lethal and later-onset super-refractory status epilepticus

In the largest single-centre cohort (18 children, 10 male and 8 female, median onset 3.5 years, [PMID: 42687971](https://pubmed.ncbi.nlm.nih.gov/42687971/)): epilepsy 88.9% (16/18, Wilson 95% CI 0.67 to 0.97), super-refractory status epilepticus 72.2% (13/18, CI 0.49 to 0.88), dystonia 66.7% (12/18, CI 0.44 to 0.84), modified Rankin 4 or worse 83.3% (15/18, CI 0.61 to 0.94), abnormal MRI and abnormal EEG each about 90% (16/18). In the pooled 81-patient analysis ([PMID: 42381493](https://pubmed.ncbi.nlm.nih.gov/42381493/)) 74.1% of variants were de novo and p.Arg403Cys alone accounted for 28.4% of cases.

The neonatal tier is defined by the index case ([PMID: 17460227](https://pubmed.ncbi.nlm.nih.gov/17460227/)): a newborn girl with microcephaly, abnormal brain development, optic atrophy and hypoplasia, persistent lactic acidemia and mildly elevated plasma very-long-chain fatty acids, who died in infancy. At the opposite extreme, a woman with p.Thr59Asn reached adulthood as the oldest reported patient ([PMID: 36212643](https://pubmed.ncbi.nlm.nih.gov/36212643/)), and a 27-year-old woman with the GED variant p.Tyr691Cys had static encephalopathy ([PMID: 30850373](https://pubmed.ncbi.nlm.nih.gov/30850373/)).

The later tier is stereotyped. Previously healthy or mildly delayed children aged 3 to 13 years develop focal status epilepticus, often after a febrile or infectious prodrome such as cough or tonsillitis, refractory to multiple antiseizure drugs, sedation, ketogenic diet, steroids, hemispherectomy and vagus nerve stimulation, followed by rapid progressive cortical atrophy ([PMIDs 27145208](https://pubmed.ncbi.nlm.nih.gov/27145208/), [30939602](https://pubmed.ncbi.nlm.nih.gov/30939602/), [29877124](https://pubmed.ncbi.nlm.nih.gov/29877124/), [30767894](https://pubmed.ncbi.nlm.nih.gov/30767894/), [33902225](https://pubmed.ncbi.nlm.nih.gov/33902225/)).

Residual DRP1 fission activity sets the tier. Variants that abolish fission almost completely present as congenital microcephaly with lethal neonatal encephalopathy. Partial dominant-negative alleles such as p.Arg403Cys allow normal early development and then decompensate under febrile or metabolic stress, producing a hemiconvulsion-hemiplegia-epilepsy picture. The disease mimics Rasmussen encephalitis, autoimmune encephalitis and primary mitochondrial disease, so a child with new super-refractory focal status epilepticus and no immune markers should have rapid trio exome or genome sequencing with DNM1L covered.

{{figure:plot_3.png|caption=Phenotype frequencies in the 18-patient DNM1L cohort with Wilson 95% confidence intervals and the matching HPO terms.}}

### <i class="fa-solid fa-microscope"></i> Finding 4: the cellular phenotype is hyperfused mitochondria with proton leak and elongated peroxisomes

Patient-derived fibroblasts carrying EMPF1 DNM1L missense alleles show elongated mitochondria with no detectable fission, lower respiratory coupling efficiency, increased proton leak, upregulated glycolysis, aberrant cristae and hyperpolarised membrane potential. Peroxisomes are severely elongated, and respiration falls when cells are forced to rely on fatty acid oxidation. Metabolomics shows impaired methionine cycle and reduced pyrimidine nucleotide synthesis ([PMID: 36763487](https://pubmed.ncbi.nlm.nih.gov/36763487/)).

A p.Asp146Asn GTPase-domain allele produces hyperfused balloon-like giant mitochondria that phenocopy the classic experimental dominant-negative DRP1-K38A, with impaired turnover of the hyperfused network and altered peroxisome shape ([PMID: 31868880](https://pubmed.ncbi.nlm.nih.gov/31868880/)). The p.Thr59Asn GTPase allele reduces DRP1 protein on Western blot, attributed to degradation of DRP1 complexes ([PMID: 36212643](https://pubmed.ncbi.nlm.nih.gov/36212643/)). An intronic allele c.1994+3T>G causes intron retention and an aberrant DRP1 that forms aggregates; co-expression with wild-type DRP1 gave defects of similar magnitude to mutant alone, showing toxicity transferred to the wild-type protein ([PMID: 42777858](https://pubmed.ncbi.nlm.nih.gov/42777858/)). In Drosophila, human wild-type DNM1L rescues Drp1-null lethality but p.Ala395Asp and p.Gly350Arg do not, while p.Glu379Lys rescues and behaves as a non-pathogenic variant ([PMID: 26931468](https://pubmed.ncbi.nlm.nih.gov/26931468/)).

Hyperpolarisation with increased proton leak and reduced coupling efficiency means ATP yield per oxygen falls, which the cell compensates by upregulating glycolysis. The methionine-cycle and pyrimidine-synthesis deficits give candidate metabolite biomarkers that have not been tested in patient plasma or CSF.

### <i class="fa-solid fa-dna"></i> Finding 5: pathogenic residues are buried and ring the nucleotide pocket on the DRP1 crystal structure

Computational structural analysis used the experimental human DRP1 structure PDB 4BEJ (nucleotide-free, four chains, residues 1-705, 540 residues resolved in chain A), with all ClinVar DNM1L missense variants mapped onto it (220 variants: 33 P/LP, 186 VUS, 1 B/LB).

| Measure | P/LP | VUS and B/LB | Test | Effect size |
|---|---|---|---|---|
| CB contact number within 10 A (burial) | median 16 | median 11 | Mann-Whitney U = 4096, one-sided p = 1.334e-03 | rank-biserial r = 0.328 |
| Distance to P-loop centroid, GTPase domain only | median 10.2 A (n = 13) | median 20.6 A (n = 104) | Mann-Whitney one-sided p = 8.0e-04 | rank-biserial r = 0.538 |
| At crystal-contact interface | 4 of 33 | 15 of 187 | Fisher OR = 1.58, 95% CI 0.36 to 5.44, p = 0.498 | <i class="fa-solid fa-circle-xmark"></i> negative |

Two structural routes converge on the same dominant-negative outcome. In the GTPase domain the pathogenic substitutions ring the nucleotide pocket, so the subunit polymerises but cannot hydrolyse GTP or transmit the power stroke, the same lesion as the experimental K38A dominant negative. In the middle and GED regions the pathogenic positions are buried core residues whose substitution destabilises stalk packing, consistent with the reduced oligomerisation measured for p.Arg403Cys and the reduced DRP1 protein seen for p.Thr59Asn.

This gives two computable features for variant triage beyond standard predictors: burial with contact number 14 or more, and for GTPase-domain variants a P-loop distance under 12 A. The null interface result means assigning pathogenicity from crystal-contact proximity in 4BEJ is not justified, and the MID49-bound filament structure is the correct template for testing the assembly-interface hypothesis.

{{figure:plot_4.png|caption=Structural burial and nucleotide-site proximity of pathogenic versus uncertain DNM1L missense variants on the human DRP1 crystal structure PDB 4BEJ.}}

### <i class="fa-solid fa-dna"></i> Finding 6: the hotspot resolves to the 23 residues of the G1-G5 motifs

UniProt O00429 annotates five guanine-nucleotide-binding motifs in the DRP1 dynamin-type G domain: G1 at 32-39, G2 at 58-60, G3 at 146-149, G4 at 215-218 and G5 at 245-248. That is 23 residues, 3.1% of the 736-residue protein.

Mapping the 334 unique ClinVar missense variants onto this annotation: GTPase-domain missense inside G1-G5 are P/LP in 9 of 15 classified as P/LP or VUS (60.0%), while those elsewhere in residues 1-320 are P/LP in 5 of 119 (4.2%). Fisher exact OR = 34.20, exact conditional 95% CI 7.22 to 168, p = 2.746e-07.

Of the six recurrent P/LP codons with two or more ClinVar records, three sit exactly on a G motif: codon 39 (3 records, last residue of G1), codon 59 (2 records, inside G2) and codon 149 (2 records, last residue of G3). The remaining three, codons 362, 363 and 370 (2 records each), lie in the middle domain at the stalk assembly interface. The UniProt binding-site features at 32-40, 215-221 and 246-249 coincide with G1, G4 and G5.

G1 is the P-loop that cradles the beta and gamma phosphates, G3 is the switch II DxxG that positions the catalytic water, and G4 and G5 read the guanine base. A substitution at any of these residues produces a subunit that folds, oligomerises through its stalk and GED, and is recruited to the outer mitochondrial membrane by MFF and MiD49/MiD51, but cannot hydrolyse GTP. **Residues 32-39, 58-60, 146-149, 215-218 and 245-248 meet the ACMG PM1 criterion** as a well-established functional domain with a hotspot of pathogenic variation and no benign variation. A novel missense change at one of these 23 positions in a child with refractory status epilepticus should be treated as likely pathogenic pending functional work.

{{figure:plot_8.png|caption=Enrichment of pathogenic DNM1L missense variants in the five G motifs of the DRP1 GTPase domain. Inside the 23 motif residues, 60.0 percent of classified missense are pathogenic or likely pathogenic, against 4.2 percent elsewhere in the domain.}}

### <i class="fa-solid fa-vial"></i> Finding 7: the biochemistry is mitochondrial and the peroxisomal defect is morphological

The HPO annotation set for OMIM:614388 holds 121 curated annotations across 20 organ-system categories. Nervous system carries 49 of 121 (40.5%), followed by Metabolism and Laboratory abnormality 17, Cardiovascular 8, Eye 7, Musculature 7.

Pooling the curated biochemical assessments:

| Marker class | Terms | Abnormal | Rate | Wilson 95% CI |
|---|---|---|---|---|
| Mitochondrial | increased circulating lactate HP:0002151 4/7, lactic acidosis HP:0003128 2/2, increased CSF lactate HP:0002490 1/3, hyperalaninemia HP:0003348 1/2, increased CSF alanine HP:0500233 1/3, abnormal CSF lactate HP:0030085 1/1 | 10/18 | 55.6% | 0.34 to 0.75 |
| Peroxisomal | elevated hexacosanoic acid HP:0034298 1/2, elevated pristanic acid HP:0034721 0/2, abnormal phytanic acid HP:0010965 0/2, increased VLCFA HP:0033643 0/1, abnormal acylcarnitines HP:0012071 0/3 | 1/10 | 10.0% | 0.02 to 0.40 |

Fisher exact OR = 11.25, exact conditional 95% CI 1.05 to 541, p = 0.0407.

The disease name carries "peroxisomal", but the curated biochemistry does not. Peroxisomal elongation in EMPF1 is a morphological defect of organelle division that leaves beta-oxidation flux largely intact, so VLCFA, phytanic and pristanic acid are usually normal. Only hexacosanoic acid is occasionally mildly raised, matching the index case. The diagnostic consequence is direct: EMPF1 must be found by sequencing or by fibroblast organelle morphology, not by plasma VLCFA screening.

Ranking differential diagnoses by Jaccard overlap of full HPO term sets against EMPF1:

| Condition | Shared terms | Jaccard | Distinguishing feature |
|---|---|---|---|
| Alpers disease, POLG (MTDPS4A) | 18 | 0.118 | Liver failure, especially valproate-triggered |
| Leigh syndrome | 14 | 0.099 | Symmetric brainstem and basal ganglia T2 lesions |
| COXPD39 | 12 | 0.082 | Measurable combined OXPHOS deficiency |
| EMPF2, MFF | 10 | 0.074 | Same pathway at adaptor level, recessive |
| Zellweger spectrum, PEX1 | 14 | 0.064 | Markedly raised VLCFA, craniofacial dysmorphism |
| NBIA5 | 7 | 0.049 | Brain iron on susceptibility-weighted MRI |
| CMT2A2A, MFN2 | 6 | 0.041 | Peripheral neuropathy dominant |
| MELAS | 4 | 0.028 | Stroke-like episodes, maternal inheritance |

POLG-related Alpers disease and Leigh syndrome are the differentials that matter at the bedside, ahead of Zellweger, which despite 111 annotations of its own shares only 14 terms.

{{figure:plot_6.png|caption=Three-panel analysis of the curated EMPF1 phenotype. Left: organ-system burden across 121 HPO annotations. Centre: mitochondrial versus peroxisomal biochemical marker abnormality rates with Wilson confidence intervals. Right: differential-diagnosis neighbours ranked by HPO term overlap.}}

### <i class="fa-solid fa-brain"></i> Finding 8: brain selectivity comes from two neuron-specific jobs of fission

Human Protein Atlas consensus RNA data classify DNM1L as "Detected in all" tissues with "Low region specificity" across brain regions and "Low immune cell specificity". The gene has no brain-enriched expression that could account for a brain-restricted disease. <i class="fa-solid fa-triangle-exclamation"></i> GTEx median expression endpoints returned no rows for DNM1L, MFF, MIEF1, MIEF2 or FIS1 in this session, so the tissue-level quantitative comparison could not be completed and the expression argument rests on the HPA classification alone.

Two fission-dependent processes are instead neuron- and cardiomyocyte-specific.

Fission sets mtDNA nucleoid spacing. Primary cells carrying disease-associated DRP1 and MYH14 mutations show altered nucleoid distribution with enlarged nucleoids clustered near the nucleus ([PMID: 34815439](https://pubmed.ncbi.nlm.nih.gov/34815439/)). Muscle-specific Drp1 knockout mice show severe nucleoid clustering with mosaic deficiency of mitochondrial respiration, immature myofibril assembly and neonatal lethality from dilated cardiomyopathy ([PMID: 25348719](https://pubmed.ncbi.nlm.nih.gov/25348719/)). Nucleoid trafficking that distributes those nucleoids is ATAD3A-dependent and cooperates with fission to determine nucleoid size, number and distribution, which modulates respiratory complex formation ([PMID: 36383603](https://pubmed.ncbi.nlm.nih.gov/36383603/)).

Fission is also required acutely for synaptic plasticity. NMDAR-dependent LTP induction triggers a rapid burst of dendritic mitochondrial fission that requires CaMKII, actin, Drp1 and dynamin 2, and blocking fission impairs mitochondrial matrix Ca2+ elevation, structural LTP in cultured neurons and electrophysiological LTP in hippocampal slices ([PMID: 30318410](https://pubmed.ncbi.nlm.nih.gov/30318410/)).

A ubiquitously expressed gene produces a brain-dominant disease because neurons are the cells that need fission most. Neurons have long processes and must deliver evenly loaded, nucleoid-containing mitochondrial units to distal dendrites and axon terminals. Without fission the network stays continuous, nucleoids clump perinuclearly, and respiratory capacity becomes mosaic along the arbor. Neurons also use fission on a seconds timescale inside plasticity signalling, so a dominant-negative DRP1 removes a step within LTP induction itself. This explains both clinical tiers, and the cardiomyopathy annotations in the HPO set match the muscle-specific Drp1 knockout phenotype for the same nucleoid-distribution reason.

### <i class="fa-solid fa-pills"></i> Finding 9: all existing DRP1 drugs inhibit fission, the wrong direction

Reported treatments in DNM1L patients are supportive and have failed. One patient received antiseizure medications, hemispherectomy, vagus nerve stimulation, ketogenic diet and immunomodulators, yet cerebral atrophy and refractory seizures progressed to death four years after presentation ([PMID: 30767894](https://pubmed.ncbi.nlm.nih.gov/30767894/)). In three R403C patients, seizures responded poorly to multiple antiseizure drugs combined with sedatives, ketogenic diet and methylprednisolone, and one died in the second week after seizure onset ([PMID: 33902225](https://pubmed.ncbi.nlm.nih.gov/33902225/)). A 2026 review states that conventional therapies including antiepileptic drugs and the ketogenic diet have limited efficacy; in a single 7-year-old with p.Leu650Pro, adjunctive 1 Hz repetitive transcranial magnetic stimulation at 90% of resting motor threshold over left M1, started on day 16, was temporally associated with a fall in seizure frequency from about 20 per day ([PMID: 42877153](https://pubmed.ncbi.nlm.nih.gov/42877153/)).

Every pharmacological agent developed against DRP1 is an inhibitor: mdivi-1, the covalent DRP1-C367 compound MIDI which blocks DRP1 recruitment by MFF, MiD49 and MiD51 ([PMID: 36827981](https://pubmed.ncbi.nlm.nih.gov/36827981/)), and the peptide P110-TAT ([PMIDs 24231356](https://pubmed.ncbi.nlm.nih.gov/24231356/), [23813973](https://pubmed.ncbi.nlm.nih.gov/23813973/)). These were designed for diseases of excessive fission such as Huntington disease, LRRK2 Parkinson disease and hereditary spastic paraplegia, where DRP1 inhibition rescues neurite outgrowth and neuronal survival ([PMID: 29726929](https://pubmed.ncbi.nlm.nih.gov/29726929/)).

EMPF1 is a disease of insufficient fission, so DRP1 inhibitors would worsen it and are contraindicated as a therapeutic concept. The rational targets are the opposite: raising the fraction of functional DRP1 in each oligomer. The ketogenic diet, standard for drug-resistant childhood epilepsy, has failed in every reported DNM1L patient, which is mechanistically consistent, since ketone body oxidation requires beta-oxidation and intact mitochondria, and patient fibroblasts lose respiration specifically when forced to rely on fatty acid oxidation.

### <i class="fa-solid fa-scale-balanced"></i> Finding 10: confidence intervals separate the firm results from the imprecise ones

Exact conditional (Cornfield) 95% confidence intervals for the four headline associations:

| Association | Counts | OR | 95% CI | p | n |
|---|---|---|---|---|---|
| G1-G5 motifs vs rest of GTPase domain | 9/15 vs 5/119 | 34.20 | 7.22 to 168 | 2.746e-07 | 134 |
| GTPase + middle vs B-insert + GED | 32/206 vs 4/126 | 5.61 | 1.91 to 22.3 | 2.34e-04 | 332 |
| Mitochondrial vs peroxisomal markers | 10/18 vs 1/10 | 11.25 | 1.05 to 541 | 0.0407 | 28 |
| Crystal interface vs non-interface | 4/33 vs 15/187 | 1.58 | 0.36 to 5.44 | 0.498 | 220 |

The G-motif hotspot is the one result with both a large point estimate and a lower bound far from 1 (7.22), which makes it strong enough to carry an ACMG PM1 call. The domain-level clustering is firm but weaker (lower bound 1.91). The mitochondrial versus peroxisomal biochemistry contrast has a lower bound of 1.05, barely excluding 1, because only 10 peroxisomal assessments exist: the direction is established and the magnitude is not, so the clinical message that a normal VLCFA panel does not exclude EMPF1 rests on direction alone. The interface test is a clean negative with an upper bound of 5.44.

{{figure:plot_11.png|caption=Forest plot of the four headline odds ratios with exact conditional 95 percent confidence intervals on a log scale. Red marks associations significant at 0.05, grey marks the one that is not.}}

{{figure:plot_10.png|caption=First version of the same forest plot, retained for provenance. The upper confidence bounds in this version were produced by a solver that assumed a monotone increasing objective for both bounds and are superseded by the corrected figure above.}}

### <i class="fa-solid fa-flask"></i> Finding 11: deep conservation, and a model toolkit missing its most informative member

Ensembl orthology returns 264 DNM1L orthologues. Protein identity to human DRP1: rhesus macaque 100%, dog 99.5%, cattle 99.3%, rat 99.0%, pig 98.1%, cat 97.7%, mouse 93.9%, chicken 92.4%, zebrafish 86.8%, frog 74.3%. Orthologues outside vertebrates are Drosophila *Drp1* (NCBI Gene 42809), *C. elegans drp-1* (179433) and *S. cerevisiae DNM1* (850714).

Homozygous Drp1 knockout mice are embryonic lethal with developmental brain defects, while heterozygous Drp1 knockout mice are normal for lifespan, fertility and viability, with no significant change in synaptic, dendritic or mitochondrial proteins, mitochondrial function or GTPase activity, and reduced H2O2 and lipid peroxidation ([PMID: 22387883](https://pubmed.ncbi.nlm.nih.gov/22387883/)). Astrocyte-specific conditional Drp1 deletion reduces mitochondrial localisation to distal astrocyte processes, reduces astrocyte morphological complexity, induces astrocyte reactivity, disrupts cortical astrocyte organisation and depletes perisynaptic proteins including connexin 43 ([PMID: 40899994](https://pubmed.ncbi.nlm.nih.gov/40899994/)). Brain-specific Drp1ABCD isoform loss promotes ectopic dendrites and alters sensorimotor gating, independent of mitochondrial division ([PMID: 31603426](https://pubmed.ncbi.nlm.nih.gov/31603426/)).

<i class="fa-solid fa-triangle-exclamation"></i> The heterozygous Drp1 knockout mouse is the wrong model for EMPF1, because it tests haploinsufficiency while the disease is dominant negative, and it is phenotypically normal. No knock-in mouse carrying a patient allele such as p.Ala395Asp or p.Arg403Cys appears in the literature searched. This is the largest gap in the preclinical toolkit: such a mouse would be the only way to model the stress-triggered status epilepticus tier in vivo. The current validation pipeline is Drosophila rescue plus yeast complementation plus patient fibroblast morphology, all read-outs of organelle shape rather than of seizure susceptibility.

{{figure:plot_5.png|caption=DNM1L orthologue protein sequence identity to human DRP1 across model species, from Ensembl. Conservation above 93 percent across mammals means patient residues transfer directly to model organisms.}}

### <i class="fa-solid fa-database"></i> Finding 12: identifiers, epidemiology and curated frequency classes

Orphanet records a validated worldwide point prevalence class of **<1/1,000,000** and a case count of 11 families at curation, sourced to PMIDs 17460227, 26825290, 26992161, 26604000, 27145208, 30109270 and 27328748. Orphanet lists 30 HPO annotations for ORPHA:330050: one at "Very frequent (99-80%)", eleven at "Frequent (79-30%)" and eighteen at "Occasional (29-5%)".

<i class="fa-solid fa-circle-xmark"></i> Negative test: the 2026 cohort epilepsy frequency of 16/18 (88.9%, 95% CI 0.690 to 1.000) against the Orphanet upper bound of 0.79 gives a one-sided binomial p = 0.238. The cohort does not significantly exceed the curated class, so claiming that Orphanet understates seizure frequency would need a larger series.

EMPF1 has no dedicated ICD code, which blocks registry-based epidemiology. ICD-10 E88.8 and ICD-11 5C5Y and LD2E are all broader parent codes mapped as NTBT, so cases disappear into generic metabolic and mitochondrial-disease buckets. Orphanet's count of 11 families is far below the roughly 81 patients now pooled in the literature, so the curated prevalence lags the published case count by about sevenfold and should be read as a floor.

{{figure:plot_7.png|caption=Orphanet phenotype frequency classes for ORPHA:330050 and the binomial test of the published cohort seizure frequency against the curated Frequent class.}}

---

## Mechanistic model

### The causal chain

```dot
digraph empf1 {
  rankdir=TB;
  "De novo missense\nin G1-G5 or stalk" -> "Assembly-competent,\nhydrolysis-dead subunit";
  "Assembly-competent,\nhydrolysis-dead subunit" -> "Co-assembles with\nwild-type DRP1";
  "Co-assembles with\nwild-type DRP1" -> "Dominant-negative\npoisoning of helix";
  "Dominant-negative\npoisoning of helix" -> "No membrane scission";
  "No membrane scission" -> "Continuous\nmitochondrial tubules";
  "No membrane scission" -> "Elongated\nperoxisomes";

  "Continuous\nmitochondrial tubules" -> "mtDNA nucleoids\nclump perinuclearly";
  "mtDNA nucleoids\nclump perinuclearly" -> "Mosaic respiratory\ndeficiency";
  "Continuous\nmitochondrial tubules" -> "No distal delivery\nto dendrites/axons";
  "No distal delivery\nto dendrites/axons" -> "Mosaic respiratory\ndeficiency";
  "Mosaic respiratory\ndeficiency" -> "Proton leak,\nglycolytic shift";
  "Continuous\nmitochondrial tubules" -> "No LTP fission burst" [style=dashed];
  "No LTP fission burst" -> "Impaired plasticity,\nlow seizure threshold" [style=dashed];
  "Proton leak,\nglycolytic shift" -> "Impaired plasticity,\nlow seizure threshold";
  "Impaired plasticity,\nlow seizure threshold" -> "Developmental delay,\nmicrocephaly, epilepsy";
  "Febrile illness\nraises demand" -> "Acute energetic\ndecompensation" [style=dashed];
  "Impaired plasticity,\nlow seizure threshold" -> "Acute energetic\ndecompensation";
  "Acute energetic\ndecompensation" -> "Super-refractory\nstatus epilepticus";
  "Super-refractory\nstatus epilepticus" -> "Excitotoxic loss,\ngliosis, cortical atrophy";

  "Elongated\nperoxisomes" -> "Beta-oxidation flux\nlargely preserved";
  "Beta-oxidation flux\nlargely preserved" -> "Normal VLCFA,\nphytanic, pristanic";

  "Continuous\nmitochondrial tubules" -> "Cardiomyocyte nucleoid\nclustering";
  "Cardiomyocyte nucleoid\nclustering" -> "Cardiomyopathy,\nendocardial fibrosis";
}
```

Dashed arrows mark steps inferred for human neurons from rodent or non-neuronal evidence.

### The chain written out

1. A de novo heterozygous missense variant in **DNM1L** changes a residue in the G1-G5 nucleotide-binding motifs (32-39, 58-60, 146-149, 215-218, 245-248) or at the middle-domain stalk interface (codons 362-370, 403), **which leads to** a full-length DRP1 subunit that folds and oligomerises normally but cannot hydrolyse GTP or form stalk interface 2.
2. The mutant subunit retains its stalk and GED, **so it co-assembles** with wild-type DRP1 into the same tetramer and helix. Dimerisation occurs through the N-terminal GTP-middle region of one molecule binding the GED of another (UniProt O00429 SUBUNIT).
3. Co-assembly **results in** a mixed helix in which a fraction of protomers cannot complete the power stroke, **which leads to** dominant-negative poisoning of the whole apparatus rather than a 50% reduction in activity. Population-genetic support: missense constraint (Z 5.78) exceeds LoF constraint (LOEUF 0.475). Direct support: p.Val687del preserves protein level yet impairs localisation ([PMID: 42381493](https://pubmed.ncbi.nlm.nih.gov/42381493/)); the c.1994+3T>G product transfers toxicity to wild-type DRP1 ([PMID: 42777858](https://pubmed.ncbi.nlm.nih.gov/42777858/)).
4. Failure of the constriction cycle **results in** loss of scission at ER- and actin-marked preconstriction sites, **which leads to** continuous mitochondrial tubules (GO:0000266, GO:0090149) and elongated peroxisomes (GO:0016559). Patient fibroblasts show both ([PMID: 36763487](https://pubmed.ncbi.nlm.nih.gov/36763487/)); HPO elongated mitochondria HP:0034692 2/2.

**Branch A, mitochondrial, carries almost all of the disease.**

5. No scission **results in** failure to package mtDNA nucleoids into separate units, **which leads to** enlarged nucleoids clustered near the nucleus ([PMIDs 34815439](https://pubmed.ncbi.nlm.nih.gov/34815439/), [25348719](https://pubmed.ncbi.nlm.nih.gov/25348719/)).
6. Nucleoid clustering **leads to** network regions with no local mtDNA template, **which results in** mosaic deficiency of mitochondrial respiration. Demonstrated in Drp1 knockout cardiomyocytes; *inferred* for human neurons.
7. Loss of fission **also results in** failure of intracellular mitochondrial distribution (GO:0048312), **which leads to** depletion of mitochondria from distal neuronal compartments. Demonstrated in astrocyte conditional knockout ([PMID: 40899994](https://pubmed.ncbi.nlm.nih.gov/40899994/)); *inferred* for human neurons.
8. Steps 6 and 7 **result in** regional ATP insufficiency and impaired local Ca2+ buffering, **which leads to** aberrant cristae, hyperpolarised membrane potential, reduced coupling efficiency, increased proton leak and a compensatory shift to glycolysis, all measured in patient fibroblasts.
9. Loss of Drp1 **also removes** the dendritic fission burst that NMDAR-dependent LTP induction triggers, **which results in** failure of matrix Ca2+ elevation and failure of structural and electrophysiological LTP ([PMID: 30318410](https://pubmed.ncbi.nlm.nih.gov/30318410/)). *Inferred* as the link to human synaptic dysfunction.
10. Steps 8 and 9 **lead to** a neuron that cannot match energy supply to activity-driven demand, **which produces** developmental delay (HP:0001263), microcephaly (HP:0005484) and epilepsy (HP:0001250).
11. A febrile or infectious prodrome **raises** firing rate and metabolic demand at once, **which leads to** acute decompensation of a marginal supply, **resulting in** super-refractory status epilepticus (HP:0032867, 13/18 patients). The trigger is clinically documented; the energetic mechanism is *inferred*.
12. Sustained status epilepticus **leads to** excitotoxic neuronal loss (HP:0002529) and gliosis (HP:0002171), **which results in** rapid cerebral cortical atrophy (HP:0002120), often asymmetric, and permanent severe disability or death.

**Branch B, peroxisomal, is morphological and nearly silent biochemically.**

13. The same fission failure **leads to** elongated peroxisomes (GO:0016559, GO:1900063), **but** because peroxisomal beta-oxidation enzymes remain present and functional within the elongated organelle, flux is largely preserved, **so** VLCFA, phytanic acid and pristanic acid stay normal in most patients (1/10 abnormal versus 10/18 mitochondrial, OR = 11.25, p = 0.0407).

**Branch C, cardiac and skeletal muscle, present in a minority.**

14. In cardiomyocytes the same nucleoid-clustering mechanism **leads to** mosaic respiratory deficiency and immature myofibril assembly, **which results in** cardiomyopathy (HP:0001639), endocardial fibrosis (HP:0006685) and heart failure (HP:0001635).
15. In skeletal muscle, abnormal mitochondrial distribution **results in** core-like areas with oxidative enzyme alterations and subsarcolemmal accumulations of abnormally shaped mitochondria (HP:0003548) on biopsy ([PMID: 30801875](https://pubmed.ncbi.nlm.nih.gov/30801875/)).

---

# Disease knowledge base sections

## 1. Disease information

**What it is.** A Mendelian encephalopathy in which failure of DRP1-mediated organelle fission leaves mitochondria and peroxisomes as continuous, unsevered tubules. Two clinical tiers exist, described in Finding 3.

**Identifiers**, resolved from OLS4 and Orphadata:

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013726 |
| OMIM, disease | 614388 |
| OMIM, gene | 603850 |
| Orphanet | ORPHA:330050, DisorderGroup "Subtype of disorder", Typology "Etiological subtype" |
| Disease Ontology | DOID:0070347 |
| GARD | 0017509 |
| MedGen | 482290 |
| UMLS | C3280660 |
| ICD-10 | E88.8 (NTBT, non-specific) |
| ICD-11 | 5C5Y and LD2E (both NTBT, non-specific) |
| MeSH | No dedicated descriptor; indexed under Mitochondrial Diseases D028361 and Brain Diseases, Metabolic, Inborn D020739 |

**Synonyms** from MONDO obo_synonym records: "encephalopathy, lethal, due to defective mitochondrial and peroxisomal fission"; "DNM1L-associated encephalopathy due to peroxisomal and mitochondrial fission defect"; "lethal encephalopathy due to mitochondrial and peroxisomal fission defect"; abbreviations EMPF and EMPF1. The Orphanet preferred term is "DNM1L-related encephalopathy due to mitochondrial and peroxisomal fission defect". The allelic condition OPA5 (dominant optic atrophy) is caused by the same gene; one report places OPA5 on 12p11.21 and denies the existence of a separate 19q12.1-13.1 locus ([PMID: 28969390](https://pubmed.ncbi.nlm.nih.gov/28969390/)).

**Source of information.** Disease-level aggregated resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, UniProt) combined with individual published case reports and small cohorts. There is no EHR-derived or registry-derived dataset for this disease.

## 2. Etiology

**Primary cause.** Heterozygous de novo missense variants in DNM1L acting by dominant negative interference, with a minority of biallelic loss-of-function families acting by recessive loss of function ([PMID: 27328748](https://pubmed.ncbi.nlm.nih.gov/27328748/)). In pooled published cases (n = 81), 74.1% of variants were de novo and p.Arg403Cys accounted for 28.4%.

**Genetic risk factors.** The causal variant is the risk factor. No susceptibility loci or GWAS signals exist: the disease is monogenic and ultra-rare. Candidate modifiers are the DRP1 recruitment adaptors MFF, MIEF1, MIEF2 and FIS1, because the severity of a dominant-negative DRP1 should depend on how efficiently mutant subunits reach the membrane. MiD51 suppresses MFF-dependent GTPase stimulation ([PMID: 27076521](https://pubmed.ncbi.nlm.nih.gov/27076521/)), which places adaptor dosage in a position to modify severity. This is inference. No modifier gene has been mapped in patients.

**Environmental risk factors.** None established. The second clinical tier has a stereotyped trigger: febrile illness or intercurrent infection precedes the catastrophic status epilepticus in multiple reports. Sex is not a risk factor: the largest cohort was 10 male and 8 female.

**Protective factors.** None identified, genetic or environmental. gnomAD contains no protective DNM1L allele class, and the disease is too rare for nutritional or lifestyle epidemiology.

**Gene-environment interaction.** One interaction is documented and it is the clinically important one. A germline DNM1L variant that gives a compensated baseline decompensates under the metabolic and excitatory load of fever and infection. The mechanistic reading is that fever raises neuronal firing rates and ATP demand at the same time that mitochondrial supply cannot be redistributed, because fission is what redistributes it. This matches the demonstrated requirement for Drp1-dependent dendritic fission during activity-driven plasticity ([PMID: 30318410](https://pubmed.ncbi.nlm.nih.gov/30318410/)) and the mosaic respiratory deficiency that follows nucleoid clustering ([PMID: 25348719](https://pubmed.ncbi.nlm.nih.gov/25348719/)). The clinical implication is that aggressive fever control is a rational, if unproven, management measure.

## 3. Phenotypes

Phenotype type, onset, severity, course and frequency are given per group. All frequencies are either curated HPO counts for OMIM:614388 (121 annotations), Orphanet frequency classes for ORPHA:330050, or cohort proportions from [PMID: 42687971](https://pubmed.ncbi.nlm.nih.gov/42687971/).

### Neurological: clinical signs and symptoms, onset neonatal to childhood, severity severe, course progressive with episodic catastrophic decompensation

| Phenotype | HPO | Frequency |
|---|---|---|
| Global developmental delay | HP:0001263 | 5/5 curated; Frequent (79-30%) Orphanet |
| Epilepsy / seizure | HP:0001250 | 16/18 (88.9%, CI 0.67 to 0.97) |
| Super-refractory status epilepticus | HP:0032867 | 13/18 (72.2%, CI 0.49 to 0.88) |
| Status epilepticus | HP:0002133 | Frequent, Orphanet |
| Epilepsia partialis continua | HP:0012847 | 2/2 |
| Myoclonic status epilepticus | HP:0032667 | 1/1 |
| Focal-onset seizure | HP:0007359 | 2/2; Occasional, Orphanet |
| Focal impaired awareness seizure | HP:0002384 | Occasional, Orphanet |
| Generalized myoclonic seizure | HP:0002123 | Occasional, Orphanet |
| Bilateral tonic-clonic seizure | HP:0002069 | Occasional, Orphanet |
| Developmental regression | HP:0002376 | 4/7; Frequent, Orphanet |
| Dystonia | HP:0001332 | 12/18 (66.7%, CI 0.44 to 0.84); Occasional, Orphanet |
| Myoclonus | HP:0001336 | 2/2 |
| Delayed speech and language development | HP:0000750 | 3/3 |
| Absent speech | HP:0001344 | Frequent, Orphanet |
| Delayed ability to stand / sit / crawl | HP:0025335, HP:0025336, HP:0033128 | 3/3, 2/2, 2/2 |
| Inability to walk | HP:0002540 | Frequent, Orphanet |
| Secondary microcephaly | HP:0005484 | 3/3 |
| Primary microcephaly | HP:0011451 | 1/2 |
| Cerebral cortical atrophy | HP:0002120 | 1/1 |
| Diffuse cerebral atrophy | HP:0002506 | Occasional, Orphanet |
| Subcortical cerebral atrophy | HP:0012157 | 1/1 |
| Cerebellar atrophy | HP:0001272 | Occasional, Orphanet |
| Reduced cerebral white matter volume | HP:0034295 | 2/2 |
| Delayed CNS myelination | HP:0002188 | 1/1 |
| Thin corpus callosum | HP:0033725 | 1/1 |
| Gliosis | HP:0002171 | 1/1 |
| Neuronal loss in central nervous system | HP:0002529 | 1/1 |
| Axial hypotonia | HP:0008936 | 2/2 |
| Hyperreflexia / clonus / areflexia | HP:0001347, HP:0002169, HP:0001284 | 1/1 each |
| Tetraparesis | HP:0002273 | 1/1 |
| Athetosis, tremor | HP:0002305, HP:0001337 | 1/1; tremor Occasional Orphanet |
| Peripheral demyelination | HP:0011096 | 1/1 |
| Pain insensitivity | HP:0007021 | 1/1 |
| Coma | HP:0001259 | 1/1 |
| Encephalopathy | HP:0001298 | 1/1 |

Eight patients with middle-domain variants presented with a hemiconvulsion-hemiplegia-epilepsy pattern. A sensory neuropathy without motor involvement, with severe muscular atrophy and generalized dystonia, is a described variant presentation ([PMID: 33387674](https://pubmed.ncbi.nlm.nih.gov/33387674/)).

### Ophthalmological: clinical signs, onset congenital to childhood, progressive
Optic atrophy HP:0000648 (Frequent, Orphanet), optic disc pallor HP:0000543 1/1, nystagmus HP:0000639 (Frequent), horizontal nystagmus HP:0000666 1/1, bilateral ptosis HP:0001488 1/1, abnormal visual fixation HP:0025404 1/1, strabismus HP:0000486 (Occasional), oculogyric crisis HP:0010553 (Occasional), blue sclerae HP:0000592 1/1, deeply set eye HP:0000490 1/1.

### Cardiac: clinical signs and imaging findings, onset infantile, severe when present
Hypertrophic cardiomyopathy HP:0001639 1/1, cardiomyopathy HP:0001638 1/1, endocardial fibrosis HP:0006685 2/2, congestive heart failure HP:0001635 2/2, ventricular hypertrophy HP:0001714 1/1, cardiogenic shock HP:0030149 1/1, arteritis HP:0012089 1/1, increased myocardial glycogen HP:0034532 0/1.

### Muscular: physical manifestations and biopsy findings
Hypotonia HP:0001252 2/2, hypertonia HP:0001276 1/1, myopathy HP:0003198 1/1, muscle fiber atrophy HP:0100295 1/1, increased endomysial connective tissue HP:0100297 2/2, subsarcolemmal accumulations of abnormally shaped mitochondria HP:0003548 1/1, skeletal muscle atrophy HP:0003202 (Occasional), scoliosis HP:0002650 (Occasional).

### Laboratory abnormalities
Increased circulating lactate HP:0002151 4/7 (LOINC 2524-7), lactic acidosis HP:0003128 2/2, increased CSF lactate HP:0002490 1/3 (LOINC 2518-9), abnormal CSF lactate HP:0030085 1/1, hyperalaninemia HP:0003348 1/2, increased CSF alanine HP:0500233 1/3, increased CSF protein HP:0002922 1/3, elevated brain lactate by MRS HP:0012707 (Frequent), reduced brain N-acetyl aspartate by MRS HP:0012708 1/1, hyperammonemia HP:0001987 0/1. Peroxisomal markers are usually normal: elevated hexacosanoic acid HP:0034298 1/2, elevated pristanic acid HP:0034721 0/2, abnormal phytanic acid HP:0010965 0/2, increased VLCFA HP:0033643 0/1 (LOINC 42955-9), abnormal acylcarnitines HP:0012071 0/3.

### Cellular phenotypes
Abnormality of the mitochondrion HP:0012103 (Very frequent 99-80%, the only term in that class), elongated mitochondria HP:0034692 2/2, decreased activity of mitochondrial complex IV HP:0008347 1/1, abnormality of mitochondrial metabolism HP:0003287 1/1, decreased respiratory chain activity HP:0008972 0/1.

### Other systems
Feeding difficulties HP:0011968 3/3, gastrostomy tube feeding HP:0011471 1/1 (Occasional, Orphanet), nasogastric tube feeding HP:0040288 1/1, diarrhea HP:0002014 1/1, failure to thrive HP:0001508 2/2, growth delay HP:0001510 1/1, drooling HP:0002307 1/1, pointed chin HP:0000307 1/2, hepatic steatosis HP:0001397 1/1, pulmonary edema HP:0100598 1/1, dehydration HP:0001944 1/1, fever HP:0001945 1/1, decreased fetal movement HP:0001558 1/1, delayed menarche HP:0012569 (Occasional), aphasia HP:0002381 (Occasional), gait disturbance HP:0001288 (Occasional), brain imaging abnormality HP:0410263 (Frequent).

### Quality of life impact
No EQ-5D, SF-36 or PROMIS data exist for this disease. The available proxy is the modified Rankin Scale: 15 of 18 patients (83.3%, CI 0.61 to 0.94) scored 4 or worse, meaning moderately severe to severe disability or death. Per-phenotype, super-refractory status epilepticus determines outcome, since it drives ICU admission, mechanical ventilation and the cortical atrophy that follows. Dystonia and inability to walk determine daily dependence. Absent speech removes communication. Gastrostomy feeding removes oral intake.

## 4. Genetic and molecular information

**Causal gene.** DNM1L, HGNC:2973, NCBI Gene 10059, ENSG00000087470, 12p11.21, MANE transcript NM_012062 (ENST00000549701), protein NP_036192.2 at 736 aa and 81,877 Da, EC 3.6.5.5, gene OMIM 603850, family "Dynamin superfamily", mouse MGI:1921256, rat RGD:620416. Nine isoforms are annotated in UniProt. Residue numbering differs between papers because a 749-aa long isoform (NM_001278464.1) is used in some reports.

**Domain architecture** (UniProt O00429): dynamin-type G domain 22-302, middle (stalk) domain 344-489, B domain 502-569 (disordered 523-590), GED 644-735. Region 448-685 interacts with GSK3B; 654-668 is important for homodimerization. G motifs: G1 32-39, G2 58-60, G3 146-149, G4 215-218, G5 245-248. Binding-site features at 32-40, 215-221, 246-249.

**Variant classification and type.** See Findings 1 and 6 for the full domain and motif tables. Variant classes reported: missense (dominant, the large majority), frameshift and nonsense (recessive, in trans with missense), in-frame deletion p.Val687del in the GED, and splice variant c.1994+3T>G causing intron retention. No structural or chromosomal abnormality involving DNM1L has been reported as a cause of this disease, so chromosomal microarray is not an appropriate test.

**Allele frequency.** Pathogenic DNM1L variants are absent or singleton-level in gnomAD; most are de novo. No founder allele exists.

**Somatic versus germline.** Germline. No somatic DNM1L disease is described and COSMIC contains no recurrent DNM1L driver for this phenotype. One de novo p.Pro62Leu (c.185C>T) was found in a spontaneous abortion sample, which places some alleles at the prenatal-lethal end ([PMID: 41765652](https://pubmed.ncbi.nlm.nih.gov/41765652/)).

**Functional consequence.** Dominant negative for the common missense alleles, loss of function for the biallelic truncating alleles. Evidence is given in Finding 2 and Finding 5. One allele, p.Thr59Asn, reduces DRP1 protein instead, so the mechanism is allele-specific.

**Modifier genes.** None demonstrated. Candidates: MFF, MIEF1, MIEF2, FIS1, plus INF2 and the actin machinery that preconstricts at ER contact sites ([PMID: 29158231](https://pubmed.ncbi.nlm.nih.gov/29158231/)).

**Epigenetics.** No DNA methylation signature, episignature or chromatin alteration has been reported for EMPF1. DRP1 is heavily post-translationally regulated, which is a different thing: phosphorylation at Ser-637 by CAMK1 and PKA inhibits GTPase activity and mitochondrial recruitment causing elongation, dephosphorylation at that site by calcineurin PPP3CA promotes fission, phosphorylation at Ser-616 by CDK1 and PINK1 activates fission, SUMOylation on B-domain lysines promotes fission and is reversed by SENP5 at G2/M, ubiquitination by MARCHF5 affects morphology, S-nitrosylation increases dimerization and fission, and O-GlcNAcylation increases the GTP-bound form and decreases Ser-637 phosphorylation (UniProt O00429 PTM annotations). These are candidate pharmacological handles.

**Chromosomal abnormalities.** Not applicable.

## 5. Environmental information

No toxin, radiation, pollutant or occupational exposure is implicated. No lifestyle factor is implicated, since patients are infants and children. No pathogen causes EMPF1. Infection matters only as a trigger of decompensation, with febrile illness preceding catastrophic status epilepticus in several reports. No specific organism is identified, so the relevant exposure is fever and systemic inflammatory load, not a particular NCBI Taxon. CTD contains no curated chemical-gene-disease relationship for DNM1L and this MONDO term.

## 6. Mechanism and pathophysiology

The ordered causal chain, with its branches and inferred steps marked, is given in the **Mechanistic model** section above, together with the Graphviz diagram. The detail by category follows.

**Molecular pathways.** Mitochondrial dynamics (Reactome mitochondrial fission module; KEGG carries no dedicated fission pathway). Three physiological pathways converge on Mff-mediated contractile Drp1 ring assembly: cellular stimulation, metabolic switching and mitochondrial dysfunction ([PMID: 40104946](https://pubmed.ncbi.nlm.nih.gov/40104946/)). The ER is the platform for Drp1 oligomerisation, with INF2 and actin providing preconstriction ([PMID: 29158231](https://pubmed.ncbi.nlm.nih.gov/29158231/)). Upstream regulation runs through CDK1 and PINK1 at Ser-616, PKA and CAMK1 at Ser-637, calcineurin PPP3CA, MARCHF5 ubiquitination and SENP5-reversible SUMOylation.

**Cellular processes, with GO terms.** Mitochondrial fission GO:0000266, mitochondrial membrane fission GO:0090149, peroxisome fission GO:0016559, intracellular distribution of mitochondria GO:0048312, protein localization to mitochondrion GO:0070585, regulation of mitophagy GO:1901524, mitochondrial fragmentation involved in apoptotic process GO:0043653, regulation of ATP metabolic process GO:1903578, protein complex oligomerization GO:0051259, mitochondrion organization GO:0007005, regulation of peroxisome organization GO:1900063, positive regulation of mitochondrial fission GO:0090141, heart contraction GO:0060047, positive regulation of neutrophil chemotaxis GO:0090023, positive regulation of protein secretion GO:0050714. Molecular function: GTPase activity GO:0003924, GTP binding GO:0005525, GTPase activator activity GO:0005096, GTP-dependent protein binding GO:0030742, protein homodimerization activity GO:0042803, identical protein binding GO:0042802, microtubule binding GO:0008017, small GTPase binding GO:0031267, ubiquitin protein ligase binding GO:0031625.

**Protein dysfunction.** Loss of GTP hydrolysis at G1-G5 and loss of stalk assembly at interface 2 are the two routes. Cryo-EM of full-length human DRP1 with MID49 shows GTP-induced elongation and rotation of the GTPase domain, bundle-signalling element and hinge loops, filament formation, then curling into constricted closed rings ([PMID: 29899447](https://pubmed.ncbi.nlm.nih.gov/29899447/)). The crystal-structure measurements are in Finding 5. Aggregation is the mechanism for the c.1994+3T>G splice allele.

**Metabolic changes.** Reduced coupling efficiency, increased proton leak, hyperpolarised membrane potential, upregulated glycolysis, reduced respiration under fatty-acid-oxidation reliance, impaired methionine cycle and pyrimidine nucleotide synthesis in patient fibroblasts. CHEBI entities: lactate CHEBI:24996, L-alanine CHEBI:16977, GTP CHEBI:15996, GDP CHEBI:17552, hexacosanoic acid CHEBI:31013, phytanic acid CHEBI:16285, pristanic acid CHEBI:28342, cardiolipin CHEBI:28494, ATP CHEBI:15422.

**Immune system involvement.** No autoimmune or immunodeficiency component. The only immune-adjacent annotation is pneumonia HP:0002090 1/1 as a complication of neurological disability, and one patient received immunomodulators and methylprednisolone without benefit. DRP1 has an annotated role in positive regulation of neutrophil chemotaxis GO:0090023, which has no established relevance here.

**Tissue damage mechanisms.** Excitotoxic neuronal loss driven by prolonged status epilepticus, with gliosis and cortical atrophy. Oxidative stress is plausible given the respiratory abnormalities but has not been measured in patient brain. No fibrosis outside the endocardium.

**Biochemical abnormalities.** The primary defect is enzymatic: a GTPase (EC 3.6.5.5) that cannot hydrolyse its substrate or cannot assemble into the active oligomer. Downstream, isolated complex IV reduction appears in one curated assessment (HP:0008347).

**Epigenetic changes.** None reported.

**Molecular profiling.** <i class="fa-solid fa-triangle-exclamation"></i> No EMPF1 patient cohort RNA-seq dataset is deposited in GEO. No PRIDE dataset is specific to this disease. The fibroblast study covering methionine cycle and pyrimidine synthesis is the only metabolic profiling. No lipidomics exist, so cardiolipin, which DRP1 engages at the outer membrane, has not been profiled in patients. No single-cell, spatial transcriptomic or multi-omics dataset exists. DNM1L appears in DepMap as a commonly non-essential gene in most cell lines, consistent with fission being dispensable for proliferation in culture but not for neuronal function; no CRISPR screen targets this disease.

## 7. Anatomical structures affected

**Organ level.** Primary: brain UBERON:0000955, specifically cerebral cortex UBERON:0000956, cerebral white matter UBERON:0002316, basal ganglia UBERON:0002420, thalamus UBERON:0001897, cerebellum UBERON:0002037, corpus callosum UBERON:0002336, optic nerve UBERON:0000941, retina UBERON:0000966. Secondary: heart UBERON:0000948 with endocardium UBERON:0002165 and cardiac muscle UBERON:0001133; skeletal muscle tissue UBERON:0001134; peripheral nerve UBERON:0001021; liver UBERON:0002107 with steatosis. Body systems: nervous (central and peripheral), cardiovascular, musculoskeletal, digestive (feeding failure), respiratory (sleep apnea, aspiration pneumonia), visual.

**Tissue and cell level.** Nervous tissue dominates. Cell Ontology terms: neuron CL:0000540, glutamatergic neuron CL:0000679, cerebral cortex GABAergic interneuron CL:0010011, retinal ganglion cell CL:0000740, astrocyte CL:0000127, oligodendrocyte CL:0000128, Purkinje cell CL:0000121, cardiac muscle cell CL:0000746, skeletal muscle fiber CL:0000188, Schwann cell CL:0002573, fibroblast CL:0000057 (the diagnostic cell type). Astrocytes are directly implicated by the conditional Drp1 knockout result.

**Subcellular level.** GO cellular component terms from UniProt O00429: mitochondrion GO:0005739, mitochondrial outer membrane GO:0005741, peroxisome GO:0005777, endoplasmic reticulum GO:0005783 and ER membrane GO:0005789 (the fission platform), cytosol GO:0005829 (the soluble DRP1 pool), perinuclear region of cytoplasm GO:0048471 (where clustered nucleoids accumulate), synaptic vesicle membrane GO:0030672, microtubule GO:0005874, Golgi apparatus GO:0005794, clathrin-coated pit GO:0005905, brush border GO:0005903, endomembrane system GO:0012505, membrane GO:0016020, protein-containing complex GO:0032991, cytoplasm GO:0005737. Mitochondrial nucleoid GO:0042645 is the compartment disorganised at step 5 of the causal chain. Mitochondrial cristae GO:0030061 are aberrant in patient fibroblasts.

**Lateralization.** Mixed, and diagnostically useful. Acute MRI shows bilateral but often asymmetric cytotoxic edema of frontal, parietal and temporal cortex with basal ganglia and thalamic involvement; the later atrophy is frequently asymmetric and hemispheric. Eight patients with middle-domain variants showed a hemiconvulsion-hemiplegia-epilepsy pattern, unilateral at onset. Optic atrophy and the cardiomyopathy are bilateral and symmetric.

## 8. Temporal development

**Onset.** Congenital to childhood. Curated HPO clinical-course terms span fetal onset HP:0011461 1/1, neonatal onset HP:0003623 1/1, infantile onset HP:0003593 3/3, childhood onset HP:0011463 3/3. The largest cohort had a median onset of 3.5 years. The extremes are a prenatal-lethal end (de novo p.Pro62Leu in a spontaneous abortion) and adult diagnosis (p.Thr59Asn in an adult female; p.Tyr691Cys in a 27-year-old).

**Onset pattern.** Two patterns. The neonatal tier is congenital and apparent at birth. The later tier is insidious at first, sometimes with normal early development, then acute and catastrophic at the index decompensation, usually with a febrile prodrome.

**Stages.** Stage 1, pre-symptomatic or mild delay. Stage 2, index decompensation with status epilepticus, typically precipitated by fever. Stage 3, super-refractory status with ICU admission and failure of successive antiseizure drugs, sedatives and ketogenic diet. Stage 4, post-status cortical atrophy with regression, dystonia, loss of ambulation and speech. Stage 5, chronic severe disability requiring gastrostomy, or death. These stages are a synthesis of the published case series, not a validated staging system.

**Progression rate.** Bimodal. Neonatal cases die within weeks to months. Later-onset cases are often stable for years, then decline within days at decompensation, then enter a slow chronic phase. One patient progressed to death 4 years after presentation; one R403C patient died in the second week after seizure onset.

**Course pattern.** Progressive with superimposed episodic catastrophes. Function lost at each decompensation does not return.

**Duration.** Lifelong, with life frequently shortened.

**Remission.** No spontaneous or treatment-induced remission is documented. The single rTMS case showed a fall in seizure frequency from about 20 per day but is uncontrolled and the patient remained severely affected.

**Critical periods.** The window that matters is the first decompensation, with any therapeutic opportunity lying before cortical atrophy is established. Brain growth in the first 2 years is a second vulnerable window, when microcephaly develops and when Drp1 knockout mice show their brain developmental defects.

## 9. Inheritance and population

**Prevalence.** Orphanet records a validated worldwide point prevalence class of <1/1,000,000, that is below 0.1 per 100,000, based on 11 cases or families at curation. The literature now holds roughly 81 pooled patients, so the Orphanet figure lags the published count by about sevenfold and should be read as a floor.

**Incidence.** Not established. No population-based incidence study exists, and the absence of a specific ICD code prevents registry estimation.

**Inheritance pattern.** Both are annotated in HPO: autosomal dominant HP:0000006 (de novo missense, the large majority) and autosomal recessive HP:0000007 (biallelic loss of function). Inheritance is nuclear despite the mitochondrial phenotype, which is a common point of confusion in counselling.

**Penetrance.** Complete for the recurrent de novo dominant alleles. Not formally quantified, because almost all dominant cases are de novo and there are few transmitting parents to assess.

**Expressivity.** Highly variable and partly genotype-driven. Middle-domain missense variants correlate with higher neurological dysfunction and mortality than GTPase-domain variants. Allelic DNM1L optic atrophy (OPA5) shows that the same gene can produce an isolated ocular phenotype.

**Anticipation.** Not applicable. DNM1L contains no repeat expansion.

**Germline mosaicism.** Not demonstrated in DNM1L. It is documented for the paralogous presynaptic gene DNM1, where a sibling pair inherited a mutation from a mosaic parent ([PMID: 28667181](https://pubmed.ncbi.nlm.nih.gov/28667181/)). By analogy, parental germline mosaicism cannot be excluded in DNM1L, so a recurrence risk above the background de novo rate should be quoted even when both parents test negative on blood. This is inference from the paralog.

**Founder effects.** None. The recurrence of p.Arg403Cys reflects a mutational hotspot, not a shared haplotype.

**Consanguinity.** Relevant only for the rare biallelic recessive form.

**Carrier frequency.** Not meaningfully definable. Pathogenic DNM1L alleles are essentially absent from gnomAD, and the missense constraint means carriers of dominant-negative alleles are not present at appreciable frequency.

**Population demographics.** Middle-domain variants are more common in Asian patients, GTPase-domain variants more frequent in Europeans, and p.Arg403Cys is highly prevalent among Chinese patients. This is ascertainment-sensitive, since the cohorts differ in referral pattern.

**Sex ratio.** Approximately 1:1, with 10 male and 8 female in the largest cohort, consistent with autosomal inheritance.

**Age distribution.** Concentrated in infancy and early childhood, median onset 3.5 years, with a prenatal tail and rare adult diagnoses.

## 10. Diagnostics

**Laboratory tests.** Plasma lactate (LOINC 2524-7) is raised in 4 of 7 curated assessments, CSF lactate (LOINC 2518-9) in 1 of 3, plasma alanine in 1 of 2. Plasma VLCFA, phytanic acid and pristanic acid are normal in most patients and must not be used to rule the disease in or out. Respiratory chain enzymology in muscle is usually normal or shows isolated complex IV reduction.

**Biomarkers.** No validated circulating biomarker exists. The most specific available marker is morphological: elongated, unsevered mitochondria and peroxisomes in cultured patient fibroblasts.

**Imaging.** Brain MRI during the acute phase shows diffuse cytotoxic edema of bilateral frontal, parietal and temporal cortices with basal ganglia and thalamic involvement, often asymmetric. Follow-up imaging shows rapid cerebral cortical atrophy, sometimes asymmetric hemispheric atrophy, reduced white matter volume, thin corpus callosum and cerebellar atrophy. MRI was abnormal in about 90% of the largest cohort. MR spectroscopy shows elevated brain lactate (HP:0012707) and reduced N-acetyl aspartate (HP:0012708).

**Electrophysiology.** EEG was abnormal in about 90% of the cohort, with background slowing, interictal epileptiform activity and generalized periodic discharges; epilepsia partialis continua and myoclonic status are recognised patterns. Nerve conduction studies are indicated when neuropathy is suspected and may show demyelination or a pure sensory pattern. Echocardiography and ECG are indicated at diagnosis given the cardiac annotations.

**Biopsy and pathology.** Muscle biopsy shows core-like areas with oxidative enzyme alterations, indicating abnormal mitochondrial distribution rather than a primary respiratory chain defect ([PMID: 30801875](https://pubmed.ncbi.nlm.nih.gov/30801875/)), with subsarcolemmal accumulations of abnormally shaped mitochondria and increased endomysial connective tissue. Electron microscopy of skeletal muscle shows subtle, non-specific abnormalities of cristal organization, while confocal microscopy of patient fibroblasts shows striking hyperfusion of the mitochondrial network ([PMID: 26604000](https://pubmed.ncbi.nlm.nih.gov/26604000/)). Neuropathology shows neuronal loss and gliosis.

**Genetic testing, recommended approach.** Rapid trio whole exome or whole genome sequencing in the critical care setting is the test of choice, because the clinical picture is shared with many genetic and acquired causes and because 74.1% of variants are de novo, which trio testing resolves immediately. WGS adds coverage of deep intronic and splice variants such as c.1994+3T>G. Epilepsy and mitochondrial disease gene panels that include DNM1L are an acceptable second choice but miss the de novo advantage of trio analysis. Single gene testing is appropriate only for cascade testing of a known familial variant or for a patient with the classic R403C phenotype. Chromosomal microarray, karyotyping and FISH have no role, since no structural variant mechanism is described. Mitochondrial DNA testing is informative only as a negative, since EMPF1 is nuclear, and should not delay nuclear sequencing. Repeat expansion testing has no role.

**Omics-based diagnostics.** RNA sequencing of patient fibroblasts or blood is useful specifically to confirm splice variants. Proteomics, epigenomics and liquid biopsy have no established role. Fibroblast mitochondrial and peroxisomal morphology by immunofluorescence is the functional assay that resolves VUS, together with yeast complementation ([PMIDs 27328748](https://pubmed.ncbi.nlm.nih.gov/27328748/), [30801875](https://pubmed.ncbi.nlm.nih.gov/30801875/)) and Drosophila rescue, which discriminates alleles by rescue capacity ([PMID: 26931468](https://pubmed.ncbi.nlm.nih.gov/26931468/)).

**Variant interpretation rule from this analysis.** For a novel DNM1L missense variant: residues 32-39, 58-60, 146-149, 215-218 and 245-248 meet ACMG PM1 (60.0% P/LP there versus 4.2% elsewhere in the GTPase domain, OR = 34.20, p = 2.7e-07). Two computable triage features support this: a CB contact number of 14 or more within 10 A on PDB 4BEJ, and for GTPase-domain variants a distance under 12 A from the P-loop centroid. Variants in the B-insert (491-600) warrant caution in the opposite direction: only 1 of 63 classified missense there is P/LP.

**Clinical criteria.** No society diagnostic criteria exist. Diagnosis is molecular, supported by fibroblast organelle morphology.

**Differential diagnosis.** The ranked table is in Finding 7. At the bedside also exclude FIRES (febrile infection-related epilepsy syndrome), autoimmune and infectious encephalitis, and Rasmussen encephalitis ([PMID: 30767894](https://pubmed.ncbi.nlm.nih.gov/30767894/)), plus DNM1 encephalopathy, the paralogous presynaptic disease ([PMID: 28667181](https://pubmed.ncbi.nlm.nih.gov/28667181/)).

**Screening.** EMPF1 is not on any newborn screening panel and cannot be, since there is no biochemical marker to screen for. Carrier screening is not applicable to the dominant de novo form. Cascade testing is appropriate for the rare familial dominant and biallelic recessive families.

## 11. Outcome and prognosis

**Survival and mortality.** No formal survival analysis exists. Neonatal-onset cases are lethal within weeks to months. Later-onset cases range from death in the second week after seizure onset to survival to adulthood in at least two patients. Middle-domain missense variants associate with higher mortality than GTPase-domain variants. No 5-year or 10-year survival rate can be quoted.

**Morbidity and disability.** Modified Rankin 4 or worse in 15 of 18 patients (83.3%, CI 0.61 to 0.94). Disability outcomes include inability to walk HP:0002540, absent speech HP:0001344, gastrostomy dependence HP:0011471 and refractory epilepsy.

**Quality of life measures.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data have been published for EMPF1.

**Complications.** Aspiration and pneumonia HP:0002090, sleep apnea HP:0010535, failure to thrive HP:0001508, scoliosis HP:0002650, cardiomyopathy and heart failure, status epilepticus-related ICU complications including multidrug-resistant infection.

**Recovery potential.** Minimal. Function lost at decompensation is not regained, and cortical atrophy is irreversible.

**Prognostic factors.** Earlier onset predicts worse outcome, with the neonatal tier uniformly lethal. Middle-domain variant location predicts higher neurological dysfunction and mortality. Super-refractory status epilepticus at presentation predicts severe disability. No prognostic biomarker has been validated.

## 12. Treatment

There is no disease-modifying therapy. All reported management is supportive and has failed to control the epilepsy. The evidence is set out in Finding 9.

**Pharmacotherapy.** Antiseizure medication (NCIT:C264 Anticonvulsant Agent) is first line and consistently inadequate. Sedation and anaesthetic coma (NCIT:C15229 Anesthesia) is used for super-refractory status. Corticosteroids and immunomodulation (methylprednisolone, NCIT:C629) were given and failed. Mitochondrial cocktails (coenzyme Q10 NCIT:C793, L-carnitine NCIT:C809, riboflavin NCIT:C1098, thiamine NCIT:C1101) are used by convention without evidence of benefit in this disease. No pharmacogenomic marker applies. Valproate (NCIT:C935) warrants specific caution: it is contraindicated in POLG-related Alpers disease, the closest differential by phenotype overlap, so it should be avoided until POLG is excluded.

**Dietary.** Ketogenic diet (NCIT:C94235) has limited efficacy and failed in the reported cases.

**Surgical and device.** Hemispherectomy (NCIT:C51717) and vagus nerve stimulation (NCIT:C15733) were both used in one patient without preventing progression to death. Gastrostomy (NCIT:C15345) for feeding failure.

**Neuromodulation, experimental.** One uncontrolled case of adjunctive 1 Hz rTMS (NCIT:C116432 Transcranial Magnetic Stimulation), n = 1, no control, temporal association only.

**Advanced therapeutics.** None exist, and the existing DRP1 pharmacology points the wrong way, as set out in Finding 9. Three rational directions follow from the dominant-negative mechanism, none yet tested in this disease:

- **Allele-selective silencing** (NCIT:C1518 Antisense Oligonucleotide). An ASO or siRNA that degrades only the mutant transcript would convert a dominant negative into a heterozygous null. This is the mechanistically correct intervention, because Dnm1l heterozygous knockout mice are normal, so losing one allele is tolerated while poisoning both is not.
- **Wild-type supplementation** (NCIT:C15360 Gene Therapy). AAV delivery of wild-type DNM1L would shift the subunit ratio in the helix toward functional protomers. The limitation is that overexpressed DRP1 inhibits peroxisomal division, so the therapeutic window may be narrow.
- **Adaptor-level activation.** Increasing MFF-dependent recruitment or blocking the inhibitory Ser-637 phosphorylation to raise the activity of residual wild-type DRP1. Useful only for alleles that spare the stalk, since recruiting more poisoned subunits would not help.

**Treatment outcomes.** Response rates are effectively zero for seizure control. No clinical trial is registered for EMPF1 on ClinicalTrials.gov.

**Treatment strategy.** Rapid trio sequencing in the ICU to secure the diagnosis and avoid valproate until POLG is excluded; aggressive fever control given the febrile trigger; standard super-refractory status epilepticus protocols while recognising their poor yield; cardiac and respiratory surveillance; early palliative care involvement, which the uniformly poor outcomes justify; genetic counselling with the specific points in section 13.

## 13. Prevention

**Primary prevention.** Not possible for de novo variants, which are the large majority. There is no modifiable risk factor and no vaccination strategy.

**Secondary prevention.** Early molecular diagnosis is the only meaningful secondary measure, and its benefit is limited to avoiding harmful empiric treatment, starting cardiac surveillance and ending the diagnostic odyssey. It does not change the neurological outcome with current therapy.

**Tertiary prevention.** Aggressive management of fever and intercurrent infection is the one rational, mechanism-based measure, since febrile illness precedes decompensation in multiple reports. Its efficacy has not been tested. Seizure action plans, aspiration precautions, nutritional support by gastrostomy and echocardiographic surveillance complete the list.

**Screening.** No newborn or population screening is feasible, because no biochemical analyte reliably marks the disease. Genetic screening is limited to prenatal diagnosis and preimplantation genetic testing in families with a known variant.

**Counselling.** For a de novo dominant variant, recurrence risk to siblings is low but above background, because parental germline mosaicism cannot be excluded. For the biallelic recessive form, recurrence risk is 25% with carrier testing available for both parents. The affected individual's reproductive risk is 50% for the dominant form, although few patients reach reproductive age. Counselling must state that although the disease is mitochondrial in its cell biology, inheritance is nuclear, so maternal inheritance and mtDNA heteroplasmy counselling do not apply.

**Public health and environmental interventions.** Not applicable. **Prophylaxis.** None established.

## 14. Other species and natural disease

**Taxonomy and orthologs.** Species identity values are in Finding 11. NCBI Taxon identifiers: *Macaca mulatta* 9544, *Canis lupus familiaris* 9615, *Bos taurus* 9913, *Rattus norvegicus* 10116, *Sus scrofa* 9823, *Felis catus* 9685, *Mus musculus* 10090, *Gallus gallus* 9031, *Danio rerio* 7955, *Xenopus tropicalis* 8364, *Drosophila melanogaster* 7227, *Caenorhabditis elegans* 6239, *Saccharomyces cerevisiae* 4932. Human gene NCBI Gene 10059, mouse MGI:1921256, rat RGD:620416, fly Gene 42809, worm Gene 179433, yeast Gene 850714.

**Breed.** Not applicable. No VBO breed association exists.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None recorded. OMIA contains no naturally occurring DNM1L disease in any animal species. This is a real absence: a de novo dominant-negative allele in a gene this constrained would be lethal or non-viable in a breeding population, so there is no veterinary counterpart and no veterinary relevance.

**Comparative biology.** Identity from 93.9% (mouse) to 100% (macaque) means the mechanism is conserved and model findings transfer well at the protein level. Conservation extends to yeast, where human DNM1L variants are tested by complementation of the dnm1 null. The limitation is that fission is dispensable for yeast and fly viability in ways it is not for mammalian brain development, so the organismal phenotype does not transfer.

**Transmission.** Not applicable. EMPF1 has no zoonotic potential and no cross-species susceptibility.

## 15. Model organisms

| Model | Type | Recapitulates | Does not recapitulate |
|---|---|---|---|
| *Dnm1l*-/- mouse | mammalian, knockout | Embryonic lethality, brain developmental defect | Dominant-negative mechanism, epilepsy, postnatal course |
| *Dnm1l*+/- mouse | mammalian, knockout | Mild retinal mitochondrial elongation | Any neurological disease; mice are normal |
| Astrocyte conditional KO | mammalian, conditional | Cortical disorganisation, glial reactivity, distal mitochondrial loss | Seizures, dominant mechanism |
| Muscle conditional KO | mammalian, conditional | Cardiomyopathy, nucleoid clustering, mosaic respiration | CNS phenotype |
| Drp1ABCD isoform KO | mammalian, isoform-specific | Ectopic dendrites, altered sensorimotor gating | Fission-dependent phenotype |
| Drosophila humanised rescue | invertebrate, transgenic | Allele-specific severity ranking | Mammalian brain phenotype |
| Yeast complementation | fungal, cellular | Catalytic loss of function | Dominant negative, multicellular phenotype |
| Patient fibroblasts | in vitro, human | Organelle elongation, bioenergetic defect, nucleoid misdistribution | Neuronal and synaptic phenotype |
| DRP1-K38A overexpression | in vitro | Canonical dominant-negative reference, giant mitochondria | Germline heterozygous dosage |

Resources: MGI:1921256, IMPC, KOMP, IMSR for mouse; RGD:620416 for rat; FlyBase for *Drp1*; WormBase for *drp-1*; SGD for *DNM1*; Cellosaurus holds no dedicated EMPF1 line.

<i class="fa-solid fa-triangle-exclamation"></i> **The main gap in the field: there is no knock-in mouse carrying a patient allele.** Every available mouse is a knockout or conditional knockout, which models loss of function, while the human disease is dominant negative. A knock-in of R403C or of a G-motif residue such as G39 or D146 would be the right model and does not exist. **iPSC-derived neurons and cortical organoids have not been reported for EMPF1**, which is the second gap, since the disease is neuronal and fibroblasts cannot report on dendritic fission bursts or nucleoid spacing along axons.

---

## Evidence base

Classified by evidence source type. Quotes are verbatim from the cited abstracts.

### Human clinical

| PMID | What it contributes | Verbatim support |
|---|---|---|
| [42687971](https://pubmed.ncbi.nlm.nih.gov/42687971/) | 18-patient cohort, phenotype frequencies, domain geography | "Literatures review confirmed DNM1L variants are predominantly missense, with the middle domain as a hotspot." |
| [42381493](https://pubmed.ncbi.nlm.nih.gov/42381493/) | Pooled 81-patient domain analysis, exclusion of haploinsufficiency | "Within the total cohort of 81 patients (including our case), de novo variants were predominant (74.1%), with R403C representing a major mutational hotspot (28.4%)"; "The preserved protein expression level excludes haploinsufficiency, consistent with a dominant-negative mechanism." |
| [17460227](https://pubmed.ncbi.nlm.nih.gov/17460227/) | Index case, defines the neonatal tier | "We report on a newborn girl with microcephaly, abnormal brain development, optic atrophy and hypoplasia, persistent lactic acidemia, and a mildly elevated plasma concentration of very-long-chain fatty acids." |
| [27145208](https://pubmed.ncbi.nlm.nih.gov/27145208/) | Defines the later-onset tier and the dominant-negative mechanism of R403C | "we report identical novel missense mutations in DNM1L in two unrelated probands who experienced normal development for several years before presenting with refractory focal status epilepticus and subsequent rapid neurological decline"; "our R403C mutation, which resides in the assembly region of DRP1, acts by a dominant-negative mechanism and reduces oligomerization, mitochondrial fission activity, and mitochondrial recruitment of DRP1" |
| [27328748](https://pubmed.ncbi.nlm.nih.gov/27328748/) | Biallelic recessive family, normal peroxisomal biochemistry | "we described a recessive disease caused by DNM1L mutations, with a clinical phenotype resembling mitochondrial disorders but without any biochemical features typical of these syndromes (lactic acidosis, respiratory chain complex deficiency) or indicating a peroxisomal disorder"; "DNM1L is the most important mediator of mitochondrial fission, with a role also in peroxisome division" |
| [30767894](https://pubmed.ncbi.nlm.nih.gov/30767894/) | Treatment failure across the full escalation; differential diagnosis | "Disease progressed from one hemisphere to the other despite anti-seizure medications, hemispherectomy, vagus nerve stimulator, ketogenic diet, and immunomodulators."; "Differential diagnosis included mitochondrial disease, Rasmussen's encephalitis, and autoimmune encephalitis." |
| [33902225](https://pubmed.ncbi.nlm.nih.gov/33902225/) | Three R403C patients, infectious prodrome, treatment failure, imaging course | Reports 14 pooled R403C cases, 8 with infection before seizure onset, all refractory, 5 deaths. |
| [30939602](https://pubmed.ncbi.nlm.nih.gov/30939602/) | Sudden-onset status epilepticus after mild speech delay | Describes a 3-year-old with acute refractory status epilepticus and very poor neurological outcome from the identical de novo p.R403C. |
| [29877124](https://pubmed.ncbi.nlm.nih.gov/29877124/) | Adolescent presentation, paroxysmal dystonia | "This now includes progressive paroxysmal dystonia and adolescent-onset super-refractory myoclonic status epilepticus contributing to strikingly rapid and progressive cortical atrophy and death." |
| [36212643](https://pubmed.ncbi.nlm.nih.gov/36212643/) | Oldest reported patient, p.Thr59Asn, reduced DRP1 protein | "Unexpectedly, Western blotting disclosed profound decrease of DNM1L expression, probably related to the degradation of DNM1L complexes." |
| [30850373](https://pubmed.ncbi.nlm.nih.gov/30850373/) | First GED-domain disease variant, 27-year-old | "To our knowledge, not only is this the first report of a disease-causing variant in the GED domain in humans, but this is also the oldest living individual reported with EMPF1." |
| [26604000](https://pubmed.ncbi.nlm.nih.gov/26604000/) | Second reported patient; fibroblast confocal diagnosis | "confocal microscopy of patient fibroblasts showed striking hyperfusion of the mitochondrial network" |
| [33387674](https://pubmed.ncbi.nlm.nih.gov/33387674/) | Sensory neuropathy presentation | "DNM1L-related sensory neuropathy as the predominant underlying feature without motor neuron involvement, which resulted in severe muscular atrophy and generalized dystonia." |
| [30801875](https://pubmed.ncbi.nlm.nih.gov/30801875/) | Muscle histopathology, yeast validation | "we identified five de novo dominant DNM1L variants, the pathogenicity of which was validated in a yeast model" |
| [28969390](https://pubmed.ncbi.nlm.nih.gov/28969390/) | Allelic OPA5, resolves the locus question | "we identified dominant mutations in DNM1L on chromosome 12p11.21 in three large families with isolated optic atrophy, including the two families that defined the OPA5 locus on chromosome 19q12.1-13.1, the existence of which is denied by the present study." |
| [41765652](https://pubmed.ncbi.nlm.nih.gov/41765652/) | Prenatal-lethal end of the spectrum | "DNM1L gene c.185C>T(p.Pro62Leu), a likely pathogenic variant, was a de novo variant" |
| [42877153](https://pubmed.ncbi.nlm.nih.gov/42877153/) | Only reported experimental intervention | "Conventional therapies, including antiepileptic drugs and the ketogenic diet, exhibit limited efficacy." |
| [28667181](https://pubmed.ncbi.nlm.nih.gov/28667181/) | Parallel disease in the paralog DNM1, germline mosaicism precedent | "We identified 19 patients with de novo mutations in DNM1 and a sibling pair who had an inherited mutation from a mosaic parent." |

### In vitro and patient-derived cells

| PMID | What it contributes | Verbatim support |
|---|---|---|
| [36763487](https://pubmed.ncbi.nlm.nih.gov/36763487/) | The core cellular phenotype | "In addition to elongated mitochondrial morphology and lack of fission, patient cells display lower coupling efficiency, increased proton leak and upregulation of glycolysis."; "Peroxisomes show a severely elongated morphology in patient cells, which is associated with reduced respiration when cells are reliant on fatty acid oxidation."; "Metabolomic analyses revealed impaired methionine cycle and synthesis of pyrimidine nucleotides." |
| [31868880](https://pubmed.ncbi.nlm.nih.gov/31868880/) | p.Asp146Asn phenocopies K38A | "Patient's fibroblasts show hyperfused/balloon-like giant mitochondria, highlighting the importance of D146 residue for DRP1 function." |
| [42777858](https://pubmed.ncbi.nlm.nih.gov/42777858/) | Toxicity transfer to wild-type DRP1 | Co-expression of wild-type and mutant Drp1 caused defects of similar magnitude to mutant alone, showing the mutant confers toxicity to wild-type protein. |
| [34815439](https://pubmed.ncbi.nlm.nih.gov/34815439/) | Nucleoid misdistribution in human DRP1-mutant cells | "we found that primary cells bearing disease-associated mutations in the fission proteins DRP1 and MYH14 show altered nucleoid distribution, and acute enrichment of enlarged nucleoids near the nucleus" |
| [27076521](https://pubmed.ncbi.nlm.nih.gov/27076521/) | Adaptor logic, MiD51 suppresses MFF-driven GTPase activity | "our data indicates that Mff and MiD51 regulate Drp1 in specific ways to promote mitochondrial fission." |
| [29158231](https://pubmed.ncbi.nlm.nih.gov/29158231/) | ER as the oligomerisation platform | "Our results suggest that ER can function as a platform for Drp1 oligomerization, and that ER-associated Drp1 contributes to mitochondrial division." |
| [36827981](https://pubmed.ncbi.nlm.nih.gov/36827981/) | Available DRP1 chemistry is inhibitory | "we exploit high-content live-cell imaging to screen for mitochondrial fission inhibitors and have developed a covalent compound, mitochondrial division inhibitor (MIDI)" |
| [24231356](https://pubmed.ncbi.nlm.nih.gov/24231356/), [23813973](https://pubmed.ncbi.nlm.nih.gov/23813973/), [29726929](https://pubmed.ncbi.nlm.nih.gov/29726929/) | P110-TAT and mdivi-1 developed for diseases of excessive fission | "mdivi-1, an inhibitor of the mitochondrial fission GTPase DRP1, rescues mitochondrial morphology defects and suppresses the impairment in neurite outgrowth" |

### Model organism

| PMID | What it contributes | Verbatim support |
|---|---|---|
| [22387883](https://pubmed.ncbi.nlm.nih.gov/22387883/) | Mouse null and heterozygote phenotypes, the argument against haploinsufficiency | "homozygote Drp1 knockout mice are embryonic lethal due to reduced mitochondrial fission, and that this reduced fission leads to developmental defects in the brain. In contrast, heterozygote Drp1 knockout mice appear to be normal in terms of lifespan, fertility, and viability" |
| [40899994](https://pubmed.ncbi.nlm.nih.gov/40899994/) | Astrocyte conditional knockout | "astrocyte-specific conditional deletion of Drp1 induces astrocyte reactivity and disrupts astrocyte organization in the cortex" |
| [25348719](https://pubmed.ncbi.nlm.nih.gov/25348719/) | Nucleoid clustering and mosaic respiration in heart | "The Drp1 ablation in heart and primary cultured cardiomyocytes resulted in severe mtDNA nucleoid clustering and led to mosaic deficiency of mitochondrial respiration" |
| [30318410](https://pubmed.ncbi.nlm.nih.gov/30318410/) | Fission inside LTP induction | "NMDAR-dependent LTP induction prompted a rapid burst of dendritic mitochondrial fission and elevations of mitochondrial matrix Ca2+. The fission burst was triggered by cytosolic Ca2+ elevation and required CaMKII, actin, and Drp1, as well as dynamin 2" |
| [31603426](https://pubmed.ncbi.nlm.nih.gov/31603426/) | Brain-specific isoform function independent of division | "Drp1ABCD loss promotes the formation of ectopic dendrites in neurons and enhanced sensorimotor gating behavior in mice." |
| [26931468](https://pubmed.ncbi.nlm.nih.gov/26931468/) | Drosophila humanised rescue discriminates alleles | "We find that human wild-type DNM1L rescues the lethality as well as specific phenotypes associated with the loss of Drp1 in Drosophila. Neither the p.A395D variant nor the novel variant p.G350R rescue lethality or other phenotypes." |
| [36383603](https://pubmed.ncbi.nlm.nih.gov/36383603/) | Nucleoid trafficking cooperates with fission | "mitochondrial fission and nucleoid trafficking cooperatively determine the size, number, and distribution of nucleoids in mitochondrial network, which should modulate respiratory complex formation." |

### Structural and computational

| PMID / resource | What it contributes | Verbatim support |
|---|---|---|
| [29899447](https://pubmed.ncbi.nlm.nih.gov/29899447/) | Cryo-EM of the GTP-driven power stroke | "We report that GTP induces a marked elongation and rotation of the GTPase domain, bundle-signalling element and connecting hinge loops of DRP1." |
| [40104946](https://pubmed.ncbi.nlm.nih.gov/40104946/) | Three-pathway model converging on Mff-mediated ring assembly | Describes three initiation pathways followed by a shared second step in which Mff mediates assembly of a contractile Drp1 ring. |
| PDB 4BEJ | Structural template for the burial and P-loop distance tests | Experimental human DRP1, nucleotide-free, chains A-D, residues 1-705. |
| UniProt O00429 | Domain and motif boundaries, PTM sites, GO terms, tissue specificity | "Ubiquitously expressed with highest levels found in skeletal muscles, heart, kidney and brain. Isoform 1 is brain-specific... Isoform 6 is expressed in neurons" |
| ClinVar, gnomAD, HPO, Orphanet, Ensembl, HPA | The quantitative basis for Findings 1, 2, 6, 7, 10, 11, 12 | Queried 2026-12-07 through NCBI E-utilities, the gnomAD GraphQL API, ontology.jax.org, api.orphadata.com, the Ensembl REST API and the HPA search API. |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Circularity in the variant analyses.** The G-motif, burial and P-loop distance tests all use ClinVar classification as the outcome. A variant in a known hotspot is more likely to have been classified pathogenic by a submitter already applying PM1. These are therefore not three independent tests of the same claim, and the G-motif odds ratio of 34.2 is partly a measure of how curators already think.

<i class="fa-solid fa-triangle-exclamation"></i> **Small denominators.** The G-motif test rests on 15 classified missense variants inside the motifs. The biochemistry contrast rests on 10 peroxisomal assessments, which is why its confidence interval runs from 1.05 to 541. The clinical frequencies come from a single 18-patient cohort plus pooled case reports.

<i class="fa-solid fa-triangle-exclamation"></i> **Wrong structural template for the interface test.** PDB 4BEJ is a nucleotide-free crystal form. The null interface result (OR 1.58, CI 0.36 to 5.44) means the crystal-packing contacts in this form do not capture the functional stalk interface, so the hypothesis remains untested rather than refuted at the biological level.

<i class="fa-solid fa-triangle-exclamation"></i> **Publication bias in the clinical picture.** Mild and adult cases are almost certainly under-reported, and the Orphanet prevalence of 11 families is roughly sevenfold below the current published count. The absence of a specific ICD code prevents correcting this from registries.

<i class="fa-solid fa-triangle-exclamation"></i> **No omics datasets.** No EMPF1 transcriptomic, proteomic, lipidomic or single-cell dataset exists in GEO or PRIDE, so the molecular profiling subsections are thin by necessity. The GTEx expression comparison could not be completed, because the API returned no rows for DNM1L or any comparator gene, so the brain-selectivity argument rests on the Human Protein Atlas classification alone.

<i class="fa-solid fa-triangle-exclamation"></i> **Inferred steps in the causal chain.** Steps 6, 7, 9 and 11 are inferred for human neurons from rodent and non-neuronal evidence. Nucleoid clustering with mosaic respiration is demonstrated in cardiomyocytes and muscle, not in human neurons. The LTP fission burst is demonstrated in rodent hippocampus. The energetic account of the febrile trigger is a hypothesis consistent with the clinical pattern, not a measurement.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Why do middle-domain alleles produce higher mortality than GTPase-domain alleles when both are dominant negative? Why does the same gene produce isolated optic atrophy (OPA5) in some families and lethal encephalopathy in others? Does any patient-derived neuron show the predicted nucleoid spacing defect?

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Knock-in mouse carrying a patient allele.** Generate *Dnm1l*<sup>R403C/+</sup> or a G-motif knock-in such as G39 or D146. This is the single highest-value missing experiment, since every existing mouse models loss of function while the disease is dominant negative. Read-outs: seizure threshold after hyperthermia challenge, nucleoid spacing in cortical neurons by STED or expansion microscopy, cortical volume over time.

<i class="fa-solid fa-microscope"></i> **2. iPSC-derived cortical neurons and organoids from patients.** Test directly whether the dendritic fission burst (step 9) and distal nucleoid spacing (steps 5 to 7) fail in human neurons. Fibroblasts cannot report on either. Pair with multi-electrode array recording to ask whether network excitability is already abnormal at baseline.

<i class="fa-solid fa-dna"></i> **3. Allele-selective antisense oligonucleotide against the mutant transcript.** R403C covers 28.4% of pooled cases, which makes a single ASO relevant to roughly a quarter of patients. Test in patient fibroblasts first for restoration of mitochondrial morphology and coupling efficiency, then in the knock-in mouse from experiment 1. The rationale rests on the normal phenotype of heterozygous *Dnm1l* knockout mice.

<i class="fa-solid fa-magnifying-glass"></i> **4. Remap the 186 DNM1L missense VUS onto the cryo-EM filament structure.** The interface hypothesis was tested on the wrong template. Repeat the interface enrichment test on the GTP-bound DRP1-MID49 filament ([PMID: 29899447](https://pubmed.ncbi.nlm.nih.gov/29899447/)) and on the assembled constricted ring. A positive result would add a second computable triage feature for the middle domain, where 48 VUS currently sit unresolved.

<i class="fa-solid fa-heart-pulse"></i> **5. Prospective trial of aggressive fever control.** The febrile trigger is documented across several independent reports and is the only modifiable factor identified. A prospective protocol with scheduled antipyretics and a low threshold for admission during intercurrent illness, measured against historical decompensation rates, is feasible within an existing rare-disease network despite the small numbers.

<i class="fa-solid fa-vial"></i> **6. Test the metabolomic signature in patient plasma and CSF.** The impaired methionine cycle and reduced pyrimidine nucleotide synthesis found in fibroblasts ([PMID: 36763487](https://pubmed.ncbi.nlm.nih.gov/36763487/)) have never been measured in patient fluids. If they transfer, they would be the first circulating biomarker for a disease that currently has none, and would fill the gap left by normal VLCFA and frequently normal lactate.

<i class="fa-solid fa-database"></i> **7. Submit a specific ICD-11 extension code request.** Both current ICD mappings are NTBT, which means every EMPF1 case is invisible in registry data. Without a specific code, prevalence, incidence and survival for this disease will stay unmeasurable.


## Artifacts

- [OpenScientist final report](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 10](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_10.json)
![OpenScientist plot 10](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_10.png)
- [OpenScientist plot 11](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_11.json)
![OpenScientist plot 11](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_11.png)
- [OpenScientist plot 2](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_8.png)
- [OpenScientist plot 9](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_9.json)
![OpenScientist plot 9](DNM1L-Related_Encephalopathy_Due_To_Mitochondrial_And_Peroxisomal_Fission_Defect-deep-research-openscientist_artifacts/provenance_plot_9.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 37 |
| On topic | 25 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 211 |
| Resolved | 205 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 50 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 17 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013726` (2 mentions) - the report calls it "MONDO"; MONDO calls it **encephalopathy, lethal, due to defective mitochondrial peroxisomal fission 1**
- `HP:0002529` (2 mentions) - the report calls it "Sustained status epilepticus **leads to** excitotoxic neuronal loss", "Neuronal loss in central nervous system"; HP calls it **Neuronal loss in central nervous system**
- `DOID:0070347` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **encephalopathy due to defective mitochondrial and peroxisomal fission 1**
- `HP:0000648` (1 mention) - the report calls it "Frequent, Orphanet"; HP calls it **Optic atrophy**
- `HP:0000639` (1 mention) - the report calls it "Frequent"; HP calls it **Nystagmus**
- `HP:0000486` (1 mention) - the report calls it "Occasional"; HP calls it **Strabismus**
- `HP:0010553` (1 mention) - the report calls it "Occasional"; HP calls it **Oculogyric crisis**
- `HP:0003202` (1 mention) - the report calls it "Occasional"; HP calls it **Skeletal muscle atrophy**
- `HP:0002650` (2 mentions) - the report calls it "Occasional"; HP calls it **Scoliosis**
- `HP:0012707` (2 mentions) - the report calls it "Frequent"; HP calls it **Elevated brain lactate level by MRS**
- `HP:0012103` (1 mention) - the report calls it "Very frequent 99-80%, the only term in that class"; HP calls it **Abnormality of the mitochondrion**
- `HP:0012569` (1 mention) - the report calls it "Occasional"; HP calls it **Delayed menarche**
- `HP:0002381` (1 mention) - the report calls it "Occasional"; HP calls it **Aphasia**
- `HP:0001288` (1 mention) - the report calls it "Occasional"; HP calls it **Gait disturbance**
- `HP:0410263` (1 mention) - the report calls it "Frequent"; HP calls it **Brain imaging abnormality**
- `GO:0048471` (1 mention) - the report calls it "where clustered nucleoids accumulate"; GO calls it **perinuclear region of cytoplasm**
- `HP:0000006` (1 mention) - the report calls it "de novo missense, the large majority"; HP calls it **Autosomal dominant inheritance**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `CHEBI:28342` (1 mention) - CHEBI does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001250` (2 mentions) - the report calls it "Epilepsy / seizure"; HP calls it **Seizure**, and lists "Epileptic seizure" among its other names
- `HP:0032867` (2 mentions) - the report calls it "Super-refractory status epilepticus"; HP calls it **Refractory status epilepticus**
- `HP:0000007` (1 mention) - the report calls it "biallelic loss of function"; HP calls it **Autosomal recessive inheritance**, and lists "biallelic_autosomal" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0002529` - called "Sustained status epilepticus **leads to** excitotoxic neuronal loss", "Neuronal loss in central nervous system"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `RGD`.