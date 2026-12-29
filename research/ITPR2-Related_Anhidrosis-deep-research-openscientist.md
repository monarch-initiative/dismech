---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-28T22:44:34.810243'
end_time: '2026-12-28T22:44:35.786352'
duration_seconds: 0.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ITPR2-Related Anhidrosis
  mondo_id: MONDO:0007118
  category: Mendelian
  causal_genes: ITPR2
  omim_id: OMIM:106190
  synonyms: Dann-Epstein-Sohar syndrome; ITPR2 anhidrosis; anhidrosis caused by mutation
    in ITPR2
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
provider_job_id: 58c1f9c9-7169-4dd0-8402-1d4711a78bbf
provider_job_url: https://www.openscientist.io/job/58c1f9c9-7169-4dd0-8402-1d4711a78bbf
run_metadata:
  job_id: 58c1f9c9-7169-4dd0-8402-1d4711a78bbf
citation_count: 23
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25329695
  - PMID:16195467
  relevance_assessed: 23
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  not_configured: 4
  not_configured_terms:
  - MGI:99418
  - OMIM:106190
  - ORPHA:468666
  - DOID:0060603
  service_unreachable: 12
  obsolescence_unchecked: 8
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ITPR2-Related Anhidrosis
- **MONDO ID:** MONDO:0007118 (if available)
- **Causal gene(s):** ITPR2
- **OMIM:** OMIM:106190
- **Synonyms:** Dann-Epstein-Sohar syndrome; ITPR2 anhidrosis; anhidrosis caused by mutation in ITPR2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ITPR2-Related Anhidrosis** covering all of the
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

# ITPR2-related anhidrosis (MONDO:0007118): mechanism, genetics and knowledge gaps

## Summary

ITPR2-related anhidrosis is an autosomal recessive inability to sweat caused by biallelic loss-of-function variants in **ITPR2** (HGNC:6181), the gene encoding the type 2 inositol 1,4,5-trisphosphate receptor (InsP3R2), an endoplasmic reticulum Ca2+ release channel. The disease is defined at the molecular level: the MONDO definition of MONDO:0007118 (isolated anhidrosis with normal sweat glands) is "Any anhidrosis in which the cause of the disease is a mutation in the ITPR2 gene." One family has been genotyped, five affected members of a consanguineous pedigree homozygous for NM_002223.4(ITPR2):c.7492G>A, p.(Gly2498Ser) ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)). Sweat glands are present and morphologically normal. What fails is the Ca2+ signal that drives secretion. The clinical consequence is lifelong generalized anhidrosis HP:0007459 (Generalized anhidrosis) with heat intolerance HP:0002046 (Heat intolerance) and a risk of hyperthermia during exertion or hot weather.

The variant is a loss-of-conduction allele. Gly2498 is the second glycine of the GGGVGD selectivity filter at residues 2497-2502 of UniProt Q14571, the narrowest part of the ion pathway. Alanine scanning of the homologous filter glycines inactivated the channel ([PMID: 18025085](https://pubmed.ncbi.nlm.nih.gov/18025085/)), and a 10-species alignment performed for this report shows the mutated glycine column is identical in every species from *Caenorhabditis elegans* to human while 43% of the surrounding 30-residue window has changed over the same span. The central mechanistic question is why losing a channel expressed in most tissues produces a phenotype confined to sweating. The answer is isoform redundancy: ITPR1 and ITPR3 cover for InsP3R2 nearly everywhere else. In mouse, salivary and pancreatic secretion fail only when both Itpr2 and Itpr3 are deleted ([PMID: 16195467](https://pubmed.ncbi.nlm.nih.gov/16195467/)), tear secretion fails only in the Itpr2/Itpr3 double knockout ([PMID: 24901844](https://pubmed.ncbi.nlm.nih.gov/24901844/)), and the single Itpr2 knockout carries exactly three curated Alliance phenotype annotations, two of which are sweat phenotypes and one of which is "no abnormal phenotype detected".

The simplest tissue-level version of that model was tested here and refuted. GTEx v8 shows ITPR3 at 105-107 TPM against ITPR2 at 14 TPM in skin, placing skin at the cross-tissue median for ITPR2 fraction, so the restriction operates at the level of the eccrine clear cell CL:0002146 (clear cell of eccrine sweat gland) and not at the level of the organ. The pathogenic allele has allele count 0 in gnomAD v4 (1,614,324 alleles), giving a rule-of-three upper bound q ≤ 1.86e-6 and an expected birth prevalence below 1 in 4.3 million even for F = 1/8 unions, with consanguinity multiplying homozygote risk 8,609-fold for second cousins and 33,626-fold for first cousins. There is no disease-specific ICD or MeSH code, no clinical trial, and no pharmacotherapy. Management is heat avoidance, active cooling, hydration and education, all behavioural and none tested in this disease.

---

## Key findings

### <i class="fa-solid fa-circle-check"></i> F1. ITPR2 p.Gly2498Ser causes isolated generalized anhidrosis with morphologically normal glands

Klar and colleagues studied a consanguineous family with five affected members showing generalized isolated anhidrosis. Whole-genome analysis found a homozygous missense variant in ITPR2 segregating with disease in all affected members, and functional work localized the substitution to the pore and showed it abolishes ER Ca2+ release. ClinVar classifies NM_002223.4(ITPR2):c.7492G>A, p.(Gly2498Ser), GRCh38 chr12:26400166 G>A (GRCh37 chr12:26553099), as Pathogenic for "Isolated generalized anhidrosis with normal sweat glands". The variant is absent from gnomAD v4 (allele count 0 across roughly 807,000 individuals).

The combination of features defines the entity. Glands are present and histologically normal, so this is not a developmental failure of gland formation. Autonomic cardiovascular responses are normal, so this is not a dysautonomia. There is no inflammatory infiltrate, so this is not the acquired idiopathic form. The lesion sits inside the secretory cell, between a normal cholinergic input and a normal secretory apparatus.

ACMG/AMP evidence currently available for the variant: PS3 (functional abrogation of Ca2+ release demonstrated), PM2 (absent from population databases), PP1 (segregation in a pedigree with five affected), PP3 (computational conservation, see F6). Across the whole gene ClinVar holds 435 ITPR2 records, of which 13 are submitted under the anhidrosis trait: 1 Pathogenic, 4 missense VUS (p.Asp632Tyr, p.Met673Val, p.Ser1173Gly, p.Leu1219Ile) and 8 Benign or Likely benign (including p.Thr2184Ser). No second pathogenic allele has been reported, so there is no allelic series from which to build a genotype-phenotype correlation.

### <i class="fa-solid fa-circle-check"></i> F2. ITPR2 tolerates heterozygous loss but is strongly missense-constrained

The gnomAD v4 constraint profile fits the genetics exactly. Observed loss-of-function alleles 207 against 317.05 expected, o/e = 0.653 (90% CI 0.583-0.733), pLI = 1.3e-42, LOEUF = 0.733. Observed missense 2,613 against 3,284.05 expected, o/e = 0.796 (upper bound 0.822), missense Z = 4.99. Synonymous Z = -0.12, confirming the model is calibrated. LoF Z = 5.24.

| Metric | Value | Reading |
|---|---|---|
| pLI | 1.3e-42 | heterozygous null alleles circulate freely |
| LOEUF | 0.733 | no haploinsufficiency signal |
| Observed LoF | 207 | carriers exist in the general population |
| Missense Z | 4.99 | missense variation is significantly depleted |
| Synonymous Z | -0.12 | the expectation model is well calibrated |

pLI near zero with LOEUF 0.73 means carriers are unaffected, which is what a recessive mechanism requires and why the one reported family is consanguineous. The high missense Z is the complementary signal: the protein tolerates losing one copy but not having a structurally damaged one, which is what a pore-region missense allele produces.

### <i class="fa-solid fa-circle-check"></i> F3. Isoform redundancy explains why an anhidrosis gene gives only anhidrosis

ITPR2 is expressed across most tissues, yet the five patients had isolated anhidrosis with no other organ involvement. Mouse genetics resolves the apparent contradiction by showing where the paralogues substitute.

| Mouse genotype | Phenotype | Source |
|---|---|---|
| Itpr2-/- | marked reduction in sweat secretion, decreased glandular Ca2+ response | [PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/) |
| Itpr2-/- | "no abnormal phenotype detected" in the exocrine survey | [PMID: 16195467](https://pubmed.ncbi.nlm.nih.gov/16195467/) |
| Itpr2-/-;Itpr3-/- | salivary and pancreatic exocrine failure, hypoglycaemia, leanness | [PMID: 16195467](https://pubmed.ncbi.nlm.nih.gov/16195467/) |
| Itpr2-/-;Itpr3-/- | tear secretion abolished in both parasympathetic and sympathetic pathways, corneal barrier disruption | [PMID: 24901844](https://pubmed.ncbi.nlm.nih.gov/24901844/) |
| Itpr1-/-;Itpr2-/- | cardiovascular defects and embryonic lethality | [PMID: 32320395](https://pubmed.ncbi.nlm.nih.gov/32320395/) |

Three isoforms, pairwise redundancy nearly everywhere, and one cell type where the redundancy fails. Eccrine clear cells depend on InsP3R2 with little functional backup, while lacrimal acini, salivary acini, pancreatic acini and cardiovascular tissue carry enough ITPR1 or ITPR3 to keep working. The embryonic lethality of the Itpr1/Itpr2 double knockout bounds the claim: InsP3R2 is dispensable alone, not dispensable in combination.

### <i class="fa-solid fa-circle-check"></i> F4. Gly2498 is a selectivity filter glycine whose homologue is experimentally required for conduction

UniProt Q14571 carries the GGGVGD motif at residues 2497-2502, flanked by transmembrane helices at 2395-2415 and 2522-2542. The motif is invariant across the three human isoforms: ITPR1 (Q14643) has it at 2554-2559, ITPR2 at 2497-2502, ITPR3 (Q14573) at 2473-2478. ITPR2 Gly2498 aligns with ITPR1 Gly2555, and a 40-residue window centred on the filter is 70% identical across the three paralogues. Six PDB entries exist for ITPR2 (9YKK, 9YKY, 9YLI, 9YMZ, 9YNK, 9YNO), all full-length 1-2701 tetramers, so the structural context is directly observable.

{{figure:plot_1.png|caption=The anhidrosis variant Gly2498Ser maps onto the GGGVGD selectivity filter of InsP3R2. The motif is invariant across human ITPR1, ITPR2 and ITPR3, and the 40-residue pore window is 70% identical across the three isoforms.}}

Independent mutagenesis supplies the functional evidence. Schug and colleagues mutated eight conserved pore-helix and selectivity-filter residues of the IP3 receptor and inactivated the channel with five of them, including the three consecutive filter glycines G2545A, G2546A and G2547A ([PMID: 18025085](https://pubmed.ncbi.nlm.nih.gov/18025085/)). Only C2527A and R2543A retained partial activity, and G2549A behaved like wild type. If alanine at a filter glycine is sufficient to abolish conduction, serine, which adds a hydroxyl to the same beta-carbon, is at least as damaging.

The mechanistic reading is that the serine side chain obstructs the narrowest part of the ion pathway, where backbone carbonyls must coordinate the permeating Ca2+. The ligand-binding domain is untouched, so IP3 binding should be preserved and the defect should be in conduction rather than in gating input. That separation has not been measured for this specific variant. Because InsP3R2 works as a homotetramer, homozygosity removes all four conducting subunits from every channel.

### <i class="fa-solid fa-circle-check"></i> F5. Expected prevalence falls below 1 in 4 million even for the most inbred unions

The pathogenic allele is absent from gnomAD v4: allele count 0 in 1,614,324 alleles from 730,947 exomes and 76,215 genomes (807,162 individuals). The rule of three gives a 95% upper bound q ≤ 3/1,614,324 = 1.86e-6. Under Hardy-Weinberg with inbreeding coefficient F, P(affected) = q²(1-F) + qF.

| Parental relationship | F | Upper bound on P(affected) | Risk multiplier vs outbred |
|---|---|---|---|
| Unrelated | 0 | 3.5e-12 (1 in 2.9e11) | 1 |
| Second cousins | 1/64 | 2.9e-8 (1 in 34 million) | 8,609 |
| First cousins | 1/16 | 1.2e-7 (1 in 8.6 million) | 33,626 |
| Double first cousins or uncle-niece | 1/8 | 2.3e-7 (1 in 4.3 million) | 67,252 |

{{figure:plot_2.png|caption=Upper bound on expected prevalence of ITPR2 anhidrosis as a function of parental inbreeding coefficient. The qF term dominates q squared at this allele frequency, so recurrence risk is governed by the family inbreeding coefficient rather than by population carrier frequency.}}

The dominant term in the risk equation is qF, not q². Two consequences follow for practice. Population carrier screening has no justifiable yield at a carrier bound of 2q ≤ 3.7e-6, roughly 1 in 270,000. Cascade testing within an affected extended family, where F is high and the familial allele is known, is the only screening approach with meaningful return. The figures are computed upper bounds from allele absence, not observations, and they apply to this one allele; gnomAD does contain 207 observed ITPR2 LoF variants, so the total disease-allele pool is larger than the single variant modelled here.

### <i class="fa-solid fa-circle-check"></i> F6. Gly2498 has not changed from nematode to human

A 30-residue window centred on the GGG(V/I)GD filter was extracted from the longest IP3R-family entry for each of 10 species.

| Species | NCBITaxon | UniProt | Filter start |
|---|---|---|---|
| *Homo sapiens* | NCBITaxon:9606 | Q14571 | 2497 |
| *Mus musculus* | NCBITaxon:10090 | Q9Z329 | 2497 |
| *Rattus norvegicus* | NCBITaxon:10116 | A0ABK0L0M5 | 2547 |
| *Equus caballus* | NCBITaxon:9796 | A0A5F5PS97 | 2480 |
| *Canis lupus familiaris* | NCBITaxon:9615 | A0A8I3PW88 | 2497 |
| *Bos taurus* | NCBITaxon:9913 | Q8WN96 | 2497 |
| *Gallus gallus* | | F1P1X4 | 2496 |
| *Xenopus tropicalis* | NCBITaxon:8364 | A0A6I8RGU0 | 2501 |
| *Drosophila melanogaster* | NCBITaxon:7227 | P29993 | 2636 |
| *Caenorhabditis elegans* | NCBITaxon:6239 | Q9Y0A1 | 2709 |

Across all 10 species, 17 of 30 window positions (57%) are identical. Across the 8 vertebrates, 29 of 30 (97%), the single difference being a conservative Arg/Lys swap at window position 22. Across the 6 mammals, 30 of 30. Five of the six filter positions are invariant in all 10 species; only the fourth varies, carrying Val in vertebrates and Ile in fly and worm. The column corresponding to human Gly2498 is identical in every species examined.

{{figure:plot_4.png|caption=Conservation of the ITPR2 selectivity filter across 10 species. The Gly2498 column is identical from Caenorhabditis elegans to human while 43% of the surrounding 30-residue window has changed.}}

{{figure:plot_3.png|caption=Earlier 7-species version of the same alignment, superseded by the 10-species analysis. Invariance of the Gly2498 column is already apparent at this sampling.}}

The residue mutated in the one reported family has not changed in roughly 700 million years of animal evolution, while the surrounding pore region tolerated 43% substitution over the same span. That contrast supplies PM1/PP3-type evidence independent of family segregation, and it predicts that the equivalent substitution would be a null allele in any animal model, including the horse, whose ITPR2 is identical to human across the entire window.

### <i class="fa-solid fa-circle-check"></i> F7. The Itpr2 knockout mouse has only sweat phenotypes curated against it

The Alliance of Genome Resources phenotype record for mouse Itpr2 (MGI:99418) contains exactly three annotations: "abnormal sweat gland physiology" ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)), "hypohidrosis" (same source), and "no abnormal phenotype detected" ([PMID: 16195467](https://pubmed.ncbi.nlm.nih.gov/16195467/)). For a gene transcribed in most tissues, a curated phenotype set in which the only abnormalities are sweat phenotypes is a strong specificity statement, and it corroborates the organ restriction seen in patients from an entirely independent direction.

The model has a hard limit. Mice sweat only from footpads and do not thermoregulate by eccrine sweating, so the Itpr2-/- mouse reproduces the glandular Ca2+ and secretion defect but cannot reproduce heat intolerance, the part of the human phenotype that causes harm. No heat-stress efficacy endpoint is available in this model, and no p.Gly2498Ser knock-in has been made.

### <i class="fa-solid fa-circle-xmark"></i> F8. Refuted: ITPR2 does not dominate IP3R expression in skin

The natural tissue-level prediction from the redundancy model is that ITPR2 should be the dominant IP3R isoform in skin. GTEx v8 medians across 54 tissues say otherwise.

| GTEx v8 tissue | ITPR1 TPM | ITPR2 TPM | ITPR3 TPM | ITPR2 fraction | Rank of 54 |
|---|---|---|---|---|---|
| Skin, not sun exposed (suprapubic) | 3.82 | 13.62 | 107.08 | 0.109 | 31st |
| Skin, sun exposed (lower leg) | 5.94 | 14.71 | 105.51 | 0.117 | 28th |
| Liver | 1.30 | 8.56 | 1.83 | 0.73 | 1st |
| Cervical spinal cord | | | | 0.39 | 2nd |
| Amygdala | | | | 0.39 | 3rd |
| Adrenal gland | | | | 0.34 | 4th |
| EBV-transformed lymphocytes | | | | 0.33 | 5th |
| Cross-tissue median | | | | 0.117 | |

ITPR3 exceeds ITPR2 by 7.2-7.9 fold in both skin tissues, and skin sits exactly at the cross-tissue median for ITPR2 fraction. Skin does rank 4th and 5th of 54 for absolute ITPR2 expression (14.71 and 13.62 TPM), so the gene is well expressed there, just outnumbered.

{{figure:plot_6.png|caption=IP3R isoform composition across GTEx v8 tissues. ITPR3 dominates in skin at 105-107 TPM against ITPR2 at 14 TPM, placing skin at the cross-tissue median for ITPR2 fraction and refuting the tissue-level version of the redundancy model.}}

The refutation is informative rather than fatal. Bulk skin is overwhelmingly keratinocyte, fibroblast and immune cell, and the eccrine gland occupies a negligible volume fraction, so a bulk measurement averages the relevant cell away. The organ restriction has to be a property of the clear cell CL:0002146, which means the claim is now testable only by single-cell or microdissected-gland transcriptomics. The Human Protein Atlas single-cell set does not define a sweat gland cell type, so the specific prediction remains open. The nearest supporting observation is that ITPR2 is single-cell enriched in salivary ionocytes (nCPM 3916.2), a secretory ion-transporting cell type.

The same analysis raises a clinical question that nobody has addressed. Liver is the tissue where InsP3R2 is most dominant, carrying 73% of hepatic IP3R transcript. The reported family had isolated anhidrosis with no hepatic finding. Either hepatocyte Ca2+ signalling tolerates the loss, or the liver was never systematically assessed in those five patients.

### <i class="fa-solid fa-circle-check"></i> F9. Equine anhidrosis is a separate disease whose candidate gene failed replication twice

Chronic idiopathic anhidrosis is common in horses in hot climates and causes life-threatening hyperthermia, making it an obvious comparative model. A case-control GWAS of 200 horses implicated KCNE4 at P = 1.13e-07 ([PMID: 34081968](https://pubmed.ncbi.nlm.nih.gov/34081968/)), with candidate variant NC_009149.3:g.11813731A>G (rs68643109).

| Study | n | Result | Statistic |
|---|---|---|---|
| Original GWAS | 200 | KCNE4 region associated | P = 1.13e-07 |
| Replication 1 ([PMID: 39953936](https://pubmed.ncbi.nlm.nih.gov/39953936/)) | 50 ITST-phenotyped | all 50 horses sweated; no association | p = 0.31; candidate allele frequency 0.72, and 0.52-0.72 across 820 genomes |
| Replication 2 ([PMID: 42035749](https://pubmed.ncbi.nlm.nih.gov/42035749/)) | 20 Thoroughbreds, 9 affected | no association as binary or graded trait | p = 0.16 and p = 0.21; LD to GWAS SNV r² = 0.19 in 897 genomes |

Two of three studies fail to support the association, and the candidate allele runs at frequencies above 0.5 in unaffected populations, which is incompatible with a rare causal variant. Equine anhidrosis therefore has no confirmed genetic cause, and ITPR2 has not been excluded in the horse. The receptor-level mechanisms differ, since equine sweating is driven primarily by β2-adrenoceptors with a secondary P2Y purinergic input ([PMID: 23751108](https://pubmed.ncbi.nlm.nih.gov/23751108/)), but both species converge on an intracellular Ca2+ rise, and horse ITPR2 (A0A5F5PS97) is identical to human across all 30 pore residues examined. A validated quantitative intradermal terbutaline sweat test exists ([PMID: 18684682](https://pubmed.ncbi.nlm.nih.gov/18684682/)), so the phenotyping tools are in place. Thyroid function is normal in anhidrotic horses ([PMID: 19175736](https://pubmed.ncbi.nlm.nih.gov/19175736/)). A trial of acupuncture plus Chinese herbs in 44 horses reported 26% responders against 4% on placebo at one terbutaline concentration ([PMID: 38056073](https://pubmed.ncbi.nlm.nih.gov/38056073/)).

### <i class="fa-solid fa-triangle-exclamation"></i> F10. The eponymous family was never genotyped, and two HPO terms do not match the genotyped phenotype

OMIM:106190 carries the eponym Dann-Epstein-Sohar syndrome from a 1990 description of a young man with generalized anhidrosis since early childhood. Heat stress testing at 40 °C and 40% relative humidity produced no sweat; his "reaction to muscarinic stimulation of sweat glands was 10% of normal"; on biopsy "the sweat glands were morphologically intact, and function of his cardiovascular autonomic responses was normal" ([PMID: 2401610](https://pubmed.ncbi.nlm.nih.gov/2401610/)). His mother reported reduced sweating with a muscarinic response 50% of normal, while his father and both sisters sweated normally. That family was never sequenced. ITPR2 was attached to the same OMIM entry 24 years later through a different pedigree. The two are the same OMIM number but not demonstrably the same molecular disease.

The 50% maternal response is the only quantitative carrier measurement that exists for this phenotype. If the 1990 family shares the mechanism, it predicts that obligate ITPR2 heterozygotes have measurably reduced but clinically silent sweat output, which has never been tested in the Klar pedigree.

The curated HPO annotation set for OMIM:106190 contains five terms with no frequency or onset modifiers:

| HPO term | Status in genotyped patients |
|---|---|
| HP:0007459 (Generalized anhidrosis) | present, 5 of 5 |
| HP:0002046 (Heat intolerance) | present, the presenting complaint |
| HP:0000007 (Autosomal recessive inheritance) | confirmed by segregation |
| HP:0001595 (Abnormal hair morphology) | <i class="fa-solid fa-triangle-exclamation"></i> not reported in ITPR2 patients |
| HP:0001507 (Growth abnormality) | <i class="fa-solid fa-triangle-exclamation"></i> not reported in ITPR2 patients |

The last two conflict with the word "isolated" in the disease name and with the published description of the genotyped family. They should be flagged in any knowledge base entry built from this annotation set.

---

## Mechanistic model

### The causal chain

```dot
digraph mechanism {
  rankdir=TB;
  node [shape=box];

  "ITPR2 c.7492G>A\np.Gly2498Ser\nhomozygous" -> "Ser side chain in\nGGGVGD filter";
  "Ser side chain in\nGGGVGD filter" -> "Loss of IP3-gated Ca2+\nchannel activity\nGO:0005220";

  "Heat or exertion" -> "Acetylcholine onto\nsecretory coil\nCHRM3 / Gq / PLC";
  "Acetylcholine onto\nsecretory coil\nCHRM3 / Gq / PLC" -> "IP3 generated\n(step intact)";

  "IP3 generated\n(step intact)" -> "No ER Ca2+ release\nin clear cell CL:0002146";
  "Loss of IP3-gated Ca2+\nchannel activity\nGO:0005220" -> "No ER Ca2+ release\nin clear cell CL:0002146";

  "No ER Ca2+ release\nin clear cell CL:0002146" -> "Cytosolic Ca2+\ndoes not rise";
  "Cytosolic Ca2+\ndoes not rise" -> "ANO1/TMEM16A not opened\nNKCC1 uptake not sustained" [style=dashed];
  "ANO1/TMEM16A not opened\nNKCC1 uptake not sustained" -> "No osmotic gradient\nno AQP5 water flux" [style=dashed];
  "No osmotic gradient\nno AQP5 water flux" -> "Sweat secretion fails\nHP:0007459";
  "Sweat secretion fails\nHP:0007459" -> "Evaporative cooling lost";
  "Evaporative cooling lost" -> "Heat intolerance HP:0002046\nhyperthermia";

  "No ER Ca2+ release\nin clear cell CL:0002146" -> "Salivary, pancreatic, lacrimal\nacini: ITPR1/ITPR3 compensate\nno phenotype";
}
```

Step by step, with the evidence class for each link:

1. Homozygous c.7492G>A substitutes the invariant second filter glycine with serine in all four subunits of the homotetramer. Demonstrated by sequencing ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)).
2. The serine side chain in the narrowest part of the conduction pathway abolishes GO:0005220 (inositol 1,4,5-trisphosphate-gated calcium channel activity). Demonstrated for the patient variant ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)), supported by alanine scanning of homologous filter glycines ([PMID: 18025085](https://pubmed.ncbi.nlm.nih.gov/18025085/)) and by invariance across 10 species.
3. Thermal or exertional load releases acetylcholine CHEBI:15355 (acetylcholine) from sympathetic cholinergic fibres onto the secretory coil UBERON:8480064 (secretory coil of eccrine sweat gland), activating GO:0007207 through CHRM3 and Gq and generating IP3. Demonstrated in a human eccrine gland model ([PMID: 28796813](https://pubmed.ncbi.nlm.nih.gov/28796813/)); intact in patients.
4. IP3 binds the mutant receptor on the endoplasmic reticulum GO:0005783 (endoplasmic reticulum) but GO:0051209 (release of sequestered calcium ion into cytosol) fails in clear cells CL:0002146. Demonstrated: abolished Ca2+ release for the patient variant and reduced Ca2+ response in Itpr2-/- mouse glands ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)).
5. GO:0019722 (calcium-mediated signaling) fails, so cytosolic CHEBI:29108 (calcium(2+)) does not rise.
6. <i class="fa-solid fa-circle-question"></i> **Inferred.** Without the Ca2+ transient, GO:0005229 (intracellularly calcium-gated chloride channel activity) through ANO1/TMEM16A is not activated and NKCC1-driven basolateral NaCl uptake is not sustained. These effectors are expressed and cholinergically coupled in the 3D human eccrine model ([PMID: 28796813](https://pubmed.ncbi.nlm.nih.gov/28796813/)), but neither has been measured in ITPR2 patient tissue.
7. <i class="fa-solid fa-circle-question"></i> **Inferred.** Without luminal Cl- and Na+ accumulation there is no osmotic gradient, so no GO:0015250 (water channel activity) flux through AQP5. Same evidence gap.
8. GO:0160269 (sweat secretion) fails, producing HP:0007459 with structurally normal glands. Demonstrated clinically and histologically ([PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/), [PMID: 2401610](https://pubmed.ncbi.nlm.nih.gov/2401610/)).
9. Loss of evaporative cooling removes the principal effector of GO:0001659 (temperature homeostasis), producing HP:0002046, hyperthermia and, under sufficient thermal load, impaired consciousness.

{{figure:plot_5.png|caption=Vertebrate conservation count and the causal chain from the ITPR2 allele to heat intolerance. The two dashed links mark the inferred steps, the ANO1 chloride and AQP5 water transport consequences that have not been measured in patient tissue.}}

The chain has exactly two inferred links, steps 6 and 7, and both concern anion and water transport downstream of the Ca2+ signal. Everything upstream is demonstrated in patient cells or mouse glands, and everything downstream is clinical observation. A knowledge base entry should state the mechanism as a Ca2+ release failure with an inferred secretory consequence, not as a demonstrated ANO1 or AQP5 defect.

### What the model does and does not explain

| Observation | Explained by the model? |
|---|---|
| Anhidrosis with normal gland morphology | <i class="fa-solid fa-circle-check"></i> Yes. The lesion is a signalling failure in a fully formed gland, so development is unaffected. |
| Phenotype confined to sweating | <i class="fa-solid fa-circle-check"></i> Yes, at cell level. ITPR1/ITPR3 compensate elsewhere, shown by three mouse double knockouts. |
| Phenotype confined to skin at tissue level | <i class="fa-solid fa-circle-xmark"></i> No. GTEx shows ITPR3 dominating skin 7-8 fold, so the restriction must be cell-type specific. |
| Unaffected heterozygous carriers | <i class="fa-solid fa-circle-check"></i> Yes. pLI 1.3e-42 with 207 observed LoF alleles means one working copy suffices. |
| Reduced muscarinic response in the 1990 mother (50%) | <i class="fa-solid fa-circle-question"></i> Consistent with gene dosage, but that family was never genotyped. |
| Absence of hepatic findings despite 73% ITPR2 fraction in liver | <i class="fa-solid fa-circle-question"></i> Unexplained. Liver was likely never assessed. |
| Non-progressive lifelong course | <i class="fa-solid fa-circle-check"></i> Yes. A fixed null channel cannot deteriorate, and there is no degenerative component. |

### Clinical consequences of the model

**Diagnosis.** The lesion sits in the gland, downstream of the nerve. QSART separates the direct glandular response (DIR) from the axon-reflex neural response (AXR), and the dissociation is diagnostic in other conditions: in atopic dermatitis "the DIR sweat volume of lesional or non-lesional AD skin induced by direct stimulation with acetylcholine was only slightly reduced when compared with that in non-atopic controls" while AXR volume fell ([PMID: 12366413](https://pubmed.ncbi.nlm.nih.gov/12366413/)). The model predicts that in ITPR2 anhidrosis both DIR and AXR are absent. That prediction has never been tested in a genotyped patient. Skin biopsy NCIT:C51692 (Skin Biopsy) carries negative diagnostic value: glands present and normal excludes ectodermal dysplasia, and absence of periductal lymphocytic infiltrate excludes acquired idiopathic generalized anhidrosis.

The differential diagnosis separates cleanly on four axes: gland morphology, inflammation, pain sensation and onset.

| Condition | Gene(s) | Gland morphology | Discriminating features |
|---|---|---|---|
| ITPR2 anhidrosis | ITPR2 | normal | congenital, generalized, no adnexal or sensory involvement, no inflammation |
| Acquired idiopathic generalized anhidrosis | none | normal, periductal CD4+ infiltrate | sudden onset in youth, raised IgE and CEA, responds to methylprednisolone pulse in about half |
| Hypohidrotic ectodermal dysplasia | EDA, EDAR, EDARADD, TP63, KDF1 | reduced or absent | hypodontia and hypotrichosis; null EDA alleles give anhidrosis, hypomorphs hypohidrosis |
| CIPA / HSAN IV | NTRK1 biallelic | reduced sympathetic innervation | absent pain perception, recurrent febrile episodes, Charcot joints, self-mutilation |
| Small-fibre neuropathy | various | normal | often segmental; DIR preserved, AXR reduced |
| Drug-induced | none | normal | anticholinergics in humans, macrolides in horses |

**Treatment.** No disease-specific therapy exists and no clinical trial has been registered. A ClinicalTrials.gov v2 search returned no study of ITPR2 anhidrosis; the nearest entries address the differentials (NCT07814209, thermoregulatory sweat production in ROSAH syndrome, anhidrosis and hypohidrosis, not yet recruiting; NCT01564225 and NCT01775462, phase 1 and 2 EDI200 for X-linked HED). The EDI200 precedent does not transfer, because EDA1 is an extracellular developmental ligand that can be supplied during gland formation whereas InsP3R2 is an intracellular ER channel in an already formed gland. Management is NCIT:C15747 (Supportive Care): environmental control NCIT:C54264 (Avoidance), active external wetting and cooling to substitute for the missing evaporative loss, hydration NCIT:C28009 (Hydration), education with a written heat-emergency plan NCIT:C16959 (Patient Education), genetic counselling NCIT:C15240 (Genetic Counseling), and occupational adaptation NCIT:C121351 (Occupational Therapy). Anticholinergic drugs should be avoided, since they block the same pathway one step upstream. None of these measures has been studied in this disease.

**Reverse translation.** The therapeutic value of the gene points the other way. Because losing InsP3R2 produces anhidrosis and little else that was clinically apparent, the protein is a human-validated target for reducing sweat in hyperhidrosis, and the Itpr2-/- mouse gives a clean efficacy ceiling for candidate inhibitors.

---

## Evidence base

### Primary human evidence

**[PMID: 25329695](https://pubmed.ncbi.nlm.nih.gov/25329695/)**, *Abolished InsP3R2 function inhibits sweat secretion in both humans and mice*. The single causal paper and the source of most of this report. It supplies the pedigree ("we have reported 5 members of a consanguineous family with generalized, isolated anhidrosis, but morphologically normal eccrine sweat glands"), the gene discovery ("Whole-genome analysis identified the presence of a homozygous missense mutation in ITPR2, which encodes the type 2 inositol 1,4,5-trisphosphate receptor (InsP3R2), that was present in all affected family members"), the structural localization and functional consequence ("We determined that the mutation is localized within the pore forming region of InsP3R2 and abrogates Ca2+ release from the endoplasmic reticulum"), the mouse model ("Itpr2-/- mice exhibited a marked reduction in sweat secretion, and evaluation of sweat glands from Itpr2-/- animals revealed a decrease in Ca2+ response compared with controls"), and the reverse-translation proposal ("our data indicate that loss of InsP3R2-mediated Ca2+ release causes isolated anhidrosis in humans and suggest that specific InsP3R inhibitors have the potential to reduce sweat production in hyperhidrosis"). Supports F1, F3, F4, F7 and the whole causal chain.

**[PMID: 2401610](https://pubmed.ncbi.nlm.nih.gov/2401610/)**, *Familial generalized anhidrosis*. The source of the eponym and the only quantitative carrier data: "His reaction to muscarinic stimulation of sweat glands was 10% of normal. On biopsy, the sweat glands were morphologically intact, and function of his cardiovascular autonomic responses was normal" and "The patient's mother reported reduced sweating and her response to muscarinic stimulation was 50% of normal, but his father and both sisters sweated normally". Supports the phenotype description in F1 and is the basis of the curation caveat in F10. It also challenges the entry, by being an ungenotyped family attached to the same OMIM number.

### Functional and structural evidence

**[PMID: 18025085](https://pubmed.ncbi.nlm.nih.gov/18025085/)**, pore-forming segment mutagenesis. "Mutation of 5 of 8 highly conserved residues in the pore helix/selectivity filter region inactivated the channel (C2533A, G2541A, G2545A, G2546A, and G2547A)." Independent of the patient variant, this establishes that filter glycines are required for conduction. Supports F4.

**[PMID: 28796813](https://pubmed.ncbi.nlm.nih.gov/28796813/)**, 3D organotypic sweat gland model. "Carcinoembryonic antigen-related cell adhesion molecule 5 (CEACAM5), muscarinic acetylcholine receptor M3 (CHRM3), Na+-K+-Cl- cotransporter 1 (NKCC1), calcium-activated chloride channel anoctamin-1 (ANO1/TMEM16A), and aquaporin-5 (AQP5) are found at significant expression levels in the 3D model." Supplies the molecular identity of steps 3, 6 and 7 in the causal chain and is the system in which the two inferred steps could be tested.

### Model organism evidence for redundancy

**[PMID: 16195467](https://pubmed.ncbi.nlm.nih.gov/16195467/)**: "We show exocrine dysfunction in IP3R2 and IP3R3 double knock-out mice, which caused difficulties in nutrient digestion." Establishes that exocrine failure needs both isoforms, and is the source of the mouse "no abnormal phenotype detected" annotation. Supports F3 and F7.

**[PMID: 24901844](https://pubmed.ncbi.nlm.nih.gov/24901844/)**: "We found that tear secretion in both the parasympathetic and sympathetic pathways was abolished in Itpr2-/-;Itpr3-/- mice." A second, independent redundancy demonstration in a different exocrine organ. Supports F3.

**[PMID: 32320395](https://pubmed.ncbi.nlm.nih.gov/32320395/)**: "Deletion of both IP3R1 and IP3R2 has been shown to cause cardiovascular defects and embryonic lethality." Bounds the redundancy claim, since single ITPR2 loss is survivable and ITPR1+ITPR2 loss is not. Supports F3.

### Comparative and veterinary evidence

**[PMID: 34081968](https://pubmed.ncbi.nlm.nih.gov/34081968/)**: "A region containing the KCNE4 gene, which encodes the β-subunit of a potassium channel protein with a possible function in sweat gland outflow, was associated (P = 1.13 × 10-07) with chronic idiopathic anhidrosis through GWAS." The original equine candidate.

**[PMID: 39953936](https://pubmed.ncbi.nlm.nih.gov/39953936/)** challenges it: "When stimulated with terbutaline, all 50 horses produced sweat. All three genotypes at rs68643109 were present in this population of horses; the allele previously associated with anhidrosis (G) was present at a frequency of 0.72."

**[PMID: 42035749](https://pubmed.ncbi.nlm.nih.gov/42035749/)** challenges it again: "The KCNE4 A allele was not associated with phenotype when analyzed as a binary trait (p = 0.16) or when classifying affected horses as having either partial or complete anhidrosis (p = 0.21)."

**[PMID: 23751108](https://pubmed.ncbi.nlm.nih.gov/23751108/)** marks the mechanistic difference: "Fluid secretion by sweat glands in response to heat and exercise is underpinned by increases in intracellular calcium. In horses, this is primarily via β2-adrenoceptors". Together these support F9. Supporting veterinary methodology and context: [PMID: 18684682](https://pubmed.ncbi.nlm.nih.gov/18684682/) (ITST), [PMID: 19175736](https://pubmed.ncbi.nlm.nih.gov/19175736/) (normal thyroid function), [PMID: 38056073](https://pubmed.ncbi.nlm.nih.gov/38056073/) (acupuncture trial), [PMID: 26174202](https://pubmed.ncbi.nlm.nih.gov/26174202/) and [PMID: 28238211](https://pubmed.ncbi.nlm.nih.gov/28238211/) (macrolide-induced anhidrosis).

### Differential diagnosis evidence

**[PMID: 41933877](https://pubmed.ncbi.nlm.nih.gov/41933877/)**: "Acquired idiopathic generalized anhidrosis (AIGA) is a rare disorder characterized by systemic anhidrosis or hypohidrosis of unknown etiology." The acquired inflammatory mimic.

**[PMID: 42683232](https://pubmed.ncbi.nlm.nih.gov/42683232/)**: "Pathogenic EDA gene variants underlying X-linked hypohidrotic ectodermal dysplasia cause either anhidrosis (null mutations) or hypohidrosis (hypomorphic mutations)." The developmental mimic, separable by gland morphology.

**[PMID: 42604515](https://pubmed.ncbi.nlm.nih.gov/42604515/)**: CIPA "is clinically characterized by insensitivity to pain, anhidrosis with recurrent febrile episodes, orthopedic complications secondary to repeated trauma, and, in some cases, intellectual disability." The neural mimic, separable by pain sensation.

**[PMID: 12366413](https://pubmed.ncbi.nlm.nih.gov/12366413/)** supplies the DIR/AXR dissociation principle, and **[PMID: 17178984](https://pubmed.ncbi.nlm.nih.gov/17178984/)** quantifies sudomotor abnormality rates in small-fibre disease: thermoregulatory sweat testing abnormal in 28 of 32 patients (88%) and QSART abnormal in 22 of 32 (69%) in erythromelalgia.

### Quality of life proxies

No ITPR2-specific data exist. **[PMID: 17478227](https://pubmed.ncbi.nlm.nih.gov/17478227/)** reports in hypohidrotic ectodermal dysplasia that "Otolaryngologic conditions included otitis media (28%), cerumen impaction (48%), nasal obstruction/crusting (51%), heat intolerance (76%), and eczema (39%)" in 75 patients. **[PMID: 41652480](https://pubmed.ncbi.nlm.nih.gov/41652480/)** collected 562 quality-of-life statements from 24 patients across six domains. Since ITPR2 anhidrosis lacks the dental, hair and facial features of HED, only the thermal-restriction component of that burden transfers.

### Computational resources used

gnomAD v4 GraphQL (constraint and allele frequency), GTEx v2 API (isoform expression across 54 tissues), UniProt REST (orthologue sequences and feature annotations), ClinVar via NCBI E-utilities (variant classification), HPO API at `ontology.jax.org` (OMIM:106190 annotation set), Alliance of Genome Resources (mouse phenotypes and orthology), NCBI Genetic Testing Registry (8 tests listing ITPR2), ClinicalTrials.gov v2 (no trial found), EBI OLS4 (all ontology term lookups), rest.genenames.org (HGNC).

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The human evidence base is five patients in one consanguineous family carrying one variant**, plus one ungenotyped historical family. No cohort, registry or natural history study exists. Every statement about frequency, severity, progression and quality of life in this report is either absent, borrowed from hypohidrotic ectodermal dysplasia, or derived from n = 5. Phenotype frequencies cannot be expressed as percentages, and genotype-phenotype correlation cannot be attempted with a single allele.

**The prevalence figures are computed upper bounds, not observations.** They derive from the absence of one allele in gnomAD v4 and apply only to that allele. Other ITPR2 null alleles exist in the population (207 observed LoF variants), so the true disease-allele pool is larger than the single variant modelled. Observed prevalence is unknown and no registry would capture it, since the disease has no ICD or MeSH code of its own.

**Two steps of the mechanistic chain are inferred.** The ANO1/TMEM16A chloride secretion step and the AQP5 water flux step come from a 3D cell culture model of normal human eccrine gland, not from patient tissue. The variant has never been introduced into that model.

**The central redundancy claim is untested at the resolution where it must hold.** The tissue-level version was refuted by GTEx. No single-cell transcriptomic data for human eccrine sweat gland exists in the resources queried, and the Human Protein Atlas single-cell set does not define a sweat gland cell type.

**Liver was never assessed in the reported patients**, despite being the tissue in which InsP3R2 carries the largest share of IP3R transcript (73%). The claim of an isolated phenotype rests on what was looked for.

**QSART has never been performed in a genotyped ITPR2 patient**, so the predicted absence of both direct and axon-reflex responses is a prediction, not a result.

**Whether the missense allele is a pure null or carries dominant-negative character is unknown.** The homotetrameric architecture makes dominant-negative action possible, heterozygotes are clinically unaffected, and the only hint (50% muscarinic response in the 1990 mother) comes from a family with no molecular diagnosis.

**Two HPO terms annotated to OMIM:106190 do not match the genotyped phenotype**: HP:0001595 (Abnormal hair morphology) and HP:0001507 (Growth abnormality). Any automated pipeline consuming that annotation set will misdescribe the disease.

**ICD-11 was not retrieved**, so no ICD-11 code appears in this report. No OMIA record links ITPR2 to anhidrosis in any species, and no breed-level (VBO) association is established.

**No data exist in any omics modality beyond gene discovery.** There is no proteomic, metabolomic, lipidomic, epigenomic, spatial transcriptomic or CRISPR screening data for this disease. The only omics applied to a patient was whole-genome sequencing.

---

## Proposed follow-up experiments

Ranked by how much each would change the current picture.

| Priority | Question | Experiment | What it settles |
|---|---|---|---|
| 1 | <i class="fa-solid fa-circle-question"></i> Does InsP3R2 dominate IP3R expression in the eccrine clear cell? | <i class="fa-solid fa-microscope"></i> Single-cell or laser-microdissected RNA-seq of human eccrine secretory coil, quantifying ITPR1/2/3 in CL:0002146 | The central mechanistic claim, refuted at tissue resolution and untested at cell resolution. A negative result would force a different explanation for the organ restriction, such as cell-type-specific coupling efficiency rather than abundance. |
| 2 | <i class="fa-solid fa-circle-question"></i> Do ANO1 and AQP5 responses fail downstream, as inferred? | <i class="fa-solid fa-flask"></i> Introduce p.Gly2498Ser into the 3D organotypic eccrine gland model ([PMID: 28796813](https://pubmed.ncbi.nlm.nih.gov/28796813/)) and measure Ca2+, Cl- and water flux after cholinergic stimulation | Converts the two dashed links of the causal chain into demonstrated steps, and gives a cell-based assay for any future therapeutic |
| 3 | <i class="fa-solid fa-circle-question"></i> Are both the direct and axon-reflex sweat responses absent in patients? | <i class="fa-solid fa-heart-pulse"></i> QSART with separate DIR and AXR quantification in a genotyped ITPR2 homozygote | Confirms the lesion is glandular, not neural, and gives a non-genetic diagnostic signature usable before sequencing returns |
| 4 | <i class="fa-solid fa-circle-question"></i> Do obligate heterozygotes have reduced quantitative sweat output? | <i class="fa-solid fa-heart-pulse"></i> Quantitative sudomotor testing of carriers in the Klar pedigree, compared against matched controls | Tests the gene-dosage prediction implied by the 1990 mother's 50% response, and whether the tetramer shows partial dominant-negative behaviour |
| 5 | <i class="fa-solid fa-circle-question"></i> Is the liver truly unaffected? | <i class="fa-solid fa-vial"></i> Liver function tests and, if abnormal, hepatocyte Ca2+ signalling assessment in the reported patients | Resolves the GTEx-derived puzzle. A positive result would reclassify the disease from isolated to multisystem. |
| 6 | <i class="fa-solid fa-circle-question"></i> Does the missense allele behave as a pure null? | <i class="fa-solid fa-dna"></i> p.Gly2498Ser knock-in mouse, compared head to head against Itpr2-/- on footpad sweat output and glandular Ca2+ | Tests for dominant-negative action, which a knockout cannot address, and supplies the first allele-specific animal model |
| 7 | <i class="fa-solid fa-circle-question"></i> Is ITPR2 involved in equine anhidrosis? | <i class="fa-solid fa-dna"></i> Sequence ITPR2 in terbutaline-phenotyped anhidrotic horses using the ITST protocol ([PMID: 18684682](https://pubmed.ncbi.nlm.nih.gov/18684682/)) | KCNE4 has failed replication twice, the pathway is an untested candidate, and horse ITPR2 is identical to human across the pore |
| 8 | <i class="fa-solid fa-lightbulb"></i> Can InsP3R2 inhibition treat hyperhidrosis? | <i class="fa-solid fa-pills"></i> Screen isoform-selective InsP3R inhibitors with wild-type mouse footpad sweat output as readout and Itpr2-/- as the efficacy ceiling | The reverse-translation opportunity named by Klar et al., with human genetics supplying an unusually good read on target safety |

Two curation actions follow directly from this work and need no new experiment. Flag HP:0001595 and HP:0001507 as not observed in genotyped ITPR2 patients in the OMIM:106190 annotation set. Record that the eponym Dann-Epstein-Sohar syndrome derives from an ungenotyped family, so that "Dann-Epstein-Sohar syndrome" and "ITPR2 anhidrosis" share an OMIM number without being demonstrably the same molecular disease.

---

## Appendix: identifiers

| Resource | Identifier |
|---|---|
| Disease | MONDO:0007118 (isolated anhidrosis with normal sweat glands) |
| OMIM | 106190 |
| Orphanet | ORPHA:468666 |
| DOID | DOID:0060603 |
| GARD | 0017843 |
| MedGen | C1800259 |
| UMLS | C5568836 |
| ICD-10-CM | no disease-specific code; L74.4 via parent MONDO:0006527 (anhidrosis) |
| ICD-9 | 705.0 via the same parent |
| SNOMED CT | 39659002 via the same parent |
| MeSH | D007007 (Hypohidrosis), no disease-specific descriptor |
| Gene | ITPR2, HGNC:6181, NCBI Gene 3709, ENSG00000123104, 12p11.23, chr12:26,335,352-26,833,194 (GRCh38) |
| Transcript / protein | NM_002223.4, UniProt Q14571 (2,701 aa), OMIM gene 600144, aliases IP3R2 and CFAP48 |
| Variant | NM_002223.4(ITPR2):c.7492G>A, p.(Gly2498Ser), chr12:26400166 G>A (GRCh38) |
| Structures | PDB 9YKK, 9YKY, 9YLI, 9YMZ, 9YNK, 9YNO |
| Distinct entity, do not conflate | MONDO:0008794 (anhidrosis, familial generalized, with abnormal or absent sweat glands) |

Anatomy and cell types: UBERON:0002097 (skin of body), UBERON:0000423 (eccrine sweat gland), UBERON:8480064 (secretory coil of eccrine sweat gland), UBERON:0035073 (duct of eccrine sweat gland), UBERON:0014391 (palmar/plantar sweat gland), CL:0002146 (clear cell of eccrine sweat gland), CL:0002142 (dark cell of eccrine sweat gland), CL:1000417 (myoepithelial cell of sweat gland), CL:1000448 (epithelial cell of sweat gland).

Processes and molecules: GO:0005220 (inositol 1,4,5-trisphosphate-gated calcium channel activity), GO:0051209 (release of sequestered calcium ion into cytosol), GO:0005783 (endoplasmic reticulum), GO:0019722 (calcium-mediated signaling), GO:0005229 (intracellularly calcium-gated chloride channel activity), GO:0015250 (water channel activity), GO:0160269 (sweat secretion), GO:0001659 (temperature homeostasis), CHEBI:29108 (calcium(2+)), CHEBI:15355 (acetylcholine), CHEBI:39462 (pilocarpine).

Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:10116 (Rattus norvegicus), NCBITaxon:9796 (Equus caballus), NCBITaxon:7955 (Danio rerio), NCBITaxon:7227 (Drosophila melanogaster), NCBITaxon:6239 (Caenorhabditis elegans), NCBITaxon:8364 (Xenopus tropicalis).


## Artifacts

- [OpenScientist final report](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](ITPR2-Related_Anhidrosis-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 23 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25329695` *(abstract only)*: "abnormal sweat gland physiology"
  - Text part not found as substring: 'abnormal sweat gland physiology' (note: only abstract available for PMID:25329695, full text may contain this excerpt)
- `PMID:16195467` *(abstract only)*: "no abnormal phenotype detected"
  - Text part not found as substring: 'no abnormal phenotype detected' (note: only abstract available for PMID:16195467, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 13 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:99418` (1 mention)
- `OMIM:106190` (5 mentions)
- `ORPHA:468666` (1 mention), reported as "Orphanet"
- `DOID:0060603` (1 mention), reported as "DOID"

### Terms the ontology service could not be reached for

12 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `CL:0002146` (9 mentions)
- `NCBITaxon:9796` (2 mentions)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:8364` (2 mentions)
- `NCBITaxon:7227` (2 mentions)
- `NCBITaxon:6239` (2 mentions)
- `CHEBI:15355` (2 mentions)
- `NCIT:C15240` (1 mention)
- `UBERON:0000423` (1 mention)
- `UBERON:0035073` (1 mention)
- `CL:1000448` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

8 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `NCBITaxon:10090` (2 mentions)
- `NCBITaxon:9615` (1 mention)
- `HP:0000007` (1 mention)
- `HP:0001595` (3 mentions)
- `HP:0001507` (3 mentions)
- `CHEBI:29108` (2 mentions)
- `NCIT:C54264` (1 mention)
- `CL:1000417` (1 mention)

34 of 51 terms resolved to a current term; the rest could not be looked up either way.