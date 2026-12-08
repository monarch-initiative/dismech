---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-06T06:12:33.935732'
end_time: '2026-12-06T06:50:10.239693'
duration_seconds: 2256.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Meesmann Corneal Dystrophy
  mondo_id: MONDO:0007379
  category: Mendelian
  causal_genes: KRT12, KRT3
  omim_id: not recorded
  synonyms: MECD; juvenile epithelial of Meesmann corneal dystrophy; juvenile hereditary
    epithelial dystrophy of Meesmann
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
provider_job_id: 0edf66d2-89d2-49b7-b503-ec196c0fd844
provider_job_url: https://www.openscientist.io/job/0edf66d2-89d2-49b7-b503-ec196c0fd844
run_metadata:
  job_id: 0edf66d2-89d2-49b7-b503-ec196c0fd844
citation_count: 47
reference_validation:
  total_references: 51
  verified: 51
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 36
  quotes_valid: 36
  relevance_assessed: 51
  on_topic: 24
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 3
  labels_mismatched: 9
  mislabelled_terms:
  - term_id: HP:0000613
    reported_labels:
    - symptom
    ontology_label: Photophobia
  - term_id: HP:0009926
    reported_labels:
    - symptom
    ontology_label: Epiphora
  - term_id: HP:0000495
    reported_labels:
    - clinical sign
    ontology_label: Recurrent corneal erosions
  - term_id: HP:0007663
    reported_labels:
    - functional
    ontology_label: Reduced visual acuity
  - term_id: HP:0001131
    reported_labels:
    - sign
    ontology_label: Corneal dystrophy
  - term_id: GO:0005829
    reported_labels:
    - Cytosol (aggregate location)
    ontology_label: cytosol
  - term_id: UBERON:0001772
    reported_labels:
    - Corneal epithelium (anterior corneal epithelium is a synonym of this term, not
      a separate ID)
    ontology_label: corneal epithelium
  - term_id: CHEBI:27504
    reported_labels:
    - Phototherapeutic keratectomy, 193 nm excimer, with or without mitomycin C
    - adjunct to PTK
    ontology_label: mitomycin C
  - term_id: CHEBI:16684
    reported_labels:
    - cycloplegia
    ontology_label: atropine
  labels_variant: 2
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  - MGI
  - Chr11
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Meesmann Corneal Dystrophy
- **MONDO ID:** MONDO:0007379 (if available)
- **Causal gene(s):** KRT12, KRT3
- **OMIM:** not recorded
- **Synonyms:** MECD; juvenile epithelial of Meesmann corneal dystrophy; juvenile hereditary epithelial dystrophy of Meesmann
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Meesmann Corneal Dystrophy** covering all of the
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

# Meesmann corneal dystrophy (MONDO:0007379): a disease knowledge base report

## Summary

Meesmann corneal dystrophy (MECD, MONDO:0007379) is a rare autosomal dominant dystrophy of the corneal epithelium caused by heterozygous missense variants in two genes, **KRT12** (HGNC:6414, OMIM \*601687, 17q21.2) and **KRT3** (HGNC:6440, OMIM \*148043, 12q13.13). These encode the type I and type II keratins K12 and K3, which form the obligate heterodimer of the cornea-specific intermediate filament network. The research template recorded OMIM as "not recorded"; two entries exist and should be used, **#122100 (MECD1, KRT12)** and **#618767 (MECD2, KRT3)**, grouped under phenotypic series PS122100. The clinical hallmark is bilateral intraepithelial microcysts, with recurrent erosions, photophobia and epiphora in the symptomatic subset.

Three results define the mechanism. First, the pathogenic variants concentrate in two short overlap motifs of the keratin rod domain: 15 of 17 curated mutated residues (88%) fall in the 1A helix-initiation or 2B helix-termination motif, the surfaces that mediate head-to-tail filament elongation. Second, gnomAD v4 shows both genes are completely unconstrained for loss of function (KRT12 pLI = 3.55e-13, LOEUF = 1.105; KRT3 pLI = 3.14e-09, LOEUF = 0.989), and heterozygous *Krt12* null mice are clinically normal, so haploinsufficiency does not cause this disease. The mechanism is dominant negative. Third, the downstream pathology branches: the mutant filament network produces mechanical epithelial fragility and, in parallel, cytoplasmic keratin aggregates that trigger the unfolded protein response with CHOP and caspase 12 induction and a 17-fold rise in corneal epithelial apoptosis (P < 0.001), confirmed in human MECD cornea as well as in the humanized mouse.

The disease lives in the limbal epithelial stem cell compartment. Post-mortem histopathology of an eye grafted 10 years earlier showed the full MECD phenotype in the *donor* epithelium with an unaffected donor stroma, which places the defect in host limbal stem cells that repopulate the graft and refutes the older stromal hypothesis. That single observation explains why the whole treatment ladder, from lubricants through phototherapeutic keratectomy to penetrating keratoplasty, is palliative. ClinicalTrials.gov returns zero registered studies for MECD anywhere in the world, while allele-specific siRNA and CRISPR programmes with in vivo efficacy in humanized mice remain preclinical more than a decade after the first report.

---

## 1. Disease information

**Overview.** MECD is a non-progressive to slowly progressive bilateral dystrophy confined to the corneal epithelium. Slit-lamp examination with retroillumination shows myriad small, clear, round intraepithelial cysts, usually distributed from limbus to limbus and densest in the interpalpebral zone. Onset of the sign is in early childhood, often the first years of life. Roughly 30% of reported families are entirely asymptomatic; the rest report irritation, photophobia, epiphora and intermittent blurring from recurrent erosions, and a minority develop subepithelial fibrosis and visual loss.

**Identifiers.**

| Resource | Identifier |
|---|---|
| MONDO (umbrella) | MONDO:0007379 Meesmann corneal dystrophy |
| MONDO (gene-resolved) | MONDO:0020791 (MECD1, KRT12); MONDO:0032904 (MECD2, KRT3) |
| OMIM | #122100 (MECD1), #618767 (MECD2); phenotypic series PS122100 |
| Orphanet | ORPHA:98954 |
| MeSH | D053559 |
| UMLS | C0339277 |
| DOID | DOID:0060451 (umbrella); DOID:0080670 (MECD1) |
| NCIT | C84795 |
| MedGen | UID 83283; C5231499 (MECD1) |
| SNOMED CT | 1674008 |
| GARD | 9688 |
| ICD-9-CM | 371.51 |
| ICD-10 / ICD-10-CM | H18.5 / H18.52 |
| ICD-11 | 9A70.Y (from an ORDO cross-reference, not confirmed against icd.who.int) |

**Synonyms.** MECD; juvenile epithelial corneal dystrophy of Meesmann; juvenile hereditary epithelial dystrophy of Meesmann; Meesmann epithelial corneal dystrophy; Meesmann-Wilke dystrophy. Stocker-Holt dystrophy is a clinically overlapping variant described separately in older literature.

**Data provenance.** <i class="fa-solid fa-triangle-exclamation"></i> Everything in this report comes from aggregated disease-level resources and published case series. No individual-level patient record or EHR extract was available. Family-level data were re-abstracted from primary reports.

---

## 2. Etiology

**Causal factor.** A single heterozygous missense substitution in KRT12 or KRT3 is sufficient and, in the documented pedigrees, necessary. There is no infectious, toxic or nutritional contribution. One exception to the dominant pattern exists: a consanguineous family in which a **homozygous** KRT12 c.1181T>C p.Leu394Pro variant segregated with disease, outside the overlap motifs ([PMID: 41683752](https://pubmed.ncbi.nlm.nih.gov/41683752/)).

**Genetic risk factors.** The causal variants themselves are the risk factor. No susceptibility locus, GWAS signal or modifier gene has been reported for MECD. Family history is the only usable risk predictor.

**Environmental risk factors.** None established. Mechanical ocular surface load (rubbing, contact lens wear, dry eye) is a plausible modifier of erosion frequency given the mechanical branch of the mechanism, but no study has tested it. Age modifies expression: in a Saudi family, 6 of 7 affected individuals were aged 17 or older, read by the authors as incomplete penetrance or delayed expression ([PMID: 9467444](https://pubmed.ncbi.nlm.nih.gov/9467444/)).

**Protective factors.** <i class="fa-solid fa-circle-question"></i> None identified. No protective allele or modifier is known. One inference from population genetics: because both genes tolerate null alleles, reduction of K12 toward 50% of normal should be harmless, which is the rationale for allele-specific silencing rather than a naturally occurring protective state.

**Gene-environment interaction.** Not demonstrated. The asymptomatic homozygous p.Leu394Pro brother of a symptomatic proband shows that factors beyond genotype modulate expression, but the responsible factors were not identified.

---

## 3. Phenotypes

{{figure:plot_2.png|caption=Microcyst diameters and corneal epithelial thickness measured across published MECD imaging studies. Epithelial thickness in MECD (52 to 71 um) sits above the normal central corneal epithelium of about 50 to 55 um, maximal in the interpalpebral zone.}}

{{figure:plot_3.png|caption=Frequencies of in vivo confocal microscopy features in MECD. Epithelial microcysts, hyperreflective material and subepithelial nerve abnormalities were each present in 6 of 6 imaged patients from three families carrying KRT12 p.Leu132Val.}}

| Phenotype | Type | HPO term | Onset | Course | Frequency |
|---|---|---|---|---|---|
| Intraepithelial microcysts | clinical sign | HP:0200136 abnormal corneal epithelium morphology; HP:0007856 punctate opacification of the cornea | early childhood | stable to slowly progressive | near-complete penetrance in examined carriers |
| Photophobia | symptom | HP:0000613 | childhood to adulthood | episodic | common in symptomatic families |
| Epiphora | symptom | HP:0009926 | childhood to adulthood | episodic | common in symptomatic families |
| Recurrent corneal erosions | clinical sign | HP:0000495 | childhood onwards | episodic, relapsing | intermittent, less frequent than in epithelial recurrent erosion dystrophy |
| Reduced visual acuity | functional | HP:0007663 | second decade onwards | progressive in a minority | 4 of 11 examined in one severe L132P family |
| Corneal dystrophy (class) | sign | HP:0001131 | childhood | non-progressive in many (HP:0003680) | definitional |
| Subepithelial fibrosis, corneal vascularisation | sign | HP:0007957 corneal opacity | second to third decade | progressive | minority, severe genotypes |
| Secondary corneal amyloidosis | sign | no specific HPO term | late | progressive | single case report, KRT12 p.Arg431Pro |

**Severity and progression.** The sign is near-fully penetrant; the symptom burden is not. In a Danish family with a novel KRT12 variant, "All patients with microcysts were asymptomatic" ([PMID: 18245975](https://pubmed.ncbi.nlm.nih.gov/18245975/)). At the other end, a 30-member UK family carrying KRT12 p.Leu132Pro had cysts from infancy, subepithelial fibrosis in the second to third decade, superficial vascularisation, and among 11 examined affected individuals "four individuals were visually impaired (≤6/24 bilaterally) and one was blind (<6/60 bilaterally)" ([PMID: 23222558](https://pubmed.ncbi.nlm.nih.gov/23222558/)). Intrafamilial variation in the distribution of cysts is documented: a Vietnamese proband had "intraepithelial microcysts involving only the corneal periphery in each eye with clear central corneas", while "Three family members demonstrated similar intraepithelial microcysts, but with diffuse involvement, extended from limbus to limbus" ([PMID: 32308613](https://pubmed.ncbi.nlm.nih.gov/32308613/)).

{{figure:plot_4.png|caption=Ten genotyped MECD families ranked on an ordinal severity scale. Three of ten families are entirely asymptomatic despite visible microcysts, while the KRT12 p.Leu132Pro pedigree includes visually impaired and blind members.}}

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to a MECD cohort. The only quantitative functional data are visual acuities from individual pedigrees. Reported functional impact runs from none (asymptomatic carriers) to blindness in the severe L132P family. A 2008 review states the overall profile: "Although the disease is generally mild and affected individuals are often asymptomatic, some suffer from recurrent erosions leading to lacrimation, photophobia, and deterioration in visual acuity" ([PMID: 18806880](https://pubmed.ncbi.nlm.nih.gov/18806880/)).

---

## 4. Genetic and molecular information

{{figure:plot_1.png|caption=Curated MECD variants mapped onto the KRT12 and KRT3 proteins. Variants concentrate in the 1A helix-initiation and 2B helix-termination motifs, the head-to-tail overlap interfaces of the keratin rod domain.}}

**Causal genes.** KRT12 (NCBI Gene 3859, Ensembl ENSG00000187242, UniProt Q99456, 494 aa, chr17:40,861,303-40,867,223) and KRT3 (NCBI Gene 3850, Ensembl ENSG00000186442, UniProt P12035, 628 aa, chr12:52,789,685-52,796,117).

**Variant spectrum.** Across 15 primary reports, 20 distinct variants were curated: 10 in the KRT12 1A motif (M129T, M129V, Q130P, L132P, L132H, L132V, N133K, R135T, A137P, L140Q, residues 129 to 140), 4 in the KRT12 2B motif (E425K, I426S, Y429C, c.1288_1293delins), 1 in the KRT12 mid-rod (L394P, the only homozygous allele), 4 in the KRT3 2B motif (E498V, E498K, R503P, E509D, residues 498 to 509) and 1 in the KRT3 head domain (R84W). That is 18 of 20 (90%) in an overlap motif, and KRT12 outnumbers KRT3 by 15:5. A 2008 review counted "Seventeen mutations in KRT12 and two in KRT3 have been described so far" ([PMID: 18806880](https://pubmed.ncbi.nlm.nih.gov/18806880/)), the same bias.

**ClinVar audit.** Querying 310 ClinVar records across both genes gave 14 pathogenic or likely pathogenic small variants against 170 variants of uncertain significance (KRT12 n = 60, KRT3 n = 110). The P/LP set: KRT12 NM_000223.4 c.385A>G p.Met129Val, c.386T>C p.Met129Thr, c.395T>C p.Leu132Pro, c.399T>G p.Asn133Lys, c.403A>G p.Arg135Gly, c.404G>C p.Arg135Thr, c.404G>T p.Arg135Ile, c.419T>G p.Leu140Arg, c.427G>C p.Val143Leu, c.1285T>G p.Tyr429Asp; KRT3 NM_057088.3 c.1492G>A p.Glu498Lys, c.1493A>T p.Glu498Val, c.1508G>C p.Arg503Pro, c.1527G>T p.Glu509Asp. Adding these to the literature set gives 17 distinct mutated residues, 15 (88%) inside a 1A or 2B motif. **Arg135 of K12 carries three distinct substitutions** (Thr, Gly, Ile), more than any other residue, consistent with a CpG codon and with the residue itself being required for filament overlap. Eight of the 14 P/LP small variants have review status "no assertion criteria provided". Two alleles once treated as classic now carry conflicting classifications: KRT3 c.1525G>A p.Glu509Lys and KRT12 c.1181T>C p.Leu394Pro.

<i class="fa-solid fa-triangle-exclamation"></i> **Nomenclature caveat for the knowledge base.** Legacy papers number KRT12 alleles as c.410T>C (M129T) and c.428G>C (R135T), while ClinVar on NM_000223.4 numbers the identical changes c.386T>C and c.404G>C, a 24-nucleotide offset from a different transcript start. Both numbering systems appear in the literature cited here.

**Allele frequency.** Four classic alleles are absent from gnomAD v4 (1.46 million exomes): KRT12 p.Arg135Thr (17-40866783-C-G), KRT12 p.Leu132Pro (17-40866792-A-G), KRT3 p.Glu498Val (12-52791248-T-A), KRT3 p.Arg503Pro (12-52791233-C-G). Two alleles of debated status are present at low frequency: KRT12 p.Val143Leu (AC 1 / AN 1,461,888; AF 6.8e-7) and KRT3 p.Glu509Lys (AC 16 / AN 1,461,866; AF 1.09e-5).

**Constraint.**

| Metric | KRT12 | KRT3 | Haploinsufficiency zone |
|---|---|---|---|
| pLI | 3.55e-13 | 3.14e-09 | > 0.9 |
| LOEUF (oe_lof_upper) | 1.105 | 0.989 | < 0.35 |
| o/e LoF (observed/expected) | 0.857 (43/50.2) | 0.743 (34/45.8) | - |
| o/e missense | 0.940 (588/625.6) | 1.009 (828/820.6) | - |
| mis_z | 0.642 | -0.110 | - |
| syn_z | -0.127 | -1.251 | - |

{{figure:plot_5.png|caption=gnomAD v4 constraint, ClinVar classification spectrum and updated variant lollipop for KRT12 and KRT3. Both genes sit far outside the haploinsufficiency zone, the VUS burden exceeds the P/LP set by more than ten to one, and 15 of 17 mutated residues fall inside a helix overlap motif.}}

**Functional consequence.** Dominant negative. A single mutant subunit incorporated into the K3/K12 heterodimer blocks head-to-tail elongation of the filament. MECD "is an inherited eye disorder caused by dominant-negative mutations in either keratins K3 or K12, leading to mechanical fragility of the anterior corneal epithelium" ([PMID: 22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/)). In the same study, "mutation Leu132Pro was shown to be significantly more disruptive than the most common mutation, Arg135Thr, which is associated with typical, mild MECD", giving a genotype-severity gradient that tracks in vitro filament disruption.

**Somatic versus germline.** All reported variants are germline. One confirmed de novo case exists, a KRT12 exon 6 insertion/deletion with paternity confirmed by short tandem repeat genotyping: "We present a novel KRT12 mutation, representing the first de novo mutation and the first indel in KRT12 associated with MECD" ([PMID: 26788030](https://pubmed.ncbi.nlm.nih.gov/26788030/)). No somatic MECD has been described and the disease has no COSMIC relevance.

**Modifier genes, epigenetics, chromosomal abnormalities.** <i class="fa-solid fa-circle-xmark"></i> None reported. No methylation, histone or chromatin study of MECD exists. No aneuploidy, translocation or copy-number mechanism causes MECD; the 13 copy-number gains and 3 losses found over these loci in ClinVar are multi-gene CNVs unrelated to the dystrophy.

**Unexplained families.** A four-generation Chinese kindred with typical autosomal dominant MECD had no exon variant in either gene after sequencing six affected and eight unaffected members. The authors conclude the kindred "demonstrates that single mis-sense mutations may be sufficient but are not required in all individuals with the MECD phenotype" ([PMID: 23569037](https://pubmed.ncbi.nlm.nih.gov/23569037/)). Locus or regulatory heterogeneity therefore remains open.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> Not applicable in the causal sense. MECD is fully Mendelian. No toxin, radiation exposure, occupational exposure, pollutant, dietary factor, smoking or alcohol association has been reported, and CTD holds no MECD chemical-disease association. No infectious agent causes or triggers MECD; epithelial defects raise a theoretical risk of secondary microbial keratitis, but no series quantifies it. Ultraviolet exposure is relevant only as a surgical modality (193 nm excimer laser), not as a risk factor.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous missense substitution in the 1A helix-initiation or 2B helix-termination motif of KRT12 or KRT3 **leads to** translation of a structurally altered keratin monomer. *(Demonstrated: human genetics, 14 ClinVar P/LP alleles, 88% motif clustering.)*
2. Cornea-restricted expression of K12 and K3 **results in** the mutant protein being present only in corneal epithelium, which **leads to** an exclusively ocular phenotype. *(Demonstrated: GO:0061303 cornea development in camera-type eye is annotated to KRT12 by IMP, the experimental mutant-phenotype code.)*
3. The mutant monomer **is incorporated into** the obligate K3/K12 heterodimer, which **leads to** a defective head-to-tail overlap interface during filament elongation. *(Demonstrated in vitro: filament assembly assays, [PMID: 22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/).)*
4. The defective interface **results in** dominant-negative poisoning of the intermediate filament network and the appearance of cytoplasmic keratin aggregates. *(Demonstrated: "The K12-Leu132Pro mutation results in cytoplasmic keratin aggregates", [PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/).)* **The chain branches here.**

**Branch A, mechanical.**

5a. Loss of tensile cytoskeletal support **leads to** corneal epithelial cell fragility. *(Demonstrated: homozygous mutant mouse corneas "exhibited histological and ultrastructural epithelial cell fragility phenotypes", [PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/); Krt12 null mouse corneal epithelia "are fragile and can be removed by gentle rubbing of the eyes or brushing with a Microsponge", [PMID: 8977471](https://pubmed.ncbi.nlm.nih.gov/8977471/).)*

6a. Fragility under normal blink and rubbing shear **results in** cell lysis within the epithelial sheet. *(Inferred from the fragility phenotype combined with histology.)*

**Branch B, proteotoxic.**

5b. Keratin aggregates **lead to** proteotoxic stress with increased chaperone gene expression and induction of the apoptotic unfolded protein response markers CHOP and caspase 12. *(Demonstrated in mouse and confirmed in human MECD cornea, [PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/).)*

6b. UPR signalling **results in** a 17-fold increase in corneal epithelial apoptosis versus wild type (P < 0.001). *(Demonstrated, same source.)*

**Convergence.**

7. Lysed and apoptotic cells accumulate within the epithelium as intraepithelial microcysts of 7 to 145 um that migrate anteriorly, within an epithelium thickened to 52 to 71 um. *(Inferred from histology; the convergence step itself has not been directly demonstrated.)*
8. Microcysts "open spontaneously onto the ocular surface" **leading to** punctate erosions, photophobia (HP:0000613) and epiphora (HP:0009926) ([PMID: 29895083](https://pubmed.ncbi.nlm.nih.gov/29895083/)).
9. In a minority, repeated erosion over decades **results in** subepithelial fibrosis, superficial vascularisation, secondary amyloidosis and reduced visual acuity (HP:0007663). *(Demonstrated in the 30-member UK Leu132Pro pedigree, [PMID: 23222558](https://pubmed.ncbi.nlm.nih.gov/23222558/).)*

**Running alongside the whole chain:** host limbal epithelial stem cells (CL:4033093) carry the mutation and continuously resupply mutant progeny, which is why the dystrophy reappeared in donor epithelium 10 years after penetrating keratoplasty ([PMID: 9756454](https://pubmed.ncbi.nlm.nih.gov/9756454/)).

```dot
digraph mecd {
  rankdir=LR;
  "KRT12 / KRT3\n1A or 2B\nmissense" -> "Mutant keratin\nmonomer";
  "Mutant keratin\nmonomer" -> "K3/K12 heterodimer\nwith defective\noverlap interface";
  "K3/K12 heterodimer\nwith defective\noverlap interface" -> "Dominant-negative\nfilament poisoning\n+ cytoplasmic aggregates";
  "Dominant-negative\nfilament poisoning\n+ cytoplasmic aggregates" -> "Epithelial cell\nfragility";
  "Dominant-negative\nfilament poisoning\n+ cytoplasmic aggregates" -> "UPR: CHOP,\ncaspase 12";
  "Epithelial cell\nfragility" -> "Cell lysis";
  "UPR: CHOP,\ncaspase 12" -> "Apoptosis\n17-fold, P<0.001";
  "Cell lysis" -> "Intraepithelial\nmicrocysts\n7-145 um" [style=dashed];
  "Apoptosis\n17-fold, P<0.001" -> "Intraepithelial\nmicrocysts\n7-145 um" [style=dashed];
  "Intraepithelial\nmicrocysts\n7-145 um" -> "Rupture at surface\n= punctate erosion";
  "Rupture at surface\n= punctate erosion" -> "Photophobia\nHP:0000613";
  "Rupture at surface\n= punctate erosion" -> "Epiphora\nHP:0009926";
  "Rupture at surface\n= punctate erosion" -> "Subepithelial fibrosis,\nvascularisation,\nreduced acuity" [style=dashed];
  "Mutant limbal\nstem cells\nCL:4033093" -> "Dominant-negative\nfilament poisoning\n+ cytoplasmic aggregates";
  "Rupture at surface\n= punctate erosion" -> "Mutant limbal\nstem cells\nCL:4033093" [label="resupply", style=dashed];
}
```

{{figure:plot_7.png|caption=The MECD causal chain with its two branches. A single filament lesion produces mechanical epithelial fragility and proteotoxic UPR-driven apoptosis in parallel; both converge on microcyst formation, and the mutant limbal stem cell reservoir reloads the chain after any surface treatment.}}

**Molecular pathways.** The disease runs through protein-folding quality control rather than through a signalling cascade such as Wnt, MAPK or PI3K-AKT. Relevant process terms: GO:0034976 response to endoplasmic reticulum stress, GO:0030968 endoplasmic reticulum unfolded protein response, GO:0006986 response to unfolded protein, GO:0006915 apoptotic process, GO:0097193 intrinsic apoptotic signaling pathway. These are mechanism terms, not current gene annotations.

**Protein dysfunction.** Misassembly and aggregation of an obligate heterodimeric intermediate filament. The ultrastructural correlate is the "peculiar substance": electron-dense fibrillogranular material that "appeared to be derived from the tonofilaments and was in close relation to the desmosomes" ([PMID: 6979375](https://pubmed.ncbi.nlm.nih.gov/6979375/)). This ties the 1975 to 1982 era ultrastructure directly to the 2016 molecular work.

**GO annotation of the two genes.** KRT12 carries 11 GO terms and KRT3 carries 10, and every one of them is structural or differentiation-related. KRT12 biological process: GO:0061303 cornea development in camera-type eye (IMP), GO:0045109 intermediate filament organization (IBA), GO:0030855 epithelial cell differentiation (IBA), GO:0002009 morphogenesis of an epithelium (IBA), GO:0007601 visual perception (TAS). Cellular component: GO:0045095 keratin filament (IBA), GO:0005856 cytoskeleton (IBA), GO:0005829 cytosol (IEA), GO:0070062 extracellular exosome (HDA). Molecular function: GO:0005198 structural molecule activity (IEA), GO:0030280 structural constituent of skin epidermis (IBA). KRT3 adds GO:0045104 intermediate filament cytoskeleton organization (IMP), GO:0031424 keratinization (IBA), GO:0005882 intermediate filament (NAS), GO:0005515 protein binding (IPI), and carries GO:0030855 by ISS only.

<i class="fa-solid fa-lightbulb"></i> Neither gene has an enzymatic, signalling, transport or transcriptional annotation. There is no second job whose loss could explain the phenotype, so the pathophysiology has to run entirely through filament architecture and the cell's reaction to misassembled protein. KRT3's annotations are weaker throughout (ISS for differentiation, NAS for filament localisation), which mirrors the model organism gap described in section 15.

**Metabolic, immune and biochemical changes.** Raised intracellular glycogen in affected epithelium is documented histochemically (PAS-positive, diastase-sensitive material). No enzyme deficiency, receptor dysfunction or ion channel defect is involved. No autoimmune or inflammatory mechanism has been demonstrated; inflammation when present is secondary to erosion.

**Molecular profiling.** RNA-seq and qRT-PCR on humanized Krt12-Leu132Pro mouse cornea showed an altered keratin expression profile and increased chaperone gene expression; mass spectrometry and immunohistochemistry on human MECD cornea showed the same altered keratin profile and elevated UPR markers ([PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/)). <i class="fa-solid fa-circle-xmark"></i> No MECD metabolomics, lipidomics, single-cell, spatial transcriptomics, multi-omics or CRISPR/RNAi screen dataset exists.

---

## 7. Anatomical structures affected

| Level | Structure | Ontology term |
|---|---|---|
| Organ | Cornea, both eyes | UBERON:0000964 |
| Tissue | Corneal epithelium (anterior corneal epithelium is a synonym of this term, not a separate ID) | UBERON:0001772 |
| Tissue, secondary | Bowman's layer; anterior corneal stroma in late fibrotic cases | UBERON:0004370; UBERON:0001777 |
| Cell | Corneal epithelial cell | CL:0000575 |
| Cell | Limbal epithelial stem cell | CL:4033093 |
| Subcellular | Keratin filament | GO:0045095 |
| Subcellular | Intermediate filament; cytoskeleton | GO:0005882; GO:0005856 |
| Subcellular | Cytosol (aggregate location) | GO:0005829 |

**Primary organ.** The eye, specifically the corneal epithelium. **Secondary involvement.** The sub-basal nerve plexus is abnormal in 6 of 6 imaged patients ([PMID: 30535821](https://pubmed.ncbi.nlm.nih.gov/30535821/)), with independent reports of a "fragmented appearance of the subbasal nerve plexus" ([PMID: 16015084](https://pubmed.ncbi.nlm.nih.gov/16015084/)) and of a subepithelial nervous plexus that "was not visible due to regional hyperreflectivity" ([PMID: 22737341](https://pubmed.ncbi.nlm.nih.gov/22737341/)).

<i class="fa-solid fa-circle-xmark"></i> **No other organ or body system is involved.** MECD is not syndromic. Corneal endothelium, lens, retina and optic nerve are normal. The cardiovascular, nervous, digestive, respiratory and endocrine systems are unaffected.

**Lateralization.** Bilateral and broadly symmetric, though cyst density can differ between eyes and between central and peripheral cornea within one patient.

---

## 8. Temporal development

**Onset.** Childhood, frequently the first years of life; cysts have been documented from infancy in the severe UK L132P pedigree. Onset is insidious. Orphanet records childhood onset.

**Stages.**

| Stage | Features | Typical timing |
|---|---|---|
| Early | Microcysts visible on retroillumination, asymptomatic | infancy to first decade |
| Intermediate | Intermittent erosions, photophobia, epiphora; thickened epithelium on AS-OCT | second to third decade |
| Advanced (minority) | Subepithelial fibrosis, superficial vascularisation, reduced acuity, secondary amyloidosis | third decade onwards |

**Progression rate.** Slow and variable. HPO annotates HP:0003680 nonprogressive to OMIM:122100, which matches the asymptomatic families and conflicts with the fibrotic minority. Both patterns are real; the determinant is largely the specific allele. In vivo confocal microscopy shows age-dependent change within families: "A clear zone was seen in the younger generation, whereas mild subepithelial opacity was seen in the older generation", with hyperreflective degenerate cells closer to the basal layer in older patients ([PMID: 24099278](https://pubmed.ncbi.nlm.nih.gov/24099278/)).

**Course pattern.** Chronic and lifelong, with episodic erosions superimposed. **Remission.** Spontaneous remission of the sign does not occur. Treatment-induced clearance is temporary: "complete recurrence of the intraepithelial cysts were observed after 1 year with visual acuity dropping due to residual refractive error" after photorefractive keratectomy ([PMID: 28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/)).

**Critical periods.** <i class="fa-solid fa-lightbulb"></i> No developmental window of vulnerability is known. Because the limbal stem cell population carries the mutation for life, the therapeutic window for an allele-specific agent is open at any age, and the relevant constraint is accumulated fibrosis rather than developmental timing.

---

## 9. Inheritance and population

**Prevalence.** Orphanet records < 1 per 1,000,000 worldwide. <i class="fa-solid fa-triangle-exclamation"></i> This is the only quantitative epidemiological figure available and is almost certainly an undercount: about 30% of reported families are asymptomatic and the sign is found incidentally at slit lamp. **Incidence.** Not reported.

**Inheritance.** Autosomal dominant (HP:0000006), with one documented family in which the allele behaved recessively. **Penetrance.** The microcyst sign is near-complete in carriers examined by slit lamp. One Saudi family showed delayed or incomplete penetrance: "All but one of the seven affected individuals were aged 17 years or older. Our findings are consistent with previous reports of an autosomal dominant pattern of inheritance, with probable incomplete penetrance or delayed onset of phenotypic expression" ([PMID: 9467444](https://pubmed.ncbi.nlm.nih.gov/9467444/)). **Expressivity.** Highly variable both between and within families.

**Anticipation.** Not applicable; MECD has no repeat expansion. **Germline mosaicism.** Not reported. **De novo rate.** One confirmed de novo case ([PMID: 26788030](https://pubmed.ncbi.nlm.nih.gov/26788030/)).

**Founder effect.** <i class="fa-solid fa-circle-check"></i> Documented. KRT12 p.Arg135Thr in a German kindred shares a common haplotype with the original kindred described by Meesmann, established with an intragenic microsatellite in KRT12 intron 3 plus flanking markers: "These results strongly imply that R135T represents an ancestral mutation in the German population" ([PMID: 10644419](https://pubmed.ncbi.nlm.nih.gov/10644419/)).

**Consanguinity.** Relevant in one family only: first-cousin parents heterozygous for KRT12 p.Leu394Pro with a homozygous symptomatic son and a homozygous asymptomatic son ([PMID: 41683752](https://pubmed.ncbi.nlm.nih.gov/41683752/)). **Carrier frequency.** Not applicable to a dominant disease; the classic alleles are absent from 1.46 million gnomAD exomes.

**Populations and geography.** Reported pedigrees span German, Swiss, Danish, Polish, UK, American, Saudi, Japanese, Chinese, Taiwanese and Vietnamese ancestry. No population has a documented excess beyond the German R135T founder haplotype. **Sex ratio.** 1:1, as expected for an autosomal dominant trait; no sex bias is reported. **Age distribution.** All ages from infancy, since the condition is lifelong and not life-shortening.

---

## 10. Diagnostics

**Primary test.** Slit-lamp biomicroscopy with retroillumination and fluorescein staining, which shows the bilateral intraepithelial microcysts. Diagnosis is clinical, confirmed by genetics.

**Imaging triad.** <i class="fa-solid fa-microscope"></i> Three measurable features define MECD non-invasively.

| Measure | Value | Source |
|---|---|---|
| Epithelial thickness, AS-OCT | "hyperreflectivity and high corneal epithelial layer thickness (mean, 64.8μm) in all individuals tested (3/3)" | [PMID: 30535821](https://pubmed.ncbi.nlm.nih.gov/30535821/) |
| Epithelial thickness, interpalpebral | "proband: 52-68 µm and father's proband: 55-71 µm" with a slightly thinned total cornea | [PMID: 39941522](https://pubmed.ncbi.nlm.nih.gov/39941522/) |
| Epithelial thickness, maximum | 70 and 68 um, total corneal thickness 733 and 749 um | [PMID: 35170649](https://pubmed.ncbi.nlm.nih.gov/35170649/) |
| Microcyst diameter, IVCM | 48-145 um; 6.8-41.4 um; 12-32 um across three series | [PMID: 16015084](https://pubmed.ncbi.nlm.nih.gov/16015084/), [PMID: 22737341](https://pubmed.ncbi.nlm.nih.gov/22737341/), [PMID: 39941522](https://pubmed.ncbi.nlm.nih.gov/39941522/) |
| IVCM feature frequency | "multiple epithelial microcysts and hyperreflective materials (6/6), subepithelial nerve abnormalities (6/6), tiny punctate hyperreflective material (6/6), and needle-like hyperreflective materials (4/6)" | [PMID: 30535821](https://pubmed.ncbi.nlm.nih.gov/30535821/) |

Normal central corneal epithelium is about 50 to 55 um, so MECD epithelium is thickened, maximally in the interpalpebral zone. Confocal microscopy detected cystic lesions in 9 of 13 (69.2%) patients across mixed cystic corneal disorders, and the authors note it "is not as sensitive as biomicroscopy in detecting cystic lesions in certain corneal conditions" ([PMID: 9544636](https://pubmed.ncbi.nlm.nih.gov/9544636/)), so a negative confocal scan does not exclude the diagnosis. AS-OCT findings across six dystrophy types "correlated well with the histological descriptions in the literature and provided additional information to the slit lamp examination, especially with respect to the exact location of the alterations" ([PMID: 30539228](https://pubmed.ncbi.nlm.nih.gov/30539228/)).

**Histopathology and ultrastructure.** Cysts contain cellular debris and PAS-positive, diastase-sensitive glycogen; the epithelial basement membrane is markedly thickened; electron microscopy shows the tonofilament-derived "peculiar substance" near desmosomes ([PMID: 6979375](https://pubmed.ncbi.nlm.nih.gov/6979375/)). <i class="fa-solid fa-scale-balanced"></i> A second ultrastructural report found no abnormal glycogen and no peculiar substance, and instead described "electron dense bodies in the cytoplasm of the basal epithelial cells ... similar to lysosomes" that in superficial layers "were engulfed by vacuoles that gradually increased in number and size to fill the cytoplasm and, finally, destroyed the most superficial cells" ([PMID: 1078975](https://pubmed.ncbi.nlm.nih.gov/1078975/)). The two descriptions have not been reconciled.

**Genetic testing.** Targeted sequencing of KRT12 exons 1 and 6 plus KRT3 exon 7 resolves most cases, because two short protein segments (KRT12 129-143 and 425-430, KRT3 498-509) hold nearly every confirmed allele. A corneal dystrophy gene panel or exome sequencing is appropriate when the phenotype is ambiguous. An Australian cohort of 44 families reached a likely molecular diagnosis in 70.5% by gene candidate and exome sequencing, and "The detection rate was significantly higher among probands with a family history of corneal dystrophy (15/16, 93.8%) than those without (16/28, 57.1%, p = .015)" ([PMID: 35985662](https://pubmed.ncbi.nlm.nih.gov/35985662/)).

<i class="fa-solid fa-circle-xmark"></i> Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no role in MECD. Whole genome sequencing adds value only for the mutation-negative families, where regulatory or deep intronic variation is the remaining hypothesis.

**Laboratory tests, biomarkers, electrophysiology, functional tests.** <i class="fa-solid fa-circle-xmark"></i> None. No blood, urine, enzyme or circulating biomarker exists for MECD. No electrophysiological test is relevant. Omics-based diagnostics (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy) are not used clinically for this disease.

**Clinical criteria.** The IC3D classification, third edition published February 2024, provides the standard template for MECD alongside 21 other dystrophies, each with an evidence category from 1 (most evidence) to 4 (least). "The IC3D third edition provides a current summary of corneal dystrophy information" and includes a corneal dystrophy management table ([PMID: 38359414](https://pubmed.ncbi.nlm.nih.gov/38359414/)). Clinical-histopathological concordance across 182 non-Fuchs corneal dystrophy specimens was 71.4% overall with Cohen kappa 0.84, and "most epithelial dystrophies showed high concordance" ([PMID: 43085936](https://pubmed.ncbi.nlm.nih.gov/43085936/)).

**Differential diagnosis.**

| Condition | Distinguishing feature |
|---|---|
| Epithelial basement membrane dystrophy | maps and fingerprints from aberrant basement membrane, with epithelial thinning; erosions facultative ([PMID: 29895083](https://pubmed.ncbi.nlm.nih.gov/29895083/)) |
| Epithelial recurrent erosion dystrophy | obligate recurrent erosions in the first decades; COL17A1 defect in the hemidesmosome ([PMID: 29895083](https://pubmed.ncbi.nlm.nih.gov/29895083/)) |
| Lisch epithelial corneal dystrophy | HR-OCT shows "normal thickness epithelial hyperreflectivity of involved cornea without stromal involvement, along with sharply demarcated borders of unaffected tissue", against the 52-71 um thickened epithelium of MECD; whorled linear pattern; MCOLN1, autosomal dominant ([PMID: 26764880](https://pubmed.ncbi.nlm.nih.gov/26764880/), [PMID: 38359414](https://pubmed.ncbi.nlm.nih.gov/38359414/)) |
| Gelatinous drop-like corneal dystrophy | subepithelial deposits; listed among epithelial dystrophies in IC3D ([PMID: 30776844](https://pubmed.ncbi.nlm.nih.gov/30776844/)) |
| Nonfamilial anterior corneal dystrophy | basement membrane excrescences and intense basal cell oedema "but no intraepithelial cysts" ([PMID: 378081](https://pubmed.ncbi.nlm.nih.gov/378081/)) |
| Ocular surface squamous neoplasia | the referral mistake made for Lisch dystrophy; HR-OCT resolves it ([PMID: 26764880](https://pubmed.ncbi.nlm.nih.gov/26764880/)) |

**Screening.** <i class="fa-solid fa-circle-xmark"></i> No newborn or population screening programme exists and none is warranted given the prevalence and the benign course in most carriers. Cascade slit-lamp examination of first-degree relatives is the practical approach, with targeted single-variant testing once the family allele is known.

---

## 11. Outcome and prognosis

**Survival and mortality.** <i class="fa-solid fa-circle-check"></i> Normal life expectancy. MECD causes no mortality and no systemic morbidity. Survival rate, life expectancy reduction, mortality rate and disease-specific mortality are not applicable.

**Morbidity.** Morbidity is ocular and ranges from zero to blindness. In the most severely affected published pedigree, "four individuals were visually impaired (≤6/24 bilaterally) and one was blind (<6/60 bilaterally)" of 11 examined ([PMID: 23222558](https://pubmed.ncbi.nlm.nih.gov/23222558/)). In three of ten genotyped families, all carriers were asymptomatic. GBD does not report MECD separately.

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No validated instrument has been applied to a MECD cohort. This is a specific, fillable gap.

**Complications.** Recurrent erosion with pain and photophobia; subepithelial fibrosis; superficial corneal vascularisation; amblyopia where high refractive error coexists (a 10-year-old presented with "bilateral visual loss, diffuse corneal epithelial microcystic changes, high myopia and amblyopia", [PMID: 22737341](https://pubmed.ncbi.nlm.nih.gov/22737341/)); secondary corneal amyloidosis, reported once in a patient carrying a novel KRT12 c.1292G>C p.Arg431Pro whose similarly affected father had no amyloidosis, where "SCA may develop as a rare complication in patients with long-standing MCD, potentially complicating the diagnosis" ([PMID: 42053878](https://pubmed.ncbi.nlm.nih.gov/42053878/)); co-occurring lattice corneal dystrophy with no genetic explanation in one KRT3 p.Glu498Lys case ([PMID: 33346999](https://pubmed.ncbi.nlm.nih.gov/33346999/)).

**Recovery.** Erosions heal. The dystrophy does not resolve. After phototherapeutic keratectomy across corneal dystrophies in general, "In 22 of 26 eyes (84.6%) there was an improvement in spectacle-corrected visual acuity after 6 to 12 months. This improvement remained stable in 18 eyes (69.2%)", and in 8 of 8 eyes treated for recurrent erosions "the erosions healed shortly after treatment and did not recur" over a mean 37 months ([PMID: 9574743](https://pubmed.ncbi.nlm.nih.gov/9574743/)). For MECD specifically, cyst recurrence within a year after photorefractive keratectomy is documented ([PMID: 28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/)).

**Prognostic factors.** The strongest predictor is the specific allele: Leu132Pro "was shown to be significantly more disruptive than the most common mutation, Arg135Thr, which is associated with typical, mild MECD" ([PMID: 22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/)), and the clinical phenotypes follow. Position in the 1A motif at residue 132 marks the severe end. <i class="fa-solid fa-circle-xmark"></i> No molecular prognostic biomarker has been validated.

---

## 12. Treatment

{{figure:plot_6.png|caption=The MECD treatment ladder with supporting PMIDs, alongside the graft recurrence schematic. Every rung from observation through keratoplasty is palliative, because mutant host limbal stem cells repopulate the treated surface. Allele-specific silencing and editing sit outside the ladder and remain preclinical.}}

| Rung | Intervention | NCIT intervention term | Evidence |
|---|---|---|---|
| 1 | Observation in asymptomatic carriers | C64264 watchful waiting | ~30% of reported families ([PMID: 18245975](https://pubmed.ncbi.nlm.nih.gov/18245975/)) |
| 2 | Ocular lubricants, hypertonic agents, cycloplegia | C1861 ophthalmic solution; C1485 cycloplegic agent | [PMID: 19741557](https://pubmed.ncbi.nlm.nih.gov/19741557/), [PMID: 29895083](https://pubmed.ncbi.nlm.nih.gov/29895083/) |
| 3 | Therapeutic bandage contact lens | C50062 contact lens | controlled an unusually severe case without surgery ([PMID: 19741557](https://pubmed.ncbi.nlm.nih.gov/19741557/)) |
| 4 | Epithelial debridement, epithelial delaminator | C15329 debridement | [PMID: 21540634](https://pubmed.ncbi.nlm.nih.gov/21540634/), [PMID: 18059516](https://pubmed.ncbi.nlm.nih.gov/18059516/) |
| 5 | Phototherapeutic keratectomy, 193 nm excimer, with or without mitomycin C (CHEBI:27504) | C15401 laser surgery | [PMID: 9574743](https://pubmed.ncbi.nlm.nih.gov/9574743/), [PMID: 21540634](https://pubmed.ncbi.nlm.nih.gov/21540634/), [PMID: 28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/) |
| 6 | Lamellar keratoplasty or DALK | C157751 keratoplasty | [PMID: 30776844](https://pubmed.ncbi.nlm.nih.gov/30776844/), [PMID: 19741557](https://pubmed.ncbi.nlm.nih.gov/19741557/) |
| 7 | Penetrating keratoplasty | C157751 keratoplasty | documented recurrence in donor epithelium at 10 years ([PMID: 9756454](https://pubmed.ncbi.nlm.nih.gov/9756454/)) |
| 8 | Allele-specific siRNA (sshLNP), CRISPR SNP-derived PAM editing, limbal stem cell replacement | C2191 small interfering RNA; C17262 gene therapy; C15431 stem cell transplantation | preclinical only, 0 registered trials |

**Pharmacotherapy.** No disease-modifying drug exists. Treatment is lubrication, cycloplegia for pain and, where erosion is active, a bandage lens. "Palliative treatment includes ocular lubricants, cycloplegia, and therapeutic contact lenses. In severe cases, management with epithelial debridement, phototherapeutic keratectomy, and lamellar keratoplasty has been advocated" ([PMID: 19741557](https://pubmed.ncbi.nlm.nih.gov/19741557/)). Pharmacogenomics is not applicable. CHEBI terms for agents in use: mitomycin C CHEBI:27504 (adjunct to PTK), atropine CHEBI:16684 (cycloplegia), hyaluronate (lubricant and siRNA vehicle).

**Refractive surgery.** <i class="fa-solid fa-scale-balanced"></i> Conflicting evidence. A systematic review of 173 eyes from 94 patients concluded "Photorefractive keratectomy was not indicated in Meesmann and Avellino dystrophy" ([PMID: 33149045](https://pubmed.ncbi.nlm.nih.gov/33149045/)), and PRK with mitomycin C was followed by complete cyst recurrence at 1 year ([PMID: 28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/)). Against that, a single MECD patient treated with thick-flap femtosecond LASIK for high myopia reached 20/25 and 20/20 uncorrected at 30 months: "myopia was successfully treated with thick flap femto-LASIK without complications or ectasia" ([PMID: 35170649](https://pubmed.ncbi.nlm.nih.gov/35170649/)). One case does not generalise.

**Advanced therapeutics.** <i class="fa-solid fa-dna"></i> The allele-specific nucleic acid programme is the most developed. The lead siRNA against KRT12 p.Arg135Thr had "an IC(50) of thirty picomolar, showed no keratin off-target effects or activation of TLR3 in the concentration ranges tested" ([PMID: 23233254](https://pubmed.ncbi.nlm.nih.gov/23233254/)). In primary limbal epithelial stem cells from patients carrying K12-Leu132Pro, "an allele-specific knockdown of 63% of the endogenous mutant allele was observed without effect on wild-type allele expression" ([PMID: 24801514](https://pubmed.ncbi.nlm.nih.gov/24801514/)). The latest formulation, siRNA complexed with silicon-stabilized hybrid lipid nanoparticles and "applied topically twice daily for seven days, results in restoration of corneal thickness in a humanized mouse model (Krt12+/hL132P) for MECD" ([PMID: 41110473](https://pubmed.ncbi.nlm.nih.gov/41110473/)). A parallel CRISPR/Cas9 approach exploits a mutation-derived novel PAM: after in vivo delivery, "Sequence analysis of corneal genomic DNA revealed non-homologous end-joining repair resulting in frame-shifting deletions within the mutant KRT12 allele" ([PMID: 26289666](https://pubmed.ncbi.nlm.nih.gov/26289666/)). Gene-based approaches to ocular surface disease including "CRISPR/Cas9 genome editing ... for disease modelling and/or gene therapy for ... Meesmann's epithelial corneal dystrophy" are reviewed in [PMID: 37192706](https://pubmed.ncbi.nlm.nih.gov/37192706/).

**Trials.** <i class="fa-solid fa-circle-xmark"></i> ClinicalTrials.gov API v2, queried 2026-12-06, returned 0 studies for "Meesmann corneal dystrophy", 0 for "corneal dystrophy KRT12", and the single hit for the bare string "Meesmann" (NCT02790970) is an unrelated depression trial. No NCT identifier exists for any MECD therapy.

**Treatment outcomes and adverse events.** PTK response rates are drawn from mixed dystrophy cohorts (84.6% acuity improvement at 6 to 12 months, 69.2% stable; mean hyperopic refractive shift +2.55 ± 2.16 D; no case of reduced spectacle-corrected acuity attributable to treatment, [PMID: 9574743](https://pubmed.ncbi.nlm.nih.gov/9574743/)). The characteristic adverse outcome in MECD is recurrence rather than a drug toxicity. FAERS holds no MECD-specific signal because no drug is indicated.

**Treatment strategy.** Escalate by symptom, not by sign. Asymptomatic carriers need no intervention. The algorithm runs lubrication, then bandage lens, then debridement, then PTK (repeatable, postponing grafting), then lamellar or penetrating keratoplasty. PTK achieves three things depending on diagnosis: removal of superficial opacities, regularisation of the surface, and improved epithelial adherence ([PMID: 21540634](https://pubmed.ncbi.nlm.nih.gov/21540634/)). Because the limbal reservoir reloads the disease, the genotype-guided options with curative potential are allele-specific silencing or editing delivered to the limbal compartment, and limbal stem cell replacement, which an epithelial dystrophy review raises explicitly: "Due to the origin of the disease in the epithelial stem cells at the limbus, the replacement of these cells can also be discussed" ([PMID: 30776844](https://pubmed.ncbi.nlm.nih.gov/30776844/)).

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-xmark"></i> Not possible for an inherited dominant condition other than through reproductive choice. No vaccination, dietary or lifestyle measure is relevant. Preimplantation genetic testing and prenatal testing are technically feasible once a family variant is known, but the benign course in most carriers makes them hard to justify clinically, and no guideline recommends them for MECD.

**Secondary prevention.** Cascade slit-lamp examination of first-degree relatives detects carriers early, and targeted single-variant testing confirms. Early detection does not change management for an asymptomatic carrier, so the benefit is counselling and avoidance of misdiagnosis as ocular surface squamous neoplasia or microbial keratitis.

**Tertiary prevention.** Avoidance of unnecessary refractive surgery in known MECD carriers is the single actionable measure, given the documented cyst recurrence after PRK ([PMID: 28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/)) and the systematic review conclusion that PRK is not indicated in MECD ([PMID: 33149045](https://pubmed.ncbi.nlm.nih.gov/33149045/)). Lubrication to reduce erosion frequency, and prompt treatment of erosions to limit fibrosis, are supportive measures without MECD-specific trial evidence.

**Genetic counselling.** 50% transmission risk per pregnancy for a heterozygous parent. The counselling message has to carry the sign-symptom dissociation: a child who inherits the allele will almost certainly show microcysts, and has roughly a one in three chance, on published family data, of never being troubled by them. Severity counselling can be allele-informed, with p.Leu132Pro at the severe end and p.Arg135Thr at the typical mild end. The one consanguineous family on record shows that two heterozygous carriers can produce a homozygous child, whose phenotype in that family ranged from symptomatic to asymptomatic ([PMID: 41683752](https://pubmed.ncbi.nlm.nih.gov/41683752/)).

**Immunization, public health, environmental intervention, prophylaxis.** <i class="fa-solid fa-circle-xmark"></i> Not applicable.

---

## 14. Other species and natural disease

**Taxonomy.** Human, *Homo sapiens* (NCBI:txid9606) is the only species with documented MECD. House mouse *Mus musculus* (NCBI:txid10090) is the experimental species.

**Orthologues.** Mouse *Krt12* is MGI:96687, chromosome 11, Chr11:99,306,492-99,313,085 (minus strand, GRCm39), human NCBI Gene 3859. <i class="fa-solid fa-triangle-exclamation"></i> **There is no mouse *Krt3* gene in MGI**; the rodent K3 locus is a pseudogene. This is a structural limit on the field, not a gap in curation.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> None. OMIA has no entry linking any keratin gene to corneal dystrophy in a non-human species, and OMIA:000230 corneal dystrophy in dog, cat and rabbit lists no causal gene. A veterinary review notes that "corneal dystrophy is imprecisely applied to any corneal opacity and to multiple poorly characterized histologic abnormalities of the cornea in animals", and that instances in pet dogs, cats and Dutch belted rabbits "lack complete phenotyping or genotyping" ([PMID: 33287658](https://pubmed.ncbi.nlm.nih.gov/33287658/)). The best-characterised rabbit corneal dystrophy has "Small clusters of 8 to 16 nm diameter curly fibers identified by transmission electron microscopy ... consistent with Thiel-Behnke (TBCD) subtype of epithelial-stromal transforming growth factor β-induced dystrophies", not MECD. No VBO breed term applies to MECD.

**Comparative biology.** The K3/K12 obligate heterodimer and the cornea-restricted expression of K12 are conserved between human and mouse, which is what makes the humanized knock-in approach work. The absence of a functional mouse *Krt3* means the type II partner of the pair diverged in rodents, so cross-species inference about MECD2 is limited to the shared heterodimer logic.

**Transmission.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. MECD is not infectious and has no zoonotic dimension or cross-species susceptibility.

---

## 15. Model organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| *Krt12*-null mouse (Krt12-tm1Wwk, JAX strain 022813) | knockout, mammalian | Homozygous nulls have fragile corneal epithelia; **heterozygotes clinically normal** | [PMID: 8977471](https://pubmed.ncbi.nlm.nih.gov/8977471/) |
| Krt12+/hL132P humanized knock-in | knock-in, humanized | Cytoplasmic keratin aggregates, altered keratin profile, raised chaperones, CHOP and caspase 12, 17-fold apoptosis; **no slit-lamp microcysts** | [PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/), [PMID: 41110473](https://pubmed.ncbi.nlm.nih.gov/41110473/) |
| Krt12-tm2(rtTA)Wwk (MGI:3583535), Krt12-tm3(cre)Wwk (MGI:3624816) | inducible driver lines | Not disease models; corneal epithelium-specific inducible expression and conditional gene ablation | [PMID: 17001198](https://pubmed.ncbi.nlm.nih.gov/17001198/), [PMID: 20724850](https://pubmed.ncbi.nlm.nih.gov/20724850/) |
| Patient-derived limbal epithelial stem cell cultures | primary human in vitro | Express the endogenous mutant allele; used for allele-specific knockdown | [PMID: 24801514](https://pubmed.ncbi.nlm.nih.gov/24801514/) |
| Keratin filament assembly assays in cultured cells | in vitro | Rank mutation severity (L132P > R135T) | [PMID: 22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/) |

MGI annotates *Krt12* with the phenotype summary "Homozygous null mutants display abnormal and fragile corneal epithelium" and lists it as a model of DOID:0080670 Meesmann corneal dystrophy 1. The knockout paper states the genotype split directly: "The heterozygous mice (+/-) one allele of the Krt1.12 gene appear normal and do not develop any clinical manifestations (e.g., corneal epithelial defects). Homozygous mice (-/-) develop normally and suffer mild corneal epithelial erosion" ([PMID: 8977471](https://pubmed.ncbi.nlm.nih.gov/8977471/)).

**Limitations of the models.** <i class="fa-solid fa-triangle-exclamation"></i> Two matter for trial design. The humanized knock-in reproduces the molecular pathology fully but not the clinical endpoint: "Although no overt changes in corneal opacity were detected by slit-lamp examination, the corneas of homozygous mutant mice exhibited histological and ultrastructural epithelial cell fragility phenotypes" ([PMID: 26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/)). A therapy trial would measure microcysts or epithelial thickness, and the mouse does not express the first of those. The second limitation is the absent mouse *Krt3*: **MECD2 has no possible mouse knock-in model**, so every experimental step in the causal chain was established on KRT12, and the identical mechanism in KRT3-linked disease is inferred from the shared obligate heterodimer and the matching mutational clustering in the KRT3 2B motif.

**Applications.** The models support filament assembly measurement, UPR and apoptosis quantification, allele-specific siRNA and CRISPR efficacy testing, topical delivery formulation, and off-target assessment. The Krt12 driver lines support wider corneal epithelial biology, including corneal wound healing and limbal stem cell work ([PMID: 21264230](https://pubmed.ncbi.nlm.nih.gov/21264230/), [PMID: 20957740](https://pubmed.ncbi.nlm.nih.gov/20957740/)). <i class="fa-solid fa-circle-xmark"></i> No zebrafish, Drosophila, C. elegans, yeast, organoid or iPSC model of MECD has been reported. Resources: MGI, IMSR, JAX (strain 022813), Alliance of Genome Resources.

---

## Mechanistic model and interpretation

A single structural lesion produces two mechanistically distinct injuries at once, and that is what the clinical picture requires. Pure mechanical fragility would predict erosions in proportion to ocular surface friction, with a thinned, abraded epithelium. Pure apoptosis would predict uniform cell loss. The observed phenotype is discrete fluid-filled microcysts inside an epithelium that is *thicker* than normal (52 to 71 um against 50 to 55 um), which needs both branches: cells must die or lyse, and the sheet must then fail to clear the debris, which the weakened filament network explains.

The branch structure also predicts the treatment hierarchy that clinical experience arrived at independently. Interventions aimed downstream of step 7 (lubricants, bandage lens, debridement, PTK, keratoplasty) relieve symptoms without touching the lesion, because the limbal reservoir reloads the chain. Only an intervention at steps 1 to 4, allele-specific silencing, allele-specific editing, or limbal stem cell replacement, interrupts it. The graft recurrence case is the experiment that proves this: penetrating keratoplasty replaces central epithelium, stroma and endothelium while leaving the host limbus, and 10 years later the donor epithelium carried the full MECD phenotype with an unaffected donor stroma.

The population genetics closes the argument for the mechanism in a way the pedigrees alone cannot. If MECD were a haploinsufficiency disease, KRT12 and KRT3 would show loss-of-function depletion in gnomAD. They show none: observed LoF variants arrive at 86% and 74% of expectation, with LOEUF around 1.0. The mouse agrees, since heterozygous *Krt12* nulls are clinically normal. Three independent lines, mutational clustering in the overlap motifs, LoF tolerance across 1.46 million exomes, and the normal heterozygous null mouse, converge on dominant negative. Two consequences follow directly: a loss-of-function variant found incidentally in either gene should not be reported as causing MECD, and reducing K12 toward 50% of normal by allele-specific silencing is predicted to be well tolerated.

### Hypotheses supported and refuted

| Statement | Status | Basis |
|---|---|---|
| MECD variants cluster in the 1A and 2B overlap motifs | <i class="fa-solid fa-circle-check"></i> supported | 15/17 residues (88%); 18/20 curated variants (90%) |
| The mechanism is dominant negative | <i class="fa-solid fa-circle-check"></i> supported | motif clustering + gnomAD LoF tolerance + normal heterozygous null mouse |
| Mutant keratin triggers the UPR and apoptosis | <i class="fa-solid fa-circle-check"></i> supported | CHOP, caspase 12, 17-fold apoptosis, P < 0.001, confirmed in human cornea |
| The defect resides in the corneal epithelial lineage, supplied by host limbal stem cells | <i class="fa-solid fa-circle-check"></i> supported | recurrence in donor epithelium 10 years post-graft, donor stroma spared |
| Mutation position predicts severity | <i class="fa-solid fa-circle-check"></i> supported | L132P significantly more disruptive than R135T in vitro, matching clinical severity |
| A German founder allele exists (KRT12 R135T) | <i class="fa-solid fa-circle-check"></i> supported | shared haplotype with the original Meesmann kindred |
| MECD is caused by haploinsufficiency | <i class="fa-solid fa-circle-xmark"></i> refuted | pLI ~0, LOEUF ~1.0, heterozygous null mice normal |
| The primary abnormality lies in the corneal stroma | <i class="fa-solid fa-circle-xmark"></i> refuted | graft recurrence confined to epithelium ([PMID: 9756454](https://pubmed.ncbi.nlm.nih.gov/9756454/)) |
| Surgery is curative | <i class="fa-solid fa-circle-xmark"></i> refuted | recurrence after PKP at 10 years and after PRK at 1 year |
| Exon variants in KRT12/KRT3 are required in all MECD families | <i class="fa-solid fa-circle-xmark"></i> refuted | mutation-negative four-generation kindred ([PMID: 23569037](https://pubmed.ncbi.nlm.nih.gov/23569037/)) |
| MECD-like disease occurs naturally in another species | <i class="fa-solid fa-circle-xmark"></i> refuted for the available record | no OMIA keratin corneal dystrophy entry; the rabbit model matches Thiel-Behnke |
| A clinical trial of any MECD therapy is or has been running | <i class="fa-solid fa-circle-xmark"></i> refuted | 0 ClinicalTrials.gov records |

### Evidence by source type

| Source type | Contribution |
|---|---|
| Human clinical and genetic | variant spectrum, penetrance, expressivity, founder effect, imaging triad, differential diagnosis, treatment ladder, graft recurrence |
| Human tissue | UPR marker elevation in MECD cornea; ultrastructure (peculiar substance, glycogen, lysosome-like bodies) |
| Model organism | Krt12 knockout and humanized Krt12-L132P knock-in; in vivo siRNA and CRISPR efficacy |
| In vitro | filament assembly ranking; siRNA potency and allele discrimination in patient limbal cells |
| Computational / database | gnomAD constraint and allele frequency; ClinVar classification audit; QuickGO annotation; ontology cross-references; ClinicalTrials.gov query |

---

## Evidence base

| PMID | Type | What it contributes |
|---|---|---|
| [26758872](https://pubmed.ncbi.nlm.nih.gov/26758872/) | model organism + human tissue | The proteotoxic branch: aggregates, chaperones, CHOP, caspase 12, 17-fold apoptosis (P < 0.001), UPR confirmed in human cornea; the mechanical branch; the model's slit-lamp limitation |
| [9756454](https://pubmed.ncbi.nlm.nih.gov/9756454/) | human post-mortem histopathology | Recurrence in donor epithelium 10 years after PKP; localises the defect to epithelium, refutes the stromal hypothesis |
| [8977471](https://pubmed.ncbi.nlm.nih.gov/8977471/) | model organism | Heterozygous *Krt12* nulls normal, homozygous nulls fragile; rules out haploinsufficiency |
| [22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/) | in vitro + therapeutic | States the dominant-negative mechanism; ranks L132P above R135T in filament disruption |
| [23233254](https://pubmed.ncbi.nlm.nih.gov/23233254/) | in vitro | siRNA IC50 30 pM, no keratin off-target, no TLR3 activation |
| [24801514](https://pubmed.ncbi.nlm.nih.gov/24801514/) | human primary cells | 63% allele-specific knockdown in patient limbal stem cells, wild-type allele spared |
| [41110473](https://pubmed.ncbi.nlm.nih.gov/41110473/) | model organism | Topical sshLNP siRNA twice daily for 7 days restores corneal thickness in Krt12+/hL132P |
| [26289666](https://pubmed.ncbi.nlm.nih.gov/26289666/) | model organism | CRISPR/Cas9 at a SNP-derived PAM gives frameshifting NHEJ deletions in the mutant allele only |
| [16227835](https://pubmed.ncbi.nlm.nih.gov/16227835/) | human genetics | "The mutant codons in our study are all located in the highly conserved alpha-helix-termination motif, which is essential for keratin filament assembly" |
| [12084738](https://pubmed.ncbi.nlm.nih.gov/12084738/) | human genetics | N133K "within the helix initiation motif of the K12 polypeptide" |
| [10644419](https://pubmed.ncbi.nlm.nih.gov/10644419/) | human genetics | Complete KRT12 genomic sequence (5919 bp, 8 exons), intragenic microsatellite, R135T German founder haplotype |
| [18806880](https://pubmed.ncbi.nlm.nih.gov/18806880/) | review | 17 KRT12 and 2 KRT3 mutations at the time; the mild-to-variable symptom profile |
| [23222558](https://pubmed.ncbi.nlm.nih.gov/23222558/) | human clinical | Severe L132P pedigree, 4 visually impaired and 1 blind of 11 examined |
| [18245975](https://pubmed.ncbi.nlm.nih.gov/18245975/) | human clinical | "All patients with microcysts were asymptomatic" |
| [9467444](https://pubmed.ncbi.nlm.nih.gov/9467444/) | human clinical | Age-dependent penetrance in a Saudi family |
| [32308613](https://pubmed.ncbi.nlm.nih.gov/32308613/) | human clinical | Peripheral versus limbus-to-limbus cysts within one Vietnamese family |
| [30535821](https://pubmed.ncbi.nlm.nih.gov/30535821/) | human imaging | AS-OCT mean 64.8 um in 3/3; IVCM feature frequencies 6/6, 6/6, 6/6, 4/6 |
| [39941522](https://pubmed.ncbi.nlm.nih.gov/39941522/) | human imaging + genetics | KRT3 family, interpalpebral epithelial thickening 52-71 um with slightly thinned cornea |
| [16015084](https://pubmed.ncbi.nlm.nih.gov/16015084/) | human imaging | "the fragmented appearance of the subbasal nerve plexus" |
| [22737341](https://pubmed.ncbi.nlm.nih.gov/22737341/) | human imaging + histology | Microcysts 6.8-41.4 um, invisible subepithelial plexus, PAS-positive diastase-sensitive glycogen, lysosome-like bodies |
| [6979375](https://pubmed.ncbi.nlm.nih.gov/6979375/) | human ultrastructure | "peculiar substance ... appeared to be derived from the tonofilaments and was in close relation to the desmosomes" |
| [1078975](https://pubmed.ncbi.nlm.nih.gov/1078975/) | human ultrastructure | Conflicting account: lysosome-like electron dense bodies, no excess glycogen, no peculiar substance |
| [29895083](https://pubmed.ncbi.nlm.nih.gov/29895083/) | review | "punctate corneal erosions ... result from intraepithelial microcysts which open spontaneously onto the ocular surface"; EBMD and ERED comparison |
| [19741557](https://pubmed.ncbi.nlm.nih.gov/19741557/) | human clinical | The palliative treatment ladder; a severe case controlled by bandage lens alone |
| [30776844](https://pubmed.ncbi.nlm.nih.gov/30776844/) | review | Limbal stem cell replacement follows from the stem cell origin of the epithelial dystrophies |
| [21540634](https://pubmed.ncbi.nlm.nih.gov/21540634/) | review | Stage-related therapy; the three goals of PTK; repeatability postponing keratoplasty |
| [28068448](https://pubmed.ncbi.nlm.nih.gov/28068448/) | human clinical | "complete recurrence of the intraepithelial cysts were observed after 1 year" |
| [9574743](https://pubmed.ncbi.nlm.nih.gov/9574743/) | human clinical | PTK outcomes across dystrophies: 84.6% acuity improvement, 8/8 erosions healed, mean follow-up 37 months |
| [33149045](https://pubmed.ncbi.nlm.nih.gov/33149045/) | systematic review | PRK not indicated in Meesmann dystrophy (173 eyes, 94 patients) |
| [35170649](https://pubmed.ncbi.nlm.nih.gov/35170649/) | human clinical | Counter-case: thick-flap femto-LASIK successful at 30 months in one MECD patient |
| [26788030](https://pubmed.ncbi.nlm.nih.gov/26788030/) | human genetics | First de novo and first indel KRT12 allele; KRT3 head-domain R84W as a VUS, showing MECD variants are not restricted to the helix motifs |
| [23569037](https://pubmed.ncbi.nlm.nih.gov/23569037/) | human genetics | Mutation-negative four-generation kindred; exon variants sufficient but not required |
| [41683752](https://pubmed.ncbi.nlm.nih.gov/41683752/) | human genetics | Homozygous KRT12 p.Leu394Pro in a consanguineous family with an asymptomatic homozygous brother |
| [42053878](https://pubmed.ncbi.nlm.nih.gov/42053878/) | human clinical | Secondary corneal amyloidosis with a novel KRT12 c.1292G>C p.Arg431Pro |
| [33346999](https://pubmed.ncbi.nlm.nih.gov/33346999/) | human clinical + genetics | KRT3 c.1492G>A p.Glu498Lys cosegregating with MECD, alongside an unexplained unilateral lattice phenotype |
| [26764880](https://pubmed.ncbi.nlm.nih.gov/26764880/) | human imaging | Lisch dystrophy shows normal-thickness epithelial hyperreflectivity, the differential discriminator |
| [38359414](https://pubmed.ncbi.nlm.nih.gov/38359414/) | guideline | IC3D edition 3, 22 dystrophy templates with evidence categories and a management table |
| [35985662](https://pubmed.ncbi.nlm.nih.gov/35985662/) | human genetics cohort | 70.5% molecular diagnosis across 44 families; 93.8% with family history versus 57.1% without (p = 0.015) |
| [43085936](https://pubmed.ncbi.nlm.nih.gov/43085936/) | clinicopathological | Concordance 71.4%, kappa 0.84; epithelial dystrophies concordant, stromal ones not |
| [33287658](https://pubmed.ncbi.nlm.nih.gov/33287658/) | veterinary | Animal corneal dystrophies lack genotyping; the rabbit model matches Thiel-Behnke, not MECD |
| [37192706](https://pubmed.ncbi.nlm.nih.gov/37192706/) | review | CRISPR/Cas9 used for MECD disease modelling and gene therapy among ocular surface disorders |
| [12700042](https://pubmed.ncbi.nlm.nih.gov/12700042/) | review | Chromosomal localisation: Meesmann dystrophy on chromosomes 12 and 17; KRT3 and KRT12 among nine corneal disease genes |
| [30539228](https://pubmed.ncbi.nlm.nih.gov/30539228/) | human imaging | AS-OCT findings in MECD among six dystrophies correlate with published histology |

**Papers that complicate the picture.** Four. [PMID: 23569037](https://pubmed.ncbi.nlm.nih.gov/23569037/) reports a typical dominant MECD kindred with no exon variant in either gene, so the two-gene model is incomplete. [PMID: 1078975](https://pubmed.ncbi.nlm.nih.gov/1078975/) contradicts the glycogen and "peculiar substance" ultrastructure that [PMID: 6979375](https://pubmed.ncbi.nlm.nih.gov/6979375/) describes. [PMID: 35170649](https://pubmed.ncbi.nlm.nih.gov/35170649/) reports a successful refractive procedure in a disease where the systematic review ([PMID: 33149045](https://pubmed.ncbi.nlm.nih.gov/33149045/)) advises against one. [PMID: 26788030](https://pubmed.ncbi.nlm.nih.gov/26788030/) reports a KRT3 head-domain variant and concludes that disease-causing variants "may not be restricted to primary sequence alterations of either the helix-initiation or helix-termination motifs of K3 and K12", which qualifies the 88% clustering result.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Database access.** OMIM and orpha.net block automated retrieval, so OMIM allelic variant numbers (601687.0001 and following) and the full Orphanet epidemiology narrative were not verified directly. ICD-11 9A70.Y came from an ORDO cross-reference, not from icd.who.int.

<i class="fa-solid fa-triangle-exclamation"></i> **No individual-level data.** The entire analysis is literature and public database derived. Family severity ranking was re-abstracted from published descriptions onto an ordinal scale defined for this report, which is a judgement, not a validated instrument.

<i class="fa-solid fa-triangle-exclamation"></i> **Epidemiology.** One figure exists (Orphanet < 1 per 1,000,000) and it is likely an undercount given asymptomatic carriage. No incidence estimate, no registry, no population-based ascertainment.

<i class="fa-solid fa-triangle-exclamation"></i> **Quality of life.** Zero validated instrument data. This is the largest clinically fillable gap.

<i class="fa-solid fa-triangle-exclamation"></i> **Variant interpretation burden.** 170 VUS against 14 P/LP small variants, and 8 of the 14 carry "no assertion criteria provided". Because both genes tolerate missense change at the neutral rate (o/e missense 0.94 and 1.01), missense-constraint predictors give little discriminating signal, and motif position is currently the strongest classification criterion.

<i class="fa-solid fa-triangle-exclamation"></i> **MECD2 is inferred.** Mouse has no *Krt3*. Every experimental mechanistic step rests on KRT12. The KRT3 mechanism follows from the shared obligate heterodimer and matching 2B clustering, not from direct demonstration. HPO annotation for OMIM:618767 consists of four terms from a single source paper, which reflects how few KRT3 families have been published.

<i class="fa-solid fa-triangle-exclamation"></i> **The mouse lacks the human endpoint.** No slit-lamp microcysts in the humanized knock-in, so the field has no model expressing the outcome a trial would measure.

<i class="fa-solid fa-circle-question"></i> **Unresolved.** The mutation-negative Chinese kindred; the conflicting ultrastructural accounts; whether sub-basal nerve plexus disruption is cause or consequence of the epithelial pathology; whether mechanical ocular surface load modifies erosion frequency; the MGI accession of the humanized Krt12-Leu132Pro knock-in allele, which was not retrieved.

---

## Proposed follow-up actions

<i class="fa-solid fa-arrow-right"></i> **Build a microcyst-expressing model.** <i class="fa-solid fa-flask"></i> The gap between full molecular recapitulation and absent slit-lamp phenotype in Krt12+/hL132P mice blocks endpoint validation. Test aged homozygotes, mechanically challenged corneas, and a species with a thicker stratified corneal epithelium (rabbit knock-in) for visible cysts.

<i class="fa-solid fa-arrow-right"></i> **Apply a quality of life instrument.** <i class="fa-solid fa-heart-pulse"></i> Administer NEI-VFQ-25 plus EQ-5D-5L across a multi-family MECD cohort stratified by allele. This produces the patient-reported endpoint a future trial will need and quantifies the burden in the asymptomatic majority.

<i class="fa-solid fa-arrow-right"></i> **Resolve the VUS backlog with a motif-aware functional assay.** <i class="fa-solid fa-vial"></i> Run the 170 ClinVar VUS through the filament assembly assay that ranked L132P against R135T ([PMID: 22174841](https://pubmed.ncbi.nlm.nih.gov/22174841/)), prioritising residues inside KRT12 129-143, KRT12 425-430 and KRT3 498-509. Submit the results to ClinVar as functional evidence (PS3/BS3).

<i class="fa-solid fa-arrow-right"></i> **Take the siRNA to a first-in-human study.** <i class="fa-solid fa-pills"></i> The preclinical package (30 pM IC50, 63% allele-specific knockdown in patient limbal cells, topical sshLNP restoring corneal thickness in vivo) is more complete than that of many agents already in trial, and gnomAD supplies the safety rationale for 50% K12 knockdown. The endpoint should be AS-OCT epithelial thickness, which is quantitative, non-invasive and already characterised (52 to 71 um in disease against 50 to 55 um normal).

<i class="fa-solid fa-arrow-right"></i> **Sequence the mutation-negative kindreds by whole genome.** <i class="fa-solid fa-dna"></i> Target the KRT12 and KRT3 regulatory regions and deep introns in the four-generation Chinese family ([PMID: 23569037](https://pubmed.ncbi.nlm.nih.gov/23569037/)) and similar pedigrees, to test regulatory variation against a third-locus hypothesis.

<i class="fa-solid fa-arrow-right"></i> **Quantify the sub-basal nerve plexus.** <i class="fa-solid fa-microscope"></i> It is abnormal in 6 of 6 imaged patients yet appears in no diagnostic criterion. Measure nerve density by IVCM against epithelial thickness and symptom score to test whether it is a usable severity marker and whether it explains irritation in carriers with few cysts.

<i class="fa-solid fa-arrow-right"></i> **Settle the refractive surgery question.** <i class="fa-solid fa-chart-column"></i> Pool the published MECD refractive cases into one series with genotype, follow-up duration and recurrence status, replacing one favourable case report and one unfavourable systematic review conclusion with an allele-stratified recommendation.


## Artifacts

- [OpenScientist final report](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](Meesmann_Corneal_Dystrophy-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 51 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 36 |
| Quoted claims found in source | 36 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 51 |
| On topic | 24 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 14 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 9 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000613` (2 mentions) - the report calls it "symptom"; HP calls it **Photophobia**
- `HP:0009926` (2 mentions) - the report calls it "symptom"; HP calls it **Epiphora**
- `HP:0000495` (1 mention) - the report calls it "clinical sign"; HP calls it **Recurrent corneal erosions**
- `HP:0007663` (2 mentions) - the report calls it "functional"; HP calls it **Reduced visual acuity**
- `HP:0001131` (1 mention) - the report calls it "sign"; HP calls it **Corneal dystrophy**
- `GO:0005829` (2 mentions) - the report calls it "Cytosol (aggregate location)"; GO calls it **cytosol**
- `UBERON:0001772` (1 mention) - the report calls it "Corneal epithelium (anterior corneal epithelium is a synonym of this term, not a separate ID)"; UBERON calls it **corneal epithelium**
- `CHEBI:27504` (2 mentions) - the report calls it "Phototherapeutic keratectomy, 193 nm excimer, with or without mitomycin C", "adjunct to PTK"; CHEBI calls it **mitomycin C**
- `CHEBI:16684` (1 mention) - the report calls it "cycloplegia"; CHEBI calls it **atropine**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003680` (2 mentions) - the report calls it "non-progressive in many"; HP calls it **Nonprogressive**, and lists "Non-progressive" among its other names
- `UBERON:0000964` (1 mention) - the report calls it "Cornea, both eyes"; UBERON calls it **cornea**, and lists "cornea of camera-type eye" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CHEBI:27504` - called "Phototherapeutic keratectomy, 193 nm excimer, with or without mitomycin C", "adjunct to PTK"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`, `MGI`, `Chr11`, `OMIA`.