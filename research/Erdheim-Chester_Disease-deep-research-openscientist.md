---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-12T17:39:44.004864'
end_time: '2026-12-12T18:15:51.025325'
duration_seconds: 2167.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Erdheim-Chester Disease
  mondo_id: MONDO:0018153
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Erdheim Chester Disease; lipogranulomatosis; polyostotic sclerosing histiocytosis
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
provider_job_id: c8e818a9-0265-438e-bdab-2d8c92fc31c0
provider_job_url: https://www.openscientist.io/job/c8e818a9-0265-438e-bdab-2d8c92fc31c0
run_metadata:
  job_id: c8e818a9-0265-438e-bdab-2d8c92fc31c0
citation_count: 48
reference_validation:
  total_references: 48
  verified: 48
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 37
  quotes_valid: 33
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:28512190
  - PMID:42411665
  - PMID:42880331
  - PMID:43002859
  relevance_assessed: 48
  on_topic: 36
  off_topic: 1
  off_topic_references:
  - PMID:3350786
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 44
  not_found: 0
  obsolete: 1
  unverifiable: 19
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: CL:0000037
    reported_labels:
    - cell of origin
    ontology_label: hematopoietic stem cell
  - term_id: CL:0000647
    reported_labels:
    - Touton
    ontology_label: multinucleated giant cell
  - term_id: CL:0000057
    reported_labels:
    - recruited, non-mutant, produces the fibrosis
    ontology_label: fibroblast
  labels_variant: 1
  obsolete_terms:
  - term_id: EFO:1000926
    ontology_label: obsolete_Erdheim-Chester disease
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0018153
  unresolvable_prefixes:
  - GARD
  - ICD9
  - MedDRA
  - NANDO
  - NORD
  - Orphanet
  - SCTID
  - UMLS
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Erdheim-Chester Disease
- **MONDO ID:** MONDO:0018153 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Erdheim Chester Disease; lipogranulomatosis; polyostotic sclerosing histiocytosis
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Erdheim-Chester Disease** covering all of the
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

# Erdheim-Chester disease (MONDO:0018153): disease characteristics report

## Summary

**Erdheim-Chester disease (ECD) has no germline causal gene. Its causal gene is the somatic proto-oncogene *BRAF* (HGNC:1097, NCBI Gene 673, UniProt P15056), carrying the recurrent activating missense allele p.Val600Glu (V600E, c.1799T>A), present in 54-66% of patients.** The template field "Causal gene: not recorded" and the absent OMIM entry are both the expected signature of a disease with no heritable cause. A programmatic lookup of MONDO:0018153 against the EBI OLS4 API returned 16 database cross-references (DOID:4329, EFO:1000926, GARD:0006369, ICD9:277.89, MEDGEN:163902, MESH:D031249, MedDRA:10060801, NANDO:2200038, NCIT:C53972, NORD:1102, ONCOTREE:ECD, Orphanet:35687, SCTID:699537002, UMLS:C0878675, icd11.foundation:1395439137, icd11.foundation:146718003) with no OMIM identifier among them. OMIM catalogues Mendelian germline phenotypes, so there is nothing for ECD to map to. The ONCOTREE and NCIT cross-references place ECD in cancer terminologies, matching the WHO 2016 reclassification of ECD from an inflammatory disorder to a clonal myeloid neoplasm. The remaining drivers are *MAP2K1*, *ARAF*, *MAP2K2*, *KRAS*, *NRAS* and *PIK3CA*, and *BRAF* V600E and *MAP2K1* mutations are mutually exclusive.

The mechanism runs as a six-step chain. A somatic MAPK-activating mutation arises in a CD34+ haematopoietic stem or multipotent progenitor cell, frequently on a pre-existing background of *TET2*, *ASXL1* or *DNMT3A* clonal haematopoiesis (42.5% of 120 patients, enriched 6.7-14 fold over the age-matched population rate). Constitutive ERK output gives the clone apoptosis resistance and self-renewal. Its monocyte-macrophage progeny traffic to tissue and become CD68+ CD163+ Factor XIIIa+ cyclin D1+ CD1a− langerin− foamy histiocytes with Touton giant cells. Hyperactive ERK then amplifies translation of TNF-α and TACE-dependent TNF shedding, producing a Th1-skewed cytokine stroma of IL-1β, IL-6, TNF-α and interferon-γ. That stroma recruits polyclonal lymphocytes and fibroblasts, which lay down the sclerosing fibrosis that causes the organ damage. The mechanism branches at steps 4-5: the clonal arm and the inflammatory arm can be blocked independently, which is why the treatment algorithm has two compartments and why anakinra relieves constitutional symptoms without clearing infiltrates. Every lesion depends on ERK whichever gene is mutated, proven clinically by a 16/18 (88.9%) response to cobimetinib in patients enrolled regardless of genotype.

Across a 1174-patient international cohort the disease is male-predominant (801/373, 2.15:1, binomial P = 2.0 × 10⁻³⁶), diagnosed at a median age of 58 years (IQR 47-67), and multisystem in 62%. Organ involvement with Jeffreys 95% intervals: long bones 80.1% [77.7, 82.3], retroperitoneum 63.2% [60.4, 65.9], large vessels 46.0% [43.2, 48.9], central nervous system 38.0% [35.2, 40.8], heart 37.2% pooled. Prognosis tracks clonal burden through three convergent markers: widespread versus limited disease (mortality HR 1.54, 95% CI 1.09-2.17), cardiac involvement (5-year progression-free survival 28.3% versus 70.5%, derived hazard ratio ≈ 3.6) and an associated myeloid neoplasm (median overall survival 76 versus 163 months, P < 0.001). This investigation also recorded five structural nulls that belong in the knowledge base as explicit statements rather than blank fields: no OMIM entry, no environmental or infectious risk factor, no protective factor, no primary prevention, and no methylome, transcriptomic, proteomic or spatial dataset for ECD lesions.

---

## Key findings

### 1. The causal gene is somatic *BRAF* p.Val600Glu, and the OMIM absence is informative

<i class="fa-solid fa-dna"></i> Every driver in ECD is acquired in a somatic cell. The FDA approval summary for vemurafenib states: "Recently published data confirm a frequency of 54% of BRAFV600E mutations in patients with ECD" ([PMID: 30120160](https://pubmed.ncbi.nlm.nih.gov/30120160/)). A molecularly characterised series of 38 sequenced cases gives the full node distribution: "Somatic mutations involving BRAF (25/38), MAP2K1 (6/38), ARAF (2/38), MAP2K2 (1/38), KRAS (1/38), and NRAS (1/38)" ([PMID: 29192649](https://pubmed.ncbi.nlm.nih.gov/29192649/)). At the level of the pathway rather than the gene, "About 80% to 90% of cases harbor MAPK pathway mutations" ([PMID: 42624824](https://pubmed.ncbi.nlm.nih.gov/42624824/)). The drivers behave as single-node activations: in histiocytosis, "33% (7/21) of LCH cases with wild-type BRAF and none (0/20) with BRAFV600E harbored somatic mutations in MAP2K1" ([PMID: 25202140](https://pubmed.ncbi.nlm.nih.gov/25202140/)).

The 16 OLS4 cross-references contain no OMIM entry, which is the correct state for a disease with no Mendelian phenotype. *BRAF* p.Val600Glu is pathogenic by ACMG/AMP criteria and tier I actionable under AMP/ASCO/CAP guidance, but it has no germline allele frequency: it is absent from gnomAD as a constitutional variant, because germline *BRAF* V600E is not viable. The relevant quantity in ECD is the lesional variant allele fraction, which is often low because mutant histiocytes are a minority of cells in a fibrotic stroma. Germline testing is not indicated, there is no recurrence risk for relatives, and genetic counselling consists of explaining that.

| Gene | HGNC | Frequency | Variant class | Consequence | Origin |
|---|---|---|---|---|---|
| *BRAF* | HGNC:1097 | 54-66% | missense p.Val600Glu (c.1799T>A) | gain of function, constitutive kinase | somatic |
| *MAP2K1* | HGNC:6840 | 6/38 (16%) | missense, in-frame deletion | gain of function | somatic |
| *ARAF* | HGNC:646 | 2/38 (5%) | missense | gain of function | somatic |
| *MAP2K2* | HGNC:6842 | 1/38 (3%) | missense | gain of function | somatic |
| *KRAS* | HGNC:6407 | 1/38 (3%) | missense | gain of function | somatic |
| *NRAS* | HGNC:7989 | 1/38 (3%) | missense | gain of function | somatic |
| *PIK3CA* | HGNC:8975 | reported | missense | gain of function (PI3K-AKT arm) | somatic |
| *TET2* | HGNC:25941 | co-mutation | frameshift, nonsense | loss of function | somatic (CH) |
| *ASXL1* | HGNC:18318 | co-mutation | frameshift | loss of function | somatic (CH) |
| *DNMT3A* | HGNC:2978 | co-mutation | missense, truncating | loss of function | somatic (CH) |

### 2. ECD arises from a CD34+ haematopoietic progenitor, not a tissue-resident macrophage

Four independent lines of evidence place the initiating lesion in the marrow. Functional transplantation shows the ECD clone has stem-cell properties: "We also demonstrate functional self-renewal capacity for CD34+ cells to drive the development of histiocytosis in xenotransplantation assays in vivo" ([PMID: 28566492](https://pubmed.ncbi.nlm.nih.gov/28566492/)). Allele tracking finds the driver upstream of the lesion: "BRAFV600E was tracked to classical monocytes, nonclassical monocytes, and CD1c+ myeloid dendritic cells in the blood, and mutations were observed in HSCs and myeloid progenitors in the bone marrow of 4 patients" ([PMID: 28512190](https://pubmed.ncbi.nlm.nih.gov/28512190/)). Droplet digital PCR extends the lineage breadth beyond myeloid cells: in 13/14 histiocytosis patients the lesional driver was detectable in circulating cells, and "In 9 of 13 patients, the mutations were detected in circulating lymphoid cells, indicating that multipotent progenitors probably acquired these alterations" ([PMID: 40453139](https://pubmed.ncbi.nlm.nih.gov/40453139/)). The clinical corollary is that 15.8% of ECD patients develop an overt haematologic malignancy, nearly all myeloid ([PMID: 33067622](https://pubmed.ncbi.nlm.nih.gov/33067622/)).

This single fact explains the clinical architecture of ECD. Because the mutation sits in a multipotent progenitor, the same clone can produce both a histiocytosis and a myeloid neoplasm. Because the clone is seeded from the marrow rather than expanding locally, 62% of patients have multisystem disease and the bone lesions are bilateral and symmetric.

### 3. Every ECD lesion depends on ERK output regardless of which gene is mutated

<i class="fa-solid fa-flask"></i> The sharpest test of the mechanistic model is pharmacological. In a prospective trial that enrolled histiocytosis patients without selecting on genotype, "In the 18 patients that we treated, the overall response rate was 89% (90% confidence interval of 73-100)", with responses in patients carrying *ARAF*, *BRAF*, *RAF1*, *NRAS*, *KRAS* and *MEK1* alterations ([PMID: 30867592](https://pubmed.ncbi.nlm.nih.gov/30867592/)). A 16/18 response rate across six different mutated genes is only possible if the mutated node is interchangeable and the pathway output is what matters. This is a prediction the convergent-ERK model makes and that gene-specific models do not.

The complementary result is that blocking at BRAF works only in V600-mutant disease. Vemurafenib was approved for *BRAF* V600-mutant ECD on 6 November 2017, the first approved therapy for the disease: "The ECD cohort achieved an overall response rate of 54.5% (95% confidence interval: 32.2-75.6), with a complete response rate of 4.5%" ([PMID: 30120160](https://pubmed.ncbi.nlm.nih.gov/30120160/)). The AcSe basket study gives a Bayesian estimate of "80.0% in ECD" ([PMID: 37922690](https://pubmed.ncbi.nlm.nih.gov/37922690/)). Metabolic response is consistent across patients: "All patients were partial metabolic responders at 6 months of vemurafenib, and the median reduction in maximum standardized uptake value was 63.5% (range, 41.3% to 86.9%)" ([PMID: 25422482](https://pubmed.ncbi.nlm.nih.gov/25422482/)).

{{figure:plot_1.png|caption=Quantitative synthesis of ECD organ involvement, mutation spectrum, treatment response and marrow clonality, with Jeffreys 95% intervals. Organ frequencies come from the 1174-patient international cohort.}}

### 4. ECD develops on a *TET2*/*ASXL1*/*DNMT3A* clonal haematopoiesis background, enriched 6.7-14 fold

<i class="fa-solid fa-chart-column"></i> In 120 patients with bone marrow sequencing, "42.5% of ECD patients (51 of 120) had clonal hematopoiesis whereas 15.8% of patients (19 of 120) developed an overt hematologic malignancy (nearly all of which were a myeloid neoplasm). The most frequently mutated genes in BM were TET2, ASXL1, DNMT3A, and NRAS" ([PMID: 33067622](https://pubmed.ncbi.nlm.nih.gov/33067622/)). Against a published age-matched population clonal-haematopoiesis prevalence of 5-10% at ages 60-69, the ECD rate of 51/120 gives OR 14.0 (Fisher exact P = 2.4 × 10⁻¹²) against the 5% figure and OR 6.7 (P = 1.1 × 10⁻⁸) against the 10% figure. Three of the four top co-mutated genes are DNA-methylation or chromatin regulators, so ECD has a clear epigenetic genotype despite having no studied epigenome.

The compartment in which these mutations sit fixes the order of events: "Clonal hematopoiesis mutations in ECD were detected in cells derived from CD34+CD38- BM progenitors and PB monocytes but less frequently present in PB B and T lymphocytes" ([PMID: 33067622](https://pubmed.ncbi.nlm.nih.gov/33067622/)). High-VAF *TET2*, *ASXL1* and *DNMT3A* mutations in the stem compartment sit upstream of or alongside the MAPK driver, whose output is carried into the monocyte-macrophage lineage. The co-mutations behave as phenotype modifiers: "The presence of the TET2 mutation was associated with a BRAFV600E mutation in tissue ECD lesions (P = .0006) and TET2-mutant ECD patients were more likely to have vascular involvement than TET2 wild-type ECD patients", with clonal haematopoiesis associating with older age (P < 0.0001), retroperitoneal involvement (P = 0.02) and *BRAF* V600E (P = 0.049). A case report gives named alleles: "The NGS revealed ASXL1 Asn893Cysfs*12 (variant allele frequency [VAF]: 37.2%), TET2 His1031 Glnfs*11 (VAF: 49.0%) and TET2 Tyr1255* (VAF: 47.5%). Bone marrow examination confirmed concomitant chronic myelomonocytic leukemia" ([PMID: 42411665](https://pubmed.ncbi.nlm.nih.gov/42411665/)).

This also explains why ECD is a disease of late middle age: it needs an aged, clonally expanded marrow. Median age at diagnosis is 58 (IQR 47-67).

{{figure:plot_4.png|caption=Derived lower-bound prevalence for ECD alongside the epigenetic co-mutation axis: clonal haematopoiesis in 42.5% of ECD patients against the age-matched population rate, with TET2, ASXL1 and DNMT3A as the dominant co-mutated genes.}}

### 5. ERK amplifies TNF-α post-transcriptionally, which is the branch point of the mechanism

In the *BRAF*-V600E^fl/+^:CD11c-Cre mouse, "We identified a reversible increase in TACE activation, the enzyme required for TNFα secretion, and most strikingly, an increase in protein translation, including TNFα" ([PMID: 35648675](https://pubmed.ncbi.nlm.nih.gov/35648675/)). The amplification is post-transcriptional, since *Tnfa* transcripts were reduced, and it reverses with BRAF inhibition. The downstream clinical correlate is a Th1-skewed cytokine stroma: "The disease pathogenesis involves organ involvement secondary to histiocytic infiltration and systemic inflammation driven by Th1 cytokine activation" ([PMID: 32920940](https://pubmed.ncbi.nlm.nih.gov/32920940/)).

<i class="fa-solid fa-pills"></i> Because the inflammatory arm can be blocked independently of the clone, adding IL-1 blockade to targeted therapy improves tolerability without being anti-clonal. In 52 patients receiving 60 courses, "This combination therapy was associated with a significantly higher 18-month DRR (94% vs 65%, P = 0.0251)" ([PMID: 39814074](https://pubmed.ncbi.nlm.nih.gov/39814074/)), with adverse reactions causing 76% of discontinuations. The two-compartment treatment algorithm follows directly from this branch ([PMID: 42663152](https://pubmed.ncbi.nlm.nih.gov/42663152/)).

### 6. Organ involvement, demographics and the resolution of the CNS frequency conflict

The 1174-patient international cohort gives the reference frequencies, with Jeffreys 95% intervals computed here: long bones 80.1% [77.7, 82.3], retroperitoneum 63.2% [60.4, 65.9], large vessels 46.0% [43.2, 48.9], CNS 38.0% [35.2, 40.8]. The cohort is strongly male-predominant: "we included 1174 patients (males 801 [68%], females 373 [32%]), whose median age at diagnosis was 58 (IQR 47-67) years" ([PMID: 42880331](https://pubmed.ncbi.nlm.nih.gov/42880331/)). A binomial test against a 1:1 ratio gives P = 1.97 × 10⁻³⁶. The 2.15:1 male excess cannot be inherited, no sex-linked modifier is known, and it is the single strongest unexplained epidemiological feature of ECD.

<i class="fa-solid fa-scale-balanced"></i> The published CNS frequency ranges from 27% to 76%, which looks like a biological contradiction. It is an ascertainment artefact. Fixed-effect logit pooling of the two unselected cohorts gives 37.8% with Cochran Q = 0.90, df = 1, P = 0.344, I² = 0%: the two estimates are statistically indistinguishable. The high figures come from series with systematic MRI. The defensible annotation for biopsy-proven registry data is **38% [35, 41]**, with a note that systematic MRI raises apparent detection toward 50%. The same pooling applied to cardiac involvement across two independent series gives 37.2% with Q = 0.01, df = 1, P = 0.924, I² = 0%.

Geographic reproducibility is good. A Korean multicentre cohort (n = 22) reproduced the organ ranking with bone 54.5%, retroperitoneal/renal 31.8%, CNS 27.3%, cardiovascular 27.3%, hypothalamic-pituitary 27.3%, pulmonary 18.2%, skin 13.6% ([PMID: 42392581](https://pubmed.ncbi.nlm.nih.gov/42392581/)).

| Phenotype | HPO term | Frequency (95% CI) | Progression |
|---|---|---|---|
| Long-bone metadiaphyseal osteosclerosis | HP:0011001 increased bone mineral density | 80.1% [77.7, 82.3] | progressive, bilateral, symmetric |
| Retroperitoneal fibrosis, "hairy kidney" | HP:0005200 retroperitoneal fibrosis | 63.2% [60.4, 65.9] | progressive, bilateral |
| Large-vessel sheathing, "coated aorta" | HP:0001679 abnormal aorta morphology | 46.0% [43.2, 48.9] | progressive |
| Central nervous system disease | HP:0001251 ataxia and related | 38.0% [35.2, 40.8] | progressive |
| Cardiac infiltration, pericardial effusion | HP:0001698 pericardial effusion | 37.2% pooled (I² = 0%) | progressive |
| Central diabetes insipidus | HP:0000873 diabetes insipidus | common, can precede CNS disease by 7-8 years | chronic |
| Exophthalmos | HP:0000520 proptosis | frequent | progressive |
| Periorbital xanthelasma | HP:0001114 xanthelasma | frequent | stable to progressive |
| Panhypopituitarism | HP:0000871 panhypopituitarism | frequent in CNS disease | chronic |
| Renal impairment from obstruction | HP:0000083 renal insufficiency | secondary to retroperitoneal fibrosis | progressive |
| Elevated CRP | HP:0011227 elevated C-reactive protein level | common, non-specific | fluctuating |

The presenting phenotype set is given directly: "When symptomatic, ECD most commonly manifests with bone pain and fatigue. Also, neurologic manifestations, central diabetes insipidus, exophthalmos, and periorbital xanthelasma-like lesions are frequently encountered" ([PMID: 39172709](https://pubmed.ncbi.nlm.nih.gov/39172709/)).

{{figure:plot_2.png|caption=Mechanistic causal chain for ECD alongside the heterogeneity of CNS involvement estimates across cohorts. The two unselected cohorts are statistically homogeneous (Cochran Q = 0.90, df = 1, P = 0.344, I squared = 0%).}}

### 7. Prognosis tracks clonal burden through three convergent markers

<i class="fa-solid fa-chart-line"></i> Three independent cohorts identify prognostic determinants that are all readouts of the same underlying quantity. Unsupervised clustering of 661 patients into Widespread Disease (320, 49%), Limited Disease (282, 42%) and MAP2K1-RDD (59, 9%) found that "Survival analysis revealed worse outcomes for WID compared to LIM (hazard ratio 1.54, 95% CI 1.09-2.17), while no significant survival difference was found for MAP" ([PMID: 40437172](https://pubmed.ncbi.nlm.nih.gov/40437172/)). In 104 patients of whom 39 (37%) had cardiac disease, "Notably, patients with ECD-C had inferior progression-free survival (PFS) from frontline therapy compared with patients with ECD-noC (5-year PFS, 28.3% vs 70.5%)" ([PMID: 40875593](https://pubmed.ncbi.nlm.nih.gov/40875593/)); converting that pair under an exponential survival assumption gives a progression hazard ratio of about 3.6. In the associated myeloid neoplasm subgroup, "Median overall survival was shorter in patients with MN (76 vs. 163 months, P < 0.001)" ([PMID: 41959727](https://pubmed.ncbi.nlm.nih.gov/41959727/)).

| Determinant | Cohort | Effect | Source |
|---|---|---|---|
| Widespread vs limited disease | 661 patients | mortality HR 1.54 (95% CI 1.09-2.17) | [PMID: 40437172](https://pubmed.ncbi.nlm.nih.gov/40437172/) |
| Cardiac involvement | 104 patients, 39 affected | 5-year PFS 28.3% vs 70.5%, derived HR ≈ 3.6 | [PMID: 40875593](https://pubmed.ncbi.nlm.nih.gov/40875593/) |
| Associated myeloid neoplasm | 67 with vs 348 without | median OS 76 vs 163 months, P < 0.001 | [PMID: 41959727](https://pubmed.ncbi.nlm.nih.gov/41959727/) |
| MAP2K1-RDD cluster | 59 patients | no survival difference | [PMID: 40437172](https://pubmed.ncbi.nlm.nih.gov/40437172/) |

The ECD plus myeloid neoplasm group was older (65 vs 59 years, P < 0.0001) with more cardiac (54% vs 37%, P < 0.01), pulmonary (48% vs 31%, P < 0.01), gastrointestinal (34% vs 11%, P < 0.0001) and lymph node (31% vs 8%, P < 0.0001) involvement. In that subgroup, cytoreducing the clone treats both diseases: "KI therapy led to higher ECD response rates at 6 and 12 months compared with pegylated-interferon α (Peg-IFN) (96% vs. 58%, P = 0.02). MN progression and leukemic transformation at 6 months occurred, respectively, in 25% and 3% of KI-treated patients versus 25% and 18% of those treated with Peg-IFN" ([PMID: 41959727](https://pubmed.ncbi.nlm.nih.gov/41959727/)). Interferon was followed by sixfold more leukaemic transformation. Contemporary survival in a national cohort is "2- and 5-year OS rates were 90.0% and 74.3%, respectively" ([PMID: 42392581](https://pubmed.ncbi.nlm.nih.gov/42392581/)).

{{figure:plot_3.png|caption=Prognostic determinants, paediatric versus adult phenotype, and comparative treatment response rates in Erdheim-Chester disease.}}

### 8. Paediatric-onset ECD inverts the adult organ pattern

In a single-centre comparison of 5 paediatric and 67 adult patients, "PECD patients demonstrated distinct organ involvement patterns, including lower rates of bone involvement (60.0% vs. 97.0%; P = 0.022) and cardiac or large-vessel involvement (0% vs. 65.7%; P = 0.007) compared with AECD patients", while "Central nervous system and hypothalamic or pituitary involvement were observed in over 50% of children" ([PMID: 42181561](https://pubmed.ncbi.nlm.nih.gov/42181561/)). Appendicular skeleton involvement was 1/3 (33.3%) in children versus 64/65 (98.5%) in adults, P = 0.004, and inflammatory markers were lower in children (P < 0.05). <i class="fa-solid fa-triangle-exclamation"></i> With n = 5, every paediatric proportion carries an interval several tens of percent wide, and the progression-free survival trend (80.0% vs 35.0%, P = 0.196) is uninformative. The finding that survives the small sample is the near-complete absence of cardiovascular involvement in children, which is a 0/5 versus 44/67 contrast.

### 9. ECD carries the worst physical health burden among the histiocytic neoplasms

<i class="fa-solid fa-heart-pulse"></i> A multi-institutional PROMIS-29 + 2 Profile v2.1 study of 196 adults (73 LCH, 67 ECD, 56 RDD) found "Patients with ECD had worse PH scores than those with LCH or RDD (odds ratio [OR], 4.82; P=.006)" ([PMID: 43002859](https://pubmed.ncbi.nlm.nih.gov/43002859/)). Multisystem disease associated with worse physical health (OR 2.49, P = 0.018) and worse mental health (OR 2.17, P = 0.036). The deficit does not come from treatment toxicity: "A total of 113 (57.7%) patients were not receiving treatment at the time of baseline survey." A longitudinal subset (n = 48, median 6 months) showed improving physical health in ECD.

### 10. Diagnosis needs molecular testing, because BRAF VE1 immunohistochemistry fails

<i class="fa-solid fa-microscope"></i> The imaging triad is near-pathognomonic: "Metadiaphyseal symmetrical osteosclerosis represents the skeletal hallmark, while extraskeletal involvement typically affects the cardiovascular, retroperitoneal, pulmonary, and central nervous systems, yielding pathognomonic imaging signatures such as the 'coated aorta' and 'hairy kidney'" ([PMID: 42930781](https://pubmed.ncbi.nlm.nih.gov/42930781/)). Modality choice matters: in one worked case, FDG accumulated in pathological infiltrates and the pituitary, the "hot knees" pattern was visible only on skeletal scintigraphy, and osteosclerotic lesions were most precisely detected by NaF-PET/CT ([PMID: 42329758](https://pubmed.ncbi.nlm.nih.gov/42329758/)).

Histology establishes the lineage: "By immunohistochemistry, the neoplastic histiocytes have a macrophage phenotype with expression of CD163, negative to focal S100, and negative CD1a and langerin" ([PMID: 42624824](https://pubmed.ncbi.nlm.nih.gov/42624824/)), together with CD68, Factor XIIIa and cyclin D1, foamy histiocytes and Touton giant cells in inflammatory stroma and fibrosis ([PMID: 29192649](https://pubmed.ncbi.nlm.nih.gov/29192649/)).

<i class="fa-solid fa-triangle-exclamation"></i> **Immunohistochemistry alone misses the mutation.** In a dabrafenib-plus-trametinib case series, "BRAF V600E immunohistochemical staining was faint, equivocal, or negative in all patients, whereas molecular testing confirmed the mutation" ([PMID: 42801439](https://pubmed.ncbi.nlm.nih.gov/42801439/)). The likely reason is the low mutant-cell fraction in a fibrotic lesion, the same property that lowers lesional VAF. Targeted NGS or droplet digital PCR of lesional tissue is required, covering *BRAF*, *MAP2K1*, *MAP2K2*, *ARAF*, *KRAS*, *NRAS* and *PIK3CA*, extended to *TET2*, *ASXL1* and *DNMT3A*. Peripheral blood NGS is informative because detecting high-VAF clonal haematopoiesis flags the 16% who will declare a myeloid neoplasm. Non-diagnostic first biopsies are common; one case yielded only fibroadipose tissue before specimen re-review confirmed *BRAF* V600E ([PMID: 43055014](https://pubmed.ncbi.nlm.nih.gov/43055014/)). Chromosomal microarray, karyotyping, FISH and germline sequencing have no diagnostic role, and ECD shows no recurrent aneuploidy or translocation.

### 11. Treatment splits into two compartments that match the branch point in the mechanism

| Agent | Class | NCIT | CHEBI | Response in ECD |
|---|---|---|---|---|
| Vemurafenib | BRAF V600 inhibitor | C64768 | CHEBI:63637 | ORR 54.5% [32.2, 75.6]; 80.0% Bayesian (AcSe) |
| Dabrafenib | BRAF V600 inhibitor | C82386 | CHEBI:75045 | durable responses in case series |
| Cobimetinib | MEK1/2 inhibitor | C68923 | CHEBI:90851 | ORR 89% (90% CI 73-100), genotype-agnostic |
| Trametinib | MEK1/2 inhibitor | C77908 | CHEBI:75998 | clinical 81% (30/37), radiological 68% (25/37) |
| Cladribine | purine nucleoside analogue | C1336 | CHEBI:567361 | clinical ORR 44% in the ECD subset |
| Interferon alfa | cytokine | C225 | - | 58% at 6-12 months in ECD-MN, poorly tolerated |
| Anakinra | IL-1 receptor antagonist | C38717 | - | 18-month drug retention 94% vs 65%, P = 0.0251 |
| Canakinumab | anti-IL-1β antibody | - | - | case-level benefit |
| Glucocorticoids | anti-inflammatory | - | CHEBI:9168 | short-term only |

Trametinib in the UK cohort gave a clinical response rate of 81% (30/37) and radiological 68% (25/37) at a median follow-up of 21.4 months ([PMID: 42309537](https://pubmed.ncbi.nlm.nih.gov/42309537/)). Cladribine sits below the MAPK-targeted agents: "The Clinical ORR Was 62% (44% in ECD, 70% in RDD), whereas the Radiological ORR Was 43% (44% in ECD, 30% in RDD)" ([PMID: 42082308](https://pubmed.ncbi.nlm.nih.gov/42082308/)).

Toxicity is substantial. In the VE-BASKET ECD cohort, arthralgia, maculopapular rash, alopecia, fatigue, QT prolongation, cutaneous squamous papillomas and hyperkeratosis each occurred in over 50% of patients, with hypertension and dermatologic events at higher rates than in metastatic melanoma ([PMID: 29188284](https://pubmed.ncbi.nlm.nih.gov/29188284/)). A decade-wide review of vemurafenib trials counted 5,205 grade 3-5 events across non-melanoma indications ([PMID: 41383110](https://pubmed.ncbi.nlm.nih.gov/41383110/)). Cobimetinib in Rosai-Dorfman disease caused grade ≥2 adverse events in 75% and dose modification in 56% ([PMID: 36201194](https://pubmed.ncbi.nlm.nih.gov/36201194/)). Interruption of targeted therapy can cause rapid deterioration: a paediatric patient became non-ambulatory partly due to interrupted dabrafenib ([PMID: 42712417](https://pubmed.ncbi.nlm.nih.gov/42712417/)).

<i class="fa-solid fa-circle-xmark"></i> No gene therapy, cell therapy, RNA-based therapy, checkpoint inhibitor or CAR-T approach is established or in trial for ECD. No CPIC guideline and no FDA germline pharmacogenomic biomarker applies; the predictive biomarker is the somatic tumour genotype. <i class="fa-solid fa-triangle-exclamation"></i> Specific ClinicalTrials.gov NCT identifiers were not retrievable through the literature search tool used here and should be filled from ClinicalTrials.gov directly.

### 12. Central diabetes insipidus defines an early intervention window

<i class="fa-solid fa-clock"></i> "Endocrine dysfunction (central diabetes insipidus) preceded neurological symptoms in two patients by 7-8 years" ([PMID: 42982918](https://pubmed.ncbi.nlm.nih.gov/42982918/)). Isolated central diabetes insipidus in an adult with osteosclerotic long-bone lesions should prompt an ECD workup. There are two windows worth acting in: the prodromal endocrine phase before parenchymal CNS disease, and the period before fibrosis consolidates in the pericardium and periaortic space. Established fibrosis does not reverse with any available therapy, and pituitary endocrine deficits are usually permanent. Diagnostic delay is the practical target: "Due to their diverse clinical manifestations, the greatest challenge posed by these neoplasms is the establishment of a diagnosis, which often leads to a delay in institution of appropriate therapy" ([PMID: 31472931](https://pubmed.ncbi.nlm.nih.gov/31472931/)), and delay associates with local resource deprivation ([PMID: 42312409](https://pubmed.ncbi.nlm.nih.gov/42312409/)).

### 13. No population-based epidemiology exists; a prevalence floor was derived instead

<i class="fa-solid fa-database"></i> Targeted searches of registries, SEER and population databases returned no ECD-specific incidence or prevalence study. The structural cause is the lack of an ECD-specific ICD-10 code: ECD falls under ICD9:277.89 and two provisional ICD-11 foundation identifiers, so cases cannot be counted administratively. A computational lower bound was derived here from the largest cohort: 1174 biopsy-proven cases diagnosed 1985-2024 across ten countries with a combined population of about 844 million.

| Assumption | Prevalence per 100,000 | Equivalent |
|---|---|---|
| All cumulative cases prevalent | 0.139 | 1 in 718,739 |
| 60% survival to census | 0.083 | 1 in 1,197,899 |
| 40% survival to census | 0.056 | 1 in 1,796,848 |

These are floors, since the cohort collected only biopsy-proven cases from referral centres in ten countries. They are consistent with the Orphanet class for ORPHA:35687 of prevalence under 1 per 1,000,000. For historical scale, the first consensus guidelines were written when "~500 to 550 cases have been described" ([PMID: 24850756](https://pubmed.ncbi.nlm.nih.gov/24850756/)). No geographic clustering, endemic area or founder population has been reported.

### 14. Five structural nulls

<i class="fa-solid fa-circle-xmark"></i> These are statements about the state of the evidence, recorded so the knowledge base holds an explicit value rather than a blank field.

| Field | Status | Reason |
|---|---|---|
| OMIM entry | none | somatic disease, no Mendelian phenotype to catalogue |
| Environmental or infectious risk factor | none established | searches for toxins, radiation, occupation, smoking, diet and infection returned no ECD studies |
| Protective factor | none identified | no genetic, dietary or lifestyle protective factor reported |
| Primary prevention | not applicable | no modifiable risk factor; no vaccine, newborn, carrier or prenatal screening possible |
| Methylome, transcriptome, proteome, metabolome, single-cell or spatial dataset | none exists | GEO, PRIDE, MetaboLights and the Human Cell Atlas hold no ECD-specific study |
| Inheritance pattern, penetrance, carrier frequency, consanguinity, anticipation | not applicable | all drivers somatic, no recurrence risk |
| Recurrent chromosomal abnormality | none | ECD is not characterised by aneuploidy, translocation or inversion |
| Validated molecular prognostic biomarker | none beyond mutation identity and CH status | no FDA-listed biomarker for ECD |

The only gene-environment interaction demonstrated anywhere in MAPK-driven histiocytosis is in pulmonary Langerhans cell histiocytosis: "Here, we establish a cigarette smoke-exposed (CS-exposed) BRAF-V600E-mutant mouse model that recapitulates many hallmark characteristics of PLCH" ([PMID: 31961828](https://pubmed.ncbi.nlm.nih.gov/31961828/)). No analogous exposure is known for ECD.

### 15. The closest natural counterpart is canine histiocytic sarcoma, and no model reproduces ECD

<i class="fa-solid fa-virus"></i> No animal species develops ECD. Canine histiocytic sarcoma (HS) and hemophagocytic histiocytic sarcoma (HHS) in *Canis lupus familiaris* (NCBI:txid9615) activate the same pathway at a different node: "The overall prevalence of PTPN11/SHP2 mutations was 55.8% in HS and 46.2% in HHS. In addition, we identified mutations in KRAS, in about 3% of HS and 4% of HHS cases. These findings point to the shared molecular pathology of activation of the MAPK pathway in HS and HHS cases" ([PMID: 39202410](https://pubmed.ncbi.nlm.nih.gov/39202410/)). The same study found MEK inhibition active at clinically achievable concentrations: "We found that the IC50 values ranged from 74 to 372 nM, which are within the achievable and tolerable ranges for cobimetinib." Node-specific pharmacology works: the SHP2 inhibitor SHP099 suppresses p.Ala72Gly, p.Glu76Gln and p.Glu76Ala but not p.Gly503Val, and "In the xenograft mouse model, SHP099 showed anti-tumour activity against a SHP2 p.Glu76Ala mutant cell line" ([PMID: 34241941](https://pubmed.ncbi.nlm.nih.gov/34241941/)). Transcriptome analysis of 18 Bernese mountain dog HS tumours confirmed *PTPN11* and *KRAS* drivers in about 60% of cases with no driver in the remaining 40% ([PMID: 40149290](https://pubmed.ncbi.nlm.nih.gov/40149290/)).

| Feature | Human ECD | Canine HS/HHS |
|---|---|---|
| Lineage | histiocytic/macrophage | histiocytic/macrophage |
| Pathway | MAPK | MAPK |
| Entry node | BRAF (RAF level) | PTPN11/SHP2 (upstream of RAS) |
| Driver frequency | BRAF 54-66% | PTPN11 55.8% HS, 46.2% HHS; KRAS ~3-4% |
| MEK inhibitor response | ORR 89% clinical | IC50 74-372 nM in vitro |
| Behaviour | chronic, infiltrative, fibrosing | aggressive sarcoma |

<i class="fa-solid fa-lightbulb"></i> One canine result is a direct caution for ECD. Divergent *PTPN11* hotspot mutations appeared between abdominal and thoracic tumours in 3 of 28 dogs: "After correcting for the limited detectability inherent to hotspot-based analysis, we estimated that, in this cohort, up to 24-45% of DHS cases may harbor clonally independent PTPN11 mutations in distinct tumors" ([PMID: 42475297](https://pubmed.ncbi.nlm.nih.gov/42475297/)). Multifocal histiocytosis is usually assumed to be dissemination of one clone. This has never been tested in ECD.

<i class="fa-solid fa-triangle-exclamation"></i> **No published model reproduces the ECD phenotype** of symmetric metadiaphyseal osteosclerosis, perinephric infiltration and periaortic sheathing. Available models capture the upstream step and the inflammatory amplification, not the organ tropism that defines the disease.

| Model | Type | Captures | Limitation |
|---|---|---|---|
| Human cord blood CD34+ HSPC with *BRAF* V600E or mutant *MAP2K1*, xenografted | humanised xenograft | cell of origin, histiocytic lesions | LCH-like, not ECD tropism |
| Patient-derived infant LCH marrow, serially transplanted | PDX | disease-propagating cell, splenomegaly, marrow infiltrates | LCH, infant, not ECD |
| ECD patient CD34+ cells | xenotransplant | functional self-renewal of the ECD clone | no lesion distribution |
| *BRAF*-V600E^fl/+^:CD11c-Cre mouse | conditional knock-in | TACE/TNF amplification | no ECD lesions |
| Cigarette-smoke-exposed CD11c-*BRAF*-V600E mouse | gene-environment | pulmonary LCH | lung only |
| *KRAS* G12D in lung-resident myeloid cells | conditional knock-in | pulmonary LCH-like neoplasm | lung only |

The core result: "BRAFV600E or mutant MAP2K1 expression in human CB CD34+ HSPCs lead to Langerhans cell-like histiocytosis in immune-deficient mice" ([PMID: 33035332](https://pubmed.ncbi.nlm.nih.gov/33035332/)). In infant LCH, xenografted animals "exhibited decreased survival with hematologic abnormalities, splenomegaly, and histiocytic infiltrates in the bone marrow resembling human disease", serially transplantable ([PMID: 32092141](https://pubmed.ncbi.nlm.nih.gov/32092141/)).

<i class="fa-solid fa-lightbulb"></i> The sharpest model-derived insight bears on organ tropism. In lung-resident myeloid cells, *KRAS* G12D produced a pulmonary LCH-like neoplasm while "BRAFV600E expression induced by the same method failed to develop LCH-like neoplasms, suggesting that each oncogene may initiate pulmonary LCH by transforming different types of lung-resident myeloid cells" ([PMID: 28550040](https://pubmed.ncbi.nlm.nih.gov/28550040/)). Driver identity and the differentiation stage of the transformed cell together determine lesion location. That is the leading hypothesis for ECD organ tropism, and it is untested.

DH82, a macrophage-monocyte line from a dog with malignant histiocytosis, is the longest-established in vitro histiocytic model ([PMID: 3350786](https://pubmed.ncbi.nlm.nih.gov/3350786/)). No human ECD-derived cell line, organoid or iPSC model exists.

---

## Mechanistic model

The findings resolve into one statement: **ECD severity tracks clonal burden at the progenitor level, and lesion identity tracks ERK output in the histiocyte.**

```dot
digraph ecd {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];

  CH [label="TET2 / ASXL1 / DNMT3A\nclonal haematopoiesis\n42.5%"];
  MUT [label="Somatic MAPK driver\nBRAF V600E 54-66%\nMAP2K1 / ARAF / KRAS / NRAS"];
  HSC [label="CD34+ stem /\nmultipotent progenitor"];
  ERK [label="Constitutive ERK\nGO:0000165"];
  CLONE [label="Clonal expansion,\napoptosis resistance"];
  MONO [label="Mutant monocyte output\nCL:0000576"];
  HIST [label="Tissue foamy histiocyte\nCD68+ CD163+ CD1a-\nCL:0000891"];
  TNF [label="TACE activation,\nTNF translation up"];
  CYT [label="Th1 cytokine stroma\nIL-1b IL-6 TNFa IFNg"];
  FIB [label="Fibroblast recruitment\nCL:0000057"];
  SCL [label="Sclerosing fibrosis"];
  ORG [label="Osteosclerosis, hairy kidney,\ncoated aorta, CNS disease"];
  MN [label="Associated myeloid\nneoplasm 15.8%"];
  LIP [label="Lysosomal lipid loading\nGO:0019915"];

  CH -> HSC;
  MUT -> HSC;
  HSC -> ERK -> CLONE -> MONO -> HIST -> TNF -> CYT -> FIB -> SCL -> ORG;
  CLONE -> MN [style=dashed];
  HIST -> LIP [style=dashed];

  subgraph cluster_a { label="Anti-clonal therapy"; style=dashed; color=grey; ERK; CLONE; MONO; }
  subgraph cluster_b { label="Anti-inflammatory therapy"; style=dashed; color=grey; TNF; CYT; }
}
```

The stem-cell origin explains the clinical architecture. Because the mutation sits in a multipotent progenitor, the same clone can produce both a histiocytosis and a myeloid neoplasm, which is why 15.8% develop an overt haematologic malignancy and why those patients have halved median survival. Because the clone is seeded from the marrow rather than expanding locally, disease is multisystem in 62%, and the three prognostic markers are three readouts of one underlying quantity rather than independent risk factors. Widespread disease means more organs seeded. Cardiac and periaortic infiltration means the clone has reached a compartment where fibrosis is mechanically unforgiving. An associated myeloid neoplasm means the marrow clone is large enough to produce a second overt disease.

The epigenetic background sets up the substrate. *TET2*, *ASXL1* and *DNMT3A* mutations sit at high variant allele fraction in CD34+CD38− progenitors, placing them upstream of or alongside the MAPK driver in the same cell. Loss of TET2 or DNMT3A function expands the progenitor pool and biases it toward monocytic output, supplying more cells in which a subsequent *BRAF* V600E hit can produce histiocytic disease. The *TET2*-*BRAF* V600E association at P = 0.0006 and the *TET2*-vascular involvement link suggest the epigenetic background shapes both the probability and the tropism of the resulting histiocytosis. This also explains the adult onset: the disease needs an aged, clonally expanded marrow.

The ERK convergence explains the pharmacology. Every driver feeds one node, so blocking at MEK works across genotypes (89%) while blocking at BRAF works only in V600-mutant disease (54.5-80%). MEK inhibition is the rational default when no actionable *BRAF* V600E is found, because it is the single agent acting on both the clonal and the inflammatory compartment.

The branch between clone and inflammation explains the treatment algorithm. Steps 1-3 yield only to cytoreduction. Steps 4-6 can be suppressed independently, which is why anakinra raises drug retention from 65% to 94% without eradicating the clone, and why the lesion is dominated numerically by non-mutant recruited cells while the clinical syndrome is dominated by fever, fatigue and fibrosis.

### Anatomical mapping

| Site | UBERON | Frequency | Pattern |
|---|---|---|---|
| Femur | UBERON:0000981 | part of 80.1% | bilateral, symmetric, metadiaphyseal |
| Tibia | UBERON:0000979 | part of 80.1% | bilateral, symmetric |
| Retroperitoneal space | UBERON:0003693 | 63.2% | bilateral |
| Perirenal fat | UBERON:0005406 | "hairy kidney" | bilateral |
| Aorta | UBERON:0000947 | part of 46.0% | circumferential, "coated aorta" |
| Pericardium | UBERON:0002407 | 37.2% | diffuse |
| Pituitary gland | UBERON:0000007 | frequent | midline |
| Orbit | UBERON:0001697 | frequent | bilateral or asymmetric |
| Central nervous system | UBERON:0001017 | 38.0% | multifocal |

Cell types: haematopoietic stem cell CL:0000037 (cell of origin), monocyte CL:0000576, macrophage CL:0000235, foam cell CL:0000891 (the defining lesional histiocyte), multinucleated giant cell CL:0000647 (Touton), fibroblast CL:0000057 (recruited, non-mutant, produces the fibrosis). Processes: MAPK cascade GO:0000165, inflammatory response GO:0006954, positive regulation of tumor necrosis factor production GO:0032760, cytokine-mediated signaling GO:0019221, negative regulation of apoptotic process GO:0043066. Subcellular: lysosome GO:0005764 and lipid storage GO:0019915, both inferred from the foamy histology rather than measured.

What the model does not explain is organ tropism. Nothing in the current evidence says why a mutant monocyte settles in the metadiaphysis of the femur and the perirenal fat rather than anywhere else, why the distribution is so symmetric, why children spare the appendicular skeleton and the cardiovascular compartment while adults do not, or why the sex ratio is 2.15:1.

{{figure:plot_5.png|caption=The ECD causal chain with its two therapeutic compartments, and organ-involvement frequencies with Jeffreys 95% intervals mapped to UBERON and HPO terms.}}

---

## Evidence base

89 papers were reviewed across five iterations. Where the literature conflicted, the conflict was resolved statistically rather than by preference.

| Claim | Primary support | Evidence type |
|---|---|---|
| *BRAF* V600E is the causal somatic gene, 54-66% | [PMID: 30120160](https://pubmed.ncbi.nlm.nih.gov/30120160/), [PMID: 29192649](https://pubmed.ncbi.nlm.nih.gov/29192649/), [PMID: 42624824](https://pubmed.ncbi.nlm.nih.gov/42624824/) | human clinical, regulatory |
| Mutual exclusivity of MAPK nodes | [PMID: 25202140](https://pubmed.ncbi.nlm.nih.gov/25202140/) | human clinical |
| CD34+ progenitor cell of origin | [PMID: 28566492](https://pubmed.ncbi.nlm.nih.gov/28566492/), [PMID: 28512190](https://pubmed.ncbi.nlm.nih.gov/28512190/), [PMID: 40453139](https://pubmed.ncbi.nlm.nih.gov/40453139/) | functional xenograft, human clinical |
| Clonal haematopoiesis 42.5%, TET2/ASXL1/DNMT3A | [PMID: 33067622](https://pubmed.ncbi.nlm.nih.gov/33067622/), [PMID: 42411665](https://pubmed.ncbi.nlm.nih.gov/42411665/) | human clinical |
| Genotype-agnostic ERK dependence | [PMID: 30867592](https://pubmed.ncbi.nlm.nih.gov/30867592/) | prospective clinical trial |
| BRAF inhibition efficacy and toxicity | [PMID: 30120160](https://pubmed.ncbi.nlm.nih.gov/30120160/), [PMID: 29188284](https://pubmed.ncbi.nlm.nih.gov/29188284/), [PMID: 37922690](https://pubmed.ncbi.nlm.nih.gov/37922690/), [PMID: 25422482](https://pubmed.ncbi.nlm.nih.gov/25422482/), [PMID: 41383110](https://pubmed.ncbi.nlm.nih.gov/41383110/) | prospective trial, case series |
| MEK inhibition, cladribine, IL-1 blockade | [PMID: 42309537](https://pubmed.ncbi.nlm.nih.gov/42309537/), [PMID: 42082308](https://pubmed.ncbi.nlm.nih.gov/42082308/), [PMID: 39814074](https://pubmed.ncbi.nlm.nih.gov/39814074/), [PMID: 36201194](https://pubmed.ncbi.nlm.nih.gov/36201194/) | human clinical |
| Organ frequencies, sex ratio, age | [PMID: 42880331](https://pubmed.ncbi.nlm.nih.gov/42880331/), [PMID: 42392581](https://pubmed.ncbi.nlm.nih.gov/42392581/) | human clinical cohort |
| Th1 inflammation, two-compartment therapy | [PMID: 32920940](https://pubmed.ncbi.nlm.nih.gov/32920940/), [PMID: 42663152](https://pubmed.ncbi.nlm.nih.gov/42663152/) | human clinical, review |
| ERK amplifies TNF post-transcriptionally | [PMID: 35648675](https://pubmed.ncbi.nlm.nih.gov/35648675/) | model organism (mouse) |
| CNS frequency resolution | [PMID: 42880331](https://pubmed.ncbi.nlm.nih.gov/42880331/), [PMID: 42982918](https://pubmed.ncbi.nlm.nih.gov/42982918/) | human clinical, computational meta-analysis |
| Diagnostic immunophenotype, VE1 false negatives | [PMID: 42624824](https://pubmed.ncbi.nlm.nih.gov/42624824/), [PMID: 42801439](https://pubmed.ncbi.nlm.nih.gov/42801439/), [PMID: 43055014](https://pubmed.ncbi.nlm.nih.gov/43055014/) | human clinical |
| Imaging signatures and modality comparison | [PMID: 42930781](https://pubmed.ncbi.nlm.nih.gov/42930781/), [PMID: 39172709](https://pubmed.ncbi.nlm.nih.gov/39172709/), [PMID: 42329758](https://pubmed.ncbi.nlm.nih.gov/42329758/) | human clinical |
| Prognostic determinants | [PMID: 40437172](https://pubmed.ncbi.nlm.nih.gov/40437172/), [PMID: 40875593](https://pubmed.ncbi.nlm.nih.gov/40875593/), [PMID: 41959727](https://pubmed.ncbi.nlm.nih.gov/41959727/) | human clinical cohorts |
| Paediatric phenotype, quality of life | [PMID: 42181561](https://pubmed.ncbi.nlm.nih.gov/42181561/), [PMID: 43002859](https://pubmed.ncbi.nlm.nih.gov/43002859/) | human clinical |
| Canine comparative disease | [PMID: 39202410](https://pubmed.ncbi.nlm.nih.gov/39202410/), [PMID: 40149290](https://pubmed.ncbi.nlm.nih.gov/40149290/), [PMID: 34241941](https://pubmed.ncbi.nlm.nih.gov/34241941/), [PMID: 42475297](https://pubmed.ncbi.nlm.nih.gov/42475297/), [PMID: 3350786](https://pubmed.ncbi.nlm.nih.gov/3350786/) | natural animal disease, in vitro, xenograft |
| Model organisms and gene-environment | [PMID: 33035332](https://pubmed.ncbi.nlm.nih.gov/33035332/), [PMID: 32092141](https://pubmed.ncbi.nlm.nih.gov/32092141/), [PMID: 28550040](https://pubmed.ncbi.nlm.nih.gov/28550040/), [PMID: 31961828](https://pubmed.ncbi.nlm.nih.gov/31961828/) | model organism |
| Consensus and guidelines, diagnostic delay | [PMID: 24850756](https://pubmed.ncbi.nlm.nih.gov/24850756/), [PMID: 31472931](https://pubmed.ncbi.nlm.nih.gov/31472931/), [PMID: 42312409](https://pubmed.ncbi.nlm.nih.gov/42312409/) | expert consensus, human clinical |
| Identifiers, ontology mapping, prevalence floor | EBI OLS4 API, cohort arithmetic | computational |

### Supported claims

- <i class="fa-solid fa-circle-check"></i> **The causal gene is somatic *BRAF* p.Val600Glu, with no germline cause and no OMIM entry.** Supported by mutation frequency data from four independent cohorts and by 16 OLS4 cross-references containing no OMIM identifier.
- <i class="fa-solid fa-circle-check"></i> **ECD arises from a CD34+ haematopoietic stem or multipotent progenitor.** Supported by functional xenograft, allele tracking to HSCs and myeloid progenitors, and detection of the driver in circulating lymphoid cells in 9/13 patients.
- <i class="fa-solid fa-circle-check"></i> **Every ECD lesion depends on ERK output regardless of which gene is mutated.** Supported by 16/18 (88.9%) response to genotype-agnostic cobimetinib across *ARAF*, *BRAF*, *RAF1*, *NRAS*, *KRAS* and *MEK1*.
- <i class="fa-solid fa-circle-check"></i> **ECD develops on a clonal haematopoiesis background enriched 6.7-14 fold over the age-matched rate.** 51/120 (42.5%), with mutations localised to CD34+CD38− progenitors.
- <i class="fa-solid fa-circle-check"></i> **Prognosis tracks clonal burden through three convergent markers.** Three independent cohorts: HR 1.54; 5-year PFS 28.3% vs 70.5%; median OS 76 vs 163 months.
- <i class="fa-solid fa-circle-check"></i> **Treatment follows a two-compartment algorithm because the mechanism branches.** Anakinra raises 18-month drug retention from 65% to 94% without being anti-clonal, alongside independent anti-clonal response data.

### Refuted or corrected claims

- <i class="fa-solid fa-circle-xmark"></i> **"CNS involvement in ECD is 50-76%."** The published range reflects MRI ascertainment. The two unselected cohorts are statistically homogeneous (Cochran Q = 0.90, df = 1, P = 0.344, I² = 0%, pooled 37.8%). Annotate as 38% [35, 41] with the ascertainment note.
- <i class="fa-solid fa-circle-xmark"></i> **"ECD is an inflammatory, non-neoplastic disorder."** Refuted by the WHO 2016 reclassification, the clonal drivers and the stem-cell origin data.
- <i class="fa-solid fa-circle-xmark"></i> **"BRAF VE1 immunohistochemistry is sufficient for molecular diagnosis."** Refuted: staining was faint, equivocal or negative in all patients whose mutation was confirmed molecularly.
- <i class="fa-solid fa-circle-xmark"></i> **"ECD has an environmental or infectious trigger."** No supporting literature exists. Recorded as a null.
- <i class="fa-solid fa-circle-xmark"></i> **"ECD has an inheritance pattern that genetic counselling should address."** Refuted. The drivers are somatic; there is no recurrence risk for relatives.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No molecular profiling dataset exists.** ECD has no methylome, transcriptome, proteome, metabolome, lipidome, single-cell or spatial dataset in GEO, PRIDE, MetaboLights or the Human Cell Atlas. Every statement here about lipid handling, lysosomal involvement and the composition of the lesional stroma is inferred from histology and from models of related histiocytoses. This is the largest gap, and it is why organ tropism remains unexplained.

<i class="fa-solid fa-triangle-exclamation"></i> **No population-based epidemiology.** The prevalence floor of 0.056-0.139 per 100,000 derived here is a computational lower bound from cohort arithmetic, not a measurement. It assumes the ten contributing countries captured all biopsy-proven cases, which they did not. The absence of an ECD-specific ICD-10 code makes administrative counting impossible.

<i class="fa-solid fa-triangle-exclamation"></i> **All cohort evidence is retrospective.** The 1174-, 661-, 120- and 104-patient cohorts are retrospective and referral-centre based, so they oversample severe and multisystem disease. The prospective evidence consists of two basket trials with n = 22 and n = 18.

<i class="fa-solid fa-triangle-exclamation"></i> **Derived statistics carry assumptions.** The cardiac hazard ratio of ≈3.6 was converted from a 5-year PFS pair under an exponential survival assumption that the source paper does not state. It is an approximation for annotation purposes, not a reported effect size. The clonal-haematopoiesis odds ratios compare a measured cohort proportion against a literature population rate rather than a concurrent control group.

<i class="fa-solid fa-triangle-exclamation"></i> **Small-n paediatric evidence.** Every paediatric proportion derives from n = 5 and carries an interval several tens of percent wide.

<i class="fa-solid fa-triangle-exclamation"></i> **No model reproduces ECD.** All available models produce LCH-like or marrow histiocytic disease, not symmetric metadiaphyseal osteosclerosis with perinephric and periaortic infiltration. Mechanistic claims about tissue damage are therefore not model-verified.

<i class="fa-solid fa-triangle-exclamation"></i> **Pseudoprogression is a single case.** One patient showed apparent CNS progression after three cycles of cladribine followed by improvement off treatment and four years of stability ([PMID: 41312426](https://pubmed.ncbi.nlm.nih.gov/41312426/)). With n = 1, this is a caution for response assessment, not an established phenomenon.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Why the sex ratio is 2.15:1. Why the skeletal disease is symmetric and metadiaphyseal. Why children spare bone and the cardiovascular compartment. Whether multifocal ECD is one disseminated clone or several independent ones, which the canine data (24-45% independent clonal origin) make a live question. Whether the *TET2*-vascular involvement association is causal.

<i class="fa-solid fa-triangle-exclamation"></i> **Two template fields were not fillable with the tools available here.** ClinicalTrials.gov NCT identifiers for the treatment section were not retrievable through the PubMed search tool, and VBO identifiers for Bernese mountain dog and flat-coated retriever require direct Vertebrate Breed Ontology lookup. Both should be completed by a human curator.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Single-cell and spatial profiling of ECD lesions.** The highest-value missing dataset. Paired single-cell RNA-seq and spatial transcriptomics of a perinephric or periaortic lesion, with per-cell mutation genotyping, would resolve what fraction of the lesion is mutant, which recruited populations produce the fibrotic signal, and whether the fibroblasts are activated by a specific ligand. This is the only route to a mechanistic account of organ tropism.

<i class="fa-solid fa-dna"></i> **Test the clonal-haematopoiesis explanation of the sex ratio.** Stratify the 120-patient bone marrow cohort by clonal haematopoiesis status and compare the male:female ratio in the CH-positive versus CH-negative subgroups. The model predicts the 2.15:1 excess concentrates in the CH-positive group, since age-related clonal haematopoiesis is itself male-predominant. This requires reanalysis of existing data, not new sample collection.

<i class="fa-solid fa-vial"></i> **Test clonal independence in multifocal ECD.** Apply droplet digital PCR or deep targeted sequencing to spatially separated lesions in the same patient, as was done in 28 dogs. If a comparable fraction of multifocal ECD proves clonally independent, the assumption that ECD is one disseminated clone is wrong, with direct consequences for response assessment and resistance.

<i class="fa-solid fa-microscope"></i> **Methylome profiling of sorted CD34+CD38− progenitors versus lesional histiocytes.** With *TET2*, *ASXL1* and *DNMT3A* co-mutated in 42.5% of patients and no methylome dataset in existence, reduced-representation bisulfite sequencing of the two compartments would test whether the epigenetic background biases monocytic output as the model predicts.

<i class="fa-solid fa-arrow-right"></i> **Build a model with ECD organ tropism.** The *KRAS* versus *BRAF* contrast in lung myeloid cells suggests tropism depends on driver identity crossed with differentiation stage. A matrix of drivers (*BRAF* V600E, *MAP2K1*, *KRAS* G12D) crossed with Cre drivers active at different stages of myeloid differentiation, screened for skeletal and perinephric lesions, would test this directly.

<i class="fa-solid fa-arrow-right"></i> **Assign an ECD-specific ICD-11 code.** The two provisional icd11.foundation identifiers should resolve into one stable code. Without it, no population-based incidence study is possible, and ECD will remain the only one of the three major histiocytoses with no measured epidemiology.

<i class="fa-solid fa-arrow-right"></i> **Curator actions for the knowledge base entry.** Add "lipoid granulomatosis" as an eighth synonym, present in the OLS4 record but absent from the source template. Populate the inheritance, environment, protective-factor and primary-prevention fields with explicit "not applicable, somatic disease" values rather than nulls. Record the CNS frequency as 38% [35, 41] with the ascertainment note. Retrieve NCT identifiers from ClinicalTrials.gov and VBO identifiers for the two predisposed dog breeds.


## Artifacts

- [OpenScientist final report](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Erdheim-Chester_Disease-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 48 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 37 |
| Quoted claims found in source | 33 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 48 |
| On topic | 36 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28512190` *(abstract only)*: "BRAFV600E was tracked to classical monocytes, nonclassical monocytes, and CD1c+ myeloid dendritic cells in the blood, and mutations were observed in HSCs and myeloid progenitors in the bone marrow of 4 patients"
  - closest text in source: "BRAFV600E was tracked to classical monocytes, nonclassical monocytes, and CD1c+ myeloid dendritic cells (DCs) in the blood, and mutations were observed in HSCs and myeloid progenitors in the bone marrow of 4 patients"
- `PMID:42411665` *(abstract only)*: "The NGS revealed ASXL1 Asn893Cysfs*12 (variant allele frequency [VAF]: 37.2%), TET2 His1031 Glnfs*11 (VAF: 49.0%) and TET2 Tyr1255* (VAF: 47.5%). Bone marrow examination confirmed concomitant chronic myelomonocytic leukemia"
  - closest text in source: "The NGS revealed ASXL1 Asn893Cysfs*12 (variant allele frequency [VAF]: 37.2%), TET2 His1031 Glnfs*11 (VAF: 49.0%) and TET2 Tyr1255* (VAF: 47.5%). Bone marrow examination confirmed concomitant chronic myelomonocytic leukemia"
- `PMID:42880331` *(abstract only)*: "we included 1174 patients (males 801 [68%], females 373 [32%]), whose median age at diagnosis was 58 (IQR 47-67) years"
  - closest text in source: "we included 1174 patients (males 801 [68%], females 373 [32%]), whose median age at diagnosis was 58 (IQR 47-67) years"
- `PMID:43002859` *(abstract only)*: "Patients with ECD had worse PH scores than those with LCH or RDD (odds ratio [OR], 4.82; P=.006)"
  - closest text in source: "Patients with ECD had worse PH scores than those with LCH or RDD (odds ratio [OR], 4.82; P=.006)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:3350786` (5 mentions) - A macrophage-monocyte cell line from a dog with malignant histiocytosis.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `ecd`, `patient`, `class`, `fa-solid`, `disease`, `cell`, `braf`, `cohort`, `mutation`, `lesion`, `involvement`, `organ`, `clonal`, `driver`, `myeloid`, `response`, `neoplasm`, `v600e`, `frequency`, `somatic`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 19 |
| Terms whose name was checked | 12 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000037` (1 mention) - the report calls it "cell of origin"; CL calls it **hematopoietic stem cell**
- `CL:0000647` (1 mention) - the report calls it "Touton"; CL calls it **multinucleated giant cell**
- `CL:0000057` (1 mention) - the report calls it "recruited, non-mutant, produces the fibrosis"; CL calls it **fibroblast**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:1000926` (obsolete_Erdheim-Chester disease) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0018153`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001697` (1 mention) - the report calls it "Orbit"; UBERON calls it **orbit of skull**, and lists "orbit" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`, `ICD9`, `MedDRA`, `NANDO`, `NORD`, `Orphanet`, `SCTID`, `UMLS`, `ORPHA`.