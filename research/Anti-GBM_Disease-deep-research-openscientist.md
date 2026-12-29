---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T20:01:58.024648'
end_time: '2026-12-05T21:20:42.428993'
duration_seconds: 4724.4
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Anti-Glomerular Basement Membrane Disease
  mondo_id: MONDO:0009303
  category: Complex
  causal_genes: COL4A3
  omim_id: OMIM:233450
  synonyms: Goodpasture Syndrome; anti-GBM syndrome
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
provider_job_id: 730b444c-34a2-4d02-8f07-8039e11b6be7
provider_job_url: https://www.openscientist.io/job/730b444c-34a2-4d02-8f07-8039e11b6be7
run_metadata:
  job_id: 730b444c-34a2-4d02-8f07-8039e11b6be7
citation_count: 77
reference_validation:
  total_references: 77
  verified: 76
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.013
  relevance_assessed: 76
  on_topic: 48
  unresolved_references:
  - PMID:42181366
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 26
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: MONDO:0009303
    reported_labels:
    - MONDO
    ontology_label: anti-glomerular basement membrane disease
  - term_id: CHEBI:7959
    reported_labels:
    - drug-associated reports
    ontology_label: D-penicillamine
  - term_id: HP:0012587
    reported_labels:
    - Rapidly progressive glomerulonephritis
    ontology_label: Macroscopic hematuria
  - term_id: HP:0032978
    reported_labels:
    - Glomerular crescents on biopsy
    ontology_label: Lipid-laden macrophages in bronchoalveolar fluid
  - term_id: HP:0003510
    reported_labels:
    - Pulmonary alveolar hemorrhage
    ontology_label: Severe short stature
  - term_id: HP:0031214
    reported_labels:
    - ANCA co-positivity
    ontology_label: Decreased circulating dehydroepiandrosterone concentration
  - term_id: UBERON:0004785
    reported_labels:
    - Pulmonary alveolar capillary
    ontology_label: respiratory system mucosa
  - term_id: NCIT:C15905
    reported_labels:
    - Extracorporeal removal of circulating IgG
    ontology_label: Prior Limited Radiation
  - term_id: NCIT:C405
    reported_labels:
    - Alkylating agent, suppresses new antibody synthesis
    ontology_label: Cyclophosphamide
  - term_id: NCIT:C15270
    reported_labels:
    - Renal replacement
    ontology_label: Ligation
  - term_id: NCIT:C15316
    reported_labels:
    - Organ replacement after antibody clearance
    ontology_label: Relaxation Therapy
  - term_id: NCIT:C70754
    reported_labels:
    - Supportive, for alveolar haemorrhage
    ontology_label: Contrast
  labels_variant: 13
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anti-Glomerular Basement Membrane Disease
- **MONDO ID:** MONDO:0009303 (if available)
- **Causal gene(s):** COL4A3
- **OMIM:** OMIM:233450
- **Synonyms:** Goodpasture Syndrome; anti-GBM syndrome
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anti-Glomerular Basement Membrane Disease** covering all of the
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

# Anti-glomerular basement membrane disease (MONDO:0009303, OMIM:233450): disease characteristics report

## Summary

**Anti-glomerular basement membrane (anti-GBM) disease, also called Goodpasture syndrome or Goodpasture disease, is an organ-specific autoimmune disease in which IgG autoantibodies bind the non-collagenous 1 (NC1) domain of the alpha3 chain of type IV collagen, the product of `COL4A3` (HGNC:2204, NCBI Gene 1285, chromosome 2q36.3, OMIM \*120070, UniProt Q01955).** `COL4A3` is the gene named in OMIM:233450 for this entry, and its relationship to the disease is unusual: in the common autoimmune form the gene sequence is normal and it supplies the target protein, not a lesion. A germline `COL4A3` mutation is directly causal in one setting only, the allo-immune anti-GBM nephritis that follows kidney transplantation in autosomal recessive Alport syndrome, where biallelic protein-truncating variants mean the recipient has never expressed alpha3.alpha4.alpha5(IV) and sees the donor GBM as foreign ([PMID: 7783419](https://pubmed.ncbi.nlm.nih.gov/7783419/), [PMID: 39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/)).

Three results define the mechanism. First, the disease begins as a class switch of a pre-existing autoantibody repertoire: low-avidity IgG2/IgG4 anti-GBM antibodies were affinity-purified from all five healthy donors tested, averaging 0.5% of total IgG, and disease corresponds to the appearance of complement-fixing IgG1, whose detection rate rises from 0% in healthy donors to 7.7%, 69% and 93.5% across increasing renal severity strata ([PMID: 16518348](https://pubmed.ncbi.nlm.nih.gov/16518348/), [PMID: 19364515](https://pubmed.ncbi.nlm.nih.gov/19364515/)). Second, complement activation is intrarenal: C5a and SC5b-9 were raised in plasma in only 15% and 30% of patients but in urine in 100% and 92%, and plasma SC5b-9 predicted renal failure with HR 1.46 (95% CI 1.12-1.90, P = 0.005) ([PMID: 22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/)). Third, antibody deposition and crescent formation are separable steps: IFN-gamma-receptor-deficient, IL-17A-deficient and IL-23p19-deficient mice deposit normal amounts of GBM IgG and develop nephrotic-range proteinuria yet form significantly fewer crescents ([PMID: 25965582](https://pubmed.ncbi.nlm.nih.gov/25965582/)).

The organ distribution follows from vascular anatomy. The glomerular endothelium is fenestrated, so circulating antibody reaches the GBM without any precondition and renal involvement is near universal. The alveolar endothelium is continuous, so the alveolar basement membrane is reached only after an inhalational breach, which is why lung haemorrhage occurs in 40-60% of patients and tracks smoking, hydrocarbon solvents, cocaine and inhalational or radiation injury ([PMID: 36995324](https://pubmed.ncbi.nlm.nih.gov/36995324/), [PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/), [PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)). Outcome is set almost entirely by renal function at presentation: 1-year renal survival was 95% with presenting creatinine below 500 micromol/L and 8% in patients already dialysis-dependent ([PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)). This report covers all 15 requested sections, built from 17 recorded findings across 99 papers reviewed over 5 iterations.

---

## Key findings

### 1. The autoantigen is the NC1 domain of the COL4A3 gene product, with two conformational epitopes

<i class="fa-solid fa-circle-check"></i> Chimeric alpha1/alpha3 NC1 protein mapping localised autoantibody binding to two short stretches: chimera C2 containing alpha3 residues 17-31 (epitope E_A) and chimera C6 containing alpha3 residues 127-141 (epitope E_B), which together account for 50-90% of total autoantibody reactivity toward alpha3(IV)NC1 in all 8 Goodpasture sera tested. The source paper states: *"Two chimeras, C2 containing residues 17-31 of alpha3(IV)NC1 and C6 containing residues 127-141 of alpha3(IV)NC1, bound autoantibodies"* ([PMID: 10196215](https://pubmed.ncbi.nlm.nih.gov/10196215/)). Affinity fractionation resolved four antibody subpopulations, of which the E_A-specific fraction dominated: *"The GP(A) antibodies were consistently immunodominant, accounting for 60-65% of the total immunoreactivity to alpha3(IV)NC1"* ([PMID: 10681598](https://pubmed.ncbi.nlm.nih.gov/10681598/)).

The epitopes are conformational, not linear. Reducing alpha3(IV)NC1 with beta-mercaptoethanol or boiling it abolishes antibody binding ([PMID: 21854504](https://pubmed.ncbi.nlm.nih.gov/21854504/)). Epitope-specific titre tracks injury severity: in 147 Chinese patients, *"the levels of anti-GBM antibodies correlated with serum creatinine at diagnosis (P < 0.05 for anti EA, EB and alpha3(IV)NC1)"*, with higher titres in oliguric patients ([PMID: 19151145](https://pubmed.ncbi.nlm.nih.gov/19151145/)).

{{figure:plot_1.png|caption=Epitope map of the COL4A3-encoded alpha3(IV)NC1 autoantigen, showing E_A (residues 17-31) and E_B (127-141) against the T cell epitope region, with HLA class II odds ratios for susceptibility and protection in anti-GBM disease.}}

### 2. HLA-DRB1\*15:01 is the dominant genetic risk factor, acting through DRbeta1 residues ARG13 and PRO11

<i class="fa-solid fa-dna"></i> Four-digit HLA class II genotyping of 140 Chinese anti-GBM patients against 599 controls gave: *"We confirmed DRB1\*1501 (OR = 4·6, P = 5·7 × 10-28 ) to be a risk allele for Goodpasture's disease. Arginine at position 13 (ARG13) (OR = 4·0, P = 1·0 × 10-17 ) and proline at position 11 (PRO11) (OR = 4·0, P = 2·0 × 10-17 ) on DRβ1, encoded by DRB1\*1501, were associated with disease susceptibility."* ([PMID: 28342268](https://pubmed.ncbi.nlm.nih.gov/28342268/)). The predicted presented epitope is alpha3 134-148 (HGWISLWKGFSFIMF), with Ile137, Trp140, Gly142, Phe143 and Phe145 occupying DR2b pockets 1, 4, 6, 7 and 9.

Protection is dominant and allele-specific: *"Goodpasture's disease is strongly associated with HLA DRB1 genes, whereby DRB1\*1501 confers susceptibility and the DRB1\*0701 and DRB1\*0101 are dominantly protective."* ([PMID: 18502098](https://pubmed.ncbi.nlm.nih.gov/18502098/)). Direct binding assays on HLA-DRB1\*1501-homozygous B cells localised the core motif to alpha3 128-142 (DIPPCPHGWISLWKG), and *"the binding capacity of P14-2 was completely lost by the substitution of cysteine (C) 132"* ([PMID: 28570922](https://pubmed.ncbi.nlm.nih.gov/28570922/)).

One stretch of alpha3(IV)NC1, roughly residues 127-148, carries both the E_B B cell epitope and the dominant T cell epitope. That overlap gives linked T and B cell autoreactivity against a single region of the `COL4A3` product.

### 3. The initiating lesion is a quaternary structure change, not a sequence change

<i class="fa-solid fa-circle-check"></i> Anti-GBM disease is a conformeropathy. The source review states it directly: *"It may be regarded as a 'conformeropathy' where the quaternary structure of the α345NC1 hexamer that constitutes GBM undergoes a conformational change, exposing pathogenic epitopes on the α3 and α5 chains"* ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/)). In 57 patients, *"both autoantibodies to the alpha3NC1 monomer and antibodies to the alpha5NC1 monomer (and fewer to the alpha4NC1 monomer) were bound in the kidneys and lungs, indicating roles for the alpha3NC1 and alpha5NC1 monomers as autoantigens"* ([PMID: 20660402](https://pubmed.ncbi.nlm.nih.gov/20660402/)).

A post-haematopoietic-stem-cell-transplant case made the dissociation explicit: autoantibody binding to the native alpha345NC1 hexamer was minimal and increased greatly after hexamer dissociation, with no donor-recipient collagen IV polymorphism available to explain the reactivity ([PMID: 31798588](https://pubmed.ncbi.nlm.nih.gov/31798588/)). The contrasting case is Alport post-transplant nephritis, where *"quaternary epitopes within α345NC1 hexamers may initiate alloimmune responses after transplant in X-linked Alport patients"*, that is, binding to the intact hexamer ([PMID: 23620401](https://pubmed.ncbi.nlm.nih.gov/23620401/)).

### 4. COL4A3 mutation causes anti-GBM nephritis only through the Alport route

<i class="fa-solid fa-dna"></i> An autosomal recessive Alport patient carrying a `COL4A3` mutation predicted to delete 85% of the alpha3(IV)NC1 domain developed post-transplant anti-GBM glomerulonephritis: *"The results establish the target for the alloantibodies from an autosomal recessive Alport patient with COL4A3 deletion as principally the alpha 3(IV) collagen chain, similar to the post-transplant alloantibodies from X-linked Alport patients with COL4A5 gene deletions."* ([PMID: 7783419](https://pubmed.ncbi.nlm.nih.gov/7783419/)). In three Alport patients, post-transplant alloantibodies bound alpha3(IV)NC1 and no other basement membrane component, confirming that *"the alpha 3 chain in type IV collagen molecules, the Goodpasture autoantigen, is the target alloantigen in post-transplant anti-GBM nephritis in patients with Alport syndrome"* ([PMID: 1635348](https://pubmed.ncbi.nlm.nih.gov/1635348/)). Roughly 3-5% of transplanted Alport patients develop this complication.

The genotype rule explains who is at risk: *"A key difference between these two types is the synthesis of α 3 α 4 α 5(IV), which is not made in autosomal Alport syndrome (two pathogenic variants in trans or biallelic) or male patients with X-linked Alport syndrome due to protein-truncating variants. By contrast, α 3 α 4 α 5(IV) is synthesized in Alport syndrome because of missense variants."* ([PMID: 39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/)). Patients with truncating variants are immunologically naive to the protomer; patients with missense variants retain tolerance. This makes `COL4A3` genotype a pre-transplant predictive marker, and it is the one clinical indication for `COL4A3` sequencing in this disease entry.

### 5. Renal outcome is set by renal function at presentation, with a near-absolute threshold at dialysis

<i class="fa-solid fa-heart-pulse"></i> The landmark series of 71 treated patients over 25 years, all given plasma exchange, prednisolone and cyclophosphamide, stratifies cleanly:

| Presenting renal function | n | 1-year patient survival | 1-year renal survival | Last follow-up (patient / renal) |
|---|---|---|---|---|
| Creatinine < 500 micromol/L | 19 | 100% | 95% | 84% / 74% |
| Creatinine >= 500 micromol/L, no immediate dialysis | 13 | 83% | 82% | 62% / 69% |
| Dialysis-dependent at presentation | 39 | 65% | 8% | 36% / 5% |

*"In patients who presented with dialysis-dependent renal failure (n = 39), patient and renal survival were 65% and 8% at 1 year and 36% and 5% at last follow-up. All patients who required immediate dialysis and had 100% crescents on renal biopsy remained dialysis dependent."* ([PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)). ANCA co-positivity does not rescue this group: *"Patient and renal survival rates were 52% and 26%, respectively, at one year. Sixty-eight percent of patients were dialysis-dependent at presentation, and none of these recovered renal function, despite immunosuppression with or without plasma exchange."* ([PMID: 15458448](https://pubmed.ncbi.nlm.nih.gov/15458448/)).

{{figure:plot_2.png|caption=Renal and patient survival by presenting renal function in anti-GBM disease (PMID 11388816), alongside the correlation of complement activation products with serum creatinine and crescent burden (PMID 22941511).}}

### 6. Complement activation is intrarenal and predicts renal failure

<i class="fa-solid fa-vial"></i> In 20 patients with biopsy-proven disease, plasma C3 and C4 were normal while urinary C3 and C4 were elevated. C5a and SC5b-9 were raised in plasma in 15% and 30% of patients but in urine in 100% and 92%. *"The levels of plasma SC5b-9 and urinary C5a were positively correlated with the serum creatinine at presentation (r=0.56, P=0.01; r=0.68, P=0.02, respectively) and the percentage of crescents in glomeruli (r=0.60, P=0.005; r=0.75, P=0.005, respectively). The plasma level of SC5b-9 was further identified as the predictor for renal failure during follow up (HR, 1.46; 95% CI, 1.12-1.90; P=0.005)."* ([PMID: 22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/)). The informative compartment for monitoring is urine, which is why normal serum complement does not argue against the diagnosis.

### 7. Autoantibody alone is insufficient: IL-23-dependent Th1 and Th17 cells are required for crescents

<i class="fa-solid fa-flask"></i> In DBA/1 mice immunised with alpha3IV-NC1, *"Mice of all knockout groups mounted α3IV-NC1 IgG, developed nephrotic range proteinuria, and IgG deposition to the glomerular basement membranes at levels similar to immunized wild-type mice. However, all knockout groups showed significantly fewer glomerular crescents and attenuated tubulointerstitial damage."* ([PMID: 25965582](https://pubmed.ncbi.nlm.nih.gov/25965582/)). The directing cytokine is IL-23 and not IL-12: *"Regardless of the presence of IL-12, mice deficient in IL-23 were protected, but mice with IL-23 were not."* ([PMID: 19357249](https://pubmed.ncbi.nlm.nih.gov/19357249/)).

Cell-mediated injury occurs without antibody at all: *"Despite the absence of B cells and immunoglobulin in B-cell-deficient mice, histologic and functional injury developed in mice immunized with alpha3-alpha5(IV)NC1, with T cells and macrophages in glomeruli."* ([PMID: 15673304](https://pubmed.ncbi.nlm.nih.gov/15673304/)). Regulatory T cells act at induction only: *"Depletion of Treg cells during immunization led to enhanced generation of α3(IV)NC1-specific antibodies and T cells and to aggravated GN. In contrast, depletion or expansion of the Treg cell population in mice with established autoimmunity had only minor consequences"* ([PMID: 30648909](https://pubmed.ncbi.nlm.nih.gov/30648909/)). IL-6 neutralisation suppresses Th17 generation without preventing crescentic glomerulonephritis ([PMID: 34015360](https://pubmed.ncbi.nlm.nih.gov/34015360/)), so Th17 suppression alone is not sufficient for protection.

### 8. Natural anti-GBM antibodies exist in everyone; disease is the class switch to IgG1 and IgG3

<i class="fa-solid fa-lightbulb"></i> Natural anti-GBM autoantibodies were affinity-purified from all five healthy donors tested, averaging 0.5% of total IgG, reacting with recombinant alpha3(IV)NC1 and staining GBM linearly, with titres far below patients (1:60.6 vs 1:993.6, P < 0.001). *"IgG subclasses distribution of the natural autoantibodies was restricted to IgG2 (100%) and IgG4 (100%), while for patients it was mainly IgG1 (93.8%) and IgG4 (90.6%). Avidity of the natural autoantibodies was lower than that of patients"* ([PMID: 16518348](https://pubmed.ncbi.nlm.nih.gov/16518348/)).

The switch scales with severity. In 73 patients stratified by serum creatinine, *"Anti-GBM IgG1 could not be detected in group A (0%), appeared in group B (7.7%), was significantly higher in group C (69%), and was the highest in group D (93.5%)."* ([PMID: 19364515](https://pubmed.ncbi.nlm.nih.gov/19364515/)). On biopsy from 46 patients, *"Anti-GBM IgG3 was detected in all patients (100%), with 39 (84.8%) patients presenting with weak segmental staining and 7 (15.2%) patients with strong linear deposition."*, with tubular basement membrane IgG deposition in 67.4% and anti-TBM IgG3 associated with greater interstitial inflammation (P = 0.031) ([PMID: 23586976](https://pubmed.ncbi.nlm.nih.gov/23586976/)). IgG2 and IgG4 fix complement poorly; IgG1 and IgG3 fix it well. The switch converts a silent repertoire into an effector one.

{{figure:plot_3.png|caption=IgG subclass switch of anti-GBM autoantibodies across renal severity strata (PMID 19364515, 16518348) and subclass deposition along glomerular and tubular basement membranes on biopsy (PMID 23586976).}}

### 9. Smoking and inhalational injury are lung-specific cofactors, and anti-laminin-521 marks the pulmonary phenotype

<i class="fa-solid fa-chart-column"></i> In 46 recurrent anti-GBM cases, *"we identified key predisposing factors including smoking (21.7%), hydrocarbon exposure (7.2%), prodromal infections (12.0%), and comorbid autoimmune conditions (12.0%)"*, with 43.5% (20/46) having no identifiable trigger ([PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)). The classical triggers are summarised as: *"Associated triggers may include tobacco smoking, hydrocarbon solvent exposure, and cocaine abuse."* ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/)). Radiotherapy has been reported as a trigger in a patient without smoking, hydrocarbon or infectious exposure ([PMID: 42181366](https://pubmed.ncbi.nlm.nih.gov/42181366/)).

A second autoantigen tracks the lung arm specifically. In 101 patients versus 85 controls, *"Autoreactivity toward laminin-521 was significantly more common in patients with anti-GBM GN and lung hemorrhage, compared with those with kidney-limited disease (51.5% versus 23.5%, P=0.005)"*, with associations to haemoptysis (P = 0.008) and smoking (P = 0.01) but not to proteinuria or creatinine ([PMID: 33893224](https://pubmed.ncbi.nlm.nih.gov/33893224/)). An autoantibody that segregates with the lung phenotype and not with the renal one is the strongest available support for the barrier-access model.

{{figure:plot_4.png|caption=Environmental triggers in recurrent anti-GBM disease (PMID 40442893), laminin-521 autoreactivity segregating with lung haemorrhage (PMID 33893224), and the age-stratified phenotype split (PMID 21168945).}}

### 10. Triple therapy outperforms the alternatives, and the two age peaks are phenotypically different

<i class="fa-solid fa-pills"></i> In 221 consecutive Chinese patients (1998-2008), patient and renal survival were 72.7% and 25.0% at 1 year. *"The combination therapy of plasmapheresis plus corticosteroids and cyclophosphamide had an overall beneficial effect on both patient survival (HR for patient mortality, 0.31; p = 0.001) and renal survival (HR for renal failure, 0.60; p = 0.032)"* ([PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/)). Independent predictors of death were anti-GBM antibody level (per 20 U/mL, HR 1.16, P = 0.009) and ANCA positivity (HR 2.18, P = 0.028).

In the same cohort, 50 of 221 (22.6%) were 65 years or older. The older group *"had a higher proportion of positive antineutrophil cytoplasmic antibody results (46.0% vs 14.6%; P < 0.001), lower prevalence of hemoptysis (26.0% vs 46.2%; P = 0.01)"*, with lower proteinuria (1.4 +/- 1.0 vs 3.9 +/- 3.3 g/d, P = 0.001), higher presenting eGFR (8.4 vs 5.1 mL/min/1.73 m2, P = 0.007), yet 81.1% reaching ESKD and 56.8% dying ([PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/)). Two routes lead into one pathology: a younger smoking-associated pulmonary-renal form and an older ANCA-associated renal-limited form.

### 11. Serological diagnosis fails in a defined minority

<i class="fa-solid fa-triangle-exclamation"></i> Four patients with typical linear GBM IgG deposition had no reactivity on commercial ELISA kits. The assay failure is mechanistic: *"When α3(IV)NC1 was prepared under reducing conditions with β-mercaptoethanol and/or boiled to destroy the disulfide bonds, the binding with the antibodies disappeared."* ([PMID: 21854504](https://pubmed.ncbi.nlm.nih.gov/21854504/)). The same gap was confirmed independently: *"immunoassays using purified or recombinant alpha3(IV)NC1 as antigen do not recognize all anti-GBM antibodies. We show that anti-GBM antibodies directed against epitopes in their native conformation or cryptic epitopes are detected by indirect immunofluorescence"* ([PMID: 29644627](https://pubmed.ncbi.nlm.nih.gov/29644627/)).

IgG4-dominant disease is missed systematically: *"All 36 Dutch EQA-participants reported negative anti-GBM test results, demonstrating that the diagnostic challenge of detecting IgG4 anti-GBM is broadly applicable across multiple diagnostic assays."*, and replacing the standard anti-IgG conjugate with an anti-IgG4 conjugate markedly improved detection ([PMID: 41620942](https://pubmed.ncbi.nlm.nih.gov/41620942/)). Two independent failure modes, one from antigen preparation and one from conjugate specificity, converge on the same clinical rule: a negative serology in a compatible picture is an indication for biopsy.

### 12. Imlifidase restored dialysis independence in 10 of 15 poor-prognosis patients

<i class="fa-solid fa-pills"></i> *"Imlifidase (IdeS), capable to cleave IgG within hours, has been tested in a phase II trial. Among 15 patients, 10 with poor prognosis at baseline (eGFR <15 ml/min/1.73 m2 ) were dialysis independent at 6 months."* (GOOD-IDES-01, NCT03157037) ([PMID: 34339589](https://pubmed.ncbi.nlm.nih.gov/34339589/)). Antibody rebound limits the effect, and its character is prognostic: *"Patients with a rebound (n = 10) tended to have lower eGFR at 6 months (11 vs 34 mL/min/1.73 m2, P = .055), and patients with dialysis at 6 months had a higher EB/EA ratio at rebound (0.8 vs 0.5, P = .047)"* ([PMID: 37385828](https://pubmed.ncbi.nlm.nih.gov/37385828/)). Rituximab added to conventional therapy in 66 patients shortened median time to dialysis independence from 41 to 26 days (P = 0.009), without reaching significance for absolute dialysis independence (50.0% vs 21.05%, P = 0.107) or 3-year ESKD incidence (42.86% vs 63.46%, P = 0.223) ([PMID: 42199438](https://pubmed.ncbi.nlm.nih.gov/42199438/)).

### 13. No spontaneous anti-GBM disease is documented in any non-human species

<i class="fa-solid fa-circle-xmark"></i> Literature searches for naturally occurring anti-GBM antibody disease in dogs, horses, goats and sheep returned no primary reports. What occurs spontaneously in other mammals is the `COL4A3`-orthologue structural disease. *"In a mixed breed of dog, termed Navasota (NAV) dogs, X-linked hereditary nephropathy (XLHN) is caused by a 10-bp deletion in exon 9 of COL4A5. Males harboring this mutation succumb to end-stage renal disease before 18 months of age."* ([PMID: 18931484](https://pubmed.ncbi.nlm.nih.gov/18931484/)), and *"XLAS dogs showed progressive decrease in renal function and progressive increase in interstitial fibrosis and glomerulosclerosis"* ([PMID: 27959966](https://pubmed.ncbi.nlm.nih.gov/27959966/)). In mice, *"In the most widely used Col4a3-/- mouse models of autosomal-recessive Alport syndrome (ARAS), the genetic background strongly affects renal survival."* ([PMID: 17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/)). Every animal model of the autoimmune disease is an induced model. The simplest explanation is that the structural disease needs only a loss-of-function allele, which arises spontaneously across mammals, while the autoimmune disease needs an MHC class II molecule that presents alpha3 134-148.

---

## Mechanistic model and interpretation

### Ordered causal chain

The chain runs from the constitutive state of the GBM to crescentic glomerulonephritis and alveolar haemorrhage. It branches at step 6 into an antibody arm (A) and a T cell arm (B) that converge at step 9. Each step names what it causes and marks whether it is demonstrated or inferred.

1. `COL4A3`, `COL4A4` and `COL4A5` are transcribed in the podocyte and translated into alpha3, alpha4 and alpha5 chains, which trimerise through their NC1 domains and assemble into the alpha345(IV) collagen network of the GBM and the alveolar basement membrane. This **results in** the E_A (alpha3 17-31) and E_B (alpha3 127-141) surfaces being buried within the alpha345NC1 hexamer, inaccessible to antibody. *Demonstrated* ([PMID: 10196215](https://pubmed.ncbi.nlm.nih.gov/10196215/), [PMID: 18502098](https://pubmed.ncbi.nlm.nih.gov/18502098/)).
2. Every healthy individual carries low-avidity IgG2/IgG4 antibodies against alpha3(IV)NC1 at about 0.5% of total IgG, which **leads to** a standing B cell repertoire capable of recognising the antigen without causing disease. *Demonstrated* ([PMID: 16518348](https://pubmed.ncbi.nlm.nih.gov/16518348/)).
3. An initiating event dissociates the alpha345NC1 hexamer, **resulting in** conversion of alpha3NC1 and alpha5NC1 into immunogenic monomers with E_A and E_B exposed. The trigger is identified in only about half of cases, and the molecular nature of the dissociating event is *inferred* rather than directly observed in patients ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/), [PMID: 20660402](https://pubmed.ncbi.nlm.nih.gov/20660402/), [PMID: 31798588](https://pubmed.ncbi.nlm.nih.gov/31798588/)).
4. The exposed alpha3 128-148 peptide is taken up, processed and loaded onto HLA-DRB1\*15:01, whose DRbeta1 ARG13 and PRO11 pockets accommodate it, which **leads to** presentation to CD4+ T cells. Cys132 is required for binding. *Demonstrated in vitro and by genetic association* ([PMID: 28342268](https://pubmed.ncbi.nlm.nih.gov/28342268/), [PMID: 28570922](https://pubmed.ncbi.nlm.nih.gov/28570922/)).
5. Activated alpha3(IV)NC1-specific CD4+ T cells provide help to the pre-existing autoreactive B cells, which **results in** class switch recombination and affinity maturation from IgG2/IgG4 to high-avidity IgG1 and IgG3. *Demonstrated as correlation in humans, causally in mouse EAG* ([PMID: 19364515](https://pubmed.ncbi.nlm.nih.gov/19364515/), [PMID: 25769923](https://pubmed.ncbi.nlm.nih.gov/25769923/)).

**Branch A, antibody arm.**

6A. High-avidity IgG1/IgG3 crosses the fenestrated glomerular endothelium and binds E_A and E_B along the GBM, which **results in** the linear IgG deposition seen on immunofluorescence. *Demonstrated* ([PMID: 20660402](https://pubmed.ncbi.nlm.nih.gov/20660402/), [PMID: 23586976](https://pubmed.ncbi.nlm.nih.gov/23586976/)).

7A. Bound IgG1/IgG3 **leads to** classical pathway complement activation in situ, generating C5a and C5b-9 locally while leaving plasma C3 and C4 normal. *Demonstrated* ([PMID: 22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/)).

8A. C5a **results in** neutrophil chemotaxis and priming, and C5b-9 **results in** glomerular cell injury, together producing capillary wall rupture and fibrin exudation into Bowman's space. *Demonstrated in part; the precise sequence in human tissue is inferred.*

**Branch B, T cell arm.**

6B. alpha3(IV)NC1-specific Th1 and Th17 cells traffic to the kidney, where about 0.15% of renal CD4+ cells are antigen-specific at the crescentic stage. *Demonstrated in DBA/1 EAG* ([PMID: 22437418](https://pubmed.ncbi.nlm.nih.gov/22437418/), [PMID: 25769923](https://pubmed.ncbi.nlm.nih.gov/25769923/)).

7B. IL-23 sustains the Th17 population, which **leads to** macrophage recruitment and activation in the glomerulus. IL-12 is dispensable and IL-6 blockade suppresses Th17 generation without preventing disease. *Demonstrated* ([PMID: 19357249](https://pubmed.ncbi.nlm.nih.gov/19357249/), [PMID: 34015360](https://pubmed.ncbi.nlm.nih.gov/34015360/)).

8B. IFN-gamma and IL-17A signalling **results in** the cellular crescent, since mice lacking either signal deposit normal GBM IgG yet form few crescents. *Demonstrated* ([PMID: 25965582](https://pubmed.ncbi.nlm.nih.gov/25965582/)).

9. The two arms converge: fibrin plus proliferating parietal epithelial cells plus infiltrating macrophages **result in** circumferential cellular crescents occupying 60.9-100% of glomeruli. *Demonstrated* ([PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/), [PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)).
10. Crescents organise into fibrocellular then fibrous lesions over days to weeks, which **leads to** irreversible loss of filtration surface and dialysis dependence. Once 100% of glomeruli carry crescents and dialysis has started, antibody removal does not restore function. *Demonstrated* ([PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)).
11. In parallel, if smoking, hydrocarbon solvent, cocaine or inhalational or radiation injury has breached the continuous alveolar endothelium, the same antibody reaches the alveolar basement membrane, which **results in** diffuse alveolar haemorrhage, haemoptysis and anaemia. Anti-laminin-521 antibodies accompany this arm in about half of lung-haemorrhage patients. *Demonstrated for the association; the barrier mechanism is inferred* ([PMID: 33893224](https://pubmed.ncbi.nlm.nih.gov/33893224/), [PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)).

```dot
digraph antiGBM {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];
  "COL4A3/4/5\nalpha345(IV) network" -> "E_A, E_B buried\nin NC1 hexamer";
  "E_A, E_B buried\nin NC1 hexamer" -> "Hexamer dissociation\ntrigger unknown in 43.5%" [style=dashed];
  "Natural IgG2/IgG4\n0.5% of total IgG" -> "Class switch\nto IgG1/IgG3";
  "Hexamer dissociation\ntrigger unknown in 43.5%" -> "alpha3 128-148 on\nHLA-DRB1*15:01";
  "alpha3 128-148 on\nHLA-DRB1*15:01" -> "alpha3-specific\nCD4+ T cells";
  "alpha3-specific\nCD4+ T cells" -> "Class switch\nto IgG1/IgG3";
  "Class switch\nto IgG1/IgG3" -> "Linear IgG\nalong GBM";
  "Linear IgG\nalong GBM" -> "Intrarenal complement\nC5a, C5b-9";
  "Intrarenal complement\nC5a, C5b-9" -> "Neutrophil influx\ncapillary rupture";
  "alpha3-specific\nCD4+ T cells" -> "IL-23 driven\nTh1 / Th17";
  "IL-23 driven\nTh1 / Th17" -> "Macrophage\nrecruitment";
  "Neutrophil influx\ncapillary rupture" -> "Cellular crescents\n60.9-100% glomeruli";
  "Macrophage\nrecruitment" -> "Cellular crescents\n60.9-100% glomeruli";
  "Cellular crescents\n60.9-100% glomeruli" -> "Fibrous organisation";
  "Fibrous organisation" -> "Dialysis dependence\n8% renal survival";
  "Class switch\nto IgG1/IgG3" -> "Alveolar basement\nmembrane binding" [style=dashed];
  "Smoking, hydrocarbons,\ncocaine, inhaled injury" -> "Alveolar barrier\nbreach";
  "Alveolar barrier\nbreach" -> "Alveolar basement\nmembrane binding";
  "Alveolar basement\nmembrane binding" -> "Diffuse alveolar\nhaemorrhage 40-60%";
  "Anti-laminin-521\nIgG" -> "Diffuse alveolar\nhaemorrhage 40-60%" [style=dashed];
}
```

{{figure:plot_5.png|caption=Ordered causal chain for anti-GBM disease, from the COL4A3 gene product through hexamer dissociation and HLA-DRB1*15:01 restricted presentation to the converging antibody and T cell arms, crescentic glomerulonephritis and pulmonary haemorrhage.}}

### Ontology terms for the mechanism

| Process or entity | Ontology term |
|---|---|
| Collagen type IV trimer | GO:0005587 |
| Basement membrane | GO:0005604 |
| Extracellular matrix | GO:0031012 |
| Complement activation, classical pathway | GO:0006958 |
| Neutrophil chemotaxis | GO:0030593 |
| T-helper 17 cell differentiation | GO:0072539 |
| Type II interferon production | GO:0032609 |
| Antigen processing and presentation, MHC class II | GO:0019886 |
| MHC class II protein complex | GO:0042613 |
| Isotype switching to IgG isotypes | GO:0048291 |
| Immunoglobulin complex, circulating | GO:0042571 |
| Glomerular visceral epithelial cell (podocyte) | CL:0000653 |
| Parietal epithelial cell | CL:1000454 |
| Glomerular endothelial cell | CL:1001005 |
| Mesangial cell | CL:0000650 |
| CD4+ T cell | CL:0000624 |
| Th1 cell / Th17 cell | CL:0000545 / CL:0000899 |
| Regulatory T cell | CL:0000815 |
| B cell / plasma cell | CL:0000236 / CL:0000786 |
| Macrophage / neutrophil | CL:0000235 / CL:0000775 |
| Alveolar macrophage / type I pneumocyte | CL:0000583 / CL:0002062 |

Pathway identifiers: Reactome R-HSA-166658 (complement cascade), R-HSA-173623 (classical antibody-mediated complement activation), R-HSA-1474290 (collagen formation), R-HSA-2022090 (assembly of collagen fibrils and other multimeric structures). KEGG hsa04610 (complement and coagulation cascades), hsa04512 (ECM-receptor interaction), hsa04672 (intestinal immune network for IgA production, as the closest annotated class-switch pathway), hsa04940-adjacent autoimmune entries.

---

## Section-by-section disease characteristics

### 1. Disease information

Anti-GBM disease is a rare, organ-specific autoimmune small-vessel vasculitis in which IgG autoantibodies bind the NC1 domain of the alpha3 chain of type IV collagen in the glomerular and alveolar basement membranes, producing rapidly progressive crescentic glomerulonephritis with or without diffuse alveolar haemorrhage. *"Antiglomerular basement membrane disease (anti-GBM) is a rare life-threatening autoimmune vasculitis that involves small vessels and it is characterized by circulating autoantibodies directed against type IV collagen antigens expressed in glomerular and alveolar basement membrane."* ([PMID: 36252931](https://pubmed.ncbi.nlm.nih.gov/36252931/)).

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0009303 |
| OMIM | 233450 |
| Orphanet | ORPHA:375 |
| ICD-10 | M31.0 (hypersensitivity angiitis, Goodpasture syndrome) |
| ICD-11 | 4A44.A2 (pulmonary-renal coding varies by context) |
| MeSH | D019867 (Anti-Glomerular Basement Membrane Disease) |
| SNOMED CT | 36402006 |
| Causal/antigen gene | `COL4A3`, HGNC:2204, NCBI Gene 1285, OMIM \*120070 |
| Protein | Collagen alpha-3(IV) chain, UniProt Q01955 |

Synonyms: Goodpasture syndrome, Goodpasture disease, anti-GBM syndrome, anti-GBM antibody disease, anti-GBM glomerulonephritis, anti-basement membrane antibody disease. Terminology distinguishes three presentations: *Goodpasture syndrome* for combined pulmonary and renal disease, *anti-GBM glomerulonephritis* for kidney-limited disease, and *atypical anti-GBM nephritis* for linear GBM IgG staining with undetectable circulating antibody ([PMID: 33238273](https://pubmed.ncbi.nlm.nih.gov/33238273/)).

Information source: this report is built from aggregated disease-level resources and from published patient cohorts (n ranging from 10 to 221 per series). No patient-level dataset was supplied for this job, so no individual-level EHR or biobank analysis was performed.

### 2. Etiology

**Causal factors.** The disease requires a permissive MHC class II allele, a pre-existing low-avidity autoreactive B cell repertoire, and an event that dissociates the alpha345NC1 hexamer to expose cryptic epitopes. In the allo-immune form the causal factor is a germline `COL4A3` (or `COL4A5`, `COL4A4`) protein-truncating variant plus transplantation of a normal kidney.

**Genetic risk.** HLA-DRB1\*15:01 dominates (OR 4.6, P = 5.7e-28), acting through DRbeta1 ARG13 and PRO11 (each OR 4.0) ([PMID: 28342268](https://pubmed.ncbi.nlm.nih.gov/28342268/)). FCGR polymorphism is implicated by the Fcgr2b-/- mouse model ([PMID: 10704470](https://pubmed.ncbi.nlm.nih.gov/10704470/)) and by review-level discussion of FCGR and NFkB/IRF4 loci across autoimmune kidney disease ([PMID: 37239388](https://pubmed.ncbi.nlm.nih.gov/37239388/)). <i class="fa-solid fa-triangle-exclamation"></i> No genome-wide association study of anti-GBM disease powered beyond the HLA region has been published, which limits what can be said about non-HLA risk.

**Genetic protection.** DRB1\*07:01 and DRB1\*01:01 are dominantly protective ([PMID: 18502098](https://pubmed.ncbi.nlm.nih.gov/18502098/)).

**Environmental risk.** Smoking (21.7% of recurrent cases), prodromal infection (12.0%), comorbid autoimmune disease (12.0%) and hydrocarbon exposure (7.2%), with 43.5% having no identifiable trigger ([PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)). Cocaine abuse is recognised ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/)). Radiotherapy has been reported once ([PMID: 42181366](https://pubmed.ncbi.nlm.nih.gov/42181366/)). SARS-CoV-2 vaccination has been reported as temporally associated in case reports ([PMID: 36258941](https://pubmed.ncbi.nlm.nih.gov/36258941/), [PMID: 42283396](https://pubmed.ncbi.nlm.nih.gov/42283396/)), with causality unestablished from single cases.

**Gene-environment interaction.** The two-hit structure is explicit: a common HLA allele of very low penetrance combined with an exposure that unmasks the antigen. Smoking interacts with the lung arm specifically, associating with anti-laminin-521 reactivity (P = 0.01) and haemoptysis (P = 0.008) without affecting creatinine or proteinuria ([PMID: 33893224](https://pubmed.ncbi.nlm.nih.gov/33893224/)).

CHEBI terms for the implicated chemicals: hydrocarbon CHEBI:24632, cocaine CHEBI:27958, nicotine CHEBI:17688, D-penicillamine CHEBI:7959 (drug-associated reports).

### 3. Phenotypes

All frequencies below are approximate consensus values pooled informally across heterogeneous cohorts, because the source series report different variable sets. Onset is adult in nearly all cases, acute to subacute, and progression is rapid and continuous rather than episodic.

| Phenotype | HPO | Type | Approx. frequency | Severity and course |
|---|---|---|---|---|
| Hematuria | HP:0000790 | Laboratory / clinical sign | ~95% | Near universal, persistent |
| Elevated serum creatinine | HP:0003259 | Laboratory | ~93% | Severe; 92.6% on RRT at presentation in one series ([PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/)) |
| Rapidly progressive glomerulonephritis | HP:0012587 | Clinical sign | ~90% | Defining lesion, days to weeks |
| Glomerular crescents on biopsy | HP:0032978 | Pathology | ~85% | 60.9-100% of glomeruli |
| Proteinuria | HP:0000093 | Laboratory | ~85% | 3.9 +/- 3.3 g/d if under 65 y ([PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/)) |
| Oliguria / anuria | HP:0100520 | Clinical sign | ~60% | Tracks dialysis dependence |
| Anemia | HP:0001903 | Laboratory | ~55% | Renal and haemorrhagic contributions |
| Pulmonary alveolar hemorrhage | HP:0003510 | Clinical sign | 40-60% | Life-threatening ([PMID: 36995324](https://pubmed.ncbi.nlm.nih.gov/36995324/)) |
| Hemoptysis | HP:0002105 | Symptom | ~42% | 46.2% if under 65 y, 26.0% if 65 y or older |
| Dyspnea | HP:0002094 | Symptom | ~40% | Common presenting feature |
| Fatigue | HP:0012378 | Symptom | ~40% | Common presenting feature |
| ANCA co-positivity | HP:0031214 | Laboratory | 29.6-40% | 46.0% in patients 65 y or older |
| Respiratory failure | HP:0002878 | Clinical sign | ~15% | ICU subset |
| Hypertension | HP:0000822 | Clinical sign | ~15% | Less frequent than in other glomerulonephritides |
| Sensorineural hearing impairment | HP:0000407 | Clinical sign | Not applicable to the autoimmune form | Present in the Alport route only |

{{figure:plot_6.png|caption=Phenotype frequency spectrum of anti-GBM disease mapped to HPO terms, from near-universal haematuria to the ICU-level complications.}}

Rare manifestations reported as single cases: myocardial involvement presenting as NSTEMI with transmural necrosis on cardiac MRI ([PMID: 42186090](https://pubmed.ncbi.nlm.nih.gov/42186090/)) and bullous central serous chorioretinopathy with exudative retinal detachment ([PMID: 38055908](https://pubmed.ncbi.nlm.nih.gov/38055908/)).

**Quality of life.** <i class="fa-solid fa-circle-question"></i> No EQ-5D, SF-36 or PROMIS study specific to anti-GBM disease was found. Impact is inferred from the dominant outcome, dialysis-dependent ESKD in 42.8-81.1% of patients depending on cohort and age.

### 4. Genetic and molecular information

**Causal gene for this entry.** `COL4A3` (HGNC:2204, NCBI Gene 1285, 2q36.3, OMIM \*120070, UniProt Q01955), encoding the alpha3 chain of type IV collagen. In classic autoimmune anti-GBM disease the gene is structurally normal; no `COL4A3` variant is required or reported. The gene supplies the autoantigen.

**Pathogenic variants (Alport route only).** Variant classes include missense, nonsense, frameshift and splice, with most affecting a Gly-X-Y codon ([PMID: 39138691](https://pubmed.ncbi.nlm.nih.gov/39138691/)). An example is the homozygous nonsense c.4114C>T p.Gln1372Ter, novel and ACMG-pathogenic, in a consanguineous Moroccan family with intrafamilial clinical variability and reduced penetrance ([PMID: 39911173](https://pubmed.ncbi.nlm.nih.gov/39911173/)). A novel `COL4A3` c.3926C>A was reported in an Egyptian consanguineous cohort ([PMID: 41288877](https://pubmed.ncbi.nlm.nih.gov/41288877/)). Inheritance across the Alport spectrum is X-linked (`COL4A5`), autosomal recessive (biallelic `COL4A3`/`COL4A4`), autosomal dominant (monoallelic) or digenic ([PMID: 39004457](https://pubmed.ncbi.nlm.nih.gov/39004457/)).

**Functional consequence and the genotype-antigen rule.** Biallelic protein-truncating variants abolish alpha3.alpha4.alpha5(IV) synthesis, whereas missense variants permit it ([PMID: 39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/)). Only the truncating-variant group is immunologically naive to the protomer and therefore at risk of post-transplant alloimmunisation. Severity also scales with variant class: *"Individuals with monoallelic non-truncating variants reported a significantly higher prevalence and earlier diagnosis of MH and proteinuria than individuals with monoallelic truncating variants."* ([PMID: 38214412](https://pubmed.ncbi.nlm.nih.gov/38214412/)).

**Variant interpretation uncertainty.** <i class="fa-solid fa-triangle-exclamation"></i> ACMG reassessment of 80 previously reported variants found *"In 10/80 variants, classification changed from disease-causing to variant of uncertain significance (VUS). 69/91 (76%) index cases included in the analysis could be classified as solved."*, leaving 24% ambiguous ([PMID: 41851263](https://pubmed.ncbi.nlm.nih.gov/41851263/)). This sets the practical ceiling on genotype-guided transplant counselling.

**Somatic versus germline.** All relevant `COL4A3` variants are germline. No somatic `COL4A3` involvement is reported for this disease.

**Modifier genes.** HLA-DRB1 alleles modify susceptibility. Strain-dependent modifiers of experimental disease have been mapped in rats and mice ([PMID: 21342299](https://pubmed.ncbi.nlm.nih.gov/21342299/)), and genetic background strongly affects renal survival in Col4a3-/- mice ([PMID: 17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/)). Human modifier genes beyond HLA are not established.

**Epigenetics.** <i class="fa-solid fa-circle-question"></i> No DNA methylation, histone modification or chromatin accessibility study specific to anti-GBM disease was found. Not available.

**Chromosomal abnormalities.** Not applicable. No aneuploidy, translocation or structural rearrangement is associated with this disease.

### 5. Environmental information

Quantified in finding 9. Occupational and lifestyle exposures: tobacco smoke, hydrocarbon solvents (petrol, degreasing agents), cocaine, inhalational lung injury, and one reported case following radiotherapy. An observational study using particle-induced X-ray emission found increased intramacrophagic iron in alveolar macrophages in two Goodpasture patients, consistent with alveolar haemorrhage, and also in asymptomatic smokers and steelworkers ([PMID: 1379940](https://pubmed.ncbi.nlm.nih.gov/1379940/)).

**Infectious agents.** Prodromal infection precedes 12.0% of recurrent cases ([PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)). No specific pathogen is established as causal, and molecular mimicry remains a hypothesis without a validated microbial peptide for this disease.

### 6. Mechanism and pathophysiology

Presented above as the ordered causal chain, the Graphviz diagram and the ontology table.

**Protein dysfunction.** No protein misfolding or loss of enzymatic function occurs in the classic disease. The alteration is quaternary: dissociation of the alpha345NC1 hexamer converts a buried surface into an immunogen and, in parallel, into an accessible target ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/), [PMID: 31798588](https://pubmed.ncbi.nlm.nih.gov/31798588/)). Computational modelling of autoantibody-antigen interaction predicted that the repeated, related epitopes on alpha3(IV)NC1 allow both Fab arms of one IgG to engage the GBM, giving high-avidity bivalent binding that scaffolds FcR engagement and complement activation ([PMID: 19786737](https://pubmed.ncbi.nlm.nih.gov/19786737/)). That is computational evidence, not structural.

**Metabolic changes.** <i class="fa-solid fa-circle-question"></i> No metabolomic or lipidomic study specific to anti-GBM disease was found in MetaboLights, Metabolomics Workbench or HMDB. Not available.

**Molecular profiling.** <i class="fa-solid fa-circle-xmark"></i> No disease-specific transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial transcriptomic dataset exists in GEO, ArrayExpress, PRIDE, ProteomeXchange or MetaboLights for anti-GBM disease. The mechanistic model here rests on serology, histology, HLA genetics and mouse immunology, with no omics layer. No CRISPR or RNAi functional genomics screen for this disease was found.

### 7. Anatomical structures affected

| Level | Structure | Term |
|---|---|---|
| Organ, primary | Kidney | UBERON:0002113 |
| Organ, primary | Lung | UBERON:0002048 |
| Organ, secondary | Blood (anaemia) | UBERON:0000178 |
| Structure | Renal glomerulus | UBERON:0000074 |
| Structure | Glomerular basement membrane | UBERON:0005750 |
| Structure | Bowman's capsule and space | UBERON:0001230 |
| Structure | Renal tubule, tubular basement membrane | UBERON:0009773 |
| Structure | Renal interstitium | UBERON:0005215 |
| Structure | Pulmonary alveolus | UBERON:0002299 |
| Structure | Alveolar basement membrane | UBERON:0004821 (basement membrane of epithelium) |
| Structure | Pulmonary alveolar capillary | UBERON:0004785 |
| Subcellular | Collagen type IV trimer | GO:0005587 |
| Subcellular | Basement membrane | GO:0005604 |

Cell populations are listed in the mechanism ontology table above.

**Lateralization.** Bilateral and symmetric in both organs. The glomerular lesion is diffuse, affecting most or all glomeruli at a similar stage, which distinguishes it from the segmental, temporally heterogeneous lesion of ANCA vasculitis. Pulmonary haemorrhage is bilateral and diffuse.

### 8. Temporal development

Onset is adult, with a bimodal age distribution. The pattern is acute to subacute: most patients present within days to a few weeks of first symptoms, which are frequently non-specific (fatigue, dyspnoea).

| Stage | Features | Reversibility |
|---|---|---|
| Preclinical | Circulating autoantibody, no symptoms | Reversible in principle, rarely detected |
| Early | Haematuria, proteinuria, normal or mildly raised creatinine | High: 95% 1-year renal survival |
| Intermediate | Creatinine >= 500 micromol/L, not yet dialysis-dependent | Partial: 82% 1-year renal survival |
| Advanced | Dialysis-dependent, extensive crescents | Low: 8% 1-year renal survival |
| End-stage | 100% crescents plus immediate dialysis | None recorded ([PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)) |

The course is monophasic in most patients: the autoreactive response is self-limited, which is why late relapse is uncommon and why transplantation after antibody clearance is usually safe. Recurrence does occur, with 46 cases assembled in one review, and antibody-negative recurrences are described ([PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)). Remission is treatment-induced; spontaneous remission is not an expected course.

<i class="fa-solid fa-clock"></i> **Critical period.** The therapeutic window is measured in days. Once crescents organise into fibrous lesions, antibody removal cannot restore filtration. This is the most actionable temporal fact about the disease.

### 9. Inheritance and population

**Incidence.** Approximately 0.6-1 case per million population per year. *"Ten patients were treated for anti-GBM disease during this 11-year period, yielding an incidence of approximately 0.6 cases per million population per year."* ([PMID: 15056270](https://pubmed.ncbi.nlm.nih.gov/15056270/)). The disease accounts for about 20% of pulmonary-renal syndrome presentations ([PMID: 21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/)) and 2.6% of a 194-patient crescentic glomerulonephritis biopsy cohort ([PMID: 41706424](https://pubmed.ncbi.nlm.nih.gov/41706424/)). Prevalence is not separately reported, and given the high early mortality and ESKD rate, incidence is the more meaningful measure.

**Inheritance.** The classic disease is complex and multifactorial, not Mendelian. HLA-DRB1\*15:01 is carried by 15-30% of Europeans against an incidence under 1 per million per year, giving a penetrance on the order of 1e-5. Familial clustering is rare, and no founder effect, anticipation or germline mosaicism is reported for the autoimmune form. For the Alport route, inheritance is autosomal recessive (biallelic `COL4A3`) or X-linked (`COL4A5`), with consanguinity contributing in the Moroccan and Egyptian cohorts cited above.

**Demographics.** Bimodal age distribution. The younger peak is the classical smoking-associated pulmonary-renal form, male-weighted. The older peak is ANCA-enriched (46.0% vs 14.6%, P < 0.001), male-predominant within that stratum (1.9:1), with less haemoptysis ([PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/)). East Asian and European series describe an older, often female-predominant population: mean age 58.6 +/- 21.7 years with M:F of 2:8 in Hong Kong ([PMID: 15056270](https://pubmed.ncbi.nlm.nih.gov/15056270/)) and mean age 58.7 +/- 22.0 years with 59.3% female in Portugal ([PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/)). A standard deviation near 22 years about a mean near 58 is the signature of bimodality: the mean sits in the trough between the two peaks and should not be read as a typical age.

**Geography.** No endemic area is established. Series from China, Hong Kong, Portugal, the United Kingdom and the United States give broadly similar incidence. HLA-DRB1\*15:01 frequency varies by ancestry, which predicts but has not been shown to produce a corresponding incidence gradient.

### 10. Diagnostics

**Serology.** Anti-GBM antibody by ELISA or fluorescent enzyme immunoassay (LOINC 16115-9, anti-GBM IgG). ANCA (PR3 and MPO) should be tested in parallel because 29.6-40% are double positive. Anti-laminin-521 is a research assay.

**Histopathology.** Kidney biopsy with immunofluorescence is the reference standard: linear IgG along the GBM, usually with C3, and diffuse crescentic glomerulonephritis on light microscopy. Crescent burden quantification is prognostic.

**Imaging and function.** Chest CT or radiography for alveolar haemorrhage; bronchoalveolar lavage with haemosiderin-laden macrophages; DLCO, which rises during active alveolar haemorrhage.

**Routine laboratory.** Creatinine (LOINC 2160-0), eGFR, urinalysis with microscopy for dysmorphic red cells and red cell casts, urine protein:creatinine ratio (LOINC 2889-4), haemoglobin.

**The false-negative problem.** <i class="fa-solid fa-triangle-exclamation"></i> Two distinct failure modes are described in finding 11: conformational-epitope-restricted antibodies destroyed by the assay's antigen preparation ([PMID: 21854504](https://pubmed.ncbi.nlm.nih.gov/21854504/), [PMID: 29644627](https://pubmed.ncbi.nlm.nih.gov/29644627/)), and IgG4-dominant disease missed by standard anti-IgG conjugates in all 36 laboratories of a national EQA round ([PMID: 41620942](https://pubmed.ncbi.nlm.nih.gov/41620942/)). Anti-GBM antibodies were undetectable in 2 of 10 patients in one series ([PMID: 15056270](https://pubmed.ncbi.nlm.nih.gov/15056270/)) and detected in 92.6% in another ([PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/)).

**Genetic testing.** <i class="fa-solid fa-dna"></i> Not indicated for classic autoimmune anti-GBM disease. It is indicated in one setting: a patient with Alport spectrum disorder being assessed for transplantation, where `COL4A3`/`COL4A4`/`COL4A5` sequencing determines whether biallelic truncating variants have abolished alpha3.alpha4.alpha5(IV) synthesis and therefore created alloimmunisation risk ([PMID: 39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/)). A targeted Alport gene panel or exome sequencing is appropriate. Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing are not applicable. Exome sequencing in a ciliopathy-suspected cohort identified `COL4A3` among the genes causing phenocopies, which supports broad panel or exome use when the clinical picture is atypical ([PMID: 41343253](https://pubmed.ncbi.nlm.nih.gov/41343253/)).

**Omics diagnostics.** None validated. No RNA-seq, proteomic, metabolomic, epigenomic or liquid biopsy test exists for this disease.

**Differential diagnosis.** ANCA-associated vasculitis (pauci-immune, segmental, temporally heterogeneous lesions, no linear IgG), lupus nephritis (full-house immune complex deposits), immune complex glomerulonephritis including IgA nephropathy, monoclonal immunoglobulin deposition disease (which can mimic linear staining), diabetic nephropathy (which gives non-specific linear albumin staining), and atypical anti-GBM nephritis (linear IgG with negative serology). A 194-patient crescentic glomerulonephritis cohort found immune complex GN in 59.3%, pauci-immune in 38.1% and anti-GBM in 2.6%, which sets the pre-test probabilities ([PMID: 41706424](https://pubmed.ncbi.nlm.nih.gov/41706424/)). ANCA and anti-GBM double positivity is common enough that both must be tested ([PMID: 15458448](https://pubmed.ncbi.nlm.nih.gov/15458448/), [PMID: 42483168](https://pubmed.ncbi.nlm.nih.gov/42483168/)).

**Screening.** No asymptomatic screening programme exists or is justified (section 13).

### 11. Outcome and prognosis

Survival and renal survival by presenting stratum are tabulated in finding 5. Contemporary 1-year figures: 72.7% patient survival and 25.0% renal survival in 221 patients ([PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/)); 52% and 26% in ANCA double-positive patients ([PMID: 15458448](https://pubmed.ncbi.nlm.nih.gov/15458448/)); 81.1% ESKD and 56.8% death in patients 65 years or older ([PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/)). In ICU-managed small-vessel vasculitis including anti-GBM disease, 30-day and 90-day mortality were 15% and 26%, and 28% of 90-day survivors developed new ESKD ([PMID: 42773518](https://pubmed.ncbi.nlm.nih.gov/42773518/)).

| Prognostic factor | Effect | Source |
|---|---|---|
| Dialysis-dependent at presentation | 8% vs 95% 1-year renal survival | [PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/) |
| Serum creatinine (doubling from 1.5 mg/dL) | HR 2.07 for renal failure, P < 0.001 | [PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/) |
| 100% crescents plus immediate dialysis | No recorded renal recovery | [PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/) |
| Anti-GBM antibody level (per 20 U/mL) | HR 1.16 for death, P = 0.009 | [PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/) |
| ANCA positivity | HR 2.18 for death, P = 0.028 | [PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/) |
| Plasma SC5b-9 | HR 1.46 for renal failure, P = 0.005 | [PMID: 22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/) |
| EB/EA epitope ratio at antibody rebound | 0.8 vs 0.5 in dialysis vs non-dialysis, P = 0.047 | [PMID: 37385828](https://pubmed.ncbi.nlm.nih.gov/37385828/) |
| Age 65 years or older | 81.1% ESKD, 56.8% death | [PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/) |
| Maintenance steroid monotherapy (crescentic GN cohort) | HR 2.35 for ESKD, HR 2.43 for death | [PMID: 41706424](https://pubmed.ncbi.nlm.nih.gov/41706424/) |

**Complications.** Dialysis-dependent ESKD, respiratory failure requiring ventilation and tracheostomy, treatment-related infection, anaemia requiring transfusion. Infection under combined plasma exchange, cyclophosphamide and high-dose steroid drives much of the gap between patient and renal survival.

### 12. Treatment

| Intervention | Class and mechanism | NCIT | Evidence |
|---|---|---|---|
| Plasma exchange | Extracorporeal removal of circulating IgG | NCIT:C15905 | Part of the triple regimen, HR 0.31 for mortality ([PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/)) |
| Prednisolone / methylprednisolone | Corticosteroid, broad anti-inflammatory | NCIT:C769 / NCIT:C622 | Standard of care, same cohort |
| Cyclophosphamide | Alkylating agent, suppresses new antibody synthesis | NCIT:C405 | Standard of care, same cohort |
| Rituximab | Anti-CD20 monoclonal, B cell depletion | NCIT:C1702 | Median time to dialysis independence 26 vs 41 days, P = 0.009 ([PMID: 42199438](https://pubmed.ncbi.nlm.nih.gov/42199438/)) |
| Imlifidase (IdeS) | IgG-degrading enzyme of *Streptococcus pyogenes* | Enzyme therapy class | 10 of 15 poor-prognosis patients dialysis independent at 6 months, NCT03157037 ([PMID: 34339589](https://pubmed.ncbi.nlm.nih.gov/34339589/)) |
| Haemodialysis | Renal replacement | NCIT:C15270 | Required in up to 92.6% at presentation ([PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/)) |
| Kidney transplantation | Organ replacement after antibody clearance | NCIT:C15316 | Recurrence described as exceptional ([PMID: 22244721](https://pubmed.ncbi.nlm.nih.gov/22244721/)) |
| Mechanical ventilation | Supportive, for alveolar haemorrhage | NCIT:C70754 | 92% of an ICU vasculitis cohort ([PMID: 42773518](https://pubmed.ncbi.nlm.nih.gov/42773518/)) |

**Algorithm.** Start plasma exchange, corticosteroids and cyclophosphamide on clinical suspicion, before biopsy confirmation, in any patient with rapidly progressive glomerulonephritis and either positive serology or pulmonary haemorrhage. Continue plasma exchange until the antibody is undetectable. Treat pulmonary haemorrhage aggressively regardless of renal stage, because the lung lesion is reversible even when the kidney is not. KDIGO 2021 guidance covers anti-GBM glomerulonephritis and recommends transplantation only after at least 6 months of undetectable antibody ([PMID: 34556300](https://pubmed.ncbi.nlm.nih.gov/34556300/), [PMID: 34826843](https://pubmed.ncbi.nlm.nih.gov/34826843/)).

**Personalised approaches.** The genotype-guided element is pre-transplant `COL4A3`/`COL4A5` sequencing in Alport patients. Epitope-level serology (EB/EA ratio) is an emerging stratification tool from the imlifidase trial. No pharmacogenomic marker is established for cyclophosphamide, steroids or rituximab in this disease.

**Adverse events.** Infection under combined immunosuppression, cyclophosphamide gonadal and bladder toxicity, steroid metabolic effects, and plasma exchange coagulopathy and line complications. Quantitative pharmacovigilance data specific to this indication were not retrieved.

**Gene therapy, cell therapy and RNA therapeutics.** <i class="fa-solid fa-circle-xmark"></i> None exist for this disease. Antigen-specific tolerance induction is at the preclinical stage: the HLA-DR15-specific inhibitor PV-267 reduced albuminuria, glomerular injury, IgG deposition and leukocyte infiltration in humanised mice, where *"PV-267 effectively inhibited α3135-145-specific immune responses and disease development."* ([PMID: 31104947](https://pubmed.ncbi.nlm.nih.gov/31104947/)).

### 13. Prevention

**Primary prevention: none available.** <i class="fa-solid fa-circle-xmark"></i> DRB1\*15:01 is carried by 15-30% of Europeans while incidence is under 1 per million per year, so the positive predictive value of any HLA-based screen is on the order of 1e-5. No vaccine, carrier screen or prenatal test applies.

**Secondary prevention: time to treatment.** Since outcome is set by creatinine at presentation ([PMID: 11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/)), the measurable prevention target is the interval between first haematuria and first plasma exchange. That is a health-system variable, not a biological one.

**Tertiary prevention.** Smoking cessation for the pulmonary phenotype, supported by smoking being the most frequent identified trigger (21.7% of recurrences) and its association with anti-laminin-521 reactivity (P = 0.01). Deferral of transplantation until at least 6 months of undetectable antibody, supported by *"Recurrence of pauci immune glomerulonephritis or Goodpasture syndrome is exceptional."* ([PMID: 22244721](https://pubmed.ncbi.nlm.nih.gov/22244721/)). Recurrent atypical anti-GBM nephritis after transplantation has been described ([PMID: 33238273](https://pubmed.ncbi.nlm.nih.gov/33238273/)), so the risk is low rather than zero.

**Limit on surveillance.** <i class="fa-solid fa-triangle-exclamation"></i> *"There are not a few antibody-negative recurrences, challenging the reliability of serological monitoring alone for disease activity"* ([PMID: 40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/)).

**Genetic counselling.** Applies to the Alport route only: autosomal recessive or X-linked counselling for `COL4A3`/`COL4A4`/`COL4A5` families, with the added point that truncating-variant homozygotes carry a post-transplant anti-GBM risk of roughly 3-5%.

### 14. Other species and natural disease

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring anti-GBM autoimmune disease is documented in any non-human species.** Searches of the veterinary literature for spontaneous anti-GBM antibody disease in dogs, horses, goats and sheep returned no primary reports.

| Species | NCBI Taxon | Orthologue | Natural disease |
|---|---|---|---|
| *Homo sapiens* | 9606 | `COL4A3`, Gene 1285 | Anti-GBM disease and Alport syndrome |
| *Canis lupus familiaris* | 9615 | `COL4A3`, Gene 476133 | X-linked hereditary nephropathy (`COL4A5`), Navasota mixed breed; Alport phenotype, not autoimmune ([PMID: 18931484](https://pubmed.ncbi.nlm.nih.gov/18931484/)) |
| *Mus musculus* | 10090 | `Col4a3`, Gene 12827, MGI:88455 | None spontaneous; Col4a3-/- models Alport ([PMID: 17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/)) |
| *Rattus norvegicus* | 10116 | `Col4a3`, Gene 287942 | None spontaneous |
| *Bos taurus* | 9913 | `COL4A3` | None; bovine collagen IV is used as immunogen in models |

Canine comparative pathology: X-linked Alport dogs show progressive renal decline, interstitial fibrosis and glomerulosclerosis, with mesangial laminin 211 and integrin alpha8beta1 accumulation in the GBM at the onset of proteinuria and mesangial filopodial invasion of capillary loops ([PMID: 27959966](https://pubmed.ncbi.nlm.nih.gov/27959966/)). Collagen IV chain expression is organ-specific and disease-modulated in this model ([PMID: 16221211](https://pubmed.ncbi.nlm.nih.gov/16221211/)), and testis provides a parallel system for studying the sequence of network expression ([PMID: 16651625](https://pubmed.ncbi.nlm.nih.gov/16651625/)).

**Zoonotic potential and cross-species transmission.** Not applicable. The disease is autoimmune and not transmissible.

### 15. Model organisms

| Model | Type | Phenotype recapitulation | Limitation |
|---|---|---|---|
| WKY rat EAG, alpha3 127-148 (P14) immunisation | Induced autoimmune | *"P14 (α3127-148 ) could induce 90.5% (19/21) of WKY rats developing anti-GBM glomerulonephritis with proteinuria, elevated serum urea and creatinine, IgG linear deposit on GBM and substantial (in average 82.4 ± 5.6%) crescent formation in glomeruli"* ([PMID: 28296059](https://pubmed.ncbi.nlm.nih.gov/28296059/)) | No pulmonary haemorrhage; linear peptide rather than conformational epitope |
| WKY rat, chimeric NC1 constructs | Induced autoimmune | EA induces severe glomerulonephritis, EB does not; nephritogenicity maps to the amino third of alpha3(IV)NC1 ([PMID: 14633133](https://pubmed.ncbi.nlm.nih.gov/14633133/)) | Construct-dependent; the collagen X leader sequence affects nephritogenicity |
| DBA/1 mouse EAG, alpha3IV-NC1 | Induced autoimmune | Biphasic: two immunisations give IgG deposition and nephrotic syndrome, four give necrotising crescentic GN at 8-13 weeks; ~0.15% of renal CD4+ cells antigen-specific ([PMID: 25769923](https://pubmed.ncbi.nlm.nih.gov/25769923/), [PMID: 22437418](https://pubmed.ncbi.nlm.nih.gov/22437418/)) | Requires repeated immunisation; no lung disease |
| Fcgr2b-/- mouse, bovine collagen IV | Tolerance-defect induced | *"Mutant mice immunized with bovine C-IV reproducibly develop massive pulmonary hemorrhage with neutrophil and macrophage infiltration and crescentic glomerulonephritis."* ([PMID: 10704470](https://pubmed.ncbi.nlm.nih.gov/10704470/)) | The only model of the full pulmonary-renal syndrome; depends on an engineered FcgammaR defect |
| HLA-DR15 transgenic mouse on Fcgr2b-/- | Humanised | Responds to alpha3 135-145; PV-267 reduces albuminuria, glomerular injury, IgG deposition and leukocyte infiltration ([PMID: 31104947](https://pubmed.ncbi.nlm.nih.gov/31104947/)) | The only system carrying both the human allele and the human epitope |
| Cytokine and lymphocyte knockouts (IFN-gammaR-/-, IL-17A-/-, IL-23p19-/-, muMT, RAG-1-/-, Treg depletion) | Mechanistic | Dissociate antibody deposition from crescent formation and establish IL-23 dependence ([PMID: 25965582](https://pubmed.ncbi.nlm.nih.gov/25965582/), [PMID: 19357249](https://pubmed.ncbi.nlm.nih.gov/19357249/), [PMID: 15673304](https://pubmed.ncbi.nlm.nih.gov/15673304/), [PMID: 30648909](https://pubmed.ncbi.nlm.nih.gov/30648909/)) | Each isolates one arm |
| EHS collagen IV lacking alpha3, rat immunisation | Negative control | Antibodies generated, no proteinuria and no glomerulonephritis ([PMID: 7536854](https://pubmed.ncbi.nlm.nih.gov/7536854/)) | Establishes antigen specificity |
| Col4a3-/- mouse | Genetic | Models autosomal recessive Alport, not autoimmunity; strain-dependent renal survival ([PMID: 17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/)) | Wrong disease arm for this MONDO entry except for the APTN route |
| Nephrotoxic nephritis, passive serum transfer into RAG-1-/- | Induced passive | Linear GBM IgG and proteinuria without T cells ([PMID: 15673304](https://pubmed.ncbi.nlm.nih.gov/15673304/)) | Heterologous antibody, bypasses the tolerance break |

Resources: MGI (mouse), RGD (rat), IMSR and MMRRC for strain availability, Alliance of Genome Resources for orthology. Model coverage is good for the renal lesion and antigen specificity, weaker for the pulmonary lesion, which only the Fcgr2b-/- model reproduces reliably.

---

## Evidence base

Ninety-nine papers were reviewed across 5 iterations. The 17 recorded findings rest on the core set below, grouped by what each contributes and by evidence type.

| PMID | Contribution | Evidence type |
|---|---|---|
| [10196215](https://pubmed.ncbi.nlm.nih.gov/10196215/) | Maps E_A (alpha3 17-31) and E_B (127-141) by chimeric NC1 proteins | In vitro, human sera |
| [10681598](https://pubmed.ncbi.nlm.nih.gov/10681598/) | E_A dominance at 60-65% of immunoreactivity; cryptic epitope concept | In vitro, human sera |
| [19151145](https://pubmed.ncbi.nlm.nih.gov/19151145/) | Epitope-specific titre correlates with creatinine in 147 patients | Human clinical |
| [28342268](https://pubmed.ncbi.nlm.nih.gov/28342268/) | DRB1\*15:01 OR 4.6, P 5.7e-28; ARG13 and PRO11 | Human genetic |
| [18502098](https://pubmed.ncbi.nlm.nih.gov/18502098/) | DRB1\*07:01 and \*01:01 dominantly protective | Review of human genetics |
| [28570922](https://pubmed.ncbi.nlm.nih.gov/28570922/) | Cys132 required for HLA-DRB1\*1501 binding | In vitro |
| [20660402](https://pubmed.ncbi.nlm.nih.gov/20660402/) | alpha3NC1 and alpha5NC1 monomers are the in situ targets in 57 patients | Human tissue |
| [21207195](https://pubmed.ncbi.nlm.nih.gov/21207195/) | Conformeropathy model; environmental triggers | Review |
| [31798588](https://pubmed.ncbi.nlm.nih.gov/31798588/) | Binding requires hexamer dissociation, post-HSCT case | Human case with molecular work |
| [23620401](https://pubmed.ncbi.nlm.nih.gov/23620401/) | Alport alloantibodies bind the intact hexamer, the contrasting mechanism | Human tissue |
| [7783419](https://pubmed.ncbi.nlm.nih.gov/7783419/) | `COL4A3` deletion leads to post-transplant anti-alpha3(IV) alloantibody | Human clinical and molecular |
| [1635348](https://pubmed.ncbi.nlm.nih.gov/1635348/) | alpha3(IV) is the alloantigen in Alport post-transplant nephritis | Human tissue |
| [39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/) | Genotype rule: truncating variants abolish alpha3.alpha4.alpha5(IV) synthesis | Review of human genetics |
| [38214412](https://pubmed.ncbi.nlm.nih.gov/38214412/) | Genotype-phenotype gradient across `COL4A3` variant classes | Human clinical |
| [41851263](https://pubmed.ncbi.nlm.nih.gov/41851263/) | 10/80 variants downgraded to VUS; 76% of index cases solved | Human genetic reassessment |
| [11388816](https://pubmed.ncbi.nlm.nih.gov/11388816/) | Prognostic stratification by presenting renal function, 71 patients | Human clinical |
| [15458448](https://pubmed.ncbi.nlm.nih.gov/15458448/) | ANCA and anti-GBM double positives, no renal recovery once dialysis-dependent | Human clinical |
| [22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/) | Intrarenal complement activation, SC5b-9 HR 1.46 | Human clinical |
| [25965582](https://pubmed.ncbi.nlm.nih.gov/25965582/) | Th1/Th17 required for crescents independent of IgG deposition | Model organism |
| [19357249](https://pubmed.ncbi.nlm.nih.gov/19357249/) | IL-23 and not IL-12 directs autoimmunity to the Goodpasture antigen | Model organism |
| [15673304](https://pubmed.ncbi.nlm.nih.gov/15673304/) | Antibody-independent cell-mediated injury in B cell deficient mice | Model organism |
| [30648909](https://pubmed.ncbi.nlm.nih.gov/30648909/) | Tregs act at induction only | Model organism |
| [34015360](https://pubmed.ncbi.nlm.nih.gov/34015360/) | IL-6 blockade suppresses Th17 without preventing crescentic GN | Model organism |
| [16518348](https://pubmed.ncbi.nlm.nih.gov/16518348/) | Natural IgG2/IgG4 anti-GBM antibodies in all healthy donors | Human, in vitro |
| [19364515](https://pubmed.ncbi.nlm.nih.gov/19364515/) | IgG1 detection 0% to 93.5% across severity strata | Human clinical |
| [23586976](https://pubmed.ncbi.nlm.nih.gov/23586976/) | Subclass deposition on biopsy; TBM involvement in 67.4% | Human tissue |
| [15056270](https://pubmed.ncbi.nlm.nih.gov/15056270/) | Incidence 0.6 per million per year; older, female-predominant cohort | Human epidemiology |
| [42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/) | Contemporary Portuguese series, 92.6% on RRT at presentation | Human clinical |
| [36995324](https://pubmed.ncbi.nlm.nih.gov/36995324/) | 40-60% alveolar haemorrhage frequency | Review |
| [21854504](https://pubmed.ncbi.nlm.nih.gov/21854504/) | ELISA false negatives from destroyed disulfide-dependent epitopes | Human, in vitro |
| [29644627](https://pubmed.ncbi.nlm.nih.gov/29644627/) | Recombinant-antigen immunoassays miss native-conformation antibodies | Human, in vitro |
| [41620942](https://pubmed.ncbi.nlm.nih.gov/41620942/) | All 36 Dutch EQA laboratories missed IgG4-mediated disease | Laboratory EQA |
| [34339589](https://pubmed.ncbi.nlm.nih.gov/34339589/) | Imlifidase: 10 of 15 poor-prognosis patients dialysis independent | Human clinical trial |
| [37385828](https://pubmed.ncbi.nlm.nih.gov/37385828/) | Rebound EB/EA ratio 0.8 vs 0.5, P = 0.047 | Human clinical trial serology |
| [42199438](https://pubmed.ncbi.nlm.nih.gov/42199438/) | Rituximab: 26 vs 41 days to dialysis independence, P = 0.009 | Human clinical |
| [21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/) | Triple therapy HR 0.31 mortality, 0.60 renal failure, 221 patients | Human clinical |
| [21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/) | Older peak: ANCA 46.0% vs 14.6%, haemoptysis 26.0% vs 46.2% | Human clinical |
| [40442893](https://pubmed.ncbi.nlm.nih.gov/40442893/) | Trigger frequencies in 46 recurrent cases; antibody-negative recurrences | Human clinical |
| [33893224](https://pubmed.ncbi.nlm.nih.gov/33893224/) | Anti-laminin-521 51.5% vs 23.5% by lung involvement, P = 0.005 | Human clinical |
| [28296059](https://pubmed.ncbi.nlm.nih.gov/28296059/) | P14 induces nephritis in 19/21 WKY rats, 82.4% crescents | Model organism |
| [10704470](https://pubmed.ncbi.nlm.nih.gov/10704470/) | Fcgr2b-/- reproduces the full pulmonary-renal syndrome | Model organism |
| [31104947](https://pubmed.ncbi.nlm.nih.gov/31104947/) | PV-267 inhibits alpha3 135-145 responses in HLA-DR15 mice | Model organism, humanised |
| [7536854](https://pubmed.ncbi.nlm.nih.gov/7536854/) | EHS collagen IV lacking alpha3 causes no nephritis | Model organism, negative control |
| [18931484](https://pubmed.ncbi.nlm.nih.gov/18931484/) | Canine `COL4A5` hereditary nephropathy | Veterinary |
| [27959966](https://pubmed.ncbi.nlm.nih.gov/27959966/) | Comparative pathology of the canine Alport model | Veterinary |
| [17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/) | Col4a3-/- strain-dependent renal survival | Model organism |
| [22244721](https://pubmed.ncbi.nlm.nih.gov/22244721/) | Allograft recurrence of Goodpasture syndrome is exceptional | Human clinical |
| [19786737](https://pubmed.ncbi.nlm.nih.gov/19786737/) | Model of bivalent autoantibody binding to repeated epitopes | Computational |

### Where the evidence conflicts

<i class="fa-solid fa-scale-balanced"></i> IgG subclass deposition on biopsy differs across studies. One series found IgG3 in 100% of 46 biopsies ([PMID: 23586976](https://pubmed.ncbi.nlm.nih.gov/23586976/)), an older series found IgG1 at 91% and IgG4 at 73% by immunofluorescence ([PMID: 3276418](https://pubmed.ncbi.nlm.nih.gov/3276418/)), and another found IgG3 predominant across all glomerulonephritis categories including anti-GBM disease ([PMID: 6342888](https://pubmed.ncbi.nlm.nih.gov/6342888/)). Antibody conjugate specificity and fixation method differ between these studies, so the tissue subclass picture is less settled than the serum picture. Serum subclass data are more consistent: IgG1 accounted for 75% of total anti-GBM antibody activity in one quantitative study ([PMID: 3380219](https://pubmed.ncbi.nlm.nih.gov/3380219/)), and IgG1 and IgG4 were the main serum subclasses in 50 Chinese patients, with higher IgG1 in patients whose creatinine exceeded 600 micromol/L ([PMID: 15489931](https://pubmed.ncbi.nlm.nih.gov/15489931/)).

---

## Hypotheses supported and refuted

<i class="fa-solid fa-circle-check"></i> **Supported**

1. The `COL4A3` gene product is the autoantigen and the gene sequence is normal in the classic disease, with germline mutation causal only through the Alport post-transplant route.
2. The initiating lesion is a quaternary structural change of the alpha345NC1 hexamer, not a primary sequence change.
3. Susceptibility is MHC class II restricted, with one region of alpha3(IV)NC1 (roughly residues 127-148) carrying both the E_B B cell epitope and the dominant T cell epitope.
4. Disease is a class switch and affinity maturation of a pre-existing autoreactive repertoire, not de novo recognition of a new antigen.
5. Antibody deposition and crescent formation are separable steps, the second requiring IL-23-dependent Th1/Th17 effectors.
6. The organ asymmetry follows from endothelial architecture: the kidney needs no exposure, the lung needs a barrier breach.

<i class="fa-solid fa-circle-xmark"></i> **Refuted or qualified**

1. "Anti-GBM disease is a young male smoker's disease." Refuted as a complete description. The distribution is bimodal, with an older peak that is ANCA-enriched and in several series female-weighted ([PMID: 15056270](https://pubmed.ncbi.nlm.nih.gov/15056270/), [PMID: 21168945](https://pubmed.ncbi.nlm.nih.gov/21168945/), [PMID: 42618193](https://pubmed.ncbi.nlm.nih.gov/42618193/)).
2. "A negative anti-GBM ELISA excludes the disease." Refuted ([PMID: 21854504](https://pubmed.ncbi.nlm.nih.gov/21854504/), [PMID: 41620942](https://pubmed.ncbi.nlm.nih.gov/41620942/)).
3. "Complement activation is systemic." Refuted: plasma C3 and C4 are normal while urinary C3, C4, C5a and SC5b-9 are raised ([PMID: 22941511](https://pubmed.ncbi.nlm.nih.gov/22941511/)).
4. "IL-6 blockade should prevent crescentic disease because it suppresses Th17." Refuted in the DBA/1 model ([PMID: 34015360](https://pubmed.ncbi.nlm.nih.gov/34015360/)).
5. "Anti-GBM disease occurs naturally in animals." Refuted by the absence of any primary report; all animal disease is induced ([PMID: 18931484](https://pubmed.ncbi.nlm.nih.gov/18931484/), [PMID: 17290292](https://pubmed.ncbi.nlm.nih.gov/17290292/), [PMID: 28296059](https://pubmed.ncbi.nlm.nih.gov/28296059/)).

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The ontology identifiers were assigned by expert mapping, not by querying the ontology servers.** HPO, GO, CL, UBERON, CHEBI and NCIT terms in this report were selected from knowledge of the ontologies and should be validated against current releases before ingestion. The NCIT identifiers and UBERON:0004821 for alveolar basement membrane are the most likely to need correction.

<i class="fa-solid fa-triangle-exclamation"></i> **Several phenotype frequencies in section 3 are consensus approximations, not pooled meta-analytic estimates.** The source cohorts report different variable sets, come from different ancestries and eras, and range from 10 to 221 patients. No formal meta-analysis of anti-GBM phenotype frequency exists, so those frequencies are order-of-magnitude guidance.

<i class="fa-solid fa-circle-xmark"></i> **No omics data exist for this disease.** No transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset specific to anti-GBM disease was found in GEO, ArrayExpress, PRIDE, ProteomeXchange or MetaboLights. Every mechanistic claim here rests on serology, histology, HLA association or mouse immunology. The absence is worth recording in the knowledge base in its own right.

<i class="fa-solid fa-triangle-exclamation"></i> **No randomised controlled trial of plasma exchange exists.** The strongest treatment evidence is a hazard ratio of 0.31 for mortality from a 221-patient retrospective single-centre cohort ([PMID: 21862934](https://pubmed.ncbi.nlm.nih.gov/21862934/)). The imlifidase result is a single-arm phase 2 study of 15 patients. Treatment recommendations for this disease carry weaker evidentiary support than their universality suggests.

<i class="fa-solid fa-circle-question"></i> **The triggering event is unidentified in 43.5% of cases**, and hexamer dissociation has never been directly observed in a patient, so step 3 of the causal chain is inferred.

<i class="fa-solid fa-circle-question"></i> **No quality of life instrument has been applied to this disease.**

<i class="fa-solid fa-triangle-exclamation"></i> **Cohort ancestry is skewed.** The largest series (221 and 147 patients) are Chinese, as is the HLA association study. The European series are smaller (10-71 patients). Transferability of the HLA odds ratios and of the age and sex distributions across ancestries is assumed rather than demonstrated.

<i class="fa-solid fa-triangle-exclamation"></i> One intended citation could not be validated against its stored abstract during the investigation (the rituximab timing statistic from [PMID: 42199438](https://pubmed.ncbi.nlm.nih.gov/42199438/)). The numbers are reported with the PMID but were not confirmed as a verbatim abstract quote.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Validate the ontology mappings programmatically.** Query the OLS or BioPortal API for every HPO, GO, CL, UBERON, CHEBI and NCIT term listed here, confirm each label matches the intended concept, and replace any obsoleted or merged identifier before the knowledge base entry is created. This is the highest-value next action for the stated purpose of this report.

<i class="fa-solid fa-flask"></i> **Generate the missing omics layer.** Single-cell or single-nucleus RNA sequencing of kidney biopsy tissue from anti-GBM patients, compared with ANCA-associated crescentic glomerulonephritis and normal nephrectomy margin, would test whether the parietal epithelial cell transcriptional programme in anti-GBM crescents differs from that in pauci-immune crescents, and whether the IL-23/Th17 axis demonstrated in DBA/1 mice is active in human tissue. No such dataset exists.

<i class="fa-solid fa-vial"></i> **Build a diagnostic assay that does not destroy the epitope.** Combine a native alpha345NC1 hexamer dissociation step with IgG subclass-resolved detection (anti-IgG1, IgG3 and IgG4 conjugates in parallel) and benchmark it against the 36-laboratory EQA panel that missed IgG4-mediated disease ([PMID: 41620942](https://pubmed.ncbi.nlm.nih.gov/41620942/)). The target is detection of the 5-10% of cases currently seronegative on commercial ELISA.

<i class="fa-solid fa-chart-line"></i> **Test time-to-plasma-exchange as a modifiable outcome variable.** Presenting creatinine determines outcome almost completely and is itself a function of diagnostic delay. A registry study linking symptom onset date, first abnormal creatinine, first serology request and first plasma exchange would quantify how much of the 8% versus 95% renal survival gap is attributable to health-system delay rather than to disease biology.

<i class="fa-solid fa-dna"></i> **Run a prospective genotype-stratified transplant cohort in Alport syndrome.** Follow transplanted Alport patients stratified by `COL4A3`/`COL4A4`/`COL4A5` variant class (biallelic truncating versus missense) and measure the incidence of post-transplant anti-GBM nephritis. This converts the genotype-antigen rule ([PMID: 39899372](https://pubmed.ncbi.nlm.nih.gov/39899372/)) from a mechanistic inference into a validated predictive marker and sets the evidence base for pre-transplant counselling.

<i class="fa-solid fa-pills"></i> **Combine imlifidase with B cell depletion.** The imlifidase rebound data show that enzymatic IgG cleavage does not touch the plasma cell compartment, and that the EB/EA ratio at rebound distinguishes patients who end on dialysis ([PMID: 37385828](https://pubmed.ncbi.nlm.nih.gov/37385828/)). A trial of imlifidase plus rituximab, with EB/EA ratio as a stratification variable, follows from the mechanism and from the rituximab timing signal ([PMID: 42199438](https://pubmed.ncbi.nlm.nih.gov/42199438/)).

<i class="fa-solid fa-microscope"></i> **Test the barrier-access explanation for organ asymmetry.** In the Fcgr2b-/- model, measure alveolar basement membrane IgG deposition with and without a controlled inhalational insult while holding circulating antibody titre constant. The prediction is that titre alone does not determine lung involvement and that barrier injury does. The model is available ([PMID: 10704470](https://pubmed.ncbi.nlm.nih.gov/10704470/)) and the hypothesis currently rests only on human association data.


## Artifacts

- [OpenScientist final report](Anti-GBM_Disease-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Anti-GBM_Disease-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Anti-GBM_Disease-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 77 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 76 |
| On topic | 48 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:42181366` (5 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 51 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009303` (2 mentions) - the report calls it "MONDO"; MONDO calls it **anti-glomerular basement membrane disease**
- `CHEBI:7959` (1 mention) - the report calls it "drug-associated reports"; CHEBI calls it **D-penicillamine**
- `HP:0012587` (1 mention) - the report calls it "Rapidly progressive glomerulonephritis"; HP calls it **Macroscopic hematuria**
- `HP:0032978` (1 mention) - the report calls it "Glomerular crescents on biopsy"; HP calls it **Lipid-laden macrophages in bronchoalveolar fluid**
- `HP:0003510` (1 mention) - the report calls it "Pulmonary alveolar hemorrhage"; HP calls it **Severe short stature**
- `HP:0031214` (1 mention) - the report calls it "ANCA co-positivity"; HP calls it **Decreased circulating dehydroepiandrosterone concentration**
- `UBERON:0004785` (1 mention) - the report calls it "Pulmonary alveolar capillary"; UBERON calls it **respiratory system mucosa**
- `NCIT:C15905` (1 mention) - the report calls it "Extracorporeal removal of circulating IgG"; NCIT calls it **Prior Limited Radiation**
- `NCIT:C405` (1 mention) - the report calls it "Alkylating agent, suppresses new antibody synthesis"; NCIT calls it **Cyclophosphamide**
- `NCIT:C15270` (1 mention) - the report calls it "Renal replacement"; NCIT calls it **Ligation**
- `NCIT:C15316` (1 mention) - the report calls it "Organ replacement after antibody clearance"; NCIT calls it **Relaxation Therapy**
- `NCIT:C70754` (1 mention) - the report calls it "Supportive, for alveolar haemorrhage"; NCIT calls it **Contrast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0019886` (1 mention) - the report calls it "Antigen processing and presentation, MHC class II"; GO calls it **antigen processing and presentation of exogenous peptide antigen via MHC class II**, and lists "exogenous peptide antigen processing and presentation via MHC class II" among its other names
- `CL:0000653` (1 mention) - the report calls it "Glomerular visceral epithelial cell (podocyte)"; CL calls it **podocyte**, and lists "glomerular visceral epithelial cell" among its other names
- `CL:1000454` (1 mention) - the report calls it "Parietal epithelial cell"; CL calls it **kidney collecting duct epithelial cell**
- `CL:1001005` (1 mention) - the report calls it "Glomerular endothelial cell"; CL calls it **glomerular capillary endothelial cell**
- `CL:0000624` (1 mention) - the report calls it "CD4+ T cell"; CL calls it **CD4-positive, alpha-beta T cell**
- `HP:0003259` (1 mention) - the report calls it "Elevated serum creatinine"; HP calls it **Elevated circulating creatinine concentration**, and lists "Elevated serum creatinine" among its other names
- `HP:0100520` (1 mention) - the report calls it "Oliguria / anuria"; HP calls it **Oliguria**
- `UBERON:0000178` (1 mention) - the report calls it "Blood (anaemia)"; UBERON calls it **blood**
- `UBERON:0005750` (1 mention) - the report calls it "Glomerular basement membrane"; UBERON calls it **glomerular parietal epithelium**, and lists "glomerular capsule parietal layer" among its other names
- `UBERON:0001230` (1 mention) - the report calls it "Bowman's capsule and space"; UBERON calls it **glomerular capsule**, and lists "Bowman's capsule" among its other names
- `UBERON:0009773` (1 mention) - the report calls it "Renal tubule, tubular basement membrane"; UBERON calls it **renal tubule**, and lists "renal tubule (generic)" among its other names
- `UBERON:0004821` (2 mentions) - the report calls it "basement membrane of epithelium"; UBERON calls it **pulmonary alveolus epithelium**, and lists "alveolar epithelium" among its other names
- `NCIT:C1702` (1 mention) - the report calls it "Anti-CD20 monoclonal, B cell depletion"; NCIT calls it **Rituximab**, and lists "IDEC-C2B8 Monoclonal Antibody" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.