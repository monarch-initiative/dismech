---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-09T18:56:46.412460'
end_time: '2026-12-09T19:50:36.803703'
duration_seconds: 3230.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Patent Ductus Arteriosus 2
  mondo_id: MONDO:0014878
  category: Mendelian
  causal_genes: TFAP2B
  omim_id: OMIM:617035
  synonyms: patent ductus arteriosus 2; PDA2; patent ductus arteriosus type 2; PDA2
provider_config:
  timeout: 7000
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
    timeout: 7000
provider_instance_url: https://www.openscientist.io
provider_job_id: ed0de017-c716-4b8f-9b42-158cd8081ba0
provider_job_url: https://www.openscientist.io/job/ed0de017-c716-4b8f-9b42-158cd8081ba0
run_metadata:
  job_id: ed0de017-c716-4b8f-9b42-158cd8081ba0
citation_count: 70
reference_validation:
  total_references: 70
  verified: 70
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 18
  relevance_assessed: 70
  on_topic: 23
  off_topic: 3
  off_topic_references:
  - PMID:29436516
  - PMID:16420676
  - PMID:21539825
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 73
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 60
  labels_matching: 58
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014878
    reported_labels:
    - <i class="fa-solid fa-database"></i> Mondo
    ontology_label: patent ductus arteriosus 2
  labels_variant: 1
  not_configured: 9
  not_configured_terms:
  - OMIM:617035
  - OMIM:169100
  - UniProtKB:Q92481
  - MGI:104671
  - Orphanet:46627
  - MESH:C566815
  - ICD9:759
  - SCTID:703534001
  - DOID:0060563
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 18
artifact_sources:
  openscientist_artifacts_zip: 18
artifacts:
- filename: final_report.html
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_tfap2b_clinvar.csv
  path: Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_tfap2b_clinvar.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist tfap2b clinvar
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Patent Ductus Arteriosus 2
- **MONDO ID:** MONDO:0014878 (if available)
- **Causal gene(s):** TFAP2B
- **OMIM:** OMIM:617035
- **Synonyms:** patent ductus arteriosus 2; PDA2; patent ductus arteriosus type 2; PDA2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Patent Ductus Arteriosus 2** covering all of the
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

# Patent ductus arteriosus 2 (MONDO:0014878, TFAP2B): disease characteristics report

## Summary

Patent ductus arteriosus 2 (MONDO:0014878, OMIM:617035) is an autosomal dominant failure of postnatal closure of the ductus arteriosus caused by heterozygous variants in **TFAP2B** (HGNC:11743), the gene at 6p12.3 encoding transcription factor AP-2 beta (UniProt Q92481, 460 aa, NM_003221.4 / NP_003212.2). The disease name is a serial number that does not name its gene, and the gene it names is shared with a second OMIM entry: TFAP2B also causes Char syndrome (MONDO:0008209, OMIM:169100). The two entries are one allelic series at one gene, split by variant class.

Two mutation mechanisms operate at this locus and they leave different signatures in population data. TFAP2B is strongly intolerant of loss of function in gnomAD v4 (9 observed pLoF against 44.26 expected, o/e 0.203 with 90% CI 0.123-0.355, pLI 0.99997, LoF Z 4.50), so splice and truncating alleles that trigger nonsense-mediated decay are plausible disease alleles acting through haploinsufficiency; these are the alleles reported in families with isolated, nonsyndromic PDA ([PMID: 21643846](https://pubmed.ncbi.nlm.nih.gov/21643846/), [PMID: 18752453](https://pubmed.ncbi.nlm.nih.gov/18752453/), [PMID: 24507797](https://pubmed.ncbi.nlm.nih.gov/24507797/)). Missense variation across the protein as a whole is close to neutral (509 observed against 600.05 expected, o/e 0.848, missense Z 1.59), so missense pathogenicity depends on position. Pathogenic missense alleles cluster in the basic DNA-binding region (7 of 11 pathogenic missense in codons 230-290 against 11 of 96 benign and VUS missense, Fisher OR 13.5, p = 2.67e-4), where they dimerise normally but fail to bind DNA and poison wild-type AP-2, giving the fully syndromic Char phenotype ([PMID: 10802654](https://pubmed.ncbi.nlm.nih.gov/10802654/), [PMID: 11505339](https://pubmed.ncbi.nlm.nih.gov/11505339/)).

The cellular lesion sits in neural-crest-derived ductal smooth muscle. A CRISPR knock-in of the human isolated-PDA allele Tfap2b c.435_438delCCGG gives delayed ductal closure with abnormal ductal smooth muscle development in mouse ([PMID: 29804851](https://pubmed.ncbi.nlm.nih.gov/29804851/)), and the Tfap2b null has an unclosed duct 6 hours after birth ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)). The transcriptional step between reduced AP-2 beta dosage and the ductal closure programme is inference, not demonstration: GO:0097070 (ductus arteriosus closure) is annotated to Q92481 by ISS and IEA only, and across 31 biological process terms the organ-level ones have experimental support in 1 of 15 cases against 12 of 16 for transcriptional and cellular terms (Fisher OR 42, p = 1.71e-4). Management is mechanical closure of the duct plus genetic counselling, with no genotype-directed therapy and no PDA2-specific prevalence figure anywhere in the literature reviewed here.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Pathogenic missense alleles cluster in the basic DNA-binding domain

Of the pathogenic and likely pathogenic TFAP2B alleles in ClinVar with a resolvable protein position (223 records pulled through NCBI E-utilities), 11 are missense, 9 nonsense and 7 frameshift. Seven of the 11 pathogenic missense alleles fall in codons 230-290, against 11 of 96 benign, likely benign and VUS missense alleles in the same window (Fisher exact OR 13.52, p = 2.67e-4). Recurrent pathogenic sites are Arg236 (c.706C>T p.Arg236Cys and c.706C>A p.Arg236Ser, legacy numbering R225C and R225S), Ala275, Arg285 and Arg300. Truncating alleles are spread from codon 51 to codon 382 with no clustering. The one well-documented pathogenic missense outside the window, c.218C>G (p.Pro73Arg, legacy P62R), sits in the disordered N-terminal transactivation region at the PY motif that binds KCTD1 ([PMID: 33000225](https://pubmed.ncbi.nlm.nih.gov/33000225/)).

{{figure:plot_1.png|caption=TFAP2B variant positions mapped onto the 460 aa protein. Pathogenic and likely pathogenic missense alleles concentrate in the basic DNA-binding region at codons 230-290 (Fisher OR 13.5, p = 2.7e-4), while nonsense and frameshift alleles scatter from codon 51 to codon 382.}}

### <i class="fa-solid fa-chart-column"></i> The ClinVar genotype-phenotype split is directionally right and underpowered

Cross-tabulating molecular class against assigned trait for the 43 pathogenic or likely pathogenic records gives Char syndrome 6 missense, 2 frameshift, 1 nonsense and 1 splice, against PDA2 1 frameshift, 1 splice and 0 missense. Restricted to the 12 variants carrying either disease label, basic-domain missense against all other classes gives Fisher OR = infinity, p = 0.515. All 4 basic-domain missense alleles are assigned to Char and none to PDA2, which is the predicted direction, but the test does not reach significance and 12 of the 43 pathogenic records carry no disease-specific label at all. <i class="fa-solid fa-circle-xmark"></i> The genotype-phenotype correlation therefore rests on the primary family reports and on functional assays, not on aggregate variant databases.

{{figure:plot_4.png|caption=ClinVar TFAP2B pathogenic variant class against assigned disease. Basic-domain missense alleles are assigned to Char syndrome and splice and frameshift alleles to patent ductus arteriosus 2, but with only 12 labelled variants the association is not significant (Fisher p = 0.515).}}

### <i class="fa-solid fa-chart-line"></i> Loss-of-function constraint and missense constraint diverge

gnomAD v4 (GraphQL API, ENSG00000008196, GRCh38) catalogues 2120 TFAP2B variants. Of these 32 are predicted loss of function with summed allele count 45 and a maximum allele frequency of 1.38e-5; of 650 missense variants only one exceeds AF 1e-3.

| Metric | Observed | Expected | o/e (90% CI) | Z or pLI |
|---|---|---|---|---|
| <i class="fa-solid fa-arrow-trend-down"></i> Loss of function | 9 | 44.26 | 0.203 (0.123-0.355) | pLI 0.99997, Z 4.50 |
| <i class="fa-solid fa-scale-balanced"></i> Missense | 509 | 600.05 | 0.848 (0.789-0.913) | Z 1.59 |

Published Char and PDA2 alleles are absent or near-absent from gnomAD v4: p.Glu315Ala, p.Leu284Ser, p.Arg236Cys and p.Arg236Ser are not observed; p.Thr306Met has AC 6 (AF 3.718e-6); p.Pro73Arg has AC 1 (AF 6.841e-7). This supports ACMG PM2 for the reported alleles and justifies restricting PM1 to the basic domain rather than applying it across the whole protein, which is how PM1 was used to classify p.Glu315Ala ([PMID: 39097275](https://pubmed.ncbi.nlm.nih.gov/39097275/)).

### <i class="fa-solid fa-circle-xmark"></i> p.Val336Ile is refuted as a penetrant Mendelian allele

c.1006G>A (p.Val336Ile) was reported in 20 individuals in a Thai cohort, including 2 of 100 normal controls, with a founder effect proposed ([PMID: 28381879](https://pubmed.ncbi.nlm.nih.gov/28381879/)). In gnomAD v4 it has AC 442, AN 1,461,856, AF 3.024e-4, giving a Hardy-Weinberg heterozygote frequency of 6.045e-4, or 60.5 carriers per 100,000 people. If Char syndrome prevalence is below 1 per 1,000,000, the maximum penetrance compatible with that carrier frequency is 0.17%; at an optimistic 1 per 100,000 the ceiling is 1.65%. The Thai control frequency of 2 of 100 carriers is far above the global allele frequency (exact binomial of 2 of 100 against p = 3.024e-4 gives p = 4.44e-4), consistent with the regional enrichment the authors proposed. The allele should not be returned as causal for PDA2.

{{figure:plot_5.png|caption=TFAP2B population genetics. Left, loss-of-function constraint (o/e 0.203) against near-neutral missense constraint (o/e 0.848). Centre, allele frequencies of published disease alleles on a log scale, with p.Val336Ile three orders of magnitude above the rest. Right, the penetrance ceiling for p.Val336Ile as a function of assumed disease prevalence.}}

### <i class="fa-solid fa-arrow-trend-down"></i> TFAP2B is nearly absent from adult arteries

GTEx v8 median gene-level expression across 54 adult tissues puts cardiovascular tissues at the bottom of the distribution: Artery_Coronary 0.0243 TPM, Artery_Tibial 0.0235, Artery_Aorta 0.0162, Heart_Atrial_Appendage 0.0153, Lung 0.0138, Heart_Left_Ventricle 0.0051. The top tissues are Kidney_Medulla 17.37, Breast_Mammary_Tissue 7.74, Brain_Cerebellum 6.82, Skin_Sun_Exposed 6.57, Esophagus_Mucosa 5.34 and Kidney_Cortex 2.98. Kidney medulla exceeds aorta by about 1070-fold. The human ductus arteriosus is not a GTEx tissue because it has involuted into the ligamentum arteriosum by adulthood, and mouse in situ hybridisation shows Tfap2b transcript present throughout ductal development ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)). The requirement for TFAP2B is therefore bounded to a fetal and early neonatal window, which rules out postnatal gene replacement as a route to treating the ductal phenotype.

{{figure:plot_2.png|caption=GTEx v8 median TFAP2B expression across adult tissues. Kidney medulla (17.4 TPM) exceeds aorta (0.016 TPM) by about 1070-fold, so the gene that causes an arterial defect is effectively off in adult arteries.}}

### <i class="fa-solid fa-magnifying-glass"></i> The organ-level function of AP-2 beta is annotated, not demonstrated

QuickGO returns 90 annotations for UniProtKB:Q92481 (48 biological process, 31 molecular function, 11 cellular component) spanning 31 distinct process terms. The evidence-code census is IDA 21, IEA 21, ISS 12, IPI 11, IBA 7, TAS 6, IMP 6, ISA 2, IEP 2, NAS 1, IC 1. Classifying the 31 process terms as organ or developmental against transcriptional or cellular, and asking whether each has any experimental code (EXP, IDA, IPI, IMP, IGI, IEP), gives 1 of 15 organ-level terms with experimental support against 12 of 16 transcriptional terms (Fisher OR 42, p = 1.71e-4). The only organ-level term with experimental support is GO:0010842 (retina layer formation), evidence IEP. Every disease-relevant process term rests on inference: GO:0097070 (ductus arteriosus closure) ISS and IEA; GO:0048745 (smooth muscle tissue development) IEA; GO:0035909 (aorta morphogenesis) ISS and IEA; GO:0030510 (regulation of BMP signaling pathway) ISS and IEA; GO:0035136 (forelimb morphogenesis) and GO:0035137 (hindlimb morphogenesis) ISS and IEA; GO:0048485 (sympathetic nervous system development) ISS; GO:0001822 (kidney development) ISS; GO:0072044 (collecting duct development) ISS and IEA.

{{figure:plot_6.png|caption=GO evidence codes for AP-2 beta (Q92481). Transcriptional and cellular process terms carry experimental codes in 12 of 16 cases, organ-level and developmental terms in 1 of 15 (Fisher OR 42, p = 1.7e-4). GO:0097070 (ductus arteriosus closure) has ISS and IEA only.}}

### <i class="fa-solid fa-microscope"></i> Mouse models reproduce PDA2 allele-specifically, and MGI curation misses it

The Alliance of Genome Resources returns 132 distinct phenotype statements for mouse Tfap2b (MGI:104671). Classified by organ system: craniofacial 43, nervous 14, cardiovascular 9, lethality or growth 7, skin or pigment 5, limb or digit 2, respiratory 1, adrenal 1, other 60. The string "ductus" occurs zero times in the entire payload. The nine cardiovascular statements are abnormal aortic arch development, abnormal aortic arch morphology, abnormal blood vessel morphology, abnormal heart ventricle outflow tract morphology, interrupted aortic arch, interrupted aortic arch type B, persistent right dorsal aorta, pulmonary valve atresia and pulmonary valve stenosis. The ductal phenotype exists only in the primary papers. <i class="fa-solid fa-triangle-exclamation"></i> Any knowledge base assembled from MGI phenotype terms alone would report no mouse ductal phenotype for the gene that defines ductal disease.

{{figure:plot_7.png|caption=Mouse Tfap2b phenotype statements (n = 132, MGI:104671) by organ system. Craniofacial terms dominate, nine cardiovascular statements describe aortic arch and outflow tract defects, and no statement mentions the ductus arteriosus.}}

---

## 1. Disease information

Patent ductus arteriosus 2 is persistence of a patent ductus arteriosus (UBERON:0005440, ductus arteriosus) beyond the normal window of postnatal closure, inherited as an autosomal dominant Mendelian trait and caused by heterozygous variants in TFAP2B. The duct closes functionally within the first 72 to 96 hours after birth, with anatomical closure over the following 14 days; a duct still open after the third month of life is treated as a congenital heart anomaly with a left-to-right shunt ([PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/)).

| Resource | Identifier for PDA2 |
|---|---|
| <i class="fa-solid fa-database"></i> Mondo | MONDO:0014878 |
| OMIM | 617035 |
| MedGen | C4284595, 924886 |
| UMLS | C4284595 |
| GARD | 0018489 |
| Orphanet | none assigned |
| MeSH | none assigned |
| ICD-10 / ICD-11 | none specific to PDA2 |
| SNOMED CT | none assigned |

Synonyms are patent ductus arteriosus 2, PDA2 and patent ductus arteriosus type 2. The allelic disorder MONDO:0008209 (Char syndrome), OMIM:169100, carries the fuller identifier set: Orphanet:46627, MESH:C566815, ICD9:759.89, SCTID:703534001, DOID:0060563. Variants at other PDA loci, including MONDO:0024266 (patent ductus arteriosus 3), are outside this report. Information here comes from aggregated disease-level resources (OMIM, ClinVar, HPO, gnomAD, GTEx, QuickGO, Alliance of Genome Resources) and from published case series and family studies. No EHR or individual-patient dataset was used.

## 2. Etiology

**Causal factors.** Heterozygous germline TFAP2B variants are the only established Mendelian cause. Two allelic mechanisms operate: haploinsufficiency from splice and truncating alleles, and dominant-negative interference from basic-domain missense alleles. Splice-site alleles produce mRNAs with frameshifts expected to undergo nonsense-mediated decay, resulting in haploinsufficiency ([PMID: 15684060](https://pubmed.ncbi.nlm.nih.gov/15684060/)). Basic-domain missense proteins "dimerized properly in vitro, but showed abnormal binding to TFAP2 target sequence", and "Dimerization of both mutants with normal TFAP2B adversely affected transactivation, demonstrating a dominant-negative mechanism" ([PMID: 10802654](https://pubmed.ncbi.nlm.nih.gov/10802654/)).

**Genetic risk factors.** Causal alleles are listed in section 4. No susceptibility locus or modifier gene has been established in humans. Mouse genetic background modifies survival of the Tfap2b null strongly ([PMID: 12695560](https://pubmed.ncbi.nlm.nih.gov/12695560/)), which predicts unidentified human modifiers without naming them. A long-range cis-regulatory mechanism exists: a Pkhd1 deletion acting in cis removes Tfap2b and AP-2 beta expression from periocular mesenchymal cells at E13.5, and "the Pkhd1del3-67 deletion disrupts features of the Pkhd1-Tfap2b genomic architecture essential for Tfap2b cell-specific function" ([PMID: 42618573](https://pubmed.ncbi.nlm.nih.gov/42618573/)). Non-coding variation at 6p12.3 could therefore change AP-2 beta dosage in a cell-type-specific way without touching the coding sequence. That is an inference from mouse, untested in humans.

**Environmental risk factors for the lesion.** Prematurity dominates: PDA is present in 45% of premature infants with birth weight under 1750 g and about 80% under 1200 g ([PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/)). Congenital rubella is the main infectious cause (section 5). Ecological associations have been reported with maternal aluminium exposure ([PMID: 38274332](https://pubmed.ncbi.nlm.nih.gov/38274332/)) and with hydraulic fracturing activity in the Barnett Shale region of Texas ([PMID: 37089285](https://pubmed.ncbi.nlm.nih.gov/37089285/)); both are weak observational designs.

**Protective factors.** No protective allele is known. Third-trimester NSAID exposure acts in the opposite direction, inducing premature ductal closure ([PMID: 17195821](https://pubmed.ncbi.nlm.nih.gov/17195821/)), which is a hazard for duct-dependent circulations rather than a protective factor for PDA2.

**Gene-environment interactions.** <i class="fa-solid fa-circle-question"></i> None demonstrated for TFAP2B. The plausible interaction, between a TFAP2B dosage allele and prematurity, which impair ductal closure through different arms of the same process, has not been tested in any cohort.

## 3. Phenotypes

The HPO annotation API gives OMIM:617035 only four annotations, all with onset and frequency unspecified: HP:0001643 (Patent ductus arteriosus), HP:0004209 (Clinodactyly of the 5th finger), HP:0003577 (Congenital onset) and HP:0000006 (Autosomal dominant inheritance). The allelic OMIM:169100 carries 17 to 18 annotations, also without frequency data.

| Phenotype | HPO term | Type | Onset | Frequency data |
|---|---|---|---|---|
| <i class="fa-solid fa-heart-pulse"></i> Patent ductus arteriosus | HP:0001643 | Structural, cardiovascular | Congenital | None in HPO |
| Clinodactyly of the 5th finger | HP:0004209 | Physical manifestation | Congenital | None in HPO |
| Distal fifth finger symphalangism | HP:0009244 | Physical manifestation | Congenital | None in HPO |
| Short philtrum | HP:0000322 | Physical manifestation | Congenital | None in HPO |
| Hypertelorism | HP:0000316 | Physical manifestation | Congenital | None in HPO |
| Broad nasal tip | HP:0000455 | Physical manifestation | Congenital | None in HPO |
| Broad forehead | HP:0000337 | Physical manifestation | Congenital | None in HPO |
| Ptosis | HP:0000508 | Clinical sign | Congenital | None in HPO |
| Strabismus | HP:0000486 | Clinical sign | Congenital | None in HPO |
| Low-set ears | HP:0000369 | Physical manifestation | Congenital | None in HPO |
| Protruding ear | HP:0000411 | Physical manifestation | Congenital | None in HPO |
| Highly arched eyebrow | HP:0002553 | Physical manifestation | Congenital | None in HPO |
| Thick eyebrow | HP:0000574 | Physical manifestation | Congenital | None in HPO |
| Triangular mouth | HP:0000207 | Physical manifestation | Congenital | None in HPO |
| Hypodontia | HP:0000668 | Physical manifestation | Childhood, with dentition | None in HPO |
| Sensorineural hearing impairment | HP:0000407 | Functional | Reported in one carrier | Single case |
| Polydactyly | HP:0010442 | Physical manifestation | Congenital | Single case |
| Diabetes insipidus | HP:0000873 | Laboratory abnormality | Reported in one carrier | Single case |
| Mild intellectual disability | HP:0001256 | Cognitive | Childhood | None in HPO |
| Global developmental delay | HP:0001263 | Cognitive | Childhood | None in HPO |
| Parasomnia | HP:0025234 | Behavioural | Childhood | None in HPO |

Downstream cardiac consequences of an uncorrected shunt include HP:0001635 (Congestive heart failure), HP:0002092 (Pulmonary arterial hypertension), HP:0001508 (Failure to thrive) and HP:0031670 (Continuous heart murmur), the sign that usually prompts echocardiography.

**Severity and progression.** Severity is variable and the cardiac feature is not obligate. A six-generation Danish family carrying c.851T>C (p.Leu284Ser) had at least 20 affected members, and all 10 available for testing were heterozygous for the variant ([PMID: 29683802](https://pubmed.ncbi.nlm.nih.gov/29683802/)). A de novo basic-domain frameshift carrier "presented mainly with musculoskeletal features of Char syndrome. No PDA was identified at presentation" ([PMID: 30579973](https://pubmed.ncbi.nlm.nih.gov/30579973/)). Vaughan and Basson describe the syndrome as including patent ductus arteriosus "with variable penetrance" ([PMID: 11376442](https://pubmed.ncbi.nlm.nih.gov/11376442/)). The ductal lesion itself is stable; its haemodynamic consequences progress if the duct stays open.

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to a genotyped TFAP2B cohort. Per-phenotype quality-of-life impact is not available for PDA2.

## 4. Genetic and molecular information

**Causal gene.** TFAP2B, HGNC:11743, NCBI Gene 7021, Ensembl ENSG00000008196, UniProt Q92481, chr6:50,818,702-50,847,619 (GRCh38), gene MIM 601601, protein 460 aa.

**Domain architecture (InterPro on Q92481).** IPR004979 (Transcription factor AP-2) spans residues 13-460. IPR008122 (Transcription factor AP-2 beta) matches at 32-50, 164-176, 184-194 and 216-228. IPR013854 (Transcription factor AP-2, C-terminal) spans 230-424 and contains the basic DNA-binding stretch and the helix-span-helix dimerisation module. UniProt annotates residues 30-139 and 435-460 as disordered. Every reported Char syndrome missense allele (p.Arg236Cys, p.Arg236Ser, p.Leu284Ser, p.Thr306Met, p.Glu315Ala) lies inside IPR013854; p.Pro73Arg lies in the disordered N-terminal region at the PY motif.

**ClinVar content (223 records).** 25 Pathogenic, 17 Likely pathogenic, 1 Pathogenic/Likely pathogenic, 3 Conflicting, 103 VUS, 69 benign or likely benign. Among 185 SNVs: 112 missense, 36 synonymous, 25 intronic, 9 nonsense, 7 frameshift, 6 splice site.

| Allele | Class | Assigned trait | gnomAD v4 |
|---|---|---|---|
| c.439_442del (p.Pro147fs) | Frameshift | Patent ductus arteriosus 2 | Absent |
| c.541-2A>T | Splice acceptor | Patent ductus arteriosus 2 | Absent |
| c.601+5G>A | Splice region | Isolated PDA kindred | Absent |
| c.435_438delCCGG | Small deletion | Isolated PDA kindred | Absent |
| c.706C>T (p.Arg236Cys) | Missense, basic domain | Char syndrome | Absent |
| c.706C>A (p.Arg236Ser) | Missense, basic domain | Char syndrome | Absent |
| c.824C>A (p.Ala275Asp) | Missense, basic domain | Char syndrome | Absent |
| c.854G>A (p.Arg285Gln) | Missense, basic domain | Char syndrome | Absent |
| c.851T>C (p.Leu284Ser) | Missense, basic domain | Char syndrome | Absent |
| c.917C>T (p.Thr306Met) | Missense, de novo | Char syndrome | AC 6, AF 3.718e-6 |
| c.944A>C (p.Glu315Ala) | Missense, de novo | Char syndrome | Absent |
| c.218C>G (p.Pro73Arg) | Missense, PY motif | PDA-predominant | AC 1, AF 6.841e-7 |
| c.650delG (p.Gly217Alafs*32) | Frameshift, de novo | Char syndrome without PDA | Absent |
| c.1006G>A (p.Val336Ile) | Missense | Not Mendelian, refuted here | AC 442, AF 3.024e-4 |

**Functional consequences.** Loss of function through NMD for splice and truncating alleles; dominant negative for basic-domain missense; loss of coactivator recruitment with retained DNA binding for the PY-motif allele. All reported alleles are germline. <i class="fa-solid fa-circle-question"></i> No somatic TFAP2B variant has been linked to PDA2; TFAP2B somatic biology in alveolar rhabdomyosarcoma, neuroblastoma and breast cancer ([PMID: 33720400](https://pubmed.ncbi.nlm.nih.gov/33720400/)) is unrelated to this disease.

**Modifier genes.** None established in humans.

**Epigenetic information.** No methylation or histone-modification signature has been reported for PDA2. Single-cell ATAC profiling of mouse kidney identifies Tfap2b as a transcription factor associated with distal tubule fate ([PMID: 33859189](https://pubmed.ncbi.nlm.nih.gov/33859189/)), which is cell-fate regulation by the gene rather than an epigenetic lesion in the disease.

**Chromosomal abnormalities.** None reported as a cause of PDA2. The Char locus was mapped to 6p12-p21 by linkage before the gene was cloned (maximal two-point LOD 8.39 with D6S1638 at theta = 0.00, [PMID: 10368122](https://pubmed.ncbi.nlm.nih.gov/10368122/)).

## 5. Environmental information

**Infectious agents.** Congenital rubella is the main non-genetic cause of persistent PDA and the main differential for a dysmorphic infant with a patent duct. Indian national sentinel surveillance enrolled 4578 suspected congenital rubella syndrome cases, of which 558 (12.2%) were laboratory confirmed; "419 (75.1%) laboratory confirmed cases had structural heart defects ... with ventricular septal defect (42.7%), atrial septal defect (39.4%), patent ductus arteriosus (36.5%), and tetralogy of Fallot as the commonest defects (4.5%)", and "Laboratory confirmed CRS cases had higher odds of left to right shunt lesions (OR = 1.58, 95% CI: 1.15-2.17). This was mainly on account of a significant association of PDA with CRS (OR = 1.77, 95% CI: 1.42-2.21)" ([PMID: 37662056](https://pubmed.ncbi.nlm.nih.gov/37662056/)). Mortality was higher with complex heart defects (HR 2.04, 95% CI 1.26-3.30). Individual cases combine PDA with cataract and sensorineural hearing loss ([PMID: 39171203](https://pubmed.ncbi.nlm.nih.gov/39171203/), [PMID: 34309677](https://pubmed.ncbi.nlm.nih.gov/34309677/)).

**Environmental and lifestyle factors.** Prematurity is the dominant non-genetic risk factor for a persistently open duct. Maternal aluminium exposure above 2408 microgram/L in cord blood was associated with congenital heart defects including patent ductus arteriosus in a matched case-control study of 97 cases and 194 controls ([PMID: 38274332](https://pubmed.ncbi.nlm.nih.gov/38274332/)). Hydraulic fracturing activity was ecologically associated with PDA risk in four Texas counties ([PMID: 37089285](https://pubmed.ncbi.nlm.nih.gov/37089285/)). Neither design supports a causal claim. No smoking, diet, alcohol or occupational exposure has been linked specifically to TFAP2B-related PDA.

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous TFAP2B variant arises de novo or is inherited. A splice or truncating allele **leads to** nonsense-mediated decay and about 50% AP-2 beta protein; a basic-domain missense allele **leads to** a protein that dimerises normally but cannot bind the GCCNNNGGC target, which **results in** poisoning of wild-type homodimers and of AP-2 alpha/AP-2 beta heterodimers, dropping transactivation below the 50% expected from simple dosage loss.
2. Reduced functional AP-2 beta **leads to** reduced transcriptional output at AP-2 target promoters in neural-crest-derived cells. <i class="fa-solid fa-triangle-exclamation"></i> **This is where the evidence thins.** The molecular function is experimentally demonstrated: GO:0003700 (DNA-binding transcription factor activity), GO:0000978 (RNA polymerase II cis-regulatory region sequence-specific DNA binding) and GO:0001228 (DNA-binding transcription activator activity, RNA polymerase II-specific) by IDA; GO:0042803 (protein homodimerization activity) and GO:0046982 (protein heterodimerization activity) by IPI; GO:1990837 (sequence-specific double-stranded DNA binding) and localisation to GO:0005634 (nucleus) by IDA. The organ-level consequence is annotated by sequence similarity only, with organ-level process terms experimentally supported in 1 of 15 cases against 12 of 16 transcriptional terms (Fisher OR 42, p = 1.71e-4), and GO:0097070 (ductus arteriosus closure) carrying ISS and IEA alone.
3. Reduced AP-2 beta output in the ductal wall **results in** defective specification and maturation of CL:0000359 (vascular associated smooth muscle cell) in UBERON:0005440 (ductus arteriosus). <i class="fa-solid fa-circle-check"></i> **Demonstrated in mouse**: "the c.435_438delCCGG mutation might result in PDA by affecting the development of ductus arterious smooth muscle cells" ([PMID: 29804851](https://pubmed.ncbi.nlm.nih.gov/29804851/)), with the gene expressed in the duct throughout its development ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)).
4. The immature media **leads to** failure of both arms of ductal closure, and the chain branches here.
   - **4a, prenatal structural arm.** Immature smooth muscle fails to build the intimal cushion. Normal cushion formation is "characterized by fibronectin-dependent smooth muscle cell (SMC) migration" ([PMID: 10428766](https://pubmed.ncbi.nlm.nih.gov/10428766/)), driven by neuronal NOS-derived nitric oxide acting on the fibronectin 3'UTR and by prostaglandin E2 (CHEBI:15551) signalling through EP4, cAMP, PKA and Epac1 to raise hyaluronan synthase 2 and hyaluronan ([PMID: 17080198](https://pubmed.ncbi.nlm.nih.gov/17080198/), [PMID: 18697745](https://pubmed.ncbi.nlm.nih.gov/18697745/)), with CCN3 as a brake ([PMID: 30149912](https://pubmed.ncbi.nlm.nih.gov/30149912/)) and growth hormone signalling as an accelerator ([PMID: 21287305](https://pubmed.ncbi.nlm.nih.gov/21287305/)). <i class="fa-solid fa-triangle-exclamation"></i> No TFAP2B binding has been demonstrated at HAS2, FN1, NOS1 or PTGER4 regulatory regions, so the link from step 3 into this arm is inferred.
   - **4b, postnatal contractile arm.** The immature media cannot mount oxygen-induced constriction. In the normal duct, "As pO2 increases, a mitochondrial O2-sensor (electron transport chain complexes I or III) is activated, which generates a diffusible redox mediator (H2O2). H2O2 inhibits voltage-gated K+ channels (Kv) in DASMC. The resulting membrane depolarization activates L-type Ca2+ channels, thereby promoting vasoconstriction" ([PMID: 15134333](https://pubmed.ncbi.nlm.nih.gov/15134333/)), with Kv1.5 and Kv2.1 as the developmentally regulated channels ([PMID: 15353504](https://pubmed.ncbi.nlm.nih.gov/15353504/)) and a Rho-kinase pathway raising intracellular calcium to contract myosin light chains ([PMID: 32984222](https://pubmed.ncbi.nlm.nih.gov/32984222/)). <i class="fa-solid fa-triangle-exclamation"></i> No TFAP2B regulation of KCNA5 or of the Rho-kinase pathway has been demonstrated; this arm is inferred.
5. Failure of both arms **results in** a duct that stays open past the normal 72 to 96 hour functional window and past the subsequent 14-day anatomical window. The Tfap2b null duct is "not closed" 6 hours after birth ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)).
6. The persistent aorto-pulmonary communication **results in** a left-to-right shunt and pulmonary over-circulation. Tfap2b null lungs showed "progressive congestion of the pulmonary capillaries, which was postulated to result secondarily from PDA" ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)); the same pattern kills EP4-null neonates ([PMID: 9600059](https://pubmed.ncbi.nlm.nih.gov/9600059/)).
7. Sustained shunting **leads to** left heart volume overload, heart failure and failure to thrive, and in parallel **leads to** pulmonary vascular remodelling, pulmonary arterial hypertension, shunt reversal and Eisenmenger physiology ([PMID: 42661256](https://pubmed.ncbi.nlm.nih.gov/42661256/)).

A parallel branch leaves step 2: reduced AP-2 dosage in other neural crest derivatives **leads to** the craniofacial, fifth-digit and dental features of Char syndrome. In mouse, Tfap2b is expressed in the posterior limb field and its loss gives bilateral postaxial accessory digits with altered Bmp gene expression ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)), consistent with GO:0030510 (regulation of BMP signaling pathway).

```dot
digraph pda2 {
  rankdir=LR;
  node [shape=box, fontsize=10];
  var [label="TFAP2B variant\nsplice/truncating\nor basic-domain missense"];
  tx [label="Reduced AP-2 beta\ntranscriptional output"];
  smc [label="Defective ductal\nsmooth muscle\nCL:0000359"];
  char [label="Craniofacial, 5th digit\nand dental features\nChar syndrome"];
  arm_a [label="4a Intimal cushion failure\nfibronectin, HAS2,\nhyaluronan, nNOS"];
  arm_b [label="4b Oxygen constriction failure\nKv1.5/Kv2.1, L-type Ca2+,\nmyosin light chain"];
  open [label="Duct stays open\npast 72-96 h"];
  shunt [label="Left-to-right shunt\npulmonary over-circulation"];
  hf [label="Volume overload\nheart failure\nfailure to thrive"];
  pah [label="Pulmonary vascular remodelling\nPAH, Eisenmenger"];
  var -> tx;
  tx -> smc;
  tx -> char [style=dashed];
  smc -> arm_a [style=dashed];
  smc -> arm_b [style=dashed];
  arm_a -> open;
  arm_b -> open;
  open -> shunt;
  shunt -> hf;
  shunt -> pah;
}
```

{{figure:plot_3.png|caption=Causal chain from TFAP2B variant to clinical manifestation, branching at the ductal smooth muscle step into the prenatal structural arm and the postnatal contractile arm. Links from the transcriptional step into the two closure arms are inference, with no demonstrated TFAP2B binding at the relevant target promoters.}}

**Cellular processes.** Smooth muscle migration, proliferation and differentiation; extracellular matrix production; endothelial proliferation forming the intimal cushion ([PMID: 32984222](https://pubmed.ncbi.nlm.nih.gov/32984222/)). In kidney, AP-2 beta loss gives apoptosis: "At the end of embryonic development expression of bcl-X(L), bcl-w, and bcl-2 is down-regulated in parallel to massive apoptotic death of collecting duct and distal tubular epithelia" ([PMID: 9271117](https://pubmed.ncbi.nlm.nih.gov/9271117/)), consistent with GO:0043066 (negative regulation of apoptotic process).

**Protein dysfunction.** Dominant-negative missense proteins retain the helix-span-helix dimerisation surface and lose DNA contact. Truncating alleles that remove the dimerisation module cannot poison wild-type protein and act by dosage. The PY-motif allele p.Pro73Arg retains DNA binding and loses KCTD1 interaction; KCTD1 binds "the PY motif (amino acids 59-62) in AP-2alpha" and no KCTD1 suppression of the P59A AP-2 alpha mutant was seen ([PMID: 33000225](https://pubmed.ncbi.nlm.nih.gov/33000225/)).

**Metabolic, immune and biochemical changes.** <i class="fa-solid fa-circle-question"></i> No metabolic or immune mechanism has been described for PDA2, and no enzyme deficiency is involved. The ion-channel component (Kv1.5, Kv2.1, L-type Ca2+) belongs to normal ductal physiology, with no demonstrated TFAP2B link.

**Molecular profiling.** Human ductal smooth muscle cells from 10 term infants, grown in hypoxia against normoxia, showed significant regulation of 1344 genes with enrichment for mitochondria, cellular respiration and transcription, and an oxygen-induced calcium rise of 18.1% +/- 4.4% with 27% +/- 1.5% cell shortening ([PMID: 34245829](https://pubmed.ncbi.nlm.nih.gov/34245829/)). Cross-species comparison of rodent microarray and human RNA-seq ductal transcriptomes is available ([PMID: 29910032](https://pubmed.ncbi.nlm.nih.gov/29910032/)). <i class="fa-solid fa-triangle-exclamation"></i> None of these datasets comes from a TFAP2B carrier. No proteomic, metabolomic or lipidomic study of PDA2 exists, and no CRISPR or RNAi screen has been run on ductal closure.

## 7. Anatomical structures affected

**Primary structure.** UBERON:0005440 (ductus arteriosus), the fetal connection between the pulmonary trunk and the descending aorta. Lateralisation does not apply; the duct is a single structure and the lesion is unilateral by anatomy.

**Secondary involvement.** Pulmonary arterial bed (over-circulation, capillary congestion, later remodelling and pulmonary arterial hypertension), left atrium and left ventricle (volume overload), lungs (congestion and oedema). The systems involved are cardiovascular and respiratory. In the allelic Char phenotype the craniofacial skeleton, hands (fifth digit) and dentition are affected, and in mouse the kidney, sympathetic ganglia, locus coeruleus and anterior eye segment.

**Tissue and cell level.** The affected tissue is the tunica media of the duct, composed of smooth muscle derived from cardiac neural crest. The affected cell population is CL:0000359 (vascular associated smooth muscle cell). Ductal smooth muscle is more differentiated than that of the adjacent great arteries: SM2 myosin heavy chain is expressed before birth in the ductal media and transmission electron microscopy shows greater myofilament content than in the aorta ([PMID: 8403325](https://pubmed.ncbi.nlm.nih.gov/8403325/)). Endothelium contributes to intimal cushion formation. In mouse, Tfap2b-expressing urinary tract pacemaker cells are neural crest derived and express Sox10 and AP-2 alpha ([PMID: 29436516](https://pubmed.ncbi.nlm.nih.gov/29436516/)), supporting the neural crest identity of AP-2 beta-dependent populations generally.

**Subcellular level.** GO:0005634 (nucleus) by IDA and GO:0000785 (chromatin) by ISA for AP-2 beta itself. The mitochondrion is the oxygen sensor of the ductal smooth muscle cell in normal physiology ([PMID: 34245829](https://pubmed.ncbi.nlm.nih.gov/34245829/)), with no demonstrated TFAP2B connection.

## 8. Temporal development

Onset is congenital, HP:0003577 (Congenital onset). The duct is normally patent in utero and closes functionally within 72 to 96 hours of birth, then anatomically over the following 14 days ([PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/)). In PDA2 the duct fails to complete either step.

| Stage | Timing | What happens |
|---|---|---|
| <i class="fa-solid fa-clock"></i> Vulnerable window | Mid to late gestation | AP-2 beta dependent maturation of ductal smooth muscle and intimal cushion formation |
| Functional closure window | 0-96 h after birth | Normal duct constricts; the TFAP2B duct does not, or does so incompletely |
| Anatomical closure window | Days 4-18 | Normal duct remodels to ligamentum arteriosum; failure leaves a persistent duct |
| Established disease | Beyond 3 months | Treated as a congenital heart anomaly with a left-to-right shunt |
| Late complications | Years to decades | Pulmonary vascular disease, shunt reversal, endarteritis, ductal aneurysm |

Progression is slow and variable, and the disease is lifelong unless the duct is closed. Spontaneous closure of a genetically determined duct is not documented in TFAP2B carriers, although it is common in PDA of prematurity, where 3 of 7 ducts open at discharge closed spontaneously by 2 years corrected age in one trial follow-up ([PMID: 42381526](https://pubmed.ncbi.nlm.nih.gov/42381526/)). Treatment-induced remission is the rule after mechanical closure. The intervention window opens at diagnosis and has no hard upper bound: a 35-year-old woman with an untreated duct presenting in congestive heart failure was closed percutaneously with symptom improvement ([PMID: 24094805](https://pubmed.ncbi.nlm.nih.gov/24094805/)).

## 9. Inheritance and population

**Inheritance.** Autosomal dominant, HP:0000006 (Autosomal dominant inheritance). De novo variants are common: c.650delG ([PMID: 30579973](https://pubmed.ncbi.nlm.nih.gov/30579973/)), c.917C>T ([PMID: 31012281](https://pubmed.ncbi.nlm.nih.gov/31012281/)) and c.944A>C ([PMID: 39097275](https://pubmed.ncbi.nlm.nih.gov/39097275/)) were each shown to be de novo. Recurrence risk to offspring of an affected individual is 50%.

**Penetrance and expressivity.** Penetrance of the syndrome is high in reported families, but penetrance of the cardiac feature alone is incomplete, shown by a basic-domain frameshift carrier with no PDA at presentation ([PMID: 30579973](https://pubmed.ncbi.nlm.nih.gov/30579973/)). Expressivity varies within families: three-dimensional surface scanning of four affected members of one six-generation family localised the facial deviations to forehead, eyebrow, nose, upper lip and chin ([PMID: 29683802](https://pubmed.ncbi.nlm.nih.gov/29683802/)). <i class="fa-solid fa-circle-question"></i> No quantitative penetrance estimate, meaning the proportion of carriers with PDA, has been published.

**Anticipation, mosaicism, consanguinity.** No genetic anticipation is expected or reported, since this is not a repeat expansion disorder. No germline mosaicism case has been published for TFAP2B. Consanguinity has no established role in a dominant disorder, although one isolated-PDA family with a splice allele was consanguineous ([PMID: 18752453](https://pubmed.ncbi.nlm.nih.gov/18752453/)).

**Carrier frequency.** gnomAD v4 contains 32 predicted loss-of-function TFAP2B alleles with summed AC 45 across AN of roughly 1.46 million, so pLoF carriers number of the order of 6 per 100,000. Under strong constraint (pLI 0.99997) most such alleles are expected to be absent from unaffected cohorts.

**Founder effects.** The p.Val336Ile allele is enriched about 60-fold in Thai controls (2 of 100 carriers) relative to the global gnomAD frequency (binomial p = 4.44e-4), consistent with the founder effect proposed by the original authors ([PMID: 28381879](https://pubmed.ncbi.nlm.nih.gov/28381879/)). It is not a Mendelian PDA2 allele.

**Epidemiology.** <i class="fa-solid fa-triangle-exclamation"></i> **No PDA2-specific prevalence or incidence figure exists in the literature reviewed here.** The denominators below describe the lesion, not the Mendelian subset.

| Population | Measure | Value | Source |
|---|---|---|---|
| Term live births | PDA incidence | 2-4 per 1000, about 10% of all CHD | [PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/) |
| Preterm under 1750 g | PDA prevalence | 45% | [PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/) |
| Preterm under 1200 g | PDA prevalence | about 80% | [PMID: 35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/) |
| Malaysia, 1,474,172 live births | Pooled CHD prevalence; PDA share | 4.21 per 1000; PDA 18.16% of subtypes | [PMID: 40739499](https://pubmed.ncbi.nlm.nih.gov/40739499/) |
| Japan, 43,147 insured infants | PDA diagnosis | 1.07% | [PMID: 37688289](https://pubmed.ncbi.nlm.nih.gov/37688289/) |
| General population, all ages | PDA | 0.05%, against 21% among preterm births | [PMID: 42661256](https://pubmed.ncbi.nlm.nih.gov/42661256/) |

**Population demographics.** Recurrent TFAP2B alleles are not a common cause of sporadic congenital heart disease in South India: a MassARRAY screen of 100 CHD patients and 50 controls in Mysore for 5 known TFAP2B mutations found none ([PMID: 22199100](https://pubmed.ncbi.nlm.nih.gov/22199100/)). In Thailand, "TFAP2B mutations, the common causes of PDA in Caucasian, are not the common cause of PDA in Thai population" ([PMID: 28381879](https://pubmed.ncbi.nlm.nih.gov/28381879/)). Reported PDA2 and Char families come from Denmark, China, the Middle East and North America. No sex ratio has been established for PDA2.

## 10. Diagnostics

**Clinical presentation and imaging.** A continuous murmur, HP:0031670 (Continuous heart murmur), classically described as 4/6 and machine-like, prompts transthoracic echocardiography, NCIT:C16525 (Echocardiography Test), which is the diagnostic test ([PMID: 24094805](https://pubmed.ncbi.nlm.nih.gov/24094805/)). Echocardiography establishes ductal size, shunt direction, chamber dilatation and pulmonary pressures. NCIT:C38044 (Cardiac Catheterization) is used for haemodynamic assessment and for intervention. Anatomical features predicting procedural difficulty are minimum ductal diameter above 5 mm (OR 2.75, p = 0.013), ductal length above 8 mm (OR 2.81, p = 0.009) and non-conical morphology (OR 2.88, p = 0.025) in a 341-patient series ([PMID: 42461944](https://pubmed.ncbi.nlm.nih.gov/42461944/)).

**Laboratory tests and biomarkers.** <i class="fa-solid fa-circle-xmark"></i> No laboratory test, circulating biomarker, enzyme assay or metabolite is diagnostic for PDA2, and no omics-based diagnostic is in use.

**Genetic testing.** Single-gene TFAP2B sequencing is appropriate when familial isolated PDA or the Char phenotype is suspected, and must cover splice regions: the two alleles identified in nonsyndromic PDA families were "c.601+5G>A and c.435_438delCCGG" ([PMID: 21643846](https://pubmed.ncbi.nlm.nih.gov/21643846/)), one of which lies outside canonical splice sites and is missed by panels that trim intronic flanks tightly. Exome sequencing has repeatedly made the diagnosis in sporadic dysmorphic cases ([PMID: 39097275](https://pubmed.ncbi.nlm.nih.gov/39097275/), [PMID: 31012281](https://pubmed.ncbi.nlm.nih.gov/31012281/)) and in syndromic craniosynostosis cohorts where TFAP2B reached exome-wide significance (4 probands with rare damaging mutations, p = 8.2e-12, [PMID: 31292255](https://pubmed.ncbi.nlm.nih.gov/31292255/)). Genome sequencing adds value only for the cis-regulatory hypothesis raised by the Pkhd1-Tfap2b mouse data ([PMID: 42618573](https://pubmed.ncbi.nlm.nih.gov/42618573/)), untested in humans. Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing are not indicated.

**Variant interpretation.** Apply PM2 (all reported alleles are absent or near-absent from gnomAD v4), PM1 restricted to the basic domain and the adjacent helix-span-helix region rather than to the whole protein (gene-wide missense Z is 1.59), and PM6 or PS2 where de novo status is established. The combination PM1 + PM2_Supporting + PM6 + PP3 was used to classify c.944A>C as likely pathogenic ([PMID: 39097275](https://pubmed.ncbi.nlm.nih.gov/39097275/)). Do not report c.1006G>A (p.Val336Ile) as causal.

**Differential diagnosis.** PDA of prematurity, a structurally normal duct with immature Kv channel expression and oxygen responsiveness ([PMID: 15353504](https://pubmed.ncbi.nlm.nih.gov/15353504/)); congenital rubella syndrome, excluded by rubella IgM serology and suggested by cataract with hearing loss ([PMID: 37662056](https://pubmed.ncbi.nlm.nih.gov/37662056/)); ductal aneurysm, which develops in the third trimester and occurs with Marfan, Smith-Lemli-Opitz, trisomy 21 and trisomy 13 ([PMID: 10898444](https://pubmed.ncbi.nlm.nih.gov/10898444/)) or with an MYH11 variant ([PMID: 31916526](https://pubmed.ncbi.nlm.nih.gov/31916526/)).

**Screening.** Cascade echocardiography and TFAP2B testing of first-degree relatives is the practical approach once a family variant is known, given six-generation transmission in one kindred ([PMID: 29683802](https://pubmed.ncbi.nlm.nih.gov/29683802/)). <i class="fa-solid fa-triangle-exclamation"></i> A negative echocardiogram does not exclude carriage, because the cardiac feature is not obligate ([PMID: 30579973](https://pubmed.ncbi.nlm.nih.gov/30579973/)). PDA2 is in no newborn screening or carrier screening panel.

## 11. Outcome and prognosis

Closed, the lesion has an excellent prognosis. In 17,407 patients from the Pediatric Cardiac Care Consortium undergoing intervention for mild congenital heart disease, in-hospital mortality was 0.7% and 35-year post-discharge survival ranged from 92.1% for ventricular septal defect to 95.5% for pulmonary valve stenosis, with mortality risk remaining above the general population for 18 to 20 years after intervention ([PMID: 41867053](https://pubmed.ncbi.nlm.nih.gov/41867053/)). UK and Ireland national audit data give 30-day and 1-year survival after catheter intervention of 99.7% and about 99.2%, and after surgery excluding duct ligation 99.4% and about 98.7% ([PMID: 30772822](https://pubmed.ncbi.nlm.nih.gov/30772822/)).

Untreated, the duct causes progressive morbidity: "patent ductus arteriosus (PDA) is a serious cause of CHF that if left untreated can lead to life-threatening sequelae, such as hypertensive pulmonary vascular disease, endarteritis, and aneurysms of the ductus" ([PMID: 24094805](https://pubmed.ncbi.nlm.nih.gov/24094805/)). The end stage is shunt reversal with cyanosis, Eisenmenger syndrome ([PMID: 42661256](https://pubmed.ncbi.nlm.nih.gov/42661256/)). For the very small, haemodynamically insignificant duct the risk of infective endocarditis is low and treatable, and whether routine closure improves the risk-benefit balance over observation is unresolved ([PMID: 20653702](https://pubmed.ncbi.nlm.nih.gov/20653702/)).

Prognostic factors established in the general PDA population are ductal size and shunt volume, age and weight at intervention (lower weight-for-age predicts death across shunt lesions, [PMID: 41867053](https://pubmed.ncbi.nlm.nih.gov/41867053/)), the presence of pulmonary hypertension, and procedural weight (major adverse events 3.1% at 1.5 kg or below against 9.6% at 1.5-4 kg, OR 3.27, 95% CI 1.25-8.55, [PMID: 42955400](https://pubmed.ncbi.nlm.nih.gov/42955400/)). <i class="fa-solid fa-circle-xmark"></i> No prognostic biomarker and no genotype-stratified outcome data exist for TFAP2B carriers. The syndromic features carry their own morbidity, unquantified by any instrument.

## 12. Treatment

Treatment separates along the same two arms as the mechanism.

| Intervention | Ontology term | Mechanism | Evidence in PDA2 |
|---|---|---|---|
| <i class="fa-solid fa-pills"></i> Ibuprofen | NCIT:C561 (Ibuprofen) | Non-specific prostaglandin synthesis inhibition, dose-dependent ductal constriction | None, untested in genotyped carriers |
| Indomethacin | NCIT:C576 (Indomethacin) | Non-specific prostaglandin synthesis inhibition | None, untested in genotyped carriers |
| Acetaminophen | NCIT:C198 (Acetaminophen) | Predominantly inhibits prostaglandin E synthesis | None, untested in genotyped carriers |
| Transcatheter device closure | NCIT:C38044 (Cardiac Catheterization) for the access procedure | Mechanical occlusion | Standard of care for a persistent duct |
| Surgical ligation | NCIT:C15270 (Ligation), NCIT:C15337 (Thoracotomy) | Mechanical occlusion | Used when catheter closure is unsuitable |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Risk communication, cascade testing | Applicable to all families |

**Pharmacotherapy.** "Acetaminophen appears to have a similar efficacy as indomethacin or ibuprofen, and all three dose-dependently constrict the ductus. Ibuprofen and indomethacin cause non-specific inhibition of prostaglandin synthesis, while acetaminophen predominantly inhibits prostaglandin E synthesis" ([PMID: 33655615](https://pubmed.ncbi.nlm.nih.gov/33655615/)). Prophylactic ibuprofen or indomethacin predisposes infants to ischaemia, bleeding and immune dysfunction, and early closure with these agents has not increased survival without serious morbidity. Two randomised trials with 2-year follow-up found no advantage of early ibuprofen over expectant management: survival without neurodevelopmental impairment was 49% in both arms of the BeNeDuctus trial (relative risk 1.00, 95% CI 0.76-1.33, n = 200 assessed, [PMID: 42637114](https://pubmed.ncbi.nlm.nih.gov/42637114/)), and neurodevelopmental impairment was 15% with non-intervention against 22% with ibuprofen in a second trial (p = 0.371, n = 130, [PMID: 42381526](https://pubmed.ncbi.nlm.nih.gov/42381526/)). <i class="fa-solid fa-lightbulb"></i> These drugs remove prostaglandin-mediated vasodilation from a duct otherwise competent to constrict and remodel. In PDA2 the defect sits in the muscle, so the prediction is that cyclooxygenase inhibition underperforms. That prediction has never been tested in genotyped carriers and remains an inference.

**Interventional closure.** Transcatheter closure is effective across the weight spectrum. In 358 infants of 4 kg or less at 5 centres, procedural success was 98.4% at 1.5 kg or below and 94.0% at 1.5-4 kg, with device embolization confined to the heavier group (5.4% against 0%) ([PMID: 42955400](https://pubmed.ncbi.nlm.nih.gov/42955400/)). A single-centre series of 500 infants moved the procedure to the neonatal intensive care bedside with 100% procedural success, 1.7% major complications and 89% survival at a median 6.8 years ([PMID: 42805720](https://pubmed.ncbi.nlm.nih.gov/42805720/)). In adults, success is 90-100% with low complication rates ([PMID: 42525314](https://pubmed.ncbi.nlm.nih.gov/42525314/)). Left pulmonary artery stenosis followed device closure in 43 of 116 premature infants (37%) but improved in nearly all by a median 7.9 months ([PMID: 42733222](https://pubmed.ncbi.nlm.nih.gov/42733222/)). Ductal spasm during the procedure occurred in 8 of 200 infants and resolved with deeper anaesthesia within 10 to 45 minutes ([PMID: 42518868](https://pubmed.ncbi.nlm.nih.gov/42518868/)).

**Treatment strategy.** Most centres follow a stepwise path: fluid restriction, diuretics, pharmacotherapy, then transcatheter closure, with surgical ligation less often recommended. Of 44 consortium centres, 38 responded and 25 provided written guidelines, 84% of which specified echocardiographic criteria for a haemodynamically significant duct ([PMID: 42786223](https://pubmed.ncbi.nlm.nih.gov/42786223/)). For a structurally abnormal duct in a TFAP2B carrier the pharmacological step has no mechanistic rationale, so mechanical closure is the definitive treatment. Two concepts needed here, transcatheter closure and video-assisted thoracoscopic surgery, were left without NCIT terms because an OLS4 search returned no acceptable match.

**Advanced therapeutics.** <i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy, RNA therapy, targeted therapy or immunotherapy exists or is in trial for PDA2. The GTEx data bound the therapeutic window to fetal and early neonatal life, which rules out postnatal gene replacement for the ductal phenotype. No clinical trial with an NCT identifier enrols TFAP2B-genotyped patients.

**Pharmacogenomics.** Not applicable. No PharmGKB or CPIC guideline involves TFAP2B.

**Supportive care.** Standard heart failure management (fluid restriction, diuretics, nutritional support for failure to thrive). Dental review for hypodontia and eruption anomalies, and audiological assessment where hearing loss is reported, follow from the syndromic features rather than from the ductal lesion.

## 13. Prevention

**Primary prevention.** None for the Mendelian form. NCIT:C15240 (Genetic Counseling) communicates the 50% recurrence risk to offspring and the frequency of de novo alleles. Preimplantation and prenatal testing are technically available once a family variant is identified; no guideline recommends them specifically for PDA2, and the decision turns on the syndromic rather than the cardiac burden.

**Prevention of the non-genetic forms.** Rubella-attributable PDA is preventable: "The only known preventive measure for congenital rubella syndrome is vaccination" ([PMID: 39171203](https://pubmed.ncbi.nlm.nih.gov/39171203/)). Maternal rubella immunity status should be checked in migrant and visitor populations, a point made by the first Israeli case in 20 years ([PMID: 34309677](https://pubmed.ncbi.nlm.nih.gov/34309677/)) and by seroprevalence work in Nigeria, where rubella seroprevalence among 163 pregnant women was 68.7% ([PMID: 38405097](https://pubmed.ncbi.nlm.nih.gov/38405097/)). Avoiding third-trimester NSAIDs prevents premature ductal closure, the opposite lesion ([PMID: 17195821](https://pubmed.ncbi.nlm.nih.gov/17195821/)).

**Secondary prevention.** Cascade echocardiography and genetic testing of relatives. Early detection matters because the complications of a persistent duct accumulate with time.

**Tertiary prevention.** Closing the haemodynamically significant duct before pulmonary vascular disease becomes fixed prevents Eisenmenger physiology. Endocarditis prophylaxis for the small duct is debated, with a low absolute endocarditis risk ([PMID: 20653702](https://pubmed.ncbi.nlm.nih.gov/20653702/)).

**Immunisation and public health.** Rubella immunisation is the only vaccine relevant to the lesion. No behavioural intervention affects PDA2 risk.

## 14. Other species and natural disease

**Taxonomy.** NCBITaxon:9606 (Homo sapiens) for the disease; NCBITaxon:10090 (Mus musculus) and NCBITaxon:9615 (Canis lupus familiaris) for models and natural disease. Zebrafish tfap2a and tfap2b function in craniofacial development ([PMID: 15944192](https://pubmed.ncbi.nlm.nih.gov/15944192/)); fish have no ductus arteriosus, so the cardiac phenotype cannot be modelled there.

**Orthologous genes.** Mouse Tfap2b, MGI:104671, NCBI Gene 21419. The AP-2 family comprises five proteins in human and mouse, with orthologues in frogs, fish, protochordates, insects and nematodes; all share the carboxy-terminal helix-span-helix motif that mediates dimerisation and DNA binding, and "AP-2beta is indispensable for kidney development" ([PMID: 16420676](https://pubmed.ncbi.nlm.nih.gov/16420676/)).

**Natural disease in dogs.** Patent ductus arteriosus occurs naturally and heritably in the Dutch Stabyhoun. Forty-six cases were identified between 2000 and 2013; "Between 2009 and 2012 the birth incidence of PDA in the Stabyhoun breed was 1.05 %. We estimated this to be 7-13 times higher than expected in the general dog population", and "The heritability of PDA was 0.51 (+/-0.09) for the reference population and 0.41 (+/-0.10) for the phenotyped population" ([PMID: 27297070](https://pubmed.ncbi.nlm.nih.gov/27297070/)). Mean inbreeding coefficient was 31.4% with 14 actual and 6.5 effective founders, and 12 of 46 cases came from litters with more than one affected sibling. The canine lesion is described as a complex polygenic threshold trait, so it models the lesion rather than the TFAP2B genotype. The histology matches the human mechanism: "Histological studies in dogs suggest that smooth muscle hypoplasia and asymmetry of the ductus tissue is the major cause of PDA" ([PMID: 27297070](https://pubmed.ncbi.nlm.nih.gov/27297070/)). Neutering is associated with reduced risk of congenital conditions including patent ductus arteriosus in a large multi-breed cohort, an epidemiological association without a mechanism ([PMID: 28560045](https://pubmed.ncbi.nlm.nih.gov/28560045/)). Breed terms exist in the Vertebrate Breed Ontology, which falls outside the ontology set permitted for this report, so the Stabyhoun is named without a CURIE.

**Comparative biology.** The prevalence of common cardiac malformations is 5-8 per 1000 in both dog and man ([PMID: 7113938](https://pubmed.ncbi.nlm.nih.gov/7113938/)), and the ductal lesion is not human-specific. <i class="fa-solid fa-circle-xmark"></i> PDA2 has no zoonotic potential and no cross-species transmission; it is a germline genetic disorder.

## 15. Model organisms

| Model | Genotype | Phenotype | Recapitulation of PDA2 |
|---|---|---|---|
| <i class="fa-solid fa-microscope"></i> Mouse, global null ([PMID: 9271117](https://pubmed.ncbi.nlm.nih.gov/9271117/)) | Tfap2b -/- | Death at P1-P2 from polycystic kidney disease, collecting duct and distal tubular apoptosis with bcl-X(L), bcl-w and bcl-2 downregulation | Renal phenotype absent from human PDA2; homozygous, so it does not model dominance |
| Mouse, null on 129P2 ([PMID: 12695560](https://pubmed.ncbi.nlm.nih.gov/12695560/)) | Tfap2b -/- | Survival about 2 weeks, renal tubular cysts, hypocalcaemia, hyperphosphataemia, hyperuraemia, secondary renal hyperparathyroidism | Shows genetic background as a modifier |
| Mouse, null, ductal analysis ([PMID: 21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/)) | Tfap2b -/- | Ductus "not closed" at 6 h after birth, progressive pulmonary capillary congestion, bilateral postaxial accessory digits, altered Bmp expression | <i class="fa-solid fa-circle-check"></i> Reproduces PDA and the digit anomaly, the two cardinal human features |
| Mouse, CRISPR knock-in ([PMID: 29804851](https://pubmed.ncbi.nlm.nih.gov/29804851/)) | Tfap2b c.435_438delCCGG homozygous | "delayed closure of the ductus arteriosus (DA) and renal malformation", acting "by affecting the development of ductus arterious smooth muscle cells" | <i class="fa-solid fa-circle-check"></i> Allele-matched to a human isolated-PDA family, the closest model of MONDO:0014878 |
| Mouse, compound AP-2 loss ([PMID: 21539825](https://pubmed.ncbi.nlm.nih.gov/21539825/)) | AP-2 alpha and AP-2 beta | Loss of sympathetic and sensory ganglia through neural crest apoptosis; "The elimination of AP-2beta also leads to the complete absence of noradrenergic neurons of the Locus coeruleus (LC)" | Models the neural crest requirement, not the duct |
| Mouse, conditional and cis-regulatory ([PMID: 42618573](https://pubmed.ncbi.nlm.nih.gov/42618573/)) | Neural-crest-specific Tfap2b inactivation; Pkhd1del3-67 | Anterior segment dysgenesis and congenital glaucoma, loss of Tfap2b in periocular mesenchyme | Establishes neural crest as the lineage and long-range regulation as a mechanism |
| Zebrafish ([PMID: 15944192](https://pubmed.ncbi.nlm.nih.gov/15944192/)) | tfap2a and tfap2b deficient | Loss of neural-crest-derived cranial cartilage, epidermal cell death | No ductus arteriosus, so only the craniofacial arm is modelled |
| Mouse, pathway models ([PMID: 9600059](https://pubmed.ncbi.nlm.nih.gov/9600059/), [PMID: 35108221](https://pubmed.ncbi.nlm.nih.gov/35108221/)) | Ptger4 -/-; Prdm6 | EP4 null: open duct, pulmonary congestion, death within 72 h. Prdm6: patent duct with impaired cardiac neural crest differentiation and migration | Model the closure pathway, not TFAP2B |

**Model limitations.** <i class="fa-solid fa-triangle-exclamation"></i> Both informative mouse ductal phenotypes require homozygosity, while human PDA2 is dominant in heterozygotes, so mouse heterozygotes do not model human dose sensitivity. The mouse null dies of a renal phenotype absent from human Char syndrome and PDA2. No human iPSC-derived ductal smooth muscle model, organoid or immortalised ductal cell line carrying a TFAP2B variant has been reported.

**Resources.** MGI and the Alliance of Genome Resources (MGI:104671) hold the mouse annotations and ZFIN holds the zebrafish data. The curation gap documented here means an MGI phenotype-term query for a ductus arteriosus phenotype returns nothing for Tfap2b.

---

## Evidence base

| PMID | Evidence type | What it contributes | Relationship to the findings |
|---|---|---|---|
| <i class="fa-solid fa-book-open"></i> [10368122](https://pubmed.ncbi.nlm.nih.gov/10368122/) | Human linkage | Maps Char syndrome to 6p12-p21, LOD 8.39 | Precedes gene identification |
| [10802654](https://pubmed.ncbi.nlm.nih.gov/10802654/) | Human genetics with in vitro assay | Identifies TFAP2B; mutants dimerise but bind DNA abnormally, dominant negative | Supports the dominant-negative arm |
| [11505339](https://pubmed.ncbi.nlm.nih.gov/11505339/) | Human genetics with in vitro assay | R225C and R225S fail to bind target; PY-motif P62R gives PDA-predominant disease | Supports the three variant classes and the basic-domain clustering |
| [15684060](https://pubmed.ncbi.nlm.nih.gov/15684060/) | Human genetics | Splice alleles produce frameshifted mRNA expected to undergo NMD | Supports the haploinsufficiency arm |
| [24507797](https://pubmed.ncbi.nlm.nih.gov/24507797/) | Human genetics with in vitro assay | Haploinsufficiency in familial isolated PDA | Supports the PDA2 mechanism |
| [21643846](https://pubmed.ncbi.nlm.nih.gov/21643846/) | Human clinical | Two kindreds with isolated PDA, c.601+5G>A and c.435_438delCCGG | Defines the PDA2 allele class |
| [18752453](https://pubmed.ncbi.nlm.nih.gov/18752453/) | Human clinical | Independent splice allele causing isolated PDA | Replicates the above |
| [22199100](https://pubmed.ncbi.nlm.nih.gov/22199100/) | Human clinical | No recurrent TFAP2B allele in 100 CHD patients, Mysore | <i class="fa-solid fa-circle-xmark"></i> Negative screen, rare cause of sporadic CHD |
| [28381879](https://pubmed.ncbi.nlm.nih.gov/28381879/) | Human clinical | p.Val336Ile in 20 individuals including 2 of 100 controls, founder effect proposed | <i class="fa-solid fa-circle-xmark"></i> Refuted as Mendelian by the gnomAD penetrance ceiling |
| [29683802](https://pubmed.ncbi.nlm.nih.gov/29683802/) | Human clinical | Six-generation family, 20 affected, 10 of 10 tested heterozygous, 3D facial scanning | Supports dominant transmission and variable expressivity |
| [30579973](https://pubmed.ncbi.nlm.nih.gov/30579973/) | Human clinical | De novo basic-domain frameshift with no PDA at presentation | <i class="fa-solid fa-scale-balanced"></i> Challenges obligate penetrance of the cardiac feature |
| [31012281](https://pubmed.ncbi.nlm.nih.gov/31012281/) | Human clinical | De novo p.Thr306Met with hearing loss, scoliosis, diabetes insipidus | Expands the phenotype, with the authors noting possible coincidence |
| [39097275](https://pubmed.ncbi.nlm.nih.gov/39097275/) | Human clinical | De novo p.Glu315Ala, ACMG PM1 + PM2_Supporting + PM6 + PP3 | Supports the ACMG framework used here |
| [31292255](https://pubmed.ncbi.nlm.nih.gov/31292255/) | Human exome | 4 of 12 syndromic craniosynostosis probands with rare damaging TFAP2B mutations, p = 8.2e-12 | Extends the phenotype beyond PDA and Char |
| [33000225](https://pubmed.ncbi.nlm.nih.gov/33000225/) | In vitro | KCTD1 binds the PY motif at aa 59-62 of AP-2 alpha | Locates the third variant class |
| [21829553](https://pubmed.ncbi.nlm.nih.gov/21829553/) | Model organism | Tfap2b expressed throughout ductal development, null duct unclosed at 6 h, accessory digits, Bmp targets | Core support for steps 3, 5 and 6 |
| [29804851](https://pubmed.ncbi.nlm.nih.gov/29804851/) | Model organism | Knock-in of the human isolated-PDA allele gives delayed closure and abnormal ductal SMC | Core support for step 3 and for allele causality |
| [9271117](https://pubmed.ncbi.nlm.nih.gov/9271117/) | Model organism | Null dies P1-P2 of polycystic kidney disease with bcl family downregulation | Defines the limits of the null as a PDA2 model |
| [12695560](https://pubmed.ncbi.nlm.nih.gov/12695560/) | Model organism | 129P2 background extends survival to about 2 weeks | Genetic background as modifier |
| [42618573](https://pubmed.ncbi.nlm.nih.gov/42618573/) | Model organism | Pkhd1 cis-deletion removes Tfap2b expression, neural-crest-specific inactivation gives glaucoma | Introduces long-range regulation as a candidate mechanism |
| [16420676](https://pubmed.ncbi.nlm.nih.gov/16420676/) | Review | AP-2 family structure and function, AP-2 beta indispensable for kidney development | Explains the renal arm and the GTEx kidney enrichment |
| [15944192](https://pubmed.ncbi.nlm.nih.gov/15944192/) | Model organism | Zebrafish tfap2a and tfap2b required for craniofacial skeleton | Conservation of the craniofacial arm |
| [21539825](https://pubmed.ncbi.nlm.nih.gov/21539825/) | Model organism | AP-2 beta required for sympathetic progenitor survival and locus coeruleus neurons | Neural crest dependence |
| [10428766](https://pubmed.ncbi.nlm.nih.gov/10428766/) | Model organism | Intimal cushion formation is fibronectin-dependent SMC migration under NO control | Defines branch 4a |
| [17080198](https://pubmed.ncbi.nlm.nih.gov/17080198/) | Model organism | EP4 signalling has two roles, vascular dilation and intimal cushion formation | Establishes the two-arm structure |
| [18697745](https://pubmed.ncbi.nlm.nih.gov/18697745/) | In vitro | Epac1 promotes ductal SMC migration and cushion formation, distinct from PKA | Detail within branch 4a |
| [30149912](https://pubmed.ncbi.nlm.nih.gov/30149912/) | Model organism | CCN3 secreted under PGE2 inhibits cushion formation | Negative regulator within branch 4a |
| [21287305](https://pubmed.ncbi.nlm.nih.gov/21287305/) | Model organism | GH and GHR signalling promotes ductal SMC migration and cushion formation | Positive regulator within branch 4a |
| [15134333](https://pubmed.ncbi.nlm.nih.gov/15134333/) | Human tissue with in vitro assay | Mitochondrial H2O2 inhibits Kv channels, depolarises DASMC, opens L-type Ca2+ | Defines branch 4b |
| [15353504](https://pubmed.ncbi.nlm.nih.gov/15353504/) | Model organism with human tissue | Preterm duct has reduced Kv1.5 and Kv2.1, gene transfer restores oxygen responsiveness | Separates prematurity from structural PDA |
| [34245829](https://pubmed.ncbi.nlm.nih.gov/34245829/) | Human in vitro | 1344 genes regulated by oxygen in human DASMC, mitochondrial enrichment | Transcriptomic support for branch 4b |
| [32984222](https://pubmed.ncbi.nlm.nih.gov/32984222/) | Review | Functional and anatomical closure including Rho-kinase and matrix components | Frames both arms |
| [9600059](https://pubmed.ncbi.nlm.nih.gov/9600059/) | Model organism | EP4 null neonates die with an open duct and pulmonary congestion | Supports step 6 |
| [33655615](https://pubmed.ncbi.nlm.nih.gov/33655615/) | Review | Acetaminophen, ibuprofen and indomethacin all constrict the duct through prostaglandin inhibition | Grounds the treatment prediction |
| [42637114](https://pubmed.ncbi.nlm.nih.gov/42637114/), [42381526](https://pubmed.ncbi.nlm.nih.gov/42381526/) | Randomised trials | No benefit of early ibuprofen over expectant management at 24 months | Context for pharmacological closure |
| [42955400](https://pubmed.ncbi.nlm.nih.gov/42955400/), [42805720](https://pubmed.ncbi.nlm.nih.gov/42805720/), [42525314](https://pubmed.ncbi.nlm.nih.gov/42525314/) | Clinical series | Transcatheter closure success and complication rates across weights and ages | Supports mechanical closure as definitive |
| [37662056](https://pubmed.ncbi.nlm.nih.gov/37662056/) | Human surveillance | PDA associated with confirmed congenital rubella, OR 1.77 (95% CI 1.42-2.21) | Defines the main non-genetic differential |
| [27297070](https://pubmed.ncbi.nlm.nih.gov/27297070/) | Veterinary | Canine PDA incidence 1.05%, heritability 0.51, smooth muscle hypoplasia | Natural disease in another species |
| [35169376](https://pubmed.ncbi.nlm.nih.gov/35169376/) | Clinical review | PDA 2-4 per 1000 live births, closure windows, prematurity rates | Epidemiological denominators |

Papers that pull against the simple model are listed with that role. PMID 30579973 reports a basic-domain frameshift carrier without PDA, which breaks any claim that the cardiac feature is obligate. PMID 22199100 and PMID 28381879 both report that known TFAP2B alleles are not a common cause of PDA in the populations they screened, which bounds the clinical reach of this gene. PMID 31012281 reports hearing loss and diabetes insipidus in one carrier and states that coincidence cannot be excluded.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No PDA2-specific epidemiology.** Every prevalence figure available describes patent ductus arteriosus as a lesion. The Mendelian, TFAP2B-attributable fraction has never been estimated in any population, so this report cannot say how many people have PDA2.

<i class="fa-solid fa-triangle-exclamation"></i> **No frequency annotation in HPO.** Both OMIM:617035 and OMIM:169100 carry phenotype terms with onset and frequency unspecified, so no percentage is given for any feature. The HPO entry for PDA2 contains four terms in total.

<i class="fa-solid fa-triangle-exclamation"></i> **The transcriptional step is inference.** No ChIP, reporter or allele-specific expression experiment has placed TFAP2B at a promoter of a ductal closure gene in any species. The quantified version of this gap is the GO evidence-code asymmetry (OR 42, p = 1.71e-4).

<i class="fa-solid fa-triangle-exclamation"></i> **The genotype-phenotype split is underpowered in aggregate data.** With 12 labelled ClinVar variants, Fisher p = 0.515. The split rests on primary family reports and functional assays.

<i class="fa-solid fa-triangle-exclamation"></i> **No heterozygous mouse ductal phenotype is reported.** Both informative mouse models need two mutant alleles, which leaves the dominance of the human disease unmodelled.

<i class="fa-solid fa-triangle-exclamation"></i> **No treatment data in genotyped carriers.** The prediction that cyclooxygenase inhibition underperforms in TFAP2B-related PDA has never been tested. No trial, registry or case series reports drug response by TFAP2B genotype.

<i class="fa-solid fa-triangle-exclamation"></i> **No outcome or quality-of-life data stratified by genotype.** The survival figures quoted come from mixed congenital heart disease registries.

<i class="fa-solid fa-triangle-exclamation"></i> **No human cellular model.** There is no iPSC-derived ductal smooth muscle line, organoid or primary culture from a TFAP2B carrier.

<i class="fa-solid fa-triangle-exclamation"></i> **Curation gaps distort automated pipelines.** MGI has no ductus arteriosus term for Tfap2b despite two published mouse papers; 12 of 43 pathogenic ClinVar TFAP2B variants carry no disease-specific trait label; PDA2 has no Orphanet, MeSH, ICD or SNOMED code. Two NCIT concepts needed here, transcatheter closure and video-assisted thoracoscopic surgery, were left without terms because the OLS4 search returned nothing acceptable, and breed terms were left without CURIEs because the Vertebrate Breed Ontology falls outside the permitted set.

One analysis-level caveat applies to the constraint arithmetic. The penetrance ceiling for p.Val336Ile assumes Hardy-Weinberg equilibrium, no ascertainment of affected individuals into gnomAD, and a disease prevalence taken from the rare-disease range rather than measured. The conclusion survives a wide range of prevalence assumptions, since even at 1 per 100,000 the ceiling is 1.65%, but the exact number should not be quoted as a measurement.

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Close the transcriptional gap directly.** Run CUT&RUN or ChIP-seq for AP-2 beta in primary fetal and neonatal ductal smooth muscle, in mouse at E18.5 and P0 and in human tissue obtained at congenital heart surgery, then intersect the peak set with HAS2, FN1, NOS1, PTGER4 and KCNA5 regulatory regions. A positive result converts the link from step 2 to step 3 from inference to demonstration; a negative result forces an indirect model.

<i class="fa-solid fa-flask"></i> **Build a heterozygous allelic series in mouse.** Compare Tfap2b c.435_438delCCGG/+ against a basic-domain missense knock-in such as the Arg236Cys equivalent on a single genetic background, with ductal histology at E18.5, P0 and P1, oxygen-constriction myography and intimal cushion morphometry. This tests the haploinsufficiency against dominant-negative prediction in the tissue that matters.

<i class="fa-solid fa-vial"></i> **Test the treatment prediction retrospectively.** Assemble a multicentre cohort of patients with a persistent duct who have TFAP2B sequencing, and compare the proportion closing on indomethacin, ibuprofen or acetaminophen between carriers and non-carriers. Even 20 carriers would distinguish a near-zero response rate from a normal one.

<i class="fa-solid fa-dna"></i> **Sequence the Pkhd1-TFAP2B interval in unexplained familial PDA.** The mouse cis-regulatory result predicts non-coding alleles at 6p12.3 that lower AP-2 beta in the duct without changing the coding sequence. Genome sequencing of coding-negative familial PDA pedigrees, prioritising that interval, is a bounded test.

<i class="fa-solid fa-magnifying-glass"></i> **Fix the curation.** Submit the ductal phenotypes from PMID 21829553 and PMID 29804851 to MGI as mouse phenotype annotations, and request trait assignment for the 12 unlabelled pathogenic ClinVar TFAP2B variants. Both are low-cost actions that change what automated pipelines can see.

<i class="fa-solid fa-heart-pulse"></i> **Register PDA2 phenotype frequencies.** A pooled re-analysis of published TFAP2B families, counting each feature across all reported carriers, would give the first frequency annotations for OMIM:617035 and OMIM:169100 and let HPO replace "unspecified" with numbers.

---

## Summary answer

Patent ductus arteriosus 2 (MONDO:0014878, OMIM:617035) is autosomal dominant failure of postnatal ductal closure caused by heterozygous variants in **TFAP2B** (HGNC:11743), encoding transcription factor AP-2 beta. One gene carries two mechanisms: splice and truncating alleles cut dosage in a strongly loss-of-function-constrained gene (o/e LoF 0.203, pLI 0.99997) and give isolated PDA, while basic-domain missense alleles dimerise without binding DNA and poison the wild-type protein, giving Char syndrome (MONDO:0008209), with missense constraint correspondingly weak (o/e 0.848). The deficit acts during fetal development in neural-crest-derived ductal smooth muscle (CL:0000359) of the ductus arteriosus (UBERON:0005440), shown by mouse histology in a knock-in of the human isolated-PDA allele c.435_438delCCGG and by the unclosed duct of the Tfap2b null 6 hours after birth. The transcriptional link from reduced AP-2 beta to the ductal closure programme is inference: GO:0097070 (ductus arteriosus closure) is annotated by ISS and IEA alone, and organ-level GO terms carry experimental support in 1 of 15 cases against 12 of 16 transcriptional terms. Management is mechanical closure of the duct plus genetic counselling, with no genotype-directed therapy, no primary prevention and no PDA2-specific prevalence figure in the literature.


## Artifacts

- [OpenScientist final report](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_plot_7.png)
- [OpenScientist tfap2b clinvar](Patent_Ductus_Arteriosus_2-deep-research-openscientist_artifacts/provenance_tfap2b_clinvar.csv)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 70 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 70 |
| On topic | 23 |
| Off topic | 3 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:29436516` (3 mentions) - Protein Kinase 2β Is Expressed in Neural Crest-Derived Urinary Pacemaker Cells and Required for Pyeloureteric Contraction.
  - shared terms: ap-2
- `PMID:16420676` (4 mentions) - The AP-2 family of transcription factors.
  - shared terms: human, ap-2
- `PMID:21539825` (4 mentions) - The transcription factors AP-2β and AP-2α are required for survival of sympathetic progenitors and differentiated sympathetic neurons.
  - shared terms: ap-2

Weighed against this report's own most characteristic terms: `tfap2b`, `class`, `fa-solid`, `pda2`, `ductal`, `pda`, `ductus`, `arteriosus`, `duct`, `allele`, `variant`, `disease`, `syndrome`, `congenital`, `closure`, `char`, `mouse`, `human`, `patent`, `ap-2`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 73 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 9 |
| Terms whose name was checked | 60 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014878` (5 mentions) - the report calls it "<i class="fa-solid fa-database"></i> Mondo"; MONDO calls it **patent ductus arteriosus 2**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001643` (2 mentions) - the report calls it "Patent ductus arteriosus", "<i class="fa-solid fa-heart-pulse"></i> Patent ductus arteriosus"; HP calls it **Patent ductus arteriosus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001643` - called "Patent ductus arteriosus", "<i class="fa-solid fa-heart-pulse"></i> Patent ductus arteriosus"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617035` (5 mentions)
- `OMIM:169100` (5 mentions)
- `UniProtKB:Q92481` (1 mention), reported as "48 biological process, 31 molecular function, 11 cellular component"
- `MGI:104671` (4 mentions)
- `Orphanet:46627` (1 mention)
- `MESH:C566815` (1 mention)
- `ICD9:759` (1 mention)
- `SCTID:703534001` (1 mention)
- `DOID:0060563` (1 mention)