---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-17T02:27:44.658652'
end_time: '2026-12-17T03:15:58.728225'
duration_seconds: 2894.07
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Braddock-Carey Syndrome 1
  mondo_id: MONDO:0859569
  category: Chromosomal
  causal_genes: RUNX1
  omim_id: OMIM:619980
  synonyms: BRDCS1; Braddock-Carey syndrome; 21q22.11-q22.12 contiguous gene deletion
    syndrome encompassing RUNX1; thrombocytopenia-Robin sequence syndrome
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
provider_job_id: a0c5b992-8471-4912-a21e-3c8f61d43942
provider_job_url: https://www.openscientist.io/job/a0c5b992-8471-4912-a21e-3c8f61d43942
run_metadata:
  job_id: a0c5b992-8471-4912-a21e-3c8f61d43942
citation_count: 38
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 40
  on_topic: 15
  off_topic: 2
  off_topic_references:
  - PMID:15297309
  - PMID:11070161
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 151
  verified: 130
  not_found: 0
  obsolete: 0
  unverifiable: 19
  confabulation_rate: 0.0
  labels_checked: 130
  labels_matching: 130
  not_configured: 2
  not_configured_terms:
  - ORPHA:261323
  - ORPHA:3323
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 11
artifact_sources:
  openscientist_artifacts_zip: 11
artifacts:
- filename: final_report.html
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Braddock-Carey Syndrome 1
- **MONDO ID:** MONDO:0859569 (if available)
- **Causal gene(s):** RUNX1
- **OMIM:** OMIM:619980
- **Synonyms:** BRDCS1; Braddock-Carey syndrome; 21q22.11-q22.12 contiguous gene deletion syndrome encompassing RUNX1; thrombocytopenia-Robin sequence syndrome
- **Category:** Chromosomal

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Braddock-Carey Syndrome 1** covering all of the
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

# Braddock-Carey syndrome 1: a RUNX1-containing contiguous gene deletion at 21q22.11-q22.12

## Summary

Braddock-Carey syndrome 1, MONDO:0859569 (Braddock-Carey syndrome 1), OMIM 619980, is caused by a heterozygous interstitial deletion of chromosome 21q22.11-q22.12 that removes one copy of the causal gene **RUNX1**, HGNC:10471 (RUNX family transcription factor 1). The condition is chromosomal in category, a contiguous gene deletion rather than a single-gene disorder. RUNX1 haploinsufficiency accounts for the congenital thrombocytopenia the syndrome is named for and for the lifetime myeloid malignancy risk. Two co-deleted neighbours at 21q22.11, HGNC:11183 (SON DNA and RNA binding protein) and HGNC:6183 (intersectin 1), account for the intellectual disability and the brain malformations. The gene driving the micrognathia and Robin sequence is not identified.

Three results from this five-iteration investigation change how the entry should be written. First, the deletion is **non-recurrent**: the 21q22.11-q22.12 interval carries no non-allelic homologous recombination (NAHR) architecture, with segmental duplication coverage of 3.63 % against 32.26 % at the 22q11.2 positive control, and zero directly oriented intrachromosomal duplication blocks of 10 kb or more against 26 at 22q11.2. Every published patient therefore has private breakpoints and the disease can only be defined by deleted gene content, not by a fixed critical region. Second, the syndrome has **at least three drivers**, which resolves the contradiction that a RUNX1-sparing deletion still produced Robin sequence. Third, the nosology is **split across two unmerged ontology records** whose HPO annotation sets overlap at a Jaccard index of 0.095, so a phenotype-driven matcher returns different answers depending on which record it queries.

A fourth result matters for pipeline design. RUNX1 pLI collapsed from 0.654 in gnomAD v2.1.1 to 0.070 in v4.1 because RUNX1 is a short gene with only 42.8 expected loss-of-function variants, even though ClinGen scores it haploinsufficiency 3. Any variant-prioritisation pipeline filtering at pLI > 0.9 discards the causal gene of this disease.

---

## Key findings

### <i class="fa-solid fa-dna"></i> Finding 1: the disease is a contiguous gene deletion whose thrombocytopenia maps to RUNX1

Braddock and Carey described two unrelated girls in 1994 with persistent neonatal-onset thrombocytopenia, Robin sequence, agenesis of the corpus callosum, a distinctive face, enamel hypoplasia and developmental delay. The aetiology was unknown at the time: *"The combination of the Robin cleft, congenital onset of persistent thrombocytopenia and enamel hypoplasia appears particularly unique in combination"* ([PMID: 7515754](https://pubmed.ncbi.nlm.nih.gov/7515754/)). Re-investigation of the same two patients 22 years later identified the lesion: *"This investigation provides evidence that the etiology of this and other "Fanconi-like" disorders represent a newly recognized contiguous gene deletion syndrome involving 21q22 and specifically, the RUNX1 gene"* ([PMID: 27549381](https://pubmed.ncbi.nlm.nih.gov/27549381/)).

Independent deletion series support the haematological attribution. Shinawi and colleagues reported three patients with constitutional 21q22.12 microdeletions: *"All 3 deletions included the RUNX1, CLIC6, DSCR, and KCNE1 genes. Our data provide additional support for the role of RUNX1 haploinsufficiency in megakaryopoiesis and predisposition to AML"* ([PMID: 18487507](https://pubmed.ncbi.nlm.nih.gov/18487507/)). Katzaki and colleagues noted that *"Microdeletions of the 21q22.11q22.12 region encompassing the RUNX1 gene have been reported in nine patients presenting with syndromic thrombocytopenia and mental retardation"* ([PMID: 20578134](https://pubmed.ncbi.nlm.nih.gov/20578134/)).

The counter-case is the one that reorganised this investigation. Izumi and colleagues reported an infant with Robin sequence, facial anomalies, congenital heart defects and hypotonia but no thrombocytopenia, carrying a 1.9 Mb deletion inside the Braddock-Carey region: *"This deletion spares the RUNX1 gene, narrowing the genomic region responsible for a part of the Braddock-Carey syndrome phenotype"* ([PMID: 22614953](https://pubmed.ncbi.nlm.nih.gov/22614953/)). Robin sequence without RUNX1 deletion means RUNX1 is not the necessary craniofacial driver.

### <i class="fa-solid fa-chart-column"></i> Finding 2: phenotype frequencies from 16 curated cases, and a test that cannot reach significance

I curated 16 case-level reports of constitutional 21q22.11-q22.12 deletions from 11 publications and computed frequencies with Wilson score 95 % confidence intervals over assessable cases only.

{{figure:plot_1.png|caption=Curated meta-analysis of 16 published 21q22.11-q22.12 deletion cases. Left: phenotype frequencies with Wilson score 95 % confidence intervals, ordered by frequency. Right: the 2x2 contingency of RUNX1 inclusion against thrombocytopenia, which is structurally underpowered at n = 16.}}

| Phenotype | HPO term | Frequency | Wilson 95 % CI |
|---|---|---|---|
| Thrombocytopenia (RUNX1-deleted cases) | HP:0001873 (Thrombocytopenia) | 13/13 (100 %) | 0.77-1.00 |
| Developmental delay or intellectual disability | HP:0001249 (Intellectual disability) | 11/12 (92 %) | 0.65-0.99 |
| Dysmorphic facies | HP:0000164 (Abnormality of the dentition) and related | 9/11 (82 %) | 0.52-0.95 |
| Growth restriction or short stature | HP:0004322 (Short stature) | 7/9 (78 %) | 0.45-0.94 |
| Microcephaly | HP:0000252 (Microcephaly) | 3/5 (60 %) | 0.23-0.88 |
| Corpus callosum abnormality | HP:0001274 (Agenesis of corpus callosum) | 2/4 (50 %) | 0.15-0.85 |
| Micrognathia | HP:0000347 (Micrognathia) | 2/4 (50 %) | 0.15-0.85 |
| Enamel hypoplasia | HP:0006297 (Enamel hypoplasia) | 2/4 (50 %) | 0.15-0.85 |
| Cleft palate or Robin sequence | HP:0000175 (Cleft palate), HP:0000201 (Pierre-Robin sequence) | 3/9 (33 %) | 0.12-0.65 |
| Congenital heart defect | HP:0001627 (Abnormal heart morphology) | 1/5 (20 %) | 0.04-0.62 |
| Myeloid neoplasm at time of report | HP:0004808 (Acute myeloid leukemia), HP:0002863 (Myelodysplasia) | 2/13 (15 %) | 0.04-0.42 |

<i class="fa-solid fa-triangle-exclamation"></i> **The formal association test does not reach significance and cannot.** Testing RUNX1 inclusion against thrombocytopenia across the full curated table gives 13/13 versus 2/3, odds ratio infinite, two-sided Fisher p = 0.188. With these marginals the minimum attainable one-sided p is 3/16 = 0.188, so no arrangement of these data could produce p < 0.05. The two discordant RUNX1-sparing cases with thrombocytopenia are the Oegema patients, who carry a deletion of approximately 2.5 Mb that includes DYRK1A and excludes RUNX1 ([PMID: 21031080](https://pubmed.ncbi.nlm.nih.gov/21031080/)). If the comparison is restricted to the Izumi case, which is the only RUNX1-sparing deletion reported explicitly without thrombocytopenia, the contrast is complete but rests on n = 1.

The practical reading is that thrombocytopenia is the most consistent feature of RUNX1-containing 21q22 deletions, with no exception in 13 cases, and that the attribution to RUNX1 rests on orthogonal evidence (FPDMM point mutations at the same locus, megakaryocyte biology, mouse haploinsufficiency) rather than on deletion mapping within this syndrome. Ascertainment bias is the main threat: cases are typically found because of syndromic thrombocytopenia, which inflates its apparent frequency.

Katzaki's clinical reading matches the frequency gradient: *"two potential phenotypes related to 21q22 microdeletion including RUNX1 were highlighted: thrombocytopenia with +/- mild dysmorphic features and syndromic thrombocytopenia with growth and developmental delay"* ([PMID: 20578134](https://pubmed.ncbi.nlm.nih.gov/20578134/)). Christensen and colleagues reached the same structural conclusion: *"We propose that a 21q22 deletion resulting in RUNX1 haploinsufficiency can produce a phenotype similar to CAMT with various associated anomalies depending on which adjacent genes are absent or disrupted"* ([PMID: 23443295](https://pubmed.ncbi.nlm.nih.gov/23443295/)).

### <i class="fa-solid fa-scale-balanced"></i> Finding 3: the disease is split across two ontology records that share 8 of 84 phenotype terms

The same deletion biology is represented twice and the two records are not merged.

{{figure:plot_2.png|caption=HPO annotation sets for the two records describing 21q22.11-q22.12 deletion. The OMIM-derived MONDO:0859569 carries 33 terms, all from a single 2-patient paper. The Orphanet-derived ORPHA:261323 carries 59. Only 8 terms are shared, giving a Jaccard index of 0.095.}}

| | MONDO:0859569 (Braddock-Carey syndrome 1) | MONDO:0016845 (21q22.11q22.12 microdeletion syndrome) |
|---|---|---|
| Source | OMIM 619980 | Orphanet ORPHA:261323 |
| HPO annotations | 33 | 59 |
| Provenance | all from [PMID: 27549381](https://pubmed.ncbi.nlm.nih.gov/27549381/), n = 2 | Orphanet clinical synthesis |
| Shared terms | 8 | 8 |
| Unique terms | 25 | 51 |
| Jaccard index | 0.095 | 0.095 |
| Inheritance annotation | HP:0000006 (Autosomal dominant inheritance) | "not applicable" |

The disease-defining features sit on opposite sides. HP:0000201 (Pierre-Robin sequence) at 2/2, HP:0000175 (Cleft palate) at 1/2 and HP:0006297 (Enamel hypoplasia) at 2/2 appear only in the OMIM branch. HP:0001249 (Intellectual disability), HP:0004322 (Short stature), HP:0001250 (Seizure) and HP:0000369 (Low-set ears) appear only in the Orphanet branch. The 8 shared terms include HP:0001873 (Thrombocytopenia), HP:0001274 (Agenesis of corpus callosum) and HP:0000252 (Microcephaly).

Other identifiers retrieved: ICD-10 Q93.5, ICD-11 LD44.M, MeSH supplementary concept C536898 (entry terms "Thrombocytopenia Robin sequence" and "Braddock Carey syndrome", no dedicated descriptor), UMLS C5774188 and C5192593, MedGen 1823961, GARD 0020779, no SNOMED CT code. Orphanet prevalence class is < 1/1,000,000, validated, with PMIDs 20578134 and 7515754 as sources. The older ORPHA:3323 "Braddock-Carey syndrome" is deprecated and moved to ORPHA:261323.

<i class="fa-solid fa-triangle-exclamation"></i> A knowledge base built from MONDO:0859569 alone inherits an n = 2 case-report profile and misses intellectual disability, short stature, seizures and absent speech, the features that dominate daily functioning. A base built from ORPHA:261323 alone misses Robin sequence, cleft palate and enamel hypoplasia, the triad that defines the gestalt. Both annotation sets should be merged with provenance and denominators recorded.

### <i class="fa-solid fa-magnifying-glass"></i> Finding 4: the interval has no NAHR architecture, so every case has private breakpoints

I quantified segmental duplication content from the UCSC `genomicSuperDups` track (hg38, track version 2014-10-14) through the UCSC Genome Browser REST API, using cytoBand boundaries 21q22.11 = chr21:30,200,000-34,400,000 and 21q22.12 = chr21:34,400,000-36,400,000.

{{figure:plot_3.png|caption=Segmental duplication content of the 21q22.11-q22.12 Braddock-Carey interval compared with the recurrent 22q11.2 deletion region. Coverage is 3.63 % against 32.26 %, and the count of directly oriented intrachromosomal blocks of 10 kb or more, the substrate NAHR requires, is 0 against 26.}}

| Metric | 21q22.11-q22.12 | 22q11.2 (positive control) |
|---|---|---|
| Window | chr21:30.2-36.4 Mb (6.2 Mb) | chr22:18.0-22.0 Mb (4.0 Mb) |
| SD coverage | 225,166 bp (3.63 %) | 1,290,290 bp (32.26 %) |
| SD alignments | 114 | 518 |
| Intrachromosomal blocks ≥ 10 kb | 0 | 138 |
| At ≥ 98 % identity | 0 | 74 |
| Directly oriented | **0** | **26** |

Of the 114 SD alignments in the Braddock-Carey window, exactly one has chr21 as its partner: chr21:34,374,239-34,495,759 (121,520 bp, fracMatch 0.9998) paired with chr21:7,743,710-7,865,746 in 21p11.2. That partner lies across the centromere, so recombination between the pair would excise the centromere and yield an acentric product. The block is absent from GRCh37 (chr21:1-9,411,193 is an N-gap) and is newly assembled GRCh38 acrocentric short-arm sequence. The other 23 merged loci are all interchromosomal, 1,088 bp to 16,416 bp, 90.4-97.2 % identity. The hg19 build confirms the pattern: chr21:35-40 Mb returns 11 SD blocks, all 1,069-3,214 bp, all interchromosomal, none ≥ 10 kb.

The clinical literature matches this prediction. Breakpoints in published cases are individually characterised and non-identical, and Oegema states the consequence directly: *"the phenotypes described are variable with location and size of the deletion"* ([PMID: 21031080](https://pubmed.ncbi.nlm.nih.gov/21031080/)). Byrd describes the lesion in her patient as *"a unique deletion"* ([PMID: 21204218](https://pubmed.ncbi.nlm.nih.gov/21204218/)).

<i class="fa-solid fa-lightbulb"></i> This separates the disease from the recurrent genomic disorders it is grouped with. 22q11.2 deletion syndrome, Williams syndrome and Smith-Magenis syndrome are recurrent because flanking directly oriented low-copy repeats make the same deletion happen repeatedly, giving each a fixed interval, a fixed gene list and a stable definition. 21q22.11-q22.12 has none of that. Three consequences follow: the disease reduces to "a 21q22.11-q22.12 deletion that includes RUNX1"; the variable expressivity reported throughout the case literature is partly an artifact of variable lesions; and the natural experiments that dissociate RUNX1 from the craniofacial phenotype exist only because breakpoints are random. Recurrent disorders cannot be dissected this way.

DECIPHER holds no 21q22 deletion syndrome entry. I enumerated syndrome IDs 1-140 with spot checks to 200 on DECIPHER v11.43 and recovered 65 syndrome records; the only chromosome 21 entry is ID 48, an APP duplication at 21q21.3.

### <i class="fa-solid fa-dna"></i> Finding 5: three drivers, not one

Gene-by-gene dissection of the interval, combining Ensembl gene content, gnomAD v4.1 constraint and ClinGen dosage curation, identifies four LoF-constrained and dosage-curated genes in the window, of which three lie inside the nominal interval.

{{figure:plot_4.png|caption=Gene map of chr21:33.5-38.5 Mb (GRCh38) against gnomAD v4.1 LOEUF, with 21q22.11, 21q22.12 and 21q22.13 shaded. The three drivers inside the nominal interval are SON and ITSN1 at 21q22.11 and RUNX1 at 21q22.12. DYRK1A at 21q22.13 lies distal and defines a separate syndrome.}}

| Gene | HGNC | Band | GRCh38 Mb | LOEUF | ClinGen HI | Attributed phenotype |
|---|---|---|---|---|---|---|
| SON | HGNC:11183 | 21q22.11 | 33.543-33.577 | 0.053 | 3 | intellectual disability |
| DONSON | HGNC:2993 | 21q22.11 | 33.560-33.589 | 0.892 | | |
| ITSN1 | HGNC:6183 | 21q22.11 | 33.642-33.900 | 0.301 | 1 | microcephaly, corpus callosum |
| ATP5PO | HGNC:850 | 21q22.11 | 33.901-33.916 | 0.834 | | |
| RCAN1 | HGNC:3040 | 21q22.12 | 34.513-34.615 | 0.795 | 0 | |
| CLIC6 | HGNC:2065 | 21q22.12 | 34.669-34.718 | 1.036 | | |
| **RUNX1** | HGNC:10471 | 21q22.12 | 34.788-35.049 | 0.651 | 3 | thrombocytopenia, leukaemia risk |
| SETD4 | HGNC:1258 | 21q22.12 | 36.035-36.079 | 1.008 | | |
| CBR1 | HGNC:1548 | 21q22.12 | 36.070-36.073 | 1.712 | | |
| MORC3 | HGNC:23572 | 21q22.12 | 36.320-36.386 | 0.383 | | |
| CHAF1B | HGNC:1911 | 21q22.12-q22.13 | 36.385-36.419 | 0.279 | | |
| SIM2 | HGNC:10883 | 21q22.13 | 36.699-36.751 | 0.592 | | |
| HLCS | HGNC:4976 | 21q22.13 | 36.749-36.990 | 0.888 | 30 (recessive) | |
| TTC3 | HGNC:12393 | 21q22.13 | 37.073-37.203 | 0.816 | | |
| DYRK1A | HGNC:3091 | 21q22.13 | 37.366-37.526 | 0.197 | 3 | MONDO:0013578, separate entity |
| KCNJ6 | HGNC:6267 | 21q22.13 | 37.607-38.121 | 0.459 | 0 | |
| ERG | HGNC:3446 | 21q22.2 | 38.380-38.662 | 0.284 | | |

SON is among the most LoF-depleted genes in the genome: pLI 1.000, LOEUF 0.053, 4 observed LoF variants against 173.3 expected, ClinGen HI 3, causing MONDO:0014936 (ZTTK syndrome), OMIM 617140. Takenouchi makes the attribution explicitly: *"we have established that haploinsufficiency of SON causes a new recognizable syndrome of intellectual disability"*, that *"SON is located within 21q22.11, a critical region for Braddock-Carey syndrome"*, and *"we suggest that the intellectual disability observed in Braddock-Carey syndrome could be accounted for by haploinsufficiency of SON"* ([PMID: 27256762](https://pubmed.ncbi.nlm.nih.gov/27256762/)).

ITSN1 carries pLI 1.000, LOEUF 0.301, ClinGen HI 1 and no OMIM phenotype. Fukai compared a de novo 1.4 Mb 21q22.11 deletion against 16 previously reported patients: *"ITSN1 was the only gene deleted or disrupted in all cases"*, and *"Microcephaly and brain structural abnormalities including polymicrogyria and agenesis/hypoplasia of the corpus callosum may also result from haploinsufficiency of ITSN1"* ([PMID: 24458657](https://pubmed.ncbi.nlm.nih.gov/24458657/)). Those two features are among the 8 terms shared between the OMIM and Orphanet annotation branches.

All remaining genes in the window are recessive, unconstrained or never dosage-curated: KCNE1 and KCNE2 (ClinGen gene-disease validity Limited and Disputed), CLDN14 (recessive), HLCS (recessive, HI 30), PIGP (recessive), RCAN1 (HI 0), VPS26C (HI 0), KCNJ6 (HI 0).

<i class="fa-solid fa-lightbulb"></i> This resolves the contradiction from iteration 1. The RUNX1-centred craniofacial chain built from the mouse palate literature could not explain why Izumi's RUNX1-sparing patient had Robin sequence. The answer is that the syndrome has no single causal gene. It is a contiguous gene deletion in the strict sense, and the phenotype is the sum of independent haploinsufficiencies that happen to be neighbours.

The gene map also predicts the clinical gradient that Katzaki inferred from observation alone. A deletion confined to 21q22.12 around RUNX1 gives isolated FPDMM-like thrombocytopenia. Extending proximally into 21q22.11 to take SON and ITSN1 adds intellectual disability, microcephaly and corpus callosum agenesis, producing the full Braddock-Carey picture. Extending distally past 21q22.13 to DYRK1A adds a separate microcephaly-intellectual disability syndrome on top.

### <i class="fa-solid fa-database"></i> Finding 6: the deletion is absent from 63,046 population genomes

Searching the gnomAD v4 structural variant callset (63,046 individuals, maximum AN 126,092) over chr21:34.0-38.5 Mb returns 3,204 SVs, of which 175 overlap RUNX1 and 90 of those are deletions. Every one is small or intragenic. The largest PASS deletions touching RUNX1 are 10.0 kb (AC 1), 6.8 kb (AC 32) and 6.3 kb (AC 64). The only SV removing RUNX1 entirely is a 20.99 Mb call carrying the UNRESOLVED filter on paired-end evidence alone, which is not a credible constitutional variant. The 21q22.11 subregion containing SON, DONSON and ITSN1 has 20 deletions above 5 kb, largest 41 kb, all intronic or single-gene.

**No multigenic 21q22 deletion exists in 63,046 population controls.** This supports full penetrance and strong selection, and justifies classifying any such deletion found in a patient as pathogenic rather than as a variant of uncertain significance.

<i class="fa-solid fa-triangle-exclamation"></i> One artifact to exclude when calling CNVs here: gnomAD DEL_chr21_1ec42f20 at chr21:34,375,808-34,494,808 (119 kb) is reported at AF 0.499, AC 62,911 with a LoF consequence over KCNE1. Its boundaries coincide with the 121.5 kb segmental duplication at chr21:34,374,239-34,495,759 that is 99.98 % identical to a 21p11.2 paralogue, so it is a read-mapping artifact of newly assembled GRCh38 acrocentric sequence.

### <i class="fa-solid fa-chart-line"></i> Finding 7: pLI fails on RUNX1

RUNX1 pLI fell from 0.654 in gnomAD v2.1.1 to **0.070** in v4.1 as sample size grew, while ClinGen scores the gene haploinsufficiency 3 with an established dominant phenotype. The reason is statistical. pLI is a posterior probability that depends on the expected LoF count, and RUNX1 is short, with 42.8 expected LoF variants. The model cannot accumulate enough evidence to reach a high pLI even for a proven haploinsufficient cancer predisposition gene. LOEUF (0.651) and the ClinGen curation should be used instead. Any automated pipeline filtering candidate genes at pLI > 0.9 discards RUNX1.

### <i class="fa-solid fa-flask"></i> Finding 8: the mouse and iPSC allelic series fixes the dosage relationship

| Copies | System | Result | PMID |
|---|---|---|---|
| 0 | Mouse | *"Null mutations in mouse AML1 result in midgestational lethality with a complete lack of fetal liver hematopoiesis"* | [11070161](https://pubmed.ncbi.nlm.nih.gov/11070161/) |
| 1, embryonic | Mouse | *"haploinsufficiency results in a dramatic change in the temporal and spatial distribution of HSCs"* | [11070161](https://pubmed.ncbi.nlm.nih.gov/11070161/) |
| 1, adult | Mouse | *"loss of a single AML1 allele resulted in a 50% reduction in long-term repopulating hematopoietic stem cells (LTR-HSCs)"*; *"a decrease in CD4(+) T cells, leading to an inversion of the CD4(+) to CD8(+) T-cell ratio and a decrease in circulating platelets"* | [15297309](https://pubmed.ncbi.nlm.nih.gov/15297309/) |
| 1, human iPSC | In vitro | *"were clearly defective in the emergence of hematopoietic progenitors and differentiation of megakaryocytes"*; *"showing that the mutations were of loss-of-function type"* | [24732596](https://pubmed.ncbi.nlm.nih.gov/24732596/) |
| 1 + second hit | Mouse | Runx1+/- with Msh2-/- transforms to AML; *"preemptive treatment with JAK1/2 and STAT3 inhibitors at the preleukemic stage led to a significant delay in progression and prolonged overall survival"* | [43190461](https://pubmed.ncbi.nlm.nih.gov/43190461/) |

One RUNX1 copy is enough to build a haematopoietic system but not enough to build a normal platelet compartment, which is exactly the human picture: thrombocytopenia from birth in 13/13 RUNX1-deleted cases, with no congenital anaemia or neutropenia. The iPSC result establishes loss of function, the functional class a whole-gene deletion produces, which licenses importing FPDMM natural history and the 35-45 % lifetime malignancy risk into counselling for this disease. The Msh2 model shows haploinsufficiency is permissive, not sufficient: leukaemia needs accumulated somatic second hits, matching the observed human latency.

### <i class="fa-solid fa-microscope"></i> Finding 9: RUNX1 molecular architecture, with two reference-database traps

| Field | Value |
|---|---|
| HGNC | HGNC:10471 (RUNX family transcription factor 1), previous symbols AML1, CBFA2 |
| Ensembl / UniProt / NCBI Gene | ENSG00000159216 / Q01196 / 861 |
| CCDS | CCDS13639, CCDS42922, CCDS46646 |
| MANE/RefSeq span, GRCh38 | chr21:34,787,800-35,049,302, minus strand, 261,502 bp |
| Ensembl gene span, GRCh38 | chr21:34,787,801-36,004,667 (inflated by a 5'-extended transcript ENST00000475045) |
| Build offset | GRCh37 = GRCh38 + 1,372,300 in this region, verified against 22 gene starts |
| P1 (distal) TSS | chr21:35,049,302, drives RUNX1c, 480 aa, NM_001754.5, Q01196-8, MANE Select |
| P2 (proximal) TSS | chr21:34,888,699, drives RUNX1b (453 aa, NM_001001890.3, Q01196-1) and RUNX1a (250 aa, NM_001122607.2, Q01196-3) |
| P1-P2 distance | 160,603 bp |
| Runt domain | residues 50-178 (UniProt DOMAIN feature) |
| Partner | HGNC:1539 (core-binding factor subunit beta), 16q22.1, so it cannot be co-deleted in cis |

<i class="fa-solid fa-triangle-exclamation"></i> **Trap 1, isoform naming.** UniProt isoform names do not map onto the literature's RUNX1a/b/c. UniProt "AML-1C" (Q01196-3) is the 250 aa product the literature calls RUNX1a. The 480 aa product the literature calls RUNX1c is UniProt "AML-1G" (Q01196-8). UniProt's displayed canonical is the 453 aa RUNX1b while MANE Select is the 480 aa RUNX1c. Cross-database isoform statements need the accession, not the letter.

<i class="fa-solid fa-triangle-exclamation"></i> **Trap 2, no transactivation domain feature.** UniProt Q01196 carries no explicit REGION feature for a transactivation or inhibitory domain. The conventional 291-371 transactivation boundary is represented only indirectly through KAT6A (291-371) and KAT6B (307-400) coactivator interaction regions. ACMG PM1 can be applied to the Runt domain on direct UniProt evidence; it cannot be applied to a transactivation domain on UniProt evidence alone. All five PDB entries (1CMO, 1CO1, 1E50, 1H9D, 1LJM) cover only the Runt domain.

The dual-promoter architecture has a consequence for variant interpretation. The only ClinVar CNV tagged to this disease, VCV004686718 at chr21:33,875,015-34,972,115 x1 (1,097,100 bp, Likely pathogenic, linked to OMIM 619980, MedGen C5774188 and MONDO:0859569), deletes RUNX1 only partially. It removes chr21:34,787,801-34,972,115, taking out the P2 promoter and the RUNX1a and RUNX1b first exons while stopping 77 kb short of the P1 promoter. It also excludes SON and DONSON while truncating ITSN1 at the 5' breakpoint. A pipeline that calls RUNX1 involvement by whole-gene overlap would miss it.

### <i class="fa-solid fa-heart-pulse"></i> Finding 10: management evidence, and the prognostic penalty of syndromic status

No disease-modifying therapy exists. Care has three tracks that do not interact therapeutically.

| Domain | Quantified evidence | PMID |
|---|---|---|
| Airway technique use | MDO 66.3 %, tracheostomy 25.4 %, TLA 8.3 % across 1,289 infants at 38 centres | [37184511](https://pubmed.ncbi.nlm.nih.gov/37184511/) |
| Reoperation | *"Patients undergoing MDO were less likely to need a second airway operation compared with patients undergoing TLA (3.5% versus 17.8%; P < 0.001)"* | [37184511](https://pubmed.ncbi.nlm.nih.gov/37184511/) |
| Complication odds vs TLA | tracheostomy OR 5.39, MDO OR 2.8 (25-study meta-analysis) | [38845304](https://pubmed.ncbi.nlm.nih.gov/38845304/) |
| Polysomnography | all MDO cohorts improved AHI and oxygen nadir; no TLA cohort did (22 studies) | [41296510](https://pubmed.ncbi.nlm.nih.gov/41296510/) |
| Decannulation | *"ND rate was higher in non-syndromic patients (93% non-syndromic vs 27% syndromic; P < .0001)"*, adjusted HR 12.5 (95 % CI 3.3-50.0) | [37497838](https://pubmed.ncbi.nlm.nih.gov/37497838/) |
| Malignancy risk | germline RUNX1 lesions *"characterized by thrombocytopenia and a life-long risk (35-45%) of hematological malignancies"* | [36789433](https://pubmed.ncbi.nlm.nih.gov/36789433/) |
| Donor safety | related-donor transplant risks donor-derived leukaemia if the donor shares the germline variant | [42543658](https://pubmed.ncbi.nlm.nih.gov/42543658/) |
| Surveillance framework | ERN PaedCan standard clinical practice covers RUNX1 germline carriers | [36775010](https://pubmed.ncbi.nlm.nih.gov/36775010/) |

Because this disease is by definition syndromic Robin sequence, the favourable non-syndromic decannulation statistics do not apply, and the adjusted hazard ratio of 12.5 against natural decannulation sets realistic counselling expectations.

The one documented AML in a 21q22 deletion patient carries a mechanistic detail worth recording: *"The leukemic clone had trisomy 21 resulting from duplication of chromosome 21 containing the RUNX1 deletion. This shows that genes other than RUNX1 must also play a role in AML associated with trisomy 21"* ([PMID: 18487507](https://pubmed.ncbi.nlm.nih.gov/18487507/)). The clone duplicated the deleted chromosome, which cannot restore RUNX1 dosage.

### <i class="fa-solid fa-circle-question"></i> Finding 11: RUNX1 is conserved to Drosophila, but no animal counterpart of the syndrome exists

Ensembl Compara returns 208 RUNX1 orthologues. All ten species checked are one-to-one orthologues.

| Species | NCBITaxon | Ensembl gene | NCBI GeneID |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 (Homo sapiens) | ENSG00000159216 | 861 |
| Mus musculus | NCBITaxon:10090 (Mus musculus) | ENSMUSG00000022952 | 12394 |
| Rattus norvegicus | NCBITaxon:10116 (Rattus norvegicus) | ENSRNOG00000001704 | 50662 |
| Danio rerio | NCBITaxon:7955 (Danio rerio) | ENSDARG00000087646 | 58126 |
| Gallus gallus | NCBITaxon:9031 (Gallus gallus) | ENSGALG00010012917 | 396152 |
| Xenopus tropicalis | NCBITaxon:8364 (Xenopus tropicalis) | ENSXETG00000034820 | |
| Drosophila melanogaster | NCBITaxon:7227 (Drosophila melanogaster) | FBgn0002576 (runt) | |

Dog (ENSCAFG00845026139, GeneID 487746), rhesus macaque (ENSMMUG00000001649), pig (ENSSSCG00000035537) and cattle (ENSBTAG00000004742) are likewise one-to-one. Function is conserved: *"The conserved transcription factor Runx1 is essential for definitive hematopoiesis and primitive hematopoietic macrophage development"*, and zebrafish lineage tracing labels *"primitive hematopoietic blood cells, and emerging definitive hematopoietic stem and progenitor cells (HSPCs) in the dorsal aorta"* ([PMID: 43164215](https://pubmed.ncbi.nlm.nih.gov/43164215/)).

**No naturally occurring animal counterpart is reported.** The syndrome is defined by simultaneous loss of functionally unrelated neighbours, and that gene order is not preserved as a deletable syntenic unit that a spontaneous animal mutation would reproduce. The haematopoietic branch of the mechanism transfers to animals; the craniofacial and neurodevelopmental branches do not.

---

## Mechanistic model

### The causal chain

```dot
digraph brdcs1 {
  rankdir=LR;
  "NHEJ/MMBIR repair\nerror" -> "De novo 21q22.11-q22.12\ndeletion, private breakpoints";
  "De novo 21q22.11-q22.12\ndeletion, private breakpoints" -> "RUNX1\nhaploinsufficiency";
  "De novo 21q22.11-q22.12\ndeletion, private breakpoints" -> "SON\nhaploinsufficiency";
  "De novo 21q22.11-q22.12\ndeletion, private breakpoints" -> "ITSN1\nhaploinsufficiency";
  "De novo 21q22.11-q22.12\ndeletion, private breakpoints" -> "Unidentified\ncraniofacial driver" [style=dashed];

  "RUNX1\nhaploinsufficiency" -> "Fewer CBF\nheterodimers at targets";
  "Fewer CBF\nheterodimers at targets" -> "Impaired megakaryocyte\ndifferentiation";
  "Impaired megakaryocyte\ndifferentiation" -> "Defective platelet\nformation";
  "Defective platelet\nformation" -> "Thrombocytopenia\n13/13 cases";
  "Impaired megakaryocyte\ndifferentiation" -> "Dense granule deficiency\nprolonged bleeding time";
  "RUNX1\nhaploinsufficiency" -> "50% reduction in\nLTR-HSC pool";
  "50% reduction in\nLTR-HSC pool" -> "Somatic second hits\nclonal expansion";
  "Somatic second hits\nclonal expansion" -> "MDS / AML\n35-45% lifetime";

  "SON\nhaploinsufficiency" -> "Mis-splicing of\nneurodevelopmental transcripts" [style=dashed];
  "Mis-splicing of\nneurodevelopmental transcripts" -> "Intellectual disability";
  "ITSN1\nhaploinsufficiency" -> "Reduced clathrin endocytosis\nand GEF signalling" [style=dashed];
  "Reduced clathrin endocytosis\nand GEF signalling" -> "Microcephaly,\ncorpus callosum agenesis";

  "Unidentified\ncraniofacial driver" -> "Reduced pharyngeal\narch 1 growth" [style=dashed];
  "Reduced pharyngeal\narch 1 growth" -> "Micrognathia";
  "Micrognathia" -> "Glossoptosis";
  "Glossoptosis" -> "Failed palatal\nshelf fusion";
  "Glossoptosis" -> "Upper airway\nobstruction";
  "Failed palatal\nshelf fusion" -> "Cleft palate";
  "Upper airway\nobstruction" -> "Feeding difficulty,\nfailure to thrive";
}
```

### The chain, numbered

1. An error in DNA double-strand break repair during gametogenesis or early embryogenesis **leads to** a heterozygous interstitial deletion of 21q22.11-q22.12 with private, non-recurrent breakpoints. (Human clinical breakpoint reports; computational demonstration of absent NAHR architecture.)
2. The deletion **results in** loss of one functional copy of every gene within the interval, which for the dosage-sensitive subset **leads to** roughly 50 % reduction in gene product. (Inferred for most genes; demonstrated for RUNX1 by patient iPSC studies.)
3. The chain then **branches** along three routes, because the deleted genes are functionally unrelated.

**Branch A, haematopoietic (RUNX1).**

4. Reduced RUNX1 protein **results in** fewer functional CBF heterodimers at target promoters and enhancers, because RUNX1 binds through GO:0000978 (RNA polymerase II cis-regulatory region sequence-specific DNA binding) and requires CBFB for stable DNA contact. UniProt states it directly: *"Heterodimer with CBFB. RUNX1 binds DNA as a monomer and through the Runt domain. DNA-binding is increased by heterodimerization."* (In vitro, biochemical.)
5. Reduced CBF occupancy **leads to** under-transcription of targets driving GO:0030219 (megakaryocyte differentiation) in CL:0000050 (megakaryocyte-erythroid progenitor cell) and CL:0000556 (megakaryocyte). (Model organism and in vitro.)
6. Impaired megakaryocyte maturation **results in** defective GO:0030220 (platelet formation) in UBERON:0002371 (bone marrow). (Model organism; patient marrow studies.)
7. Defective platelet formation **leads to** reduced CL:0000233 (platelet) counts in UBERON:0000178 (blood), presenting as HP:0001873 (Thrombocytopenia) from birth. (Human clinical, 13/13 RUNX1-deleted cases.)
8. Reduced RUNX1 dosage in parallel **results in** qualitatively abnormal platelets with dense granule deficiency, giving HP:0011869 (Abnormal platelet function) and HP:0003010 (Prolonged bleeding time). Bleeding is therefore out of proportion to the count. (Human clinical, FPDMM cohorts.)
9. Reduced RUNX1 dosage in CL:0000037 (hematopoietic stem cell) **leads to** a stem cell pool with altered self-renewal and selective advantage for clones acquiring a somatic second hit. (Model organism: 50 % LTR-HSC reduction.)
10. Somatic second hits **result in** clonal expansion and transformation of CL:0000835 (myeloblast) populations, giving HP:0002863 (Myelodysplasia) or HP:0004808 (Acute myeloid leukemia), MONDO:0018881 (myelodysplastic syndrome) or MONDO:0018874 (acute myeloid leukemia). (Human clinical cohorts.)

**Branch B, neurodevelopmental (SON and ITSN1).**

11. Loss of one SON copy **results in** reduced spliceosomal SON and **leads to** mis-splicing of neurodevelopmental transcripts through GO:0000398 (mRNA splicing, via spliceosome). (Human clinical and in vitro, from ZTTK syndrome.)
12. Mis-splicing **results in** HP:0001263 (Global developmental delay) and HP:0001249 (Intellectual disability). The attribution within this syndrome is an inference by overlap, stated as a suggestion by the authors of PMID 27256762.
13. Loss of one ITSN1 copy **results in** reduced GO:0072583 (clathrin-dependent endocytosis) and GO:0005085 (guanyl-nucleotide exchange factor activity) at the synapse and growth cone. (In vitro and model organism.)
14. Impaired endocytic and GEF signalling during corticogenesis **leads to** reduced growth of UBERON:0000956 (cerebral cortex) and failure of midline axon guidance across UBERON:0002336 (corpus callosum), giving HP:0000252 (Microcephaly) and HP:0001274 (Agenesis of corpus callosum). (Inferred from human deletion mapping; the cellular step is not demonstrated in patient tissue.)

**Branch C, craniofacial (driver unresolved).**

15. Loss of one or more genes **results in** reduced growth of UBERON:0004362 (pharyngeal arch 1) derivatives during weeks 6-10 of gestation. The responsible gene is not identified. (Inferred.)
16. Reduced first arch growth **leads to** a hypoplastic UBERON:0001684 (mandible), giving HP:0000347 (Micrognathia).
17. Micrognathia **results in** posterior displacement of UBERON:0001723 (tongue), giving HP:0000162 (Glossoptosis).
18. The displaced tongue **leads to** mechanical interference with elevation and fusion of the UBERON:0001716 (secondary palate) shelves, giving HP:0000175 (Cleft palate), and in parallel **results in** HP:0002781 (Upper airway obstruction). Robin's neonatal review states the mechanics: *"The presence of glossoptosis can also obstruct fusion of the palatal shelves during development, resulting in the characteristic wide U-shaped cleft palate"* ([PMID: 39616138](https://pubmed.ncbi.nlm.nih.gov/39616138/)). The three features together constitute HP:0000201 (Pierre-Robin sequence).
19. Airway obstruction and the palatal defect **result in** HP:0011968 (Feeding difficulties) and HP:0001508 (Failure to thrive), contributing to HP:0004322 (Short stature).

### A RUNX1-dependent route to cleft palate that is a modifier, not the driver

Mouse work defines a separate, direct epithelial route from RUNX1 loss to anterior cleft palate. Runx1 is expressed in medial edge epithelium: *"Runx1 is expressed in medial edge epithelial (MEE) cells of the palatal shelf. Conditionally rescued Runx1(-/-) mice showed limited clefting in the anterior junction between the primary and the secondary palatal shelves"* ([PMID: 19000669](https://pubmed.ncbi.nlm.nih.gov/19000669/)). Epithelial Runx1 deletion downregulates Tgfb3 and exogenous TGFB3 rescues the clefting in culture: *"Tgfb3 is therefore a critical target of Runx1 signaling, and this signaling axis could be mediated by Stat3 activation"* ([PMID: 30046048](https://pubmed.ncbi.nlm.nih.gov/30046048/)). The obligate cofactor shows the same requirement: *"we provide the first evidence that Cbfb is a prerequisite for anterior palatogenesis and acts as an obligatory cofactor in the Runx1/Cbfb-Stat3-Tgfb3 signaling axis"*, with folic acid rescue ([PMID: 31171577](https://pubmed.ncbi.nlm.nih.gov/31171577/)). Human population genetics adds support: a multi-ancestry meta-analysis of 44,094 individuals including 9,381 cases found *"two loci ( NTRK1 and RUNX1 ) only associated with NSOC"* ([PMID: 39711721](https://pubmed.ncbi.nlm.nih.gov/39711721/)).

```dot
digraph palate {
  rankdir=TB;
  "FGF18 (mesenchyme)" -> "RUNX1/CBFB (medial\nedge epithelium)";
  "RUNX1/CBFB (medial\nedge epithelium)" -> "SOCS3 restrained";
  "SOCS3 restrained" -> "STAT3 phosphorylation";
  "STAT3 phosphorylation" -> "TGFB3 expression";
  "TGFB3 expression" -> "MEE seam disintegration";
  "MEE seam disintegration" -> "Anterior palatal fusion";
  "RUNX1 haploinsufficiency" -> "TGFB3 reduced" [style=dashed];
  "TGFB3 reduced" -> "Seam persists,\nanterior cleft" [style=dashed];
}
```

<i class="fa-solid fa-scale-balanced"></i> This axis cannot be the primary craniofacial mechanism of the syndrome, because the Izumi RUNX1-sparing patient still had Robin sequence. RUNX1 is best recorded as a modifier of the palatal phenotype, with mandibular hypoplasia from an unidentified neighbour as the primary driver.

---

## The 15 template sections

### 1. Disease information

| Field | Value |
|---|---|
| Preferred label | Braddock-Carey syndrome 1 |
| MONDO | MONDO:0859569 (Braddock-Carey syndrome 1) |
| OMIM | 619980 (phenotypic series PS619980) |
| Orphanet | ORPHA:261323, mapping to MONDO:0016845 (21q22.11q22.12 microdeletion syndrome); ORPHA:3323 deprecated |
| ICD-10 / ICD-11 | Q93.5 / LD44.M |
| MeSH | supplementary concept C536898, no dedicated descriptor |
| UMLS / MedGen / GARD | C5774188 / 1823961 / 0020779 |
| SNOMED CT | none in MedGen |
| Abbreviation | BRDCS1 |
| Synonyms | Braddock-Carey syndrome; 21q22.11-q22.12 contiguous gene deletion syndrome encompassing RUNX1; thrombocytopenia-Robin sequence syndrome |
| Category | Chromosomal (contiguous gene deletion) |
| Causal gene | HGNC:10471 (RUNX family transcription factor 1), with co-deleted modifiers |
| Distinct entity | MONDO:0859570 (braddock-carey syndrome 2), OMIM 619981, caused by biallelic KIF15 (HGNC:17273), 3p21.31, autosomal recessive |

Information source is individual case reports aggregated into disease-level records, not EHR. All 33 HPO annotations on the OMIM branch derive from a single 2-patient paper.

<i class="fa-solid fa-triangle-exclamation"></i> The name is a trap for automated pipelines. "Braddock-Carey syndrome" without a numeral is ambiguous, and BRDCS2 is a KIF15 disorder with no relation to chromosome 21: *"we report a BCS genocopy characterized by congenital thrombocytopenia and PRS that is caused by a loss-of-function mutation in KIF15 in a consanguineous Saudi Arabian family"* ([PMID: 28150392](https://pubmed.ncbi.nlm.nih.gov/28150392/)).

### 2. Etiology

**Causal factor:** a heterozygous, almost always de novo, interstitial deletion of 21q22.11-q22.12 removing one copy of RUNX1 and a variable number of neighbours. Deletion sizes in published cases range from about 1.9 Mb to about 9.9 Mb.

**Genetic risk factors:** the deletion itself is the causal variant. ClinGen scores RUNX1, SON and DYRK1A at haploinsufficiency 3 and ITSN1 at 1. Deletion size and gene content are the main determinants of severity, which is the sense in which "modifier genes" apply here: the modifiers are the co-deleted neighbours, not unlinked loci.

**Environmental risk factors:** none established. De novo structural rearrangements arise from DNA repair errors, and no exposure has been linked to 21q22 breakpoint formation. Advanced parental age is not documented for this lesion.

**Protective factors:** none identified, genetic or environmental. gnomAD contains no healthy carrier of a multigenic 21q22 deletion.

**Gene-environment interactions:** folic acid rescues the anterior cleft palate of Cbfb-deficient mice ([PMID: 31171577](https://pubmed.ncbi.nlm.nih.gov/31171577/)), which is model organism evidence for a modifiable component of the craniofacial branch. It has not been tested in patients and is a hypothesis. Avoiding unnecessary genotoxic exposure is a reasonable precaution given that progression to myeloid neoplasm requires somatic second hits, but no exposure study exists in this population.

### 3. Phenotypes

Frequencies, HPO terms and Wilson intervals are given in Finding 2 above. Characteristics by phenotype:

| Phenotype | Type | Onset | Severity | Course | Quality of life impact |
|---|---|---|---|---|---|
| HP:0001873 (Thrombocytopenia) | laboratory abnormality | congenital | mild to moderate | stable, lifelong | bleeding precautions, perioperative planning |
| HP:0011869 (Abnormal platelet function) | laboratory abnormality | congenital | variable | stable | bleeding out of proportion to count |
| HP:0000201 (Pierre-Robin sequence) | physical manifestation | neonatal | severe when present | improves with mandibular growth and surgery | dominates the first year, airway and feeding |
| HP:0000347 (Micrognathia) | clinical sign | congenital | variable | partly self-correcting | drives the airway problem |
| HP:0000175 (Cleft palate) | physical manifestation | congenital | moderate | surgically corrected at 9-18 months | speech, feeding, hearing |
| HP:0001249 (Intellectual disability) | behavioural | apparent in childhood | variable, can be severe | stable, non-progressive | dominates long-term functioning |
| HP:0001274 (Agenesis of corpus callosum) | imaging finding | congenital | structural | static | contributes to the cognitive profile |
| HP:0000252 (Microcephaly) | clinical sign | congenital or postnatal | variable | static or progressive | correlates with cognitive outcome |
| HP:0004322 (Short stature) | clinical sign | infancy | mild to moderate | persistent | nutrition-linked |
| HP:0006297 (Enamel hypoplasia) | physical manifestation | as teeth erupt | moderate | static per tooth | dental caries, repeated restorative work |
| HP:0001627 (Abnormal heart morphology) | clinical sign | congenital | variable | surgically corrected | subset only |
| HP:0004808 (Acute myeloid leukemia) / HP:0002863 (Myelodysplasia) | laboratory and clinical | childhood to adult | severe | progressive | the dominant adult risk |

Additional terms reported in the broader deletion literature and in germline RUNX1 disease: HP:0003010 (Prolonged bleeding time), HP:0000967 (Petechiae), HP:0000421 (Epistaxis), HP:0000964 (Eczematoid dermatitis), HP:0002719 (Recurrent infections), HP:0001252 (Hypotonia), HP:0001250 (Seizure), HP:0000365 (Hearing impairment), HP:0011968 (Feeding difficulties), HP:0002781 (Upper airway obstruction), HP:0000316 (Hypertelorism), HP:0000369 (Low-set ears), HP:0001508 (Failure to thrive), HP:0002023 (Anal atresia), HP:0000162 (Glossoptosis), HP:0000164 (Abnormality of the dentition).

No EQ-5D, SF-36 or PROMIS data exist for this disease. Quality of life statements above are inferences from the organ systems involved.

### 4. Genetic and molecular information

Covered in detail in Findings 5, 6, 7 and 9. Summary of the required fields:

- **Causal gene:** RUNX1, HGNC:10471, OMIM gene 601399, 21q22.12.
- **Variant type:** structural, whole-gene or multi-exon deletion. Point mutations in RUNX1 cause MONDO:0100083 (hereditary thrombocytopenia and hematological cancer predisposition syndrome associated with RUNX1), a different entity.
- **Classification:** ACMG PVS1 applies to whole-gene deletion because loss of function is the established mechanism and ClinGen scores RUNX1 haploinsufficiency 3. Combined with population absence, any multigenic 21q22.11-q22.12 deletion including RUNX1 should be classified pathogenic. The one ClinVar CNV tagged to the disease, VCV004686718, is Likely pathogenic.
- **Allele frequency:** zero multigenic deletions in 63,046 gnomAD v4 SV individuals.
- **Origin:** germline, de novo in nearly all reported cases. Somatic RUNX1 lesions are a separate oncology topic.
- **Functional consequence:** loss of function, established by patient iPSC work ([PMID: 24732596](https://pubmed.ncbi.nlm.nih.gov/24732596/)). Dominant negative is excluded for a deletion because no mutant protein is produced. In FPDMM point-mutation families, dominant negative mechanisms do occur, which distinguishes the two.
- **Modifier genes:** the co-deleted neighbours. SON, ITSN1 and, in larger deletions, DYRK1A.
- **Epigenetic information:** no DNA methylation episignature, histone modification study or chromatin dataset specific to this disease was found. This is a genuine gap, not an omission.
- **Chromosomal abnormalities:** the deletion itself. Complex rearrangements involving 21q22 are reported, including a pericentric inversion with simultaneous 21q11.2-21q21.1 duplication and 21q22.13-21q22.3 deletion in a child with myelodysplasia ([PMID: 21671372](https://pubmed.ncbi.nlm.nih.gov/21671372/)).

Molecular function terms for RUNX1: GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific), GO:0000978 (RNA polymerase II cis-regulatory region sequence-specific DNA binding), GO:0003700 (DNA-binding transcription factor activity), GO:0043565 (sequence-specific DNA binding), GO:0046982 (protein heterodimerization activity), GO:0001222 (transcription corepressor binding), GO:0000122 (negative regulation of transcription by RNA polymerase II). Complex and localisation: GO:0016513 (core-binding factor complex), GO:0090575 (RNA polymerase II transcription regulator complex), GO:0005634 (nucleus).

### 5. Environmental information

No environmental factor, toxin, radiation exposure, occupational exposure, lifestyle factor or infectious agent is established as a cause or trigger. The disease is a de novo structural mutation.

Two relationships with limited strength are worth recording. CHEBI:27470 (folic acid) rescues cleft palate in Cbfb-deficient mice ([PMID: 31171577](https://pubmed.ncbi.nlm.nih.gov/31171577/)), model organism evidence only. Genotoxic exposure drives somatic mutation in haematopoietic clones generally, so avoiding unnecessary chemotherapy and radiation is prudent in a population already carrying a permissive first hit, though no exposure study exists in this disease.

No infectious agent is involved. The condition is not transmissible and has no zoonotic dimension.

### 6. Mechanism and pathophysiology

Presented above as the numbered causal chain and the two Graphviz diagrams. The mechanistic categories map onto those steps as follows.

**Molecular pathways:** core-binding factor transcription (RUNX1 with CBFB) for Branch A; spliceosomal processing for SON; clathrin-mediated endocytosis and Rho-family GEF signalling for ITSN1; the Runx1/Cbfb-Stat3-Tgfb3 axis as a modifier of palatal fusion. TGF-beta receptor signalling, GO:0007179 (transforming growth factor beta receptor signaling pathway) and GO:0060395 (SMAD protein signal transduction), is the downstream effector of that axis. TGFB1/2 treatment of human embryonic palatal mesenchyme alters 566 transcripts, 234 clustering in growth, proliferation, development, morphology, movement, cell cycle and apoptosis, with RUNX1 among 11 genes known to be critical for palatogenesis ([PMID: 22514539](https://pubmed.ncbi.nlm.nih.gov/22514539/)).

**Cellular processes:** GO:0030097 (hemopoiesis), GO:0060216 (definitive hemopoiesis), GO:0035162 (embryonic hemopoiesis), GO:0030099 (myeloid cell differentiation), GO:0030219 (megakaryocyte differentiation), GO:0045652 (regulation of megakaryocyte differentiation), GO:0030220 (platelet formation), GO:0001837 (epithelial to mesenchymal transition), GO:0007596 (blood coagulation), GO:0007599 (hemostasis), GO:0060021 (roof of mouth development), GO:0060022 (hard palate development), GO:0060023 (soft palate development), GO:1903929 (primary palate development).

**Protein dysfunction:** haploinsufficiency through complete absence of one allele's product. No misfolding, aggregation or gain of function. The Runt domain (residues 50-178) and the CBFB interaction are intact on the remaining allele.

**Metabolic changes:** none specific to this disease. No metabolomic or lipidomic signature exists.

**Immune system involvement:** mouse Runx1 haploinsufficiency reduces CD4+ T cells and inverts the CD4:CD8 ratio ([PMID: 15297309](https://pubmed.ncbi.nlm.nih.gov/15297309/)). One human 21q22 deletion patient had a documented immune function defect alongside a platelet storage pool defect ([PMID: 21204218](https://pubmed.ncbi.nlm.nih.gov/21204218/)). HP:0002719 (Recurrent infections) is reported but not quantified.

**Tissue damage mechanisms:** none in the classical sense. The pathology is developmental deficiency and failure of lineage output, not injury.

**Biochemical abnormalities:** reduced transcription factor dosage. No enzyme deficiency, receptor dysfunction or ion channel defect is causal, despite KCNE1 and KCNJ6 lying in the interval.

**Epigenetic changes:** none characterised for this disease. In a related context, DNMT3A binds and methylates ETS1 and RUNX1 during megakaryogenesis, and hypermethylation impairs megakaryocyte production ([PMID: 40333970](https://pubmed.ncbi.nlm.nih.gov/40333970/)), which is a mechanism acting on RUNX1 rather than a feature of the deletion.

**Molecular profiling:** no transcriptomic, proteomic, metabolomic, lipidomic or single-cell dataset exists for patients with this deletion. Single-cell RNA sequencing of FPDMM iPSC-derived progenitors identifies depletion of a megakaryocyte-biased progenitor subpopulation with upregulated stress response, signal transduction regulation and immune signalling gene sets, plus augmented JNK phosphorylation; targeted inhibition of JNK and TGF-beta corrected the defect ([PMID: 33569577](https://pubmed.ncbi.nlm.nih.gov/33569577/)). That is the closest available molecular profile and it is from point-mutation FPDMM, not deletion.

**Genomic structural features:** the segmental duplication analysis in Finding 4.

### 7. Anatomical structures affected

| Structure | UBERON term | Involvement |
|---|---|---|
| Bone marrow | UBERON:0002371 (bone marrow) | defective megakaryopoiesis, site of clonal transformation |
| Blood | UBERON:0000178 (blood) | thrombocytopenia, abnormal platelet function |
| Mandible | UBERON:0001684 (mandible) | hypoplasia, bilateral and symmetric |
| Tongue | UBERON:0001723 (tongue) | glossoptosis, secondary to mandibular hypoplasia |
| Secondary palate | UBERON:0001716 (secondary palate) | failure of shelf elevation and fusion, midline |
| Hard palate | UBERON:0003216 (hard palate) | cleft, typically wide and U-shaped |
| Soft palate | UBERON:0001733 (soft palate) | cleft |
| Secondary palatal shelf | UBERON:0005619 (secondary palatal shelf) | the structure that fails to fuse |
| Pharyngeal arch 1 | UBERON:0004362 (pharyngeal arch 1) | developmental origin of the craniofacial branch |
| Upper respiratory tract | UBERON:0001557 (upper respiratory tract) | obstruction |
| Corpus callosum | UBERON:0002336 (corpus callosum) | agenesis or hypoplasia, midline |
| Cerebral cortex | UBERON:0000956 (cerebral cortex) | reduced growth, polymicrogyria reported |
| Enamel | UBERON:0001752 (enamel) | hypoplasia, generalised |
| Heart | UBERON:0000948 (heart) | structural defects in a subset |
| Interventricular septum | UBERON:0002094 (interventricular septum) | septal defects reported |
| Dorsal aorta | UBERON:0005805 (dorsal aorta) | embryonic site of RUNX1-dependent HSC emergence (model organism) |
| Spleen | UBERON:0002106 (spleen) | secondary, haematopoietic |
| Thymus | UBERON:0002370 (thymus) | T-cell changes reported in mouse |

**Body systems:** haematopoietic, craniofacial and skeletal, central nervous, respiratory (secondary), digestive (feeding, secondary), cardiovascular (subset), dental.

**Cell types:** CL:0000037 (hematopoietic stem cell), CL:0000049 (common myeloid progenitor), CL:0000050 (megakaryocyte-erythroid progenitor cell), CL:0000553 (megakaryocyte progenitor cell), CL:0000556 (megakaryocyte), CL:0000233 (platelet), CL:0000835 (myeloblast), CL:0000763 (myeloid cell), CL:0000115 (endothelial cell), CL:0011012 (neural crest cell), CL:0000066 (epithelial cell), CL:0000059 (ameloblast).

**Subcellular:** GO:0005634 (nucleus) for RUNX1 and SON function, GO:0016513 (core-binding factor complex), GO:0090575 (RNA polymerase II transcription regulator complex).

**Lateralization:** the craniofacial and brain features are midline or bilateral and symmetric. No lateralised phenotype is reported.

<i class="fa-solid fa-triangle-exclamation"></i> No looked-up CL term was found for hemogenic endothelial cell, and no GO term was found under the exact labels "endothelial cell to hematopoietic cell transition" or "palate development". The applicable GO parent for palate is GO:0060021 (roof of mouth development). These are left unannotated rather than guessed.

### 8. Temporal development

| Stage | Event | Evidence type |
|---|---|---|
| Gametogenesis or early cleavage | de novo deletion arises | inferred |
| Weeks 4-5 | RUNX1-dependent HSC emergence from UBERON:0005805 (dorsal aorta) endothelium | model organism |
| Weeks 6-10 | first arch growth deficit, mandibular hypoplasia establishes, palatal shelves fail to fuse | inferred from embryology |
| Weeks 12-20 | corpus callosum formation disrupted | inferred |
| Second and third trimester | polyhydramnios possible from impaired fetal swallowing | human clinical |
| Birth | Robin sequence presents as an airway emergency; thrombocytopenia present at birth, often the first laboratory abnormality | human clinical |
| Infancy | feeding difficulty, failure to thrive, airway management dominate; palate repair at 9-18 months | human clinical |
| Childhood | developmental delay becomes apparent, enamel hypoplasia visible as teeth erupt, growth below centile | human clinical |
| Adolescence to adulthood | myeloid transformation risk accrues, 35-45 % lifetime, median onset in adulthood | human clinical |

**Onset:** congenital, HP:0003577 (Congenital onset) is annotated on the OMIM branch at 2/2. Orphanet records age of onset as neonatal and infancy.

**Onset pattern:** chronic from birth for the haematological and structural features. The leukaemic transformation is subacute to acute when it occurs.

**Progression:** the structural features are static. The thrombocytopenia is stable and lifelong. Only the malignancy risk is progressive, and it is a stepwise somatic process, not a continuous decline. There are no disease stages in the oncological sense until MDS or AML supervenes.

**Remission:** not applicable to the deletion. Myeloid neoplasm can be treatment-induced into remission.

**Critical periods:** weeks 6-10 for the craniofacial branch (closed before birth, not therapeutically accessible); the first year of life for airway and feeding intervention; the preleukaemic clonal phase for haematological intervention, which is the window the JAK1/2-STAT3 inhibitor result targets.

<i class="fa-solid fa-clock"></i> The clinical course has an asymmetry worth recording. The craniofacial and haematological problems present at birth and are managed acutely. The leukaemia risk only becomes material decades later, by which time patients have left paediatric care. Transition of care is where surveillance is most often lost.

### 9. Inheritance and population

- **Prevalence:** Orphanet class < 1/1,000,000 (point prevalence, validated). Fewer than 30 cases are reported in total. The absence of any multigenic 21q22 deletion among 63,046 gnomAD v4 SV genomes is consistent with a prevalence well below 1 in 100,000. No incidence figure exists.
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance) at the locus. Orphanet records "not applicable". Both are defensible: the lesion acts dominantly but almost always arises de novo, HP:0003745 (Sporadic).
- **Penetrance:** complete for thrombocytopenia in RUNX1-deleted cases, 13/13. No unaffected carrier of a multigenic deletion is reported in patients or in 63,046 population controls.
- **Expressivity:** variable, and partly an artifact of variable deletion size and gene content rather than of genuine modifier variation.
- **Genetic anticipation:** not applicable, no repeat expansion.
- **Germline mosaicism:** not documented for this lesion, but cannot be excluded, so a recurrence risk of about 1 % or less is quoted to parents of a de novo case rather than zero.
- **Founder effects:** none, and none expected for a non-recurrent de novo structural event.
- **Consanguinity:** not relevant. (It is relevant to BRDCS2, which is autosomal recessive KIF15.)
- **Carrier frequency:** not applicable to a dominant de novo lesion.
- **Affected populations:** no ethnic or geographic clustering reported. Cases come from European, North American and Japanese centres.
- **Sex ratio:** no bias reported. The two original patients were female.
- **Recurrence risk:** for parents of a de novo case, about 1 % or less, after parental chromosomal microarray or FISH excludes a balanced rearrangement in a parent, which would raise the risk substantially. For an affected individual's offspring, 50 %.

### 10. Diagnostics

**First-line test: chromosomal microarray**, NCIT:C18084 (Comparative Genomic Hybridization) or NCIT:C18477 (Microarray Analysis). This is the diagnostic test of record. It detects the deletion, sizes it and defines gene content, which is the only way to predict which phenotype branches a given patient will show. Byrd's case shows the resolution requirement directly: microarray at 5 months missed the interstitial deletion that a newer-generation array found after age 3 ([PMID: 21204218](https://pubmed.ncbi.nlm.nih.gov/21204218/)).

| Test | NCIT term | Role |
|---|---|---|
| Full blood count with film | NCIT:C28133 (Blood Cell Count) | thrombocytopenia with normal or large platelets |
| Platelet aggregometry | | HP:0011869 (Abnormal platelet function), often present with only mild count reduction |
| Bone marrow aspiration | NCIT:C15644 (Bone Marrow Aspiration) | baseline morphology and cytogenetics for later comparison |
| Bone marrow biopsy | NCIT:C15193 (Bone Marrow Biopsy) | surveillance for clonal evolution |
| Chromosomal microarray | NCIT:C18084 (Comparative Genomic Hybridization) | diagnostic test of record |
| Karyotype | NCIT:C16768 (Karyotyping) | will miss deletions below about 5 Mb, not sufficient alone |
| FISH | NCIT:C17563 (Fluorescence In Situ Hybridization) | parental testing, targeted confirmation |
| Exome sequencing | NCIT:C101295 (Whole Exome Sequencing) | if microarray is negative but phenotype fits |
| Myeloid NGS panel | NCIT:C101293 (Next Generation Sequencing) | surveillance for somatic second hits on marrow |
| Brain MRI | | HP:0001274 (Agenesis of corpus callosum), cortical malformation |
| Echocardiography | | HP:0001627 (Abnormal heart morphology) |
| Polysomnography | | quantify HP:0002781 (Upper airway obstruction) before airway surgery |

Mitochondrial DNA testing and repeat expansion testing are not applicable. No liquid biopsy, proteomic, metabolomic or epigenomic diagnostic exists for this disease. RNA sequencing has no established role.

**Biomarkers:** platelet count and platelet function are the disease-specific laboratory markers. No circulating protein or metabolite biomarker exists. For malignancy surveillance, somatic mutation burden in marrow is the practical marker: in the NIH FPDMM natural history cohort, 25 of 51 (49 %) patients without haematological malignancy already carried somatic mutations in clonal haematopoiesis or AML driver genes, with BCOR the most frequently mutated at 9 patients ([PMID: 38019014](https://pubmed.ncbi.nlm.nih.gov/38019014/)).

**Clinical criteria:** no formal diagnostic criteria exist. The operational definition is a 21q22.11-q22.12 deletion including RUNX1 on microarray in a patient with congenital thrombocytopenia, with or without Robin sequence and developmental delay.

**Differential diagnosis:**

| Condition | Distinguishing feature |
|---|---|
| MONDO:0100083 (hereditary thrombocytopenia and hematological cancer predisposition syndrome associated with RUNX1) | point mutation, no craniofacial or neurodevelopmental features, normal cognition |
| MONDO:0859570 (braddock-carey syndrome 2) | biallelic KIF15, autosomal recessive, same clinical gestalt, chromosome 3 |
| Fanconi anaemia | 21q22 deletion can mimic it; chromosome breakage testing is negative ([PMID: 21204218](https://pubmed.ncbi.nlm.nih.gov/21204218/)) |
| Congenital amegakaryocytic thrombocytopenia | 21q22 deletion can produce a CAMT-like picture ([PMID: 23443295](https://pubmed.ncbi.nlm.nih.gov/23443295/)) |
| Thrombocytopenia-absent radius syndrome | radial ray defect, 1q21.1 deletion |
| Jacobsen syndrome (11q deletion) | thrombocytopenia with developmental delay from a different locus |
| CDC42-related macrothrombocytopenia | de novo missense CDC42, macrothrombocytopenia with delay ([PMID: 26386261](https://pubmed.ncbi.nlm.nih.gov/26386261/)) |
| MONDO:0014936 (ZTTK syndrome) | SON point mutation, neurodevelopmental without thrombocytopenia |
| MONDO:0013578 (DYRK1A-related intellectual disability syndrome) | more distal 21q22 lesion |

**Screening:** no newborn or population screening programme applies. Cascade testing of relatives is indicated only where a parent carries a balanced rearrangement. Where the proband's lesion is de novo, parental testing is for recurrence-risk counselling, not for cascade screening.

### 11. Outcome and prognosis

**Mortality** in infancy is driven by the airway, not the blood. No survival curve or life expectancy figure specific to this disease exists. No 5-year or 10-year survival rate has been published, and the case series is too small and too heterogeneous to construct one.

**Borrowed quantitative outcomes**, all from syndromic Robin sequence or germline RUNX1 cohorts rather than from this disease:

- Mandibular distraction osteogenesis is used in 66.3 % of surgically managed Robin sequence cases, with reoperation in 3.5 % against 17.8 % for tongue-lip adhesion, p < 0.001 ([PMID: 37184511](https://pubmed.ncbi.nlm.nih.gov/37184511/)).
- Among tracheostomised children, syndromic patients achieve decannulation in 27 % against 93 % for non-syndromic, adjusted hazard ratio 12.5 (95 % CI 3.3-50.0) ([PMID: 37497838](https://pubmed.ncbi.nlm.nih.gov/37497838/)). Patients with this disease fall in the syndromic group, so a tracheostomy should be expected to be long-term.
- Lifetime risk of haematological malignancy in germline RUNX1 disease is 35-45 % ([PMID: 36789433](https://pubmed.ncbi.nlm.nih.gov/36789433/)).

**Morbidity and disability:** intellectual disability is the main long-term functional determinant. It tracks the neurodevelopmental branch, so patients whose deletion spares SON and ITSN1 would be predicted to have better cognitive outcomes. The published series is too small to test this directly, which makes it the most clinically useful untested prediction of the three-driver model.

**Complications:** airway obstruction and its sequelae; feeding failure; recurrent otitis and hearing loss from the cleft; bleeding; dental caries from enamel hypoplasia; myeloid neoplasm.

**Prognostic factors:** deletion size and gene content (the single most informative variable, available at diagnosis from the microarray); severity of airway obstruction; syndromic status for decannulation; somatic mutation burden in marrow for malignancy progression.

**Prognostic biomarkers:** serial marrow somatic mutation profiling. Sequential sequencing across 19 FPDMM patients showed dynamic clonal change over time, with stable clones more frequent in older adults ([PMID: 38019014](https://pubmed.ncbi.nlm.nih.gov/38019014/)).

No EQ-5D, SF-36 or PROMIS measurement has been made in this population.

### 12. Treatment

There is no treatment directed at the cause. No gene therapy, cell therapy other than transplant, RNA therapy, targeted therapy or immunotherapy exists or is in trial for this disease. No NCT identifier covers it specifically.

**Airway and craniofacial**

| Intervention | NCIT term | Evidence |
|---|---|---|
| Prone positioning, nasopharyngeal airway | no NCIT term found | first-line conservative management |
| Mandibular distraction osteogenesis | **no NCIT term found** | reoperation 3.5 % vs 17.8 % for TLA, p < 0.001 ([PMID: 37184511](https://pubmed.ncbi.nlm.nih.gov/37184511/)); all MDO cohorts improved AHI and oxygen nadir, no TLA cohort did ([PMID: 41296510](https://pubmed.ncbi.nlm.nih.gov/41296510/)) |
| Tongue-lip adhesion | **no NCIT term found** | alternative when distraction is unsuitable; complication OR 2.8 in favour of TLA over MDO ([PMID: 38845304](https://pubmed.ncbi.nlm.nih.gov/38845304/)) |
| Tracheostomy | NCIT:C15341 (Tracheotomy) | reserved for severe multi-level obstruction; complication OR 5.39 vs TLA ([PMID: 38845304](https://pubmed.ncbi.nlm.nih.gov/38845304/)) |
| Palate repair | NCIT:C168380 (Palatorrhaphy) | second year of life |
| Gastrostomy | NCIT:C52006 (Gastrostomy) | for persistent feeding failure |

<i class="fa-solid fa-triangle-exclamation"></i> The two interventions that most affect outcome, mandibular distraction osteogenesis and tongue-lip adhesion, have no NCIT concept. A treatment annotation built on NCIT alone will miss them. They should be carried as flagged free text, not mapped to an approximate parent such as a mandibulectomy term, which denotes resection and would be wrong.

**Haematological**

| Intervention | Term | Note |
|---|---|---|
| Platelet transfusion | NCIT:C15366 (Platelet Transfusion) | for bleeding or before surgery; these patients face repeated craniofacial operations, so perioperative planning recurs |
| Tranexamic acid | CHEBI:48669 (tranexamic acid) | antifibrinolytic for mucosal bleeding |
| Desmopressin | CHEBI:4450 (desmopressin) | used in platelet function defects, variable response |
| Romiplostim | CHEBI:749606 (romiplostim) | thrombopoietin receptor agonist; no trial data in germline RUNX1 disease |
| Eltrombopag | CHEBI:85010 (eltrombopag) | same class; activates the cMPL receptor and downstream RUNX1-regulated genes ([PMID: 38832545](https://pubmed.ncbi.nlm.nih.gov/38832545/), [PMID: 31838946](https://pubmed.ncbi.nlm.nih.gov/31838946/)) |
| Allogeneic HSCT | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | the only curative option for the haematological component; indicated on progression to MDS or AML |

<i class="fa-solid fa-triangle-exclamation"></i> Thrombopoietin receptor agonists are approached cautiously in germline RUNX1 disease because of the theoretical concern of stimulating a clone already predisposed to transformation. No trial data exist either way, which currently removes a useful drug class from these patients on no evidence.

<i class="fa-solid fa-triangle-exclamation"></i> **Donor selection.** Related donors must be genotyped before allogeneic transplant, because a sibling sharing the germline lesion risks donor-derived leukaemia ([PMID: 42543658](https://pubmed.ncbi.nlm.nih.gov/42543658/)).

**Experimental leads**, all preclinical:

- JAK1/2 and STAT3 inhibition at the preleukaemic stage delayed progression and prolonged survival in Runx1+/-Msh2-/- mice ([PMID: 43190461](https://pubmed.ncbi.nlm.nih.gov/43190461/)). This is the only preventive pharmacological lead in the disease.
- RepSox, a TGF-beta pathway inhibitor, corrected the thrombopoietic defect, platelet half-life and agonist response in a xenograft model of RUNX1-deficient megakaryopoiesis ([PMID: 36219879](https://pubmed.ncbi.nlm.nih.gov/36219879/)).
- Targeted JNK and TGF-beta inhibition corrected the megakaryopoietic defect in FPDMM iPSC-derived and CD34+ cells ([PMID: 33569577](https://pubmed.ncbi.nlm.nih.gov/33569577/)).
- NOTCH4 inactivation promotes megakaryopoiesis in RUNX1-mutant iPSCs ([PMID: 29101237](https://pubmed.ncbi.nlm.nih.gov/29101237/)).

**Supportive and rehabilitative:** early intervention for developmental delay, NCIT:C159273 (Speech Language Therapy), feeding support, audiology, dental care for HP:0006297 (Enamel hypoplasia), physical and occupational therapy.

**Surveillance:** annual full blood count and film, with bone marrow examination and myeloid NGS panel at a frequency set by the treating haematologist, following the ERN PaedCan framework ([PMID: 36775010](https://pubmed.ncbi.nlm.nih.gov/36775010/)). Surveillance is the intervention that most changes adult outcome.

**Pharmacogenomics:** no genotype-guided dosing applies.

### 13. Prevention

The deletion cannot be prevented. Prevention is limited to recurrence and to complication avoidance.

**Primary prevention:** not available. No vaccination, risk factor modification or behavioural intervention reduces the chance of a de novo structural mutation.

**Secondary prevention:** NCIT:C15240 (Genetic Counseling) for the family, establishing de novo status by parental testing and quantifying the low recurrence risk with its gonadal mosaicism caveat. Prenatal diagnosis in a subsequent pregnancy by NCIT:C92755 (Chorionic Villus Sampling) or NCIT:C52009 (Amniocentesis) with microarray, where recurrence risk is judged non-trivial or parental reassurance is sought. Preimplantation genetic testing is possible for an affected adult with a known deletion; **no NCIT term was found** under the labels queried.

**Tertiary prevention:** the substantive category for this disease. Avoid antiplatelet drugs. Plan platelet cover before every surgery. Maintain lifelong malignancy surveillance across the paediatric-to-adult transition. Avoid unnecessary genotoxic exposure. Genotype related donors before transplant.

**Immunization:** standard schedule, no disease-specific vaccine strategy. Immunisation is relevant only insofar as HP:0002719 (Recurrent infections) is reported in some patients.

**Public health and environmental interventions:** not applicable.

### 14. Other species and natural disease

Covered in Finding 11. Summary:

- **Taxonomy:** the disease occurs only in NCBITaxon:9606 (Homo sapiens). RUNX1 orthologues exist across NCBITaxon:10090 (Mus musculus), NCBITaxon:10116 (Rattus norvegicus), NCBITaxon:7955 (Danio rerio), NCBITaxon:9031 (Gallus gallus), NCBITaxon:8364 (Xenopus tropicalis) and NCBITaxon:7227 (Drosophila melanogaster), all one-to-one.
- **Breed:** not applicable. No Vertebrate Breed Ontology term applies because no breed-associated natural disease exists.
- **Natural disease in other species:** none reported. No OMIA entry matches this syndrome.
- **Veterinary relevance:** none.
- **Comparative pathology:** the haematopoietic mechanism is conserved and transfers cleanly. The craniofacial and neurodevelopmental branches do not, because they depend on simultaneous loss of specific human neighbours.
- **Evolutionary conservation:** RUNX1 is one of 208 orthologue relationships in Ensembl Compara and traces to Drosophila runt (FBgn0002576).
- **Zoonotic potential and cross-species susceptibility:** not applicable. The condition is a de novo human germline structural mutation.

### 15. Model organisms

| Model | Type | Genotype | Phenotype recapitulation | Limitation |
|---|---|---|---|---|
| Mouse, NCBITaxon:10090 (Mus musculus) | mammalian, knockout | Runx1 null homozygote | complete failure of definitive haematopoiesis, midgestational lethality, CNS haemorrhage | too severe; models the requirement, not the disease |
| Mouse | mammalian, knockout | Runx1 heterozygote | 50 % LTR-HSC reduction, decreased circulating platelets, CD4:CD8 inversion | closest genetic match for Branch A; no craniofacial or callosal phenotype reported |
| Mouse | compound | Runx1+/- with Msh2-/- | AML with dysregulated myeloid transcription factors and inflammatory signalling, recapitulated in sorted HSPCs from RUNX1-FPD patients | requires an artificial mutator background |
| Mouse | conditional | epithelial Runx1 deletion, Cbfb mutants | anterior cleft palate, Tgfb3 downregulation, rescued by TGFB3 protein and by folic acid | models a modifier axis, not the primary craniofacial driver |
| Mouse | BXH2 retroviral insertional mutagenesis | Runx1+/- | shortened leukaemia latency, myeloid features, recurrent c-Kit activation ([PMID: 16281942](https://pubmed.ncbi.nlm.nih.gov/16281942/)) | insertional, not a faithful somatic second hit |
| Zebrafish, NCBITaxon:7955 (Danio rerio) | vertebrate, CRISPR knock-in | runx1-2A-creERT2 | labels primitive blood, definitive HSPCs in UBERON:0005805 (dorsal aorta), all adult lineages | lineage tracing tool, not a disease model |
| Human iPSC | in vitro | patient-derived germline RUNX1 lesion | defective haematopoietic progenitor emergence and megakaryocyte differentiation, reversed by wild-type RUNX1 overexpression; loss of function established | point mutations, not deletion; no tissue context |
| Human iPSC | in vitro, CRISPR | RUNX1+/- engineered, isogenic control | reduced megakaryocyte yield, depleted megakaryocyte-biased progenitor subpopulation ([PMID: 33569577](https://pubmed.ncbi.nlm.nih.gov/33569577/)) | same limitation |
| Human CD34+ HSPC | in vitro, shRNA | RUNX1 knockdown with NSG xenograft | reduced platelet release, diminished half-life, poor agonist response, corrected by RepSox ([PMID: 36219879](https://pubmed.ncbi.nlm.nih.gov/36219879/)) | knockdown, not deletion |
| Mouse | mammalian | Son and Itsn1 heterozygotes | neurodevelopmental phenotypes reported separately | models Branch B genes individually |

**Databases:** MGI for mouse, RGD for rat, ZFIN for zebrafish, FlyBase for Drosophila, Alliance of Genome Resources for integrated orthology, IMSR, EMMA and MMRRC for strain availability.

<i class="fa-solid fa-circle-xmark"></i> **No model reproduces the whole syndrome.** A faithful model would require an engineered multi-megabase deletion of the syntenic mouse chromosome 16 region, or at minimum compound Runx1/Son/Itsn1 heterozygosity. Neither has been reported.

---

## Evidence base

| PMID | Study type | How it supports or challenges the findings |
|---|---|---|
| [7515754](https://pubmed.ncbi.nlm.nih.gov/7515754/) | human clinical, n = 2 | the original delineation of the triad, before the lesion was known |
| [27549381](https://pubmed.ncbi.nlm.nih.gov/27549381/) | human clinical, n = 2 | assigns the lesion to a 21q22 contiguous deletion involving RUNX1; sole source of all 33 OMIM-branch HPO annotations |
| [18487507](https://pubmed.ncbi.nlm.nih.gov/18487507/) | human clinical, n = 3 | independent deletion series; AML at age 6 with trisomy 21 duplicating the deleted chromosome |
| [20578134](https://pubmed.ncbi.nlm.nih.gov/20578134/) | human clinical, n = 3 | two-tier severity scheme; one of two validated Orphanet prevalence sources |
| [18478040](https://pubmed.ncbi.nlm.nih.gov/18478040/) | human clinical | 3.5 Mb de novo deletion with intellectual disability, short stature and thrombocytopenia |
| [22614953](https://pubmed.ncbi.nlm.nih.gov/22614953/) | human clinical, n = 1 | <i class="fa-solid fa-scale-balanced"></i> the RUNX1-sparing case with Robin sequence and no thrombocytopenia; refutes RUNX1 as the craniofacial driver |
| [21031080](https://pubmed.ncbi.nlm.nih.gov/21031080/) | human clinical, n = 2 | <i class="fa-solid fa-scale-balanced"></i> two RUNX1-sparing deletions that nonetheless had thrombocytopenia; this is why the Fisher test is inconclusive |
| [23443295](https://pubmed.ncbi.nlm.nih.gov/23443295/) | human clinical | CAMT-like phenotype; states that associated anomalies depend on which adjacent genes are deleted |
| [21204218](https://pubmed.ncbi.nlm.nih.gov/21204218/) | human clinical | Fanconi-mimicking presentation; demonstrates the microarray resolution requirement |
| [27256762](https://pubmed.ncbi.nlm.nih.gov/27256762/) | human clinical | <i class="fa-solid fa-circle-check"></i> attributes the intellectual disability to SON haploinsufficiency |
| [24458657](https://pubmed.ncbi.nlm.nih.gov/24458657/) | human clinical, 17 patients | <i class="fa-solid fa-circle-check"></i> ITSN1 deleted or disrupted in all cases; attributes microcephaly and callosal agenesis to it |
| [28150392](https://pubmed.ncbi.nlm.nih.gov/28150392/) | human clinical | defines BRDCS2 as a KIF15 genocopy, the entity to keep separate |
| [11070161](https://pubmed.ncbi.nlm.nih.gov/11070161/) | model organism | null lethality and haploinsufficient HSC redistribution |
| [15297309](https://pubmed.ncbi.nlm.nih.gov/15297309/) | model organism | 50 % LTR-HSC reduction and decreased circulating platelets in Runx1+/- adults |
| [24732596](https://pubmed.ncbi.nlm.nih.gov/24732596/) | in vitro, patient iPSC | <i class="fa-solid fa-circle-check"></i> establishes loss of function, excluding dominant negative for the deletion |
| [43190461](https://pubmed.ncbi.nlm.nih.gov/43190461/) | model organism | two-hit leukaemogenesis; the only preventive pharmacological lead |
| [36219879](https://pubmed.ncbi.nlm.nih.gov/36219879/) | in vitro and xenograft | platelet half-life and function defects, reversed by RepSox |
| [33569577](https://pubmed.ncbi.nlm.nih.gov/33569577/) | in vitro, scRNA-seq | megakaryocyte-biased progenitor depletion; JNK and TGF-beta as correctable nodes |
| [38019014](https://pubmed.ncbi.nlm.nih.gov/38019014/) | human clinical cohort | somatic mutations in 49 % of FPDMM patients without malignancy; BCOR most frequent |
| [36789433](https://pubmed.ncbi.nlm.nih.gov/36789433/) | human clinical | the 35-45 % lifetime malignancy risk |
| [36775010](https://pubmed.ncbi.nlm.nih.gov/36775010/) | guideline | ERN PaedCan surveillance framework covering RUNX1 |
| [42543658](https://pubmed.ncbi.nlm.nih.gov/42543658/) | review | donor-derived leukaemia risk, donor genotyping requirement |
| [37184511](https://pubmed.ncbi.nlm.nih.gov/37184511/) | human clinical, n = 1,289 | MDO versus TLA reoperation rates across 38 centres |
| [37497838](https://pubmed.ncbi.nlm.nih.gov/37497838/) | human clinical, n = 36 | syndromic status as a negative prognostic factor for decannulation |
| [41296510](https://pubmed.ncbi.nlm.nih.gov/41296510/) | systematic review, 22 studies | polysomnography outcomes favour MDO |
| [38845304](https://pubmed.ncbi.nlm.nih.gov/38845304/) | meta-analysis, 25 studies | complication odds ratios across airway techniques |
| [39616138](https://pubmed.ncbi.nlm.nih.gov/39616138/) | review | the glossoptosis-to-cleft mechanics in Robin sequence |
| [19000669](https://pubmed.ncbi.nlm.nih.gov/19000669/) | model organism | Runx1 in medial edge epithelium, anterior cleft on conditional rescue |
| [30046048](https://pubmed.ncbi.nlm.nih.gov/30046048/) | model organism | Tgfb3 as the Runx1 target, mediated by Stat3 |
| [31171577](https://pubmed.ncbi.nlm.nih.gov/31171577/) | model organism | Cbfb as obligatory cofactor; folic acid rescue |
| [39711721](https://pubmed.ncbi.nlm.nih.gov/39711721/) | human GWAS, 44,094 individuals | RUNX1 as a non-syndromic orofacial cleft locus |
| [43164215](https://pubmed.ncbi.nlm.nih.gov/43164215/) | model organism | conservation of Runx1 function in zebrafish definitive haematopoiesis |

---

## Hypotheses tested

| Hypothesis | Verdict | Evidence |
|---|---|---|
| The 21q22.11-q22.12 deletion is NAHR-mediated between flanking low-copy repeats | <i class="fa-solid fa-circle-xmark"></i> Refuted | 0 directly oriented intrachromosomal SD blocks ≥ 10 kb, 3.63 % coverage vs 32.26 % at 22q11.2 |
| RUNX1 deletion is necessary for the thrombocytopenia | <i class="fa-solid fa-scale-balanced"></i> Supported by biology, not by deletion mapping | 13/13 in RUNX1-deleted cases, but 2/3 RUNX1-sparing cases also affected; Fisher p = 0.188 at the structural floor |
| RUNX1 deletion is sufficient to explain the whole syndrome | <i class="fa-solid fa-circle-xmark"></i> Refuted | RUNX1-sparing deletion with Robin sequence ([PMID: 22614953](https://pubmed.ncbi.nlm.nih.gov/22614953/)); SON and ITSN1 carry independent ClinGen curations |
| The syndrome has at least three independent genetic drivers | <i class="fa-solid fa-circle-check"></i> Supported | SON LOEUF 0.053 HI 3, ITSN1 LOEUF 0.301 HI 1, RUNX1 LOEUF 0.651 HI 3, with attributed phenotypes verified verbatim |
| The deletion is absent from population controls, consistent with full penetrance | <i class="fa-solid fa-circle-check"></i> Supported | zero multigenic 21q22 deletions in 63,046 gnomAD v4 SV genomes |
| pLI is an adequate constraint filter for RUNX1 | <i class="fa-solid fa-circle-xmark"></i> Refuted | 0.654 (v2.1.1) to 0.070 (v4.1) despite ClinGen HI 3; 42.8 expected LoF |
| The two MONDO records describing this condition are annotation-equivalent | <i class="fa-solid fa-circle-xmark"></i> Refuted | Jaccard 0.095, 8 shared of 84 terms |
| The RUNX1-STAT3-TGFB3 axis is the primary craniofacial mechanism | <i class="fa-solid fa-circle-xmark"></i> Refuted as primary, retained as modifier | the axis is demonstrated in mouse, but the RUNX1-sparing patient still had Robin sequence |
| Which gene drives the micrognathia and Robin sequence? | <i class="fa-solid fa-circle-question"></i> Open | ITSN1 and SON proposed; needs more RUNX1-sparing cases with precise breakpoints |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **Sample size.** The core phenotype analysis rests on 16 published cases from 11 papers. Wilson intervals on the secondary phenotypes are wide, several spanning 0.15 to 0.85, and the frequencies should be treated as orientation, not as rates.

<i class="fa-solid fa-triangle-exclamation"></i> **The association test cannot reach significance.** With 15 affected, 1 unaffected and 3 RUNX1-sparing cases, the minimum attainable one-sided Fisher p is 0.188. No amount of re-analysis of these data produces a significant result. The RUNX1 attribution is sound, but it rests on FPDMM point-mutation families and megakaryocyte biology, not on deletion mapping within this syndrome.

<i class="fa-solid fa-triangle-exclamation"></i> **Publication bias.** Case reports over-represent severe and unusual presentations. The true frequency of mild features is probably underestimated and of severe features overestimated. Cases are typically ascertained through syndromic thrombocytopenia, which directly inflates that phenotype's apparent frequency.

<i class="fa-solid fa-triangle-exclamation"></i> **Unverified primary sources.** [PMID: 22614953](https://pubmed.ncbi.nlm.nih.gov/22614953/) (Izumi 2012), the paper that reports the RUNX1-sparing patient with Robin sequence and is therefore central to the three-driver argument, is paywalled with no PMC copy and `oa_status: closed` on Unpaywall. Its exact breakpoints, genome build and gene list could not be verified, so no coordinate from that deletion is quoted anywhere in this report. The OMIM 619980 entry text could not be retrieved directly (omim.org returned 403 to every access route) and was read through the NCBI MedGen mirror. The Braddock 2016 patient coordinates were not verified against Table I of the source paper.

<i class="fa-solid fa-triangle-exclamation"></i> **Phenotype attribution by overlap.** The assignment of intellectual disability to SON and of brain malformation to ITSN1 rests on deletion-overlap reasoning and on single-gene syndromes elsewhere, not on functional work in patient tissue from this disease. The authors of [PMID: 27256762](https://pubmed.ncbi.nlm.nih.gov/27256762/) state their own attribution as a suggestion. The ITSN1 assignment is the weaker of the two, because it comes from co-deletion arithmetic across 17 patients rather than from a point mutation series.

<i class="fa-solid fa-triangle-exclamation"></i> **Outcome data are borrowed.** Every quantitative prognosis figure comes from syndromic Robin sequence or germline RUNX1 cohorts. No outcome study exists in patients with this deletion.

<i class="fa-solid fa-triangle-exclamation"></i> **Ontology gaps are real, not clerical.** No NCIT term was found for mandibular distraction osteogenesis, tongue-lip adhesion, nasopharyngeal airway or preimplantation genetic testing. No CL term was found for hemogenic endothelial cell. No GO term was found for endothelial to hematopoietic cell transition or for palate development under the labels queried. These concepts are left without CURIEs rather than assigned guessed identifiers. The missing NCIT terms matter because the two unmapped surgical interventions are the ones that most affect outcome.

<i class="fa-solid fa-triangle-exclamation"></i> **Database access limits.** DECIPHER patient-level data could not be retrieved (the API requires a client key), so the deletion-mapping analysis uses only published cases. UniProt Q01196 carries no transactivation domain feature, so no transactivation boundaries are stated here.

<i class="fa-solid fa-triangle-exclamation"></i> **Assembly caveat.** The `genomicSuperDups` track is WGAC-based and predates T2T-CHM13, so segmental duplication calls near the acrocentric short arm could change. That would not create low-copy repeats inside 21q22, where GRCh38 shows unique sequence.

**Thin sections.** Environmental information (Section 5), epigenetics within Sections 4 and 6, and prevention (Section 13) remain thin because the underlying evidence does not exist, not because the search was incomplete. No methylation episignature, no exposure study, no prevention trial.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **1. Build a whole-syndrome mouse.** Engineer a multi-gene deletion of the syntenic mouse chromosome 16 region, or generate compound Runx1/Son/Itsn1 heterozygotes, and phenotype the blood, brain and mandible together. This tests whether the three branches are genuinely independent or interact, and it is technically feasible with current chromosome engineering. It is the single most informative missing experiment.

<i class="fa-solid fa-dna"></i> **2. Resolve the craniofacial driver.** Collect cases into a registry with precise breakpoints and uniform HPO coding. The question is answerable with roughly 10 more well-mapped RUNX1-sparing and RUNX1-containing cases, because random breakpoints give the natural experiment for free. In parallel, a first-arch conditional knockout series for ITSN1 and SON in mouse would test the two proposed candidates directly.

<i class="fa-solid fa-table"></i> **3. Reconcile MONDO:0859569 and MONDO:0016845.** Two records with Jaccard 0.095 describing the same chromosomal region is a curation defect with direct consequences for phenotype-driven diagnosis. The merged annotation set should record provenance and denominator for each frequency, and should flag that the OMIM-branch frequencies all derive from n = 2.

<i class="fa-solid fa-pills"></i> **4. Determine whether thrombopoietin receptor agonists are safe in germline RUNX1 deletion.** The theoretical leukaemogenic concern currently removes a useful drug class on no evidence either way. A prospective registry arm with serial marrow somatic mutation profiling would answer it without a randomised trial.

<i class="fa-solid fa-chart-line"></i> **5. Test the cognitive prediction.** The three-driver model predicts that deletions sparing SON and ITSN1 give better cognitive outcomes. Testing this would convert the diagnostic microarray into a prognostic test available at birth, which is the most clinically actionable consequence of the model.

<i class="fa-solid fa-magnifying-glass"></i> **6. Fix the pipeline failure.** Variant-prioritisation pipelines filtering at pLI > 0.9 discard RUNX1. Pipelines handling candidate genes for haematological or syndromic presentations should use LOEUF plus ClinGen dosage curation. The same short-gene failure mode will affect other short haploinsufficient genes and is worth auditing systematically.

<i class="fa-solid fa-vial"></i> **7. Generate a methylation episignature.** No epigenomic data exist for this deletion. Given that episignatures now resolve several contiguous gene deletion syndromes, a methylation array on a handful of patients would either produce a confirmatory diagnostic marker or establish its absence.


## Artifacts

- [OpenScientist final report](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Braddock-Carey_Syndrome_1-deep-research-openscientist_artifacts/provenance_plot_4.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 40 |
| On topic | 15 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:15297309` (4 mentions) - Haploinsufficiency of AML1 results in a decrease in the number of LTR-HSCs while simultaneously inducing an increase in more mature progenitors.
  - shared terms: patient
- `PMID:11070161` (3 mentions) - Haploinsufficiency of AML1 affects the temporal and spatial generation of hematopoietic stem cells in the mouse embryo.
  - shared terms: mutation

Weighed against this report's own most characteristic terms: `runx1`, `deletion`, `gene`, `patient`, `class`, `q22`, `fa-solid`, `syndrome`, `disease`, `thrombocytopenia`, `sequence`, `son`, `phenotype`, `craniofacial`, `exist`, `palate`, `robin`, `branch`, `mutation`, `model`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 151 |
| Resolved | 130 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 19 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 130 |
| Terms named correctly | 130 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:10471` - called "RUNX family transcription factor 1", "RUNX1"
- `HGNC:11183` - called "SON DNA and RNA binding protein", "SON"
- `HGNC:6183` - called "intersectin 1", "ITSN1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:261323` (5 mentions)
- `ORPHA:3323` (2 mentions)

130 of 151 terms resolved to a current term; the rest could not be looked up either way.
