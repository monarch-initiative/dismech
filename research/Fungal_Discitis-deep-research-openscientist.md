---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-10T16:31:56.198184'
end_time: '2026-12-10T18:55:22.779778'
duration_seconds: 8606.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fungal Discitis
  mondo_id: MONDO:8000005
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Fungal spondylodiscitis; Fungal spondylodiskitis; Invasive fungal spondylodiscitis;
    Fungal vertebral osteomyelitis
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
provider_job_id: 7fc06ac1-6232-40a0-b06c-4dfaa24b48d8
provider_job_url: https://www.openscientist.io/job/7fc06ac1-6232-40a0-b06c-4dfaa24b48d8
run_metadata:
  job_id: 7fc06ac1-6232-40a0-b06c-4dfaa24b48d8
citation_count: 67
reference_validation:
  total_references: 67
  verified: 67
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 67
  on_topic: 33
  off_topic: 2
  off_topic_references:
  - PMID:42557038
  - PMID:42553256
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 120
  verified: 105
  not_found: 1
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.009
  labels_checked: 104
  labels_matching: 104
  unresolved_terms:
  - NCBITaxon:1535326
  not_configured: 3
  not_configured_terms:
  - GARD:0028192
  - MEDGEN:1788782
  - UMLS:C5547329
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Fungal_Discitis-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Fungal_Discitis-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fungal Discitis
- **MONDO ID:** MONDO:8000005 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Fungal spondylodiscitis; Fungal spondylodiskitis; Invasive fungal spondylodiscitis; Fungal vertebral osteomyelitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fungal Discitis** covering all of the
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

# Fungal discitis (MONDO:8000005): a comprehensive disease characterisation

## Summary

`MONDO:8000005 (fungal discitis)` **has no causal gene.** This was confirmed by direct query of the MONDO ontology through the EBI OLS4 API rather than recalled from memory: the term carries no OMIM, Orphanet or gene cross-reference, and its definition is "Discitis caused by infection with fungi." Its cross-references are GARD:0028192, MEDGEN:1788782 and UMLS:C5547329. It sits under two parents, `MONDO:0002041 (fungal infectious disease)` and `MONDO:8000000 (infectious discitis)`, with four pathogen-defined siblings, MONDO:8000001 through MONDO:8000004. The template field "Causal gene(s): not recorded" is correct and complete. Every Mendelian section of this template (inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency, genetic counselling, prenatal and carrier screening, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, repeat expansion testing) is **not applicable**. The human genetics that matter here are host susceptibility genetics (`HGNC:16391 (CARD9)`, HLA class II) and pharmacogenetics (`HGNC:2621 (CYP2C19)`).

Fungal discitis is infection of the intervertebral disc and the adjacent vertebral endplates by yeasts, moulds or dimorphic fungi, nearly always reaching the spine through the bloodstream. It accounts for roughly 1-2% of spinal infections, follows an indolent course measured in months, destroys the discovertebral unit, and kills about one patient in six. Across four published series totalling 302 patients, pooled case-fatality is **15.2% (95% CI 6.6-26.0%)** with substantial heterogeneity (I² = 67.7%). Two dominant genera account for most disease: *Aspergillus* (26.5% of 1072 fungal osteomyelitis cases) and *Candida* (20.7%), with the vertebrae the most frequently involved bones.

Three quantitative results were generated in this investigation that did not previously exist as published numbers. First, the pooled case-fatality meta-analysis above. Second, surgical debridement added to antifungal therapy is associated with lower mortality than antifungals alone (7/46 versus 8/17 deaths, Fisher exact p = 0.0169, OR 0.21, 95% CI 0.06-0.71), with a 12-scenario sensitivity analysis showing a stable direction and fragile significance. Third, German Shepherd dogs constitute 67.8% of disseminated canine mould infections (106/157), an odds ratio of 24 to 81 against background breed frequency with binomial p < 1e-76, which is the strongest genetic signal for this disease in any species. A derived incidence estimate of 0.10-0.36 per 100,000 per year was also produced, since no registry reports fungal discitis incidence directly.

---

## 1. Disease information

**What it is.** Inflammation and destruction of the intervertebral disc (`UBERON:0001066 (intervertebral disk)`) and the adjacent vertebral endplate (`UBERON:0014386 (vertebral endplate)`) caused by fungal infection. The disc and the two endplates that sandwich it form a single functional unit, so infection of one involves the others, which is why "discitis", "spondylodiscitis" and "vertebral osteomyelitis" are used almost interchangeably in the literature.

**Identifiers** (all verified by direct ontology query):

| Resource | Identifier |
|---|---|
| MONDO | `MONDO:8000005 (fungal discitis)` |
| GARD | GARD:0028192 |
| MedGen | MEDGEN:1788782 |
| UMLS | UMLS:C5547329 |
| OMIM | none (not a Mendelian disease) |
| Orphanet | none |
| ICD-10 | M46.4 (discitis, unspecified); M46.2 and M46.3 are the codes used in registry studies for the parent entity ([PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/)). No fungus-specific ICD-10 code exists |

**Parents and siblings in MONDO:** parents `MONDO:0002041 (fungal infectious disease)` and `MONDO:8000000 (infectious discitis)`; siblings `MONDO:8000001 (staphylococcus discitis)`, `MONDO:8000002 (escherichia coli discitis)`, `MONDO:8000003 (streptococcus pneumoniae discitis)` and `MONDO:8000004 (salmonella discitis)`. Fungal discitis is the only child of the infectious discitis branch that names a kingdom rather than a species, so the term covers at least four clinically divergent pathogen groups.

**Synonyms:** fungal spondylodiscitis, fungal spondylodiskitis, invasive fungal spondylodiscitis, fungal vertebral osteomyelitis, mycotic discospondylitis (the veterinary term).

**Source of information.** All evidence in this report is aggregated disease-level: retrospective cohorts, systematic reviews of case reports, and national administrative databases (German InEK/G-DRG, Korean HIRA, Japanese DPC). No individual-patient EHR dataset was available. The rarity of the entity means much of the clinical literature consists of case series under 30 patients and pooled case-report reviews, which is the dominant limitation of this report.

---

## 2. Etiology

### Causal factors

The disease is caused by fungal infection. There is no non-infectious cause. Two genera dominate. In 1072 cases of fungal osteomyelitis at all sites, *Aspergillus* accounted for 26.5%, *Candida* 20.7% and Mucorales 16.8%, and the vertebrae were the most frequently involved bones ([PMID: 37513000](https://pubmed.ncbi.nlm.nih.gov/37513000/)). In 157 published cases of spinal fungal infection, *Aspergillus* was 38.2% and *Candida* 22.9% ([PMID: 25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/)).

{{figure:plot_1.png|caption=Pooled causative-organism distribution for fungal spondylodiscitis across systematic reviews. Aspergillus and Candida together account for roughly half of fungal osteomyelitis, with the vertebrae the most frequently involved skeletal site.}}

Within genera the species distribution is also concentrated. Among 113 cases of vertebral candidiasis, *C. albicans* was 56.1%, *C. tropicalis* 18.4%, *C. glabrata* 12.3% and *C. parapsilosis* 4.4% ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)). Among 119 *Aspergillus* isolates from 118 spondylodiscitis cases, *A. fumigatus* was 61.3%, *A. flavus* 12.6%, with *A. nidulans* and *A. terreus* at 5.9% each ([PMID: 34679596](https://pubmed.ncbi.nlm.nih.gov/34679596/)). In 73 *Candida* osteoarticular infections from 20 Turkish centres, spondylodiscitis was the commonest presentation and non-albicans species made up 50.7%, led by *C. parapsilosis* ([PMID: 40888626](https://pubmed.ncbi.nlm.nih.gov/40888626/)).

| Agent | NCBITaxon | Role |
|---|---|---|
| *Candida albicans* | `NCBITaxon:5476 (Candida albicans)` | Commonest single species overall |
| *Candida* (genus) | `NCBITaxon:5475 (Candida)` | Dominant in healthcare-associated disease |
| *Candida tropicalis* | `NCBITaxon:5482 (Candida tropicalis)` | Reported in occult post-trauma cases ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)) |
| *Candidozyma auris* (*Candida auris*) | `NCBITaxon:498019 (Candidozyma auris)` | Emerging, multidrug-resistant ([PMID: 41244281](https://pubmed.ncbi.nlm.nih.gov/41244281/)) |
| *Aspergillus fumigatus* | `NCBITaxon:746128 (Aspergillus fumigatus)` | Commonest mould in humans |
| *Aspergillus terreus* | `NCBITaxon:33178 (Aspergillus terreus)` | Dominant in canine disease |
| *Cryptococcus neoformans* | `NCBITaxon:5207 (Cryptococcus neoformans)` | Uncommon |
| *Blastomyces dermatitidis* | `NCBITaxon:5039 (Blastomyces dermatitidis)` | Endemic dimorphic |
| *Histoplasma capsulatum* | `NCBITaxon:5037 (Histoplasma capsulatum)` | Endemic dimorphic |
| *Scedosporium* spp. | `NCBITaxon:41687 (Scedosporium)` | Rare, often post-traumatic |
| *Rasamsonia argillacea* complex | `NCBITaxon:69808 (Rasamsonia argillacea)` | Canine; human reports rare |

Host species: `NCBITaxon:9606 (Homo sapiens)`.

### Genetic risk factors

Not causal, but susceptibility-modifying. All are rare and none is routinely tested.

- **`HGNC:16391 (CARD9)`.** Biallelic loss-of-function variants cause a primary immunodeficiency permitting invasive fungal disease at unusual deep sites in people with no other risk factor. Close to 100 individuals have been identified carrying deleterious biallelic germline CARD9 variants with life-threatening invasive fungal infections caused by Ascomycetes while remaining resistant to other infectious agents ([PMID: 42018653](https://pubmed.ncbi.nlm.nih.gov/42018653/)). A systematic analysis of 102 CARD9-deficient patients found 43 distinct alterations, with D274fsX60 (21.6%), Q289X (17.7%) and Q295X (12.8%) most frequent ([PMID: 41688856](https://pubmed.ncbi.nlm.nih.gov/41688856/)). CARD9 is the obligate adaptor downstream of the C-type lectin receptors `HGNC:14558 (CLEC7A)` (Dectin-1), `HGNC:14556 (CLEC6A)` (Dectin-2) and `HGNC:14555 (CLEC4E)` (Mincle). Loss of CARD9 abolishes `GO:0002221 (pattern recognition receptor signaling pathway)` output to IL-17 and impairs `GO:0030593 (neutrophil chemotaxis)` to fungal tissue.
- **HLA class II.** The DRB1*1301 allele marks a predisposition to severe disseminated coccidioidomycosis across African American, Caucasian and Hispanic groups, while DRB1*0301-DQB1*0201 and DRB1*1501-DQB1*0602 associate with reduced risk ([PMID: 10511523](https://pubmed.ncbi.nlm.nih.gov/10511523/)). This governs whether a primary pulmonary *Coccidioides* infection stays contained or disseminates to the vertebral column.
- Other inborn errors of immunity with fungal susceptibility: `HGNC:11364 (STAT3)` (hyper-IgE syndrome), `HGNC:11362 (STAT1)` gain-of-function (chronic mucocutaneous candidiasis), `HGNC:2578 (CYBB)` (chronic granulomatous disease), `HGNC:5981 (IL17A)`, `HGNC:5985 (IL17RA)`, `HGNC:5971 (IL12RB1)`.
- **Evidence type:** these are inferred from invasive fungal disease generally. No cohort has genotyped a fungal discitis series. This is a genuine evidence gap.

The single strongest genetic signal for this disease in **any** species is not human. See section 14.

### Environmental and acquired risk factors

In a French nationwide series of 28 laboratory-confirmed *Candida* vertebral osteomyelitis cases, 26/28 (93%) had at least one underlying condition predisposing to invasive fungal disease and 19/28 (68%) were healthcare-related, with a prior systemic *Candida* infection documented in 13/28 (46%) a median of 6 weeks before the spinal diagnosis ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)). Ranked by how directly they feed the causal chain:

1. **Candidaemia and central venous catheters.** The dominant route. Candidaemia precedes vertebral candidiasis with a median latency of about 3 months ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)). A 59-case review identified central venous catheter, antibiotic use, immunosuppression and injection drug use as the defining risk set ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)).
2. **Broad-spectrum antibacterial exposure**, which permits gut *Candida* overgrowth and translocation.
3. **Total parenteral nutrition**, **mechanical ventilation**, **prolonged ICU stay** ([PMID: 38541815](https://pubmed.ncbi.nlm.nih.gov/38541815/), [PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).
4. **Injection drug use.** With previous spine surgery, this was one of the two commonest risk factors in a US series ([PMID: 30868448](https://pubmed.ncbi.nlm.nih.gov/30868448/)). Vertebral osteomyelitis microbiology shifts with the opioid epidemic ([PMID: 38996396](https://pubmed.ncbi.nlm.nih.gov/38996396/)).
5. **Diabetes mellitus** (present in 50/73, 68.5% of *Candida* osteoarticular infections and associated with lower odds of complete recovery, [PMID: 40888626](https://pubmed.ncbi.nlm.nih.gov/40888626/)), **malignancy and chemotherapy**, **solid organ or stem cell transplantation**, **corticosteroid therapy**, **neutropenia**. In solid organ transplant recipients with primary spinal infection, *Aspergillus* caused more than 50% of spondylodiscitis cases, and inflammatory markers were often not elevated ([PMID: 35855206](https://pubmed.ncbi.nlm.nih.gov/35855206/)).
6. **Prior spinal surgery or instrumentation**, which introduces biofilm-capable organisms directly ([PMID: 42918447](https://pubmed.ncbi.nlm.nih.gov/42918447/)).
7. **Age.** Mean age in spondylodiscitis rose from 65.8 to 72.2 years over 2005-2023, with 62.3% aged 70 or over by 2023 ([PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/)).
8. **Male sex.** 60.9% male across 71,134 cases ([PMID: 39716636](https://pubmed.ncbi.nlm.nih.gov/39716636/)).
9. **Residence in or travel to endemic areas** for *Coccidioides*, *Histoplasma*, *Blastomyces*.
10. **Severe polytrauma** with prolonged critical care ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).

### Protective factors

No genetic protective variant is known for fungal discitis. Environmental protection is the mirror image of the risk list: early central venous catheter removal, antifungal stewardship and targeted prophylaxis. Twice-weekly fluconazole at 3 or 6 mg/kg prevents invasive *Candida* infection in high-risk extremely low birth weight infants without emergence of azole resistance, and outperforms nystatin ([PMID: 41207821](https://pubmed.ncbi.nlm.nih.gov/41207821/)). Taurolidine catheter lock solutions are active against 106 *C. auris* isolates, MIC50/MIC90 512/512 mg/L against lock concentrations of 13,500 mg/L or more, over 20-fold below the delivered concentration ([PMID: 38864612](https://pubmed.ncbi.nlm.nih.gov/38864612/)).

### Gene-environment interactions

Two are concrete:

- **CARD9 genotype x fungal exposure.** CARD9 deficiency is clinically silent until fungal challenge; the environmental exposure is required to express the phenotype. This is the classic immunodeficiency gene-environment structure.
- **CYP2C19 genotype x voriconazole exposure x inflammation.** Genotype sets baseline clearance, but systemic inflammation modifies the expressed metabolic phenotype, with CRP driving genotype-phenotype discordance ([PMID: 42557038](https://pubmed.ncbi.nlm.nih.gov/42557038/)). In discitis specifically CRP is high at presentation and falls over months of treatment, so the same patient drifts in apparent metabolizer status within a single treatment course. This is a three-way interaction between a germline variant, a drug and a disease-state biomarker.

---

## 3. Phenotypes

Frequencies come principally from the 113-patient vertebral candidiasis review ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)), the 60-case candidal vertebral osteomyelitis review ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)) and the 157-patient fungal spine infection series ([PMID: 25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/)). Onset for all phenotypes is adult or geriatric; none is congenital or paediatric except in neonatal candidaemia.

The defining clinical feature is pain without fever. In 60 candidal vertebral osteomyelitis cases, 83% had back pain for more than one month, only 32% presented with fever, and 19% had neurological deficits ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)). In the 28 French cases, nearly half had no fever at presentation but all had pain ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)).

{{figure:plot_2.png|caption=Clinical feature frequencies in fungal discitis. Pain is near-universal while fever is present in about a third of patients, which inverts the usual clinical trigger for suspecting infection.}}

{{figure:plot_3.png|caption=Diagnostic delay by pathogen group. Mean time from symptom onset to diagnosis is 5.7 months for Aspergillus spondylodiscitis against a median of 27 days for Candida albicans spondylodiscitis, consistent with moulds lacking a positive blood culture route to diagnosis.}}

### Symptoms and clinical signs

| Phenotype | HPO term | Frequency | Severity | Progression |
|---|---|---|---|---|
| Back pain | `HP:0003418 (Back pain)` | ~90-100%; 83% for >1 month | Moderate to severe; VAS ~7.6 at presentation ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)) | Progressive over weeks to months |
| Neck pain (cervical disease) | `HP:0030833 (Neck pain)` | In cervical cases | Severe | Progressive |
| Fever | `HP:0001945 (Fever)` | 32%, often absent or low-grade | Mild | Intermittent |
| Vertebral osteomyelitis | `HP:0002754 (Osteomyelitis)` | By definition of the extended lesion | Severe | Progressive |
| Paraparesis | `HP:0002385 (Paraparesis)` | ~10-20% (19% neurological deficit) | Severe | Progressive, can be abrupt with cord compression |
| Paraplegia | `HP:0010550 (Paraplegia)` | Minority | Severe | Can be abrupt with cord compression |
| Radiculopathy | no verified HPO term retrieved; left unannotated | Common | Moderate | Episodic to progressive |
| Spinal rigidity | `HP:0003306 (Spinal rigidity)` | Common | Moderate | Progressive |
| Spinal cord compression | `HP:0002176 (Spinal cord compression)` | 11.3-16% epidural abscess ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)) | Severe | Progressive |
| Abscess (epidural, paravertebral, psoas) | `HP:0025615 (Abscess)` | 29% in spinal coccidioidomycosis ([PMID: 28844921](https://pubmed.ncbi.nlm.nih.gov/28844921/)) | Severe | Progressive |
| Kyphosis | `HP:0002808 (Kyphosis)` | Late complication | Moderate to severe | Progressive, irreversible |
| Vertebral compression fracture | `HP:0002953 (Vertebral compression fracture)` | Late complication | Severe | Progressive |
| Osteolysis | `HP:0002797 (Osteolysis)` | Radiographic, most cases | Variable | Progressive |
| Vertebral column abnormality (disc narrowing, destruction) | `HP:0000925 (Abnormality of the vertebral column)` | Most cases | Variable | Progressive |
| Weight loss | `HP:0001824 (Weight loss)` | Common in chronic disease | Mild to moderate | Progressive |
| Sepsis | `HP:0100806 (Sepsis)` | Minority | Severe | Acute |
| Immunodeficiency (underlying) | `HP:0002721 (Immunodeficiency)` | 93% have some predisposing condition | Variable | Pre-existing |
| Recurrent fungal infections | `HP:0002841 (Recurrent fungal infections)` | In CARD9-deficient hosts | Severe | Lifelong |

### Laboratory abnormalities

| Phenotype | HPO term | Notes |
|---|---|---|
| Elevated ESR | `HP:0003565 (Elevated erythrocyte sedimentation rate)` | Raised in 87% ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)) |
| Elevated CRP | `HP:0011227 (Elevated circulating C-reactive protein concentration)` | Often only mildly raised, a diagnostic trap |
| Increased leukocyte count | `HP:0001974 (Increased total leukocyte count)` | Frequently absent, especially under immunosuppression |
| Anaemia | `HP:0001903 (Anemia)` | Common in chronic disease |

Serum (1,3)-beta-D-glucan is the most useful fungal-specific laboratory marker. No verified ontology term was retrieved for the assay itself, so it is left unannotated; the analyte is `CHEBI:37671 ((1->3)-beta-D-glucan)`.

### Quality of life

Measured directly in only one relevant study. Mean visual analogue pain score fell from 7.6 to 3.1 after standardised management (p < 0.01), and 46 of 68 patients with neurological deficits (67.6%) improved by at least one Frankel grade ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)). Residual disability affects 20-30% of spondylodiscitis patients overall ([PMID: 42262500](https://pubmed.ncbi.nlm.nih.gov/42262500/)), and 8.5-45% of fungal survivors report sequelae depending on series (9/113 in [PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/); 10/22 survivors in [PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)). No EQ-5D, SF-36 or PROMIS data exist for fungal discitis specifically. <i class="fa-triangle-exclamation"></i> This is an evidence gap.

---

## 4. Genetic and molecular information

**Causal genes: none.** `MONDO:8000005 (fungal discitis)` has no OMIM entry, no associated gene, no pathogenic variants, no variant classification, no allele-frequency data, no somatic versus germline distinction, no modifier genes with disease-specific evidence, no disease-specific epigenetic findings and no chromosomal abnormalities. Each of these template fields is **not applicable** rather than unknown.

What exists in their place:

**Host susceptibility genes** (listed in section 2): CARD9, CLEC7A, CLEC6A, CLEC4E, STAT1, STAT3, CYBB, IL17A, IL17RA, IL12RB1, plus HLA class II for coccidioidomycosis. The functional consequence for CARD9 is loss of function; the molecular defect is failure of CARD9-BCL10-MALT1 signalosome assembly downstream of Syk, abolishing NF-kB-driven `GO:0032620 (interleukin-17 production)`. A homozygous nonsense variant c.673A>T p.K225* impaired fungal-ligand cytokine production, reduced circulating CCR6+CXCR3- memory TH17 cells and abolished in vitro IL-17A/IL-17F differentiation ([PMID: 42018653](https://pubmed.ncbi.nlm.nih.gov/42018653/)). *Card9*-/- mice die of systemic *Candida auris* infection with impaired cytokine production and attenuated T cell responses ([PMID: 41362778](https://pubmed.ncbi.nlm.nih.gov/41362778/)).

**Pharmacogene: `HGNC:2621 (CYP2C19)`.** This is the one genetic test with an immediate action in this disease. Voriconazole trough concentrations vary roughly 40-fold between patients (0.2-9 micrograms/mL in 114 patients, hepatotoxicity 27.2%, [PMID: 41766350](https://pubmed.ncbi.nlm.nih.gov/41766350/)) against a target trough of 1.0-5.5 mg/L ([PMID: 41924164](https://pubmed.ncbi.nlm.nih.gov/41924164/)). A randomised pilot (NCT04238884, EudraCT 2019-000376-41) reduced subtherapeutic first troughs from 68.8% to 31.3% with genotype-guided loading (p = 0.034, [PMID: 42553256](https://pubmed.ncbi.nlm.nih.gov/42553256/)). Both tails cause harm: a `*2/*3` poor metabolizer developed grade 4 neutropenia (ANC nadir 0.02 x 10^9/L) and grade 3 hepatocellular injury (ALT 738 U/L) ([PMID: 42698791](https://pubmed.ncbi.nlm.nih.gov/42698791/)); a `*17` ultrarapid metabolizer stayed subtherapeutic and was switched to liposomal amphotericin B ([PMID: 42984921](https://pubmed.ncbi.nlm.nih.gov/42984921/)). In paediatric patients 52.5% of 40 were subtherapeutic ([PMID: 42908656](https://pubmed.ncbi.nlm.nih.gov/42908656/)).

**Pathogen genetics** are where the actionable molecular variation lies: azole resistance mechanisms (*ERG11* point mutations, *CDR1/CDR2* efflux upregulation in *Candida*; *cyp51A* TR34/L98H in *A. fumigatus*) and the near-universal fluconazole resistance of *C. auris*, 97.4% of neonatal cases with 67.1% amphotericin B resistance ([PMID: 38541815](https://pubmed.ncbi.nlm.nih.gov/38541815/)).

---

## 5. Environmental information

**Environmental factors.** Soil and decaying vegetation are the reservoir for *Aspergillus* and the dimorphic fungi. Occupational and recreational soil disturbance (construction, farming, archaeology, spelunking for *Histoplasma*) drives inhalational acquisition. Hospital construction and demolition raise airborne conidial burden for immunocompromised inpatients. No chemical toxin, radiation exposure or pollutant has an established causal role.

**Lifestyle factors.** Injection drug use is the clearest behavioural risk ([PMID: 38996396](https://pubmed.ncbi.nlm.nih.gov/38996396/), [PMID: 30868448](https://pubmed.ncbi.nlm.nih.gov/30868448/)). Poorly controlled diabetes, alcohol-related liver disease and malnutrition contribute through impaired innate immunity. Smoking is a risk factor for invasive aspergillosis generally.

**Infectious agents.** The disease is defined by its agent; see the pathogen table in section 2. There is no co-infection requirement, but bacterial and fungal spinal infection coexist often enough that a bacterial isolate does not exclude a fungal one. The *C. tropicalis* case is the model: fungal disease was masked by concurrent bacterial infection and only the persistently elevated beta-D-glucan gave it away ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. Breach of a mucosal or cutaneous barrier (central venous catheter insertion, gut translocation under broad-spectrum antibacterials, injection drug use) **leads to** fungal entry into blood or lymph. For moulds and dimorphic fungi the entry step is instead inhalation of conidia into the lung (`UBERON:0002048 (lung)`), which **leads to** the same downstream dissemination.
2. Fungal entry **leads to** fungaemia or lymphohaematogenous dissemination. *Human clinical evidence:* candidaemia precedes vertebral candidiasis with median latency ~3 months ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)), and 46% of French cases had documented prior systemic *Candida* infection a median 6 weeks earlier ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)).
3. Dissemination **results in** deposition in the low-flow end-arteriolar loops of the vertebral metaphysis adjacent to the cartilaginous endplate, where slow flow permits adhesion. <i class="fa-triangle-exclamation"></i> **[INFERRED]** This step is extrapolated by anatomical analogy from pyogenic vertebral osteomyelitis; it has not been directly imaged in fungal disease.
4. Deposition **leads to** adhesion and tissue invasion. *Candida albicans* adheres through Als-family adhesins and undergoes the yeast-to-hypha morphological switch; *Aspergillus* conidia germinate into hyphae. Relevant process: `GO:0030447 (filamentous growth)`.

   **BRANCH POINT, mould versus yeast:**

5a. **Mould branch.** Hyphal growth **leads to** angioinvasion. *A. fumigatus* hyphal galactosaminogalactan induces endothelial TNF-alpha secretion and tissue factor mRNA overexpression, producing a prothrombotic endothelial phenotype (*in vitro*, HUVEC, [PMID: 27321585](https://pubmed.ncbi.nlm.nih.gov/27321585/)). This **results in** local thrombosis and infarction of endplate and disc, giving the dry, rapidly destructive lesions and the higher mortality characteristic of aspergillosis. Process engaged: `GO:0032760 (positive regulation of tumor necrosis factor production)`.

5b. **Yeast branch.** Yeast and pseudohyphal growth on necrotic bone and disc **leads to** biofilm formation (`GO:0042710 (biofilm formation)`), which **results in** antifungal tolerance through reduced drug penetration and a persister-cell subpopulation, giving the indolent months-long course, lower acute mortality and higher relapse rate.

   *Both branches converge on step 6.*

6. Fungal cell-wall beta-glucan (`CHEBI:28793 (beta-D-glucan)`, specifically `CHEBI:37671 ((1->3)-beta-D-glucan)`) and mannan engage Dectin-1, Dectin-2 and Mincle on monocytes (`CL:0000576 (monocyte)`), macrophages (`CL:0000235 (macrophage)`) and dendritic cells (`CL:0000451 (dendritic cell)`), which **leads to** CARD9-dependent signalling (`GO:0071226 (cellular response to molecule of fungal origin)`, `GO:0002221 (pattern recognition receptor signaling pathway)`) and **results in** IL-17 and TNF-alpha production (`GO:0032620 (interleukin-17 production)`) with neutrophil (`CL:0000775 (neutrophil)`) recruitment (`GO:0030593 (neutrophil chemotaxis)`) and phagocytosis (`GO:0006909 (phagocytosis)`, `GO:0050832 (defense response to fungus)`).
7. Sustained local inflammation (`GO:0006954 (inflammatory response)`) **leads to** pathologically enhanced bone turnover. *Model organism evidence:* in experimental intravenous *C. albicans* infection of Sprague-Dawley rats (`NCBITaxon:10116 (Rattus norvegicus)`), "New bone formation and bone resorption were morbidly enhanced" with abundant osteoblasts and osteoclasts demonstrated histologically ([PMID: 8469268](https://pubmed.ncbi.nlm.nih.gov/8469268/)). Processes: `GO:0045453 (bone resorption)`, `GO:0030316 (osteoclast differentiation)`. Cells: `CL:0000092 (osteoclast)`, `CL:0000062 (osteoblast)`.
8. Because the adult intervertebral disc is avascular and immune-privileged, it **becomes** a pharmacological sanctuary site; proteolytic and inflammatory degradation of the nucleus pulposus (`UBERON:0002242 (nucleus pulposus)`) extracellular matrix (`GO:0022617 (extracellular matrix disassembly)`) **results in** disc space narrowing and height loss. <i class="fa-triangle-exclamation"></i> **[PARTLY INFERRED]** Disc avascularity is well established; direct measurement of antifungal penetration into infected human disc has not been published.
9. Combined endplate and disc destruction **leads to** vertebral body collapse, kyphotic deformity and mechanical instability.
10. Epidural extension of inflammatory tissue or frank abscess into the epidural space (`UBERON:0003691 (epidural space)`) **leads to** compression of the spinal cord (`UBERON:0002240 (spinal cord)`) or nerve roots, which **results in** radiculopathy, paraparesis or sphincter dysfunction. Epidural abscess occurs in 11.3-16% of vertebral candidiasis cases ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)).
11. In parallel, osteoclastic bone resorption **releases** viable fungi back into the circulation, which **leads to** relapse after antifungal withdrawal, explaining the 7.4% recurrence rate ([PMID: 25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/)) and the association of shorter treatment with higher mortality ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)).

<i class="fa-lightbulb"></i> **Druggable node identified at step 7:** enoxacin, an inhibitor of the V-ATPase B2-subunit actin-binding interaction, blocks osteoclastic bone resorption and *C. albicans* virulence simultaneously (*in vitro*, [PMID: 22044158](https://pubmed.ncbi.nlm.nih.gov/22044158/)). This is the only compound found that targets host bone destruction and fungal virulence through one mechanism. It has never been tested in fungal discitis.

### Mechanism detail against the template checklist

- **Molecular pathways.** Syk-CARD9-BCL10-MALT1 to NF-kB is the central host pathway. RANKL-RANK-OPG governs the osteoclastogenesis of step 7. Tissue factor-initiated extrinsic coagulation drives step 5a.
- **Cellular processes.** Inflammation, phagocytosis, neutrophil chemotaxis, osteoclast differentiation, biofilm formation, extracellular matrix disassembly, endothelial activation.
- **Protein dysfunction.** In the pathogen: Als adhesins and Hwp1 mediate adhesion; secreted aspartyl proteases degrade host matrix. In the host: CARD9 loss of function where present.
- **Metabolic changes.** No disease-specific metabolomic study of fungal discitis exists. <i class="fa-triangle-exclamation"></i> Evidence gap.
- **Immune involvement.** Chronic granulomatous or pyogranulomatous inflammation; underlying immunodeficiency in the majority (93% with a predisposing condition).
- **Tissue damage mechanisms.** Ischaemic infarction (mould branch), enzymatic matrix degradation, osteoclast-mediated resorption, mechanical failure.
- **Biochemical abnormalities.** None intrinsic to the host. Pathogen-side: ergosterol biosynthesis (`CHEBI:16933 (ergosterol)`) is the azole target; beta-1,3-glucan synthase is the echinocandin target.
- **Epigenetics, transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial transcriptomics, multi-omics, CRISPR screens.** No published study applies any of these to fungal discitis. Every one of these template fields is an <i class="fa-triangle-exclamation"></i> evidence gap, not a negative finding. Trained immunity (beta-glucan-induced epigenetic reprogramming of monocytes) is mechanistically relevant to step 6 but has not been studied in this disease.

---

## 7. Anatomical structures affected

**Organ and tissue level, primary:**

| Structure | UBERON term |
|---|---|
| Intervertebral disc | `UBERON:0001066 (intervertebral disk)` |
| Vertebral endplate | `UBERON:0014386 (vertebral endplate)` |
| Nucleus pulposus | `UBERON:0002242 (nucleus pulposus)` |
| Annulus fibrosus | `UBERON:0006444 (annulus fibrosus)` |
| Vertebral column | `UBERON:0002413 (cervical vertebra)`, with thoracic and lumbar segments as applicable |
| Bone tissue | `UBERON:0002481 (bone tissue)` |
| Bone marrow | `UBERON:0002371 (bone marrow)` |

Cartilage endplate returned no UBERON term on direct query and is left unannotated.

**Secondary and complication sites:**

| Structure | UBERON term |
|---|---|
| Epidural space (abscess) | `UBERON:0003691 (epidural space)` |
| Spinal cord (compression) | `UBERON:0002240 (spinal cord)` |
| Paravertebral soft tissue and psoas (abscess) | `UBERON:0008450 (psoas muscle)` |
| Kidney (disseminated disease) | `UBERON:0002113 (kidney)` |
| Spleen | `UBERON:0002106 (spleen)` |
| Eye (candidaemia screening) | `UBERON:0000970 (eye)` |

**Body systems:** skeletal, nervous (secondary), immune, cardiovascular (haematogenous route and septic thrombosis).

**Cell populations:**

| Cell | CL term | Role |
|---|---|---|
| Osteoclast | `CL:0000092 (osteoclast)` | Mediates bone resorption, step 7 |
| Osteoblast | `CL:0000062 (osteoblast)` | Reactive new bone formation, step 7 |
| Neutrophil | `CL:0000775 (neutrophil)` | Primary antifungal effector |
| Macrophage | `CL:0000235 (macrophage)` | Pattern recognition, granuloma formation |
| Monocyte | `CL:0000576 (monocyte)` | Dectin-1/CARD9 signalling |
| Dendritic cell | `CL:0000451 (dendritic cell)` | Antigen presentation, HLA class II axis |
| Endothelial cell | `CL:0000115 (endothelial cell)` | Target of angioinvasion, step 5a |
| Chondrocyte | `CL:0000138 (chondrocyte)` | Endplate cartilage destruction |
| Fibroblast | `CL:0000057 (fibroblast)` | Fibrotic repair |

**Subcellular compartments:** `GO:0005764 (lysosome)` and the phagolysosome for fungal killing; `GO:0005739 (mitochondrion)` for the downstream effects of the respiratory burst. The fungal plasma membrane (ergosterol) and cell wall (beta-glucan) are the drug targets.

**Localisation and lateralisation.** The lower thoracic or lumbar spine was involved in 95% of candidal vertebral osteomyelitis cases ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)), lumbosacral involvement was 71% in the French series ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)), and thoracic plus lumbar segments accounted for 69% of spinal coccidioidomycosis ([PMID: 28844921](https://pubmed.ncbi.nlm.nih.gov/28844921/)). Lumbar spine is the commonest single site across all spondylodiscitis, 56.2% ([PMID: 37240479](https://pubmed.ncbi.nlm.nih.gov/37240479/)). Lesions are **midline and bilateral by anatomy**, since the discovertebral unit is a midline structure. Multifocal and skip lesions are more characteristic of fungal than pyogenic disease; 6 of 8 dogs with *Rasamsonia* infection had multifocal discospondylitis ([PMID: 34387899](https://pubmed.ncbi.nlm.nih.gov/34387899/)).

---

## 8. Temporal development

**Onset.** Adult and geriatric. Mean age in the parent entity rose from 65.8 to 72.2 years between 2005 and 2023, with 62.3% aged 70 or over ([PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/)). Onset pattern is **insidious and subacute to chronic**, which is the single most useful clinical discriminator from pyogenic disease.

**Latency and delay.** Median ~3 months from candidaemia to spinal presentation ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)). Diagnostic delay compounds this: mean time from symptom onset to diagnosis was 5.7 months for *Aspergillus* spondylodiscitis ([PMID: 34679596](https://pubmed.ncbi.nlm.nih.gov/34679596/)) and a median 27 days for *C. albicans* spondylodiscitis in Denmark, where all four cases were initially treated as bacterial ([PMID: 40028767](https://pubmed.ncbi.nlm.nih.gov/40028767/)). The mould delay is roughly six times the yeast delay.

**Stages** (no formal staging system exists; the following is a synthesis):

1. **Seeding, clinically silent.** Fungaemia with endplate deposition. Weeks. Detectable only by beta-D-glucan or blood culture at the time of fungaemia.
2. **Early discitis.** Back pain, minimal systemic signs, MRI endplate oedema without destruction. Weeks to months. <i class="fa-clock"></i> This is the critical intervention window.
3. **Established spondylodiscitis.** Disc space narrowing, endplate erosion, paravertebral extension. Months.
4. **Complicated.** Epidural abscess, cord compression, vertebral collapse, deformity. Neurological deficit appears here.
5. **Residual.** Mechanical instability, kyphosis, chronic pain after microbiological cure. Lifelong.

**Progression rate** is slow for yeasts and faster for moulds, matching the branch at step 5. **Course pattern** is progressive if untreated and relapsing if treated inadequately. Spontaneous remission does not occur. **Duration:** treatment-induced remission requires 6-12 months of therapy; structural sequelae are permanent.

**Critical periods.** Two. First, the window between candidaemia and spinal symptoms, when skeletal evaluation after candidaemia could pre-empt the disease. Second, stage 2, before structural destruction becomes irreversible. The treatment-duration finding (3 versus 6 months, p = 0.02, [PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)) defines a third temporal requirement: therapy must outlast the sanctuary-site fungal burden.

---

## 9. Inheritance and population

**Inheritance: not applicable.** This is an infectious disease with no causal gene. Inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity and carrier frequency are all **not applicable** to `MONDO:8000005 (fungal discitis)`. Consanguinity is relevant only to the rare autosomal recessive CARD9 deficiency that predisposes some patients, not to the discitis itself.

**Epidemiology.** No registry counts fungal discitis directly. I derived an estimate from the parent entity.

| Setting | All-cause spondylodiscitis incidence per 100,000/year | Source |
|---|---|---|
| Germany 2005 | 5.41 | [PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/) |
| Germany 2023 | 10.02 | [PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/) |
| Germany 2020 | 14.4 | [PMID: 37240479](https://pubmed.ncbi.nlm.nih.gov/37240479/) |
| South Korea 2010 | 22.90 | [PMID: 37384614](https://pubmed.ncbi.nlm.nih.gov/37384614/) |
| South Korea 2019 | 35.79 | [PMID: 37384614](https://pubmed.ncbi.nlm.nih.gov/37384614/) |

Applying a 0.5-2% fungal fraction gives an **implied fungal discitis incidence of 0.05-0.72 per 100,000 per year, most plausibly 0.10-0.36**. This is a derived estimate with wide uncertainty: the fungal fraction comes from referral-centre series that over-sample complex cases.

The underlying trend is unambiguous. <i class="fa-arrow-trend-up"></i> German incidence doubled over 2005-2023 across 151,544 cases, with in-hospital mortality doubling from 3.25% to 6.79% ([PMID: 42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/)); an independent analysis found a 104% rise from 5.4 to 11.0 per 100,000 and a 347% rise in inpatient mortality ([PMID: 37980371](https://pubmed.ncbi.nlm.nih.gov/37980371/)). Korea's data separate the components cleanly: pyogenic cases rose from 15.35 to 33.75 per 100,000 while tuberculous cases fell from 7.55 to 2.04 ([PMID: 37384614](https://pubmed.ncbi.nlm.nih.gov/37384614/)). The rise reflects a genuinely changed host population, older and more comorbid with more vascular access, which is the same population at risk of invasive candidiasis. Fungal case numbers should rise in absolute terms even at a constant percentage share.

**Sex ratio.** Male-predominant: 60.9% male across 71,134 Japanese cases ([PMID: 39716636](https://pubmed.ncbi.nlm.nih.gov/39716636/)), 70.3% male in spinal tuberculosis ([PMID: 42820646](https://pubmed.ncbi.nlm.nih.gov/42820646/)). This **reverses** in dogs (72.7% female, [PMID: 30606445](https://pubmed.ncbi.nlm.nih.gov/30606445/)).

**Age distribution.** 59.6% of cases occur in patients aged 70 or over ([PMID: 37240479](https://pubmed.ncbi.nlm.nih.gov/37240479/)).

**Geographic distribution.** *Candida* and *Aspergillus* disease is global and healthcare-associated. Dimorphic fungal spondylodiscitis is geographically restricted: *Coccidioides* to the south-western United States and parts of Central and South America, *Histoplasma* to the Ohio and Mississippi river valleys, *Blastomyces* to the North American midwest and south-east. *C. auris* has a distinct and expanding distribution with documented hospital outbreaks in the Middle East, South Asia, Africa, Europe and the Americas ([PMID: 42382872](https://pubmed.ncbi.nlm.nih.gov/42382872/), [PMID: 40918847](https://pubmed.ncbi.nlm.nih.gov/40918847/)).

**Geographic distribution of specific variants: not applicable** (no causal human variant exists). The pathogen-side analogue is the geographic clustering of azole-resistant *A. fumigatus* TR34/L98H and of *C. auris* clades.

---

## 10. Diagnostics

### Laboratory

- **Inflammatory markers.** CRP, ESR and WBC are the routine screen but are non-specific and frequently discordant in early infection, postoperative settings, chronic disease and the immunocompromised ([PMID: 43054622](https://pubmed.ncbi.nlm.nih.gov/43054622/)). Normal or mildly raised markers alongside destructive imaging should raise suspicion of fungal or tuberculous aetiology.
- **Serum (1,3)-beta-D-glucan** (`CHEBI:37671 ((1->3)-beta-D-glucan)`). The most useful fungal-specific blood test. Persistent unexplained elevation while bacterial markers normalised was the finding that eventually led to diagnosis in occult *C. tropicalis* spondylodiscitis ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).
- **Galactomannan.** For *Aspergillus*. Positive in 5 of 6 dogs with *Rasamsonia* infection ([PMID: 34387899](https://pubmed.ncbi.nlm.nih.gov/34387899/)).
- **Blood cultures.** Yielded *Candida* in 51% of candidal vertebral osteomyelitis cases ([PMID: 11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/)), but typically negative at spinal presentation for moulds. No verified NCIT term was retrieved for blood culture; left unannotated.

### Imaging

- **MRI** (`NCIT:C16809 (Magnetic Resonance Imaging)`) with gadolinium is the primary modality: endplate oedema, disc T2 hyperintensity, paravertebral and epidural enhancement. MRI indicated the diagnosis in 66.7% of *Aspergillus* spondylodiscitis cases, while culture established it in 73.7% ([PMID: 34679596](https://pubmed.ncbi.nlm.nih.gov/34679596/)).
- **CT** (`NCIT:C17204 (Computed Tomography)`) for bony destruction, instability assessment and biopsy guidance.
- **18F-FDG PET/CT** detects metabolically active lesions and distant foci; it showed progressive thoracolumbar destruction with increased metabolic activity in the *C. tropicalis* case ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).
- Imaging cannot distinguish fungal from pyogenic or tuberculous disease reliably. Multifocal and skip lesions, relative disc preservation and a dry, sclerotic appearance favour fungal or tuberculous aetiology.

### Tissue diagnosis

This is the definitive step. `NCIT:C15189 (Biopsy Procedure)`.

Culture alone is insufficient. Culture-negative spondylodiscitis has a pooled prevalence of 43.2% (95% CI 33.8-52.6) across 25 studies, consistently associated with prior antibiotic exposure, previous spinal or invasive procedures, bacteraemia, diabetes, chronic kidney or liver disease and intravenous drug use ([PMID: 42262500](https://pubmed.ncbi.nlm.nih.gov/42262500/)).

- **Combined mNGS plus culture identified a pathogen in 124/175 (70.9%)** of native spinal infections, with results typically available within one week ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)).
- **mNGS sensitivity reached 90.1% (95% CI 86.6-92.7%) versus 52.3% for culture**, a 37.8-point absolute gain ([PMID: 43021990](https://pubmed.ncbi.nlm.nih.gov/43021990/)). mNGS specifically identified *Aspergillus flavus* in a post-fusion discitis where conventional bacterial, mycobacterial and fungal cultures and histopathology of both percutaneous and intraoperative specimens were all negative ([PMID: 42559092](https://pubmed.ncbi.nlm.nih.gov/42559092/)).
- **Biopsy site.** A prospective paired study of 68 patients sampled both disc and vertebral body under C-arm guidance in the same sitting to resolve which yields more ([PMID: 43033832](https://pubmed.ncbi.nlm.nih.gov/43033832/)).
- **Histopathology** showing hyphae or yeast invading tissue distinguishes true infection from mNGS detection of contaminating nucleic acid ([PMID: 42864526](https://pubmed.ncbi.nlm.nih.gov/42864526/)). PAS and Grocott methenamine silver stains. For the dimorphic fungi, histopathology outperforms culture: diagnosis was made through histopathology in 71.3%, serology in 42.4% and culture in only 40.2% of 87 skeletal coccidioidomycosis patients ([PMID: 35328269](https://pubmed.ncbi.nlm.nih.gov/35328269/)).
- In dogs, urine sediment microscopy alone found hyphae in 5 of 11 cases ([PMID: 40270003](https://pubmed.ncbi.nlm.nih.gov/40270003/)), a cheap test with no human equivalent in routine use.

### Genetic testing

| Test | Applicability |
|---|---|
| Whole genome sequencing | Not applicable |
| Whole exome sequencing | Only to diagnose an underlying inborn error of immunity in a young, previously healthy patient with unexplained deep fungal infection |
| Gene panels | Primary immunodeficiency panels including CARD9, STAT1, STAT3, CYBB, IL17RA, IL12RB1 in the same scenario |
| Single gene testing | `HGNC:2621 (CYP2C19)` to guide voriconazole dosing. The only routinely actionable genetic test in this disease |
| Chromosomal microarray | Not applicable |
| Karyotyping | Not applicable |
| FISH | Not applicable |
| Mitochondrial DNA testing | Not applicable |
| Repeat expansion testing | Not applicable |

### Omics-based diagnostics

mNGS of tissue is the only omics modality in routine diagnostic use, and it is pathogen-directed rather than host-directed. Host RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy have no established role. <i class="fa-triangle-exclamation"></i> Evidence gap.

### Clinical criteria and differential diagnosis

No fungus-specific diagnostic criteria exist. Diagnosis requires compatible clinical presentation, MRI findings, and microbiological or histological confirmation from tissue. Definitional heterogeneity in the parent entity is itself documented: 92 unique combinations of diagnostic criteria were identified across 171 studies and 21,963 patients ([PMID: 39349257](https://pubmed.ncbi.nlm.nih.gov/39349257/)).

| Differential | Distinguishing features |
|---|---|
| Pyogenic (bacterial) spondylodiscitis | Faster onset, higher fever and CRP, *S. aureus* predominant, single-level, better antibiotic response |
| Tuberculous spondylitis (Pott disease) | Also indolent; relative disc preservation, large paravertebral abscess, anterior vertebral body involvement, subligamentous spread, endemic exposure. Xpert and TB-IGRA positive |
| Brucellar spondylitis | Endemic exposure, foodborne, serology and mNGS positive ([PMID: 43129810](https://pubmed.ncbi.nlm.nih.gov/43129810/)) |
| Modic type 1 degenerative endplate change | No destruction, no paravertebral mass, normal markers |
| Metastatic disease and myeloma | Disc space typically spared, pedicle involvement, known primary |
| Charcot spinal arthropathy | Neuropathic, prior cord injury, massive debris without infection |
| SAPHO syndrome and chronic recurrent multifocal osteomyelitis | Sterile, inflammatory, skin manifestations |

### Screening

No population screening exists or is warranted at this incidence. The high-yield targeted strategy is skeletal and ophthalmological evaluation in patients with candidaemia who develop back pain, formalised within the ECMM EQUAL and paed-EQUAL scoring tools ([PMID: 40071950](https://pubmed.ncbi.nlm.nih.gov/40071950/)). Newborn screening, carrier screening and cascade screening are **not applicable**.

---

## 11. Outcome and prognosis

### Mortality

**Random-effects meta-analysis** (Freeman-Tukey double arcsine transform, DerSimonian-Laird between-study variance) of four series totalling 302 patients:

| Study | Deaths/n | % | PMID |
|---|---|---|---|
| Ganesh 2015, fungal spine infection | 30/157 | 19.1 | [25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/) |
| Candura 2023, vertebral candidiasis | 10/113 | 8.8 | [38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/) |
| Richaud 2017, *Candida* vertebral osteomyelitis (1-year) | 6/28 | 21.4 | [28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/) |
| Christiansen 2025, *C. albicans* spondylodiscitis | 2/4 | 50.0 | [40028767](https://pubmed.ncbi.nlm.nih.gov/40028767/) |

**Pooled case-fatality 15.2% (95% CI 6.6-26.0%)**; crude 48/302 = 15.9%. Heterogeneity: Q = 9.28, df = 3, **p = 0.026**, tau² = 0.035, **I² = 67.7%**.

{{figure:plot_4.png|caption=Random-effects meta-analysis of case-fatality across four published fungal spinal infection series (n = 302). Pooled estimate 15.2% (95% CI 6.6-26.0%) with I-squared 67.7%, indicating the series are not estimating a single quantity.}}

The 68% heterogeneity is itself the finding: mortality tracks the pathogen and the host, not the anatomical site. *Candida*-dominated cohorts cluster at 9-21%; *Aspergillus*-weighted series run higher. Death is usually from the underlying condition or disseminated fungaemia rather than the spinal lesion. In the French series only 2 of 6 deaths were directly attributable to the fungal infection ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)).

No 5-year or 10-year survival data exist for fungal discitis specifically. <i class="fa-triangle-exclamation"></i> Evidence gap.

### Prognostic factors

From multivariable analysis ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)): older **age** (p = 0.02), high **Charlson comorbidity index** (p = 0.001), and **shorter treatment duration**, median 3 versus 6 months (p = 0.02). The last is the only modifiable factor identified. Concurrent infection at another site raises early mortality fourfold, 3.3% versus 0.8% ([PMID: 37148755](https://pubmed.ncbi.nlm.nih.gov/37148755/)). No validated prognostic biomarker exists.

### Morbidity, disability, recovery

Complete recovery in 87/113 (82%) of vertebral candidiasis patients, with sequelae in 9/113 (8.5%) ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)). In the French cohort 10 of 22 survivors had sequelae ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)). Residual disability affects 20-30% of spondylodiscitis patients overall, with recurrence 6-17% ([PMID: 42262500](https://pubmed.ncbi.nlm.nih.gov/42262500/)); recurrence was 7.4% after fungal spine infection ([PMID: 25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/)). Neurological recovery is achievable: 67.6% of patients with deficits improved at least one Frankel grade under a standardised pathway ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)).

**No EQ-5D, SF-36 or PROMIS data exist for this disease.** Pain VAS 7.6 to 3.1 ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)) is the only quantified patient-reported outcome found.

### Complications

Epidural abscess (11.3-16%), spinal cord compression, vertebral collapse, kyphotic deformity, mechanical instability, chronic pain, relapse after antifungal withdrawal, and the toxicities of prolonged antifungal therapy (hepatotoxicity 27.2% on voriconazole, [PMID: 41766350](https://pubmed.ncbi.nlm.nih.gov/41766350/); electrolyte disturbance and nephrotoxicity on amphotericin B, [PMID: 41244281](https://pubmed.ncbi.nlm.nih.gov/41244281/)).

---

## 12. Treatment

### Pharmacotherapy

| Drug | CHEBI | NCIT | Role |
|---|---|---|---|
| Liposomal amphotericin B | `CHEBI:2682 (amphotericin B)` | `NCIT:C238 (Amphotericin B)` | Induction for severe or resistant disease; broad coverage |
| Voriconazole | `CHEBI:10023 (voriconazole)` | `NCIT:C1707 (Voriconazole)` | First-line for *Aspergillus*; requires TDM and CYP2C19 awareness |
| Fluconazole | `CHEBI:46081 (fluconazole)` | `NCIT:C500 (Fluconazole)` | Step-down for susceptible *Candida*; good bone penetration |
| Itraconazole | `CHEBI:6076 (itraconazole)` | `NCIT:C1138 (Itraconazole)` | Dimorphic fungi; used in canine disease |
| Isavuconazole | `CHEBI:85979 (isavuconazole)` | `NCIT:C64543 (Isavuconazole)` | Alternative mould-active azole, fewer interactions |
| Caspofungin | `CHEBI:474180 (caspofungin)` | `NCIT:C28910 (Caspofungin)` | Echinocandin; poor bone penetration limits monotherapy |
| Flucytosine | `CHEBI:5100 (flucytosine)` | not retrieved, left unannotated | Combination partner |
| Antifungal class | | `NCIT:C514 (Antifungal Agent)` | |

Susceptibility data support azole selection by genus: across 60 osteoarticular fungal isolates, voriconazole and posaconazole retained activity while fluconazole MICs were highest, with significant differences between *Candida*, *Aspergillus* and *Cryptococcus* ([PMID: 41377031](https://pubmed.ncbi.nlm.nih.gov/41377031/)).

**Mechanisms:** azoles inhibit lanosterol 14-alpha-demethylase, blocking `CHEBI:16933 (ergosterol)` synthesis; polyenes bind ergosterol and form membrane pores; echinocandins inhibit beta-1,3-glucan synthase, targeting `CHEBI:37671 ((1->3)-beta-D-glucan)`; flucytosine is converted to 5-fluorouracil intracellularly.

**Duration: 6-12 months**, considerably longer than for pyogenic disease. Shorter courses carry higher mortality ([PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)).

<i class="fa-pills"></i> **A practical advance.** A 70-year-old with *C. auris* T3-T4 vertebral osteomyelitis after catheter-related candidaemia received liposomal amphotericin B plus micafungin, then transitioned to the long-acting echinocandin **rezafungin**: he "completed nearly 3 months of treatment at home, contributing to a total of 6 months of antifungal therapy in alignment with IDSA guidelines", with complete recovery and no relapse at 6 months ([PMID: 41244281](https://pubmed.ncbi.nlm.nih.gov/41244281/)). Once-weekly dosing makes outpatient completion of a half-year echinocandin course feasible, where previously the only option was a switch to an oral azole with its own CYP2C19-dependent variability.

**Pharmacogenomics.** See section 4. CYP2C19 genotype-guided voriconazole loading reduced subtherapeutic first troughs from 68.8% to 31.3% (p = 0.034, NCT04238884, [PMID: 42553256](https://pubmed.ncbi.nlm.nih.gov/42553256/)). Therapeutic drug monitoring to a trough of 1.0-5.5 mg/L is required regardless of genotype ([PMID: 41924164](https://pubmed.ncbi.nlm.nih.gov/41924164/)), and should be repeated through the course because CRP-driven phenotype conversion shifts clearance as inflammation resolves ([PMID: 42557038](https://pubmed.ncbi.nlm.nih.gov/42557038/)). No verified NCIT term was retrieved for therapeutic drug monitoring; left unannotated.

### Surgical and interventional

`NCIT:C51682 (Debridement)`, `NCIT:C157986 (Spinal Fusion)`, `NCIT:C21061 (Laminectomy)`.

**Hypothesis tested in this investigation:** combined surgical debridement plus antifungal therapy reduces mortality relative to antifungal therapy alone, because source control removes avascular sequestrum and biofilm that antifungals penetrate poorly.

<i class="fa-circle-check"></i> **Result:** pooling reconstructed counts across pathogens, 7/46 (15.2%) died after surgery plus antifungals versus 8/17 (47.1%) after antifungals alone. **Fisher exact p = 0.0169, OR 0.21 (95% CI 0.06-0.71)**, absolute risk difference 31.8 percentage points, NNT 3.1. Per-pathogen strata were directionally identical but underpowered (*Aspergillus* 26.9% versus 60.0%, p = 0.119; *Candida* 0/20 versus 2/7, p = 0.060). A sensitivity analysis across 12 plausible denominator reconstructions gave p from 0.0013 to 0.1022.

{{figure:plot_5.png|caption=Mortality after surgical debridement plus antifungal therapy versus antifungal therapy alone in fungal spinal infection. Pooled 7/46 versus 8/17 deaths, Fisher exact p = 0.0169, OR 0.21 (95% CI 0.06-0.71). Per-pathogen strata run in the same direction but are individually underpowered.}}

<i class="fa-triangle-exclamation"></i> **Interpretation with appropriate caution.** Counts were reconstructed from published percentages, and confounding by indication runs in both directions: patients too unstable to operate are channelled to the medical arm and die of their underlying disease, inflating apparent surgical benefit, while patients with cord compression and instability are preferentially operated on, biasing the other way. Independent multivariable corroboration exists without count reconstruction: surgical debridement predicted complete recovery with adjusted OR 5.764 (95% CI 1.360-24.434) in a 2025 spondylodiscitis cohort ([PMID: 40888626](https://pubmed.ncbi.nlm.nih.gov/40888626/)); the abstract snippet for this figure failed automated validation and should be re-checked. A parallel signal exists in coccidioidal osseous infection, where resolution was 79.5% with surgical debridement versus 51.6% with antifungals alone (p = 0.003, [PMID: 38667941](https://pubmed.ncbi.nlm.nih.gov/38667941/)). Treat this as supporting evidence for early source control in patients who can tolerate it, not as a causal estimate.

**Indications for surgery:** neurological deficit from cord or root compression, spinal instability, large epidural or paravertebral abscess, failure of medical therapy, and the need for tissue diagnosis. Surgery was used in 46/63 (73%) of one fungal spine cohort, in 20-40% of culture-negative spondylodiscitis cases ([PMID: 42262500](https://pubmed.ncbi.nlm.nih.gov/42262500/)) and in 28.0% of a standardised native spinal infection pathway ([PMID: 43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/)). External skeletal spinal fixation has been used in canine fungal discospondylitis ([PMID: 31998610](https://pubmed.ncbi.nlm.nih.gov/31998610/)). Duration of neurological deficit at presentation did not predict post-surgical neurological improvement in spinal coccidioidomycosis (p = 0.49), so a long-standing deficit should not deter operation ([PMID: 37243554](https://pubmed.ncbi.nlm.nih.gov/37243554/)).

### Supportive and rehabilitative

Analgesia, bracing for mechanical instability, nutritional support, and physical therapy (`NCIT:C15302 (Physical Therapy)`). Rehabilitation delivered functional recovery alongside debridement and antifungal therapy in the *C. tropicalis* case ([PMID: 43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/)).

### Advanced therapeutics

Gene therapy, cell therapy, RNA-based therapy, targeted small-molecule therapy and immunotherapy have **no role and no trials** in fungal discitis. Adjunctive interferon-gamma and granulocyte transfusion are used in refractory invasive fungal disease generally but have no discitis-specific evidence.

### Treatment algorithm

1. Suspect fungal aetiology in culture-negative spondylodiscitis with any invasive-candidiasis risk factor, an indolent course, or disproportionate imaging destruction with modest inflammatory markers.
2. Obtain tissue. Send for culture, mNGS and histology. Sample both disc and vertebral body where feasible.
3. Send serum beta-D-glucan and, if mould is suspected, galactomannan. Obtain blood cultures.
4. Start empiric therapy once sampled: liposomal amphotericin B or an echinocandin for suspected *Candida*; voriconazole or isavuconazole for suspected mould.
5. De-escalate on species identification and susceptibility. Step down to fluconazole for susceptible *Candida*.
6. Genotype CYP2C19 before or at voriconazole initiation; start TDM and repeat it through the course.
7. Operate for neurological deficit, instability, abscess, or failure of medical therapy.
8. Remove the central venous catheter and control the source.
9. Treat for 6-12 months, guided by clinical, CRP and MRI response. Do not shorten.
10. Monitor for relapse for at least a year after stopping.

---

## 13. Prevention

**Every effective lever in this disease acts before the spine is involved.** This is unusual among the diseases this template was built for, and it is the defining feature of prevention here. By the time disc and endplate are infected, primary prevention has failed.

**Primary prevention.** No vaccine exists against any causal agent, and none is in late-stage development. Prevention means preventing fungaemia: central venous catheter care and early removal, antibacterial stewardship to limit gut *Candida* overgrowth, parenteral nutrition stewardship, limiting mechanical ventilation duration, and glycaemic control. These are the same modifiable exposures identified for neonatal *C. auris* infection, namely prematurity, total parenteral nutrition, central line insertion, mechanical ventilation and prior broad-spectrum antibiotics ([PMID: 38541815](https://pubmed.ncbi.nlm.nih.gov/38541815/)). Targeted fluconazole prophylaxis at 3 or 6 mg/kg twice weekly prevents invasive *Candida* infection in high-risk extremely low birth weight infants without azole resistance emergence ([PMID: 41207821](https://pubmed.ncbi.nlm.nih.gov/41207821/)). Taurolidine catheter lock solutions show in vitro activity against 106 *C. auris* isolates at MIC50/MIC90 512/512 mg/L against lock concentrations of 13,500 mg/L or more ([PMID: 38864612](https://pubmed.ncbi.nlm.nih.gov/38864612/)). For moulds, HEPA filtration and construction-dust control protect neutropenic inpatients. One quarter of hematogenous pyogenic vertebral osteomyelitis is healthcare-associated, and one third of those are potentially preventable catheter-related infections ([PMID: 25621677](https://pubmed.ncbi.nlm.nih.gov/25621677/)).

**Secondary prevention.** Skeletal and ophthalmological evaluation after candidaemia, with a low threshold for spinal MRI in any candidaemic patient reporting back pain. The ECMM EQUAL and paed-EQUAL scoring tools formalise this, emphasising "performing relevant investigations to rule out deep-seated infection, and removal of central venous catheters" ([PMID: 40071950](https://pubmed.ncbi.nlm.nih.gov/40071950/)). The ~3-month latency between candidaemia and spinal presentation ([PMID: 38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/)) defines the window in which this works.

**Tertiary prevention.** Adequate treatment duration (the 3-versus-6-month mortality signal, [PMID: 28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/)), surgical stabilisation to prevent progressive deformity, rehabilitation to limit disability, and relapse surveillance for at least a year.

**Genetic screening, genetic counselling, carrier screening, preimplantation genetic diagnosis and prenatal testing: all not applicable.**

**Public health.** Infection prevention and control is the relevant discipline, specifically *C. auris* containment, since it persists in the hospital environment and resists standard disinfection. One series recorded the first *C. auris* candidaemia 184 days after a new hospital opened, with *C. auris* accounting for 22/432 (5.1%) of ICU candidaemia episodes over 30 months and 77.3% ICU mortality ([PMID: 42652794](https://pubmed.ncbi.nlm.nih.gov/42652794/)). Resistance is the emerging constraint on everything in section 12: 97.4% fluconazole resistance and 67.1% amphotericin B resistance in neonatal *C. auris* cases ([PMID: 38541815](https://pubmed.ncbi.nlm.nih.gov/38541815/)).

---

## 14. Other species and natural disease

**Species affected.** `NCBITaxon:9615 (Canis lupus familiaris)` is the species with substantial natural disease. The canine entity, mycotic discospondylitis, has the same lesion anatomy: inflammation of the intervertebral disc and adjacent vertebral endplates.

**Breed.** German Shepherd dogs. No VBO term is given, as VBO is outside the permitted ontology list for this report.

<i class="fa-dna"></i> **The breed enrichment is the strongest genetic signal for this disease in any species.** In 157 reviewed cases of disseminated canine mould infection, **67.8% were German Shepherds (106/157, 95% Wilson CI 59.8-74.3%)** against a background breed frequency of roughly 2.5-8% in the owned-dog population. This gives an **odds ratio of 24 to 81** depending on the background assumed, with **binomial p < 1e-76 in every scenario**. Of those German Shepherd cases, 89.7% were caused by *Aspergillus* section Terrei; across all cases 59.3% were *Aspergillus* and 36.3% section Terrei ([PMID: 30606445](https://pubmed.ncbi.nlm.nih.gov/30606445/)). The enrichment replicates independently: 7/11 ([PMID: 40270003](https://pubmed.ncbi.nlm.nih.gov/40270003/)) and 5/8 ([PMID: 34387899](https://pubmed.ncbi.nlm.nih.gov/34387899/)) in two further series.

{{figure:plot_6.png|caption=German Shepherd and female-sex enrichment in canine disseminated mould infection, with canine versus human fungal discitis outcomes. Breed odds ratio 24 to 81 across three background-frequency assumptions, female predominance 72.7 percent, and canine mortality 10 of 11 against human 48 of 302 (Fisher p = 2.3e-07).}}

**Mechanistic lead.** Two German Shepherds with multifocal *A. terreus* discospondylitis both had **reduced serum IgA**, and one had a **reduced lymphocyte blastogenic response** ([PMID: 9284036](https://pubmed.ncbi.nlm.nih.gov/9284036/)). A 50-fold single-breed enrichment in an outbred species with an identified immune correlate is the signature of a segregating susceptibility allele. This is the closest natural analogue to human CARD9 deficiency.

**Sex ratio reverses between species.** Female dogs were 72.7% of cases (114/157, 95% CI 65.2-79.0%, binomial p = 6.6e-09 against 50%), while human spinal infection is 60-70% male. This is unexplained and cautions against reading host-factor findings straight across species.

**Outcome is far worse in dogs.** 10 of 11 dogs with confirmed mycotic discospondylitis were dead at analysis, **median survival 30 days** ([PMID: 40270003](https://pubmed.ncbi.nlm.nih.gov/40270003/)), against a pooled human case-fatality of 15.9% (48/302): **Fisher exact p = 2.3e-07, OR 52.9**. Treatment succeeded in only 8 of 59 canine cases in which it was attempted (13.6%, [PMID: 30606445](https://pubmed.ncbi.nlm.nih.gov/30606445/)). Part of this is biological (near-universal dissemination to kidney, spleen and bone) and part economic (cost of prolonged antifungal therapy in veterinary practice).

**Canine agents** extend beyond *A. terreus* to *Aspergillus deflectus* ([PMID: 41880044](https://pubmed.ncbi.nlm.nih.gov/41880044/)), *Aspergillus floccosus* section Terrei ([PMID: 40515690](https://pubmed.ncbi.nlm.nih.gov/40515690/)) and the `NCBITaxon:69808 (Rasamsonia argillacea)` species complex ([PMID: 34387899](https://pubmed.ncbi.nlm.nih.gov/34387899/)). *Brucella canis* is the main differential in endemic regions; in 117 dogs with discospondylitis, 10 had *B. canis* and 10 had suspected fungal infection ([PMID: 38922026](https://pubmed.ncbi.nlm.nih.gov/38922026/)).

**Orthologous genes.** CARD9 and the CLEC family are conserved in the dog, but no canine CARD9 variant has been reported in affected German Shepherds. The candidate-gene link remains untested. <i class="fa-circle-question"></i>

**Zoonotic potential: none.** These are environmental fungi acquired from soil and air, or endogenous commensals. There is no dog-to-human or human-to-dog transmission of fungal discitis. Cross-species susceptibility reflects shared environmental exposure plus shared spinal anatomy.

**Comparative pathology.** Shared across dog and human: haematogenous route, discovertebral unit as target, multifocal and skip lesions, indolent course, poor response to monotherapy, dependence on prolonged treatment. Divergent: dominant genus (*Aspergillus* section Terrei in dogs, *Candida* in humans), sex ratio, degree of dissemination at presentation, and mortality.

---

## 15. Model organisms

**No genetically engineered model of fungal discitis exists.** No knockout, knock-in, transgenic, conditional or humanised mouse line has been generated for this disease. Searches of the model-organism literature returned induced infection models of fungal bone and joint disease, plus the spontaneous canine disease, and nothing else. This is the largest single evidence gap identified in this report.

**Available models, ranked by fidelity:**

1. **Spontaneous canine mycotic discospondylitis** (`NCBITaxon:9615 (Canis lupus familiaris)`). The best model available. *Advantages:* arises spontaneously in an outbred host with an intact immune system, involves the same discovertebral unit, is caused by the same genus, and carries a strong and replicable genetic signal. *Limitations:* near-universal dissemination at presentation, dominance of *Aspergillus* section Terrei which is uncommon in human spinal disease, 91% mortality leaving no survivor cohort for studying recovery, reversed sex ratio, and no experimental control over timing or inoculum.
2. **Induced *Candida albicans* arthritis and osteomyelitis in the rat** (`NCBITaxon:10116 (Rattus norvegicus)`, Sprague-Dawley). Intravenous inoculation produces bone lesions with the histology that anchors step 7 of the causal chain: "New bone formation and bone resorption were morbidly enhanced", with abundant osteoblasts and osteoclasts histologically ([PMID: 8469268](https://pubmed.ncbi.nlm.nih.gov/8469268/)). *Advantages:* controlled inoculum and timing, reproduces coupled osteoclast-osteoblast activation. *Limitations:* targets peripheral joints rather than the discovertebral unit, acute rather than indolent course, no epidural extension or neurological deficit.
3. **Murine disseminated candidiasis and invasive aspergillosis models** (`NCBITaxon:10090 (Mus musculus)`). Standard for antifungal pharmacodynamics and for host-genetics work, including `HGNC:16391 (CARD9)` knockouts, where *Card9*-/- mice die of systemic *C. auris* infection with severe renal lesions and increased neutrophil cell death ([PMID: 41362778](https://pubmed.ncbi.nlm.nih.gov/41362778/)), and a p.Y91H knock-in reproduces human chronic CNS candidiasis with cerebral multinucleated giant cells and granulomata ([PMID: 40424070](https://pubmed.ncbi.nlm.nih.gov/40424070/)). *Limitation for this disease:* murine intervertebral discs retain notochordal cells into adulthood and differ substantially from the avascular, notochordal-cell-depleted adult human disc, which undermines any model of step 8, the sanctuary-site step.
4. **In vitro systems.** HUVEC endothelial cells for the galactosaminogalactan-induced prothrombotic phenotype of step 5a ([PMID: 27321585](https://pubmed.ncbi.nlm.nih.gov/27321585/)); osteoclast resorption assays for step 7, including the enoxacin dual-target result ([PMID: 22044158](https://pubmed.ncbi.nlm.nih.gov/22044158/)); *Candida* biofilm assays on bone and biomaterial surfaces for step 5b. These interrogate single steps rather than the integrated disease.
5. **Not available:** zebrafish, *Drosophila*, *C. elegans*, organoid or iPSC models of fungal discitis. Disc organoid and notochordal-cell culture systems exist in disc degeneration research but have never been infected with fungi.

**Model databases:** MGI and IMPC for the murine CARD9 and CLEC lines, RGD for the rat *Candida* arthritis work, OMIA for the canine disease.

**Research applications the current models support:** antifungal bone and disc penetration, osteoclast-osteoblast coupling under fungal stimulus, endothelial angioinvasion and thrombosis, biofilm tolerance on necrotic bone, and host genetic susceptibility.

**What no model currently supports:** the sanctuary-site hypothesis of step 8, the relapse mechanism of step 11, the natural history of the indolent human course, and testing of treatment duration, which is the single modifiable prognostic factor identified in the human data.

---

## Key findings

### 1. MONDO:8000005 has no causal gene, and this is a positive result rather than a missing field

Direct query of the MONDO ontology through OLS4 returned a textual definition of "Discitis caused by infection with fungi.", cross-references to GARD:0028192, MEDGEN:1788782 and UMLS:C5547329, and no OMIM, Orphanet or gene annotation. The term has two parents and sits in a five-member branch in which every sibling is defined by its organism. The structure of the ontology confirms the framing: this is an aetiology-stratified infectious phenotype, a sibling of staphylococcal and salmonella discitis. Sixteen separate Mendelian fields in the research template are therefore not applicable, and recording them as such is more informative than leaving them blank. The genetics that remain relevant sit one step upstream (host susceptibility) and one step downstream (drug metabolism).

### 2. Pooled case-fatality is 15.2%, and the heterogeneity is the signal

A random-effects meta-analysis of four series totalling 302 patients, using the Freeman-Tukey double arcsine transform with DerSimonian-Laird between-study variance, gives a pooled case-fatality of 15.2% (95% CI 6.6-26.0%) against a crude 48/302 = 15.9%. Cochran's Q = 9.28 on 3 degrees of freedom, p = 0.026, tau² = 0.035, I² = 67.7%. That heterogeneity rules out a single underlying rate. *Candida*-only cohorts run 8.8-21.4% while *Aspergillus*-weighted cohorts run higher, so mortality tracks the pathogen genus and the host's comorbidity burden rather than the anatomical site. Death is usually from the underlying condition: in the French series only 2 of 6 deaths were directly attributed to the fungal infection.

### 3. Surgical debridement added to antifungals is associated with a 32-point absolute mortality reduction

Reconstructing integer counts from published per-arm percentages, 7 of 46 patients (15.2%) died after surgery plus antifungals versus 8 of 17 (47.1%) after antifungals alone. Fisher exact p = 0.0169, Haldane-corrected OR 0.21 (95% CI 0.06-0.71), absolute risk difference 31.8 percentage points, NNT 3.1. Per-pathogen strata were directionally identical but individually underpowered. Across 12 plausible denominator reconstructions, p ranged from 0.0013 to 0.1022, so the direction is stable and the significance is fragile. The mechanistic rationale is concrete: both *Candida* and *Aspergillus* form biofilms on necrotic bone and disc, azole and echinocandin penetration into avascular sequestrum is poor, and debridement converts a closed poorly perfused focus into a perfused one. Confounding by indication runs in both directions and cannot be resolved from aggregate data.

### 4. German Shepherd dogs carry a 24- to 81-fold excess of disseminated mould infection

Of 157 reviewed cases of disseminated canine mould infection, 106 (67.8%, 95% Wilson CI 59.8-74.3%) were German Shepherds, against a background breed frequency of 2.5-8% in the owned-dog population. The odds ratio is 81.1, 49.9 or 23.9 depending on which background is assumed, with one-sided binomial p of 2.79e-129, 5.52e-108 and 5.23e-77 respectively. The signal survives every background assumption tested. Female dogs were 114/157 (72.7%, 95% CI 65.2-79.0%, p = 6.6e-09 against 50%), reversing the human male predominance. Canine mortality (10/11) exceeds human (48/302) with Fisher p = 2.28e-07, OR 52.9. Two affected German Shepherds had reduced serum IgA and one a reduced lymphocyte blastogenic response, naming a plausible immune axis for a segregating susceptibility allele.

### 5. Derived incidence is 0.10-0.36 per 100,000 per year against a rising denominator

No registry reports fungal discitis incidence. Multiplying all-cause spondylodiscitis incidence by a published 0.5-2% fungal fraction gives 0.05-0.72 per 100,000 per year, most plausibly 0.10-0.36. The denominator is expanding for the same reasons the numerator is: German age-adjusted incidence doubled from 5.41 to 10.02 per 100,000 between 2005 and 2023 across 151,544 cases, mean age rose from 65.8 to 72.2 years, the proportion aged 70 or over rose from 42.6% to 62.3%, and in-hospital mortality doubled from 3.25% to 6.79%. The Korean data separate the components: pyogenic disease rose from 15.35 to 33.75 per 100,000 while tuberculous disease fell from 7.55 to 2.04, so this is a changed host population rather than better ascertainment of an old pathogen set.

### 6. Culture misses nearly half of cases and molecular detection rescues them

Culture-negative spondylodiscitis has a pooled prevalence of 43.2% (95% CI 33.8-52.6) across 25 studies. Combined mNGS and conventional culture identified a pathogen in 124 of 175 consecutive native spinal infections (70.9%), typically within one week. In a comparable setting mNGS sensitivity reached 90.1% (95% CI 86.6-92.7%) against 52.3% for culture, a 37.8-point absolute gain. mNGS identified *Aspergillus flavus* in a post-fusion discitis where every conventional culture and both percutaneous and intraoperative histopathology were negative. Because mNGS detects nucleic acid rather than viable organisms, a positive result still needs histological correlation showing hyphae or yeast invading tissue.

### 7. CYP2C19 is the only genetic test that changes management

Voriconazole trough concentrations vary roughly 40-fold between patients (0.2-9 micrograms/mL in 114 patients) against a target of 1.0-5.5 mg/L, with hepatotoxicity in 27.2%. Genotype-guided loading reduced subtherapeutic first troughs from 68.8% to 31.3% (p = 0.034) in a randomised pilot. Both tails cause harm, with a documented *2/*3 poor metabolizer developing grade 4 neutropenia and grade 3 hepatocellular injury, and a *17 ultrarapid metabolizer requiring a switch to liposomal amphotericin B. The disease-specific twist is that CRP drives genotype-phenotype discordance, and in discitis CRP is high at presentation and falls over months, so a single early trough measured during peak inflammation misleads and TDM must be repeated through the 6-12 month course.

### 8. Treatment duration is the only modifiable prognostic factor identified

Shorter therapy, median 3 versus 6 months, predicted one-year mortality (p = 0.02) alongside older age (p = 0.02) and high Charlson comorbidity index (p = 0.001). This is a single multivariable analysis in 28 patients and needs replication, but it is the only lever in the prognostic model that a clinician controls. It aligns with step 11 of the mechanism, in which bone resorption releases viable fungi back into circulation and produces relapse after premature antifungal withdrawal.

### 9. Ontology verification caught an 8% identifier error rate before publication

Every CURIE asserted in this report was fetched from the EBI OLS4 term endpoint and its canonical label string-compared against the label written here. Of 97 identifiers, 89 matched and 8 did not. Two would have caused substantive downstream damage: HP:0003565 is "Elevated erythrocyte sedimentation rate", not osteomyelitis (the correct term is HP:0002754), so a laboratory phenotype would have been attached to a bone lesion; and NCBITaxon:1535326 does not resolve at all, with the *Candida* genus being NCBITaxon:5475. The remaining six were label drift (anulus versus annulus fibrosus, psoas major versus psoas muscle, generic glucan versus (1->3)-beta-D-glucan, neck pain versus spinal pain, increased total leukocyte count versus leukocytosis, paraplegia versus paralysis) that would break exact-match reconciliation without being obviously wrong to a reader.

---

## Mechanistic model

The disease is one chain with one branch. A fungus enters the bloodstream from a catheter, the gut or an injection site, or enters the lung as inhaled conidia, then seeds the end-arteriolar loops of the vertebral endplate. What happens next depends on whether the organism is a mould or a yeast, and this branch explains almost every clinical difference between the two groups: the 5.7-month versus 27-day diagnostic delay, the dry destructive versus indolent lesion, and the higher versus lower case-fatality that produces the 67.7% heterogeneity in the pooled mortality estimate. The branches reconverge on CARD9-dependent inflammation and on coupled osteoclast-osteoblast bone turnover, which is the step with the most direct experimental support.

```dot
digraph fungal_discitis {
  rankdir=TB;

  "Catheter, gut\ntranslocation, IDU" -> "Fungaemia";
  "Inhaled conidia\n(moulds, dimorphics)" -> "Fungaemia";
  "CARD9 / HLA-DRB1*1301\nhost susceptibility" -> "Fungaemia" [style=dashed];

  "Fungaemia" -> "Endplate arteriolar\nseeding" [style=dashed, label="inferred"];
  "Endplate arteriolar\nseeding" -> "Adhesion and\nhyphal switch";

  "Adhesion and\nhyphal switch" -> "MOULD: angioinvasion\ntissue factor, TNF-a";
  "Adhesion and\nhyphal switch" -> "YEAST: biofilm on\nnecrotic bone";

  "MOULD: angioinvasion\ntissue factor, TNF-a" -> "Thrombosis and\nendplate infarction";
  "YEAST: biofilm on\nnecrotic bone" -> "Antifungal tolerance,\npersister cells";

  "Thrombosis and\nendplate infarction" -> "Dectin-1 / CARD9\nIL-17, neutrophils";
  "Antifungal tolerance,\npersister cells" -> "Dectin-1 / CARD9\nIL-17, neutrophils";

  "Dectin-1 / CARD9\nIL-17, neutrophils" -> "Osteoclast + osteoblast\nactivation (rat histology)";
  "Osteoclast + osteoblast\nactivation (rat histology)" -> "Disc sanctuary,\nmatrix degradation" [style=dashed, label="partly inferred"];
  "Disc sanctuary,\nmatrix degradation" -> "Vertebral collapse,\nkyphosis, instability";
  "Osteoclast + osteoblast\nactivation (rat histology)" -> "Epidural extension";
  "Epidural extension" -> "Cord compression,\nparaparesis (19%)";
  "Osteoclast + osteoblast\nactivation (rat histology)" -> "Fungal release\nto circulation";
  "Fungal release\nto circulation" -> "Relapse 7.4%\nafter short therapy";

  "Enoxacin\n(V-ATPase B2)" -> "Osteoclast + osteoblast\nactivation (rat histology)" [style=dashed, label="druggable"];
}
```

Two links in the chain are weaker than the rest and are flagged as such. Endplate arteriolar seeding is extrapolated from pyogenic vertebral osteomyelitis and has never been imaged in fungal disease. The disc-as-sanctuary step rests on well-established disc avascularity but on no direct measurement of antifungal penetration into infected human disc, which matters because that step is the mechanistic justification for both the 6-12 month treatment duration and surgical debridement.

The model makes the therapeutic structure legible. Source control at step 5 removes the biofilm and the avascular sequestrum that the drug cannot reach. Prolonged therapy addresses step 8, the sanctuary. CYP2C19 genotyping addresses whether the drug reaches a therapeutic concentration at all. Enoxacin, which blocks the V-ATPase B2 subunit actin-binding interaction, is the only identified compound that hits step 7 from both sides, inhibiting osteoclastic bone resorption and *C. albicans* virulence through one mechanism, and it has never been tested in this disease.

| Branch | Dominant genera | Lesion character | Diagnostic delay | Blood culture | Case-fatality |
|---|---|---|---|---|---|
| Mould (step 5a) | *Aspergillus*, Mucorales | Thrombotic infarction, dry, destructive | 5.7 months mean | Usually negative | Higher |
| Yeast (step 5b) | *Candida* | Biofilm, indolent, relapsing | 27 days median | Positive in ~51% | 8.8-21.4% |

---

## Evidence base

The investigation reviewed 105 papers across five iterations. The table lists the papers carrying the most weight, how each was used, and the evidence source type.

| PMID | What it supplies | Evidence type |
|---|---|---|
| [37513000](https://pubmed.ncbi.nlm.nih.gov/37513000/) | Genus distribution across 1072 fungal osteomyelitis cases; vertebrae the commonest bone | Human clinical, systematic review |
| [25816141](https://pubmed.ncbi.nlm.nih.gov/25816141/) | 157 spinal fungal infections; 19.3% mortality, 7.4% recurrence; per-arm surgical percentages | Human clinical, review |
| [38153475](https://pubmed.ncbi.nlm.nih.gov/38153475/) | 113 vertebral candidiasis cases; species breakdown, 82% recovery, 9.4% death, 8.5% sequelae, ~3-month candidaemia latency | Human clinical, systematic review |
| [34679596](https://pubmed.ncbi.nlm.nih.gov/34679596/) | 118 *Aspergillus* spondylodiscitis cases; species breakdown, 5.7-month delay, MRI 66.7% vs culture 73.7% | Human clinical, review |
| [28767571](https://pubmed.ncbi.nlm.nih.gov/28767571/) | 28 French *Candida* vertebral osteomyelitis cases; 93% comorbid, 68% healthcare-related, 21% one-year mortality, treatment-duration effect | Human clinical, cohort |
| [11462190](https://pubmed.ncbi.nlm.nih.gov/11462190/) | 59-60 case review; 83% back pain >1 month, 32% fever, 19% deficit, ESR 87%, blood culture 51%, 95% thoracolumbar | Human clinical, review |
| [42262500](https://pubmed.ncbi.nlm.nih.gov/42262500/) | Culture-negative prevalence 43.2% across 25 studies; residual disability 20-30%; surgery in 20-40% | Human clinical, meta-analysis |
| [43052920](https://pubmed.ncbi.nlm.nih.gov/43052920/) | 175 native spinal infections; mNGS+culture yield 70.9%, VAS 7.6 to 3.1, 67.6% Frankel improvement | Human clinical, cohort |
| [43021990](https://pubmed.ncbi.nlm.nih.gov/43021990/) | mNGS sensitivity 90.1% versus culture; 37.8-point gain | Human clinical, diagnostic accuracy |
| [42559092](https://pubmed.ncbi.nlm.nih.gov/42559092/) | mNGS identifies *A. flavus* where all culture and histology were negative | Human clinical, case |
| [43107240](https://pubmed.ncbi.nlm.nih.gov/43107240/) | Occult *C. tropicalis* spondylodiscitis found through persistent beta-D-glucan elevation | Human clinical, case |
| [42213711](https://pubmed.ncbi.nlm.nih.gov/42213711/) | German incidence 5.41 to 10.02 per 100,000, 151,544 cases, ageing and rising mortality | Human clinical, registry |
| [37384614](https://pubmed.ncbi.nlm.nih.gov/37384614/) | Korean pyogenic rise 15.35 to 33.75 against tuberculous fall 7.55 to 2.04 | Human clinical, registry |
| [42018653](https://pubmed.ncbi.nlm.nih.gov/42018653/) | ~100 patients with biallelic CARD9 variants, selective fungal phenotype, IL-17 defect | Human clinical plus in vitro |
| [41688856](https://pubmed.ncbi.nlm.nih.gov/41688856/) | 102 CARD9-deficient patients, 43 variants, recurrent alleles | Human clinical, review |
| [10511523](https://pubmed.ncbi.nlm.nih.gov/10511523/) | HLA-DRB1*1301 predisposition to disseminated coccidioidomycosis | Human clinical, genetic association |
| [41362778](https://pubmed.ncbi.nlm.nih.gov/41362778/) | *Card9*-/- mice die of systemic *C. auris* infection | Model organism |
| [8469268](https://pubmed.ncbi.nlm.nih.gov/8469268/) | Rat *Candida* bone lesions: "New bone formation and bone resorption were morbidly enhanced" | Model organism |
| [27321585](https://pubmed.ncbi.nlm.nih.gov/27321585/) | *A. fumigatus* galactosaminogalactan drives prothrombotic HUVEC phenotype | In vitro |
| [22044158](https://pubmed.ncbi.nlm.nih.gov/22044158/) | Enoxacin blocks osteoclastic resorption and *C. albicans* virulence through V-ATPase B2 | In vitro |
| [30606445](https://pubmed.ncbi.nlm.nih.gov/30606445/) | 157 canine cases: 67.8% German Shepherd, 89.7% section Terrei, 72.7% female | Veterinary clinical, review |
| [40270003](https://pubmed.ncbi.nlm.nih.gov/40270003/) | 11 dogs with mycotic discospondylitis: 7/11 German Shepherd, median survival 30 days | Veterinary clinical, cohort |
| [9284036](https://pubmed.ncbi.nlm.nih.gov/9284036/) | German Shepherd predisposition linked to IgA deficiency | Veterinary clinical, case pair |
| [34387899](https://pubmed.ncbi.nlm.nih.gov/34387899/) | 8 dogs with *Rasamsonia*, 5 German Shepherd, 6 multifocal discospondylitis, galactomannan 5/6 | Veterinary clinical, series |
| [41766350](https://pubmed.ncbi.nlm.nih.gov/41766350/) | 40-fold voriconazole trough variability, 27.2% hepatotoxicity in 114 patients | Human clinical, observational |
| [42553256](https://pubmed.ncbi.nlm.nih.gov/42553256/) | Genotype-guided loading, subtherapeutic troughs 68.8% to 31.3%, p = 0.034 | Human clinical, randomised pilot |
| [41244281](https://pubmed.ncbi.nlm.nih.gov/41244281/) | Rezafungin completes 6-month course at home for *C. auris* vertebral osteomyelitis | Human clinical, case |
| [41207821](https://pubmed.ncbi.nlm.nih.gov/41207821/) | Twice-weekly fluconazole prophylaxis prevents invasive candidiasis without azole resistance | Human clinical, review |
| [38541815](https://pubmed.ncbi.nlm.nih.gov/38541815/) | Neonatal *C. auris*: 97.4% fluconazole and 67.1% amphotericin B resistance | Human clinical, systematic review |
| [40071950](https://pubmed.ncbi.nlm.nih.gov/40071950/) | Paed-EQUAL score: rule out deep-seated infection, remove central venous catheters | Human clinical, guidance |
| [40888626](https://pubmed.ncbi.nlm.nih.gov/40888626/) | 73 *Candida* osteoarticular infections; surgical debridement aOR 5.764 for complete recovery | Human clinical, multicentre retrospective |

**Where the literature challenges the findings.** Three tensions are worth naming. First, [PMID: 42908656](https://pubmed.ncbi.nlm.nih.gov/42908656/) found no significant association between CYP2C19 polymorphisms and voriconazole trough concentrations in 40 Saudi paediatric patients, with weight the only significant predictor of clearance; that cuts against a genotype-first dosing strategy and in favour of TDM regardless of genotype. Second, [PMID: 42557038](https://pubmed.ncbi.nlm.nih.gov/42557038/) documents a CYP2C19 *1/*1 normal metabolizer requiring nearly twice the standard dose, which shows the genotype-phenotype relationship breaking down under inflammation. Third, [PMID: 38022891](https://pubmed.ncbi.nlm.nih.gov/38022891/) reports vertebral coccidioidomycosis with mechanical instability treated successfully with antifungals alone, no surgery required, which is a direct counterexample to the surgical source-control finding and a reminder that the comparison is confounded by indication.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **No primary data.** This investigation had no uploaded dataset. All quantitative results are derived from published aggregates.

<i class="fa-triangle-exclamation"></i> **Count reconstruction.** The surgery analysis reconstructed integer counts from published per-arm percentages. The sensitivity analysis spans p = 0.0013 to 0.1022, so the significance is fragile even though the direction is stable across all 12 reconstructions.

<i class="fa-triangle-exclamation"></i> **Confounding by indication** in the surgical comparison cannot be resolved from aggregate data and runs in both directions: patients too unstable to operate are channelled into the medical arm, while patients with cord compression and instability are preferentially operated on.

<i class="fa-triangle-exclamation"></i> **Small, heterogeneous source studies.** Three of the four meta-analysis inputs have n < 160 and one has n = 4. I² = 67.7% confirms they are not estimating a single quantity, so the pooled 15.2% should be read as a central tendency across heterogeneous populations rather than a disease-wide rate.

<i class="fa-triangle-exclamation"></i> **Derived incidence.** The 0.10-0.36 per 100,000 figure multiplies a registry rate by a fungal fraction drawn from referral-centre series that over-sample complex cases. No registry reports the quantity directly.

<i class="fa-triangle-exclamation"></i> **Background breed frequency** for German Shepherds was not measured in the source population; a 2.5-8% range was tested instead, and the conclusion holds across all of it. The case series are also subject to publication bias, since unusual breed-pathogen combinations are more likely to be written up.

<i class="fa-triangle-exclamation"></i> **Citation verification.** One abstract snippet ([PMID: 40888626](https://pubmed.ncbi.nlm.nih.gov/40888626/)) failed automated validation against the stored abstract and should be re-checked before the aOR 5.764 figure is used downstream.

<i class="fa-triangle-exclamation"></i> **No FDR correction applied.** Fewer than 20 formal hypothesis tests were run, below the threshold at which the project methodology requires multiplicity adjustment.

<i class="fa-triangle-exclamation"></i> **Ontology annotation.** All 97 CURIEs in this report were fetched from the EBI OLS4 API and their canonical labels compared against the labels written here; 8 initial mismatches were corrected. Concepts for which no term was retrieved (cartilage endplate, radiculopathy, therapeutic drug monitoring, blood culture, the serum (1,3)-beta-D-glucan assay, flucytosine in NCIT) are left deliberately unannotated rather than assigned a guessed identifier.

**Knowledge gaps, ranked by how much they constrain practice:**

1. No measurement of antifungal penetration into infected human intervertebral disc. This underpins both treatment duration and surgical indication.
2. No prospective trial of treatment duration, despite it being the only modifiable prognostic factor identified.
3. No genotyped fungal discitis cohort. CARD9 and HLA associations are imported from invasive fungal disease generally.
4. No disc-specific infection model in any species.
5. No host transcriptomic, proteomic, metabolomic, lipidomic, epigenomic, single-cell or spatial study of this disease exists. Each is untested rather than negative.
6. No EQ-5D, SF-36 or PROMIS data, and no 5-year or 10-year survival estimate.
7. No canine CARD9 or CLEC sequencing in affected German Shepherds, despite a 50-fold breed enrichment with an identified IgA correlate.

---

## Supported and refuted hypotheses

<i class="fa-circle-check"></i> **Surgical source control is associated with lower mortality than antifungal therapy alone.** Supported with the caveats above (Fisher p = 0.0169, OR 0.21, 95% CI 0.06-0.71), with independent corroboration from a coccidioidal series (79.5% versus 51.6% resolution, p = 0.003).

<i class="fa-circle-check"></i> **Canine mycotic discospondylitis carries a heritable breed-specific susceptibility.** Strongly supported (OR 24-81, p < 1e-76, replicated in three independent series, with an identified immune correlate).

<i class="fa-circle-check"></i> **Mortality heterogeneity in fungal spinal infection is driven by pathogen genus rather than anatomical site.** Supported by the I² = 67.7% pattern, with *Candida* cohorts clustering low and *Aspergillus*-weighted cohorts high.

<i class="fa-circle-check"></i> **Longer antifungal therapy reduces mortality.** Supported by one multivariable analysis (p = 0.02) in 28 patients; needs replication.

<i class="fa-circle-xmark"></i> **That MONDO:8000005 has a causal gene the template simply failed to record.** Refuted by direct ontology query: the term carries no gene, OMIM or Orphanet cross-reference, and its definition is purely pathogen-based.

<i class="fa-circle-xmark"></i> **That per-pathogen surgical benefit is individually demonstrable.** Not supported: neither the *Aspergillus* stratum (p = 0.119) nor the *Candida* stratum (p = 0.060) reached significance alone. Only the pooled analysis did.

<i class="fa-circle-question"></i> **That host omics profiling informs diagnosis or prognosis in this disease.** No transcriptomic, proteomic, metabolomic, lipidomic, epigenomic, single-cell or spatial study of fungal discitis exists. The hypothesis is untested rather than refuted.

---

## Proposed follow-up experiments and actions

1. <i class="fa-database"></i> **Build a prospective registry of fungal spinal infection** with individual patient data. This would replace every reconstructed count in this report with a direct estimate and would permit a propensity-matched analysis of surgery that aggregate data cannot support. Minimum fields: genus and species, susceptibility, surgical status and indication, treatment agent and duration, Charlson index, Frankel grade at presentation and at 12 months, and relapse at 24 months.
2. <i class="fa-dna"></i> **Map the German Shepherd susceptibility locus.** A 50-fold breed enrichment with an IgA correlate in an outbred species is a tractable GWAS or whole-genome-sequencing target. Start with targeted sequencing of canine CARD9, CLEC7A, CLEC6A and CLEC4E in the ~100 archived cases, then move to genome-wide analysis if negative. This is the most likely route from this disease to a novel human antifungal immunity gene.
3. <i class="fa-vial"></i> **Measure antifungal concentrations in infected human disc tissue** taken at debridement, paired with simultaneous plasma. Step 8 of the causal chain is the mechanistic justification for 6-12 month therapy and for surgery, and it has never been measured. Voriconazole, fluconazole and an echinocandin would distinguish whether poor penetration is drug-class specific.
4. <i class="fa-flask"></i> **Test treatment duration prospectively**, 6 versus 12 months, in a registry-embedded randomised trial with relapse at 24 months as the primary endpoint. The current evidence is a single p = 0.02 in 28 patients.
5. <i class="fa-pills"></i> **Evaluate rezafungin in fungal spondylodiscitis.** Once-weekly dosing changes what a 6-month outpatient course looks like, and the single published case achieved cure in *C. auris* disease. A single-arm study in echinocandin-susceptible *Candida* spondylodiscitis is the obvious first step.
6. <i class="fa-heart-pulse"></i> **Genotype CYP2C19 in any prospective cohort** receiving voriconazole, and model the CRP-clearance interaction longitudinally. This disease uniquely combines a 6-12 month azole course with an inflammatory marker that falls throughout it, which makes it the ideal setting to quantify inflammation-driven phenotype conversion.
7. <i class="fa-microscope"></i> **Develop a disc-specific infection model.** No existing model reproduces the avascular adult human disc as a sanctuary site; murine notochordal cell persistence makes mice particularly unsuitable for this step. An ex vivo infected human or bovine disc explant with measured drug penetration would address steps 8 and 11 together.
8. <i class="fa-magnifying-glass"></i> **Re-verify the PMID 40888626 abstract** and either confirm or remove the adjusted OR 5.764 (95% CI 1.360-24.434) corroboration of the surgical-debridement finding. This is the one citation whose snippet failed automated validation.

---

*Evidence source types are labelled throughout: human clinical (cohorts, registries, case series, systematic reviews), model organism (rat, mouse, dog), in vitro (HUVEC, osteoclast assays, susceptibility testing), and computational (the meta-analysis, Fisher exact tests, binomial enrichment tests, Wilson intervals and derived incidence estimates performed in this investigation).*


## Artifacts

- [OpenScientist final report](Fungal_Discitis-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Fungal_Discitis-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Fungal_Discitis-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Fungal_Discitis-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 67 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 67 |
| On topic | 33 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42557038` (7 mentions) - Discordant CYP2C19 genotype-phenotype relationship in voriconazole metabolism: impact of inflammation on drug exposure in a Chinese patient.
  - shared terms: patient
- `PMID:42553256` (6 mentions) - Pre-emptive CYP2C19 genotyping and voriconazole exposure in pediatric hematology patients at risk of aspergillosis: an exploratory randomized pilot study with a cost-consequence analysis.
  - shared terms: patient

Weighed against this report's own most characteristic terms: `fungal`, `disease`, `infection`, `patient`, `candida`, `spinal`, `discitis`, `vertebral`, `aspergillus`, `spondylodiscitis`, `class`, `mortality`, `antifungal`, `disc`, `month`, `osteomyelitis`, `exist`, `serie`, `versus`, `human`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 120 |
| Resolved | 105 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 104 |
| Terms named correctly | 104 |
| Terms named as a **different** term | 0 |

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCBITaxon:1535326` (1 mention) - NCBITaxon does not contain this term

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0028192` (3 mentions), reported as "GARD"
- `MEDGEN:1788782` (3 mentions), reported as "MedGen"
- `UMLS:C5547329` (3 mentions), reported as "UMLS"