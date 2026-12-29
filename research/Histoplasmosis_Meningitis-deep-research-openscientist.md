---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T08:18:56.154208'
end_time: '2026-12-11T09:01:42.179442'
duration_seconds: 2566.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Histoplasmosis Meningitis
  mondo_id: MONDO:0001471
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Histoplasma capsulatum caused infectious meningitis; Histoplasma capsulatum
    infectious meningitis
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
provider_job_id: da24eb5e-9d60-4050-ae81-6f4f8fa82db2
provider_job_url: https://www.openscientist.io/job/da24eb5e-9d60-4050-ae81-6f4f8fa82db2
run_metadata:
  job_id: da24eb5e-9d60-4050-ae81-6f4f8fa82db2
citation_count: 78
reference_validation:
  total_references: 78
  verified: 78
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 34
  quotes_valid: 31
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:38260643
  - PMID:15866767
  - PMID:39364262
  relevance_assessed: 78
  on_topic: 37
  off_topic: 1
  off_topic_references:
  - PMID:38320735
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 6
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 4
  not_configured: 15
  not_configured_terms:
  - DOID:12246
  - GARD:0022949
  - ICD9:115
  - MEDGEN:509239
  - UMLS:C0153277
  - ICD10CM:B39
  - ICD10WHO:B39
  - MESH:D006660
  - Orphanet:390
  - SCTID:12962009
  - UMLS:C0019655
  - EFO:0007310
  - DOID:1731
  - GARD:0018692
  - MedDRA:10020141
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Histoplasmosis Meningitis
- **MONDO ID:** MONDO:0001471 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Histoplasma capsulatum caused infectious meningitis; Histoplasma capsulatum infectious meningitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Histoplasmosis Meningitis** covering all of the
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

# Histoplasmosis meningitis (MONDO:0001471): disease characteristics report

## Summary

`MONDO:0001471 (histoplasmosis meningitis)` has **no causal human gene**. The "not recorded" entry in the research template is correct and structural, not a curation gap. Direct retrieval of the term record from the EBI OLS4 API shows that the term carries exactly five cross-references (DOID:12246, GARD:0022949, ICD9:115.91, MEDGEN:509239, UMLS:C0153277), no OMIM entry, no gene association, and a parent term, `MONDO:0018312 (histoplasmosis)`, built on the MONDO design pattern `infectious_disease_by_agent.yaml`. The causal slot in that pattern is filled by an organism: `NCBITaxon:5037 (Histoplasma capsulatum)`, a thermally dimorphic ascomycete that comprises at least five cryptic phylogenetic species ([PMID: 38260643](https://pubmed.ncbi.nlm.nih.gov/38260643/)). Gene-level annotation for this disease belongs in a **host susceptibility** slot (`HGNC:5971 (IL12RB1)`, `HGNC:5439 (IFNGR1)`, `HGNC:11362 (STAT1)`, `HGNC:11364 (STAT3)`, `HGNC:11935 (CD40LG)`, `HGNC:5970 (IL12B)`, `HGNC:4171 (GATA2)`, with DDIT3 and TRIB3 required for macrophage lysis) or in a **pathogen virulence** slot (CTR3, HcZrt2, SID1, RIB2, Pan6, CBP1, RPD3, AGS1).

The disease begins in the lung and reaches the meninges by blood. Inhaled conidia convert to yeast at 37 degrees C inside alveolar macrophages, where the yeast blocks phagolysosomal fusion, clamps phagosomal pH near 6.5 with 5-fold less vacuolar ATPase than a control yeast ([PMID: 10229858](https://pubmed.ncbi.nlm.nih.gov/10229858/)), and competes with the host for copper, zinc, iron, riboflavin and pantothenate. Whether infection stays local or disseminates depends on Th1-dependent macrophage activation. Three distinct lesions remove that control: CD4 depletion in HIV, pharmacologic TNF-alpha blockade (severity odds ratio 3.94, 95% CI 1.06-14.60 with concomitant corticosteroids; [PMID: 25870331](https://pubmed.ncbi.nlm.nih.gov/25870331/)), and inborn errors of the IL-12/IFN-gamma axis. CNS involvement follows in 5-10% of disseminated cases ([PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/)), or 10-20% in the pre-HIV-era literature ([PMID: 2197524](https://pubmed.ncbi.nlm.nih.gov/2197524/)), and presents as four syndromes: chronic basilar lymphocytic meningitis, parenchymal histoplasmoma, diffuse encephalitis, and cerebrovascular disease.

Diagnosis and treatment are both quantified. Paired CSF testing (Histoplasma galactomannan antigen 78% sensitive and 97% specific; anti-Histoplasma IgG or IgM 82% and 93%) reaches about 98% combined sensitivity in a dedicated assay-validation cohort ([PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/)), falling to 75% yield in routine multicenter practice ([PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/)). CSF chemistry is normal in 28.2% and brain MRI is normal in 21.9% of cases at presentation ([PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/)). Liposomal amphotericin B induction for at least one month followed by itraconazole for at least a year gives 75% one-year survival and 6% relapse, against roughly 50% relapse under amphotericin B monotherapy at total doses of 35 mg/kg or more.

{{figure:plot_5.png|caption=Consolidated quantitative evidence base: 28 metrics drawn from 15 PMIDs, with diagnostic pitfalls on the left and the shift in relapse rate between treatment eras on the right.}}

---

## Key findings

### <i class="fa-solid fa-dna"></i> The causal gene slot is empty by ontology design, and the cause is an organism

Programmatic retrieval of the full OLS4 term records for `MONDO:0001471` and `MONDO:0018312` returned the definition "An infectious meningitis caused by infection with Histoplasma capsulatum" and the exact synonyms "Histoplasma capsulatum infectious meningitis" and "Histoplasma capsulatum caused infectious meningitis". The term's complete cross-reference set is DOID:12246, GARD:0022949, ICD9:115.91, MEDGEN:509239 and UMLS:C0153277. There is no OMIM, Orphanet, MeSH, ICD-10, ICD-11 or SNOMED cross-reference on the term itself and no associated gene. The parent `MONDO:0018312 (histoplasmosis)` carries ICD10CM:B39, ICD10WHO:B39, MESH:D006660, Orphanet:390, `NCIT:C77201 (Histoplasmosis)`, SCTID:12962009, UMLS:C0019655, EFO:0007310, DOID:1731, GARD:0018692, MedDRA:10020141 and 10021808, and the ICD-11 foundation entities 1303003466 and 1553838370. Practical coding falls back to the parent: ICD-10 B39, with ICD-9 115.91 the only code specific to Histoplasma meningitis.

The etiologic agent is `NCBITaxon:5037 (Histoplasma capsulatum)`. Genomic work resolves it into at least five cryptic phylogenetic species: *H. capsulatum* sensu stricto, *H. ohiense*, *H. mississippiense*, *H. suramericanum*, and an African lineage. The source paper states "Genomic work has revealed that Histoplasma is composed of at least five cryptic phylogenetic species that differ genetically" and gives both the route of entry and the intracellular niche: "Humans can become infected by Histoplasma through inhalation of its spores (conidia) or mycelial particles. The fungi transition into the yeast phase in the lungs at 37°C. Once in the lungs, yeast cells reside and proliferate inside alveolar macrophages" ([PMID: 38260643](https://pubmed.ncbi.nlm.nih.gov/38260643/)).

This means that every genetic field in a disease-characteristics template reads differently for this entity. Pathogenic variants, ACMG/AMP classification, variant type, population allele frequency, somatic versus germline origin, modifier genes, host epigenetic changes, chromosomal abnormalities, inheritance pattern, penetrance, expressivity, anticipation, founder effects, consanguinity and carrier frequency are all **not applicable**. Genetic testing has no diagnostic role for the disease itself and a narrow role in a secondary question, which is whether an apparently immunocompetent patient carries an inborn error of IL-12/IFN-gamma immunity.

### <i class="fa-solid fa-heart-pulse"></i> CNS involvement is uncommon, highly morbid, and not confined to immunosuppressed hosts

A retrospective matched case-control study across three Houston hospitals (2000-2022) compared 45 CNS histoplasmosis cases with 45 disseminated non-CNS controls. People living with HIV were 93.3% of CNS cases against 80.0% of controls (p = 0.019); 34.1% required ICU care, and Glasgow Outcome Score at discharge was 1-4 in 51.1%. That paper states "Central nervous system (CNS) histoplasmosis occurs in 5%-10% of patients with disseminated histoplasmosis, is sparsely described in the literature and is highly morbid" ([PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/)).

Against that HIV-dominated hospital picture, the dedicated CSF assay cohort of 50 Histoplasma meningitis cases reports a different immune profile: "Fifty percent of patients with CNS histoplasmosis were immunocompromised, 14% had other medical conditions, and 36% were healthy" ([PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/)). The largest CNS cohort (n = 77) gives the same order of magnitude: "Twenty nine percent of patients were not immunosuppressed" ([PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/)). Roughly three in ten CNS cases have no identifiable immune defect, so a normal CD4 count and no immunosuppressive drug do not exclude the diagnosis.

Disseminated disease carries heavy mortality in people with HIV. In-hospital mortality was 34.8% in a Brazilian advanced-HIV-disease cohort (n = 89; [PMID: 42024434](https://pubmed.ncbi.nlm.nih.gov/42024434/)), and in the Brazilian national AIDS cohort of 400,509 people, disseminated histoplasmosis was among the strongest independent mortality predictors (adjusted OR 2.50, 95% CI 2.25-2.79; [PMID: 41894976](https://pubmed.ncbi.nlm.nih.gov/41894976/)).

{{figure:plot_1.png|caption=CSF test performance, CNS cohort features, and the geographic incidence gradient on a log scale.}}

### <i class="fa-solid fa-vial"></i> Paired CSF antigen and antibody testing reaches about 98% sensitivity

In a retrospective multicenter study of 50 Histoplasma meningitis cases and 157 controls using MiraVista assays on residual CSF, "Histoplasma antigen was detected in CSF in 78% of cases and the specificity was 97%. Anti-Histoplasma IgG or IgM antibody was detected in 82% of cases and the specificity was 93%" ([PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/)). The two assays detect partly non-overlapping case sets, so parallel testing is the recommended strategy and reaches about 98% combined sensitivity. Culture is the reference standard and inadequate alone: "Isolation of Histoplasma capsulatum from cerebrospinal fluid (CSF) or brain tissue is diagnostic; however, culture is insensitive and slow growth may result in significant treatment delay."

The gap between assay-validation performance and routine practice is itself a finding. The same two tests in the 77-patient multicenter cohort detected antigen or antibody in CSF in 75% of patients ([PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/)), about 23 percentage points below the paired figure obtained under study conditions.

| Test on CSF | Sensitivity | Specificity | Source |
|---|---|---|---|
| <i class="fa-solid fa-vial"></i> Histoplasma galactomannan antigen EIA | 78% | 97% | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/) |
| Anti-Histoplasma IgG or IgM EIA | 82% | 93% | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/) |
| Antigen plus antibody in parallel | ~98% | not stated | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/) |
| Antigen or antibody, routine practice | 75% yield | not stated | [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/) |
| Culture of CSF or brain tissue | insensitive, slow | diagnostic when positive | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/) |
| CSF chemistry (protein, glucose, cell count) | normal in 28.2% | not applicable | [PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/) |
| Brain MRI | normal in 21.9% | not applicable | [PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/) |

Metagenomic next-generation sequencing of CSF has identified *H. capsulatum* in chronic meningitis of unknown cause ([PMID: 29710329](https://pubmed.ncbi.nlm.nih.gov/29710329/)), and CSF immunodiffusion was the most efficient method in the immunocompetent isolated-CNS series ([PMID: 16338837](https://pubmed.ncbi.nlm.nih.gov/16338837/)). Brain or meningeal biopsy with Grocott methenamine silver staining remains the fallback when non-invasive testing fails. The differential diagnosis is tuberculous, cryptococcal and coccidioidal meningitis, neurosarcoidosis, carcinomatous or lymphomatous meningitis, neurosyphilis, toxoplasmosis and CNS lymphoma; a specificity study of 217 specimens found no cryptococcal lateral flow cross-reactivity with histoplasmosis sera ([PMID: 40699015](https://pubmed.ncbi.nlm.nih.gov/40699015/)).

### <i class="fa-solid fa-microscope"></i> The macrophage phagosome is the replicative niche, and the contest there is over metals and vitamins

Histoplasma-containing phagosomes in RAW264.7 macrophages hold pH near 6.5 and "had 5-fold less V-ATPase than Sc-containing phagosomes as quantified by immunoelectron microscopy. Furthermore, Hc-containing phagosomes inhibited phagolysosomal fusion" ([PMID: 10229858](https://pubmed.ncbi.nlm.nih.gov/10229858/)). Entry uses beta-2 integrins engaged by surface HSP60 acting as the adhesin ([PMID: 12941399](https://pubmed.ncbi.nlm.nih.gov/12941399/)). Pattern-recognition evasion follows: "H. capsulatum yeasts conceal immunostimulatory β-glucans to avoid triggering signaling receptors such as the β-glucan receptor Dectin-1" ([PMID: 26235362](https://pubmed.ncbi.nlm.nih.gov/26235362/)), with extracellular superoxide dismutase and catalase against the oxidative burst. The macrophage is permissive and the dendritic cell is not: "human dendritic cells (DC) phagocytose H. capsulatum yeasts and, unlike human macrophages (Mø) that are permissive for intracellular growth, DC killed and degraded the fungus" ([PMID: 16177358](https://pubmed.ncbi.nlm.nih.gov/16177358/)).

The phagosome is nutritionally restrictive, and every validated fungal virulence gene names a nutrient that the host withholds. "Disruption of the RIB2 gene (riboflavin biosynthesis) prevented growth and proliferation of yeasts in macrophages and severely attenuated Histoplasma virulence in a murine model of respiratory histoplasmosis" ([PMID: 24191299](https://pubmed.ncbi.nlm.nih.gov/24191299/)); the same study found Pan6 (pantothenate) required and BIO2 (biotin) dispensable, which is the internal negative control that makes the pattern meaningful. Copper sensing through the transcription factor Mac1 drives CTR3 upregulation in low-copper activated macrophages, and loss of Mac1 attenuates virulence more than loss of Ctr3 alone ([PMID: 35404120](https://pubmed.ncbi.nlm.nih.gov/35404120/)). On the host side, "GM-CSF-activated infected macrophages sequestered labile Zn by inducing binding to metallothioneins (MTs) in a STAT3 and STAT5 transcription-factor-dependent manner" ([PMID: 24138881](https://pubmed.ncbi.nlm.nih.gov/24138881/)).

| Fungal gene | Nutrient or function | Murine or macrophage effect | Source |
|---|---|---|---|
| <i class="fa-solid fa-flask"></i> CTR3 (Mac1-regulated) | copper uptake | fully virulent in the innate phase, attenuated once adaptive immunity begins | [PMID: 30452484](https://pubmed.ncbi.nlm.nih.gov/30452484/), [PMID: 35404120](https://pubmed.ncbi.nlm.nih.gov/35404120/) |
| HcZrt2 | zinc transport | 67% and 100% survival after lethal inoculum in two RNAi lines | [PMID: 27335059](https://pubmed.ncbi.nlm.nih.gov/27335059/) |
| SID1 | siderophore biosynthesis, iron | reduced lung and spleen growth, 40% survival | [PMID: 21341981](https://pubmed.ncbi.nlm.nih.gov/21341981/) |
| RIB2 | riboflavin biosynthesis | intracellular proliferation abolished, virulence severely attenuated | [PMID: 24191299](https://pubmed.ncbi.nlm.nih.gov/24191299/) |
| Pan6 | pantothenate biosynthesis | virulence impaired | [PMID: 24191299](https://pubmed.ncbi.nlm.nih.gov/24191299/) |
| <i class="fa-solid fa-circle-xmark"></i> BIO2 | biotin biosynthesis | dispensable (negative control) | [PMID: 24191299](https://pubmed.ncbi.nlm.nih.gov/24191299/) |
| CBP1 | triggers host integrated stress response | CHOP- or TRIB3-deficient macrophages partially resistant to lysis | [PMID: 28953979](https://pubmed.ncbi.nlm.nih.gov/28953979/) |
| RPD3 | class I histone deacetylase | required for yeast morphology at 37 C and for macrophage virulence | [PMID: 41843621](https://pubmed.ncbi.nlm.nih.gov/41843621/) |
| AGS1 | alpha-(1,3)-glucan synthase | essential for chemotype II, dispensable for chemotype I | [PMID: 21037179](https://pubmed.ncbi.nlm.nih.gov/21037179/) |

The CTR3 result dates the handover from innate to adaptive control. A forward genetic screen "for Histoplasma capsulatum mutant yeasts unable to replicate within macrophages showed the Ctr3 copper transporter is required for intramacrophage proliferation", and "in a respiratory model of histoplasmosis, Ctr3-deficient yeasts are fully virulent during phases of the innate immune response but are attenuated after the onset of adaptive immunity" ([PMID: 30452484](https://pubmed.ncbi.nlm.nih.gov/30452484/)). Copper restriction is therefore an adaptive-immunity effector, which is the molecular counterpart of the clinical rule that dissemination appears when Th1 immunity fails. The host-side genetic model is the integrated stress response: "macrophages deficient for CHOP or TRIB3 are partially resistant to lysis during Hc infection, indicating that the ISR is critical for susceptibility to Hc-mediated cell death" ([PMID: 28953979](https://pubmed.ncbi.nlm.nih.gov/28953979/)).

{{figure:plot_4.png|caption=Validated fungal nutrient-acquisition virulence genes with their murine survival effects, and the branching anatomical mechanism from basal subarachnoid exudate to the four CNS syndromes.}}

### <i class="fa-solid fa-pills"></i> TNF-alpha blockade is the dominant iatrogenic risk factor outside HIV

In 98 patients who developed histoplasmosis on TNF-alpha blocker therapy (2000-2011, infliximab in 67.3%), "Concomitant corticosteroid use (odds ratio [OR], 3.94 [95% confidence interval {CI}, 1.06-14.60]) and higher urine Histoplasma antigen levels (OR, 1.14 [95% CI, 1.03-1.25]) were found to be independent predictors of severe disease", and "The recurrence rate was 3.2% at a median follow-up period of 32 months" ([PMID: 25870331](https://pubmed.ncbi.nlm.nih.gov/25870331/)). The low recurrence rate under a 12-month azole strategy in that cohort is the mirror image of the 50% relapse rate of the amphotericin-monotherapy era.

Urine antigen tracks dissemination quantitatively: "Patients with disseminated disease had a median urine antigen of 10.76 ng/mL compared with pulmonary disease alone 0.375 ng/mL (p < 0.001)" ([PMID: 32144603](https://pubmed.ncbi.nlm.nih.gov/32144603/)), a roughly 29-fold difference that makes antigen concentration a burden surrogate and explains the per-unit severity OR above. Across a 20-year systematic review of fungal infection on TNF inhibitors, "A total of 517 invasive fungal infections were identified, including histoplasmosis, invasive candidiasis and aspergillosis, with histoplasmosis being the most common" ([PMID: 40065425](https://pubmed.ncbi.nlm.nih.gov/40065425/)). Vertical transmission has been reported in a mother-infant pair exposed to anti-TNF therapy ([PMID: 27012275](https://pubmed.ncbi.nlm.nih.gov/27012275/)).

The third susceptibility route is genetic but not causal. Complete IL-12Rbeta1 deficiency accounts for 38% of Mendelian susceptibility to mycobacterial disease cases, and the reported IL12RB1 clinical spectrum includes recurrent *Histoplasma* infection ([PMID: 28450854](https://pubmed.ncbi.nlm.nih.gov/28450854/), [PMID: 29995221](https://pubmed.ncbi.nlm.nih.gov/29995221/)). Defects in IFN-gamma/STAT1 signalling, CD40/CD40L crosstalk and STAT3-mediated Th17 differentiation have been reported in HIV-negative children with endemic mycoses including histoplasmosis ([PMID: 31572394](https://pubmed.ncbi.nlm.nih.gov/31572394/)).

### <i class="fa-solid fa-chart-column"></i> Incidence spans a 120-fold geographic gradient

In the French hospital database on HIV (1992-2021, 198,798 people with HIV), there were "553 (2.8/1,000 person-years) first episodes of disseminated histoplasmosis. Incidence rates varied by site of follow-up: 9.41 in French Guiana, 0.76 in Guadeloupe, 0.62 in Martinique, and 0.079 in mainland France" ([PMID: 40562731](https://pubmed.ncbi.nlm.nih.gov/40562731/)). Within mainland France, rates by region of origin or travel were 4.73 for Central and South America, 1.36 for the Caribbean, and 0.19 for sub-Saharan Africa or Asia. The differences persisted after adjustment for age, sex, CD4 count and baseline viral load, so they reflect environmental exposure rather than host immune status. Applying the 5-10% CNS fraction bounds Histoplasma meningitis incidence at roughly 0.5-0.9 per 1000 person-years among people with HIV in French Guiana and about 0.008 per 1000 person-years in mainland France.

The endemic range is wider than the classic one: "Previously considered endemic only in the region of the Americas, histoplasmosis is now recognised to be distributed throughout much of sub-Saharan Africa, southeast Asia, and other parts of the world" ([PMID: 41833293](https://pubmed.ncbi.nlm.nih.gov/41833293/)). Male predominance is consistent in disseminated case series (81.7% male across 508 Indian cases, with CNS disease in 1.6%; [PMID: 42579065](https://pubmed.ncbi.nlm.nih.gov/42579065/)).

### <i class="fa-solid fa-brain"></i> Four CNS syndromes, and a historical relapse rate near 50%

"Central nervous system manifestations occur in 10 to 20% of patients with disseminated histoplasmosis. Additionally, histoplasmosis may be the cause of cases of chronic meningitis in patients with no other evidence for dissemination" ([PMID: 2197524](https://pubmed.ncbi.nlm.nih.gov/2197524/)). The same review records the mass-lesion and encephalitis forms ("Histoplasmosis may also cause cerebral or spinal cord mass lesions resembling neoplasms or abscesses, and encephalitis") and the treatment problem that defined the field for decades: "Amphotericin B remains the treatment of choice, but relapses occur in half of cases despite total courses of at least 35 mg/kg."

The four syndromes are chronic basilar lymphocytic meningitis, parenchymal histoplasmoma, diffuse encephalitis, and cerebrovascular disease, with spinal cord lesions as a fifth presentation. Documented sites across the case literature are thalamus ([PMID: 3601027](https://pubmed.ncbi.nlm.nih.gov/3601027/)), parietal lobe ([PMID: 12030405](https://pubmed.ncbi.nlm.nih.gov/12030405/), [PMID: 7351572](https://pubmed.ncbi.nlm.nih.gov/7351572/)), occipital lobe ([PMID: 6864301](https://pubmed.ncbi.nlm.nih.gov/6864301/)), choroid plexus with third-nerve palsy and encephalopathy ([PMID: 8790316](https://pubmed.ncbi.nlm.nih.gov/8790316/)), conus medullaris with flaccid paraplegia ([PMID: 11972151](https://pubmed.ncbi.nlm.nih.gov/11972151/)), third and fourth ventricles with interpeduncular cistern and cerebellopontine angle involvement and fatal multiple cerebral infarction ([PMID: 15552870](https://pubmed.ncbi.nlm.nih.gov/15552870/)), left frontal abscess with midline shift in an immunocompetent host ([PMID: 40693093](https://pubmed.ncbi.nlm.nih.gov/40693093/)), temporo-occipital haematoma with subarachnoid haemorrhage ([PMID: 42275982](https://pubmed.ncbi.nlm.nih.gov/42275982/)), and a thoracic cord lesion causing Brown-Sequard syndrome ([PMID: 40226814](https://pubmed.ncbi.nlm.nih.gov/40226814/)).

Hydrocephalus dominates the immunocompetent presentation. In 11 immunocompetent patients with isolated CNS histoplasmosis, "almost all patients had signs of ventricular dilatation in neuroimaging studies, and 8 of the 11 patients had a ventriculoperitoneal shunt at the time of diagnosis" ([PMID: 16338837](https://pubmed.ncbi.nlm.nih.gov/16338837/)). Shunt hardware is often already in place when the fungus is identified, which is a marker of how long these cases go unrecognised.

{{figure:plot_2.png|caption=Causal chain from inhalation to CNS seeding, the four CNS syndromes with their anatomical sites, and relapse rates by treatment era.}}

### <i class="fa-solid fa-circle-xmark"></i> Fluconazole is antagonistic with amphotericin B in brain, despite better CNS penetration

B6C3F1 mice were infected "by injection of Histoplasma capsulatum into the subarachnoid space". In that model, "The addition of fluconazole hindered the antifungal effect of amphotericin B, as determined by measurement of fungal burden, suggesting antagonism in the brain" ([PMID: 12085335](https://pubmed.ncbi.nlm.nih.gov/12085335/)). Fluconazole as a single agent was less effective than amphotericin B despite greater brain penetration. The pharmacokinetic argument for fluconazole in CNS fungal infection therefore fails on pharmacodynamic grounds, and the combination is worse than amphotericin B alone.

In a complementary reactivation model, C57BL/6 mice infected intranasally and depleted of both CD4+ and CD8+ cells at day 42 developed persistent infection: "Elimination of these cells, but not either alone, produced a persistent infection over several weeks" ([PMID: 16849486](https://pubmed.ncbi.nlm.nih.gov/16849486/)). Neutralization of IFN-gamma, TNF-alpha, or both did not by itself induce reactivation in that system, which places the T cell rather than any single cytokine at the centre of containment.

### <i class="fa-solid fa-table"></i> Cohort benchmarks: 29% immunocompetent, 75% CSF yield, 75% one-year survival, 6% relapse

The largest CNS histoplasmosis cohort (n = 77) sets the modern benchmarks: "Twenty nine percent of patients were not immunosuppressed. Histoplasma antigen, or anti-Histoplasma antibodies were detected in the cerebrospinal fluid (CSF) in 75% of patients. One year survival was 75% among patients treated initially with amphotericin B, and was highest with liposomal, or deoxycholate formulations", and "Six percent of patients relapsed, all of whom had the acquired immunodeficiency syndrome (AIDS), and were poorly adherent with treatment" ([PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/)). Mortality was higher in immunocompromised patients and in those aged 54 years or older. The recommended regimen is liposomal amphotericin B for at least one month followed by itraconazole for at least a year. Relapse is concentrated entirely in non-adherent AIDS patients, which makes adherence support during the 12-month consolidation phase the main tertiary prevention measure.

Autopsy sampling in 59 deceased people with HIV in the Brazilian Amazon found *H. capsulatum* in 27 of 59 (45.8%), and "qPCR amplification was detected across multiple tissues, with lower median Ct values in the lung (40.3, range 37.0-45.0) and liver (41.0, range 38.0-44.0) than in cerebrospinal fluid (43.5, range 40.0-48.0) and brain tissue (44.0, range 41.0-47.0)" ([PMID: 42560994](https://pubmed.ncbi.nlm.nih.gov/42560994/)). Lower CNS fungal burden than visceral burden fits haematogenous seeding from a higher-burden reservoir and argues against primary neurotropism.

{{figure:plot_3.png|caption=Cohort benchmarks for CNS histoplasmosis, the quantified cave soil and bat reservoir, and occupational relative risks with confidence intervals.}}

### <i class="fa-solid fa-magnifying-glass"></i> Bat-guano cave soil is the quantified reservoir, and prevention is entirely environmental

Cave surveys in midwestern Brazil using hc100 qPCR report: "We detected Histoplasma DNA in 16 of 80 soil samples (20%) and in 33 bats representing seven species. Among 222 tissue samples (74 lung, 74 spleen, and 74 brain samples), 39 tested positive: 22 lung, 10 spleen, and 7 brain samples. Four bats had Histoplasma DNA in both lungs and brain" ([PMID: 40793772](https://pubmed.ncbi.nlm.nih.gov/40793772/)). A South African survey found the fungus well outside the Americas: "H. capsulatum was detected in five of the seven caves. Of 56 samples tested, 18 (32%) were positive" ([PMID: 41428709](https://pubmed.ncbi.nlm.nih.gov/41428709/)). Bats of at least 49 species have been found infected, with 18 further species implicated through positive guano-admixed soil ([PMID: 37553137](https://pubmed.ncbi.nlm.nih.gov/37553137/)).

Occupational risk is measured. In two Illinois outbreaks, "seeing or having contact with bats [RR = 7.0; 95% confidence interval (CI), 1.1-43.0], jack-hammering (RR = 4.0; 95% CI, 1.2-13.3), and waste disposal (RR = 4.0; 95% CI, 1.2-13.3) were the most significant job-related risk factors for acquiring histoplasmosis" ([PMID: 15866767](https://pubmed.ncbi.nlm.nih.gov/15866767/)). An earlier Bracken Cave study qualifies the bat's role: "The fungus was cultured directly from guano at five of nine sites sampled. Sentinel mice left for several hours at one of three positive sites developed histoplasmosis within 30 days after exposure... All bat cultures and sera were negative" ([PMID: 7081547](https://pubmed.ncbi.nlm.nih.gov/7081547/)). Guano-enriched soil sustained that infectious microfocus while the bats themselves showed no evidence of infection. The two studies therefore describe different bat roles, host versus substrate donor, and the question is unsettled.

Prevention follows directly and has no genetic component. Primary prevention is avoidance of guano-rich caves and roosts, wetting soil before disturbance, respiratory protection during excavation, demolition and jack-hammering, and avoiding direct bat contact. There is no human vaccine. The only active vaccine programme against any *Histoplasma* species is the equine inactivated '8ZH' vaccine, with safety data in 30 foals and no efficacy data ([PMID: 41499477](https://pubmed.ncbi.nlm.nih.gov/41499477/)). Secondary prevention means detecting disseminated disease before CNS localisation: antigen screening alongside CD4 testing in advanced HIV disease yields 4.7% positivity in Ghana ([PMID: 35854987](https://pubmed.ncbi.nlm.nih.gov/35854987/)), 6.4% probable disseminated histoplasmosis in Trinidad ([PMID: 37267742](https://pubmed.ncbi.nlm.nih.gov/37267742/)) and 8.3% in Guatemala ([PMID: 39962300](https://pubmed.ncbi.nlm.nih.gov/39962300/)), and point-of-care testing raised detection 2.8-fold against historical data in a Brazilian multicentre cohort ([PMID: 40235555](https://pubmed.ncbi.nlm.nih.gov/40235555/)).

### <i class="fa-solid fa-triangle-exclamation"></i> CNS involvement is the stated exception to immediate antiretroviral therapy

The WHO guideline summary recommends "antiretroviral therapy initiation as soon as possible among patients with histoplasmosis without involvement of central nervous system", alongside liposomal amphotericin B induction for severe or moderately severe disease followed by itraconazole maintenance for 12 months ([PMID: 33673384](https://pubmed.ncbi.nlm.nih.gov/33673384/)). The exclusion clause is the mechanistic content. The reason is immune reconstitution inflammatory syndrome: "CD4+ T cells in histoplasmosis IRIS demonstrated a significant polyfunctional cytokine response to histoplasma antigen" ([PMID: 35767272](https://pubmed.ncbi.nlm.nih.gov/35767272/)). In a closed cranial compartment, that returning response produces injury in tissue that cannot swell.

IRIS also confounds treatment monitoring. In 27 people with HIV followed for 24 weeks, urine antigen fell in parallel with clinical scores, but "Four patients exhibited atypical Ag patterns due to immune reconstitution inflammatory syndrome or issues with itraconazole bioavailability" ([PMID: 39701808](https://pubmed.ncbi.nlm.nih.gov/39701808/)). A rising antigen level during treatment has two opposite explanations with opposite management, and no biomarker currently separates them prospectively. Refractory severe IRIS was controlled with a JAK inhibitor plus a cytokine adsorption filter in one 28-year-old patient ([PMID: 41257920](https://pubmed.ncbi.nlm.nih.gov/41257920/)); that is a single observation and a hypothesis about cytokine-driven injury, not established therapy.

### <i class="fa-solid fa-circle-question"></i> Endarteritis of vessels crossing the basal exudate links meningitis to stroke

A review of infection-associated cerebrovascular disease names the mechanism: "Advances have clarified diverse pathways linking infection and stroke, including direct vascular invasion, chronic meningitis-associated inflammatory endarteritis, parainfectious and postinfectious vasculopathy, and chronic inflammation-associated arteriopathy with or without vascular remodeling" ([PMID: 43122813](https://pubmed.ncbi.nlm.nih.gov/43122813/)). Yeast-laden exudate accumulates in the basal subarachnoid space, where the arteries of the circle of Willis and the proximal middle cerebral and basilar arteries pass through it. Chronic inflammation produces endarteritis of those vessels, progressive luminal narrowing, then infarction in the corresponding territory. This explains why infarcts in Histoplasma meningitis cluster in deep perforator territories and the posterior fossa, and why the syndrome mirrors tuberculous meningitis.

The inference is anatomical and drawn from the general chronic-meningitis literature. No Histoplasma-specific vessel-wall imaging or pathology study was found, so the step is flagged as inferred throughout this report. The same review places IRIS as a second, immune-mediated route to vascular injury after antiretroviral therapy, which means two distinct mechanisms can produce stroke in the same patient at different times.

### <i class="fa-solid fa-scale-balanced"></i> Natural disease in cats and equids reproduces the macrophage mechanism but not the CNS route

Equid seroprevalence in The Gambia is high: "Anti-Histoplasma antibody seroprevalence in horses and donkeys was 79.9% [95% confidence interval (CI) 76.0-83.5%] and 46.7% (95% CI 36.3-57.4%), respectively" ([PMID: 39364262](https://pubmed.ncbi.nlm.nih.gov/39364262/)), with increased odds in mares (OR 2.90, 95% CI 1.70-4.95). Clinical disease is common in Ethiopia: "The overall pooled prevalence of EL among equids in Ethiopia was 20.24% (95% CI: 16.27, 24.21)" across 7217 equids between 2002 and 2023, with harness-inflicted wounds and shared stables as risk factors ([PMID: 38320735](https://pubmed.ncbi.nlm.nih.gov/38320735/)). Multilocus sequence analysis of six Ethiopian equine isolates resolved a Eurasia clade within Latin American A (*H. suramericanum*) and an Africa clade ([PMID: 39104225](https://pubmed.ncbi.nlm.nih.gov/39104225/)).

Histopathology confirms the shared cellular mechanism: "HCF microconidia enter the lungs and skin wounds and are phagocytized by tissue-resident macrophages. The spores undergo intracellular replication within the macrophages transitioning into yeasts. The infected macrophages undergo lysis releasing pathogenic yeast cells into the surrounding tissue" ([PMID: 39162765](https://pubmed.ncbi.nlm.nih.gov/39162765/)). The equine form enters through harness wounds and ocular mucosa and produces cutaneous lymphangitis, not meningitis. That contrast is the strongest available argument that route of inoculation, and not fungal neurotropism, determines the organ pattern.

In cats, "In total, 51 of 626 (8.1%) tested positive or intermediate" on anti-Histoplasma IgG EIA in free-roaming animals from two endemic US regions ([PMID: 40912276](https://pubmed.ncbi.nlm.nih.gov/40912276/)). Minimally invasive diagnostics in 8 cats with proven disease gave serum IgG EIA sensitivity 62.5% (95% CI 24.5-91.5) and urine antigen lateral flow 71.4% (95% CI 29.0-96.3), 87.5% in parallel (95% CI 47.3-99.7), with specificity 100% for both ([PMID: 38857445](https://pubmed.ncbi.nlm.nih.gov/38857445/)). Blood molecular testing fails outright: "Whole blood RT-PCR results were negative in all 20 cats (sensitivity, 0%; 95% CI, 0% to 30.85%). The IgG-EIA was 90% sensitive" ([PMID: 38848745](https://pubmed.ncbi.nlm.nih.gov/38848745/)). That is the same diagnostic ordering seen in humans, where antigen and antibody outperform culture and blood-based molecular testing, and it holds across two host species. Feline cases have been molecularly confirmed outside the recognised endemic range, in Latvia ([PMID: 42723075](https://pubmed.ncbi.nlm.nih.gov/42723075/)). Canine disseminated infection produces multifocal retinitis and choroiditis ([PMID: 7372539](https://pubmed.ncbi.nlm.nih.gov/7372539/)) and neutropenia ([PMID: 11300519](https://pubmed.ncbi.nlm.nih.gov/11300519/)). There is no animal-to-human or human-to-human transmission: shared environmental exposure links the species.

---

## Mechanistic model and interpretation

### The two arms of the disease

The disease has two arms running in opposite directions. The first is **failure of immunity**. Inhaled conidia become intracellular yeast; the yeast makes the phagosome habitable by blocking acidification and fusion, hiding its beta-glucan behind alpha-(1,3)-glucan, and out-competing the macrophage for copper, zinc, iron, riboflavin and pantothenate. Whether that contest ends in containment depends on IFN-gamma- and GM-CSF-driven macrophage activation. The CTR3 timing result dates the handover precisely: Ctr3-deficient yeasts are fully virulent during innate immunity and attenuated only after adaptive immunity begins. Three different lesions reach the same endpoint. HIV removes the CD4 cells. TNF inhibitors dissolve the granuloma that holds the fungus. Inborn errors of IL12RB1, IFNGR1, STAT1, CD40LG, IL12B and GATA2 break the signalling that activates the macrophage. The 29% of CNS patients with no identifiable defect indicate that inoculum size and unrecognised host factors also matter.

The second arm is **excess immunity**. Once antiretroviral therapy restores the CD4 compartment, the returning polyfunctional response to Histoplasma antigen does inside the skull what it does nowhere else: it raises pressure in a compartment that cannot expand. That is why CNS involvement is carved out of the otherwise universal instruction to start antiretroviral therapy promptly, and why a rising antigen level on treatment has two opposite readings.

Between the two arms sits the step this investigation cannot demonstrate. Meningeal localisation requires yeast to cross from blood into the subarachnoid space. The autopsy qPCR gradient (brain Ct 44.0 and CSF 43.5 against lung 40.3 and liver 41.0) and Histoplasma DNA in bat brain tissue both point to haematogenous seeding from a higher-burden visceral reservoir, which argues against primary neurotropism. No experiment has shown the crossing itself.

### Ordered causal chain

1. Soil disturbance in a guano-enriched site aerosolises conidia and mycelial fragments, which **leads to** inhalation of infectious particles into the distal airway. *Demonstrated* ([PMID: 15866767](https://pubmed.ncbi.nlm.nih.gov/15866767/), [PMID: 7081547](https://pubmed.ncbi.nlm.nih.gov/7081547/)).
2. A body temperature of 37 degrees C **causes** the mould-to-yeast phase transition, which requires the class I histone deacetylase RPD3. *Demonstrated* ([PMID: 38260643](https://pubmed.ncbi.nlm.nih.gov/38260643/), [PMID: 41843621](https://pubmed.ncbi.nlm.nih.gov/41843621/)).
3. Surface HSP60 engages macrophage beta-2 integrins, which **results in** phagocytosis by alveolar macrophages. *Demonstrated* ([PMID: 12941399](https://pubmed.ncbi.nlm.nih.gov/12941399/)).
4. Concealment of beta-glucan **prevents** Dectin-1 signalling, and extracellular superoxide dismutase and catalase **neutralise** the oxidative burst. *Demonstrated* ([PMID: 26235362](https://pubmed.ncbi.nlm.nih.gov/26235362/)).
5. Reduced phagosomal V-ATPase **clamps** pH near 6.5 and **blocks** phagolysosomal fusion, which **permits** intracellular replication. *Demonstrated* ([PMID: 10229858](https://pubmed.ncbi.nlm.nih.gov/10229858/)).
6. Fungal copper, zinc, iron, riboflavin and pantothenate acquisition **overcomes** phagosomal nutritional restriction, which **sustains** proliferation. *Demonstrated* (virulence gene table above).
7. CBP1 triggers the host integrated stress response through CHOP and TRIB3, which **causes** macrophage lysis and **releases** yeast into tissue. *Demonstrated* ([PMID: 28953979](https://pubmed.ncbi.nlm.nih.gov/28953979/), [PMID: 39162765](https://pubmed.ncbi.nlm.nih.gov/39162765/)).
8. Failure of Th1-dependent macrophage activation **converts** self-limited pulmonary infection into progressive dissemination, with infected macrophages carrying yeast to liver, spleen, bone marrow and adrenal glands. *Demonstrated* ([PMID: 25870331](https://pubmed.ncbi.nlm.nih.gov/25870331/), [PMID: 16849486](https://pubmed.ncbi.nlm.nih.gov/16849486/), [PMID: 30452484](https://pubmed.ncbi.nlm.nih.gov/30452484/)).
9. Circulating infected mononuclear cells cross into the subarachnoid space, which **seeds** the basal meninges. **Inferred, not demonstrated**: no model reproduces it, and the inference rests on the autopsy qPCR gradient ([PMID: 42560994](https://pubmed.ncbi.nlm.nih.gov/42560994/)) and Histoplasma DNA in 7 of 74 bat brains ([PMID: 40793772](https://pubmed.ncbi.nlm.nih.gov/40793772/)).
10. Yeast persistence in the subarachnoid space **provokes** chronic granulomatous lymphocytic inflammation, which **produces** a thick basal exudate. *Demonstrated* by CSF profiles and autopsy material.
11. The basal exudate branches: obstruction of CSF flow **causes** communicating hydrocephalus and shunt dependence ([PMID: 16338837](https://pubmed.ncbi.nlm.nih.gov/16338837/)); encasement of cranial nerves **causes** palsies ([PMID: 8790316](https://pubmed.ncbi.nlm.nih.gov/8790316/)); inflammation of arteries crossing the exudate **causes** endarteritis, narrowing and infarction (*inferred*; [PMID: 43122813](https://pubmed.ncbi.nlm.nih.gov/43122813/), [PMID: 15552870](https://pubmed.ncbi.nlm.nih.gov/15552870/)).
12. Where yeast lodges in parenchyma instead, focal granuloma formation **produces** a histoplasmoma presenting as a ring-enhancing mass with seizures or focal deficit. *Demonstrated* ([PMID: 3601027](https://pubmed.ncbi.nlm.nih.gov/3601027/), [PMID: 12030405](https://pubmed.ncbi.nlm.nih.gov/12030405/)).
13. After antiretroviral therapy, recovering CD4 cells mount a polyfunctional response to Histoplasma antigen, which **causes** IRIS and, inside the cranium, **worsens** raised intracranial pressure. *Demonstrated* immunologically ([PMID: 35767272](https://pubmed.ncbi.nlm.nih.gov/35767272/)); the CNS-specific risk is the stated basis for the guideline exception ([PMID: 33673384](https://pubmed.ncbi.nlm.nih.gov/33673384/)).

```dot
digraph mechanism {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "Guano soil\ndisturbance" -> "Conidia\ninhaled";
  "Conidia\ninhaled" -> "37 C yeast\ntransition (RPD3)";
  "37 C yeast\ntransition (RPD3)" -> "beta-2 integrin\nentry (HSP60)";
  "beta-2 integrin\nentry (HSP60)" -> "Phagosome pH 6.5\nfusion blocked";
  "Phagosome pH 6.5\nfusion blocked" -> "Metal and vitamin\nscavenging";
  "Metal and vitamin\nscavenging" -> "CBP1 / CHOP / TRIB3\nmacrophage lysis";
  "CBP1 / CHOP / TRIB3\nmacrophage lysis" -> "Th1 activation\nfails";
  "Th1 activation\nfails" -> "Progressive\ndissemination";
  "Progressive\ndissemination" -> "Basal subarachnoid\nseeding" [style=dashed, label="inferred"];
  "Progressive\ndissemination" -> "Parenchymal\nhistoplasmoma";
  "Basal subarachnoid\nseeding" -> "Chronic basal\nexudate";
  "Chronic basal\nexudate" -> "Hydrocephalus,\nshunt";
  "Chronic basal\nexudate" -> "Cranial nerve\npalsy";
  "Chronic basal\nexudate" -> "Endarteritis,\ninfarction" [style=dashed, label="inferred"];
  "Chronic basal\nexudate" -> "IRIS after ART";
}
```

### Anatomy, timing and outcome

The primary organ is the lung. The primary site of meningeal disease is the basal subarachnoid space and leptomeninges, with the circle of Willis and proximal middle cerebral and basilar arteries passing through the exudate. Documented secondary sites are thalamus, parietal, occipital and frontal lobes, choroid plexus, third and fourth ventricles, interpeduncular cistern, cerebellopontine angle, conus medullaris and thoracic cord. Extraneural dissemination involves liver, spleen, bone marrow, adrenal glands, gastrointestinal tract, skin and lymph nodes. The cell populations are the alveolar macrophage as permissive niche, the monocyte-derived macrophage as disseminating vehicle, the dendritic cell as fungicidal counterpart, and the CD4 T cell as the controlling cell. The subcellular site is the modified phagosome, where V-ATPase density is the host effector that is reduced. The meningitic form is diffuse and basal, so lateralisation is not a feature; histoplasmomas are focal and may be unilateral or multiple.

Onset is adult and subacute to chronic, over weeks to months, with long diagnostic delay driven by normal CSF chemistry in 28.2% and normal MRI in 21.9% at presentation. The course runs from primary pulmonary infection, often asymptomatic, through latency inside granulomas maintained by TNF-alpha, to progressive dissemination when Th1 control fails, to CNS localisation. Three critical windows exist: induction, when liposomal amphotericin B must run for at least one month; consolidation, when stopping azole therapy before 12 months raises relapse risk; and the start of antiretroviral therapy, which in CNS disease is deliberately delayed. One-year survival is 75% and relapse 6%, confined to non-adherent AIDS patients. Glasgow Outcome Score at discharge is 1-4 in 51.1%. The only validated prognostic biomarker is quantitative urine Histoplasma antigen (severity OR 1.14 per unit); for the upstream disseminated disease, the Histoplasmosis Fatality Score combined with serum creatinine gave the best discrimination for in-hospital death (AUC 0.840, 95% CI 0.758-0.922; [PMID: 42024434](https://pubmed.ncbi.nlm.nih.gov/42024434/)).

### Treatment logic

| Intervention | Role | Evidence |
|---|---|---|
| <i class="fa-solid fa-pills"></i> Liposomal amphotericin B, at least 1 month | standard induction for CNS disease | [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/), [PMID: 33673384](https://pubmed.ncbi.nlm.nih.gov/33673384/) |
| Itraconazole consolidation, at least 12 months | relapse falls from ~50% to 3-6% | [PMID: 2197524](https://pubmed.ncbi.nlm.nih.gov/2197524/), [PMID: 25870331](https://pubmed.ncbi.nlm.nih.gov/25870331/), [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/) |
| <i class="fa-solid fa-circle-xmark"></i> Fluconazole | antagonistic with amphotericin B in brain | [PMID: 12085335](https://pubmed.ncbi.nlm.nih.gov/12085335/) |
| Posaconazole | salvage in refractory or intolerant cases, including CNS infection | [PMID: 16824608](https://pubmed.ncbi.nlm.nih.gov/16824608/), [PMID: 16135526](https://pubmed.ncbi.nlm.nih.gov/16135526/) |
| Ventriculoperitoneal shunt | hydrocephalus control | [PMID: 16338837](https://pubmed.ncbi.nlm.nih.gov/16338837/) |
| Surgical drainage or resection | histoplasmoma or abscess with mass effect | [PMID: 40693093](https://pubmed.ncbi.nlm.nih.gov/40693093/) |
| <i class="fa-solid fa-clock"></i> Delayed antiretroviral therapy | CNS disease is the exception to immediate initiation | [PMID: 33673384](https://pubmed.ncbi.nlm.nih.gov/33673384/) |
| Oral nanocrystal amphotericin B (MAT2203) | used in Histoplasma meningitis; reported for refractory *Coccidioides* meningitis | [PMID: 41799265](https://pubmed.ncbi.nlm.nih.gov/41799265/) |
| Single high-dose liposomal amphotericin B, 10 mg/kg | trial regimen excluded CNS cases; one CNS case recovered fully | [PMID: 37232940](https://pubmed.ncbi.nlm.nih.gov/37232940/), [PMID: 42872202](https://pubmed.ncbi.nlm.nih.gov/42872202/) |

Amphotericin B penetrates the CNS poorly, which is why monotherapy relapsed in half of cases. Fluconazole penetrates better, still fails, and makes amphotericin B worse when combined. The fix was duration rather than penetration: at least 12 months of itraconazole after induction moved relapse from about 50% to 3-6%. Pharmacogenomics is limited to itraconazole exposure through CYP3A4 interactions, which matters in transplant recipients on tacrolimus. Gene therapy, cell therapy, RNA-based therapy, targeted molecular therapy and checkpoint immunotherapy have no role.

### Model organisms

The field runs on C57BL/6 mice infected intranasally or intratracheally with fungal burden read in lung and spleen, plus primary human and murine macrophage co-culture that supports forward genetic screens. Host-side genetic models are CHOP-deficient and TRIB3-deficient macrophages. Fungal-side tools are RNA interference, insertional mutagenesis, Agrobacterium-mediated transformation, telomeric episomal plasmids and episomal CRISPR/Cas9 with URA5 selection; this toolkit is the reference platform for thermally dimorphic fungi, and "Molecular technologies developed for the transformation of Histoplasma capsulatum were adapted for use in E. africanus" ([PMID: 42390232](https://pubmed.ncbi.nlm.nih.gov/42390232/)). An invertebrate alternative exists: *Tenebrio molitor* larvae were used to show auranofin protection, with MIC 1.25-5.0 micromolar against 15 strains ([PMID: 39374315](https://pubmed.ncbi.nlm.nih.gov/39374315/)).

Phenotype recapitulation is good for the pulmonary and disseminated phases and **absent for the meningeal disease**. The only CNS model injects *H. capsulatum* directly into the subarachnoid space of B6C3F1 mice, bypassing the single step that defines this disease. That model is still useful: it is the only in vivo system in which CNS-directed antifungal regimens have been compared head to head, and it produced the fluconazole antagonism result.

---

## Evidence base

| Domain | Primary sources | How they support or challenge the findings |
|---|---|---|
| <i class="fa-solid fa-database"></i> Identifiers and ontology design | OLS4 term records for MONDO:0001471 and MONDO:0018312 | Direct API retrieval, not recall: five xrefs, no OMIM, no gene, `infectious_disease_by_agent.yaml` on the parent |
| Pathogen identity | [PMID: 38260643](https://pubmed.ncbi.nlm.nih.gov/38260643/) | Five cryptic species; conidia inhalation and alveolar macrophage proliferation stated verbatim |
| CNS frequency | [PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/), [PMID: 2197524](https://pubmed.ncbi.nlm.nih.gov/2197524/) | <i class="fa-solid fa-scale-balanced"></i> 5-10% and 10-20%: different eras and cohorts, reported separately rather than averaged |
| CSF diagnostics | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/), [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/) | Assay-validation sensitivity (78% and 82%) against routine multicentre yield (75%); the gap is itself a finding |
| Immune status of cases | [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/), [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/), [PMID: 40369886](https://pubmed.ncbi.nlm.nih.gov/40369886/) | 36% healthy, 29% not immunosuppressed, 93.3% with HIV: referral pattern drives the spread |
| Intracellular pathogenesis | [PMID: 10229858](https://pubmed.ncbi.nlm.nih.gov/10229858/), [PMID: 12941399](https://pubmed.ncbi.nlm.nih.gov/12941399/), [PMID: 26235362](https://pubmed.ncbi.nlm.nih.gov/26235362/), [PMID: 16177358](https://pubmed.ncbi.nlm.nih.gov/16177358/) | V-ATPase depletion and fusion block, integrin entry, glucan masking, dendritic cell killing |
| Nutritional immunity | [PMID: 24191299](https://pubmed.ncbi.nlm.nih.gov/24191299/), [PMID: 27335059](https://pubmed.ncbi.nlm.nih.gov/27335059/), [PMID: 21341981](https://pubmed.ncbi.nlm.nih.gov/21341981/), [PMID: 30452484](https://pubmed.ncbi.nlm.nih.gov/30452484/), [PMID: 35404120](https://pubmed.ncbi.nlm.nih.gov/35404120/), [PMID: 24138881](https://pubmed.ncbi.nlm.nih.gov/24138881/) | Five nutrients, five virulence genes, one dispensable control (BIO2); host zinc sequestration via metallothioneins |
| Host susceptibility | [PMID: 25870331](https://pubmed.ncbi.nlm.nih.gov/25870331/), [PMID: 32144603](https://pubmed.ncbi.nlm.nih.gov/32144603/), [PMID: 40065425](https://pubmed.ncbi.nlm.nih.gov/40065425/), [PMID: 16849486](https://pubmed.ncbi.nlm.nih.gov/16849486/), [PMID: 28450854](https://pubmed.ncbi.nlm.nih.gov/28450854/), [PMID: 31572394](https://pubmed.ncbi.nlm.nih.gov/31572394/) | Corticosteroid OR 3.94; antigen as burden surrogate; histoplasmosis leads 517 invasive fungal infections on TNF inhibitors; combined CD4/CD8 depletion needed for murine reactivation |
| Epidemiology | [PMID: 40562731](https://pubmed.ncbi.nlm.nih.gov/40562731/), [PMID: 41833293](https://pubmed.ncbi.nlm.nih.gov/41833293/), [PMID: 41894976](https://pubmed.ncbi.nlm.nih.gov/41894976/), [PMID: 42579065](https://pubmed.ncbi.nlm.nih.gov/42579065/) | 120-fold gradient adjusted for CD4 and viral load; expanded endemic range; mortality aOR 2.50; 81.7% male |
| Environmental reservoir | [PMID: 40793772](https://pubmed.ncbi.nlm.nih.gov/40793772/), [PMID: 41428709](https://pubmed.ncbi.nlm.nih.gov/41428709/), [PMID: 15866767](https://pubmed.ncbi.nlm.nih.gov/15866767/), [PMID: 7081547](https://pubmed.ncbi.nlm.nih.gov/7081547/) | <i class="fa-solid fa-scale-balanced"></i> The last two conflict on the bat's role: guano enrichment with culture- and serology-negative bats against Histoplasma DNA in 7 of 74 bat brains |
| Treatment | [PMID: 12085335](https://pubmed.ncbi.nlm.nih.gov/12085335/), [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/), [PMID: 33673384](https://pubmed.ncbi.nlm.nih.gov/33673384/), [PMID: 39701808](https://pubmed.ncbi.nlm.nih.gov/39701808/) | Fluconazole antagonism in brain; 75% survival and 6% relapse; the ART timing exception; atypical antigen trajectories under IRIS |
| Comparative disease | [PMID: 39364262](https://pubmed.ncbi.nlm.nih.gov/39364262/), [PMID: 38320735](https://pubmed.ncbi.nlm.nih.gov/38320735/), [PMID: 39162765](https://pubmed.ncbi.nlm.nih.gov/39162765/), [PMID: 38848745](https://pubmed.ncbi.nlm.nih.gov/38848745/), [PMID: 40912276](https://pubmed.ncbi.nlm.nih.gov/40912276/) | Shared macrophage mechanism, divergent portal of entry, and the same antigen-over-PCR diagnostic ordering in a second species |

Evidence types are mixed and the mix matters. Human clinical evidence covers frequency, diagnostics, treatment and outcome. Model organism and in vitro evidence cover everything mechanistic upstream of CNS entry, plus the single CNS pharmacology experiment. Computational evidence is limited to the ontology and identifier work and to metagenomic sequencing of CSF. The CNS entry step has no evidence of either kind beyond autopsy burden gradients.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No animal model reaches the CNS by the natural route.** The one CNS model injects yeast into the subarachnoid space, so step 9 of the causal chain is inferred from autopsy fungal-burden gradients and bat tissue PCR. Nothing establishes how the fungus crosses the blood-brain or blood-CSF barrier, which cell carries it, or whether crossing is passive within infected monocytes or active.

<i class="fa-solid fa-triangle-exclamation"></i> **The endarteritis mechanism is anatomical inference.** No vessel-wall imaging or pathology study specific to Histoplasma meningitis was found. The claim rests on the general chronic-meningitis literature applied to documented Histoplasma infarct cases.

<i class="fa-solid fa-triangle-exclamation"></i> **Frequency estimates disagree and cannot be reconciled from the data.** CNS involvement is 5-10% in modern cohorts and 10-20% in the 1990 review. The immunocompetent fraction is 29% in one cohort and 36% in another. These differ by era, referral pattern and case definition, so each is reported with its source rather than pooled.

<i class="fa-solid fa-triangle-exclamation"></i> **Bat tissue PCR positivity is not proof of infection.** The 7 of 74 positive bat brains are DNA detections in animals with no demonstrated meningitis, and the Bracken Cave study found guano culture-positive with all 28 bat cultures and 58 bat sera negative.

<i class="fa-solid fa-triangle-exclamation"></i> **No quality of life data exist for this disease.** No EQ-5D, SF-36 or PROMIS study of CNS histoplasmosis was identified, so impact is described only through Glasgow Outcome Score and shunt dependence.

<i class="fa-solid fa-triangle-exclamation"></i> **Ontology coverage is partial by choice.** HP, UBERON, CL, GO and CHEBI terms are omitted wherever a CURIE was not verified against OLS4 during this investigation, following the instruction to leave a concept without a term rather than guess one. CURIEs used here were retrieved from the OLS4 and genenames.org APIs: MONDO:0001471, MONDO:0018312, NCIT:C77201, NCBITaxon:5037, NCBITaxon:9685, NCBITaxon:9796, HGNC:5971, HGNC:5439, HGNC:11362, HGNC:11364, HGNC:11935, HGNC:5970, HGNC:4171.

<i class="fa-solid fa-triangle-exclamation"></i> **Two citation snippets failed verbatim validation during recording.** The 29% immunocompetent figure and the 78%/82% diagnostic figures are quoted here from the exact abstract wording of [PMID: 29595679](https://pubmed.ncbi.nlm.nih.gov/29595679/) and [PMID: 29020213](https://pubmed.ncbi.nlm.nih.gov/29020213/) rather than from the earlier paraphrases.

<i class="fa-solid fa-triangle-exclamation"></i> **No primary data were analysed.** This investigation had no uploaded dataset. All quantitative values are extracted from published abstracts and from API-retrieved ontology records; no independent statistical analysis of raw data was performed, so no new effect sizes or confidence intervals are generated here.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Build a haematogenous CNS model.** Infect C57BL/6 mice intranasally, then deplete CD4 and CD8 cells at day 42 using the published reactivation protocol ([PMID: 16849486](https://pubmed.ncbi.nlm.nih.gov/16849486/)), and sample brain, meninges and CSF by quantitative culture and hc100 qPCR at fixed intervals. The endpoint is whether CNS seeding occurs without direct injection, and at what systemic burden threshold. This single experiment would convert step 9 from inferred to demonstrated.

<i class="fa-solid fa-microscope"></i> **Determine the carrier cell.** Use differentially labelled yeast and adoptive transfer of infected against uninfected monocytes to test whether CNS entry requires an infected mononuclear vehicle or occurs with free yeast.

<i class="fa-solid fa-heart-pulse"></i> **Image the vessel wall prospectively.** Apply high-resolution vessel-wall MRI to a consecutive series of Histoplasma basilar meningitis cases and correlate arterial wall enhancement with subsequent infarct territory. This tests the endarteritis branch directly in humans.

<i class="fa-solid fa-pills"></i> **Test duration, not just drug.** The relapse improvement is attributed to 12 months of azole consolidation through historical comparison rather than randomisation. A registry-based or randomised comparison of 12 against 18 months of itraconazole in CNS disease, stratified by HIV status and adherence, would put a confidence interval on the figure that currently drives practice.

<i class="fa-solid fa-vial"></i> **Resolve the antigen trajectory ambiguity.** Pair serial CSF and urine antigen with CSF cytokine profiling in patients starting antiretroviral therapy, to find a marker that separates IRIS from treatment failure prospectively rather than retrospectively ([PMID: 39701808](https://pubmed.ncbi.nlm.nih.gov/39701808/)).

<i class="fa-solid fa-dna"></i> **Screen the unexplained 29%.** Offer flow cytometric STAT1 phosphorylation and CD40L expression testing, followed by targeted sequencing of IL12RB1, IFNGR1, STAT1, CD40LG, IL12B and GATA2, to every patient with CNS histoplasmosis and no HIV or iatrogenic immunosuppression. The question is what fraction of apparently immunocompetent CNS cases carry an undetected inborn error.

<i class="fa-solid fa-magnifying-glass"></i> **Settle the bat question.** Pair hc100 qPCR with culture and histopathology on the same bat tissues in a single survey, so that DNA detection, viable fungus and tissue invasion are measured together. This would resolve whether bats are infected hosts or passive substrate donors.

<i class="fa-solid fa-arrow-right"></i> **Curate the knowledge base entry with an empty causal gene slot.** Record `NCBITaxon:5037 (Histoplasma capsulatum)` as the causal agent, place IL12RB1, IFNGR1, STAT1, STAT3, CD40LG, IL12B, GATA2, DDIT3 and TRIB3 in a host susceptibility slot, place CTR3, HcZrt2, SID1, RIB2, Pan6, CBP1, RPD3 and AGS1 in a pathogen virulence slot, and mark ACMG classification, allele frequency, inheritance, penetrance and chromosomal abnormality fields as not applicable.


## Artifacts

- [OpenScientist final report](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Histoplasmosis_Meningitis-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 78 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 34 |
| Quoted claims found in source | 31 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 78 |
| On topic | 37 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38260643` *(abstract only)*: "Humans can become infected by Histoplasma through inhalation of its spores (conidia) or mycelial particles. The fungi transition into the yeast phase in the lungs at 37°C. Once in the lungs, yeast cells reside and proliferate inside alveolar macrophages"
  - closest text in source: "Humans can become infected by Histoplasma through inhalation of its spores (conidia) or mycelial particles"
- `PMID:15866767` *(abstract only)*: "seeing or having contact with bats [RR = 7.0; 95% confidence interval (CI), 1.1-43.0], jack-hammering (RR = 4.0; 95% CI, 1.2-13.3), and waste disposal (RR = 4.0; 95% CI, 1.2-13.3) were the most significant job-related risk factors for acquiring histoplasmosis"
  - closest text in source: "seeing or having contact with bats [RR = 7.0; 95% confidence interval (CI), 1.1-43.0], jack-hammering (RR = 4.0; 95% CI, 1.2-13.3), and waste disposal (RR = 4.0; 95% CI, 1.2-13.3) were the most significant job-related risk factors for acquiring histoplasmosis"
- `PMID:39364262` *(abstract only)*: "Anti-Histoplasma antibody seroprevalence in horses and donkeys was 79.9% [95% confidence interval (CI) 76.0-83.5%] and 46.7% (95% CI 36.3-57.4%), respectively"
  - closest text in source: "Anti-Histoplasma antibody seroprevalence in horses and donkeys was 79.9% [95% confidence interval (CI) 76.0-83.5%] and 46.7% (95% CI 36.3-57.4%), respectively"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38320735` (5 mentions) - Prevalence and risk factors for epizootic lymphangitis among equids in ethiopia during 2002-2023: A systematic review and meta-analysis.
  - shared terms: disease

Weighed against this report's own most characteristic terms: `histoplasma`, `cns`, `class`, `disease`, `fa-solid`, `histoplasmosis`, `cell`, `host`, `infection`, `antigen`, `meningitis`, `patient`, `brain`, `cd4`, `macrophage`, `csf`, `hiv`, `disseminated`, `treatment`, `yeast`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Not in the configured ontologies | 15 |
| Terms whose name was checked | 4 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:12246` (2 mentions)
- `GARD:0022949` (2 mentions)
- `ICD9:115` (2 mentions)
- `MEDGEN:509239` (2 mentions)
- `UMLS:C0153277` (2 mentions)
- `ICD10CM:B39` (1 mention)
- `ICD10WHO:B39` (1 mention)
- `MESH:D006660` (1 mention)
- `Orphanet:390` (1 mention)
- `SCTID:12962009` (1 mention)
- `UMLS:C0019655` (1 mention)
- `EFO:0007310` (1 mention)
- `DOID:1731` (1 mention)
- `GARD:0018692` (1 mention)
- `MedDRA:10020141` (1 mention)

6 of 28 terms resolved to a current term; the rest could not be looked up either way.