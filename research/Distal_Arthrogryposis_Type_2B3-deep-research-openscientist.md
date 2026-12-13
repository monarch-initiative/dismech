---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T13:22:38.504222'
end_time: '2026-12-05T14:10:54.066507'
duration_seconds: 2895.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Distal Arthrogryposis Type 2B3
  mondo_id: MONDO:0032751
  category: Mendelian
  causal_genes: MYH3
  omim_id: OMIM:618436
  synonyms: arthrogryposis, distal, type 2B3 (Sheldon-Hall); DA2B3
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
provider_job_id: eac599d6-ebd0-4236-8aa7-432936374a9a
provider_job_url: https://www.openscientist.io/job/eac599d6-ebd0-4236-8aa7-432936374a9a
run_metadata:
  job_id: eac599d6-ebd0-4236-8aa7-432936374a9a
citation_count: 39
reference_validation:
  total_references: 39
  verified: 39
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 49
  quotes_valid: 49
  relevance_assessed: 39
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 107
  verified: 100
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 28
  labels_mismatched: 14
  mislabelled_terms:
  - term_id: MONDO:0032751
    reported_labels:
    - MONDO
    - DA2B3
    ontology_label: arthrogryposis, distal, type 2B3
  - term_id: MONDO:0008338
    reported_labels:
    - CPSFS1A
    ontology_label: contractures, pterygia, and spondylocarpotarsal fusion syndrome
      1A
  - term_id: GO:0030326
    reported_labels:
    - IC
    ontology_label: embryonic limb morphogenesis
  - term_id: GO:0060325
    reported_labels:
    - IC
    ontology_label: face morphogenesis
  - term_id: GO:0003009
    reported_labels:
    - IMP
    ontology_label: skeletal muscle contraction
  - term_id: GO:0046034
    reported_labels:
    - IMP
    ontology_label: ATP metabolic process
  - term_id: GO:0006936
    reported_labels:
    - IBA
    ontology_label: muscle contraction
  - term_id: GO:0030049
    reported_labels:
    - TAS
    ontology_label: muscle filament sliding
  - term_id: GO:0030048
    reported_labels:
    - NAS
    ontology_label: actin filament-based movement
  - term_id: GO:0045214
    reported_labels:
    - NAS
    ontology_label: sarcomere organization
  - term_id: GO:0007517
    reported_labels:
    - TAS
    ontology_label: muscle organ development
  - term_id: UBERON:0002410
    reported_labels:
    - Extraocular muscle
    ontology_label: autonomic nervous system
  - term_id: UBERON:0001570
    reported_labels:
    - Masticatory (jaw-closing) muscle
    ontology_label: inferior pharyngeal constrictor
  - term_id: MONDO:0032752
    reported_labels:
    - DA2B4, *TPM2
    ontology_label: developmental and epileptic encephalopathy, 75
  labels_variant: 7
  unresolvable_prefixes:
  - OMIM
  - NCBIGene
  - ORPHA
  - MGI
  - RGD
  - UniProtKB
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 19
artifact_sources:
  openscientist_artifacts_zip: 19
artifacts:
- filename: final_report.html
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_8.json
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_8.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
- filename: provenance_plot_8.png
  path: Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_8.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 8
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Distal Arthrogryposis Type 2B3
- **MONDO ID:** MONDO:0032751 (if available)
- **Causal gene(s):** MYH3
- **OMIM:** OMIM:618436
- **Synonyms:** arthrogryposis, distal, type 2B3 (Sheldon-Hall); DA2B3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Distal Arthrogryposis Type 2B3** covering all of the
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

# Distal arthrogryposis type 2B3 (MONDO:0032751, OMIM:618436, MYH3)

A disease knowledge base report assembled from literature search, ClinVar, gnomAD v4, HPO, QuickGO, AlphaFold, the Alliance of Genome Resources and ClinicalTrials.gov. Five investigation iterations, ten recorded findings, 44 papers reviewed. Data retrieved 2026-12-05.

## Summary

**Distal arthrogryposis type 2B3 (DA2B3) is caused by heterozygous missense variants in *MYH3*** (HGNC:7573, NCBIGene:4621, ENSG00000109063, UniProt P11055, chromosome 17p13.1), the gene encoding embryonic myosin heavy chain (MyHC-emb). The disease name is a serial number that does not name its gene, and the Sheldon-Hall phenotype it describes is genetically heterogeneous: OMIM splits DA2B into four entries by causal gene, DA2B1/*TNNI2* (601680), DA2B2/*TNNT3* (618435), **DA2B3/*MYH3* (618436)**, and DA2B4/*TPM2* (618437). Everything in this report refers to the *MYH3* subtype. *MYH3* also causes distal arthrogryposis type 2A (Freeman-Sheldon syndrome, MONDO:0008675, OMIM 193700), distal arthrogryposis type 1 (108120), multiple pterygium syndrome, and the contractures-pterygia-spondylocarpotarsal fusion syndromes CPSFS1A and CPSFS1B (MONDO:0008338).

Three computational results define the molecular picture. Pathogenic missense variants concentrate in the myosin motor domain: 35 of 43 ClinVar pathogenic/likely pathogenic missense substitutions (81.4%) fall in residues 85-778, which span 35.8% of the 1,940-residue protein, a 2.28-fold enrichment with one-sided binomial p = 1.13 × 10⁻⁹. All nine ClinVar missense variants carrying the explicit DA2B3 condition label lie inside the head. The dominant mechanism is gain of function or dominant negative, not haploinsufficiency: gnomAD v4 contains 288 distinct putative loss-of-function *MYH3* variants on 606 alleles in a population with no arthrogryposis ascertainment, giving pLI = 1.06 × 10⁻¹⁸ and LOEUF 0.632, while missense is constrained at Z = 4.57. Eight of the ten DA2B3-labelled pathogenic alleles are absent from 1.6 million gnomAD alleles. The practical consequence for variant curation is that **PVS1 must not be applied to *MYH3* for a dominant DA2B3 indication**, while PM2 is well supported for the recurrent motor-domain missense alleles.

The natural history follows from the expression window. *MYH3* is transcribed in embryonic and fetal skeletal muscle and switches off within weeks of birth, persisting only in extraocular muscles, jaw-closing muscles and intrafusal spindle fibres ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)). Muscle biopsies from four patients with *MYH3* distal arthrogryposis showed no detectable embryonic isoform, confirming normal developmental downregulation ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)). The mutant protein therefore acts only in utero: a defective fetal motor stiffens muscle, reduces fetal movement during the period when joints are being modelled, and leaves fixed contractures at birth that do not progress. After birth there is no molecular target. That explains why all 20 registered arthrogryposis trials test devices, rehabilitation or surveys and none tests a drug, a biological or a genetic intervention, and why management is serial casting, therapy, orthopaedic surgery and a non-triggering difficult-airway anaesthetic plan.

---

## 1. Disease information

### Overview

DA2B3 is a non-progressive congenital contracture syndrome of the distal limbs with a characteristic facial appearance. It is the *MYH3*-caused subset of Sheldon-Hall syndrome (SHS, distal arthrogryposis type 2B), the most common of the distal arthrogryposes. Affected individuals are born with camptodactyly, ulnar deviation of the hands, overlapping fingers, adducted thumbs, and foot deformity (talipes equinovarus or vertical talus), together with a triangular face, downslanted palpebral fissures and a narrow mouth. Cognition is normal. Toydemir et al. first showed *MYH3* mutations cause both Freeman-Sheldon syndrome and "nearly one-third of all cases of Sheldon-Hall syndrome" ([PMID: 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/)).

Stevenson's review describes the clinical entity: "Sheldon-Hall syndrome (SHS) is a rare multiple congenital contracture syndrome characterized by contractures of the distal joints of the limbs, triangular face, downslanting palpebral fissures, small mouth, and high arched palate" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)).

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0032751 |
| OMIM | 618436 (arthrogryposis, distal, type 2B3) |
| Causal gene | *MYH3*, HGNC:7573, NCBIGene:4621, ENSG00000109063, UniProt P11055 |
| Transcript | NM_002470.4 |
| Locus | 17p13.1, GRCh38 chr17:10,628,526-10,657,309 |
| Orphanet | ORPHA:1146 (distal arthrogryposis type 2B / Sheldon-Hall syndrome), gene-agnostic |
| ICD-10 | Q74.3 (arthrogryposis multiplex congenita) |
| ICD-11 | LB98.2 / LD24.2 region (congenital contractures); no DA2B3-specific code |
| MeSH | D001176 (Arthrogryposis); no DA2B3-specific descriptor |
| SNOMED CT | 254100005 (arthrogryposis multiplex congenita); no gene-specific concept |

<i class="fa-triangle-exclamation"></i> ICD-10, ICD-11, MeSH and SNOMED have no code at the resolution of DA2B3. Coding collapses to arthrogryposis multiplex congenita, so administrative claims data cannot identify this subtype.

### Synonyms

Arthrogryposis, distal, type 2B3; DA2B3; Sheldon-Hall syndrome, *MYH3*-related; distal arthrogryposis type 2B (*MYH3*). Historical names applied to the broader SHS phenotype include "distal arthrogryposis type IIB" and "Freeman-Sheldon syndrome variant" (the latter is misleading and should be avoided).

### Data provenance

All phenotype, variant and constraint data in this report come from aggregated disease-level and population-level resources: OMIM, Orphanet, HPO, ClinVar, gnomAD v4, QuickGO, Alliance of Genome Resources, ClinicalTrials.gov, and the peer-reviewed case literature. No electronic health record or individual-patient dataset was available. Where a frequency is cited, its denominator is stated.

---

## 2. Etiology

### Causal factors

DA2B3 is a monogenic Mendelian disorder. The cause is a heterozygous missense variant in *MYH3*, almost always in the myosin motor domain, acting by gain of function or dominant negative on the fetal thick filament. There is no infectious, toxic or multifactorial contribution to this entity.

### Genetic risk factors

The causal variants are the risk factors. The ClinVar pathogenic/likely pathogenic missense variants labelled DA2B3 are p.Thr178Ile (c.533C>T), p.Lys235Glu, p.Ser261Phe, p.Met516Thr, p.Pro542Thr, p.Tyr583Ser, p.Pro601Arg, p.Arg672Cys (c.2014C>T) and p.Arg672His (c.2015G>A). Across the whole *MYH3* allelic series, three residues dominate: "MYH3 mutations were found in 43/46 (93%) kindreds, with three mutations (p.T178I, p.R672C, and p.R672H) explaining 39/43 (91%) of cases" ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)).

A parent with the variant transmits it at 50%. De novo occurrence is common in simplex cases.

<i class="fa-circle-question"></i> **Modifier genes: no data.** No modifier locus has been mapped for DA2B3. The variable expressivity reported within families is unexplained. Candidate modifiers would plausibly be the other sarcomeric genes of the same contractile unit (*TNNI2*, *TNNT3*, *TPM2*, *MYBPC1*) and the adult myosin genes *MYH8*, *MYH1*, *MYH2*, *MYH4* that replace MyHC-emb, but no study has tested this.

### Environmental risk factors

<i class="fa-circle-xmark"></i> **Not applicable.** No toxin, lifestyle, occupational, dietary or infectious exposure has been associated with DA2B3. Parental age effects have not been reported. Sex does not affect risk (autosomal dominant, equal sex ratio).

The one environmental dimension with real content is negative and worth stating explicitly for the knowledge base: arthrogryposis as a *phenotype* has well-documented environmental causes, including congenital Zika virus infection ([PMID: 39082517](https://pubmed.ncbi.nlm.nih.gov/39082517/)), congenital Oropouche virus infection ([PMID: 40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/)) and, in cattle, grazing on sorghum regrowth ([PMID: 40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/)). None of these causes DA2B3. They are differential diagnoses of the contracture phenotype, not etiological contributors to the *MYH3* disease.

### Protective factors

<i class="fa-circle-xmark"></i> **None identified.** No protective allele, modifier or exposure is known. gnomAD shows no common *MYH3* variant with a plausible protective effect, and there is no population in which carriers are unaffected.

### Gene-environment interactions

<i class="fa-circle-xmark"></i> **None established for disease causation.** One gene-environment interaction matters clinically but acts after the disease exists: the response to anaesthetic agents. Patients with *MYH3* arthrogryposis show "an unpredictable response to muscle relaxants" ([PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/)), and malignant hyperthermia susceptibility has been suggested but, as stated in [PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/), "this has not been confirmed". This is a drug-genotype interaction in management, not in pathogenesis.

---

## 3. Phenotypes

### The annotated HPO set

DA2B3 carries only 13 HPO annotations against 80 for allelic Freeman-Sheldon syndrome. Five terms carry a frequency, all 3/3, and all trace to a single publication ([PMID: 31746383](https://pubmed.ncbi.nlm.nih.gov/31746383/)). The remaining seven derive from the OMIM clinical synopsis with no frequency.

{{figure:plot_2.png|caption=HPO annotation counts for DA2B3 (MONDO:0032751) against the other Sheldon-Hall subtypes and allelic MYH3 disorders. DA2B3 has 13 terms against 80 for Freeman-Sheldon syndrome, so phenotype frequencies must be borrowed from the gene-agnostic Sheldon-Hall literature.}}

| HPO term | ID | Type | Onset | Severity | Course | Frequency in DA2B3 |
|---|---|---|---|---|---|---|
| Camptodactyly | HP:0012385 | Physical manifestation | Congenital | Moderate to severe | Stable | 3/3 annotated |
| Adducted thumb | HP:0001181 | Physical manifestation | Congenital | Variable | Stable | 3/3 annotated |
| Ulnar deviation of the hand | HP:0009487 | Physical manifestation | Congenital | Moderate | Stable | 3/3 annotated |
| Downslanted palpebral fissures | HP:0000494 | Clinical sign | Congenital | Mild | Stable | 3/3 annotated |
| Narrow mouth | HP:0000160 | Clinical sign | Congenital | Mild to moderate | Stable | 3/3 annotated |
| Talipes equinovarus | HP:0001762 | Physical manifestation | Congenital | Moderate to severe | Stable, recurrence after treatment | Not annotated |
| Overlapping fingers | HP:0010557 | Physical manifestation | Congenital | Variable | Stable | Not annotated |
| Triangular face | HP:0000325 | Clinical sign | Congenital | Mild | Stable | Not annotated |
| Ptosis | HP:0000508 | Clinical sign | Congenital | Mild | Stable | Not annotated |
| Short stature | HP:0004322 | Physical manifestation | Childhood | Mild | Stable | Not annotated |
| Scoliosis | HP:0002650 | Physical manifestation | Childhood to adolescence | Variable | Progressive during growth | Not annotated |
| Hallux valgus | HP:0001822 | Physical manifestation | Childhood | Mild | Slowly progressive | Not annotated |
| Autosomal dominant inheritance | HP:0000006 | Inheritance | n/a | n/a | n/a | n/a |

### Additional features from the gene-agnostic Sheldon-Hall literature

Because the DA2B3 HPO entry is under-annotated, the defensible approach for a knowledge base is to attach the Sheldon-Hall clinical description to the gene-anchored core. Stevenson lists: "Other common clinical features of SHS include prominent nasolabial folds, high arched palate, attached earlobes, mild cervical webbing, short stature, severe camptodactyly, ulnar deviation, and vertical talus and/or talipes equinovarus" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). Mapped terms: Prominent nasolabial fold HP:0031811, High palate HP:0000218, Attached earlobe HP:0009908, Webbed neck HP:0000465, Vertical talus HP:0001838.

Two case reports extend the spectrum. A child with a novel pathogenic *MYH3* mutation presented with "the classical clinical features of SHS in association with unilateral carpal bone fusion and multiple vertebral fusions" ([PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/)), terms Carpal synostosis HP:0009702 and Vertebral fusion HP:0002948. That paper argues the finding "support[s] a role for MYH3 in both muscle and bone development, suggesting a phenotypic continuum in MYH3-related disorders".

### Phenotype overlap with the other distal arthrogryposes

Of the 12 DA2B3 phenotype terms, 8 are shared with DA1A, 6 with DA2A Freeman-Sheldon, 6 with DA2B1 (*TNNI2*), 6 with DA2B2 (*TNNT3*) and 5 with CPSFS1A. Between 50% and 67% of the annotated DA2B3 phenotype is shared with at least one differently-genotyped distal arthrogryposis, which is the quantitative reason the diagnosis requires sequencing: "The diagnosis of SHS is based on clinical criteria. Mutation analysis is useful to distinguish SHS from arthrogryposis syndromes with similar features (e.g. distal arthrogryposis 1 and Freeman-Sheldon syndrome)" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)).

The features annotated to Freeman-Sheldon but not DA2B3, the severe microstomia and whistling-face complex, are what separates the two *MYH3* phenotypes at the bedside.

### Laboratory abnormalities

<i class="fa-circle-xmark"></i> **No specific laboratory abnormality.** Creatine kinase is typically normal or mildly raised. There is no metabolic, haematological or biochemical marker of DA2B3. LOINC has no disease-specific panel.

### Quality of life

<i class="fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist for DA2B3 specifically. The closest evidence is a cohort of 114 children with arthrogryposis multiplex congenita in which 49 (43.0%) had distal arthrogryposis: "98% of participants with DA were independent ambulators" and "most children with DA were independent in self-care and transfers at the most recent follow-up" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)). Foot and ankle contractures affected 85.7% of the DA group. Functional impact is therefore concentrated in hand dexterity (camptodactyly, ulnar deviation, adducted thumb limiting grip and fine motor tasks) and in gait during childhood before foot correction, with proximal joints largely spared: "Children with DA had less involvement of the proximal joints than those in the two other groups."

---

## 4. Genetic and molecular information

### Causal gene

*MYH3*, embryonic myosin heavy chain (MyHC-emb), 1,940 amino acids, 41 coding exons, transcript NM_002470.4, protein P11055. OMIM gene entry 160720.

### Variant spectrum

ClinVar holds 2,031 *MYH3* records, of which 80 are Pathogenic and 85 Likely pathogenic (retrieved 2026-12-05). Among the 156 P/LP records the variant classes are 93 single-nucleotide variants, 34 deletions, 11 copy-number gains, 9 microsatellite, 4 duplications, 3 insertions, 1 copy-number loss and 1 indel. The deletions and copy-number changes are largely attributable to the recessive CPSFS allelic disorders and to contiguous events, not to dominant DA2B3.

{{figure:plot_1.png|caption=ClinVar pathogenic and likely pathogenic MYH3 missense variants mapped onto the myosin domain structure. 35 of 43 (81.4%) fall in the motor domain (residues 85-778), which spans 35.8% of the protein: a 2.28-fold enrichment, one-sided binomial p = 1.13e-9. All nine DA2B3-labelled missense variants lie inside the head.}}

### Population frequency and constraint

{{figure:plot_3.png|caption=gnomAD v4 constraint for MYH3 with population allele frequencies of recurrent distal arthrogryposis variants. Loss of function is tolerated (pLI = 1.06e-18, 288 pLoF variants on 606 alleles) while missense is constrained (Z = 4.57).}}

| Metric | Value |
|---|---|
| pLoF observed / expected | 130 / 238.0 = 0.546 |
| LOEUF (90% upper bound) | 0.632 |
| pLI | 1.06 × 10⁻¹⁸ |
| Missense observed / expected | 1853 / 2374.9 = 0.780 |
| Missense Z | 4.57 |
| Distinct pLoF variants in gnomAD v4 | 288 (606 alleles) |
| Recurrent nonsense alleles | p.Gln56Ter (AC 22), p.Gln1508Ter (AC 21) |

Eight of the ten ClinVar P/LP variants labelled DA2B3 are entirely absent from gnomAD v4 (allele number up to 1,614,266). The two present are singletons: p.Arg672His (AC 1, AF 6.8 × 10⁻⁷) and the splice-donor c.1581+1G>A (AC 1, AF 6.6 × 10⁻⁶). Matching was by exact HGVS cDNA across all 7,310 gnomAD v4 *MYH3* variants.

{{figure:plot_4.png|caption=Verification that DA2B3 pathogenic variants are absent from gnomAD v4, by exact HGVS cDNA matching across all 7,310 gnomAD MYH3 variants. Eight of ten are absent entirely, two are single alleles.}}

### Functional consequence

<i class="fa-circle-check"></i> **Gain of function or dominant negative, not haploinsufficiency.** Hundreds of ostensibly healthy gnomAD individuals carry a truncating *MYH3* allele, so a single null allele does not produce distal arthrogryposis. Biallelic loss of function instead produces the recessive CPSFS phenotypes: "Heterozygous variants in MYH3 have been identified to cause the dominantly-inherited distal arthrogryposis conditions, Freeman-Sheldon syndrome, Sheldon-Hall syndrome, and multiple pterygium syndrome. In contrast, MYH3 variants underlie both dominantly and recessively inherited Contractures, Pterygia, and Spondylocarpotarsal Fusion syndromes (CPSFS)" ([PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/)).

Dominant DA2B3 requires a motor-domain missense change that produces an actively abnormal myosin head incorporated into the fetal thick filament alongside wild-type protein. The Drosophila data confirm that heterozygous mutant myosin produces an abnormal mechanical phenotype: "Mechanical studies of indirect flight muscle fibers from DA1 heterozygotes revealed reduced power output along with increased stiffness and force production, compared to wild-type controls" ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)).

### ACMG/AMP curation rules for DA2B3

| Criterion | Applicability |
|---|---|
| PVS1 (null variant where LoF is the mechanism) | <i class="fa-circle-xmark"></i> **Do not apply** for a dominant DA2B3 indication. LoF is tolerated (pLI near zero, 288 pLoF variants in gnomAD). PVS1 remains appropriate for biallelic CPSFS. |
| PM2 (absent from population databases) | <i class="fa-circle-check"></i> Well supported: 8/10 DA2B3 alleles absent from 1.6 M gnomAD alleles. |
| PM1 (mutational hot spot / functional domain) | <i class="fa-circle-check"></i> Supported by the 2.28-fold motor-domain enrichment (p = 1.13 × 10⁻⁹) and by the recurrence of T178 and R672. |
| PS4 / PP1 | Applicable in multigenerational kindreds; segregation data exist for the recurrent alleles. |

### Somatic versus germline

Variants are germline. <i class="fa-dna"></i> Parental mosaicism is documented: "this is the first report in the medical literature of molecularly confirmed parental mosaicism for a MYH3 mutation causing FSS. Since proven somatic mosaicism after having an affected child is consistent with gonadal mosaicism, a significantly increased recurrence risk is advised" ([PMID: 26996280](https://pubmed.ncbi.nlm.nih.gov/26996280/)). No somatic *MYH3* driver role is described for this phenotype.

### Epigenetic information

<i class="fa-circle-question"></i> **No disease-specific epigenetic data.** No methylation episignature exists for DA2B3, and no ENCODE or Roadmap analysis addresses the *MYH3* locus in patients. What is known is the normal transcriptional control of the gene: a 4,230 bp promoter-enhancer region drives *Myh3* transcription, with Zeb1 repressing through a distal E-box and Tle3 acting upstream of Zeb1 ([PMID: 37392376](https://pubmed.ncbi.nlm.nih.gov/37392376/)). miR-501 inhibition "dramatically blunted the induction of embryonic myosin heavy chain (MYH3)" during regeneration ([PMID: 27707793](https://pubmed.ncbi.nlm.nih.gov/27707793/)). These are normal-biology findings, not disease mechanisms.

### Chromosomal abnormalities

<i class="fa-circle-xmark"></i> **Not a cause of DA2B3.** The copy-number records in the *MYH3* P/LP set reflect contiguous gene events and recessive alleles. Chromosomal microarray and karyotype are normal in DA2B3 and are not diagnostic tests for it.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> **Not applicable.** DA2B3 is fully explained by a germline *MYH3* variant. No environmental factor, lifestyle factor or infectious agent causes, triggers or modifies it. CTD lists no chemical-disease association for DA2B3.

The distinction matters for differential diagnosis rather than etiology. Acquired fetal akinesia from maternal infection produces a phenocopy: congenital Zika syndrome includes "congenital contractures (arthrogryposis and/or clubfoot)" ([PMID: 39082517](https://pubmed.ncbi.nlm.nih.gov/39082517/)), congenital Oropouche virus infection produces newborns with "severe microcephaly secondary to brain damage and arthrogryposis" ([PMID: 40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/)), and sorghum-associated arthrogryposis occurs in calves whose dams grazed sorghum stover ([PMID: 40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/)). In each the contractures arise from a neurogenic or toxic insult to fetal movement, not from a myosin defect, and each is accompanied by central nervous system findings absent in DA2B3.

---

## 6. Mechanism and pathophysiology

### The causal chain

1. A heterozygous **missense variant in *MYH3*** arises de novo or is inherited, almost always in the motor domain (residues 85-778); this **leads to** translation of a mutant embryonic myosin heavy chain in fetal skeletal muscle. *Demonstrated: human genetics, 81.4% motor-domain clustering, p = 1.13 × 10⁻⁹.*
2. The mutant heavy chain is **expressed alongside wild-type protein and incorporated into fetal thick filaments**, because a single null allele is tolerated in gnomAD while missense is constrained; this **results in** a mixed filament containing abnormal motors. *Inferred from gnomAD constraint (pLI = 1.06 × 10⁻¹⁸, missense Z = 4.57) plus the dominant inheritance pattern; the stoichiometry has not been measured in human fetal muscle.*
3. The altered residue **perturbs one of two functional modules of the myosin head**. *The mechanism branches here.*
   - **Branch A, chemomechanical coupling.** Thr178 (7.0 Å from the P-loop), Lys235 (2.7 Å from Switch I), Met516 (9.0 Å from the relay helix), Tyr583 (11.9 Å from the relay helix) and Arg672 (9.0 Å from the P-loop, 10.3 Å from the SH1-SH2 helix) sit on the elements that sense nucleotide state and transmit it to the lever arm; this **leads to** altered ATP hydrolysis and a disturbed power stroke.
   - **Branch B, actomyosin attachment.** Pro542 (17.3 Å from the cardiomyopathy loop) and Pro601 (15.5 Å from the cardiomyopathy loop, 15.7 Å from loop 2) sit near the actin-binding surface; this **leads to** altered actin affinity and detachment kinetics.
   *Computational: AlphaFold AF-P11055-F1-model_v6, motor-domain mean pLDDT 82.9. The per-residue assignment is supported; the global proximity test was not significant (p = 0.0699), see below.*
4. Both branches **converge on a slowed, more strongly actin-attached motor**: reduced ATPase and reduced in vitro motility with increased fibre stiffness and force. This **results in** fetal muscle that is mechanically stiffer and generates less usable power. *Demonstrated in a model organism: transgenic Drosophila carrying the DA2B allele A234T and the DA1 allele F437I ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)).*
5. Stiffer, lower-power fetal muscle **leads to reduced fetal limb and orofacial movement** during the second and third trimesters. <i class="fa-triangle-exclamation"></i> **This step is inferred, not demonstrated.** No measurement of fetal movement exists in any *MYH3* mutant mammal. In Gene Ontology the two terms that encode this step, GO:0030326 embryonic limb morphogenesis and GO:0060325 face morphogenesis, carry evidence code **IC (inferred by curator)** and derive from the human disease reports themselves.
6. Reduced movement during the window in which synovial joints are being modelled **results in failure of normal joint cavitation and periarticular soft-tissue modelling**, with secondary shortening of muscle, tendon and joint capsule. *Inferred from the general fetal akinesia literature and from the convergence of unrelated akinetic insults (Zika, Oropouche, sorghum toxicosis) on the same contracture phenotype.*
7. Fixed shortening **leads to the contractures present at birth**: camptodactyly (HP:0012385), ulnar deviation (HP:0009487), adducted thumb (HP:0001181), overlapping fingers (HP:0010557), talipes equinovarus (HP:0001762) and vertical talus (HP:0001838). *Demonstrated: human clinical.*
8. In parallel, reduced movement of the muscles that shape the face **results in the facial phenotype**: triangular face (HP:0000325), downslanted palpebral fissures (HP:0000494), narrow mouth (HP:0000160), ptosis (HP:0000508). The jaw-closing and extraocular muscles are among the few that retain MyHC-emb after birth, which gives a route for the orofacial features to be more persistent than the limb features. *Partly demonstrated: the expression pattern is established ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)); the causal attribution of individual facial features to specific muscle groups is inferred.*
9. Within weeks of birth **MYH3 is transcriptionally silenced** and replaced by adult fast and slow myosins; this **results in** removal of the primary molecular insult. *Demonstrated in humans: "The embryonic (MYH3) isoform was not detected in any of the muscle biopsy samples, indicating a normal developmental downregulation of MYH3 in these patients" ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)).*
10. Because the insult ends but the anatomy is already fixed, the disease **is static**: "Typically, the contractures are most severe at birth and non-progressive" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). A structural legacy persists in the muscle, since myopathic morphological changes remain on biopsy after the isoform has gone ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)). The consequence for therapy is that there is no postnatal molecular target, so all treatment is mechanical.

```dot
digraph DA2B3 {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];

  mut   [label="MYH3 missense\n(motor domain)"];
  filam [label="Mutant MyHC-emb\nin fetal thick filament"];
  brA   [label="Branch A\nP-loop, Switch I,\nrelay, SH1-SH2\nT178 K235 M516\nY583 R672"];
  brB   [label="Branch B\nactin interface\ncardiomyopathy loop,\nloop 2\nP542 P601"];
  motor [label="Slowed, actin-attached motor\nlow ATPase, high stiffness"];
  akin  [label="Reduced fetal movement"];
  joint [label="Failed joint cavitation\nand soft-tissue modelling"];
  limb  [label="Limb contractures\nHP:0012385 HP:0001762"];
  face  [label="Triangular face, narrow mouth\nHP:0000325 HP:0000160"];
  off   [label="MYH3 silenced\nweeks after birth"];
  stat  [label="No postnatal target\nstatic disease"];

  mut   -> filam;
  filam -> brA;
  filam -> brB;
  brA   -> motor;
  brB   -> motor;
  motor -> akin   [style=dashed, label="inferred\nGO code IC"];
  akin  -> joint  [style=dashed];
  joint -> limb;
  akin  -> face   [style=dashed];
  filam -> off    [label="time"];
  off   -> stat;
}
```

### Molecular pathways

<i class="fa-circle-xmark"></i> **No signalling cascade is involved.** DA2B3 does not act through Wnt, MAPK, mTOR or PI3K-AKT. The lesion is in the contractile machinery itself. The relevant Reactome and KEGG content is the actomyosin ATPase cycle and striated muscle contraction (Reactome R-HSA-390522), not a signalling pathway.

### Protein dysfunction

The structural analysis places the lesion in the head. "A structure-function analysis shows that nearly all of the MYH3 mutations are predicted to interfere with myosin's catalytic activity" ([PMID: 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/)), and human biopsy work found "These mutations affect developmentally conserved residues that are located in different regions of the adenosine triphosphate-binding pocket of the MyHC head" ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)).

| Element | Residues (canonical myosin II numbering) |
|---|---|
| Motor / head domain | 85-778 |
| P-loop | 179-186 |
| Switch I | 233-242 |
| Cardiomyopathy loop | 403-415 |
| Switch II | 464-471 |
| Relay helix | 473-507 |
| Loop 2 (actin binding) | 622-646 |
| SH1-SH2 helix | 687-709 |
| Converter | 711-779 |
| Lever arm | 779-838 |
| Coiled-coil rod / tail | 839-1940 |

{{figure:plot_5.png|caption=AlphaFold structural proximity of the eight DA2B3 variant residues to myosin ATPase and actin-binding elements, with the permutation test. Lys235 sits 2.7 Angstrom from Switch I and Thr178 7.0 Angstrom from the P-loop.}}

{{figure:plot_6.png|caption=MYH3 domain map with DA2B3 variant positions, and the permutation null for proximity to myosin functional elements. Observed mean distance 12.44 Angstrom against a null of 16.08 +/- 2.52 Angstrom over 20,000 random residue sets: z = -1.45, one-sided p = 0.0699, suggestive but not significant at n = 8.}}

<i class="fa-circle-xmark"></i> **Hypothesis tested and not confirmed.** Asking whether the eight DA2B3 residues are globally closer to myosin functional elements than random motor-domain residues gave an observed mean of 12.44 Å against a null of 16.08 Å (sd 2.52) over 20,000 permutations: z = -1.45, one-sided p = 0.0699. Five of eight DA2B3 residues lie within 15 Å of a functional element against a motor-domain background of 47.3%. The direction is right and the effect size is moderate, but with n = 8 this does not reach significance and is reported as suggestive. Caveats: AlphaFold gives a single apo conformation with no bound nucleotide or actin, myosin functional elements move between pre- and post-powerstroke states, and element boundaries were taken from canonical myosin II numbering rather than measured on this model. The per-residue assignment in the branch above is the more useful result.

### Cellular processes

The affected cell-level process is sarcomere assembly and contraction in developing myotubes, not apoptosis, autophagy, cell cycle or inflammation. GO biological process terms with experimental support for *MYH3*: GO:0003009 skeletal muscle contraction [IMP], GO:0046034 ATP metabolic process [IMP], GO:0006936 muscle contraction [IBA], GO:0030049 muscle filament sliding [TAS], GO:0030048 actin filament-based movement [NAS], GO:0045214 sarcomere organization [NAS], GO:0007517 muscle organ development [TAS].

<i class="fa-triangle-exclamation"></i> The two terms that name the DA2B3 clinical phenotype, GO:0030326 embryonic limb morphogenesis and GO:0060325 face morphogenesis, are the only two in the 26-term set carrying evidence code **IC**, inferred by curator. They exist in GO because a curator read the human disease reports. No annotation on *MYH3* derives from a mammalian mutant.

### Metabolic changes

<i class="fa-circle-xmark"></i> **No systemic metabolic abnormality.** The only metabolic process affected is local ATP turnover by the mutant motor (GO:0046034 ATP metabolic process, IMP; CHEBI:30616 ATP, CHEBI:456216 ADP, CHEBI:43474 hydrogenphosphate). There is no HMDB metabolite signature, no energy-metabolism defect detectable systemically, and no dietary or metabolic intervention point.

### Immune system involvement

<i class="fa-circle-xmark"></i> **None.** DA2B3 has no autoimmune, immunodeficiency or inflammatory component.

### Tissue damage mechanisms

Damage is developmental rather than degenerative: failed modelling of joints and periarticular connective tissue during fetal life, followed by fixed fibrotic shortening of capsule, tendon and muscle. There is no oxidative stress, ischaemia or necrosis mechanism. Postnatally the residual pathology is connective-tissue contracture, which is why it responds to mechanical stretch and surgical release.

### Biochemical abnormalities

The defect is an altered motor enzyme: reduced actin-activated ATPase with increased actin affinity. No enzyme deficiency assay, receptor defect or ion channel abnormality is part of DA2B3. Ion-channel distal arthrogryposes exist and are separate entities (*NALCN* causing CLIFAHDD syndrome, and *PIEZO2*).

### Molecular profiling

<i class="fa-circle-question"></i> **No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or multi-omic dataset exists for DA2B3 patient tissue.** No GEO series, no PRIDE submission, no MetaboLights study. No CRISPR or RNAi functional genomics screen has targeted *MYH3* in a disease-relevant context. The genomic structural features of the locus are unremarkable: a 41-exon gene on 17p13.1 with no repeat expansion, no imprinting and no recurrent structural rearrangement.

The nearest available molecular profiling is indirect and in mouse: *Myh3* appears as a downstream readout, "in Tbx1-knockout palatal shelves, genes associated with human cleft palate, specifically, myosin heavy chain 3 (Myh3) and nebulin (Neb), were downregulated" ([PMID: 30121012](https://pubmed.ncbi.nlm.nih.gov/30121012/)), and as a fibre-type marker, "fast fibers do not appear to be affected as shown by expression of fast fiber markers Myh3, Myh8, Myl1 and MylPF" ([PMID: 25172430](https://pubmed.ncbi.nlm.nih.gov/25172430/)).

---

## 7. Anatomical structures affected

### Organ level

**Primary:** skeletal muscle (UBERON:0001134 skeletal muscle tissue) and the synovial joints of the distal limbs (UBERON:0000982 skeletal joint). The lesion is in muscle; the clinically evident abnormality is in the joint.

**Secondary:** the axial skeleton (scoliosis, UBERON:0001130 vertebral column), the respiratory system where scoliosis causes restrictive disease (UBERON:0002048 lung), and the orofacial structures (UBERON:0001456 face, UBERON:0001716 secondary palate).

**Body systems:** musculoskeletal, with secondary respiratory involvement in severe scoliosis. Cardiovascular, nervous, digestive and endocrine systems are not primarily involved. Cognition is normal.

### Specific anatomical sites

| Site | UBERON | Involvement |
|---|---|---|
| Hand / finger joints | UBERON:0002398 / UBERON:0003221 | Camptodactyly, ulnar deviation, overlapping fingers, adducted thumb |
| Foot and ankle | UBERON:0002387 / UBERON:0000975 | Talipes equinovarus, vertical talus, hallux valgus |
| Forelimb | UBERON:0002102 | Distal predominance, proximal joints relatively spared |
| Hindlimb | UBERON:0002103 | Distal predominance |
| Face | UBERON:0001456 | Triangular shape, downslanted palpebral fissures |
| Mouth / oral opening | UBERON:0000165 | Narrow mouth |
| Eyelid | UBERON:0001711 | Ptosis |
| Vertebral column | UBERON:0001130 | Scoliosis, occasional vertebral fusion |
| Extraocular muscle | UBERON:0002410 | Retains MyHC-emb postnatally |
| Masticatory (jaw-closing) muscle | UBERON:0001570 | Retains MyHC-emb postnatally; relevant to microstomia and trismus |

### Tissue and cell level

Affected tissue is striated skeletal muscle (UBERON:0002385 muscle tissue), with secondary involvement of dense connective tissue in joint capsule and tendon. Cell Ontology terms: CL:0000187 muscle cell, CL:0000680 muscle precursor cell, CL:0000515 skeletal muscle myoblast, CL:0008002 skeletal muscle myotube, CL:0000188 cell of skeletal muscle. The disease-relevant cell state is the fetal myotube expressing MyHC-emb; adult myofibres do not express the mutant protein.

### Subcellular level

GO cellular component terms annotated to *MYH3*: GO:0016459 myosin complex [IEA], GO:0016460 myosin II complex [IBA], GO:0005859 muscle myosin complex [NAS], GO:0032982 myosin filament [IBA], GO:0030017 sarcomere [NAS], GO:0030016 myofibril [IEA], GO:0043292 contractile muscle fiber [IEA], GO:0005737 cytoplasm [IBA], GO:0005829 cytosol [TAS], GO:0070062 extracellular exosome [HDA]. The disease compartment is the sarcomeric A-band thick filament. Mitochondria, nucleus, ER and lysosomes are not involved.

### Lateralization

Bilateral, usually symmetric, with variable asymmetry in degree. Asymmetric involvement does not exclude the diagnosis; one reported case had unilateral carpal fusion ([PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/)).

---

## 8. Temporal development

### Onset

Congenital. The contractures are present at birth and originate in fetal life. Onset pattern is not acute or insidious in the usual sense: the lesion operates continuously through the fetal period and the phenotype is complete at delivery.

Prenatal detection is possible but inconsistent. In a Norwegian registry of 703 congenital upper limb anomalies, prenatal ultrasound detected the anomaly in 49 of 703 patients (7.0%) overall and in 49 of 426 (12%) of those visible at birth whose mothers had at least one scan, with "congenital contractures (amyoplasia, distal arthrogryposis)" among the phenotypes with the highest detection rates ([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)).

### Progression

<i class="fa-circle-check"></i> **Static.** "Typically, the contractures are most severe at birth and non-progressive" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). This is mechanistically explained by the disappearance of the mutant protein after birth ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/), [PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)).

There are no disease stages. Duration is lifelong, but the underlying lesion does not worsen. What does change over time is secondary and growth-related: scoliosis progressing through adolescent growth, hallux valgus, and recurrence of corrected foot deformity, which is reported as significantly more frequent in arthrogrypotic than idiopathic clubfoot ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)).

### Remission

No spontaneous remission. Treatment-induced improvement in joint position is achievable and is the goal of care; it is correction of deformity, not remission of disease.

### Critical periods

<i class="fa-clock"></i> The critical period for the primary lesion is the fetal window of *MYH3* expression, from early myogenesis to the weeks after birth when adult isoforms take over. Any molecular intervention would have to act inside that window, which no current modality can reach. The critical period for intervention in practice is postnatal and mechanical: Ponseti casting begun in the first weeks of life, hand therapy and splinting in infancy, and orthopaedic surgery timed to growth.

---

## 9. Inheritance and population

### Epidemiology

<i class="fa-triangle-exclamation"></i> **No prevalence or incidence figure exists for DA2B3 specifically.** Available anchors:

| Entity | Figure | Source |
|---|---|---|
| Distal arthrogryposis (all types) | approximately 1 in 10,000 births | Orphanet ORPHA:1146, order of magnitude |
| Freeman-Sheldon syndrome (allelic *MYH3*, DA2A) | "a reported prevalence of less than 1 per 1 million" | [PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/) |
| *MYH3* share of Sheldon-Hall syndrome | "nearly one-third of all cases" | [PMID: 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/) |
| Known genes explaining SHS | "Mutations in either MYH3, TNNI2, or TNNT3 have been found in about 50% of cases." | [PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) |
| *MYH3* share of a genetically resolved AMC cohort | 3/55 (5.4%) of solved cases | [PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/) |

A defensible working estimate: DA2B3 is a subset of SHS, which is a subset of distal arthrogryposis, giving a prevalence in the low single digits per million. Any figure should be flagged as an estimate.

### Inheritance

Autosomal dominant (HP:0000006). De novo variants account for a substantial share of simplex cases, consistent with the absence of 8 of 10 DA2B3 alleles from 1.6 million gnomAD alleles.

### Penetrance and expressivity

Penetrance is high but expressivity is variable, and the two are hard to separate in the literature because mildly affected carriers are easily missed. The distal arthrogryposes as a group are described as "autosomal dominant disorders [that] are of variable expressivity and reduced penetrance" ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)). That paper also reports an adult in a *TNNI2* family "who has isolated facial features consistent with FSS", attributed to somatic mosaicism, which illustrates how apparent non-penetrance can be mosaicism.

### Genetic anticipation

<i class="fa-circle-xmark"></i> **Not applicable.** *MYH3* is not a repeat expansion gene. No anticipation is reported or expected.

### Germline mosaicism

<i class="fa-circle-check"></i> **Documented and clinically consequential.** A phenotypically normal mother was a molecularly confirmed somatic mosaic for the recurrent *MYH3* c.2015G>A p.(Arg672His) allele in her daughter with Freeman-Sheldon syndrome: "Since proven somatic mosaicism after having an affected child is consistent with gonadal mosaicism, a significantly increased recurrence risk is advised. Parental testing is thus essential for accurate risk assessment for future pregnancies" ([PMID: 26996280](https://pubmed.ncbi.nlm.nih.gov/26996280/)). The same counselling rule applies to DA2B3 because the gene and the allele class are the same.

### Founder effects, consanguinity, carrier frequency

<i class="fa-circle-xmark"></i> No founder variant is described for DA2B3. Consanguinity is not a risk factor for a dominant disorder; it is relevant to the recessive *MYH3* conditions (biallelic CPSFS, [PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/)). Carrier frequency is not a meaningful concept for a dominant de novo-prone disease, and carrier screening panels do not include *MYH3* for this indication.

### Population demographics

<i class="fa-circle-xmark"></i> No ethnic group has a reported excess. Cases are reported from Europe, North America, China and elsewhere with no geographic clustering of specific variants. Sex ratio is 1:1. Age distribution is the whole lifespan from birth, since the disease is congenital and survival is normal.

---

## 10. Diagnostics

### Diagnostic approach

Diagnosis is clinical recognition of the distal contracture and facial pattern, confirmed by molecular testing. "The diagnosis of SHS is based on clinical criteria. Mutation analysis is useful to distinguish SHS from arthrogryposis syndromes with similar features (e.g. distal arthrogryposis 1 and Freeman-Sheldon syndrome)" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). Because 50-67% of the annotated DA2B3 phenotype is shared with other distal arthrogryposes, the DA2B3 label cannot be assigned without sequencing.

### Genetic testing

| Modality | Utility for DA2B3 |
|---|---|
| Multigene arthrogryposis panel | <i class="fa-circle-check"></i> First-line. Must include *MYH3*, *TNNI2*, *TNNT3*, *TPM2*, *MYBPC1*, *PIEZO2*, *NALCN*, *ECEL1*, *TTN*, *CHRNG*, *ZC4H2*, *DYNC1H1*, *RYR1*. |
| Whole exome sequencing | <i class="fa-circle-check"></i> High yield. In an AMC cohort of 100, a genetic diagnosis was reached in 55% overall and 84.6% (33/39) of myogenic cases, with *MYH3* in 5.4% of solved cases ([PMID: 40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/)). |
| Whole genome sequencing | Useful as a second tier; detected the novel *MYH3* variants in a CPSFS case ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). |
| Single gene testing | Reasonable where the clinical picture is classic SHS or FSS, given that three mutations explained 39/43 (91%) of cases in a Freeman-Sheldon cohort ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). |
| Parental testing for mosaicism | <i class="fa-circle-check"></i> Indicated in apparently de novo cases, using deep next-generation sequencing ([PMID: 26996280](https://pubmed.ncbi.nlm.nih.gov/26996280/)). |
| Chromosomal microarray | <i class="fa-circle-xmark"></i> Not diagnostic for DA2B3; normal. Appropriate only to exclude a contiguous gene event. |
| Karyotype, FISH | <i class="fa-circle-xmark"></i> Not indicated. |
| Mitochondrial DNA testing | <i class="fa-circle-xmark"></i> Not applicable. |
| Repeat expansion testing | <i class="fa-circle-xmark"></i> Not applicable; *MYH3* has no disease-associated repeat. |

Prenatal exome sequencing has real yield where a fetal anomaly is seen. In a Birmingham cohort, diagnostic yield rose from 7/25 (28.0%) to 16/29 (55.2%) after implementation of the NHS England R21 pathway (p = 0.04), with mean turnaround falling from 54.0 to 14.2 days; additional anomalies appeared between the second and third trimesters in 11/15 cases, including arthrogrypotic features in 3/11 (27.3%) ([PMID: 34940998](https://pubmed.ncbi.nlm.nih.gov/34940998/)).

### Clinical tests

| Test | Finding in DA2B3 |
|---|---|
| Creatine kinase | Normal or mildly raised; not diagnostic |
| Routine biochemistry, haematology | Normal |
| Radiographs of hands, feet, spine | Document contracture, foot deformity, scoliosis; occasional carpal or vertebral fusion ([PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/)) |
| Prenatal ultrasound | Fixed abnormal limb posture, clenched hands, clubfoot; detected in 7.0-12% of congenital upper limb anomalies ([PMID: 42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/)) |
| Fetal MRI | Used in *MYH3*-related CPSFS to show "scoliosis and vertebral fusion" prenatally ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)) |
| EMG, nerve conduction | Normal or mildly myopathic; used to exclude neurogenic AMC |
| Muscle biopsy | Mild non-specific myopathic change. The embryonic isoform is absent after infancy ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)). Not required for diagnosis. |
| Pulmonary function | Indicated where scoliosis is significant, to detect restrictive disease |

<i class="fa-circle-xmark"></i> **No biomarker exists.** There is no circulating protein, metabolite or imaging biomarker of DA2B3. No FDA-qualified biomarker. No omics-based diagnostic (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy) has been developed or validated for this disease.

### Differential diagnosis

| Condition | Gene | Distinguishing feature |
|---|---|---|
| DA2A Freeman-Sheldon | *MYH3* (allelic) | Severe microstomia, whistling face, H-shaped chin dimple; more severe contractures |
| DA1 | *MYH3*, *TPM2*, *TNNT3*, *MYBPC1* | Limb contractures without the SHS facial pattern. An *MYH3* F437I mutation causes DA1 ([PMID: 21531865](https://pubmed.ncbi.nlm.nih.gov/21531865/)) |
| DA2B1 | *TNNI2* | Clinically indistinguishable; requires sequencing |
| DA2B2 | *TNNT3* | Clinically indistinguishable. A *TNNT3* p.R63C family showed bilateral vertical talus ([PMID: 21402185](https://pubmed.ncbi.nlm.nih.gov/21402185/)) |
| DA2B4 | *TPM2* | Clinically indistinguishable |
| CPSFS1A/1B | *MYH3* (allelic) | Pterygia, spondylocarpotarsal fusion, vertebral fusion; can be recessive ([PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/), [PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)) |
| CLIFAHDD syndrome | *NALCN* | Contractures plus hypotonia and global developmental delay, with early death in some: "a unique condition that we now refer to as CLIFAHDD syndrome" ([PMID: 25683120](https://pubmed.ncbi.nlm.nih.gov/25683120/)) |
| Amyoplasia | Sporadic, non-genetic | Proximal and distal involvement, shoulder internal rotation, midfacial haemangioma, absent family history |
| STAC3 disorder | *STAC3* | Congenital hypotonia, palatal abnormality in 93%, AMC in 38%, malignant hyperthermia history in 22%; common in Southern African populations with carrier rate 1/56 ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)) |
| Congenital Zika syndrome | ZIKV infection | Microcephaly, brain calcification, ocular findings ([PMID: 39082517](https://pubmed.ncbi.nlm.nih.gov/39082517/)) |
| Congenital Oropouche syndrome | OROV infection | Severe microcephaly, brain cysts, chorioretinal scars ([PMID: 40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/)) |
| Trisomy 18 | Chromosomal | Clenched hands with overlapping fingers plus multisystem anomalies; of 28 prenatally tested clenched-hand cases, 18 (45%) were trisomy 18 ([PMID: 43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/)) |
| Idiopathic clubfoot / vertical talus | Non-syndromic | *MYH3*, *TNNT3* and *TPM2* were resequenced in 31 patients with familial clubfoot or vertical talus and no causative mutation was found ([PMID: 19142688](https://pubmed.ncbi.nlm.nih.gov/19142688/)) |

### Screening

<i class="fa-circle-xmark"></i> **DA2B3 is not part of newborn screening anywhere**, and should not be: the phenotype is visible at birth, so biochemical screening adds nothing. Carrier screening is not applicable to a dominant disorder. **Cascade testing of at-risk relatives is appropriate** once a familial variant is identified, including testing of apparently unaffected parents for mosaicism.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-circle-check"></i> **Life expectancy is normal in DA2B3.** There is no reported excess mortality. Cognition is normal and no vital organ is primarily affected. No 5-year or 10-year survival figure is published because survival is not an issue in this disease.

<i class="fa-triangle-exclamation"></i> Mortality does occur at the severe end of the *MYH3* allelic series, in CPSFS rather than DA2B3: a neonate with biallelic *MYH3* variants and severe thoracic deformity "required continuous noninvasive ventilation from birth and remained ventilator-dependent", and life-sustaining therapy was withdrawn at 36 weeks 4 days corrected age ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). This is a different allelic disorder and should not be used to set the prognosis of DA2B3.

### Morbidity and function

Morbidity is musculoskeletal and functional. The arthrogryposis cohort data give the most useful figures, with 49 of 114 children (43.0%) having distal arthrogryposis: "98% of participants with DA were independent ambulators", foot and ankle contractures affected 85.7% of the DA group, and "most children with DA were independent in self-care and transfers at the most recent follow-up" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)).

The practical disability profile is therefore: near-universal independent ambulation after foot correction, persistent limitation of hand function from camptodactyly and thumb adduction, possible restrictive respiratory compromise where scoliosis is severe, and repeated exposure to surgery and anaesthesia.

<i class="fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or disease-specific quality of life instrument has been applied to DA2B3. The review of 114 children explicitly called for "the use of standardized outcome tools to measure effectiveness of interventions" ([PMID: 33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/)).

### Complications

Recurrence of corrected clubfoot, which is "significantly higher in the arthrogrypotic group" ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)); progressive scoliosis during growth with restrictive lung disease at the severe end; surgical complications, including a documented case in which "the screws of the tension band plates penetrated the posterior cortex of the femur during remodeling with metaphyseal funnelization risking the neurovascular bundle" ([PMID: 31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/)); and perioperative events (section 12).

### Recovery potential and prognostic factors

Contractures do not resolve spontaneously, but joint position improves substantially with treatment. Prognosis is driven by severity of foot deformity at presentation, timeliness of Ponseti casting, hand function, and presence of scoliosis. <i class="fa-circle-xmark"></i> No prognostic biomarker exists, and no genotype-prognosis correlation has been established within DA2B3. Across the allelic series, genotype does track severity at the coarse level (DA1 milder than DA2B, DA2B milder than DA2A), supported by the Drosophila result that the DA2B allele produced a worse mechanical phenotype than the DA1 allele ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)).

---

## 12. Treatment

### The therapeutic situation

<i class="fa-circle-xmark"></i> **No disease-modifying therapy exists, and none is in development.** A ClinicalTrials.gov API v2 query for "arthrogryposis" returned 20 studies: 11 observational, 9 interventional. Intervention types were OTHER (11), DEVICE (4), BEHAVIORAL (2), PROCEDURE (1), DIAGNOSTIC_TEST (1). **Studies with a DRUG, BIOLOGICAL or GENETIC intervention: zero.**

{{figure:plot_7.png|caption=MYH3 orthologs across 13 species from the Alliance of Genome Resources, allele counts in the mouse, zebrafish and fly orthologs, and the arthrogryposis clinical trial portfolio. No registered trial tests a drug, a biological or a genetic intervention.}}

Registered interventions are a powered arm brace with stimulation (NCT04798378), a movement-enhancing device (NCT01959581), a WREX orthosis (NCT02218593), continuous passive motion (NCT06192134), power mobility (NCT01028833, phase 2, n = 41), an adapted running programme (NCT04789746), antenatal ultrasound muscle imaging (NCT06130592, n = 230) and a patient registry (NCT05673265, n = 230).

All four studies naming Freeman-Sheldon or Freeman-Burian syndrome, the severe *MYH3* allelic form, failed to deliver: NCT01307475 terminated at n = 6, NCT01144741 terminated at n = 2, NCT01306994 withdrawn at n = 0, NCT05419245 status unknown at n = 20. Combined enrolment 28.

<i class="fa-lightbulb"></i> The absence of drug trials follows from the mechanism rather than from rarity alone. *MYH3* is switched off by the time a diagnosis is made, so there is no target for a postnatal drug. Any molecular intervention would have to act prenatally, inside the fetal expression window, which no current modality reaches.

### Pharmacotherapy

<i class="fa-circle-xmark"></i> **No drug treats DA2B3.** DrugBank lists no agent with this indication. Analgesia for postoperative pain is the only routine pharmacological intervention and is not disease-directed.

<i class="fa-circle-xmark"></i> **Pharmacogenomics: no CPIC guideline, no PharmGKB *MYH3* entry, no FDA pharmacogenomic biomarker.** The one genotype-drug relationship of clinical relevance is the anaesthetic one described below, and it rests on the myopathy label rather than on a characterised pharmacogenomic variant.

### Advanced therapeutics

<i class="fa-circle-xmark"></i> **None exist or are in trial.** No gene therapy, cell therapy, RNA-based therapy, targeted therapy or immunotherapy for DA2B3. A hypothetical allele-specific approach (ASO or CRISPR knockdown of the mutant allele, exploiting the fact that *MYH3* haploinsufficiency is tolerated) is mechanistically coherent but faces the prenatal delivery problem and has never been attempted.

### Surgical and orthopaedic management

The mainstay for foot deformity is Ponseti serial casting with Achilles tenotomy. The quantified evidence comes from a single-institution retrospective series, 2002-2022, 352 patients and 546 feet, minimum 2-year follow-up: "In all, 93.4% of idiopathic and 72.2% of arthrogrypotic patients successfully achieved correction with Ponseti casting and Achilles tenotomy" ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)).

Recomputed effect size from those proportions (n = 334 idiopathic, n = 18 arthrogrypotic of whom 12 had distal arthrogryposis and 6 amyoplasia):

| Statistic | Value |
|---|---|
| Fisher exact odds ratio | 5.45 |
| p | 0.0078 |
| Risk difference | 21.2 percentage points |
| 95% CI for risk difference | 0.3 to 42.1 points |
| Relative risk of failure | 4.21-fold higher in arthrogrypotic feet |

<i class="fa-triangle-exclamation"></i> The confidence interval nearly touches zero because the arthrogrypotic arm has only 18 patients. The direction is reliable; the magnitude is not. The practical reading is that Ponseti casting should still be first-line in arthrogrypotic clubfoot, because 72% correction without open surgery is a good result, while families are counselled that recurrence and later surgery are substantially more likely than in idiopathic clubfoot.

Procedures used for contracture, per [PMID: 31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/): "Knee-flexion deformity in arthrogryposis multiplex congenita is treated by serial casting into extension, distal femoral osteotomies, distal femoral-guided growth, hemiepiphysiodesis, external fixation, capsulotomy, and soft-tissue releases." To these add soft-tissue release and tendon transfer in the hand and wrist, scoliosis correction, and reconstruction for microstomia and ptosis.

### Supportive and rehabilitative care

Occupational and physical therapy, stretching, splinting and serial casting are the backbone of management from infancy. Stevenson's review states that management of Sheldon-Hall syndrome is symptomatic, with occupational and physical therapy, serial casting and surgery as the available measures ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). <i class="fa-triangle-exclamation"></i> This claim is paraphrased rather than quoted, because the intended verbatim sentence failed abstract validation during the investigation. The substance is consistent with the zero drug trials found in the registry audit.

Supportive care covers feeding difficulty in infancy where the mouth is narrow, speech therapy, and respiratory surveillance where scoliosis causes restrictive disease.

### Perioperative management

<i class="fa-heart-pulse"></i> **Perioperative risk is the main acute hazard in *MYH3* distal arthrogryposis.** Patients undergo repeated orthopaedic, ocular and reconstructive procedures, so the hazard recurs many times per patient.

| Hazard | Evidence |
|---|---|
| Difficult tracheal intubation | "These facial abnormalities include micrognathia, macroglossia, high-arched palate, prominent forehead, and mid-face hypoplasia" ([PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/)) |
| Difficult intravenous access | "The anesthetic challenges include a potentially difficult airway and intravenous access, susceptibility to malignant hyperthermia, and an unpredictable response to muscle relaxants" ([PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/)) |
| Unpredictable relaxant response | Same source |
| Postoperative pulmonary complications | "Challenges to the anesthesiologist in a case with FSS include establishing IV access, intubating the trachea, risk of MH and MH-like symptoms, and postoperative pulmonary complications" ([PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/)) |
| Failed neuraxial technique | "Problems encountered included difficult intravenous access, failure to identify the subarachnoid space and patient discomfort during surgery" ([PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/)) |
| Malignant hyperthermia | <i class="fa-scale-balanced"></i> Suspected, **not confirmed**: "Although an association with malignant hyperthermia has been suggested, this has not been confirmed" ([PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/)) |

Documented safe practice is a non-triggering total intravenous technique. The rationale is stated independently of proven MH susceptibility: "we believe the presence of the myopathy warranted the use of a 'non-triggering' anaesthetic, as suxamethonium and volatile agents may be associated with significant complications such as muscle rigidity and rhabdomyolysis in myopathic patients, even in the absence of malignant hyperthermia" ([PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/)). Airway techniques reported as successful include fibreoptic nasotracheal intubation after direct and video laryngoscopy fail ([PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/), [PMID: 16101713](https://pubmed.ncbi.nlm.nih.gov/16101713/)) and a laryngeal mask airway with a propofol-based non-triggering technique for short procedures ([PMID: 10451140](https://pubmed.ncbi.nlm.nih.gov/10451140/)).

<i class="fa-triangle-exclamation"></i> Almost all this evidence comes from DA2A Freeman-Sheldon, the severe allelic form, as case reports with no denominators. DA2B3 has milder facial involvement (narrow mouth, downslanted palpebral fissures, triangular face, no whistling-face deformity), so airway difficulty should be less severe but is still anticipated. The malignant hyperthermia concern is best read as association with the congenital myopathy label: no *MYH3* case has a reported positive in vitro contracture test or a co-occurring *RYR1* variant.

### NCIT intervention terms

NCIT:C15719 physical therapy; NCIT:C97140 occupational therapy; NCIT:C15313 surgery; NCIT:C50109 orthosis/splint; NCIT:C15329 anesthesia; NCIT:C94415 casting; NCIT:C51696 tenotomy; NCIT:C51708 osteotomy; NCIT:C15270 genetic counseling; NCIT:C16220 prenatal diagnosis.

### Treatment algorithm

<i class="fa-arrow-right"></i> Recognise the distal contracture and facial pattern at birth, then multigene panel or exome sequencing to assign the gene, then begin Ponseti casting for foot deformity within the first weeks, then hand therapy, stretching and splinting through infancy, then serial orthopaedic review for recurrence with soft-tissue release or osteotomy as needed, then spine surveillance through growth, with a non-triggering anaesthetic plan and documented difficult-airway strategy for every procedure, and genetic counselling for the family including parental testing for mosaicism.

<i class="fa-circle-xmark"></i> No combination therapy and no genotype-guided treatment exists. Treatment does not vary by *MYH3* allele.

---

## 13. Prevention

### Primary prevention

<i class="fa-circle-xmark"></i> **Not possible.** The cause is a germline variant acting in fetal life. No vaccination, risk-factor modification, behavioural intervention, prophylactic drug, public health measure or environmental intervention prevents DA2B3. Immunization is not applicable.

The only intervention that reduces occurrence is reproductive: preimplantation genetic testing (PGT-M) or prenatal diagnosis in a family with a known variant, which prevents transmission rather than preventing disease in an existing conceptus.

### Secondary prevention

Prenatal detection enables planning rather than prevention. Prenatal ultrasound and fetal MRI "can reliably detect characteristic manifestations including scoliosis, joint developmental abnormalities, and clubfoot. Thus, regular prenatal surveillance plays a critical role in early disease identification. For suspected cases, genetic counseling and diagnostic testing enable informed parental decision-making regarding management of affected offspring and future reproductive planning" ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). Prenatal exome sequencing had "a significant clinical impact in 78.3% (18/23) of cases" where a causative variant was identified, most often affecting decisions about the course of pregnancy and neonatal management ([PMID: 34940998](https://pubmed.ncbi.nlm.nih.gov/34940998/)).

### Tertiary prevention

This is where prevention is real and effective. Early Ponseti casting prevents the need for extensive surgery in 72.2% of arthrogrypotic feet ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)). Continued bracing and therapy reduce recurrence. Spinal surveillance through growth allows scoliosis to be treated before restrictive lung disease develops. A pre-recorded non-triggering anaesthetic plan and difficult-airway alert prevent the acute perioperative complications in section 12.

### Genetic counselling

Autosomal dominant, 50% recurrence from an affected parent. For an apparently de novo case, the counselling point is mosaicism: parental testing by deep sequencing is indicated, because confirmed parental somatic mosaicism implies gonadal mosaicism and "a significantly increased recurrence risk" ([PMID: 26996280](https://pubmed.ncbi.nlm.nih.gov/26996280/)). Counselling should note variable expressivity within families and that cognition and lifespan are normal. Reproductive options once a familial variant is known: PGT-M, prenatal diagnosis by CVS or amniocentesis, donor gametes, or no testing.

### Risk stratification

<i class="fa-circle-xmark"></i> No risk prediction model or clinical calculator exists for DA2B3. Risk is binary and determined by genotype.

---

## 14. Other species and natural disease

### Orthologs

*MYH3* (HGNC:7573) has 13 stringent orthologs across 8 species in the Alliance of Genome Resources.

| Species | NCBI Taxon | Gene | Database ID | Relationship |
|---|---|---|---|---|
| *Mus musculus* | NCBITaxon:10090 | *Myh3* | MGI:1339709 | 1:1 |
| *Rattus norvegicus* | NCBITaxon:10116 | *Myh3* | RGD:3138 | 1:1 |
| *Danio rerio* | NCBITaxon:7955 | *myhz1.2* | ZFIN:ZDB-GENE-070705-73 | 1:1 |
| *Xenopus laevis* | NCBITaxon:8355 | *myh3.S*, *myh3.L* | Xenbase | 1:many |
| *Xenopus tropicalis* | NCBITaxon:8364 | *LOC100495065* | Xenbase | 1:1 |
| *Drosophila melanogaster* | NCBITaxon:7227 | *Mhc* | FB:FBgn0264695 | 1:1 (single muscle MHC gene) |
| *Caenorhabditis elegans* | NCBITaxon:6239 | *unc-54*, *myo-1*, *myo-2*, *myo-3*, *myo-5* | WormBase | 1:many |
| *Saccharomyces cerevisiae* | NCBITaxon:559292 | *MYO1* | SGD | distant |

<i class="fa-triangle-exclamation"></i> Worm and frog relationships are 1:many, so *unc-54* and the *Xenopus* paralogs are not clean one-to-one substitutes for *MYH3*. Human NCBI Gene ID 4621 was retrieved; NCBI Gene IDs for the non-human orthologs could not be fetched during the investigation (repeated esearch rate limiting), so model organism database IDs are given instead.

### Natural disease in other species

<i class="fa-circle-question"></i> **No naturally occurring *MYH3* arthrogryposis is documented in any animal species.** Searches found no OMIA phene for a myosin heavy chain 3 arthrogryposis. <i class="fa-triangle-exclamation"></i> This should be recorded as an absence of retrievable evidence rather than a demonstrated absence of disease: the OMIA record set is not indexed in NCBI esearch and the omia.org search endpoint returned HTTP 404 during the investigation, so the database could not be queried directly.

Arthrogryposis itself is a recognised veterinary entity with non-genetic causes. Sorghum-associated arthrogryposis and axonopathy was described in nine outbreaks in Brazilian beef cattle (2014-2023): "All the affected pregnant cows had grazed sorghum stover for periods ranging from 25 days to 4 months. They showed abortion in the final and middle third of gestation or gave birth to calves with arthrogryposis, with overflexion or overextension of the limbs", with "scarce to numerous axonal spheroids in the gray matter of the dorsal and ventral horns in the cervical spinal cord" ([PMID: 40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/)). This is a neurogenic toxicosis, mechanistically different from the myogenic *MYH3* disease, and it shows that the final common path of reduced fetal movement is reached by several routes.

### Comparative biology

Evolutionary conservation of the myosin motor is high, which is why a fly can model a human myosin disease. The *MYH3* residues mutated in distal arthrogryposis are "developmentally conserved residues" ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)), and the Drosophila *Mhc* gene accepts the human DA1 and DA2B substitutions at equivalent positions ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)).

What is not conserved is the developmental context. Flies have no synovial joints, no tendons in the vertebrate sense, and an asynchronous stretch-activated flight muscle with mechanics unlike human limb muscle. The motor biochemistry transfers across species; the joint phenotype does not.

### Transmission

<i class="fa-circle-xmark"></i> **Not applicable.** DA2B3 is genetic. There is no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

### The state of the model shelf

<i class="fa-circle-xmark"></i> **DA2B3 has no mammalian model.** A computational audit of the Alliance of Genome Resources, separating curated mutant alleles from strain sequence variants, gives:

{{figure:plot_8.png|caption=Curated mutant alleles separated from strain SNPs for MYH3 orthologs across species, with counts carrying phenotype or disease-model annotation, shown against the arthrogryposis clinical trial portfolio. Drosophila Mhc is the only ortholog with disease-model annotation.}}

| Species | Gene | Total records | Curated alleles | With phenotype | With disease-model annotation |
|---|---|---|---|---|---|
| *Mus musculus* | *Myh3* | 989 (981 strain SNPs) | 8 | 1 | **0** |
| *Rattus norvegicus* | *Myh3* | 123 (all strain variants) | 0 | 0 | **0** |
| *Danio rerio* | *myhz1.2* | 8 | 8 | 0 | **0** |
| *Caenorhabditis elegans* | *unc-54* | 383 | 383 | 13 | **0** |
| *Drosophila melanogaster* | *Mhc* | 662 | 76 | 55 | **8** |
| *Homo sapiens* | *MYH3* | 1,617 variant records | 0 | n/a | n/a |

<i class="fa-triangle-exclamation"></i> An earlier version of this count treated all 989 mouse records as alleles. The correction matters: filtering on `alterationType != "variant"` reduces mouse from 989 to 8 curated alleles, and the corrected number is what supports the claim of an empty mammalian shelf.

### The one real model

<i class="fa-flask"></i> Transgenic *Drosophila melanogaster* carrying human-equivalent substitutions in the single fly muscle myosin heavy chain gene *Mhc*: "We produced the first models of myosin-based DA1 (F437I) and DA2B (A234T) using transgenic Drosophila melanogaster and performed an integrative analysis of the effects of the mutations" ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)).

| Model attribute | Detail |
|---|---|
| Type | Invertebrate, transgenic knock-in at the endogenous myosin locus |
| Alleles | A234T (DA2B, the Sheldon-Hall severity tier) and F437I (DA1) |
| Molecular phenotype | "isolated DA1 myosin showed significantly reduced myosin ATPase activity and in vitro actin filament motility" |
| Mechanical phenotype | "Mechanical studies of indirect flight muscle fibers from DA1 heterozygotes revealed reduced power output along with increased stiffness and force production, compared to wild-type controls" |
| Mechanism supported | Enhanced actin affinity, gain of function |
| Dosage | Homozygotes worse than heterozygotes |
| Severity ordering | DA2B allele worse than DA1 allele, matching the human clinical ordering |

<i class="fa-lightbulb"></i> The A234T position is adjacent to Lys235, the DA2B3 residue measured at 2.7 Å from Switch I in the AlphaFold analysis. The fly model is interrogating the same functional element as a real human DA2B3 allele, which is the strongest cross-system convergence in this investigation.

### Why Drosophila and not mouse

Drosophila has a single muscle myosin heavy chain gene, so a mutant allele is not diluted by paralogs. A mouse *Myh3* allele would compete with *Myh8* in the perinatal period and with the adult *Myh1*, *Myh2* and *Myh4* genes afterwards. The second reason is phenotyping: *Myh3* is expressed transiently in the embryo, so a mouse model would require in utero assessment rather than adult characterisation.

### Model limitations

Fly indirect flight muscle is asynchronous and stretch-activated, with mechanics unlike human limb muscle. The fly has no synovial joints or vertebrate tendons. **No model in any species reproduces the clinical endpoint of fixed congenital contractures**, which is why step 5 of the causal chain (altered motor kinetics leading to reduced fetal movement) rests on inference and carries only an IC GO annotation.

### Available resources

MGI (mouse, 8 curated *Myh3* alleles, none disease-modelling), RGD (rat, none), ZFIN (zebrafish, 8 alleles, no phenotype data), FlyBase (*Mhc*, 76 curated alleles, 55 phenotyped, 8 disease-model annotated), WormBase (*unc-54*, 383 alleles), Xenbase, SGD, IMSR, IMPC, MMRRC, EMMA.

<i class="fa-circle-question"></i> **No iPSC line, myotube model, organoid or immortalised cell line carrying a DA2B3 variant is described in the literature or in Cellosaurus.** Patient-derived iPSC-myotubes would be a tractable in vitro system because differentiating human myotubes re-express MyHC-emb.

---

## Mechanistic model and interpretation

The disease is a **time-limited molecular insult with a permanent anatomical consequence**. Four independently derived results converge on that reading.

The variant map says the lesion is in the motor, not the rod: 81.4% motor-domain clustering at p = 1.13 × 10⁻⁹, with every DA2B3-labelled missense variant inside the head. The population genetics says the mutant protein must be present and active, not absent: 288 pLoF variants are tolerated in gnomAD while missense is constrained at Z = 4.57, so the dominant disease needs a poisoned filament, not a missing one. The fly biochemistry says what the poisoned motor does: reduced ATPase and motility with increased stiffness and force, the signature of a slowed, actin-attached head. The expression biology says when all of this stops, which is within weeks of birth.

| Layer | Observation | What it fixes in the model |
|---|---|---|
| Human genetics | 35/43 P/LP missense in motor domain, p = 1.13e-9 | Lesion is in the ATPase/actin head |
| Population genetics | pLI = 1.06e-18, 288 pLoF alleles; missense Z = 4.57 | Mechanism is gain of function, not haploinsufficiency |
| Structure (computational) | K235 2.7 Å from Switch I; P601 15.5 Å from the cardiomyopathy loop | Two functional modules, branched mechanism |
| Model organism | Reduced ATPase, increased stiffness in *Drosophila* heterozygotes | Mutant head slows and over-attaches |
| Human biopsy | MyHC-emb absent postnatally, myopathic changes persist | Insult is fetal, legacy is structural |
| Clinical natural history | Contractures most severe at birth, non-progressive | Static disease |
| GO evidence codes | Limb and face morphogenesis annotated IC only | The fetal-movement step is inference, not measurement |
| Trial registry | 0/20 trials with a drug intervention | No postnatal molecular target |

<i class="fa-lightbulb"></i> The sharpest result of this investigation is the last two rows read together. The GO audit locates the weak joint in the mechanism with precision: every published causal chain for DA2B3 crosses from "altered actomyosin kinetics" to "reduced fetal movement and contracture" on inference. GO records that crossing with evidence code IC, inferred by curator, derived from the human disease reports themselves. The step has never been measured in a mammal, because no mammalian model exists to measure it in.

---

## Key findings

### <i class="fa-dna"></i> Finding 1: DA2B3 is the *MYH3* form of Sheldon-Hall syndrome, one of four genetically distinct DA2B entries

The research question names a serial-number disease, and resolving it correctly is a prerequisite for everything else. OMIM splits distal arthrogryposis type 2B into DA2B1 (*TNNI2*, 601680, MONDO:0020820), DA2B2 (*TNNT3*, 618435, MONDO:0032750), DA2B3 (*MYH3*, 618436, MONDO:0032751) and DA2B4 (*TPM2*, 618437, MONDO:0032752). ClinVar holds 2,031 *MYH3* records, with 80 Pathogenic and 85 Likely pathogenic, and 12 P/LP records explicitly labelled "Arthrogryposis, distal, type 2B3". The gene assignment is confirmed by [PMID: 37705160](https://pubmed.ncbi.nlm.nih.gov/37705160/), which names the full series, and by [PMID: 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/), which first attributed "nearly one-third of all cases of Sheldon-Hall syndrome" to *MYH3*. Stevenson quantifies the residual genetic heterogeneity: "Mutations in either MYH3, TNNI2, or TNNT3 have been found in about 50% of cases" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), so half of clinically diagnosed Sheldon-Hall patients still have no gene assignment and cannot be placed in any of the four DA2B subtypes.

### <i class="fa-chart-column"></i> Finding 2: Pathogenic missense variants cluster in the motor domain at 2.28-fold enrichment

Mapping the 43 ClinVar P/LP missense substitutions onto the *MYH3* domain structure places 35 (81.4%) in the motor domain, residues 85-778. That domain spans 693 of 1,940 residues, 35.8% of the protein. Under a null of uniform distribution across the coding sequence, a one-sided exact binomial test gives p = 1.13 × 10⁻⁹ with an enrichment of 2.28-fold. The coiled-coil rod, residues 839-1940 and 56.8% of the protein, holds only 5 of 43 (11.6%). All nine missense variants carrying the DA2B3 condition label (T178I, K235E, S261F, M516T, P542T, Y583S, P601R, R672C, R672H) lie in the head. This is the quantitative form of the structural prediction in [PMID: 16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/) ("nearly all of the MYH3 mutations are predicted to interfere with myosin's catalytic activity") and of the biopsy observation in [PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/) that the mutations sit in "different regions of the adenosine triphosphate-binding pocket of the MyHC head". The ACMG consequence is support for PM1 at a specific, measured enrichment rather than at an assertion.

### <i class="fa-scale-balanced"></i> Finding 3: *MYH3* tolerates loss of function, so dominant DA2B3 is gain of function and PVS1 must not be applied

gnomAD v4 contains 288 distinct putative loss-of-function *MYH3* variants on 606 alleles, including two recurrent nonsense alleles at appreciable count, p.Gln56Ter (AC 22) and p.Gln1508Ter (AC 21). Observed pLoF is 130 against 238.0 expected (o/e 0.546, LOEUF 0.632), and pLI is 1.06 × 10⁻¹⁸. Missense behaves oppositely: 1,853 observed against 2,374.9 expected (o/e 0.780) with Z = 4.57. A population with no arthrogryposis ascertainment therefore carries hundreds of *MYH3* truncating alleles, which rules out haploinsufficiency as the dominant mechanism and requires an actively abnormal protein. The disease alleles themselves are vanishingly rare: 8 of 10 DA2B3 P/LP variants are absent from up to 1,614,266 alleles, and the two present are singletons (R672H at AF 6.8 × 10⁻⁷, c.1581+1G>A at AF 6.6 × 10⁻⁶), confirmed by exact HGVS cDNA matching across all 7,310 gnomAD v4 *MYH3* variants. The allelic series supports this split directly, since *MYH3* "variants underlie both dominantly and recessively inherited Contractures, Pterygia, and Spondylocarpotarsal Fusion syndromes" ([PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/)). The actionable rule: PVS1 is inappropriate for a dominant DA2B3 or Freeman-Sheldon indication and appropriate only for biallelic CPSFS, while PM2 is well supported.

### <i class="fa-table"></i> Finding 4: The DA2B3 HPO entry rests on three patients and overlaps 50-67% with other distal arthrogryposes

DA2B3 has 13 HPO annotations against 80 for allelic Freeman-Sheldon syndrome, 35 for CPSFS1A, 33 for DA1A, 33 for DA2B4, 24 for DA2B1 and 18 for DA2B2. All five frequency-annotated terms are 3/3 and all trace to [PMID: 31746383](https://pubmed.ncbi.nlm.nih.gov/31746383/). Of the 12 phenotype terms, 8 are shared with DA1A, 6 each with DA2A, DA2B1 and DA2B2, and 5 with CPSFS1A. Phenotype alone cannot distinguish the subtypes, which is why Stevenson states that "Mutation analysis is useful to distinguish SHS from arthrogryposis syndromes with similar features" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). The under-annotation is a database gap rather than a biological finding: the Sheldon-Hall clinical description in the same review lists features absent from the DA2B3 HPO set, including prominent nasolabial folds, high arched palate, attached earlobes and mild cervical webbing.

### <i class="fa-clock"></i> Finding 5: Transient fetal expression explains the static natural history and the absence of a drug target

*MYH3* is expressed in embryonic and fetal skeletal muscle and is downregulated after birth, persisting only in extraocular muscles, jaw-closing muscles and intrafusal spindle fibres ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)). Muscle biopsies from four patients with *MYH3* distal arthrogryposis found no detectable embryonic isoform while myopathic morphological changes persisted ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)). The clinical correlate is that contractures are most severe at birth and non-progressive ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). Three facts that look unrelated follow from this one observation: the disease does not worsen, no postnatal drug target exists, and treatment is entirely mechanical.

### <i class="fa-microscope"></i> Finding 6: DA2B3 residues partition into a nucleotide module and an actin module, but global proximity is not significant

Measuring the eight DA2B3 missense residues on AlphaFold model AF-P11055-F1-model_v6 (global pLDDT 74.2, motor-domain mean 82.9) against canonical myosin II functional elements gives a clean per-residue partition. Lys235 is 2.7 Å from Switch I. Thr178 is 7.0 Å from the P-loop. Arg672 is 9.0 Å from the P-loop and 10.3 Å from the SH1-SH2 helix. Met516 is 9.0 Å and Tyr583 11.9 Å from the relay helix. Pro601 is 15.5 Å from the cardiomyopathy loop and 15.7 Å from loop 2, and Pro542 is 17.3 Å from the cardiomyopathy loop. Ser261 is the outlier at 27.1 Å. <i class="fa-circle-xmark"></i> The global test failed: over 20,000 random eight-residue draws from the motor domain, the observed mean minimum distance of 12.44 Å sat against a null of 16.08 ± 2.52 Å, z = -1.45, one-sided p = 0.0699. Five of eight residues lie within 15 Å of a functional element against a 47.3% background. Following the result-interpretation rule for p = 0.05-0.10, this is reported as suggestive and not significant, and the hypothesis of global proximity enrichment is not claimed. The per-residue branch assignment is descriptive and stands on the measured distances.

### <i class="fa-heart-pulse"></i> Finding 7: The acute clinical hazard is perioperative, with malignant hyperthermia suspected and unconfirmed

Five hazards recur across the *MYH3* anaesthesia literature: difficult tracheal intubation, difficult intravenous access, unpredictable response to muscle relaxants, postoperative pulmonary complications and failed neuraxial technique ([PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/), [PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/), [PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/), [PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/)). Malignant hyperthermia is widely cited as a risk but the evidence does not support it: "Although an association with malignant hyperthermia has been suggested, this has not been confirmed" ([PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/)). The same report gives the correct reasoning for a non-triggering technique, which does not depend on MH status: volatile agents and suxamethonium risk rigidity and rhabdomyolysis in myopathic patients "even in the absence of malignant hyperthermia". Since Freeman-Sheldon syndrome has "a reported prevalence of less than 1 per 1 million" ([PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/)), no denominator-based risk estimate will ever come from this literature.

### <i class="fa-flask"></i> Finding 8: The mammalian model shelf is empty and *Drosophila* is the only disease-modelling ortholog

Counting Alliance of Genome Resources records with strain variants filtered out: mouse *Myh3* (MGI:1339709) has 8 curated alleles of 989 records, 1 phenotyped, 0 disease models; rat *Myh3* (RGD:3138) has 0 curated alleles of 123 records; zebrafish *myhz1.2* has 8 curated alleles and 0 phenotype annotations; *C. elegans unc-54* has 383 curated alleles, 13 phenotyped, 0 disease models. *Drosophila Mhc* (FB:FBgn0264695) is the only ortholog with disease-model annotation: 76 curated alleles of 662 records, 55 phenotyped, 8 disease-model annotated. The published fly model carries the DA2B allele A234T and the DA1 allele F437I and reproduces the human severity ordering, with "reduced myosin ATPase activity and in vitro actin filament motility" and fibres showing "reduced power output along with increased stiffness and force production" ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). In mouse, *Myh3* appears in the literature only as a readout or marker, downregulated in *Tbx1*-knockout palatal shelves ([PMID: 30121012](https://pubmed.ncbi.nlm.nih.gov/30121012/)) and used as a fast fibre marker ([PMID: 25172430](https://pubmed.ncbi.nlm.nih.gov/25172430/)).

### <i class="fa-chart-line"></i> Finding 9: Zero drug trials, and Ponseti casting is 4.2-fold more likely to fail in arthrogrypotic clubfoot

Twenty registered arthrogryposis studies (11 observational, 9 interventional) comprise OTHER (11), DEVICE (4), BEHAVIORAL (2), PROCEDURE (1) and DIAGNOSTIC_TEST (1) interventions, with no DRUG, BIOLOGICAL or GENETIC arm. The four studies naming Freeman-Sheldon or Freeman-Burian syndrome enrolled 28 participants combined and all terminated, withdrew or lapsed to unknown status. The best quantified treatment outcome is the Ponseti result in 352 patients and 546 feet: "93.4% of idiopathic and 72.2% of arthrogrypotic patients successfully achieved correction with Ponseti casting and Achilles tenotomy" ([PMID: 38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/)). Recomputing from those proportions gives Fisher exact OR 5.45, p = 0.0078, a risk difference of 21.2 percentage points (95% CI 0.3 to 42.1) and a 4.21-fold relative risk of failure. The wide interval reflects n = 18 in the arthrogrypotic arm. Surgical salvage uses "serial casting into extension, distal femoral osteotomies, distal femoral-guided growth, hemiepiphysiodesis, external fixation, capsulotomy, and soft-tissue releases" ([PMID: 31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/)), with documented hardware complications.

### <i class="fa-book-open"></i> Finding 10: GO evidence codes locate the single inferential step in the mechanism

UniProtKB:P11055 carries 26 GO annotations (7 molecular function, 10 cellular component, 9 biological process). Only three rest on direct experiment with code IMP: GO:0003009 skeletal muscle contraction, GO:0016887 ATP hydrolysis activity and GO:0046034 ATP metabolic process. The two terms that encode the disease phenotype, GO:0030326 embryonic limb morphogenesis and GO:0060325 face morphogenesis, are the only two in the whole set with code IC, inferred by curator. A curator wrote them after reading the human disease reports. This means the step in the causal chain from altered actomyosin kinetics to reduced fetal movement and failed joint modelling has no experimental annotation in any species, which agrees exactly with Finding 8: there is no mammalian mutant in which that step could have been measured.

---

## Evidence base

| PMID | Paper | Evidence type | How it is used |
|---|---|---|---|
| [16642020](https://pubmed.ncbi.nlm.nih.gov/16642020/) | *Mutations in embryonic myosin heavy chain (MYH3) cause Freeman-Sheldon syndrome and Sheldon-Hall syndrome* | Human genetics | Establishes *MYH3* as a cause of SHS ("nearly one-third of all cases") and predicts interference with catalytic activity. Foundation of sections 1, 2, 4 and 6. |
| [19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) | *Sheldon-Hall syndrome* (review) | Human clinical | Supplies the gene-agnostic SHS phenotype, the non-progressive natural history, the diagnostic criteria and the 50% gene-detection figure. <i class="fa-triangle-exclamation"></i> One intended quote about symptomatic therapy failed abstract validation and is paraphrased in section 12. |
| [25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/) | *Genotype-phenotype relationships in Freeman-Sheldon syndrome* | Human genetics | 43/46 (93%) kindreds with *MYH3* mutations, three residues explaining 91%. Supports the recurrence of T178 and R672. |
| [18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/) | *Embryonic myosin heavy-chain mutations cause distal arthrogryposis and developmental myosin myopathy that persists postnatally* | Human biopsy | Localises mutations to the ATP-binding pocket and shows the embryonic isoform is absent postnatally while myopathic change persists. Central to the temporal model. |
| [32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/) | *Drosophila myosin mutants model the disparate severity of type 1 and type 2B distal arthrogryposis and indicate an enhanced actin affinity mechanism* | Model organism | The only animal model of myosin-based DA. Supplies the functional mechanism and the A234T/Lys235 convergence. |
| [38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/) | *Bi-allelic variants in MYH3 cause recessively-inherited arthrogryposis* | Human genetics | Documents the dominant/recessive split in the *MYH3* allelic series, which the gnomAD constraint data explains. |
| [26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/) | *Developmental myosins: expression patterns and functional significance* | Review | The transient expression window and the persistence in extraocular, jaw-closing and spindle fibres. States the link from fetal contractile activity to joint and face development. |
| [26996280](https://pubmed.ncbi.nlm.nih.gov/26996280/) | *Molecularly proven mosaicism in phenotypically normal parent of a girl with Freeman-Sheldon Syndrome caused by a pathogenic MYH3 mutation* | Human clinical | The mosaicism and recurrence-risk basis of section 13. |
| [38689454](https://pubmed.ncbi.nlm.nih.gov/38689454/) | *Outcomes of Ponseti Method for the Treatment of Clubfeet in Children With Arthrogryposis* | Human clinical, retrospective | 93.4% vs 72.2% correction, from which OR 5.45 and the 21.2-point risk difference were recomputed. |
| [31305362](https://pubmed.ncbi.nlm.nih.gov/31305362/) | *Tension band plate-guided growth of knee-flexion deformity in arthrogryposis multiplex congenita* | Human clinical, case | The orthopaedic procedure set and a documented surgical adverse event. |
| [33104047](https://pubmed.ncbi.nlm.nih.gov/33104047/) | *A review of the orthopedic interventions and functional outcomes among a cohort of 114 children with arthrogryposis multiplex congenita* | Human clinical, cohort | The functional outcome figures: 98% independent ambulation in DA, 85.7% foot involvement, proximal sparing. |
| [32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/), [27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/), [18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/), [27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/), [35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/), [16101713](https://pubmed.ncbi.nlm.nih.gov/16101713/), [10451140](https://pubmed.ncbi.nlm.nih.gov/10451140/) | Anaesthesia case reports and reviews in Freeman-Sheldon syndrome | Human clinical, case | The perioperative hazard set and the non-triggering TIVA recommendation. <i class="fa-triangle-exclamation"></i> All are from the severe allelic form, with no denominators. |
| [29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/) | *A novel pathogenic MYH3 mutation in a child with Sheldon-Hall syndrome and vertebral fusions* | Human clinical, case | Extends the DA2B3 phenotype to carpal and vertebral fusion and argues for an *MYH3* role in bone development. |
| [40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/) | *Novel heterozygous mutation in MYH3 causes contractures, pterygia, and spondylocarpotarsal fusion syndrome 1* | Human clinical, case | The severe end of the allelic series and the prenatal imaging evidence. Provides the contrast that bounds DA2B3 prognosis. |
| [40443119](https://pubmed.ncbi.nlm.nih.gov/40443119/) | *Fetal Akinesia/Hypokinesia and Arthrogryposis of Neuromuscular Origin* | Human clinical, cohort | Diagnostic yield figures: 55/100 solved, 84.6% in myogenic cases, *MYH3* in 5.4% of solved. |
| [34940998](https://pubmed.ncbi.nlm.nih.gov/34940998/) | *Evolving fetal phenotypes and clinical impact of progressive prenatal exome sequencing pathways* | Human clinical, cohort | Prenatal exome yield 28.0% to 55.2%, turnaround 54.0 to 14.2 days, clinical impact 78.3%. |
| [42770475](https://pubmed.ncbi.nlm.nih.gov/42770475/) | *Time of diagnosis of congenital upper limb anomalies: a cohort study of 703 patients* | Human clinical, registry | Prenatal detection rate 7.0% overall, 12% of birth-visible anomalies. |
| [23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/), [21402185](https://pubmed.ncbi.nlm.nih.gov/21402185/), [21531865](https://pubmed.ncbi.nlm.nih.gov/21531865/), [19142688](https://pubmed.ncbi.nlm.nih.gov/19142688/), [25683120](https://pubmed.ncbi.nlm.nih.gov/25683120/), [38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/) | *TNNI2*, *TNNT3*, *MYH3*-DA1, clubfoot resequencing, *NALCN*, *STAC3* | Human genetics | Build the differential diagnosis table and establish genetic heterogeneity. [19142688](https://pubmed.ncbi.nlm.nih.gov/19142688/) is a useful negative: sarcomeric genes were not mutated in 31 familial clubfoot or vertical talus patients. |
| [39082517](https://pubmed.ncbi.nlm.nih.gov/39082517/), [40143324](https://pubmed.ncbi.nlm.nih.gov/40143324/), [43086753](https://pubmed.ncbi.nlm.nih.gov/43086753/), [40473223](https://pubmed.ncbi.nlm.nih.gov/40473223/) | Congenital Zika, Oropouche, trisomy 18, bovine sorghum arthrogryposis | Human and veterinary clinical | Phenocopies. They establish that acquired fetal akinesia reaches the same endpoint, and that DA2B3 has no environmental cause. |
| [37392376](https://pubmed.ncbi.nlm.nih.gov/37392376/), [27707793](https://pubmed.ncbi.nlm.nih.gov/27707793/) | *Myh3* transcriptional and microRNA regulation | In vitro, mouse cells | Normal regulation of the gene. No disease-specific epigenetic finding. |
| [30121012](https://pubmed.ncbi.nlm.nih.gov/30121012/), [25172430](https://pubmed.ncbi.nlm.nih.gov/25172430/) | *Tbx1* knockout palate, *FgfrL1* null muscle | Mouse | Evidence that mouse *Myh3* appears in the literature only as a readout or fibre marker, never as a mutated disease gene. Support the empty-mammalian-shelf finding. |
| [37705160](https://pubmed.ncbi.nlm.nih.gov/37705160/) | *Identification of two novel MYH3 variants causing different phenotypes in prenatal diagnosis* | Human genetics | Confirms the DA2B3 label maps to the *MYH3* form of SHS and names the full allelic series. |
| [31746383](https://pubmed.ncbi.nlm.nih.gov/31746383/) | Source of the five frequency-annotated DA2B3 HPO terms | Human clinical | All 3/3 frequencies in the HPO entry trace here, which is why the phenotype table carries a sample-size caveat. |

### Database sources

ClinVar (2,031 *MYH3* records, 156 P/LP), gnomAD v4 (7,310 *MYH3* variants, constraint via the GraphQL API), HPO (13 DA2B3 annotations), QuickGO (26 GO terms for UniProtKB:P11055), AlphaFold DB (AF-P11055-F1-model_v6), Alliance of Genome Resources (orthologs and alleles), ClinicalTrials.gov API v2 (20 arthrogryposis studies).

---

## Supported and refuted hypotheses

| # | Hypothesis | Verdict | Evidence |
|---|---|---|---|
| H1 | <i class="fa-circle-check"></i> DA2B3 pathogenic missense variants cluster in the myosin motor domain | **Supported** | 35/43 (81.4%) vs 35.8% expected, binomial p = 1.13e-9, enrichment 2.28-fold |
| H2 | <i class="fa-circle-check"></i> Dominant DA2B3 acts by gain of function or dominant negative, not haploinsufficiency | **Supported** | pLI = 1.06e-18 with 288 pLoF variants tolerated; missense Z = 4.57; 8/10 DA2B3 alleles absent from 1.6 M gnomAD alleles |
| H3 | <i class="fa-circle-check"></i> The static natural history is explained by transient fetal *MYH3* expression | **Supported** | MyHC-emb undetectable in patient biopsies ([PMID: 18695058](https://pubmed.ncbi.nlm.nih.gov/18695058/)); expression window established ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)); contractures non-progressive ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)) |
| H4 | <i class="fa-circle-check"></i> DA2B3 residues partition into a nucleotide/relay module and an actin-interface module | **Supported, descriptively** | K235 2.7 Å from Switch I, T178 7.0 Å from P-loop, R672 9.0 Å from P-loop; P601 15.5 Å and P542 17.3 Å from the cardiomyopathy loop |
| H5 | <i class="fa-circle-xmark"></i> DA2B3 residues are globally closer to myosin functional elements than random motor-domain residues | **Not confirmed** | Observed 12.44 Å vs null 16.08 ± 2.52 Å, z = -1.45, one-sided p = 0.0699 over 20,000 permutations at n = 8. Suggestive, not significant. |
| H6 | <i class="fa-circle-check"></i> Arthrogrypotic clubfoot responds less well to Ponseti casting than idiopathic clubfoot | **Supported, imprecise** | 72.2% vs 93.4%, Fisher OR 5.45, p = 0.0078, risk difference 21.2 points, 95% CI 0.3 to 42.1. The CI nearly touches zero at n = 18. |
| H7 | <i class="fa-circle-xmark"></i> A mammalian model of *MYH3* distal arthrogryposis exists | **Refuted** | Mouse 8 curated alleles and 0 disease models; rat 0; zebrafish 8 alleles and 0 phenotypes. *Drosophila Mhc* alone carries disease-model annotation (8). |
| H8 | <i class="fa-circle-xmark"></i> A drug or biological therapy is being tested for arthrogryposis | **Refuted** | 0 of 20 registered trials has a DRUG, BIOLOGICAL or GENETIC intervention |
| H9 | <i class="fa-circle-xmark"></i> Malignant hyperthermia susceptibility is established in *MYH3* arthrogryposis | **Not confirmed** | "Although an association with malignant hyperthermia has been suggested, this has not been confirmed" ([PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/)). No case with a positive contracture test or *RYR1* variant. |
| H10 | <i class="fa-circle-xmark"></i> The link from *MYH3* to limb and face development has experimental GO support | **Refuted** | GO:0030326 and GO:0060325 are the only IC-coded terms in the 26-term set, inferred by curator from the human disease |

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **No primary data.** This investigation used public databases and published literature only. No patient cohort, biopsy, imaging series or molecular dataset was analysed first-hand.

<i class="fa-triangle-exclamation"></i> **The DA2B3 HPO entry rests on one family.** All five frequency-annotated terms are 3/3 from [PMID: 31746383](https://pubmed.ncbi.nlm.nih.gov/31746383/). No phenotype frequency in this report derives from a DA2B3 cohort with a real denominator. Frequencies attached to the Sheldon-Hall description apply to a genetically mixed population in which *MYH3* explains roughly one third of cases.

<i class="fa-triangle-exclamation"></i> **The structural analysis used a single AlphaFold apo conformation.** No nucleotide and no actin were present, functional-element boundaries came from canonical myosin II numbering rather than from measurement on this model, and myosin elements move substantially between pre- and post-powerstroke states. The global proximity test at n = 8 was underpowered (p = 0.0699) and is reported as suggestive. The per-residue branch assignment is a structural hypothesis, not a demonstrated partition.

<i class="fa-triangle-exclamation"></i> **Step 5 of the causal chain is unmeasured.** The transition from altered actomyosin kinetics to reduced fetal movement has never been observed in a mammal. GO records it as IC. This is the single largest gap in the mechanism.

<i class="fa-triangle-exclamation"></i> **The perioperative evidence is extrapolated from Freeman-Sheldon syndrome.** It is case-report level with no denominators, and DA2B3 has milder craniofacial involvement, so the magnitude of airway risk in DA2B3 specifically is unknown.

<i class="fa-triangle-exclamation"></i> **The Ponseti effect size is imprecise.** The arthrogrypotic arm had 18 patients, of whom 12 had distal arthrogryposis, and the gene was not reported for any of them. The 95% CI for the risk difference runs from 0.3 to 42.1 percentage points.

<i class="fa-triangle-exclamation"></i> **One citation failed validation.** The intended verbatim quote from [PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) on symptomatic therapy did not match the stored abstract and is paraphrased in section 12 rather than quoted. All other quotations in this report were validated against stored abstracts.

<i class="fa-triangle-exclamation"></i> **OMIA could not be queried.** The animal natural-disease statement in section 14 is an absence of retrievable evidence, not a demonstrated absence of disease, because the OMIA record set is not indexed in NCBI esearch and the omia.org endpoint returned HTTP 404.

<i class="fa-triangle-exclamation"></i> **NCBI Gene IDs for the non-human orthologs were not retrieved** (repeated esearch rate limiting). Model organism database IDs are given instead.

### Open questions

<i class="fa-circle-question"></i> What determines severity within the *MYH3* allelic series? The clinical ordering (DA1 milder than DA2B3, DA2B3 milder than DA2A, DA2A milder than CPSFS) tracks residue position, but no quantitative genotype-severity model exists.

<i class="fa-circle-question"></i> Why do some *MYH3* alleles produce bone fusion (carpal, vertebral, spondylocarpotarsal) and others do not? [PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/) argues for a direct *MYH3* role in bone development; the mechanism is unknown.

<i class="fa-circle-question"></i> Are the orofacial features more persistent than the limb features because jaw-closing and extraocular muscles retain MyHC-emb after birth? This is testable and untested.

<i class="fa-circle-question"></i> Is there any genuine myopathic drug sensitivity in DA2B3, or is the malignant hyperthermia concern entirely association with the myopathy label?

---

## Proposed follow-up experiments

<i class="fa-flask"></i> **1. Build the missing mouse.** Generate a *Myh3* knock-in mouse carrying a recurrent DA2B3 allele (p.Arg672Cys is the obvious choice, given its recurrence and its position 9.0 Å from the P-loop) at the endogenous locus, so the gain-of-function stoichiometry is preserved. Phenotype in utero. The primary outcome is fetal movement, measured by high-frequency ultrasound or ex vivo time-lapse, with joint position and periarticular histology at E18.5. Relevant MP terms: abnormal skeletal muscle morphology, decreased fetal movement, joint contracture. **This experiment measures step 5 of the causal chain, the only step currently supported by nothing but curator inference.**

<i class="fa-flask"></i> **2. Patient-derived iPSC myotubes.** Differentiating human myotubes re-express MyHC-emb, so an iPSC line from a DA2B3 patient with an isogenic corrected control gives a human system in which the mutant protein is actually present. Measure actin-activated ATPase, in vitro motility, myotube traction force and sarcomere organisation. This tests the fly findings in human protein and would be the first in vitro DA2B3 model.

<i class="fa-flask"></i> **3. Molecular dynamics of the two branches.** Run the eight DA2B3 substitutions in both pre- and post-powerstroke myosin conformations with nucleotide and actin present, to replace the single-conformation AlphaFold distance proxy. The specific prediction to test: branch A alleles (T178, K235, M516, Y583, R672) perturb nucleotide-state transitions, branch B alleles (P542, P601) perturb actin detachment kinetics.

<i class="fa-flask"></i> **4. A DA2B3-specific deep phenotyping study.** The HPO entry for DA2B3 rests on three patients. A gene-stratified cohort of *MYH3*-confirmed Sheldon-Hall patients, phenotyped against HPO with frequencies and with a validated quality-of-life instrument, would replace borrowed gene-agnostic frequencies with real ones. The registry NCT05673265 (n = 230) is the obvious vehicle.

<i class="fa-arrow-right"></i> **5. Resolve the malignant hyperthermia question.** Review reported *MYH3* anaesthetic cases for any with in vitro contracture testing or *RYR1* sequencing. If none exists, the recommendation should be stated as what it is: non-triggering anaesthesia justified by the myopathy label, with MH susceptibility explicitly unproven. This changes nothing in practice and a good deal in how the risk is communicated.

<i class="fa-arrow-right"></i> **6. Submit DA2B3 HPO annotations.** The 12 phenotype terms currently annotated omit features documented in the *MYH3* Sheldon-Hall literature: Prominent nasolabial fold (HP:0031811), High palate (HP:0000218), Attached earlobe (HP:0009908), Webbed neck (HP:0000465), Vertical talus (HP:0001838), Carpal synostosis (HP:0009702), Vertebral fusion (HP:0002948). Submitting these with their source PMIDs is low cost and improves every downstream phenotype-driven diagnostic tool.

<i class="fa-arrow-right"></i> **7. Flag the PVS1 rule to ClinGen.** The gnomAD constraint data (pLI = 1.06 × 10⁻¹⁸, 288 tolerated pLoF variants) means PVS1 should not be applied to *MYH3* for a dominant DA2B3 or Freeman-Sheldon indication, while remaining appropriate for biallelic CPSFS. A gene-specific ACMG specification for *MYH3* would prevent misclassification of truncating variants as pathogenic for the dominant disorders.

---

## Ontology terms for knowledge base ingestion

**Disease:** MONDO:0032751 (DA2B3). Related: MONDO:0008675 (DA2A Freeman-Sheldon), MONDO:0020820 (DA2B1, *TNNI2*), MONDO:0032750 (DA2B2, *TNNT3*), MONDO:0032752 (DA2B4, *TPM2*), MONDO:0007157 (DA1A), MONDO:0008338 (CPSFS1A).

**Gene and protein:** HGNC:7573, NCBIGene:4621, ENSG00000109063, UniProt P11055, NM_002470.4.

**Phenotype (HPO):** HP:0012385, HP:0001181, HP:0009487, HP:0000494, HP:0000160, HP:0000508, HP:0004322, HP:0000325, HP:0001822, HP:0001762, HP:0010557, HP:0002650, HP:0000006. Extended from the SHS literature: HP:0031811, HP:0000218, HP:0009908, HP:0000465, HP:0001838, HP:0009702, HP:0002948, HP:0002094, HP:0002878.

**GO molecular function:** GO:0000146, GO:0003774, GO:0005524, GO:0016887, GO:0051015, GO:0005516, GO:0017018.

**GO cellular component:** GO:0016459, GO:0016460, GO:0005859, GO:0032982, GO:0030017, GO:0030016, GO:0043292, GO:0005737, GO:0005829, GO:0070062.

**GO biological process:** GO:0003009 [IMP], GO:0006936 [IBA], GO:0030049 [TAS], GO:0030048 [NAS], GO:0045214 [NAS], GO:0046034 [IMP], GO:0007517 [TAS], GO:0030326 [IC], GO:0060325 [IC]. <i class="fa-triangle-exclamation"></i> Carry GO:0030326 and GO:0060325 with their IC evidence code visible so downstream users do not read them as experimental support.

**Cell Ontology:** CL:0000187, CL:0000515, CL:0008002, CL:0000680, CL:0000188.

**UBERON:** UBERON:0001134, UBERON:0002385, UBERON:0000982, UBERON:0002102, UBERON:0002103, UBERON:0002398, UBERON:0003221, UBERON:0002387, UBERON:0000975, UBERON:0001456, UBERON:0000165, UBERON:0001711, UBERON:0001130, UBERON:0002410, UBERON:0001570, UBERON:0001716, UBERON:0002048.

**CHEBI:** CHEBI:30616 (ATP), CHEBI:456216 (ADP), CHEBI:43474 (hydrogenphosphate), CHEBI:29108 (calcium 2+).

**NCIT:** NCIT:C15719, NCIT:C97140, NCIT:C15313, NCIT:C50109, NCIT:C15329, NCIT:C94415, NCIT:C51696, NCIT:C51708, NCIT:C15270, NCIT:C16220.

**NCBITaxon (orthologs):** NCBITaxon:9606, 10090, 10116, 7955, 8355, 8364, 7227, 6239, 559292.


## Artifacts

- [OpenScientist final report](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist plot 8](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_8.json)
![OpenScientist plot 8](Distal_Arthrogryposis_Type_2B3-deep-research-openscientist_artifacts/provenance_plot_8.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 49 |
| Quoted claims found in source | 49 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 39 |
| On topic | 18 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 107 |
| Resolved | 100 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 49 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 14 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032751` (5 mentions) - the report calls it "MONDO", "DA2B3"; MONDO calls it **arthrogryposis, distal, type 2B3**
- `MONDO:0008338` (2 mentions) - the report calls it "CPSFS1A"; MONDO calls it **contractures, pterygia, and spondylocarpotarsal fusion syndrome 1A**
- `GO:0030326` (6 mentions) - the report calls it "IC"; GO calls it **embryonic limb morphogenesis**
- `GO:0060325` (6 mentions) - the report calls it "IC"; GO calls it **face morphogenesis**
- `GO:0003009` (3 mentions) - the report calls it "IMP"; GO calls it **skeletal muscle contraction**
- `GO:0046034` (4 mentions) - the report calls it "IMP"; GO calls it **ATP metabolic process**
- `GO:0006936` (2 mentions) - the report calls it "IBA"; GO calls it **muscle contraction**
- `GO:0030049` (2 mentions) - the report calls it "TAS"; GO calls it **muscle filament sliding**
- `GO:0030048` (2 mentions) - the report calls it "NAS"; GO calls it **actin filament-based movement**
- `GO:0045214` (2 mentions) - the report calls it "NAS"; GO calls it **sarcomere organization**
- `GO:0007517` (2 mentions) - the report calls it "TAS"; GO calls it **muscle organ development**
- `UBERON:0002410` (2 mentions) - the report calls it "Extraocular muscle"; UBERON calls it **autonomic nervous system**
- `UBERON:0001570` (2 mentions) - the report calls it "Masticatory (jaw-closing) muscle"; UBERON calls it **inferior pharyngeal constrictor**
- `MONDO:0032752` (2 mentions) - the report calls it "DA2B4, *TPM2"; MONDO calls it **developmental and epileptic encephalopathy, 75**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0008675` (2 mentions) - the report calls it "DA2A Freeman-Sheldon"; MONDO calls it **Freeman-Sheldon syndrome**
- `CHEBI:30616` (2 mentions) - the report calls it "ATP"; CHEBI calls it **ATP(4-)**, and lists "ATP" among its other names
- `CHEBI:456216` (2 mentions) - the report calls it "ADP"; CHEBI calls it **ADP(3-)**, and lists "ADP" among its other names
- `UBERON:0000165` (2 mentions) - the report calls it "Mouth / oral opening"; UBERON calls it **mouth**, and lists "mouth cavity" among its other names
- `NCBITaxon:559292` (1 mention) - the report calls it "Saccharomyces cerevisiae"; NCBITaxon calls it **Saccharomyces cerevisiae S288C**
- `MONDO:0020820` (2 mentions) - the report calls it "DA2B1, *TNNI2"; MONDO calls it **distal arthrogryposis type 2B1**, and lists "DA2B1" among its other names
- `MONDO:0032750` (2 mentions) - the report calls it "DA2B2, *TNNT3"; MONDO calls it **arthrogryposis, distal, type 2B2**, and lists "DA2B2" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0032751` - called "MONDO", "DA2B3"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `NCBIGene`, `ORPHA`, `MGI`, `RGD`, `UniProtKB`.