---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-18T00:56:22.473663'
end_time: '2026-12-18T02:03:56.814258'
duration_seconds: 4054.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hepatic Lipase Deficiency
  mondo_id: MONDO:0013533
  category: Mendelian
  causal_genes: LIPC
  omim_id: OMIM:614025
  synonyms: hyperlipidemia due to HL deficiency; hyperlipidemia due to HTGL deficiency;
    hyperlipidemia due to hepatic lipase deficiency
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
provider_job_id: ae36f0bb-0b26-4a8d-875e-36c2c8c62747
provider_job_url: https://www.openscientist.io/job/ae36f0bb-0b26-4a8d-875e-36c2c8c62747
run_metadata:
  job_id: ae36f0bb-0b26-4a8d-875e-36c2c8c62747
citation_count: 31
reference_validation:
  total_references: 70
  verified: 70
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 15
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39518997
  relevance_assessed: 70
  on_topic: 62
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 75
  labels_matching: 73
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013533
    reported_labels:
    - hyperlipidemia due to hepatic triglyceride lipase deficiency
    - MONDO
    ontology_label: hyperlipidemia due to hepatic triglyceride lipase deficiency
  labels_variant: 1
  not_configured: 18
  not_configured_terms:
  - OMIM:614025
  - ORPHA:140905
  - NC_000015.10:58
  - MGI:96216
  - GRCm39:70
  - RGD:3009
  - GRCr8:80
  - NC_051834.1:23
  - OMIA:003023
  - NC_037337.1:51
  - OMIA:001210
  - MGI:1857182
  - MGI:4842836
  - MGI:4842669
  - MGI:5750884
  - MGI:3510809
  - MGI:3620047
  - MGI:5750868
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hepatic Lipase Deficiency
- **MONDO ID:** MONDO:0013533 (if available)
- **Causal gene(s):** LIPC
- **OMIM:** OMIM:614025
- **Synonyms:** hyperlipidemia due to HL deficiency; hyperlipidemia due to HTGL deficiency; hyperlipidemia due to hepatic lipase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hepatic Lipase Deficiency** covering all of the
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

# Hepatic lipase deficiency (MONDO:0013533, OMIM:614025, gene LIPC)

## Summary

Hepatic lipase deficiency is a rare inherited dyslipidemia caused by biallelic variants in **LIPC** (HGNC:6619, "lipase C, hepatic type", NCBI Gene 3990, 15q21.3), which encodes hepatic triacylglycerol lipase (UniProt P11150, EC 3.1.1.3). The enzyme is made by hepatocytes, secreted, and held on heparan sulphate proteoglycans at the liver sinusoidal endothelial surface, where it hydrolyses triacylglycerol and phospholipid in intermediate density lipoprotein (IDL) and in large HDL2. Loss of the enzyme stalls two conversion steps at once: IDL is not processed to LDL, and HDL2 is not remodelled to HDL3. The result is a plasma profile of hypertriglyceridemia, triglyceride-enriched LDL and HDL, circulating beta-migrating VLDL and a raised HDL cholesterol, with premature coronary atherosclerosis despite the high HDL cholesterol. Roughly 10 to 20 patients from a handful of families have been published since the first description in 1982.

This report follows the identifiers supplied. MONDO:0013533 (hyperlipidemia due to hepatic triglyceride lipase deficiency) and OMIM:614025 both map to LIPC, confirmed through the EBI OLS4 API and NCBI E-utilities. The disease is distinct from familial lipoprotein lipase deficiency (MONDO:0009387, gene LPL), from combined lipase deficiency (MONDO:0009527, gene LMF1), from lysosomal acid lipase deficiency (gene LIPA) and from endothelial lipase (gene LIPG).

A finding that organises much of what follows: the classic "pathogenic" LIPC alleles are far too common in population databases to be fully penetrant, and ClinVar has already downgraded both to conflicting classifications. The two canonical alleles predict one biallelic genotype per 72,532 people, about 7,400-fold more than the published case count, and gnomAD shows no depletion of LIPC homozygotes against the ancestry-stratified Hardy-Weinberg expectation (p = 0.98), which excludes ascertainment as the explanation. The entity is the low end of a continuous enzyme-activity trait with Mendelian extremes at both ends.

---

## Key findings

Seventeen findings were confirmed across five iterations, from 75 papers and direct queries to OMIM, Orphanet, HPO, ClinVar, gnomAD v4.1, the Human Protein Atlas, ClinicalTrials.gov, UniProt, PDBe, RCSB, AlphaFold EBI, IMPC, MGI, OMIA and the Alliance of Genome Resources. The nine that carry the most weight are set out here; the rest appear in the sections that follow.

### <i class="fa-solid fa-heart-pulse"></i> 1. The biochemical signature is compositional, not simple hypertriglyceridemia

Hegele et al. studied an Ontario kindred in which compound heterozygosity for LIPC S267F plus T383M caused complete hepatic lipase deficiency ([PMID: 8485124](https://pubmed.ncbi.nlm.nih.gov/8485124/)): "HL deficiency associated with structural variation of the HL gene is characterized by premature atherosclerosis, triglyceride enrichment of lipoprotein fractions with d > 1.006 g/mL, the presence of circulating beta-very low density lipoproteins, and abnormal catabolism of postprandial triglyceride-rich lipoproteins." Liver LIPC mRNA quantity and distribution were normal in the compound heterozygote, which places the lesion after transcription, in folding, secretion or catalysis. Follow-up in 11 simple S267F heterozygotes found only LDL triglyceride raised against family controls (P = 0.002) ([PMID: 9714127](https://pubmed.ncbi.nlm.nih.gov/9714127/)).

### <i class="fa-solid fa-flask"></i> 2. Two activities are lost at once, and one of them is not catalysis

Zambon et al. describe the dual lesion ([PMID: 14505482](https://pubmed.ncbi.nlm.nih.gov/14505482/)): "HL deficiency in humans is associated with diminished conversion of VLDL remnants into IDL and a near-complete absence of IDL-to-LDL conversion", and "In addition to and independently of its lipolytic activity, HL participates as a ligand in promoting the hepatic uptake of remnants and IDL particles". The non-catalytic arm was proven in vivo with a catalytically inactive enzyme: HL-CAT expressed in apoE-deficient mice lowered plasma cholesterol although post-heparin HL activity was no higher than in controls ([PMID: 9442022](https://pubmed.ncbi.nlm.nih.gov/9442022/)). The patient-level correlate is that IDL apoB-100 fractional catabolic rate stayed 60% below controls even after fenofibrate normalised the lipid profile ([PMID: 16224048](https://pubmed.ncbi.nlm.nih.gov/16224048/)): pharmacotherapy bypasses lipolysis and does not restore bridging.

{{figure:plot_1.png|caption=Where the lesion sits in the lipolytic cascade, the allele-dose effect of the common LIPC -514C>T promoter variant on hepatic lipase activity and HDL cholesterol, and the fenofibrate kinetic response in the two patients with complete hepatic lipase deficiency.}}

### <i class="fa-solid fa-dna"></i> 3. The classic alleles are thousands of times too common for full penetrance

Taking only the two classic alleles and raw gnomAD v4.1 counts, q = (3,682 + 1,746)/1,461,860 = 0.00371, giving a biallelic genotype frequency of 1.38e-05, one in 72,532 people, roughly 112,000 biallelic individuals worldwide against an order of 10 to 20 published cases. LIPC is unconstrained for loss of function (observed/expected pLoF 0.867, 90% CI 0.681-1.115, pLI 1.3e-13, LOEUF 1.115), so losing one or both copies carries no measurable fitness cost. Jacob et al. record the matching clinical observation ([PMID: 39518997](https://pubmed.ncbi.nlm.nih.gov/39518997/)): "The condition is classified as autosomal recessive, since dyslipidemia is inconsistently observed in heterozygous patients with only one LIPC variant."

{{figure:plot_2.png|caption=LIPC gnomAD v4.1 constraint metrics against reference genes, and the Hardy-Weinberg test of whether the classic pathogenic LIPC alleles are rare enough for the predicted number of biallelic individuals to match the published case count.}}

### <i class="fa-solid fa-circle-xmark"></i> 4. Ascertainment does not explain the gap: there is no homozygote depletion

A severe penetrant recessive disease should be depleted from a population reference panel. LIPC runs the other way. For T383M, 17 homozygotes are observed against 4.64 expected under pooled Hardy-Weinberg and 10.21 expected after ancestry stratification (Finnish 868/53,412 contributing 7.05, non-Finnish European 2,626/1,111,986 contributing 3.10, all other ancestries 188/296,462 contributing 0.06). The one-sided exact test for depletion gives p = 0.983. S267F gives 3 observed against 1.04 expected (p = 0.978) and R186H 0 against 0.011 (p = 0.989). The modest excess is fully explained by the Finnish concentration of T383M, the Wahlund effect. What remains is that most biallelic LIPC genotypes produce a subclinical lipoprotein compositional abnormality.

{{figure:plot_6.png|caption=Observed against Hardy-Weinberg expected homozygote counts for the three main LIPC alleles in gnomAD v4.1, with the ancestry-stratified expectation shown separately, and the predicted number of biallelic individuals worldwide against the published case count on a log scale.}}

### <i class="fa-solid fa-dna"></i> 5. T383M is a Finnish founder allele with no Finnish patient series

gnomAD v4.1 exomes give Finnish AF 0.01625 (868/53,412) against non-Finnish European 0.00236 (2,626/1,111,986), a 6.9-fold enrichment, Fisher exact OR 6.98, p < 1e-300. The effect is allele-specific: S267F runs the opposite way in Finns (44/53,378 against 1,640/1,112,000, OR 0.56, p = 4.2e-05). The Finnish allele frequency alone predicts one T383M homozygote per 3,787 people, about 1,479 in a population of 5.6 million. No Finnish patient cohort exists in the literature, in contrast to the other Finnish disease heritage conditions.

{{figure:plot_3.png|caption=Ancestry stratification of the two classic LIPC alleles in gnomAD v4.1, showing the 6.9-fold Finnish enrichment of T383M and the opposite Finnish depletion of S267F, beside the HPO phenotype frequency profile curated for OMIM:614025.}}

### <i class="fa-solid fa-chart-line"></i> 6. The gene is a rheostat with Mendelian extremes at both ends

Dijk et al. found a dominant LIPC variant, E97G, cosegregating with unexplained combined hypocholesterolemia over four generations of a French family ([PMID: 35899625](https://pubmed.ncbi.nlm.nih.gov/35899625/)): "Family members carrying the LIPC-E97G variant had very low circulating levels of LDL cholesterol and high-density lipoprotein cholesterol, LDL particle numbers, and phospholipids." Residual activity across the loss-of-function alleles is graded rather than binary: L334F retains about 30% and T383M about 39% of wild type ([PMID: 8732782](https://pubmed.ncbi.nlm.nih.gov/8732782/)), the common promoter allele lowers activity per allele dose, and S267F in trans with T383M gives undetectable post-heparin activity. At the far end, heterozygous carriers of rare LIPC variants have significantly raised total cholesterol, LDL-C and triglycerides against matched controls (n = 46), which led Jacob et al. to conclude that "hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the control" ([PMID: 39518997](https://pubmed.ncbi.nlm.nih.gov/39518997/)).

{{figure:plot_4.png|caption=The LIPC allelic series as a continuous dose-response, from the dominant gain-of-function E97G family with combined hypocholesterolemia through the common promoter variant to the loss-of-function alleles and complete deficiency, beside the entire human treatment evidence base plotted by patient count.}}

### <i class="fa-solid fa-microscope"></i> 7. The atherogenic step is apoE-mediated macrophage loading

Huff et al. incubated beta-VLDL isolated from the Ontario compound heterozygotes with J774 macrophages, cells that secrete no apoE ([PMID: 8364012](https://pubmed.ncbi.nlm.nih.gov/8364012/)): "beta-VLDL increased cellular cholesteryl ester content 13-fold, whereas pre-beta-VLDL increased cholesteryl ester sevenfold." ACAT activity rose 4-fold. "Preincubation of hepatic lipase-deficient beta-VLDL with the anti-apoE monoclonal antibody 1D7, which inhibits binding of apoE to low-density lipoprotein receptors, inhibited cellular cholesteryl ester accumulation by 75%", whereas the anti-apoB antibody 5E11 had no effect. Beta-VLDL from apoE2/E2 type III hyperlipoproteinemia subjects raised cholesteryl ester and ACAT by less than 1.5-fold, so the hepatic lipase-deficient particle is the more atherogenic of the two despite a similar electrophoretic appearance. This resolves the central paradox: atherosclerosis occurs despite raised HDL cholesterol because the atherogenic particle is the retained remnant.

### <i class="fa-solid fa-vial"></i> 8. The HDL abnormality is a remodelling failure, not a quantity change

Tani et al. profiled HDL subpopulations by two-dimensional gel electrophoresis in 6 homozygous and 4 heterozygous hepatic lipase-deficient subjects against 50 controls ([PMID: 27573733](https://pubmed.ncbi.nlm.nih.gov/27573733/)): "The normally apoA-I:A-II, intermediate-size (α-2 and α-3) particles were significantly decreased, while the normally apoA-I only (very large α-1, small α-4, and very small preβ-1) particles were significantly elevated." The alpha-1 particles were abnormally enriched in apoA-II, and apoA-I was normal. Reporting the disease as "high HDL" alone misstates the biology, so HP:0012184 (Elevated circulating high-density lipoprotein cholesterol concentration) should be read as a compositional abnormality.

### <i class="fa-solid fa-triangle-exclamation"></i> 9. The mouse model reproduces 2 of 6 human features and flips sign with background

Lipc^tm1Unc^ homozygotes on chow show total cholesterol raised about 30%, raised phospholipids, raised HDL cholesterol and raised HDL1, with triglycerides unchanged, normal chylomicron clearance and no spontaneous aortic lesion at one year ([PMID: 7852377](https://pubmed.ncbi.nlm.nih.gov/7852377/), [PMID: 16384559](https://pubmed.ncbi.nlm.nih.gov/16384559/)). On an apoE-deficient background, hepatic lipase deficiency raised total cholesterol to 184% of apoE-/- alone (917 ± 252 against 497 ± 161 mg/dl, p < 0.001) and yet cut chow-fed female aortic plaque area by 73% ([PMID: 9153204](https://pubmed.ncbi.nlm.nih.gov/9153204/)). On an LDLR-deficient background the direction reverses, with one-year lesions twice the size of LDLR-/- alone ([PMID: 16384559](https://pubmed.ncbi.nlm.nih.gov/16384559/)).

{{figure:plot_5.png|caption=Concordance between the Lipc knockout mouse and human hepatic lipase deficiency across six features, the background-dependent reversal of the atherosclerosis effect between apoE-deficient and LDLR-deficient mice, and AlphaFold pLDDT confidence for human hepatic lipase by structural region.}}

---

## 1. Disease information

### Overview

Hepatic lipase (HL, also HTGL) performs the second lipolytic step of the apoB pathway and the terminal remodelling step of the apoA-I pathway. When it is absent, plasma accumulates lipoprotein species that are normally transient. Orphanet's definition, verbatim:

> "A rare hyperalphalipoproteinemia characterized by elevated plasma cholesterol and triglyceride (TG) levels with a marked TG enrichment of low- and high-density lipoproteins (HDL), presence of circulating beta-very low density lipoproteins and elevated HDL cholesterol levels, in the presence of a very low, or undetectable, postheparin plasma hepatic lipase activity. Premature atherosclerosis and/or coronary heart disease may be associated."
> (ORPHA:140905, Orphadata cross-referencing API)

Cohen, Vega and Grundy state the biochemistry directly ([PMID: 10431662](https://pubmed.ncbi.nlm.nih.gov/10431662/)): "Genetic deficiency of this enzyme is associated with a unique plasma lipoprotein profile, characterized by hypertriglyceridemia and elevated concentrations of intermediate density lipoproteins and HDL."

### Identifiers

| Resource | Identifier | Label |
|---|---|---|
| MONDO | MONDO:0013533 | hyperlipidemia due to hepatic triglyceride lipase deficiency |
| OMIM (phenotype) | 614025 | HEPATIC LIPASE DEFICIENCY |
| OMIM (gene) | 151670 | LIPASE, HEPATIC; LIPC |
| Orphanet | ORPHA:140905 | Hyperlipidemia due to hepatic triacylglycerol lipase deficiency |
| ICD-10 | E78.4 | attributed code, ORPHAcode is narrower than the target |
| ICD-11 | 5C80.2 | Mixed hyperlipidaemia, entity 405028062, attributed code |
| MeSH | **not found** | no descriptor or supplementary record for the disease; only protein SCRs C504173 (LIPC protein, human), C502353 (rat), C495700 (mouse) |
| UMLS | C3151466 | exact mapping per Orphanet |
| MedGen | 462816 | Hepatic lipase deficiency |
| GARD | 12864 | the public page at rarediseases.info.nih.gov returns 404 |
| SNOMED CT | 720940008 | |
| Gene | HGNC:6619 (LIPC) | NCBI Gene 3990, Ensembl ENSG00000166035 |

### Synonyms

From Orphanet: "Hyperlipidemia due to HTGL deficiency", "Hyperlipidemia due to HL deficiency", "Hyperlipidemia due to hepatic lipase deficiency", "Hyperlipidemia due to hepatic triglyceride lipase deficiency". From MedGen: "Hepatic lipase deficiency" (preferred), "LIPC DEFICIENCY". From MedlinePlus Genetics: "HL deficiency", "LIPC deficiency".

### Source of information

Everything in this report comes from aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, OMIA, Alliance of Genome Resources) and from published case reports and kinetic studies. No electronic health record or patient-level registry data exist for this disease. The HPO annotation set for OMIM:614025 derives from exactly two publications, PMID 22798447 and PMID 6961921, so the frequencies attached to it are counts out of two or three patients and carry no population weight.

---

## 2. Etiology

### Causal factors

The disease is monogenic and genetic. Biallelic LIPC loss-of-function variants, either homozygous or compound heterozygous, reduce post-heparin plasma hepatic lipase activity to zero or near zero. No infectious or toxic cause exists. Acquired hepatic lipase deficiency is not a recognised entity, although HL activity is modulated physiologically.

### Genetic risk factors

**A numbering warning, which matters for curation.** Two incompatible "mature protein" conventions are in active use in the HL literature, differing by one residue because the signal peptidase site was assigned differently. UniProt P11150 annotates SIGNAL 1..22 and CHAIN 23..499 (477 residues), giving mature = precursor minus 22. Datta et al. 1988 ([PMID: 2447084](https://pubmed.ncbi.nlm.nih.gov/2447084/)) described "a protein of 476 amino acid residues, preceded by a 23-residue signal peptide", giving mature = precursor minus 23. The **disease variant names use minus 22** (S267F = p.Ser289Phe, T383M = p.Thr405Met, L334F = p.Phe356, R186H = p.Arg208His, all consistent), while the **catalytic triad and heparin-binding literature use minus 23** (the catalytically dead mouse knock-in is named S145G, and precursor Ser168 minus 23 = 145). Glycosylation site names (Asn-20, 56, 340, 375) use minus 22. Quoting a mature-numbered residue without naming its convention is how LIPC annotations go wrong.

**Causal alleles.** The historical set, in legacy mature-protein numbering with HGVS equivalents on NM_000236.3:

| Legacy name | HGVS | rsID | OMIM allelic variant | Residual activity |
|---|---|---|---|---|
| S267F | c.866C>T, p.Ser289Phe | rs121912502 | 151670.0002 | severe, index kindred |
| T383M | c.1214C>T, p.Thr405Met | rs113298164 | 151670.0001 | about 39% of wild type (PMID 8732782) |
| L334F | c.1068 reference allele, p.Phe356 | rs3829462 | 151670.0007 | about 30% of wild type (PMID 8732782) |
| R186H | c.623G>A, p.Arg208His | rs200684324 | not assigned | non-secreted (PMID 9050773) |
| A174T | c.583G>A, p.Ala195Thr | rs1566946168 | 151670.0006 | novel French Canadian allele (PMID 12777476) |

The A174T name fits neither convention exactly (p.Ala195Thr gives 173 under minus 22 and 172 under minus 23), so it is reported as published and flagged rather than reconciled. An intron 1 A to G variant causing alternative splicing and enzyme deficiency was described by Brand et al. ([PMID: 8808756](https://pubmed.ncbi.nlm.nih.gov/8808756/)). A gross deletion spanning LIPC exon 1 was reported in a four-year-old with hypertriglyceridemia-induced pancreatitis ([PMID: 35204909](https://pubmed.ncbi.nlm.nih.gov/35204909/)).

**Modifier locus.** The common promoter variant -514C>T (rs1800588, also written -480C>T or -250G>A depending on the numbering convention) lowers hepatic lipase activity in an allele-dose manner and raises HDL cholesterol. Isaacs et al. pooled 25 publications and more than 24,000 individuals ([PMID: 15292318](https://pubmed.ncbi.nlm.nih.gov/15292318/)): HL activity weighted mean difference against CC was -5.83 mmol/L/h (95% CI -8.48 to -3.17) for CT and -11.05 mmol/L/h (95% CI -14.74 to -7.36) for TT; HDL-C was +0.04 mmol/L (95% CI 0.02 to 0.05) for CT and +0.09 mmol/L (95% CI 0.07 to 0.12) for TT, all P < 0.001 in a stepwise pattern. The authors conclude that the meta-analysis "demonstrates the importance of the -514C-->T SNP in determining HL activity and plasma HDL concentration". A reporter assay in HepG2 cells showed "the -514C>T variant decreases the activity of LIPC promoter by 90% (p < 0.001)" ([PMID: 32617858](https://pubmed.ncbi.nlm.nih.gov/32617858/)). It is the best-characterised modifier of the hepatic lipase phenotype and acts in the same direction as the disease alleles, so a disease allele in trans with a low-activity promoter haplotype is expected to give lower residual activity. Linkage analysis conditional on the promoter SNP reduced the LIPC-region LOD scores for HDL particle size only slightly, "suggesting that this polymorphism does not explain the observed linkage of lipoprotein sizes to chromosome 15" ([PMID: 16114813](https://pubmed.ncbi.nlm.nih.gov/16114813/)), so further functional variation sits at the locus.

**Genetic protective factors.** None specific to this disease has been identified. By mechanism, any allele that raises hepatic lipase activity would be protective: LIPC-E97G is a dominant gain-of-function allele producing the opposite phenotype, combined hypocholesterolemia ([PMID: 35899625](https://pubmed.ncbi.nlm.nih.gov/35899625/)).

### Environmental risk and protective factors

Hepatic lipase activity is raised by androgens and visceral adiposity and lowered by estrogens. Stanozolol administration to control subjects raised HL activity by 277% and lowered HDL cholesterol by 49% ([PMID: 9284885](https://pubmed.ncbi.nlm.nih.gov/9284885/)), which shows the hormonal axis empirically. In the French Canadian kindred, abdominal obesity amplified the elevation of triglyceride-rich lipoproteins ([PMID: 12777476](https://pubmed.ncbi.nlm.nih.gov/12777476/)). Dietary fat load is the dominant modifiable exposure.

### Gene-environment interaction

The clearest demonstration is in the mouse. Andrés-Blasco et al. report that on regular chow, "Analysis of HL(-/-) and WT mice fed regular chow diet showed dyslipidemia and glucose intolerance in HL(-/-) mice without any other changes in inflammation or hepatic steatosis." On a high-fat high-cholesterol diet the same genotype developed a different disease: "hepatic lipase (HL)-inactivation in mice fed with a high-fat, high-cholesterol diet produced dyslipidemia including hypercholesterolemia, hypertriglyceridemia and increased non-esterified fatty acid levels. These changes were accompanied by glucose intolerance, pancreatic and hepatic inflammation and steatosis" ([PMID: 26423094](https://pubmed.ncbi.nlm.nih.gov/26423094/)). Diet, with genotype fixed, decides whether the phenotype stays biochemical or becomes tissue pathology. This is the most plausible explanation for why so few biallelic humans come to clinical attention.

In humans the same axis appears at the common variant. Tai et al. studied 2,170 Singaporeans and found a polymorphism-by-fat-intake interaction for triglyceride (P = 0.001): "in the upper tertile of fat intake, TT subjects had 45% more TG than CC individuals (P < 0.01)" ([PMID: 14608050](https://pubmed.ncbi.nlm.nih.gov/14608050/)), with raised triglycerides only when fat supplied more than 30% of energy. This gives a rational basis for fat restriction as a lifestyle measure in deficient patients.

---

## 3. Phenotypes

### Curated phenotype set

The HPO annotations for OMIM:614025, taken directly from the `phenotype.hpoa` release file, with their frequency numerators:

| HPO term | Type | Frequency | Evidence |
|---|---|---|---|
| HP:0003124 (Hypercholesterolemia) | laboratory abnormality | 3/3 | PMID 22798447, PMID 6961921 |
| HP:0002155 (Hypertriglyceridemia) | laboratory abnormality | 3/3 | PMID 22798447, PMID 6961921 |
| HP:0012184 (Elevated circulating high-density lipoprotein cholesterol concentration) | laboratory abnormality | 1/1 | PMID 22798447 |
| HP:0001013 (Eruptive xanthoma) | physical manifestation | 1/3 | PMID 22798447, PMID 6961921 |
| HP:0001084 (Corneal arcus) | clinical sign | 1/2 | PMID 6961921 |
| HP:0001681 (Angina pectoris) | symptom | 1/2 | PMID 6961921 |
| HP:0000007 (Autosomal recessive inheritance) | inheritance | not applicable | PMID 1671786 |

Orphanet curates a partly different set for ORPHA:140905 (validation date 2016-11-09): HP:0012184 and HP:0002155 as "Always present (100%)", HP:0001013 as "Very frequent (99-80%)", and HP:0005181 (Premature coronary artery atherosclerosis) and HP:0001681 as "Frequent (79-30%)". Orphanet adds HP:0005181, which the OMIM-derived set omits.

### Additional phenotypes reported in primary literature

- HP:0010980 (Hyperlipoproteinemia) and HP:0003119 (Abnormal circulating lipid concentration), the ClinVar trait assigned to several LIPC variants.
- HP:0002621 (Atherosclerosis) and HP:0001658 (Myocardial infarction): premature coronary disease is the clinical endpoint that defines the severity of the condition (PMID 1883393, PMID 8485124).
- HP:0000991 (Xanthomatosis) and HP:0025530 (Xanthomas of the palmar creases): palmar xanthomas appear in the OMIM clinical synopsis. "Tuboeruptive xanthoma" has no HP term and is left unmapped.
- Acute pancreatitis from hypertriglyceridemia: reported in a four-year-old with a novel LIPC gross deletion (PMID 35204909). No HP term is asserted here because the OMIM and Orphanet curations do not include it.
- HP:0040270 (Impaired glucose tolerance), HP:0000855 (Insulin resistance), HP:0001397 (Hepatic steatosis) and HP:0030781 (Increased circulating free fatty acid level): demonstrated in the mouse knockout (PMID 26423094), **not** confirmed in human patients. Listed as model-organism evidence only.

### Phenotype characteristics

**Onset.** The biochemical abnormality is present from birth, since the gene is not developmentally regulated in a way that would delay it, but detection is adult in nearly every published case. Orphanet records age of onset as "No data available". The youngest reported patient is the four-year-old pancreatitis case (PMID 35204909). The index kindred patients were adults with premature atherosclerosis (PMID 1883393).

**Severity and progression.** Variable, and the variation is the most reliable feature of the condition. Jacob et al. state ([PMID: 39518997](https://pubmed.ncbi.nlm.nih.gov/39518997/)): "The condition is classified as autosomal recessive, since dyslipidemia is inconsistently observed in heterozygous patients with only one LIPC variant." Balanescu et al. note that "patients with complete hepatic lipase deficiency have inconstant phenotype" ([PMID: 35204909](https://pubmed.ncbi.nlm.nih.gov/35204909/)). The lipid abnormality itself is stable and lifelong. The atherosclerotic complication is progressive and age-dependent.

**Frequency among affected individuals.** The denominators are two or three patients. Any percentage derived from them should be treated as a count, not a rate.

### Quality of life

No EQ-5D, SF-36, PROMIS or disease-specific quality of life instrument has been applied to this disease. **Not available.** By inference from the phenotype, the uncomplicated biochemical state imposes no symptom burden; morbidity comes from premature coronary events and, in the single pediatric case, from pancreatitis.

---

## 4. Genetic and molecular information

### Causal gene

**LIPC**, HGNC:6619, approved name "lipase C, hepatic type", alias symbols HL and HTGL, EC 3.1.1.3. NCBI Gene 3990. GRCh38 NC_000015.10:58,431,990-58,569,843 at 15q21.3, plus strand, 9 coding exons. MANE Select transcript NM_000236.3 / ENST00000299022.10, protein NP_000227.2, RefSeqGene NG_011465.2, CCDS10166. Protein UniProt P11150 (LIPC_HUMAN), 499 aa precursor, signal peptide 1 to 22, mature chain 23 to 499. UniProt carries the disease annotation DI-01706 "Hepatic lipase deficiency" linked to MIM 614025 with the note "The disease is caused by variants affecting the gene represented in this entry".

### Variant classification: the ClinVar picture

A ClinVar query for `LIPC[gene]` restricted to pathogenic or likely pathogenic returns 40 records, but only **22 are intragenic**. The other 18 are large 15q copy-number events spanning 8 to 735 genes, including records annotated to Angelman syndrome; they are pathogenic for reasons unrelated to LIPC and must not be counted as hepatic lipase deficiency alleles. Among the 22 intragenic records: 13 uncertain significance, 5 conflicting, 3 pathogenic, 1 likely pathogenic, comprising 19 SNVs, 2 duplications and 1 "Variation".

The pathogenic or likely pathogenic intragenic records are only four, and all carry the weakest ClinVar review status (no assertion criteria provided, 0 stars):

- VCV000029776 c.583G>A p.Ala195Thr (legacy A174T), Pathogenic, last evaluated 2003, condition Hepatic lipase deficiency, OMIM 151670.0006
- VCV001174131 c.1068= p.Phe356= (the L334F record, where the reference allele is the minor allele), Pathogenic
- VCV001705275 c.1052-1G>C canonical splice acceptor, Pathogenic, trait Abnormal circulating lipid concentration
- VCV001705274 c.748T>C p.Phe250Leu, Likely pathogenic

The two historically canonical alleles are now both **"Conflicting classifications of pathogenicity"**: VCV000014451 (c.1214C>T p.Thr405Met, T383M, last evaluated 2026-01-14) and VCV000014452 (c.866C>T p.Ser289Phe, S267F, last evaluated 2026-08-06). R186H (VCV001284577, c.623G>A p.Arg208His) is classified Uncertain significance.

### Variant type and functional consequence

All established disease alleles are missense or splice-affecting; the mechanism is loss of function, by three separable routes. R186H is not secreted ([PMID: 9050773](https://pubmed.ncbi.nlm.nih.gov/9050773/)), so the defect is in folding and export. T383M and L334F are secreted but catalytically impaired, retaining about 39% and 30% of wild-type activity respectively ([PMID: 8732782](https://pubmed.ncbi.nlm.nih.gov/8732782/)). The intron 1 A to G variant acts through alternative splicing ([PMID: 8808756](https://pubmed.ncbi.nlm.nih.gov/8808756/)). No dominant-negative allele has been demonstrated for the deficiency phenotype. One **gain-of-function** allele exists, LIPC-E97G, which is dominant and causes the mirror-image disease ([PMID: 35899625](https://pubmed.ncbi.nlm.nih.gov/35899625/)). All variants are germline. No somatic LIPC variant causes this phenotype; LIPC is not a cancer gene.

### Allele frequency and the penetrance problem

gnomAD v4.1 exome frequencies:

| Variant | AF | AC/AN | homozygotes |
|---|---|---|---|
| c.866C>T p.Ser289Phe (S267F) | 1.19e-03 | 1,746/1,461,838 | 3 |
| c.1214C>T p.Thr405Met (T383M) | 2.52e-03 | 3,682/1,461,860 | 17 |
| c.623G>A p.Arg208His (R186H) | 1.25e-04 | 182/1,461,870 | 0 |
| c.583G>A p.Ala195Thr (A174T) | absent from gnomAD v4 | | |

Taking only these two classic alleles, the combined allele frequency computed from the raw counts is q = (3,682 + 1,746)/1,461,860 = 0.00371, giving a Hardy-Weinberg biallelic genotype frequency of 1.38e-05, that is **1 in 72,532 people**, or roughly 112,000 biallelic individuals worldwide. Against an order of 10 to 20 published cases, that is an excess of about 7,400-fold.

The homozygote counts carry a second, independent argument. A severe and highly penetrant recessive disease should be **depleted** from a population reference panel, because affected individuals are less likely to be enrolled. LIPC shows the opposite. For T383M, 17 homozygotes are observed against 4.6 expected under pooled Hardy-Weinberg and 10.2 expected after correcting for ancestry stratification (the Wahlund effect, which inflates homozygotes when an allele is concentrated in Finns). The one-sided exact test for depletion gives p = 0.98 against the stratified expectation. S267F gives 3 observed against 1.0 expected (p = 0.98) and R186H 0 against 0.011 (p = 0.99). There is no detectable depletion of LIPC homozygotes anywhere in gnomAD v4.1.

The founder effect sharpens this. T383M is enriched 6.9-fold in Finns: 868/53,412 (AF 0.01625) versus 2,626/1,111,986 in non-Finnish Europeans (AF 0.00236), Fisher exact OR 6.98, p < 1e-300. The effect is allele-specific, since S267F runs the opposite way in Finns (44/53,378 versus 1,640/1,112,000, OR 0.56, p = 4.2e-05). The Finnish allele frequency alone predicts 1 T383M homozygote per 3,787 people, about 1,479 in Finland's population of 5.6 million. No Finnish patient series exists.

### Gene-level constraint

gnomAD v4.1 constraint for LIPC: observed/expected pLoF 0.867 (90% CI 0.681-1.115), 44 observed versus 50.7 expected, pLI = 1.3e-13, LOEUF = 1.115; missense o/e 1.075 (697 observed against 648 expected), mis_z -0.82. Under v2.1.1 the figures are o/e pLoF 0.595 (0.392-0.930), pLI 3.3e-07, LOEUF 0.93. LIPC is unconstrained for loss of function on either release. Losing one or both copies carries no measurable fitness cost, which is what one expects of a recessive, non-lethal metabolic gene and which is consistent with low clinical penetrance.

### Modifier genes

The promoter variant rs1800588 is the only well-characterised modifier within LIPC itself. Between genes, the strongest candidates come from the mouse crosses rather than from patients: APOE genotype and LDLR status change the direction of the atherosclerosis outcome entirely (sections 9 and 15), and SCARB1 (SR-BI) deficiency interacts with hepatic lipase loss on survival ([PMID: 16397139](https://pubmed.ncbi.nlm.nih.gov/16397139/)). A gene-gene interaction between LIPC -514C>T and APOC3 -482C>T on glucose tolerance and diastolic blood pressure was reported in 714 healthy young men ([PMID: 11427182](https://pubmed.ncbi.nlm.nih.gov/11427182/)). None of these has been tested in a patient with biallelic LIPC variants.

### Epigenetics

No disease-specific DNA methylation or histone modification finding has been published for hepatic lipase deficiency. **Not available.** Holmes et al. ([PMID: 22408368](https://pubmed.ncbi.nlm.nih.gov/22408368/)) identified CpG islands near the 5' untranslated regions of the mouse and rat Lipc genes as potential sites for regulating expression, which is a computational prediction rather than a disease observation.

### Chromosomal abnormalities

Not a mechanism of this disease. The 18 large 15q CNVs in ClinVar that span LIPC are pathogenic through other genes. One intragenic structural event is reported: a gross deletion spanning LIPC exon 1 in a pediatric pancreatitis case (PMID 35204909).

---

## 5. Environmental information

**Environmental toxins, radiation, pollution, occupational exposure:** no established contribution. **Not applicable.**

**Infectious agents:** none. **Not applicable.**

**Lifestyle factors.** Dietary fat and cholesterol load is the exposure with mechanistic support, from the mouse experiment described in section 2 (PMID 26423094) and from the human gene-by-fat interaction at the common promoter variant (PMID 14608050). Visceral adiposity amplifies the triglyceride-rich lipoprotein elevation in human carriers (PMID 12777476). Androgens raise and estrogens lower hepatic lipase activity, so in a patient with residual enzyme, androgenic exposure would be expected to partly mask the phenotype and estrogen to worsen it; the stanozolol experiment gives the quantitative anchor (PMID 9284885: HL activity +277% and HDL-C -49% in controls). Alcohol and smoking have no disease-specific evidence here. **CHEBI:16113 (cholesterol)**, **CHEBI:17855 (triglyceride)** and **CHEBI:35366 (fatty acid)** are the relevant dietary entities.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A biallelic loss-of-function variant in **LIPC** (HGNC:6619) **results in** either failure of hepatic lipase secretion (R186H, which is retained intracellularly, PMID 9050773) or secretion of a catalytically impaired enzyme (T383M about 39%, L334F about 30% of wild-type activity, PMID 8732782). Branch point: the two routes converge on the same plasma deficit, but only the second leaves immunoreactive enzyme in post-heparin plasma, which matters for assay interpretation.
2. Reduced or absent enzyme at the hepatic sinusoidal endothelial surface **leads to** loss of two activities simultaneously, GO:0004806 (triacylglycerol lipase activity) and GO:0008970 (glycerophospholipid phospholipase A1 activity), at the site where the enzyme is normally anchored through GO:0008201 (heparin binding) to heparan sulphate proteoglycans in UBERON:0006729 (liver perisinusoidal space) and on CL:1000398 (endothelial cell of hepatic sinusoid).
3. Loss of triacylglycerol lipase activity on GO:0034363 (intermediate-density lipoprotein particle) **blocks** the IDL to LDL conversion step, which **results in** accumulation of IDL and of cholesteryl-ester-rich beta-migrating VLDL in UBERON:0001969 (blood plasma), together with large, buoyant, triglyceride-enriched GO:0034362 (low-density lipoprotein particle) (PMID 2719594, PMID 2297346).
4. Loss of phospholipase A1 activity on GO:0034364 (high-density lipoprotein particle) **blocks** GO:0034375 (high-density lipoprotein particle remodeling), which **results in** failure to convert large alpha-1 HDL down to the intermediate alpha-2 and alpha-3 apoA-I:A-II particles. Measured directly: alpha-2 and alpha-3 are significantly decreased while alpha-1, alpha-4 and pre-beta-1 are significantly elevated, with alpha-1 abnormally enriched in apoA-II (PMID 27573733). The clinical readout is a raised HDL cholesterol with normal apoA-I.
5. Loss of the non-catalytic ligand function of hepatic lipase **contributes to** impaired receptor-mediated hepatic uptake of remnants, GO:0034382 (chylomicron remnant clearance) and GO:0034381 (plasma lipoprotein particle clearance). Demonstrated in patients by retinyl palmitate testing showing impaired chylomicron remnant clearance (PMID 8485124), and stated for the enzyme generally by Holmes et al. (PMID 22408368): hepatic lipase "serves a dual role in triglyceride hydrolysis and in facilitating receptor-mediated lipoprotein uptake into the liver". This step runs in parallel with step 3 rather than after it.
6. Retained beta-VLDL, which in these patients carries normal apoE3, **is taken up by** macrophages, CL:0000235 (macrophage), through the apoE/LDL-receptor route. In J774 cells, beta-VLDL from HL-deficient plasma raised cellular cholesteryl ester 13-fold and ACAT activity 4-fold; an anti-apoE antibody blocking receptor binding cut the cholesteryl ester accumulation by 75%, whereas an anti-apoB antibody had no effect (PMID 8364012).
7. Macrophage cholesteryl ester loading **drives** GO:0090077 (foam cell differentiation) and the appearance of CL:0000891 (foam cell) in UBERON:0005740 (tunica intima of artery), which **leads to** HP:0005181 (Premature coronary artery atherosclerosis) in UBERON:0001621 (coronary artery) and its endpoints HP:0001681 (Angina pectoris) and HP:0001658 (Myocardial infarction). This step resolves the central paradox of the disease: atherosclerosis occurs despite elevated HDL cholesterol, because the atherogenic particle is the retained remnant, and the elevated HDL is compositionally abnormal.
8. Branch: in a subset, lipid deposition in peripheral tissues **produces** HP:0001013 (Eruptive xanthoma) in UBERON:0002097 (skin of body) and HP:0001084 (Corneal arcus) in UBERON:0000964 (cornea).
9. Branch, inferred for humans and demonstrated only in mouse: with a high-fat high-cholesterol dietary load, the same lesion **also produces** hepatic and pancreatic inflammation and steatosis, with raised MCP1, monocytosis, expanded CD4+ Th17+ cells and activation of SAPK/JNK and p38 in liver (PMID 26423094). Whether human HL-deficient patients develop this is untested.
10. Branch, inferred: severe hypertriglyceridemia in a patient with additional triglyceride-raising factors **can precipitate** acute pancreatitis, reported once, in a four-year-old with a LIPC exon 1 deletion (PMID 35204909).

Upstream steps are 1 and 2 (the protein lesion). Steps 3 to 5 are the proximate biochemical consequence. Steps 6 to 10 are downstream tissue consequences and are where environment and modifier genes act.

```dot
digraph mechanism {
  rankdir=LR;
  "Biallelic LIPC\nloss of function" -> "No secretion\n(R186H)";
  "Biallelic LIPC\nloss of function" -> "Low specific activity\n(T383M, L334F)";
  "No secretion\n(R186H)" -> "No active HL at\nsinusoidal endothelium";
  "Low specific activity\n(T383M, L334F)" -> "No active HL at\nsinusoidal endothelium";
  "No active HL at\nsinusoidal endothelium" -> "Loss of TG lipase\nactivity";
  "No active HL at\nsinusoidal endothelium" -> "Loss of phospholipase\nA1 activity";
  "No active HL at\nsinusoidal endothelium" -> "Loss of non-catalytic\nbridging function";
  "Loss of TG lipase\nactivity" -> "IDL to LDL block\nbeta-VLDL accumulates";
  "Loss of non-catalytic\nbridging function" -> "IDL to LDL block\nbeta-VLDL accumulates";
  "Loss of phospholipase\nA1 activity" -> "HDL2 remodelling block\nalpha-2/alpha-3 lost";
  "HDL2 remodelling block\nalpha-2/alpha-3 lost" -> "HDL-C raised,\napoA-I normal";
  "IDL to LDL block\nbeta-VLDL accumulates" -> "apoE3-mediated uptake\nby macrophages";
  "apoE3-mediated uptake\nby macrophages" -> "Cholesteryl ester 13x,\nACAT 4x, foam cells";
  "Cholesteryl ester 13x,\nACAT 4x, foam cells" -> "Premature coronary\natherosclerosis";
  "IDL to LDL block\nbeta-VLDL accumulates" -> "Eruptive xanthoma,\ncorneal arcus" [style=dashed];
  "IDL to LDL block\nbeta-VLDL accumulates" -> "Acute pancreatitis\n(1 case)" [style=dashed];
  "High-fat high-cholesterol\ndiet" -> "Hepatic and pancreatic\nsteatosis, inflammation" [style=dashed];
  "No active HL at\nsinusoidal endothelium" -> "Hepatic and pancreatic\nsteatosis, inflammation" [style=dashed];
}
```

Dashed edges mark links that are inferred for humans: the xanthoma and pancreatitis branches rest on single cases, and the steatosis and inflammation branch is demonstrated only in the diet-challenged mouse knockout.

### Molecular pathways

The affected pathway is the plasma lipoprotein lipolytic cascade, GO:0042157 (lipoprotein metabolic process), specifically GO:0019433 (triglyceride catabolic process) and GO:0009395 (phospholipid catabolic process). Downstream processes touched are GO:0043691 (reverse cholesterol transport) and GO:0033344 (cholesterol efflux). Tani et al. found cholesterol efflux capacity and apoA-I/apoA-II kinetics unchanged by fenofibrate treatment in these patients (PMID 16224048), so the reverse cholesterol transport arm is distorted in particle distribution without a demonstrated functional efflux deficit. No canonical signalling cascade (Wnt, MAPK, mTOR, PI3K-AKT) is implicated in the primary lesion; SAPK/JNK and p38 activation appears only as a downstream stress response in the diet-challenged mouse liver.

### Cellular processes

GO:0090077 (foam cell differentiation) and GO:0010886 (positive regulation of cholesterol storage) in the arterial intima; GO:0034382 (chylomicron remnant clearance) and GO:0034381 (plasma lipoprotein particle clearance) at the hepatocyte surface. No apoptosis, autophagy or cell cycle abnormality is implicated.

### Protein dysfunction

**No experimental structure of hepatic lipase exists, from any species.** UniProt P11150 carries zero PDB cross-references, the PDBe SIFTS best-structures endpoint returns HTTP 404 for it, an RCSB accession search returns nothing, and an RCSB sequence search with the full 499-residue query returns a top hit at 46.1% identity, where a true ortholog would be 58 to 97% identical. Endothelial lipase (Q9Y5X9) is also unsolved. A gene-name search on "LIPC" returns PDB 5NEN, an unrelated bacterial secretion protein from *Serratia marcescens*, which is a trap worth naming. Everything structural below is homology inference, from human lipoprotein lipase in complex with GPIHBP1 (6E7K at 2.80 Å, 6OAU at 2.48 Å, 6OAZ at 3.04 Å, 6OB0 at 2.81 Å) and from pancreatic lipase-colipase (1LPA at 3.04 Å with an open lid, 1N8S at 3.04 Å with a closed lid, 1LPB at 2.46 Å).

Hepatic lipase is a three-domain enzyme. Holmes et al. (PMID 22408368) describe "the 'lipase' domain containing the catalytic triad residues; the 'lid', which covers the active site...and the 'plat' domain, which contributes to lipoprotein binding". In precursor numbering: an alpha/beta-hydrolase catalytic domain at roughly 23-351 (InterPro IPR029058, Pfam PF00151), a 22-residue lid at 254-277 clamped by a Cys254-Cys277 disulfide (UniProt REGION, "Essential for determining substrate specificity", from the lid-exchange chimeras of PMID 7592706), a PLAT/LH2 beta-sandwich at 352-486 (IPR001024, PF01477), and a basic 13-residue tail at 487-499 beyond the PLAT fold. The catalytic triad is Ser168, Asp194, His279, with Ser168 in the GxSxG elbow at 166-170. Four N-glycosylation sites sit at Asn42, Asn78, Asn362 and Asn397. Only one is required: mutating Asn-56 in mature minus 22 numbering (precursor Asn78) to Gln or Ala gives a totally inactive HL that accumulates intracellularly and is not secreted, while abolishing the other three leaves secretion and activity intact (PMID 8301235), with the qualification that removing both N-terminal-domain glycans together abolishes activity and secretion (PMID 7806965). Five disulfide pairs are inferred, agreeing between AlphaFold SG-SG geometry (2.03 to 2.05 Å) and LPL homology: Cys62/Cys75, Cys254/Cys277, Cys302/Cys313, Cys316/Cys321, Cys467/Cys487 (PMID 22408368). UniProt annotates none of them, and annotates no calcium site for HL although LPL has one.

Heparan sulphate anchoring runs through two basic clusters rather than one. Peptide-array scanning located heparin binding to residues 301-320 and 465-476 in mature numbering, specifically R310, K312, K314, R315 and R473, K474, R476 (PMID 16554020). Mutagenesis in rat HL identified Lys297, Lys298 and Arg300 in the N-terminal "Cluster 1" as the dominant site, which is the reverse of LPL where the C-terminal cluster dominates (PMID 10681410). Deleting the terminal five residues KRKIR sharply reduces cell-surface association (PMID 12700335). The active enzyme is a homodimer, GO:0042803 (protein homodimerization activity) (PMID 8798474).

The AlphaFold model AF-P11150-F1 v6 (created 2025-08-01) has mean pLDDT 82.06 across 499 residues, with 60.9% of residues above 90. The catalytic domain averages 87.3 and the triad residues 97.4 (Ser168), 98.1 (Asp194) and 93.3 (His279). Confidence collapses at exactly the functionally mobile parts: signal peptide 1-22 at 44.7, lid 254-277 at 62.9, a PLAT surface loop at 422-447 at 47.7, and the C-terminal heparin-binding tail 487-499 at 49.9. Low lid confidence is the expected result for a bistable lid, since the LPL lid is likewise disordered in 6E7K and 6OAU. Three cautions follow for anyone modelling a LIPC variant: strip residues 1-22 before structural work, remember the model is a monomer while HL functions as a homodimer, and note that the LPL regions contacting GPIHBP1 map onto exactly the HL segments that carry its heparin-binding sites, so the template is unreliable there.

Disease variants act by one of two routes. R186H prevents secretion, a folding and export defect that implicates GO:0005788 (endoplasmic reticulum lumen) and GO:0005794 (Golgi apparatus). T383M and L334F reduce specific activity of a protein that is correctly secreted and reaches GO:0009986 (cell surface) and GO:0005576 (extracellular region).

### Metabolic and biochemical abnormalities

The enzyme defect is an EC 3.1.1.3 deficiency measured as post-heparin plasma hepatic lipase activity. The metabolic consequence is triglyceride enrichment of both LDL and HDL, accumulation of IDL and beta-VLDL, raised HDL cholesterol, and large buoyant LDL particles. Kinetic measurement in the two fenofibrate patients showed that the fundamental defect is catabolic: IDL apoB-100 fractional catabolic rate remained 60% below controls even after treatment (PMID 16224048).

### Immune involvement

In humans, none demonstrated. The only immune data are from the diet-challenged mouse knockout: "compared with WT mice, HL(-/-) mice exhibited enhanced circulating MCP1 levels, monocytosis, and higher percentage of CD4+Th17+ cells" (PMID 26423094). This should be recorded as model-organism evidence, not as a human disease feature. Macrophage foam cell formation (step 6 above) is a lipid-handling process rather than an immune activation event, although the two converge in the plaque.

### Tissue damage mechanisms

Arterial intimal lipid accumulation and foam cell formation, leading to atherosclerotic plaque. In the mouse, hepatic and pancreatic steatosis and inflammation with stress kinase activation.

### Molecular profiling

- **Transcriptomics:** no disease-specific dataset. Human Protein Atlas consensus RNA shows LIPC is "Tissue enriched" with distribution "Detected in some" and liver at 159.9 nTPM, with no other tissue above the specificity threshold.
- **Proteomics:** no disease-specific dataset. UniProt P11150 is the reference protein record.
- **Metabolomics:** no disease-specific dataset.
- **Lipidomics:** the closest is the gain-of-function family, where nuclear magnetic resonance lipoprotein profiling and lipidomics showed "The lysophospholipids/phospholipids ratio was increased in plasma of LIPC-E97G carriers, suggestive of an increased lipolytic activity on phospholipids" (PMID 35899625). Applying the same platform to deficiency patients would be expected to show the inverse and has not been done.
- **Genomic structural features:** 9 coding exons across 137.9 kb; conserved exon count across vertebrates (PMID 22408368).

### Advanced technologies

Single-cell analysis, spatial transcriptomics, multi-omics integration and CRISPR or RNAi functional genomics screens: **no disease-specific study exists.** This is a consistent gap, explained by the patient numbers.

---

## 7. Anatomical structures affected

### Organ level

**Primary organ:** UBERON:0002107 (liver). This is where LIPC is transcribed (159.9 nTPM, tissue-enriched) and where the enzyme acts, so the molecular lesion is hepatic even though the liver itself is structurally normal in human patients.

**Medium of disease expression:** UBERON:0001969 (blood plasma). Every measurable abnormality is a plasma lipoprotein abnormality.

**Secondary organs:** UBERON:0001621 (coronary artery) and the arterial wall generally, UBERON:0000964 (cornea), UBERON:0002097 (skin of body). UBERON:0000043 (tendon) in the xanthoma context. UBERON:0001264 (pancreas) in the single pediatric pancreatitis case and in the diet-challenged mouse. UBERON:0002369 (adrenal gland) and UBERON:0000992 (ovary) depend on HDL-derived cholesteryl ester for steroidogenesis and are mechanistically exposed. Transgenic immunohistochemistry localised hepatic lipase "to the liver and to the adrenal cortex" (PMID 9442022), and the knockout has an attenuated corticosterone response to ACTH and reduced litter size, but no human adrenal or gonadal phenotype has been reported, so both remain inference for the human disease.

**Body systems:** cardiovascular (the clinical endpoint), digestive and hepatobiliary (the site of the enzyme defect), integumentary (xanthoma). The nervous system is not involved in the human disease. The cattle LIPC phene is neurological, which is a species difference discussed in section 14.

### Tissue and cell level

- CL:0000182 (hepatocyte): synthesises and secretes the enzyme. Subcellular route GO:0005788 (endoplasmic reticulum lumen) to GO:0005794 (Golgi apparatus) to GO:0005576 (extracellular region).
- CL:1000398 (endothelial cell of hepatic sinusoid): the surface where the enzyme is anchored and acts, within UBERON:0001281 (hepatic sinusoid) and UBERON:0006729 (liver perisinusoidal space).
- CL:0000235 (macrophage) and CL:0000891 (foam cell): the cells that take up retained beta-VLDL and form the lesion (PMID 8364012).
- CL:1000413 (endothelial cell of artery): the site of lesion formation in UBERON:0005740 (tunica intima of artery).
- CL:0002097 (cortical cell of adrenal gland): mechanistically exposed through HDL-derived cholesteryl ester supply, supported by mouse data only.
- CL:0000091 (Kupffer cell) and CL:0000632 (hepatic stellate cell): implicated only through the mouse inflammation and steatosis data; inference.

### Subcellular level

GO:0005576 (extracellular region) and GO:0009986 (cell surface) for the mature functional enzyme; GO:0005788 (endoplasmic reticulum lumen) and GO:0005794 (Golgi apparatus) for the secretory pathway, which is where non-secreted variants such as R186H are retained.

### Lateralization

Bilateral and symmetric throughout. The disease acts through a circulating enzyme deficit, so no unilateral or asymmetric presentation is expected or reported. Corneal arcus and xanthomas are bilateral.

---

## 8. Temporal development

**Onset.** The enzyme deficit is present from birth. Orphanet records age of onset as "No data available" and OMIM gives no onset statement. Clinical recognition is adult in nearly all published cases, with the single exception of a four-year-old presenting with hypertriglyceridemia-induced pancreatitis (PMID 35204909). Onset pattern is insidious and chronic: a lifelong stable biochemical abnormality that becomes clinically visible only when a complication appears.

**Stages.** No formal staging system exists for this disease. A practical description is: (i) lifelong asymptomatic lipoprotein compositional abnormality, detectable only on a lipid panel and on post-heparin lipase assay; (ii) development of visible lipid deposits (eruptive xanthoma, corneal arcus) in a subset; (iii) premature coronary atherosclerosis with angina or infarction, typically in the fourth to sixth decade in the reported kindreds.

**Progression rate.** The lipid abnormality is stable. The atherosclerotic complication is slowly progressive and age-dependent, modified by the same factors that modify coronary risk generally.

**Duration.** Chronic and lifelong. No spontaneous remission occurs, since the enzyme defect is constitutional. Treatment-induced improvement of the lipid profile is substantial (fenofibrate lowered triglycerides 82% in two patients, PMID 16224048) but does not restore hepatic lipase activity, and IDL apoB-100 catabolism remained 60% below normal on treatment.

**Critical periods.** None defined by evidence. By inference, the opportunity for intervention is the asymptomatic adult decades before plaque is established, which makes cascade lipid screening in affected families the practical lever.

---

## 9. Inheritance and population

### Epidemiology

**Prevalence: not available as a published figure.** Orphanet's prevalence field for ORPHA:140905 is empty, and the Orphadata epidemiology and prevalence endpoints return no record for this ORPHAcode. MedlinePlus Genetics states: "Hepatic lipase deficiency is likely a rare disorder; only a few affected families have been reported in the scientific literature." Balanescu et al. (PMID 35204909) describe it as "an extremely rare cause of hypertriglyceridemia, reported in only a few families to date". A commonly repeated count of 7 families and 17 patients traces to a 2009 encyclopedia chapter and reflects literature to that date.

**Incidence: not available.**

The gap between the genotype prediction (1 biallelic genotype per 72,532 people from two alleles alone) and the case count (order 10 to 20) is roughly 7,400-fold and is the most informative epidemiological statement that can be made about this disease.

### Inheritance

Autosomal recessive by OMIM, Orphanet and HPO (HP:0000007). OMIM states the disease "is caused by compound heterozygous or homozygous mutation in the LIPC gene". MedlinePlus: "This condition is inherited in an autosomal recessive pattern, which means both copies of the gene in each cell have mutations." Balanescu et al. state it plainly: "Hepatic lipase deficiency is inherited in an autosomal recessive pattern" (PMID 35204909).

That label is incomplete in two directions. Downward, heterozygotes are not normal: Jacob et al. studied 46 heterozygous LIPC variant carriers against matched controls and report "levels of total cholesterol, LDL-C, and triglycerides are significantly elevated in the LIPC variant heterozygotes, but HDL-C and apolipoprotein B are not", concluding "hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the control" (PMID 39518997). Restricting to pathogenic or likely pathogenic variants only, all lipid variables were significantly elevated. Upward, the LIPC-E97G gain-of-function allele is frankly dominant (PMID 35899625). The gene behaves as a quantitative trait locus with Mendelian extremes. The discrepancy with the older recessive model is explained by sample size: the historical studies had 11 carriers or fewer and could not detect modest shifts in mean lipids.

### Penetrance

**No published penetrance figure exists** in OMIM, Orphanet, HPO, ClinGen or GeneReviews. The population-genetic evidence assembled here indicates it is markedly incomplete: 17 T383M and 3 S267F homozygotes appear in gnomAD with no depletion against the ancestry-stratified Hardy-Weinberg expectation (p = 0.98), the Hardy-Weinberg prediction exceeds the case count by about 7,400-fold, LIPC shows no loss-of-function constraint (pLI 1.3e-13, LOEUF 1.115), and ClinVar has moved both classic alleles to conflicting classifications. Under-ascertainment also contributes, since the diagnostic test is a specialist assay that is almost never ordered and the lipid profile mimics common dysbetalipoproteinemia, and Balanescu et al. observe that "Detection of heterozygous carriers of hepatic lipase mutations remains accidental at the population level" (PMID 35204909). The absence of homozygote depletion bounds how much of the gap ascertainment can explain: affected individuals are not being removed from the reference panel.

### Expressivity

Variable, and explicitly described as such in two independent reports (PMID 39518997, PMID 35204909). Residual enzyme activity is the main determinant, and it is graded across alleles (L334F about 30%, T383M about 39%, S267F severe). The genotypes that cause recognised disease are compound heterozygous combinations involving a severe allele, which is why the index kindreds are compound heterozygotes rather than T383M homozygotes.

### Genetic anticipation

**Not applicable.** This is not a repeat expansion disorder and no anticipation has been reported.

### Germline mosaicism

**Not reported.** No case of germline or somatic mosaicism for a LIPC disease allele exists in the literature or in ClinVar.

### Founder effects

**Yes, for T383M in Finland.** gnomAD v4.1 exomes give Finnish AF 0.01625 (868/53,412) versus non-Finnish European 0.00236 (2,626/1,111,986), a 6.9-fold enrichment, Fisher exact OR 6.98, p < 1e-300. Finnish kindreds carrying T383M together with L334F or R186H are the published Finnish families (PMID 8732782, PMID 9050773). S267F shows the opposite pattern, depleted in Finns (OR 0.56, p = 4.2e-05), and is enriched in non-Finnish Europeans (AF 0.00148). T383M is effectively absent from Ashkenazi (0/26,136), East Asian (AF 5.0e-05) and South Asian (AF 5.8e-05) samples. A174T was described in a French Canadian kindred (PMID 12777476), a population with well-documented founder structure, though no founder frequency has been established for that allele.

### Consanguinity

No consanguineous pedigree is prominent in the published reports; the classic kindreds are compound heterozygotes, which is the pattern expected when two moderately common alleles segregate in an outbred population rather than one rare allele in a consanguineous one.

### Carrier frequency

From gnomAD v4.1 allele frequencies, carrier frequency for the two classic alleles combined is approximately 2q = 0.0074, about 1 in 135 people worldwide, and for T383M in Finland approximately 1 in 31. These carrier frequencies are high for a Mendelian disease and are themselves an argument for incomplete penetrance.

### Population demographics

**Affected populations:** published cases are Canadian (Ontario and Quebec), Finnish, Swedish, German, American, Japanese and Middle Eastern Arab (PMID 22798447). No ethnic group has a demonstrated excess of the clinical disease, in contrast to the clear allele-frequency differences.

**Geographic distribution of variants:** T383M concentrated in Finland; S267F in non-Finnish Europeans; A174T reported from Quebec.

**Sex ratio:** not established. The reported cases include both sexes. Sex is expected to modulate severity through the hormonal regulation of hepatic lipase activity, but no sex ratio has been measured in this disease.

**Age distribution:** adult at diagnosis in nearly all cases, with one pediatric case (PMID 35204909).

---

## 10. Diagnostics

### Laboratory tests

**The defining test is post-heparin plasma hepatic lipase activity.** Heparin (CHEBI:28304) is injected intravenously to release the enzyme from its endothelial heparan sulphate binding sites, plasma is sampled at fixed intervals, and total lipolytic activity is separated into lipoprotein lipase and hepatic lipase components, usually by immuno-inhibition with an anti-HL antibody or by differential salt sensitivity. A result of zero or near-zero hepatic lipase activity with preserved lipoprotein lipase activity establishes the diagnosis. Every published case rests on this assay (PMID 6961921, PMID 1883393, PMID 8485124, PMID 22798447). No LOINC code is asserted here because none was verified in this work.

**Supporting lipid chemistry:** fasting lipid panel showing hypercholesterolemia, hypertriglyceridemia and a raised HDL cholesterol with normal apoA-I; lipoprotein ultracentrifugation or electrophoresis showing beta-migrating VLDL; measurement of triglyceride content of the LDL and HDL fractions, which is the most specific compositional abnormality. Connelly et al. established that triglyceride enrichment of LDL and HDL is the constitutive phenotype and that beta-VLDL appears once plasma triglyceride exceeds about 1 mmol/L (PMID 2297346). Two-dimensional gel electrophoresis of apoA-I-containing HDL subpopulations gives the characteristic alpha-1 high, alpha-2/alpha-3 low pattern (PMID 27573733), a research assay rather than a clinical one.

**Functional kinetic testing:** retinyl palmitate loading demonstrates impaired chylomicron remnant clearance (PMID 8485124). Stable-isotope apoB-100 kinetics quantifies the catabolic defect (PMID 15910863, PMID 16224048). Both are research methods.

### Imaging, electrophysiology, biopsy, pathology

No disease-specific imaging finding exists. Coronary imaging is used for the atherosclerotic complication exactly as in any other patient, with no features specific to this disease. **No electrophysiological test is relevant.** **No biopsy or histopathological criterion exists**; liver histology is not part of the human diagnosis. Hepatic steatosis on imaging would be an expected finding by extension from the mouse, and is untested in humans.

### Genetic testing

**Recommended approach:** targeted LIPC sequencing of all 9 coding exons plus intron-exon boundaries and the promoter, on NM_000236.3, in a patient with an abnormal post-heparin lipase assay or a consistent lipid profile with a family history. Because the disease allele set is small and well-defined, single-gene testing is efficient. In practice LIPC appears on multigene dyslipidemia panels alongside LPL, APOC2, APOA5, LMF1, GPIHBP1 and APOE, which is the pragmatic first-line test for severe hypertriglyceridemia of unknown cause. Targeted parallel sequencing of triglyceride-related genes found a heterozygous LIPC frameshift producing a truncated hepatic lipase in a child with incidentally discovered hypertriglyceridemia, alongside LPL and APOA5 defects in other children in the same series ([PMID: 28951076](https://pubmed.ncbi.nlm.nih.gov/28951076/)).

**WES and WGS** both detect the coding alleles; WGS adds detection of the promoter variants and of intragenic structural events such as the exon 1 deletion (PMID 35204909). **Chromosomal microarray** is not indicated for this disease, and a positive CMA result over 15q21.3 almost certainly reflects a large CNV with a different clinical meaning. **Karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing are not applicable.**

**Interpretation caution, which is the practical point for a knowledge base:** both classic alleles now carry "Conflicting classifications of pathogenicity" in ClinVar, and all four pathogenic or likely pathogenic intragenic records have 0-star review status. A molecular result alone does not establish the diagnosis. Biochemical confirmation by enzyme assay is required.

### Omics-based diagnostics

RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy: **none is established or in use for this disease.**

### Clinical criteria and differential diagnosis

No society guideline defines diagnostic criteria for hepatic lipase deficiency. The working definition is undetectable or very low post-heparin hepatic lipase activity with normal lipoprotein lipase activity, plus biallelic LIPC variants, plus the characteristic lipid profile.

The differential diagnosis matters, because the lipid profile overlaps closely with commoner conditions:

| Condition | Distinguishing feature |
|---|---|
| MONDO:0018473 (hyperlipoproteinemia type 3), familial dysbetalipoproteinemia | Also shows beta-VLDL, but is driven by APOE E2/E2 and has normal hepatic lipase activity. Mechanistically distinct: the HL-deficient beta-VLDL carries normal apoE3 and is the more atherogenic particle in vitro, raising macrophage cholesteryl ester 13-fold versus under 1.5-fold for E2/E2 beta-VLDL (PMID 8364012). |
| MONDO:0009387 (familial lipoprotein lipase deficiency) | Chylomicronemia with very high triglycerides, low LDL-C, low HDL-C and low apoA-I, with HDL shifted to small particles. The HDL direction is opposite: HL deficiency raises HDL cholesterol (PMID 27573733). |
| MONDO:0009527 (lipase deficiency, combined), LMF1 | Both LPL and HL activity are absent, which the post-heparin assay separates directly. LMF1 is required for the maturation of LPL, HL and endothelial lipase alike (PMID 21447484). |
| Familial combined hyperlipidemia and metabolic dyslipidemia | Common, polygenic, with normal or high HL activity and low HDL cholesterol. |
| Lysosomal acid lipase deficiency, LIPA | Different enzyme, different compartment, with hepatomegaly and microvesicular steatosis. The name similarity is the main risk of confusion. |
| Chronic renal failure dyslipidemia | Acquired hepatic lipase downregulation produces triglyceride-enriched HDL by the same route (PMID 16403839), so renal function must be checked before calling a genetic deficiency. |

### Screening

**Newborn screening: not performed and not recommended** anywhere. **Carrier screening: not offered**; LIPC is not on any standard expanded carrier screening panel. **Cascade screening** within a known family, using a fasting lipid panel and targeted LIPC genotyping, is the only screening with a rationale, and the rationale is identifying individuals for early cardiovascular risk management rather than for a specific treatment.

---

## 11. Outcome and prognosis

**Survival rate and life expectancy: not available.** No cohort is large enough or followed long enough to produce survival statistics. **Mortality rate and disease-specific mortality: not available.**

What can be stated: the disease does not shorten life through the lipid abnormality itself. Morbidity and mortality come from premature coronary atherosclerosis. The index kindred patients were identified because they had premature atherosclerosis (PMID 1883393), and Orphanet lists premature coronary artery atherosclerosis as frequent (79-30%) and angina pectoris as frequent. The one pediatric case had acute pancreatitis (PMID 35204909), which carries its own acute mortality risk in severe hypertriglyceridemia generally.

**Morbidity and disability.** No ICF-coded or registry disability data. Expected morbidity is that of premature coronary disease. The uncomplicated state is asymptomatic.

**Quality of life measures: not available.** No EQ-5D, SF-36 or PROMIS data exist for this disease.

**Complications:** premature coronary artery disease, angina, myocardial infarction; acute pancreatitis in the setting of severe hypertriglyceridemia; xanthoma and corneal arcus as cosmetic and diagnostic signs rather than functional problems.

**Recovery potential.** The enzyme defect is permanent. The lipid phenotype is substantially correctable: fenofibrate 160 mg/day for 6 months lowered total cholesterol 49% and triglycerides 82% in two patients, and increased LDL particle size from 251.5 ± 1.8 to 263.5 ± 0.7 Å (PMID 16224048). Whether this translates into event reduction is untested.

**Prognostic factors.** Residual hepatic lipase activity is the natural candidate, given the graded allelic series, but no study has related residual activity to clinical outcome. Conventional cardiovascular risk factors, plasma triglyceride level and adiposity (PMID 12777476) are the practical determinants. **Prognostic biomarkers: none validated.** Remnant cholesterol is the mechanistically appropriate marker, with population evidence that it is causal for ischemic heart disease (genetic causal odds ratio 2.8, 95% CI 1.9-4.2 per 1 mmol/L, PMID 23265341), but it has not been evaluated in this disease.

---

## 12. Treatment

### Status

There is **no approved therapy, no orphan drug designation, no interventional clinical trial and no gene therapy programme** for hepatic lipase deficiency. ClinicalTrials.gov API v2 returns totalCount = 0 for the exact phrase "hepatic lipase deficiency". The only LIPC-named interventional study, NCT02938091, is a diet study stratified on the common -514C>T promoter polymorphism in people without the disease. UniProt P11150 carries zero DrugBank cross-references, so no catalogued drug targets this enzyme. The adjacent rare dyslipidemias do have designations (lipoprotein lipase deficiency EU/3/04/194, familial chylomicronaemia syndrome EU/3/14/1249, lysosomal acid lipase deficiency EU/3/10/827); LIPC has none.

### The entire published human treatment evidence

| Intervention | Evidence | NCIT |
|---|---|---|
| Fenofibrate 160 mg/day, 6 months | n = 2 complete HL deficiency. Cholesterol -49%, triglycerides -82%, LDL size 251.5 to 263.5 Å. ApoB-100 fractional catabolic rate rose 325% (VLDL), 129% (IDL), 218% (LDL); IDL apoB-100 FCR remained 60% below controls. ApoA-I/apoA-II kinetics and cholesterol efflux unchanged (PMID 16224048) | NCIT:C29047 (Fenofibrate) |
| Atorvastatin | Single index patient, published as a letter with no PubMed abstract (PMID 10208500) | NCIT:C1655 (HMG-CoA Reductase Inhibitor) |
| Lovastatin | One sentence inside a genetics paper: "The dyslipoproteinemia in a compound heterozygote was ameliorated by lovastatin" (PMID 8485124) | NCIT:C1655 (HMG-CoA Reductase Inhibitor) |
| Rosuvastatin | Single Middle-Eastern Arab case; response reported in full text only (PMID 22798447) | NCIT:C1655 (HMG-CoA Reductase Inhibitor) |

Total patients with a quantified lipid response: **two**. The fenofibrate result carries a mechanistic message beyond its size. The authors conclude: "Fenofibrate therapy exerts a pronounced antiatherogenic effect on triglyceride-rich lipoproteins even in the complete absence of HL." Fibrate action on triglyceride-rich lipoproteins therefore does not run through hepatic lipase.

### Treatment strategy, by inference from mechanism

No algorithm exists. A defensible approach, stated as inference: treat the remnant and triglyceride burden and the cardiovascular risk, not the enzyme. A fibrate is the best-evidenced agent in this specific disease; a statin is reasonable for the apoB burden and has anecdotal support; dietary fat restriction addresses the triglyceride component. NCIT:C15447 (Dietary Intervention), NCIT:C16567 (Exercise), NCIT:C493 (Omega-3 Fatty Acid), NCIT:C29071 (Gemfibrozil), NCIT:C47529 (Ezetimibe). Niacin (NCIT:C689) is not defensible on outcome grounds after AIM-HIGH (hazard ratio 1.02, 95% CI 0.87-1.21, PMID 22085343) and HPS2-THRIVE (rate ratio 0.96, 0.90-1.03, with excess diabetes, infection and bleeding, PMID 25014686).

### Modern triglyceride-lowering agents: which could work

None has been tested in a LIPC-deficient patient. The mechanistic reasoning:

- **APOC3 inhibition** (olezarsen, plozasiran, volanesorsen) is the one modern mechanism that does not require the enzyme these patients lack, because apoC-III inhibits both lipoprotein lipase and hepatic lipase and also impedes non-lipolytic hepatic remnant uptake. Efficacy in other severe hypertriglyceridemias is large (olezarsen CORE-TIMI 72a/72b: triglycerides -62.9 and -72.2 percentage points versus placebo; acute pancreatitis rate ratio 0.15, 95% CI 0.05-0.40, PMID 41211918).
- **ANGPTL3 inhibition** (evinacumab) is mechanistically unavailable here: ANGPTL3 inhibits lipoprotein lipase and endothelial lipase, not hepatic lipase, and this has been confirmed empirically, with neither hepatic lipase nor endothelial lipase activity changing under evinacumab (PMID 41831525).
- **Pemafibrate** lowered remnant cholesterol 25.6% in PROMINENT with no event reduction and a 4.8% apoB rise (hazard ratio 1.03, 0.91-1.15, PMID 36342113), so remnant lowering without apoB lowering is not sufficient.

### Advanced therapeutics

**Gene therapy: no human programme.** The single preclinical proof of principle is 30 years old. Applebaum-Bowden et al. infused adenoviral human HL into HL-deficient mice: "Unlike the mouse HL, 97% of the newly synthesized human HL was heparin releasable, indicating that the human enzyme was virtually totally bound to the mouse vascular endothelium" and "Infusion of HL-rAdV in HL-deficient mice was associated with a 50-80% decrease in total cholesterol, triglyceride, phospholipids, cholesteryl ester, and HDL cholesterol (P < 0.001) as well as normalization of the plasma fast protein liquid chromatography lipoprotein profile by day 8" ([PMID: 8609237](https://pubmed.ncbi.nlm.nih.gov/8609237/)). The enzyme is secreted and traffics correctly to endothelium from an ectopic source, which is what makes replacement biologically feasible. It was never translated, and with a disease this rare and this mild in most carriers, the commercial case is absent. A modern restatement of the same principle exists in the opposite direction: AAV8-delivered gain-of-function HL-E97G in APOE*3-Leiden.CETP mice reduced total cholesterol exposure 63% and aortic root lesion area 98%, and worked in Ldlr-/- mice too ([PMID: 40460236](https://pubmed.ncbi.nlm.nih.gov/40460236/)). That programme targets common hyperlipidemia, not LIPC deficiency, but it establishes that AAV delivery of LIPC to liver produces a functioning endothelium-bound enzyme.

**Cell therapy, RNA therapy directed at LIPC, immunotherapy, surgery, rehabilitation: none applicable or reported.**

**Pharmacogenomics.** No CPIC or PharmGKB guideline involves LIPC. The -514C>T promoter variant modifies lipid response to dietary fat and has been studied as a diet-response marker (NCT02938091), which is the nearest thing to a pharmacogenomic application and concerns the common variant rather than the disease. A genotype-dependent benefit of long-term hormone replacement therapy on atherosclerosis progression was reported in 88 postmenopausal women stratified by the same promoter variant, with faster progression in untreated T-allele carriers (PMID 15755868), which again concerns the common allele.

---

## 13. Prevention

**Primary prevention: not possible.** The disease is constitutional and monogenic. Nothing prevents the genotype arising.

**Secondary prevention.** Cascade lipid screening and targeted LIPC genotyping within a known family identifies biallelic relatives before a coronary event. This is the only intervention with a clear rationale. There is no population screening programme, no newborn screening, and LIPC is not on expanded carrier screening panels.

**Tertiary prevention.** Standard cardiovascular risk management applied to a person with a lifelong remnant lipoprotein abnormality: lipid lowering as in section 12, blood pressure control, no smoking, weight management given that abdominal obesity amplifies the lipoprotein elevation (PMID 12777476), and dietary fat restriction, which the mouse data support as the exposure that converts a biochemical state into tissue pathology (PMID 26423094). NCIT:C15447 (Dietary Intervention), NCIT:C16567 (Exercise).

**Immunization: not applicable.**

**Genetic counselling.** NCIT:C15240 (Genetic Counseling). The counselling message is unusual for a Mendelian disease, and the population genetics in this report is why. Carrier frequency for the two classic alleles is around 1 in 135 worldwide and around 1 in 31 for T383M in Finland, yet biallelic genotypes very rarely produce recognised disease. Counselling should state the recurrence risk (25% for siblings of a biallelic proband with two carrier parents) alongside the evidence that penetrance for the clinical syndrome is markedly incomplete, that heterozygotes have modestly raised total cholesterol, LDL-C and triglycerides (PMID 39518997), and that ClinVar now classifies the two classic alleles as conflicting. Prenatal testing and preimplantation genetic diagnosis are technically possible and are hard to justify for a condition of this severity and penetrance.

**Public health and environmental interventions: not applicable.**

**Prophylaxis:** no specific prophylactic medication. Lipid-lowering therapy is treatment of an established abnormality rather than prophylaxis.

---

## 14. Other species and natural disease

### Orthologs

| Species | Symbol | NCBI Gene | Model DB ID | Location |
|---|---|---|---|---|
| Human | LIPC | 3990 | HGNC:6619, ENSG00000166035 | 15q21.3, NC_000015.10:58,431,990-58,569,843 |
| Mouse | Lipc | 15450 | MGI:96216 | chr 9 at 39.57 cM, GRCm39:70,705,410-70,859,503, minus strand |
| Rat | Lipc | 24538 | RGD:3009 | chr 8q24, GRCr8:80,390,470-80,516,491, minus strand |
| Zebrafish | lipca | 393997 | ZFIN:ZDB-GENE-040426-1361 | chr 7, ENSDARG00000053476 |
| Zebrafish | lipcb | 110438373 | ZFIN:ZDB-GENE-120608-1 | chr 25 |
| Rabbit | LIPC | 100008678 | ENSOCUG00000001647 | chr 12 current assembly, chr 17 on OryCun2.0 |
| Dog | LIPC (alias HTGL) | 478320 | | chr 30, NC_051834.1:23,597,356-23,749,166 |
| Chicken | LIPC | 427495 | ENSGALG00010022994 | chr 10, NC_052541.1:6,998,012-7,040,389, minus strand |
| Cattle, NCBITaxon:9913 (Bos taurus) | LIPC | | OMIA:003023-9913 | chr 10, NC_037337.1:51,696,929-51,859,042 |
| Frog | lipc | | Xenbase:XB-GENE-955547 | *Xenopus tropicalis*; *X. laevis* has lipc.L and lipc.S |

Zebrafish retains two co-orthologs from the teleost genome duplication, with Alliance assigning lipca as the LIPC ortholog by 11 methods, so "lipc" alone is not a valid zebrafish symbol. No vertebrate in this set lacks an ortholog.

### Natural disease in other species

**One naturally occurring LIPC disease exists in any species.** OMIA:003023-9913, "Ataxia and dyslipidemia, LIPC-related", in Bos taurus (NCBITaxon:9913), Brown Swiss breed. Autosomal recessive, causal variant chr10:51,715,800G>C, NM_001035410.1:c.924C>G, p.Phe308Leu missense. Allele frequency 17% in more than 20,000 genotyped Brown Swiss, with a Hardy-Weinberg deviation of p = 1.14e-20 that suggests homozygous lethality. The phenotype is postural deficits and subconscious proprioceptive ataxia accompanied by hypercholesterolemia, hypertriglyceridemia and decreased HDL cholesterol. OMIA lists the primary reference as PMID 42007389 (Weber et al. 2026, Vet Anim Sci 32:100645); that record could not be retrieved through this session's PubMed index, so it is cited from OMIA and flagged as not independently verified here. No VBO identifier is asserted, since none was looked up.

**No hepatic lipase deficiency phene exists in OMIA for dog, cat, pig or horse.** For contrast, feline lipoprotein lipase deficiency is well catalogued: OMIA:001210-9685 in Felis catus (NCBITaxon:9685), autosomal recessive, LPL NM_001042567.1:c.1315G>A p.Gly439Arg (PMID 8636438).

### Comparative pathology

The cattle disease differs from the human one in its leading manifestation: neurological ataxia with dyslipidemia as an accompanying finding, versus a lipid-only phenotype in humans, and the cattle allele appears to be lethal when homozygous. It is an analogue rather than a model of human hepatic lipase deficiency. No species has a described natural null allele of hepatic lipase, which combined with the unconstrained human gnomAD profile means the laboratory mouse knockout remains the only true loss-of-function model.

### Evolutionary conservation

Holmes, Vandeberg and Cox established the conservation pattern ([PMID: 22408368](https://pubmed.ncbi.nlm.nih.gov/22408368/)). The gene structure is stable: "Lipc was distinct from other neutral lipase genes (Lipg encoding endothelial lipase and Lpl encoding lipoprotein lipase [LPL]) and was located on mouse chromosome 9 with nine coding exons on the negative strand." Protein conservation is high: "Vertebrate HL protein subunits shared 58%-97% sequence identities, including active, signal peptide, disulfide bond, and N-glycosylation sites, as well as proprotein convertase ('hinge') and heparin binding regions." The dual function is ancestral: hepatic lipase "serves a dual role in triglyceride hydrolysis and in facilitating receptor-mediated lipoprotein uptake into the liver." Paralogue identity against human HL is 44-45% for LPL, 38-42% for LIPG and about 25% for pancreatic lipase, and the common ancestor of LIPC, LIPG and LPL predates bony fish by more than 500 million years.

### Transmission

**Not applicable.** This is a germline genetic disease with no zoonotic potential and no cross-species transmission.

---

## 15. Model organisms

### Available models

**Mouse, Lipc knockout.** The principal model is **Lipc^tm1Unc^ (MGI:1857182)**, a targeted null with a neomycin cassette in exon 4, made in the Maeda laboratory in 129P2 ES cells and distributed as **JAX stock 002056, B6.129P2-Lipc^tm1Unc^/J** ([PMID: 7852377](https://pubmed.ncbi.nlm.nih.gov/7852377/)). A large 129P2 donor region persists around Lipc on chromosome 9 in that stock, so linked 129 alleles can confound phenotypes unless further backcrossed. MGI:96216 lists seven further alleles: two EUCOMM targeted alleles (Lipc^tm1a(EUCOMM)Wtsi^ MGI:4842836, conditional-ready; Lipc^tm1e(EUCOMM)Wtsi^ MGI:4842669), a humanized knock-in **Lipc^tm1.1(LIPC*)1Hdic^ (MGI:5750884)** carrying catalytically dead human LIPC cDNA (S145G in mature minus 23 numbering) in mouse exon 2, two gene traps, a transgene and a chromosome 9 inversion.

**The IMPC has no phenotype data for Lipc.** Null allele production status is "Withdrawn" and the genotype-phenotype query returns numFound = 0, so every published Lipc phenotype comes from academic lines.

**Transgenic and overexpression models.** Human HL transgenic mice (PMID 9442022), Tg(LIPC)6784His (MGI:3510809), the catalytically dead Tg(LIPC*S145G)1Ssf (MGI:3620047) built to isolate the bridging function, Tg(APOE-LIPC)357Hdic (MGI:5750868), and an HSPG-binding-deficient human HL line that produces severe hypoalphalipoproteinemia (PMID 15292235). **Transgenic rabbits** overexpressing human HL reached up to 80-fold wild-type activity with up to a 5-fold fall in total cholesterol and loss of HDL1, HDL2, HDL3 and reduced IDL (PMID 8078949); rabbits natively express little HL and do have CETP, which makes them the better species for HDL questions.

Rat (RGD:3009) and zebrafish (lipca, lipcb) orthologs exist with no deficiency model in either. No invertebrate model is meaningful, since the lipoprotein system differs too much. No iPSC or organoid model specific to this disease has been reported.

### Phenotype recapitulation: 2 of 6 human features

The knockout reproduces the HDL half of the human disease and not the triglyceride-rich lipoprotein half. On chow, "Total cholesterol levels in plasma of mutant mice were increased by about 30% compared with wild type animals", with raised phospholipids, raised HDL cholesterol and raised HDL1 (d 1.02-1.04), **triglycerides unchanged**, and "the mutants clear exogenously introduced chylomicrons from plasma at a normal rate" (PMID 7852377). There is no circulating beta-VLDL and no spontaneous aortic lesion at one year: "We confirmed that HL-/- and wild-type mice did not develop atherosclerosis lesion even 1 year after birth" (PMID 16384559). Human patients have raised cholesterol and triglyceride, circulating beta-VLDL, impaired remnant clearance and premature atherosclerosis. Homanics et al. give their own explanation: absence of HL "allows other lipases to bind to the sites in the liver normally occupied by HL".

Diet closes part of the gap. Andrés-Blasco et al. (PMID 26423094) show that on chow, HL(-/-) mice have dyslipidemia and glucose intolerance with no inflammation or steatosis, while on a high-fat high-cholesterol diet they develop hypercholesterolemia, hypertriglyceridemia, raised non-esterified fatty acids, pancreatic and hepatic inflammation and steatosis, plus "enhanced circulating MCP1 levels, monocytosis, and higher percentage of CD4+Th17+ cells" and activation of hepatic SAPK/JNK and p38.

### The atherosclerosis direction flips with background

This is the result that governs how the mouse literature should be read. On an **apoE-deficient** background, HL deficiency raised total cholesterol to 184% of apoE-/- alone (917 ± 252 versus 497 ± 161 mg/dl, p < 0.001) and yet "Despite the increase in plasma cholesterol, we found that HL deficiency significantly decreased aortic plaque sizes in female mice fed normal chow", from 115 × 10³ ± 69 × 10³ to 31 × 10³ ± 22 × 10³ µm², a 73% reduction (PMID 9153204). An alternative reading is that the double knockout accumulates large non-atherogenic lamellar vesicular particles of 600 to 1,300 Å (PMID 9861024). SR-BI/apoE/HL triple knockouts lived 37% longer than SR-BI/apoE doubles, 63.0 ± 0.8 against 46.0 ± 0.3 days (PMID 16397139). On an **LDLR-deficient** background the direction reverses: "HL-/-:LDLR-/- mice showed premature spontaneous atherosclerosis and aortic lesions from 1-year-old animals were two-fold larger than those of LDLR-/- single mutants" (PMID 16384559), with the ligand-binding function alone shown to be partly protective (PMID 17071916). Macrophage-derived HL is pro-atherogenic without changing plasma lipoproteins (PMID 12897204). Hepatic lipase is therefore not uniformly pro- or anti-atherogenic: its net effect depends on whether remnant clearance can proceed through the LDL receptor.

### Other knockout phenotypes

Reduced fertility: HL-/- × HL-/- matings gave 1.7 fewer pups per litter, with smaller ovaries after eCG/hCG priming, significantly less progesterone within 6 h of hCG, the same number of large antral follicles but fewer corpora lutea, and more oocytes trapped in corpora lutea (PMID 11906928). Attenuated adrenal response: after eight daily ACTH injections, plasma corticosterone was 57 to 76% lower in hl-/-, Ldlr-/- and Ldlr-/-hl-/- mice (PMID 16368783), which supports the adrenal cortex as a genuine site of HL action and matches the immunohistochemical localisation of HL "to the liver and to the adrenal cortex" in transgenics (PMID 9442022). Brain lipid supply: brain DHA was 13.5% of total fatty acids in HL-deficient mice against 17.1% in littermates (p < 0.002), falling to 8.3% in HL/EL double knockouts (PMID 34197964). Body weight: the catalytic function, and not the bridging function, rescues the lean phenotype of hl-/- mice (PMID 25862097). None of these has a described human counterpart.

### Therapeutic proof of principle

Adenoviral human HL delivery into HL-deficient mice restored heparin-releasable enzyme on the endothelium and corrected the lipoprotein profile by day 8, with a 50 to 80% fall in total cholesterol, triglyceride, phospholipid, cholesteryl ester and HDL cholesterol (PMID 8609237). In the opposite direction, AAV8-delivered gain-of-function HL-E97G in APOE*3-Leiden.CETP mice cut total cholesterol exposure 63% versus control and 58% versus wild-type HL, with aortic root lesion area reduced 98% and 97%, and the effect persisted in Ldlr-/- mice, so it does not require the LDL receptor (PMID 40460236).

### Limitations

Three species differences explain why the knockout is mild, and all three are structural rather than regulatory.

1. **Mice have no functional CETP gene.** Mouse and rat carry sequences resembling 7 of the 16 human exons, with a deletion generating a nonsense codon in the exon-11-like sequence in both species and in no other (PMID 12798933). Without CETP, less triglyceride is delivered into HDL, so the substrate that HL normally acts on in human HDL is not generated.
2. **Mouse HL is largely free in plasma rather than proteoglycan-anchored.** Preheparin plasma HL activity is about 25-fold higher in adult mouse than adult rat, and the post-heparin rise is only 1- to 3-fold in mouse against roughly 100-fold in rat (PMID 3730415), confirmed across mouse, rat and rabbit by PMID 30745527. The determinant is the C-terminal sequence (PMID 12700335). The adenoviral study showed the contrast directly: 97% of newly synthesised human HL was heparin releasable, "unlike the mouse HL" (PMID 8609237).
3. **Lipase redundancy** at the hepatic binding sites, which is the original authors' own explanation (PMID 7852377).

The practical consequence is that the informative models are humanized: APOE*3-Leiden.CETP mice expressing human HL (PMID 35899625, PMID 40460236) and HL-transgenic rabbits (PMID 8078949). Review covering all of this: PMID 15284087.

### Applications

Lipoprotein kinetics and HDL remodelling, the dual catalytic plus ligand function of the enzyme, gene-environment interaction with dietary fat, enzyme replacement feasibility, and the mechanistic separation of triacylglycerol lipase from phospholipase A1 activity.

### Resources

MGI (informatics.jax.org/marker/MGI:96216), RGD (RGD:3009), ZFIN, Alliance of Genome Resources (alliancegenome.org/gene/HGNC:6619), IMSR for strain availability.

---

## Mechanistic model and interpretation

The disease is best understood as the simultaneous failure of four jobs performed by one protein at one location, followed by a single atherogenic consequence.

| Job of hepatic lipase | What its loss produces | Direct evidence |
|---|---|---|
| Triacylglycerol lipase on IDL | IDL to LDL conversion blocked, beta-VLDL accumulates, LDL large and TG-enriched | PMID 14505482, PMID 8485124, PMID 2297346 |
| Phospholipase A1 on HDL2 | alpha-2 and alpha-3 HDL particles lost, alpha-1 and pre-beta-1 raised, HDL-C rises with normal apoA-I | PMID 27573733 |
| Non-catalytic bridging for hepatic uptake | Remnant clearance impaired, IDL apoB-100 FCR stays 60% low even on treatment | PMID 9442022, PMID 16224048, PMID 17071916 |
| Cholesteryl ester supply to steroidogenic tissue | Blunted corticosterone response to ACTH, smaller litters, in mouse only | PMID 16368783, PMID 11906928 |

The clinical endpoint follows from the first and third of these. Retained beta-VLDL carries normal apoE3, binds the macrophage LDL receptor, and loads the cell with cholesteryl ester 13-fold, which is blocked 75% by anti-apoE and not at all by anti-apoB (PMID 8364012). The raised HDL cholesterol is a compositional artefact of the second job failing, and does not protect.

The second, and in this work the more surprising, half of the model concerns who gets ill. Three independent lines of evidence say the published cases are the extreme tail of a much larger genotype pool rather than the whole of it. LIPC carries no loss-of-function constraint in gnomAD. The two classic alleles predict 7,400 times more biallelic individuals than have been described. And homozygotes are not depleted from gnomAD, which removes the obvious alternative explanation that affected individuals are systematically absent from reference panels. The mouse supplies the mechanism that makes this coherent: the same genotype gives a lipid-only phenotype on chow and tissue pathology on a high-fat high-cholesterol diet (PMID 26423094), with the human analogue visible at the common promoter variant, where the triglyceride effect appears only above 30% of energy from fat (PMID 14608050). Clinical disease needs a severe allele combination plus an exposure.

```dot
digraph penetrance {
  rankdir=TB;
  "q = 0.00371 for the\ntwo classic alleles" -> "1 biallelic genotype\nper 72,532 people";
  "1 biallelic genotype\nper 72,532 people" -> "~112,000 predicted\nworldwide";
  "~112,000 predicted\nworldwide" -> "10 to 20 published cases\n(7,400-fold gap)";
  "10 to 20 published cases\n(7,400-fold gap)" -> "Hypothesis A:\nascertainment";
  "10 to 20 published cases\n(7,400-fold gap)" -> "Hypothesis B:\nlow penetrance";
  "Hypothesis A:\nascertainment" -> "Predicts homozygote\ndepletion in gnomAD";
  "Predicts homozygote\ndepletion in gnomAD" -> "Observed 17 vs 10.2 expected\np = 0.98 for depletion";
  "Observed 17 vs 10.2 expected\np = 0.98 for depletion" -> "Hypothesis A rejected";
  "Hypothesis B:\nlow penetrance" -> "Supported by LOEUF 1.115,\nno LoF constraint";
  "Hypothesis B:\nlow penetrance" -> "Needs severe allele\nplus dietary exposure";
}
```

---

## Evidence base

The literature behind each conclusion, with how it supports or complicates the claim.

| Paper | PMID | What it contributes | Relation to the model |
|---|---|---|---|
| Hegele et al., hepatic lipase deficiency clinical and molecular characteristics | [8485124](https://pubmed.ncbi.nlm.nih.gov/8485124/) | Index Ontario kindred, S267F plus T383M, beta-VLDL, impaired remnant clearance, normal liver LIPC mRNA, lovastatin response | Defines the phenotype and localises the lesion after transcription |
| Hegele et al., LDL triglyceride in S267F heterozygotes | [9714127](https://pubmed.ncbi.nlm.nih.gov/9714127/) | 11 carriers, only LDL-TG raised (P = 0.002) | Supported the recessive model; later revised by the larger carrier series |
| Jacob et al., heterozygous rare LIPC variants | [39518997](https://pubmed.ncbi.nlm.nih.gov/39518997/) | 46 carriers, total cholesterol, LDL-C and triglycerides significantly raised | Challenges the strict recessive label, supports semi-dominance |
| Zambon et al., hepatic lipase and TG-rich lipoproteins | [14505482](https://pubmed.ncbi.nlm.nih.gov/14505482/) | States the IDL-to-LDL block and the separate ligand function | Source of steps 3 and 5 of the causal chain |
| Ruel et al., fenofibrate in complete HL deficiency | [16224048](https://pubmed.ncbi.nlm.nih.gov/16224048/) | n = 2, cholesterol -49%, TG -82%, FCR +325/129/218%, IDL FCR still 60% low | Only quantified treatment data; shows fibrate action bypasses HL |
| Huff et al., beta-VLDL in HL deficiency | [8364012](https://pubmed.ncbi.nlm.nih.gov/8364012/) | CE 13-fold, ACAT 4-fold, 75% blocked by anti-apoE, nil by anti-apoB | Supplies the atherogenic step and separates the disease from type III |
| Tani et al., HDL subpopulations | [27573733](https://pubmed.ncbi.nlm.nih.gov/27573733/) | 6 homozygotes, alpha-2/alpha-3 down, alpha-1/alpha-4/pre-beta-1 up | Reframes "high HDL" as a remodelling failure |
| Cohen, Vega and Grundy | [10431662](https://pubmed.ncbi.nlm.nih.gov/10431662/) | Composite profile statement | Independent confirmation of the biochemical phenotype |
| Isaacs et al., -514C>T meta-analysis | [15292318](https://pubmed.ncbi.nlm.nih.gov/15292318/) | 25 studies, >24,000 people, stepwise allele-dose on HL activity and HDL-C | Establishes the quantitative-trait behaviour of the locus |
| Lagos et al., -514C>T function in Mexicans | [32617858](https://pubmed.ncbi.nlm.nih.gov/32617858/) | Promoter activity down 90% in HepG2, HDL-C up, indirect T2D protection | Mechanism for the modifier, and shows partial loss can be beneficial |
| Tai et al., dietary fat interaction | [14608050](https://pubmed.ncbi.nlm.nih.gov/14608050/) | n = 2,170, TT 45% higher TG in the top fat tertile (P < 0.01) | Human counterpart of the mouse diet experiment |
| Feitosa et al., conditional linkage | [16114813](https://pubmed.ncbi.nlm.nih.gov/16114813/) | LOD at LIPC barely reduced by conditioning on -514C>T | Additional functional variation at the locus |
| Dijk et al., LIPC-E97G gain of function | [35899625](https://pubmed.ncbi.nlm.nih.gov/35899625/) | Dominant allele, combined hypocholesterolemia, raised lyso-PL/PL ratio | Defines the opposite pole of the allelic series |
| Jin et al., AAV8 HL-E97G in mice | [40460236](https://pubmed.ncbi.nlm.nih.gov/40460236/) | Cholesterol -63%, lesion -98%, works without LDLR | Shows AAV-delivered LIPC produces functioning endothelial enzyme |
| Applebaum-Bowden et al., adenoviral HL | [8609237](https://pubmed.ncbi.nlm.nih.gov/8609237/) | 97% heparin-releasable, lipids -50 to -80% by day 8 | Enzyme replacement proof of principle, never translated |
| Dichek et al., HL transgenics and HL-CAT | [9442022](https://pubmed.ncbi.nlm.nih.gov/9442022/) | +25 and +50-fold activity, cholesterol -80 and -85%; inactive HL still lowers cholesterol | Proves the catalysis-independent bridging function in vivo |
| Freeman et al., lipolytic and ligand functions in Ldlr-/- | [17071916](https://pubmed.ncbi.nlm.nih.gov/17071916/) | Both functions protect against atherosclerosis | Independent support for step 5 |
| Homanics et al., Lipc knockout | [7852377](https://pubmed.ncbi.nlm.nih.gov/7852377/) | Cholesterol +30%, TG unchanged, normal chylomicron clearance | Sets the limit on what the mouse model can show |
| Mezdour et al., HL/apoE double knockout | [9153204](https://pubmed.ncbi.nlm.nih.gov/9153204/) | Cholesterol to 184% yet plaque area down 73% | The background-dependent reversal, first direction |
| Nong et al., HL/LDLR double knockout | [16384559](https://pubmed.ncbi.nlm.nih.gov/16384559/) | Lesions two-fold larger at 1 year; single knockout lesion-free | The reversal, second direction |
| Karackattu et al., SR-BI/apoE/HL triple | [16397139](https://pubmed.ncbi.nlm.nih.gov/16397139/) | Lifespan 63.0 against 46.0 days | Third genetic background, again protective |
| Andrés-Blasco et al., diet challenge | [26423094](https://pubmed.ncbi.nlm.nih.gov/26423094/) | Chow: lipids only. High-fat: steatosis, inflammation, MCP1, Th17 | The gene-environment lever and the only immune data |
| Holmes, Vandeberg and Cox, comparative genomics | [22408368](https://pubmed.ncbi.nlm.nih.gov/22408368/) | 9 exons conserved, 58-97% identity, three domains, dual function | Basis for the domain model and the ortholog table |
| Balanescu et al., pediatric LIPC pancreatitis | [35204909](https://pubmed.ncbi.nlm.nih.gov/35204909/) | Exon 1 deletion, youngest case, "inconstant phenotype" | Widens the phenotype and states the ascertainment problem |
| Di Filippo et al., incidental pediatric hyperTG | [28951076](https://pubmed.ncbi.nlm.nih.gov/28951076/) | LIPC frameshift found on a TG gene panel | Shows how LIPC variants actually reach attention now |
| Vitali et al., lipase activities under evinacumab | [41831525](https://pubmed.ncbi.nlm.nih.gov/41831525/) | Neither HL nor EL activity changes | Rules out ANGPTL3 inhibition as a mechanism here |

Negative database results, each from a direct query rather than an absence of search: no ClinicalTrials.gov study with this condition; no DrugBank entry for P11150; no FDA or EMA orphan designation; no PDB entry for hepatic lipase or endothelial lipase from any species; no IMPC phenotype for Lipc; no OMIA phene outside cattle; no Orphanet prevalence record; no quality of life, survival, single-cell, spatial, CRISPR screen, proteomic or metabolomic dataset for this disease.

---

## Supported and refuted conclusions

**Supported.**

1. <i class="fa-solid fa-circle-check"></i> LIPC is the causal gene for MONDO:0013533 / OMIM:614025, and the disease is the loss of both the triacylglycerol lipase and the phospholipase A1 activity of hepatic lipase at the hepatic sinusoidal endothelial surface.
2. <i class="fa-solid fa-circle-check"></i> The mechanism runs from enzyme loss to failure of two conversion steps (IDL to LDL, HDL2 to HDL3), to accumulation of apoE3-containing beta-VLDL, to apoE-mediated macrophage cholesteryl ester loading and foam cell formation, to premature coronary atherosclerosis. Each link has direct experimental support.
3. <i class="fa-solid fa-circle-check"></i> Penetrance for the clinical syndrome is markedly incomplete. Allele frequencies predict about 7,400 times more biallelic individuals than have been reported, with no depletion of homozygotes from gnomAD, gnomAD contains 17 T383M and 3 S267F homozygotes, LIPC is unconstrained for loss of function, and ClinVar has moved both classic alleles to conflicting classifications.
4. <i class="fa-solid fa-circle-check"></i> T383M is a Finnish founder allele with a 6.9-fold enrichment over non-Finnish Europeans, predicting about 1,479 Finnish homozygotes against no Finnish patient series.
5. <i class="fa-solid fa-circle-check"></i> The gene behaves as a quantitative trait with Mendelian extremes: heterozygotes have significantly raised total cholesterol, LDL-C and triglycerides, and a dominant gain-of-function allele produces the opposite disease.
6. <i class="fa-solid fa-circle-check"></i> Dietary fat load is the gene-environment lever, demonstrated in the mouse knockout and mirrored at the common promoter variant in humans.
7. <i class="fa-solid fa-circle-check"></i> The disease has no approved therapy, no orphan designation, no interventional trial and no gene therapy programme, and the entire human treatment evidence is four reports with two quantified patients.
8. <i class="fa-solid fa-circle-check"></i> Hepatic lipase has a catalysis-independent bridging function, proven in vivo by a catalytically inactive enzyme that still lowered plasma cholesterol in apoE-/- mice (PMID 9442022). A LIPC null loses both functions.
9. <i class="fa-solid fa-circle-check"></i> No experimental structure of hepatic lipase exists from any species, so all domain-level statements about the protein are homology inference from lipoprotein lipase and pancreatic lipase.

**Refuted or corrected.**

1. <i class="fa-solid fa-circle-xmark"></i> "Autosomal recessive" as a complete description of the inheritance. It understates the heterozygote phenotype and ignores the dominant gain-of-function allele.
2. <i class="fa-solid fa-circle-xmark"></i> "Elevated HDL cholesterol" as a description of the HDL abnormality. The defect is a failure of alpha-2 and alpha-3 particle formation with normal apoA-I, a compositional abnormality that happens to raise the cholesterol measurement.
3. <i class="fa-solid fa-circle-xmark"></i> The assumption that HL-deficient beta-VLDL behaves like type III beta-VLDL. The HL-deficient particle raises macrophage cholesteryl ester 13-fold versus under 1.5-fold for apoE2/E2 particles, because apoE3 binds the receptor and apoE2 does not.
4. <i class="fa-solid fa-circle-xmark"></i> Ascertainment bias in population reference panels as the explanation for the predicted-to-observed gap. Homozygotes are not depleted from gnomAD (p = 0.98 for depletion across three alleles), so the missing patients were never removed from the panel.
5. <i class="fa-solid fa-circle-xmark"></i> The Lipc knockout mouse as a model of the human disease. It reproduces 2 of 6 human features, has normal triglycerides and normal chylomicron clearance, and its atherosclerosis effect reverses sign between apoE-deficient and LDLR-deficient backgrounds.
6. <i class="fa-solid fa-circle-xmark"></i> An earlier figure in this work of a 9,000-fold excess and one biallelic genotype per 58,064 people, which came from rounded allele frequencies. Recomputed from raw allele counts the values are 7,400-fold and one per 72,532.

**Explicitly not found, after direct database queries.** Any interventional or observational trial listing hepatic lipase deficiency as the studied condition; any human gene therapy programme for LIPC; any FDA or EMA approved therapy or orphan designation; any DrugBank entry listing LIPC as a drug target; any experimental structure of hepatic lipase or endothelial lipase from any species; any IMPC phenotype data for Lipc; any naturally occurring hepatic lipase deficiency in a non-human species; any published prevalence or incidence figure; any quality of life or survival data; any single-cell, spatial, CRISPR screen, proteomic or metabolomic dataset specific to this disease.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The clinical evidence base is two or three patients deep for every phenotype frequency, and four reports deep for treatment. Every HPO frequency for OMIM:614025 traces to two case reports.

<i class="fa-solid fa-triangle-exclamation"></i> OMIM's clinical synopsis could not be read directly because omim.org is behind a bot challenge in this environment, so the synopsis content reported here is the machine-readable HPOA derivative plus a search-derived rendering flagged as unverified. The cattle OMIA reference (PMID 42007389) could not be retrieved through the available PubMed index. Several PMIDs cited for context (the atorvastatin letter PMID 10208500, the first description PMID 6961921) have no PubMed abstract, so no verbatim quote can be given for them.

<i class="fa-solid fa-triangle-exclamation"></i> The penetrance argument rests on gnomAD allele frequencies and a Hardy-Weinberg assumption. Population substructure and the possibility that some gnomAD homozygotes are undiagnosed patients both soften it, though neither comes close to closing a 7,400-fold gap, and the absence of homozygote depletion argues against ascertainment removing affected people from the panel. The test has limited power for R186H, where the expected homozygote count is 0.011.

<i class="fa-solid fa-triangle-exclamation"></i> No lipid or outcome data are linked to the gnomAD homozygotes, so the penetrance claim remains inference about a population rather than measurement of individuals.

<i class="fa-solid fa-triangle-exclamation"></i> No CHEBI term exists for apolipoprotein B-100 and no HP term for tuboeruptive xanthoma, so both are left unmapped rather than guessed. No LOINC or VBO identifiers are given because none was looked up in this work.

<i class="fa-solid fa-triangle-exclamation"></i> All structural statements are homology inference. The lid, the C-terminal heparin-binding tail and the dimer interface are the parts most likely to be wrong, and they are the parts that matter for variant interpretation.

---

## Proposed follow-up experiments and actions

1. <i class="fa-solid fa-dna"></i> **Measure the penetrance instead of inferring it.** Identify the biallelic T383M and S267F individuals in UK Biobank, All of Us and FinnGen, and pull their lipid panels, post-heparin lipase results where available, and incident coronary and pancreatitis outcomes. FinnGen is the decisive resource, because the Finnish T383M frequency of 1.6% predicts roughly one homozygote per 3,787 participants. This converts the central claim of this report from a population-genetic argument into a measured penetrance estimate with a confidence interval.
2. <i class="fa-solid fa-vial"></i> **Complete the dose-response across the allelic series.** Apply the NMR lipoprotein and lipidomic platform used on the LIPC-E97G family (PMID 35899625) to deficiency patients and to T383M homozygotes. The prediction is a mirror image: a decreased plasma lysophospholipid/phospholipid ratio where the gain-of-function carriers show an increase. A positive result would give a functional biomarker that does not require a post-heparin heparin infusion.
3. <i class="fa-solid fa-pills"></i> **Test APOC3 knockdown on a LIPC-null background in mouse.** ApoC-III inhibits both lipoprotein lipase and hepatic lipase and impedes non-lipolytic hepatic uptake, so it is the one modern mechanism that does not depend on the missing enzyme. Olezarsen or an equivalent ASO in Lipc-/- and Lipc-/-Ldlr-/- mice, with remnant cholesterol and aortic lesion area as endpoints, would say whether the class is worth a compassionate-use case in a patient.
4. <i class="fa-solid fa-flask"></i> **Settle the structure.** Hepatic lipase is now the only one of the three vascular lipases with no experimental structure, and the LPL-GPIHBP1 structures show that the segments carrying HL's heparin-binding sites are exactly where the template fails. A cryo-EM or crystal structure of the HL homodimer would make variant interpretation possible for the 13 LIPC variants currently classified as uncertain significance in ClinVar.
5. <i class="fa-solid fa-magnifying-glass"></i> **Reclassify the alleles.** With ClinVar carrying both classic alleles as conflicting and all four pathogenic records at 0-star review status, a ClinGen variant curation expert panel pass over LIPC using the population data in this report would either retire the pathogenic calls or attach an explicit reduced-penetrance qualifier. Either outcome is more useful to a diagnostic laboratory than the current state.
6. <i class="fa-solid fa-chart-column"></i> **Phenotype the humanized model properly.** APOE*3-Leiden.CETP mice crossed onto Lipc-/-, fed chow and a Western diet, would test whether adding CETP and human-like lipoprotein metabolism to the knockout recovers the triglyceride and beta-VLDL features that the plain mouse knockout lacks. That is the experiment that would tell us whether the 2-of-6 concordance is a species artefact or a real difference in what the enzyme does.


## Artifacts

- [OpenScientist final report](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Hepatic_Lipase_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 70 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 70 |
| On topic | 62 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:39518997`: "hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the control"
  - closest text in source: "Thus, hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the controls"
- `PMID:39518997`: "hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the control"
  - closest text in source: "Thus, hepatic lipase deficiency may not necessarily be a recessive condition, but perhaps semi-dominant since individuals with one variant are phenotypically distinct from the controls"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 18 |
| Terms whose name was checked | 75 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013533` (4 mentions) - the report calls it "hyperlipidemia due to hepatic triglyceride lipase deficiency", "MONDO"; MONDO calls it **hyperlipidemia due to hepatic triglyceride lipase deficiency**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0012184` (3 mentions) - the report calls it "Elevated circulating high-density lipoprotein cholesterol concentration"; HP calls it **Elevated circulating HDL-C concentration**, and lists "Elevated high-density lipoprotein cholesterol concentration" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0013533` - called "hyperlipidemia due to hepatic triglyceride lipase deficiency", "MONDO"
- `HGNC:6619` - called "LIPC", "A biallelic loss-of-function variant in **LIPC"
- `ORPHA:140905` - called "Orphanet", "validation date 2016-11-09"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614025` (7 mentions)
- `ORPHA:140905` (4 mentions), reported as "Orphanet", "validation date 2016-11-09"
- `NC_000015.10:58` (2 mentions)
- `MGI:96216` (3 mentions)
- `GRCm39:70` (1 mention)
- `RGD:3009` (3 mentions)
- `GRCr8:80` (1 mention)
- `NC_051834.1:23` (1 mention)
- `OMIA:003023` (2 mentions)
- `NC_037337.1:51` (1 mention)
- `OMIA:001210` (1 mention)
- `MGI:1857182` (1 mention)
- `MGI:4842836` (1 mention)
- `MGI:4842669` (1 mention)
- `MGI:5750884` (1 mention)
- `MGI:3510809` (1 mention)
- `MGI:3620047` (1 mention)
- `MGI:5750868` (1 mention)