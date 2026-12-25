---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T23:02:49.051428'
end_time: '2026-12-05T23:39:34.807681'
duration_seconds: 2205.76
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Complex Regional Pain Syndrome Type 2
  mondo_id: MONDO:0020572
  category: Neurologic
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: CRPS II; Complex regional pain syndrome II; causalgia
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
provider_job_id: b12a2b5d-6b61-453d-96ee-b3a3af9df4e2
provider_job_url: https://www.openscientist.io/job/b12a2b5d-6b61-453d-96ee-b3a3af9df4e2
run_metadata:
  job_id: b12a2b5d-6b61-453d-96ee-b3a3af9df4e2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: openscientist
  succeeded: true
citation_count: 60
reference_validation:
  total_references: 66
  verified: 66
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 32
  quotes_valid: 31
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35104332
  relevance_assessed: 66
  on_topic: 32
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 60
  not_found: 0
  obsolete: 1
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 3
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0020572
    reported_labels:
    - Mondo
    ontology_label: complex regional pain syndrome type 2
  - term_id: NCIT:C1443
    reported_labels:
    - "WMD -23.8 VAS points (95% CI -28.0 to -19.6, I\xB2 = 36.4%)"
    ontology_label: Organochlorine Compound
  - term_id: NCIT:C1537
    reported_labels:
    - Supported in early CRPS
    ontology_label: Bruceanol F
  - term_id: NCIT:C61750
    reported_labels:
    - NMDA antagonism
    ontology_label: Erdosteine
  labels_variant: 1
  obsolete_terms:
  - term_id: GO:0006306
    ontology_label: obsolete DNA methylation
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Complex Regional Pain Syndrome Type 2
- **MONDO ID:** MONDO:0020572 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** CRPS II; Complex regional pain syndrome II; causalgia
- **Category:** Neurologic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Complex Regional Pain Syndrome Type 2** covering all of the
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

# Complex regional pain syndrome type 2 (MONDO:0020572, causalgia): disease characteristics report

## Summary

**Complex regional pain syndrome type 2 has no causal gene.** The causal gene field for MONDO:0020572 should read "not applicable" rather than "not recorded". This is an acquired post-traumatic neuropathic pain syndrome whose initiating lesion is a partial injury to a named peripheral nerve: gunshot wound, fracture, surgery or crush. There is no OMIM Mendelian entry, no pathogenic variant, no ACMG classification, no inheritance pattern and no applicable genetic test of any kind. The International Association for the Study of Pain partitions CRPS into type I, where no nerve lesion is confirmed, and type II, where a peripheral nerve lesion is documented electrodiagnostically or surgically ([PMID: 34165690](https://pubmed.ncbi.nlm.nih.gov/34165690/)). Diagnosis in both subtypes rests on the clinical Budapest criteria, with no confirmatory laboratory or genetic test ([PMID: 19300041](https://pubmed.ncbi.nlm.nih.gov/19300041/)).

The only replicated genetic contribution is MHC susceptibility on 6p21, with effect sizes typical of immune susceptibility alleles: HLA-B62 (HLA-B\*15:01) odds ratio 2.05 (95% CI 1.41-2.99) and HLA-DQ8 (HLA-DQB1\*03:02) odds ratio 1.75 (95% CI 1.20-2.57) in CRPS with fixed dystonia ([PMID: 19523767](https://pubmed.ncbi.nlm.nih.gov/19523767/)). HLA-DQ8 replicated independently in CRPS without dystonia (OR 1.65, 95% CI 1.12-2.42) while HLA-B62 did not ([PMID: 22795247](https://pubmed.ncbi.nlm.nih.gov/22795247/)). The candidate gene *MME* (neutral endopeptidase) was tested in 320 patients versus 376 controls across a promoter GT repeat and 18 tag SNPs and showed no association ([PMID: 20105452](https://pubmed.ncbi.nlm.nih.gov/20105452/)). HLA recurs independently across four molecular layers: genotype, blood transcriptome, qRT-PCR-validated expression and the post-amputation methylome.

The mechanism runs from the nerve lesion through neurogenic release of substance P and CGRP into three parallel arms that converge on peripheral and central sensitization. The immune arm carries interventional causal evidence: IL-6 knockout and B-cell-deficient muMT mice are protected from post-fracture sensitization, and passive transfer of patient serum or purified IgM reproduces the phenotype in recipient mice. The second governing result of this investigation is negative and applies to the whole knowledge base entry: **no randomized controlled drug trial has ever been conducted exclusively in CRPS type 2**. Type 2 makes up 13.9% of a 604-patient quantitative sensory testing cohort and 15.9% of a 145-patient prospective phenotyping cohort, so even well-powered CRPS studies cannot support subtype-specific inference. Every mechanism, treatment and prevention annotation attached to MONDO:0020572 is extrapolated from mixed or type I cohorts and should carry that provenance.

---

## 1. Disease information

### Overview

CRPS type 2, historically called **causalgia**, is a chronic regional pain syndrome that develops after a documented injury to a peripheral nerve. Pain is disproportionate to the inciting event and is accompanied by sensory, autonomic (sudomotor and vasomotor), motor and trophic changes largely confined to one limb. The single criterion separating it from CRPS type 1 (reflex sympathetic dystrophy) is the demonstrable nerve lesion: the clinical criteria, the phenotype distribution and the treatment approach are otherwise identical.

The I/II boundary is unstable in routine practice. In a tertiary peripheral nerve clinic series (n = 53), only 26% had the Budapest criteria documented before referral, 42% of patients labelled CRPS were confirmed by all three raters, 26% were judged not to have CRPS, and inter-rater kappa for diagnosis and subtype ranged 0.32 to 0.72. In 33% of patients labelled CRPS type I, an inciting nerve injury was in fact identified ([PMID: 40211731](https://pubmed.ncbi.nlm.nih.gov/40211731/)). <i class="fa-solid fa-triangle-exclamation"></i> This misclassification rate means most published CRPS mechanism data pool both subtypes, and type I cohorts are contaminated with unrecognized type II cases.

### Identifiers

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0020572 |
| OMIM | <i class="fa-solid fa-circle-xmark"></i> Not applicable (no Mendelian entry) |
| Orphanet | ORPHA:731 (complex regional pain syndrome; the entry does not split types) |
| ICD-10 | G56.4 (causalgia of upper limb), G57.7 (causalgia of lower limb) |
| ICD-11 | 8D8A.1 (complex regional pain syndrome type II); MG30.41 chronic regional pain syndrome type II |
| MeSH | D002422 (Causalgia), parent D020918 (Complex Regional Pain Syndromes) |
| SNOMED CT | 128200000 |
| UMLS | C0007462 |
| ClinVar, HGMD, GTR | <i class="fa-solid fa-circle-xmark"></i> No entries (no causal gene) |

### Synonyms

CRPS II; complex regional pain syndrome type II; causalgia; major causalgia; Mitchell's causalgia; post-traumatic neuralgia with sympathetic features. The historical terms reflex sympathetic dystrophy, Sudeck's atrophy and algodystrophy belong to type 1 and should not be merged into this entry.

### Information provenance

All content derives from **aggregated disease-level resources**: peer-reviewed clinical cohorts, randomized trials, meta-analyses, national administrative registers (Korean HIRA claims 2013-2022, Danish National Patient Register 1998-2017, Rochester Epidemiology Project) and rodent model studies. No individual patient-level EHR record was accessed directly. Evidence source types are flagged throughout as human clinical, model organism, in vitro or computational.

---

## 2. Etiology

### Disease causal factors

The primary cause is **mechanical trauma to a peripheral nerve**. In the Olmsted County population-based study, every case reported an antecedent event, with fracture the most common trigger at 46% ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)). There is no infectious etiology, no toxic etiology and no form of spontaneous or inherited onset. Classic causalgia series describe missile injury as the dominant mechanism: in one 48-case series the syndrome was caused by missile injury in 33 patients, with major arterial injury in 22 ([PMID: 19927072](https://pubmed.ncbi.nlm.nih.gov/19927072/)).

### Genetic risk factors

<i class="fa-solid fa-dna"></i> No causal variants exist. The susceptibility signal is confined to the MHC region on chromosome 6p21.

| Locus | Allele | Effect size | Population | PMID |
|---|---|---|---|---|
| HLA-B | B62 (B\*15:01) | OR 2.05 (95% CI 1.41-2.99), P = 0.0005, Pcorr = 0.02 | 150 CRPS with fixed dystonia | [19523767](https://pubmed.ncbi.nlm.nih.gov/19523767/) |
| HLA-DQB1 | DQ8 (DQB1\*03:02) | OR 1.75 (95% CI 1.20-2.57), P = 0.005, Pcorr = 0.04 | 150 CRPS with fixed dystonia | [19523767](https://pubmed.ncbi.nlm.nih.gov/19523767/) |
| HLA-DQB1 | DQ8 | OR 1.65 (95% CI 1.12-2.42), P = 0.014 (replication) | 131 CRPS without dystonia | [22795247](https://pubmed.ncbi.nlm.nih.gov/22795247/) |
| HLA-B | B62 | OR 1.22 (95% CI 0.78-1.92), P = 0.458 (non-replication) | 131 CRPS without dystonia | [22795247](https://pubmed.ncbi.nlm.nih.gov/22795247/) |
| HLA-DRB1 | DR13 | Significantly elevated versus controls | Multifocal/generalized tonic dystonia CRPS | [10894225](https://pubmed.ncbi.nlm.nih.gov/10894225/) |
| HLA class I centromeric, D6S1014 | - | Associated with spontaneous-onset CRPS | Dutch CRPS cohort | [12749963](https://pubmed.ncbi.nlm.nih.gov/12749963/) |
| *MME* / NEP (HGNC:7154) | GT repeat + 18 tag SNPs, 6 LD blocks | <i class="fa-solid fa-circle-xmark"></i> No association | 320 CRPS vs 376 controls | [20105452](https://pubmed.ncbi.nlm.nih.gov/20105452/) |

The HLA signal tracks **motor phenotype**, not CRPS subtype. HLA-DQ8 marks CRPS broadly; HLA-B62 and HLA-DR13 mark the dystonic subset. No published study has stratified any HLA finding by type I versus type II, so applicability to CRPS II specifically is untested. <i class="fa-solid fa-lightbulb"></i> The negative *MME* result rules out impaired neuropeptide catabolism as a major genetic driver of exaggerated neurogenic inflammation, which was the leading candidate-gene hypothesis in the field.

{{figure:plot_1.png|caption=Figure 1. Left: replicated HLA odds ratios in CRPS, split by motor phenotype. HLA-DQ8 reaches significance in both the dystonic and non-dystonic groups, while HLA-B62 reaches significance only in the dystonic group. Right: Korean nationwide incidence of CRPS type I and type II, 2013-2022. Type I incidence falls from 20.5 to 6.5 per 100,000 per year while type II stays flat, consistent with a stable case definition anchored to an objectively documented nerve lesion.}}

### Environmental risk factors

| Factor | Evidence | PMID |
|---|---|---|
| Antecedent trauma | Present in 100% of population-based cases; fracture 46% | [12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/) |
| Female sex | F:M 4:1; 72% female in a 604-patient cohort; two-thirds in a 145-patient cohort | [12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/), [42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/) |
| Surgery versus conservative treatment | 1-year incidence proportion 0.31% after surgery vs 0.17% without, after distal radius fracture | [41718642](https://pubmed.ncbi.nlm.nih.gov/41718642/) |
| Open reduction, open fracture, concomitant ulnar fracture | Significant risk factors in 172,194 surgical distal radius fractures | [30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/) |
| Rheumatoid arthritis | Significant risk factor in the same cohort | [30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/) |
| Age 30-65 | Highest 1-year incidence proportion in 247,128 fractures | [41718642](https://pubmed.ncbi.nlm.nih.gov/41718642/) |
| Prior chronic pain | 41% of CRPS patients; this group rated CRPS pain higher (P < 0.05) | [10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/) |
| Stressful life event near onset | Reported by 42% | [10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/) |
| Prior history of CRPS | Relative risk 10.4 for recurrence after foot/ankle surgery | [19840748](https://pubmed.ncbi.nlm.nih.gov/19840748/) |
| Anxio-depressive state | Relative risk 2.6 in the same cohort | [19840748](https://pubmed.ncbi.nlm.nih.gov/19840748/) |

### Protective factors

<i class="fa-solid fa-dna"></i> **Genetic protective factors: none identified.** No protective allele, no modifier allele with a protective direction and no gnomAD-level signal has been reported.

Vitamin C 500 mg daily for 50 days after wrist fracture is the only tested environmental primary prevention, and the evidence conflicts (section 13). Physical therapy was associated with significantly less pain in the 145-patient prospective cohort (P < 0.04) ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)).

### Gene-environment interactions

<i class="fa-solid fa-circle-question"></i> One study design addresses this directly. Methylation profiles were compared between 9 individuals who developed CRPS and 38 who developed non-CRPS neuropathic pain after amputation following military trauma, holding the environmental exposure constant ([PMID: 31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/)). This is the only CRPS study in which every participant sustained a documented nerve lesion, and so the only one whose design speaks to type II. A second genetic interaction result is the association of a centromeric HLA class I locus with **spontaneous-onset** CRPS, which the authors read as an interaction between trauma severity and genetic susceptibility ([PMID: 12749963](https://pubmed.ncbi.nlm.nih.gov/12749963/)): less trauma is needed to trigger disease in a susceptible host.

---

## 3. Phenotypes

Phenotype frequencies come from 145 prospectively evaluated CRPS patients (two-thirds women, mean age 50.4 years), of whom 122 were type I and 23 (15.9%) were type II ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)).

| Phenotype | Type | Frequency | HPO term | Onset and course |
|---|---|---|---|---|
| Autonomic signs (sudomotor, vasomotor) | Clinical sign | 98% | HP:0012658 abnormal autonomic nervous system physiology | Adult-onset, acute to subacute; warm early, cold late |
| Motor dysfunction (weakness, tremor, hyperreflexia) | Clinical sign | 97% | HP:0001324 muscle weakness; HP:0001337 tremor; HP:0001347 hyperreflexia | Adult-onset, progressive in the chronifying third |
| Hyperalgesia | Symptom | 94% | HP:0031006 hyperalgesia | Adult-onset, fluctuating |
| Pain at rest | Symptom | 77% | HP:0012531 pain; HP:0012532 chronic pain | Adult-onset, severe |
| Mechanical allodynia | Symptom | Common; a baseline predictor of 1-year outcome | HP:0012533 allodynia | Fluctuating |
| Impaired pain sensation (loss-of-function cluster) | Laboratory (QST) | 33% of 604 | HP:0007328 impaired pain sensation | Stable |
| Oedema | Physical manifestation | More frequent in acute stages (P < 0.001) | HP:0000969 oedema | Episodic, acute-predominant |
| Fixed dystonia | Clinical sign | Minority subset, HLA-B62 and DR13 associated | HP:0001332 dystonia | Progressive when present |
| Reduced intraepidermal nerve fibre density | Laboratory (skin biopsy) | Bilateral in unilateral disease | - | Stable |

### Sensory phenotype clusters

<i class="fa-solid fa-chart-column"></i> 604 CRPS patients (mean age 51.9, SD 13.4 years; 436 female, 72%; disease duration 1.6, SD 2.9 years; type I n = 520, type II n = 84) underwent DFNS-protocol Quantitative Sensory Testing across 13 thermal and mechanical thresholds. Hypothesis-free clustering in a training set (n = 380) and validation set (n = 224) gave three reproducible sensory phenotypes ([PMID: 42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/)):

- **Gain of function**, pronounced cold and heat pain hypersensitivity: n = 382 (63%)
- **Loss of function**, loss of thermal and mechanical sensation: n = 200 (33%)
- A third smaller consistent group

> "The largest group showed pronounced hypersensitivity towards cold and heat pain (n=382), a second group showed loss of thermal and mechanical sensation (n=200)" ([PMID: 42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/))

The clusters do not sort by subtype. They map onto opposite peripheral states: nociceptor sensitization with neurogenic inflammation, and deafferentation after axonal loss. **For a knowledge base entry, phenotype frequency should be given per QST cluster as well as per subtype.**

### Small fibre pathology

Skin biopsy in unilateral CRPS-I (8 patients versus 8 matched healthy controls) found intraepidermal nerve fibre density reduced in **both** the affected and the contralateral limb relative to controls, with no affected-versus-contralateral difference; heat pain threshold was lower only in the affected limb ([PMID: 30299507](https://pubmed.ncbi.nlm.nih.gov/30299507/)). <i class="fa-solid fa-lightbulb"></i> Bilateral loss in clinically unilateral disease argues for a systemic or centrally driven trait layered on the local consequence of the index injury.

### Quality of life

Pain, disability and quality of life remain impaired at 1 year in the 35% who chronify ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)). Pain severity and autonomic dysfunction are **uncoupled**: no correlation was found between pain and autonomic dysfunction in the 145-patient cohort ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)), which indicates the vasomotor and nociceptive arms run on partially separate mechanisms. Per-phenotype EQ-5D or SF-36 decrements for CRPS type 2 specifically are not available.

{{figure:plot_3.png|caption=Figure 3. Left: forest plot of vitamin C prevention effect estimates. Two meta-analyses of the same three randomized trials (n = 890) reach opposite conclusions. Right: phenotype frequencies in 145 prospectively assessed CRPS patients, 23 of them type II. Autonomic signs and motor dysfunction are near-universal; type II makes up 15.9% of the cohort.}}

---

## 4. Genetic and molecular information

### Causal genes

<i class="fa-solid fa-circle-xmark"></i> **None.** No gene, no chromosomal abnormality and no structural variant causes CRPS type 2. The following fields are all **not applicable**: causal gene symbol, OMIM gene and phenotype number, pathogenic variant, ACMG/AMP variant classification, variant type, allele frequency in gnomAD, 1000 Genomes or TOPMed, somatic versus germline origin, and functional consequence (loss of function, gain of function, dominant negative).

### Modifier genes

The HLA alleles in section 2 function as susceptibility and phenotype modifiers. HLA-B62 and HLA-DR13 modify toward the fixed-dystonia phenotype. No modifier of pain severity, chronification or treatment response has been validated.

### Epigenetic information

<i class="fa-solid fa-dna"></i> The single CRPS epigenetic study compared DNA methylation between 9 post-amputation CRPS cases and 38 post-amputation non-CRPS neuropathic pain controls after military trauma ([PMID: 31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/)):

- 48 differentially methylated CpG sites at unadjusted P < 0.005
- *COL11A1* (HGNC:2186) top gene at Bonferroni-adjusted P < 0.05
- *HLA-DRB6* the second largest signal
- 41 of 48 sites **hypomethylated** in the CRPS group
- Gene Ontology biological process enrichment at FDR q < 0.15 was entirely immune-related: activation of immune response, immune system development, regulation of immune system processes, antigen processing and presentation
- Differentially methylated genes were more highly connected in human protein-protein networks than chance (P < 0.05), with validation in an independent DNA biobank linked to electronic health records

> "The second largest differential methylation was observed for the HLA-DRB6 gene, an immune-related gene linked previously to CRPS in a small gene expression study." ([PMID: 31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/))

> "For all but 7 of the significant CpG sites, the CRPS group was hypomethylated." ([PMID: 31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/))

Hypomethylation at 41 of 48 sites points to de-repression of immune genes after trauma. <i class="fa-solid fa-triangle-exclamation"></i> With 9 cases these are hypothesis-generating associations.

### Transcriptomic and other molecular layers

| Layer | Design | Result | PMID |
|---|---|---|---|
| Whole blood microarray (GSE47603) | 4 CRPS vs 5 controls | 257 DE genes (243 up, 14 down); HLA family genes most significantly DE; EP300, CREBBP, STAT3, STAT5A, ITGAM network hubs | [28713977](https://pubmed.ncbi.nlm.nih.gov/28713977/) |
| Whole blood profiling + qRT-PCR | 4 CRPS (2 type I, 2 type II) vs 5 controls; validation 24 vs 18 | 80 DE genes; HLA-A29.1, *MMP9*, *ANPEP*, *HDC*, *G-CSF3R*, *STAT3* confirmed; *MMP9* largest change, about 4.0-fold (P = 1.4 × 10⁻⁴) | [24244504](https://pubmed.ncbi.nlm.nih.gov/24244504/) |
| Skin and PBMC RNA-seq | 12 women with CRPS type I | Two subgroups: SG1 epidermal development and metabolic, more keratinocytes; SG2 inflammatory, immune and fibrotic, more fibroblasts, macrophages, endothelial cells. IL-1RA plasma protein higher in SG1 (FDR = 0.01); *IL1RN* log2 FC 1.10 in PBMC (P < 0.001) and 0.88 in affected skin (P = 0.006) | [40075262](https://pubmed.ncbi.nlm.nih.gov/40075262/) |
| miRNA | 41 CRPS vs 20 controls, whole blood | 18 differentially expressed miRNAs; one profile cluster contained 60% of patients and no controls | [22074333](https://pubmed.ncbi.nlm.nih.gov/22074333/) |
| Proteomics, metabolomics, lipidomics | - | <i class="fa-solid fa-circle-xmark"></i> No validated CRPS-specific biomarker | [28803495](https://pubmed.ncbi.nlm.nih.gov/28803495/) |
| Single-cell, spatial transcriptomics, CRISPR/RNAi screens | - | <i class="fa-solid fa-circle-xmark"></i> None performed in CRPS | - |

<i class="fa-solid fa-lightbulb"></i> **HLA is the one locus that recurs across four independent molecular layers and four technologies:** HLA-B62 and HLA-DQ8 at genotype level, HLA family genes as the top transcriptomic signal, HLA-A29.1 confirmed by qRT-PCR, and *HLA-DRB6* as the second largest methylation difference. That convergence supports antigen presentation as the upstream susceptibility step feeding the IL-6 and autoantibody arm of the mechanism. The SG1/SG2 transcriptomic split maps onto the two mechanistic branches described in section 6: a keratinocyte and neurogenic inflammation branch, and an immune and fibrotic branch.

{{figure:plot_4.png|caption=Figure 4. Left: operating characteristics of imaging tests in 158 consecutive distal radius fracture patients. Sensitivity is poor at week 2 and falls further by week 16; specificity is high. Right: convergence of the HLA signal across four independent molecular layers in CRPS, from genotype association through transcriptome and qRT-PCR to the post-amputation methylome.}}

**Suggested ontology terms.** GO:0002376 immune system process; GO:0002253 activation of immune response; GO:0019882 antigen processing and presentation; GO:0006306 DNA methylation. HGNC: *COL11A1* (HGNC:2186), *HLA-DRB6*, *HLA-A*, *MMP9* (HGNC:7176), *STAT3* (HGNC:11364), *IL1RN* (HGNC:6000), *ADRA1A* (HGNC:277), *ADRA1B* (HGNC:278), *ADRA1D* (HGNC:280), *MME* (HGNC:7154, excluded).

---

## 5. Environmental information

**Environmental factors.** Mechanical trauma to a peripheral nerve is the sole established environmental cause: missile and gunshot injury, fracture, surgical injury and crush. No toxin, radiation exposure, pollutant or occupational chemical exposure has been implicated. The Comparative Toxicogenomics Database holds no chemical-disease association for causalgia with supporting primary evidence.

**Lifestyle factors.** Smoking was associated with CRPS type 1 after conservatively treated distal radius fracture in an exploratory multivariable model (OR 47.85, 95% CI 1.18-1934.80, P = 0.040), with the extreme confidence interval reflecting a 68-patient derivation cohort with no validation ([PMID: 43031316](https://pubmed.ncbi.nlm.nih.gov/43031316/)). <i class="fa-solid fa-triangle-exclamation"></i> This estimate should not be used quantitatively. No reliable association with diet, alcohol or exercise has been established.

**Infectious agents.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. No bacterium, virus, fungus or parasite causes or triggers CRPS type 2. A Danish population-based self-controlled case series of 1,375,737 females found no association between quadrivalent HPV vaccination and CRPS (rate ratio 1.31, 95% CI 0.91-1.90 for CRPS alone; 0.99, 95% CI 0.74-1.32 for the composite autonomic dysfunction outcome) ([PMID: 32878745](https://pubmed.ncbi.nlm.nih.gov/32878745/)).

---

## 6. Mechanism and pathophysiology

### The ordered causal chain

Each step names what it causes next. Evidence level is flagged as **Demonstrated** (interventional evidence in a model or human), **Association** (observed correlation in humans) or **Inferred** (reasoned from adjacent steps, not directly tested).

1. **Partial injury to a named peripheral nerve** (missile, fracture, surgical or crush trauma) leads to axonal damage with incomplete denervation of the limb. *Demonstrated.* Human clinical: antecedent event in 100% of population-based cases ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)). Model organism: sciatic chronic constriction injury produces durable allodynia whereas exaggerated soft tissue trauma does not ([PMID: 16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/)).

2. **Axon damage** causes release of substance P and CGRP from damaged and neighbouring afferent terminals, producing neurogenic inflammation with plasma extravasation, vasodilatation and oedema. *Demonstrated.* Model organism: spontaneous and intravenous substance P-evoked extravasation responses are increased ipsilateral to fracture, with NK1 receptor expression up in hindpaw keratinocytes and endothelial cells ([PMID: 19464118](https://pubmed.ncbi.nlm.nih.gov/19464118/)). Human clinical: IL-6 and TNF-α are significantly elevated in blister fluid from the involved extremity versus the uninvolved extremity in CRPS 1 ([PMID: 11930962](https://pubmed.ncbi.nlm.nih.gov/11930962/)).

   **The chain branches three ways at this point.**

3. **Branch 3a, immune.** Local IL-6 rise and release of self-antigens exposed by tissue damage (keratin 16 from keratinocytes, histone 3.2, GFAP, NMDAR2B) lead to a germinal centre response in the draining regional lymph node. *Demonstrated.* Model organism: IL-6 knockout and B-cell-deficient muMT mice fail to develop post-fracture nociceptive sensitization, and functional IL-6 signalling is required for sensitization, vascular changes and IgM immune complex deposition ([PMID: 33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/)). JAK-STAT inhibition with tofacitinib reduces lymph node hypertrophy and germinal centre formation ([PMID: 42444784](https://pubmed.ncbi.nlm.nih.gov/42444784/)).

4. **Branch 3b, sympathetic.** Partial denervation lowers limb norepinephrine content, which causes denervation supersensitivity. *Demonstrated.* Human clinical: "The norepinephrine level is lower in the CRPS-affected than contralateral limb, but sympathetic sprouting and up-regulation of alpha-adrenoceptors may result in an adrenergic supersensitivity" ([PMID: 24411269](https://pubmed.ncbi.nlm.nih.gov/24411269/)).

5. **Branch 3c, keratinocyte.** Neuropeptide signalling at upregulated epidermal NK1 receptors causes keratinocyte proliferation and release of TNF-α and IL-6 into the dermis. *Association* in humans, *Demonstrated* in the rodent fracture model ([PMID: 19464118](https://pubmed.ncbi.nlm.nih.gov/19464118/), [PMID: 11930962](https://pubmed.ncbi.nlm.nih.gov/11930962/)).

6. **Branch 3a continues:** the germinal centre response leads to B cell class switching and secretion of autoreactive **pronociceptive IgM**, which deposits as immune complexes in injured-limb skin and sensitizes nociceptors. *Demonstrated.* Passive transfer of serum from wild-type but not IL-6 knockout fracture mice into muMT fracture mice produces allodynia and postural unweighting, and anti-IL-6 neutralizing antibody is therapeutic ([PMID: 33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/)). Passive transfer of patient IgG or IgM into rodents reproduces CRPS-like signs ([PMID: 34902604](https://pubmed.ncbi.nlm.nih.gov/34902604/)).

7. **Branch 3b continues:** denervation supersensitivity leads to upregulation of α1-adrenoceptors (*ADRA1A*, *ADRA1B*, *ADRA1D*) on surviving cutaneous nociceptor terminals and on keratinocytes, so circulating and locally released norepinephrine directly excites nociceptors (sympathetic-afferent coupling). *Demonstrated.* Model organism: "Seven days after surgery, α1-adrenoceptor expression was upregulated in the epidermis and on dermal nerve fibers in plantar skin ipsilateral to the injury but not around blood vessels" ([PMID: 24212069](https://pubmed.ncbi.nlm.nih.gov/24212069/)). Human clinical: receptors expressed more strongly in dermal nerve bundles and epidermis bilaterally (P < 0.05), with staining intensity in affected epidermis correlated with pain intensity (P < 0.05) ([PMID: 25220453](https://pubmed.ncbi.nlm.nih.gov/25220453/)).

8. **All three branches converge** on peripheral and central sensitization: increased excitatory amino acid release in the dorsal horn, dorsal horn glial activation, and a phenotypic switch in which large myelinated afferents ectopically express substance P. *Inferred convergence*, with each component demonstrated separately. Dorsal horn synaptosomal aspartate and glutamate rise 44-46% versus controls in CCI rats (P < 0.016) ([PMID: 11959412](https://pubmed.ncbi.nlm.nih.gov/11959412/)); preprotachykinin mRNA is induced in large A-type neurons undergoing degenerative changes ([PMID: 7816489](https://pubmed.ncbi.nlm.nih.gov/7816489/)).

9. **Sensitization produces the clinical syndrome:** pain at rest 77%, hyperalgesia 94%, autonomic signs 98%, motor dysfunction 97% ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)). *Demonstrated.*

10. **Chronification branch point:** 35% of early-CRPS patients still meet Budapest criteria at 1 year, with persistent pain, disability and impaired quality of life. Baseline disability, psychosocial severity, social support, body mass index and allodynia predict long-term outcome. *Association* ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)).

```dot
digraph crps2 {
  rankdir=LR;
  node [shape=box, style=rounded, fontsize=10];

  "Peripheral nerve\ninjury" -> "Axonal damage,\nincomplete denervation";
  "Axonal damage,\nincomplete denervation" -> "Substance P + CGRP\nrelease";
  "Substance P + CGRP\nrelease" -> "Neurogenic\ninflammation";

  "Neurogenic\ninflammation" -> "IL-6 rise,\nself-antigen release";
  "Neurogenic\ninflammation" -> "Lower limb\nnorepinephrine";
  "Neurogenic\ninflammation" -> "Keratinocyte TNF-a\nand IL-6 release";

  "IL-6 rise,\nself-antigen release" -> "Lymph node\ngerminal centre";
  "Lymph node\ngerminal centre" -> "Pronociceptive IgM,\nskin immune complexes";

  "Lower limb\nnorepinephrine" -> "Denervation\nsupersensitivity";
  "Denervation\nsupersensitivity" -> "alpha-1 adrenoceptor\nupregulation";
  "alpha-1 adrenoceptor\nupregulation" -> "Sympathetic-afferent\ncoupling";

  "Keratinocyte TNF-a\nand IL-6 release" -> "Oedema, sweating,\nIENFD fall" [style=dashed];

  "Pronociceptive IgM,\nskin immune complexes" -> "Peripheral and central\nsensitization";
  "Sympathetic-afferent\ncoupling" -> "Peripheral and central\nsensitization";
  "Oedema, sweating,\nIENFD fall" -> "Peripheral and central\nsensitization" [style=dashed];

  "Peripheral and central\nsensitization" -> "Pain 77%, hyperalgesia 94%,\nautonomic 98%, motor 97%";
  "Pain 77%, hyperalgesia 94%,\nautonomic 98%, motor 97%" -> "Chronification\n35% at 1 year" [style=dashed];

  "HLA-B62 / HLA-DQ8\nsusceptibility" -> "Lymph node\ngerminal centre" [style=dashed];
}
```

{{figure:plot_5.png|caption=Figure 5. The ordered causal chain for CRPS type II, from the nerve lesion to clinical manifestation, with the three branch points and an evidence level assigned to each step. Every step derives from CRPS cohorts that mix type I and type II; no step has been tested in a type II-only population.}}

### What is upstream and what is downstream

| Position | Element | Druggable |
|---|---|---|
| Initiating | Peripheral nerve lesion | No (already occurred) |
| Upstream | HLA class II antigen presentation | No |
| Upstream | IL-6 signalling | <i class="fa-solid fa-pills"></i> Yes (anti-IL-6, demonstrated in model) |
| Upstream | JAK-STAT | <i class="fa-solid fa-pills"></i> Yes (tofacitinib, demonstrated in model) |
| Midstream | Germinal centre B cell response | <i class="fa-solid fa-pills"></i> Yes (IVIG, weak human evidence) |
| Midstream | α1-adrenoceptor upregulation | <i class="fa-solid fa-pills"></i> Partially (sympathetic block, no RCT support) |
| Downstream | IgM immune complex deposition | Effector, not a target |
| Downstream | Dorsal horn sensitization | <i class="fa-solid fa-pills"></i> Yes (ketamine, memantine) |
| Downstream | Osteoclastic bone resorption | <i class="fa-solid fa-pills"></i> Yes (bisphosphonates, largest RCT effect) |

### Human autoantibody serology: a specificity limit

<i class="fa-solid fa-scale-balanced"></i> Human cross-sectional serology is weaker than the animal interventional data. M2 receptor autoantibodies were higher in CRPS (n = 22) and in other chronic pain (n = 25) than in healthy controls (n = 23), mean difference 0.37 (95% CI 0.22-0.51), and no autoantibody discriminated CRPS from other chronic pain ([PMID: 42072485](https://pubmed.ncbi.nlm.nih.gov/42072485/)):

> "No meaningful differences were observed between CRPS and other chronic pain for any receptor."

The autoantibody signature is shared across chronic pain conditions. It is mechanistically informative and diagnostically useless.

### Suggested ontology terms for mechanism

**GO biological process:** GO:0007268 chemical synaptic transmission; GO:0019233 sensory perception of pain; GO:0071875 adrenergic receptor signaling pathway; GO:0002253 activation of immune response; GO:0019882 antigen processing and presentation; GO:0006954 inflammatory response.
**GO molecular function:** GO:0004937 alpha1-adrenergic receptor activity.
**CL cell types:** CL:0000101 sensory neuron; CL:0000198 nociceptor; CL:0000312 keratinocyte; CL:0000236 B cell; CL:0000129 microglial cell; CL:0000127 astrocyte; CL:0000057 fibroblast; CL:0000235 macrophage; CL:0000115 endothelial cell.
**CHEBI:** CHEBI:33569 noradrenaline; CHEBI:29073 L-ascorbic acid.

---

## 7. Anatomical structures affected

### Organ level

**Primary:** the injured limb, most often an upper extremity. Upper limb is affected twice as often as lower limb ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)). The primary organ is the peripheral nervous system (UBERON:0000010), specifically the injured peripheral nerve trunk (UBERON:0001021).

**Secondary:** skin of the limb (UBERON:0002097), subcutaneous tissue, skeletal muscle (UBERON:0001134), bone of the affected segment (UBERON:0001474), joints (UBERON:0000982), cutaneous vasculature and sweat glands (UBERON:0001820).

**Central involvement:** dorsal root ganglion (UBERON:0000044), spinal cord dorsal horn (UBERON:0002260), with disputed involvement of primary somatosensory cortex (UBERON:0008933; see the refuted hypothesis in section 11).

**Body systems:** nervous (peripheral, autonomic, central), integumentary, musculoskeletal, immune.

### Tissue and cell level

| Tissue | Cell population | CL term | Change |
|---|---|---|---|
| Epidermis | Keratinocyte | CL:0000312 | NK1 and α1-adrenoceptor upregulation; proliferation; TNF-α and IL-6 release |
| Dermis | Nociceptor terminal | CL:0000198 | α1-adrenoceptor upregulation; density reduced (IENFD) |
| Peripheral nerve | Sensory neuron | CL:0000101 | Axonal degeneration; ectopic substance P in large A-type neurons |
| Regional lymph node | B cell | CL:0000236 | Germinal centre formation; autoreactive IgM secretion |
| Dermis | Fibroblast, macrophage, endothelial cell | CL:0000057, CL:0000235, CL:0000115 | Increased abundance in the SG2 transcriptomic subgroup |
| Spinal dorsal horn | Microglial cell, astrocyte | CL:0000129, CL:0000127 | Glial activation; C5a receptor upregulation in neurons |

### Subcellular level

GO:0005886 plasma membrane (α1-adrenoceptor and NK1 receptor localization); GO:0045202 synapse and GO:0008021 synaptic vesicle (dorsal horn excitatory amino acid release); GO:0005634 nucleus (DNA methylation changes); GO:0005576 extracellular region (IgM immune complex deposition, cytokine release). No mitochondrial, lysosomal or ER compartment defect has been described.

### Localization and lateralization

Clinically **unilateral**, in the limb containing the index nerve lesion, with distribution typically exceeding the territory of the injured nerve. Two laboratory measures are **bilateral** in clinically unilateral disease: intraepidermal nerve fibre density ([PMID: 30299507](https://pubmed.ncbi.nlm.nih.gov/30299507/)) and α1-adrenoceptor expression ([PMID: 25220453](https://pubmed.ncbi.nlm.nih.gov/25220453/)). <i class="fa-solid fa-lightbulb"></i> Contralateral involvement in two independent measures is the strongest argument for a systemic component layered on the local lesion.

---

## 8. Temporal development

**Age of onset.** Adult-onset. Median onset age 46 years in the Olmsted County population study ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)); mean 50.4 years in a 145-patient prospective cohort ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)); mean 51.9 years (SD 13.4) in the 604-patient QST cohort ([PMID: 42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/)). Paediatric cases occur, with a female predominance of 81.4% across 183 reported cases aged 7-18 and trauma identified in 83.06%, and no validated paediatric diagnostic criteria exist ([PMID: 39697856](https://pubmed.ncbi.nlm.nih.gov/39697856/), [PMID: 40379330](https://pubmed.ncbi.nlm.nih.gov/40379330/)).

**Onset pattern.** Acute to subacute, within days to weeks of the nerve injury. Onset is tied to the trauma.

**Stages.** The temperature profile is a stage marker: "Skin temperature was warmer in acute and colder in chronic stages (P<0.001)" and oedema was more frequent in acute stages (P < 0.001) ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)). <i class="fa-solid fa-triangle-exclamation"></i> This marks stage, not subtype, and biopsychosocial latent classes outperformed temperature-based (warm/cold) classification for prognosis ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)).

**Course and duration.** Bimodal. Roughly two-thirds remit from criteria-level disease within a year; the remaining third chronify into lifelong disease. 74% of Olmsted County cases underwent resolution, often spontaneously ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)); 35% still met Budapest criteria at 1 year in a prospective study of 113 early-CRPS patients ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)).

**Remission.** Predominantly spontaneous. Treatment-induced remission is poorly documented because trials measure pain reduction rather than criteria resolution.

**Critical periods.** <i class="fa-solid fa-clock"></i> Two windows matter. Vitamin C prophylaxis must begin on the day of injury and continue 50 days ([PMID: 28274883](https://pubmed.ncbi.nlm.nih.gov/28274883/)). Bisphosphonates are the treatment of choice in **early** stages of CRPS 1 ([PMID: 25234478](https://pubmed.ncbi.nlm.nih.gov/25234478/)), so the first year is the point of therapeutic leverage. Imaging sensitivity falls over the same window (section 10), so the diagnostic signal fades exactly when intervention is most useful.

---

## 9. Inheritance and population

### Epidemiology

| Measure | Value | Population | PMID |
|---|---|---|---|
| Incidence (CRPS I) | 5.46 per 100,000 person-years | Olmsted County, USA | [12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/) |
| Period prevalence | 20.57 per 100,000 | Olmsted County, USA | [12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/) |
| Incidence (overall CRPS) | 5.5 per 100,000 per year | USA population study | [34057076](https://pubmed.ncbi.nlm.nih.gov/34057076/) |
| Incidence | 1.3 per 100,000 per year | Icelandic national register | [34057076](https://pubmed.ncbi.nlm.nih.gov/34057076/) |
| Incidence (CRPS I) | 20.5 → 6.5 per 100,000 per year, IRR 0.91, P < 0.001 | Korea 2013-2022, whole population | [41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/) |
| Prevalence (CRPS I) | 30.6 → 16.8 per 100,000, PR 0.93, P < 0.001 | Korea 2013-2022 | [41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/) |
| **Incidence (CRPS II)** | **No significant change over the decade** | **Korea 2013-2022** | [41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/) |
| 1-year incidence proportion after distal radius fracture | 0.20% (493/247,128); 0.31% after surgery vs 0.17% without; 0.21% women vs 0.16% men; falling 0.24% → 0.14% after 2010 | Danish National Patient Register 1998-2017 | [41718642](https://pubmed.ncbi.nlm.nih.gov/41718642/) |
| 1-year CRPS-1 after surgical distal radius fracture | 0.64% | Korea, 172,194 operations | [30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/) |

> "CRPS type I demonstrated significant annual declines in incidence (20.5 to 6.5; IRR = 0.91, p < 0.001) and prevalence (30.6 to 16.8; PR = 0.93, p < 0.001), whereas type II showed no significant changes." ([PMID: 41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/))

<i class="fa-solid fa-lightbulb"></i> The divergence between falling type I rates and flat type II rates fits the interpretation that type I diagnosis is sensitive to changing clinical thresholds and criteria stringency, while type II, anchored to an objectively documented nerve lesion, has a stable case definition. The incidence range of 1.3 to 26 per 100,000 per year across countries reflects case definition and register coding.

**Subtype share.** Type II is the minority in every series reporting it: 84/604 (13.9%) in the DFNS QST cohort ([PMID: 42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/)) and 23/145 (15.9%) in prospective German phenotyping ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)).

### Genetic etiology fields

<i class="fa-solid fa-circle-xmark"></i> All of the following are **not applicable** because no causal gene exists: inheritance pattern (not autosomal dominant, autosomal recessive, X-linked, mitochondrial or monogenic in any form), penetrance, expressivity, genetic anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency and geographic distribution of specific variants. If a pattern must be recorded, "multifactorial susceptibility with an obligate environmental trigger" is accurate: the trauma is necessary, and the HLA alleles modify risk by a factor of 1.6 to 2.1.

### Population demographics

**Sex ratio.** Female predominance, 4:1 female to male ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)); 72% female in the 604-patient cohort; 81.4% female among 183 paediatric cases. Female sex is an independent risk factor after surgical distal radius fracture ([PMID: 30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/)).

**Age distribution.** Peak onset in the fifth decade. Highest post-fracture incidence proportion in those aged 30-65 ([PMID: 41718642](https://pubmed.ncbi.nlm.nih.gov/41718642/)). Korean data showed stable or modestly increasing type I rates in patients aged 80 and over against a falling overall trend ([PMID: 41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/)).

**Ethnic and geographic distribution.** No ethnic group has an established excess. The HLA associations were reported in Caucasian (Dutch and German) cohorts; whether HLA-B62 and HLA-DQ8 carry the same risk in other ancestries is untested. There are no endemic areas. Geographic variation in reported incidence tracks diagnostic coding practice.

---

## 10. Diagnostics

### The two-step diagnostic logic

1. Apply the **Budapest clinical criteria** to establish CRPS.
2. Use **nerve conduction studies and EMG** to demonstrate the nerve lesion that makes it type II.

> "electrophysiological examinations can prove a nerve lesion and differentiate between CRPS type I and II" ([PMID: 22833066](https://pubmed.ncbi.nlm.nih.gov/22833066/))

> "A gold standard in diagnosing CRPS has not been found yet, diagnostics are based on the patients medical history and correlating clinical signs." ([PMID: 22833066](https://pubmed.ncbi.nlm.nih.gov/22833066/))

**Electrodiagnosis is the only test that separates type II from type I.** NCIT:C49265 nerve conduction study; NCIT:C38052 electromyography.

### Imaging and ancillary test performance

Prospective blinded comparison in 158 consecutive distal radius fracture patients followed 16 weeks, with bilateral thermography, plain hand radiographs, three-phase bone scan (TPBS) and contrast-enhanced MRI at weeks 2, 8 and 16. 18 patients (11%) developed clinical CRPS I and 13 (8%) were borderline ([PMID: 17515744](https://pubmed.ncbi.nlm.nih.gov/17515744/)).

| Test | Sensitivity wk 2 | Sensitivity wk 16 | Specificity wk 8 | Specificity wk 16 | NCIT |
|---|---|---|---|---|---|
| Thermography | 45% | 29% | - | - | NCIT:C17230 |
| Three-phase bone scan | 19% | 14% | 96% | 100% | NCIT:C17007 |
| Contrast MRI | 43% | 13% | 78% | 98% | NCIT:C16818 |
| Bilateral radiographs | 36% | - | 94% | - | - |

> "The sensitivity of all diagnostic procedures used was poor and decreased between the first and the last examinations (thermography: 45% to 29%; TPBS: 19% to 14%; MRI: 43% to 13%; bilateral radiographs: 36%)." ([PMID: 17515744](https://pubmed.ncbi.nlm.nih.gov/17515744/))

> "In contrast a high specificity was observed in the TPBS and MRI at the eighth and sixteenth-week examinations (TPBS: 96%, 100%; MRI: 78%, 98%)" ([PMID: 17515744](https://pubmed.ncbi.nlm.nih.gov/17515744/))

<i class="fa-solid fa-microscope"></i> **Imaging rules in and cannot rule out.** A positive three-phase bone scan or MRI raises confidence materially; a negative result excludes nothing. Sensitivity falls as the disease moves past the acute inflammatory phase, which is the opposite of what a confirmatory test should do. Independent confirmation: in 17 patients with confirmed reflex sympathetic dystrophy, "In 10 of these, findings on MR images were completely normal" ([PMID: 1898542](https://pubmed.ncbi.nlm.nih.gov/1898542/)). An earlier 17-patient series reported soft tissue sensitivity 1.0 with specificity 0.67-0.71 and bone signal sensitivity 0.5 with specificity 0.87-0.93, both correlating with disease duration ([PMID: 1771916](https://pubmed.ncbi.nlm.nih.gov/1771916/)). In a later diagnostic study of 41 patients, infrared thermography gave ROC AUC 0.718 (95% CI 0.569-0.866, P = 0.003) while QSART and bone scintigraphy were not significant ([PMID: 40110207](https://pubmed.ncbi.nlm.nih.gov/40110207/)).

### Laboratory tests and biomarkers

<i class="fa-solid fa-circle-xmark"></i> **No diagnostic laboratory test or biomarker exists.** "Biomarkers are lacking, but several inflammatory substances have been associated with the pathophysiology" ([PMID: 28803495](https://pubmed.ncbi.nlm.nih.gov/28803495/)). Autonomic receptor autoantibodies do not discriminate CRPS from other chronic pain ([PMID: 42072485](https://pubmed.ncbi.nlm.nih.gov/42072485/)). LOINC and SNOMED CT entries exist for the procedures and for no CRPS-specific analyte.

### Genetic testing

<i class="fa-solid fa-circle-xmark"></i> **Not applicable in every modality.** Whole genome sequencing, whole exome sequencing, gene panels, single gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no role, because no causal gene exists. HLA typing is a research tool with an odds ratio under 2.1 and has no diagnostic utility.

### Omics-based diagnostics

RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy are research-stage only. The miRNA profile that clustered 60% of patients with no controls ([PMID: 22074333](https://pubmed.ncbi.nlm.nih.gov/22074333/)) and the *MMP9* 4.0-fold elevation ([PMID: 24244504](https://pubmed.ncbi.nlm.nih.gov/24244504/)) are the closest candidates, and neither has been validated prospectively.

### Differential diagnosis

Untreated nerve entrapment or compression, deep vein thrombosis, cellulitis and other infection, inflammatory arthritis, erythromelalgia, vascular insufficiency, compartment syndrome, small fibre neuropathy, and factitious disorder. Distinguishing features: CRPS pain is disproportionate to the inciting event, spreads beyond the territory of the injured nerve, and comes with obligate autonomic and motor signs.

### Screening

<i class="fa-solid fa-circle-xmark"></i> No screening programme exists or is appropriate. Newborn screening, carrier screening, cascade screening, preimplantation genetic diagnosis and prenatal testing are all not applicable.

---

## 11. Outcome and prognosis

**Survival and mortality.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. CRPS type 2 is not a fatal disease. There is no established disease-specific mortality, no reduction in life expectancy and no 5-year or 10-year survival statistic. SEER and GBD hold no CRPS-specific mortality data.

**Recovery.** 74% of population-based CRPS I cases underwent resolution, often spontaneously ([PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)). The complementary figure from prospective follow-up of early CRPS: "Despite some improvement, 35% of the participants still met Budapest criteria at 1 year, with persistent pain, disability, and impaired quality of life" ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)).

**Prognostic factors.** <i class="fa-solid fa-lightbulb"></i> The predictors that work are psychosocial and functional. Baseline disability, psychosocial severity, social support, body mass index and allodynia predicted 1-year outcome, and biopsychosocial latent classes outperformed the temperature-based warm/cold classification ([PMID: 41065599](https://pubmed.ncbi.nlm.nih.gov/41065599/)). In a retrospective analysis of 42 patients treated with intravenous regional sympathetic blockade, moderate or poor outcome was associated with age under 60 (OR 4.00, 95% CI 1.04-15.26), male sex (OR 2.93, 95% CI 0.71-12.11) and therapy duration over 2 weeks (OR 3.27, 95% CI 0.86-12.36) ([PMID: 14513337](https://pubmed.ncbi.nlm.nih.gov/14513337/)). <i class="fa-solid fa-triangle-exclamation"></i> Only the age association crosses significance and the confidence intervals are wide.

**Prognostic biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None validated.

**Complications.** Fixed dystonia, contracture, limb disuse and osteoporosis of the affected segment, spread to other limbs in the multifocal dystonic subtype, and secondary psychological morbidity.

### A refuted mechanistic hypothesis

<i class="fa-solid fa-circle-xmark"></i> **The claim that S1 somatotopic shrinkage maintains CRPS pain is not supported.** It appears in many reviews as established pathophysiology and should not be entered as a confirmed step in a knowledge base.

High-resolution fMRI mapping of S1 digit somatotopy in unilateral CRPS found no abnormality:

> "The cortical area, location, and geometry of the S1 representation of the CRPS hand were largely comparable with those of both the unaffected hand and healthy controls." ([PMID: 31570533](https://pubmed.ncbi.nlm.nih.gov/31570533/))

The widely cited interhemispheric asymmetry comes from the wrong side. In 17 upper-limb CRPS patients versus 16 controls, the D1-D5 distance was smaller for the affected than the healthy hand (t(11) = 2.02, P = 0.03), the affected hand did not differ from either hand in controls, and the healthy hand of patients was larger than controls' hands:

> "CRPS seems to be associated with an enlarged representation of the healthy hand, not a smaller representation of the affected hand." ([PMID: 25256887](https://pubmed.ncbi.nlm.nih.gov/25256887/))

A systematic review of 15 studies found no difference in S1 activation, disinhibition or latency of peripherally evoked responses, and rated the evidence poorly:

> "The risk of bias was high across studies, mainly from unclear sampling methods and unblinded analysis of outcomes." ([PMID: 23726046](https://pubmed.ncbi.nlm.nih.gov/23726046/))

The asymmetry is consistent with compensatory overuse of the healthy limb. This removes the mechanistic rationale originally given for sensory discrimination training and mirror therapy, which may still work by other routes.

---

## 12. Treatment

### The governing negative result

<i class="fa-solid fa-circle-xmark"></i> **No randomized controlled drug trial has been conducted exclusively in CRPS type 2.** A meta-analysis of 20 placebo- or active-controlled RCTs (818 adults, median follow-up 26 weeks) was restricted **by design** to CRPS-I ([PMID: 35104332](https://pubmed.ncbi.nlm.nih.gov/35104332/)). Treatment of CRPS II is extrapolated from CRPS I trials and from general neuropathic pain practice: "the results of published trials do support the use of anticonvulsants and/or tricyclic antidepressants as first-line pharmacotherapy in these three neuropathic pain syndromes" ([PMID: 14996229](https://pubmed.ncbi.nlm.nih.gov/14996229/)).

### Pharmacotherapy

| Class | Evidence | Effect | NCIT |
|---|---|---|---|
| Bisphosphonates (incl. neridronate) | 7 RCTs in meta-analysis, CRPS-I only | WMD -23.8 VAS points (95% CI -28.0 to -19.6, I² = 36.4%) | NCIT:C1443 |
| Corticosteroids, short oral course | 2 RCTs; supported by a 35-RCT systematic review | Supported in early CRPS | NCIT:C1537 |
| Ketamine | 2 RCTs; emerging, unconfirmed | NMDA antagonism | NCIT:C61750 |
| Memantine | Emerging, unconfirmed | NMDA antagonism | - |
| IVIG | 1 RCT; emerging, unconfirmed | - | NCIT:C584 |
| Calcitonin | Network meta-analysis: best short-term agent in chronic stages | - | - |
| Anticonvulsants, TCAs | Extrapolated from neuropathic pain | First-line by extrapolation | - |
| DMSO 50% cream, N-acetylcysteine | Low-level evidence, free radical scavenging | - | - |
| NSAIDs | <i class="fa-solid fa-circle-xmark"></i> No significant improvement | - | - |

> "Treatment with bisphosphonates showed a significant reduction in the values of the VAS/NRS pain scale compared with placebo or reference therapy (random effects weighted mean difference [WMD]: -23.8, 95% CI: -28.0 to -19.6; I2 = 36.4%)." ([PMID: 35104332](https://pubmed.ncbi.nlm.nih.gov/35104332/))

> "Bisphosphonates appear to be the treatment of choice in early stages of CRPS 1." ([PMID: 25234478](https://pubmed.ncbi.nlm.nih.gov/25234478/))

> "Published trials continue to support the use of bisphosphonates and short courses of oral steroids in the setting of CRPS." ([PMID: 29492826](https://pubmed.ncbi.nlm.nih.gov/29492826/))

The bisphosphonate effect of -23.8 VAS points is roughly 2.4 points on a 0-10 scale, above the 2-point minimal clinically important difference, and is the largest and most consistent pharmacological signal in CRPS. <i class="fa-solid fa-triangle-exclamation"></i> Its target is **bone turnover**, which fits the osteoclastic resorption component of the disease and not a neural target. Bisphosphonate trials enrolled early CRPS-I with bone marrow changes, so generalizing them to a chronic post-nerve-injury type II patient is unsupported.

**Pharmacogenomics.** <i class="fa-solid fa-circle-xmark"></i> No CPIC guideline, no PharmGKB CRPS entry, no FDA pharmacogenomic biomarker applies. Genotype-guided treatment is not possible.

### Neuromodulation: the one subtype-stratified result

<i class="fa-solid fa-circle-check"></i> ACCURATE (NCT01923285) randomized 152 subjects with chronic lower extremity pain from CRPS type I or II to dorsal root ganglion (DRG) stimulation versus tonic spinal cord stimulation (SCS). In the modified intention-to-treat analysis of trial completers (DRG n = 73, SCS n = 72) ([PMID: 31494275](https://pubmed.ncbi.nlm.nih.gov/31494275/)):

- DRG: no significant difference in percentage pain relief at any time point from 1 to 12 months, range **69.3% to 73.9%**
- SCS: pain relief at 9 months (58.3%) and 12 months (57.9%) significantly lower than at 1 month (66.9%); responder rate fell from 68.1% to 61.1%

> "DRG stimulation resulted in more stable pain relief through 12-months, while tonic SCS demonstrated therapy habituation at 9- and 12-months." ([PMID: 31494275](https://pubmed.ncbi.nlm.nih.gov/31494275/))

> "After stratifying by diagnosis, it was found that only the CRPS-I population had diminishing pain relief with SCS." ([PMID: 31494275](https://pubmed.ncbi.nlm.nih.gov/31494275/))

<i class="fa-solid fa-lightbulb"></i> **This is the only CRPS intervention result stratified by subtype, and it separates them.** SCS pain relief declines over the first year in type I and holds in type II. A testable mechanistic reading: in type II the pain generator is a defined injured afferent population whose somata sit in one or two DRGs, so segmental targeting keeps engaging the same substrate, while in type I the generator is distributed and the system adapts.

A paresthesia sub-analysis (n = 75) shows DRG analgesia is not gate-control masking: "The percent of painful areas covered by paresthesia was significantly lower for DRG subjects than for SCS subjects (13% vs. 28% of the painful regions, p < 0.05)" ([PMID: 30624003](https://pubmed.ncbi.nlm.nih.gov/30624003/)), with unrequired paresthesia over 20% of painful body surface area for DRG versus 210% for SCS (p < 0.01). NCIT:C159742 spinal cord stimulation.

{{figure:plot_2.png|caption=Figure 2. Left: ACCURATE trial percentage pain relief over 12 months. DRG stimulation holds 69.3 to 73.9% relief with no significant change, while tonic spinal cord stimulation falls from 66.9% at 1 month to 57.9% at 12 months, with the habituation confined to CRPS type I on stratified analysis. Right: pooled pharmacological effect sizes in CRPS-I, with bisphosphonates the only class showing a large consistent benefit.}}

### Advanced therapeutics

<i class="fa-solid fa-circle-xmark"></i> **Gene therapy, cell therapy, RNA-based therapy and genotype-targeted therapy are all not applicable**, because there is no molecular target of genetic origin. Immunotherapy has a rational basis from the autoantibody mechanism: IVIG has been tested in 1 RCT with unconfirmed results. Anti-IL-6 antibody and the JAK inhibitor tofacitinib are supported by rodent interventional data ([PMID: 33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/), [PMID: 42444784](https://pubmed.ncbi.nlm.nih.gov/42444784/)) and have not entered CRPS trials.

### Surgical and interventional

Sympathetic blockade and sympathectomy have a mechanistic rationale in the α1-adrenoceptor upregulation described in section 6, and a historical record: in a 48-case causalgia series, "Sympathetic block followed by sympathectomy abolished the pain in 11 of the first 14 patients in the series", and causalgia "was cured by correcting the lesion of the nerve and of the adjacent axial artery in the subsequent 32 patients" ([PMID: 19927072](https://pubmed.ncbi.nlm.nih.gov/19927072/)). <i class="fa-solid fa-scale-balanced"></i> The modern literature on sympathetic blocks and sympathectomy "lacks evidence of efficacy" ([PMID: 27134629](https://pubmed.ncbi.nlm.nih.gov/27134629/)). The 48-case series is uncontrolled, and its authors used it to challenge the type I / type II distinction itself. <i class="fa-solid fa-lightbulb"></i> Surgical correction of the nerve lesion is the one intervention specific to type II by construction, and it has never been tested against a control.

### Supportive, rehabilitative and experimental

Physical therapy was associated with significantly less pain (P < 0.04) in the 145-patient cohort ([PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)). Early mobilization and structured rehabilitation were associated with improved functional outcomes and lower reported CRPS incidence after distal radius fracture ([PMID: 42438652](https://pubmed.ncbi.nlm.nih.gov/42438652/)). Emerging but unconfirmed interventions include epidural clonidine, intrathecal clonidine, baclofen and adenosine, aerobic exercise, mirror therapy and virtual body swapping ([PMID: 29492826](https://pubmed.ncbi.nlm.nih.gov/29492826/)).

### Treatment strategy

Multimodal care: early physiotherapy with pharmacotherapy, bisphosphonates or a short oral steroid course in early disease, neuropathic pain agents (anticonvulsants, TCAs) throughout, and DRG stimulation for refractory lower-limb disease. Personalized medicine approaches are not available for this disease.

---

## 13. Prevention

### Primary prevention

<i class="fa-solid fa-scale-balanced"></i> **Vitamin C 500 mg daily for 50 days after limb fracture is the only tested primary prevention, and two meta-analyses of the same three trials disagree.**

| Analysis | Trials | n | Estimate | I² | PMID |
|---|---|---|---|---|---|
| Aïm 2017 | 3 RCTs | 890 | RR 0.54 (95% CI 0.33-0.91), P = 0.02 | 65% | [28274883](https://pubmed.ncbi.nlm.nih.gov/28274883/) |
| Evaniew 2015 | Same 3 RCTs | 890 | RR 0.45 (95% CI 0.18-1.13) | 70% | [26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/) |
| Bier block RCT (IV regional) | 1 RCT | 74 | CRPS 22.9% vs 45.5%, P = 0.04; OR 0.26 (95% CI 0.08-0.85), P = 0.027 | - | [33119790](https://pubmed.ncbi.nlm.nih.gov/33119790/) |
| Foot and ankle before-after | Quasi-experimental | 420 | 18/185 (9.6%) without vs 4/235 (1.7%) with, P < 10⁻⁴ | - | [19840748](https://pubmed.ncbi.nlm.nih.gov/19840748/) |

> "In the group given 500mg of vitamin C daily, the risk ratio for CRPS-I was 0.54 (95%CI, 0.33-0.91; P=0.02)" ([PMID: 28274883](https://pubmed.ncbi.nlm.nih.gov/28274883/))

> "vitamin C did not reduce the risk for CRPS (risk ratio = 0.45; 95% confidence interval, 0.18-1.13; I = 70%)" ([PMID: 26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/))

> "Heterogeneity was explained by diagnostic criteria, but not regimen of vitamin C or fracture treatment." ([PMID: 26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/))

<i class="fa-solid fa-lightbulb"></i> The disagreement is attributable to the diagnostic criteria used in the source trials, which is **the same instability that blocks genetic and biomarker work in CRPS**. The unreliable case definition that produces a falling type I incidence curve (Figure 1) and a non-replicating HLA-B62 association also produces two opposite meta-analytic conclusions from identical data. Dutch evidence-based guidelines still recommend it: "To prevent the occurrence of CRPS-I after wrist fractures, vitamin C is recommended" ([PMID: 20356382](https://pubmed.ncbi.nlm.nih.gov/20356382/)). The mechanistic rationale is free radical scavenging during the post-injury inflammatory phase, consistent with the DMSO and N-acetylcysteine recommendations in the same guidelines. NCIT:C944 ascorbic acid; NCIT:C15313 prophylaxis; CHEBI:29073 L-ascorbic acid.

<i class="fa-solid fa-triangle-exclamation"></i> Every prevention trial enrolled fracture and surgery patients **without a documented nerve lesion**, so the evidence applies to CRPS type I and is extrapolated to type II.

### Secondary prevention

The Dutch guidelines recommend adequate perioperative analgesia, limited operating time, limited tourniquet use and regional anaesthetic techniques ([PMID: 20356382](https://pubmed.ncbi.nlm.nih.gov/20356382/)). For type II the most direct secondary prevention is avoiding iatrogenic nerve injury, since open reduction and open fracture are documented risk factors ([PMID: 30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/)).

### Tertiary prevention

Early mobilization and structured rehabilitation to prevent contracture and disuse ([PMID: 42438652](https://pubmed.ncbi.nlm.nih.gov/42438652/)); early bisphosphonate or steroid treatment within the acute window ([PMID: 25234478](https://pubmed.ncbi.nlm.nih.gov/25234478/)). Vitamin C has no role here: "There is no evidence that it is effective for treating established complex regional pain syndrome" ([PMID: 26648626](https://pubmed.ncbi.nlm.nih.gov/26648626/)).

### Not applicable

<i class="fa-solid fa-circle-xmark"></i> Immunization (no infectious etiology), genetic screening, carrier screening, preimplantation genetic diagnosis, prenatal testing, genetic counselling, cascade testing within families, public health vector control and environmental remediation are all not applicable.

**Risk stratification.** No validated prediction model exists. The available components are prior CRPS history (RR 10.4), female sex, age 30-65, open reduction and open fracture, rheumatoid arthritis, prior chronic pain and anxio-depressive state.

---

## 14. Other species and natural disease

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring equivalent of CRPS type 2 has been described in any non-human species.** Literature searches for naturally occurring CRPS or causalgia in companion animals, livestock or wildlife returned no reports. There is no OMIA entry, because OMIA catalogues inherited and Mendelian animal disease and CRPS type 2 has no causal gene.

| Field | Status |
|---|---|
| Species affected (NCBI Taxon) | <i class="fa-solid fa-circle-xmark"></i> None naturally; experimentally *Rattus norvegicus* (NCBITaxon:10116) and *Mus musculus* (NCBITaxon:10090) |
| Breed (VBO) | Not applicable |
| Orthologous genes (NCBI Gene) | Not applicable (no causal gene to orthologize) |
| Natural disease in other species | <i class="fa-solid fa-circle-xmark"></i> None reported |
| Veterinary relevance | None established |
| Zoonotic potential | Not applicable |
| Cross-species susceptibility | Not applicable |

**Comparative biology.** The components of the mechanism are evolutionarily conserved and can be induced surgically across mammals: neurogenic inflammation via substance P and CGRP, adrenergic supersensitivity after denervation, dorsal horn central sensitization and germinal centre B cell responses all operate in rodents. What is absent in other species is any report of the integrated clinical syndrome arising spontaneously after natural limb trauma. <i class="fa-solid fa-circle-question"></i> Whether this reflects species specificity or an ascertainment failure in veterinary practice, where limb pain is not assessed with Budapest-style criteria, is untested.

---

## 15. Model organisms

### Model types

<i class="fa-solid fa-flask"></i> **All CRPS models are surgically or traumatically induced. No genetic model exists, because there is no gene to knock out, knock in or humanize.** MGI, RGD, ZFIN, FlyBase, WormBase and IMPC hold no CRPS gene entry. No zebrafish, *Drosophila*, *C. elegans*, yeast, organoid or iPSC model has been reported.

| Model | Species | Induction | Models which subtype | PMID |
|---|---|---|---|---|
| Sciatic chronic constriction injury (CCI, Bennett) | Rat | Loose ligatures around sciatic nerve | **Type II (causalgia)** | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/), [16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/) |
| Partial sciatic nerve ligation (Seltzer) | Rat | Partial tight ligation | Type II | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/) |
| Spinal nerve ligation (Chung) | Rat | L5/L6 ligation | Type II | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/) |
| Spared nerve injury | Rat | Transection of 2 of 3 sciatic branches | Type II | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/) |
| Brachial plexus avulsion | Rat | Root avulsion | Type II | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/) |
| Sciatic nerve transection | Rat | Complete transection | Type II | [24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/) |
| Tibia fracture + cast | Mouse, rat | Closed fracture with 3-week casting | Type I | [33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/), [19464118](https://pubmed.ncbi.nlm.nih.gov/19464118/) |
| Exaggerated soft tissue trauma | Rat | Trauma plus femoral infusion of mediator-enriched muscle supernatant | Acute type I only | [16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/) |

> "Most of these models induce responses similar to those found in causalgia, a syndrome of sustained burning pain often seen in the distal extremity after partial peripheral nerve injury in humans." ([PMID: 24831263](https://pubmed.ncbi.nlm.nih.gov/24831263/))

### The head-to-head experiment that separates the subtypes

<i class="fa-solid fa-circle-check"></i> A rat study compared standardized soft tissue trauma, exaggerated soft tissue trauma and sciatic CCI directly ([PMID: 16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/)):

- Exaggerated trauma animals: temporarily decreased mechanical pain thresholds, resolving within 14 days
- Simple limb trauma and controls: pain free
- No post-traumatic group developed cold- or heat-evoked allodynia
- CCI animals: the established pattern of ongoing neuropathic pain

> "Neither cold- nor heat-evoked allodynia developed in post-traumatic animals, whereas CCI animals presented the well-known pattern of ongoing neuropathic pain." ([PMID: 16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/))

<i class="fa-solid fa-lightbulb"></i> Tissue trauma alone, even amplified with inflammatory mediators, is **not sufficient** for persistent thermal allodynia. Nerve injury is. This places the nerve lesion causally upstream of the chronic pain state in type II and shows the two subtypes are modelled by different initiating insults even where downstream immune steps converge.

### Mechanistic readouts available in the CCI model

| Readout | Finding | PMID |
|---|---|---|
| Dorsal horn excitatory amino acids | Synaptosomal aspartate and glutamate up 44-46% vs controls (P < 0.016) | [11959412](https://pubmed.ncbi.nlm.nih.gov/11959412/) |
| DRG neuropeptide phenotype switch | Preprotachykinin (substance P precursor) mRNA induced in large A-type neurons undergoing degenerative changes | [7816489](https://pubmed.ncbi.nlm.nih.gov/7816489/) |
| Cutaneous α1-adrenoceptor | Upregulated in epidermis and dermal nerve fibres ipsilateral to injury at 7 days, not around blood vessels | [24212069](https://pubmed.ncbi.nlm.nih.gov/24212069/) |
| Neuromodulation response | Contralateral TENS reduces allodynia development | [16649893](https://pubmed.ncbi.nlm.nih.gov/16649893/) |

### Genetic models used in CRPS research

Two knockout lines have been used, neither modelling a CRPS gene. Both test mechanism in the type I fracture model ([PMID: 33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/)):

- **IL-6 knockout** mice: fail to develop post-fracture nociceptive sensitization
- **muMT** (B-cell-deficient, no mature B cells or antibodies): fail to develop sensitization; used as recipients in passive transfer experiments

### Phenotype recapitulation and limitations

<i class="fa-solid fa-circle-check"></i> **Recapitulated:** mechanical and thermal allodynia, postural unweighting, vascular changes and warmth, oedema, IgM immune complex deposition in injured-limb skin, α1-adrenoceptor upregulation in epidermis and dermal nerves, dorsal horn sensitization, lymph node hypertrophy and germinal centre formation, response to neuromodulation.

<i class="fa-solid fa-triangle-exclamation"></i> **Not recapitulated:** the obligate motor dysfunction of human CRPS (tremor, fixed dystonia, hyperreflexia, present in 97% of patients), spontaneous resolution in the 74% who recover, the psychosocial predictors that dominate human prognosis, the HLA susceptibility (mouse MHC haplotypes do not map onto HLA-B62 or HLA-DQ8), bilateral small fibre loss in a unilateral lesion, and the human sex ratio of 4:1. A model that reproduces allodynia and not dystonia cannot test the hypothesis that the HLA signal tracks motor phenotype.

**Resources.** MGI, RGD and IMSR contain no CRPS disease model record indexed to a gene. Models must be located through the primary literature by surgical procedure name: chronic constriction injury, spared nerve injury, tibia fracture-cast.

---

## Supported and refuted hypotheses

| # | Hypothesis | Verdict | Basis |
|---|---|---|---|
| H1 | CRPS type 2 has a causal gene | <i class="fa-solid fa-circle-xmark"></i> Refuted | No OMIM entry, no ClinVar variant, 100% of cases have antecedent trauma ([12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/)) |
| H2 | MHC alleles confer susceptibility | <i class="fa-solid fa-circle-check"></i> Supported | HLA-B62 OR 2.05, HLA-DQ8 OR 1.75, DQ8 replicated independently ([19523767](https://pubmed.ncbi.nlm.nih.gov/19523767/), [22795247](https://pubmed.ncbi.nlm.nih.gov/22795247/)) |
| H3 | *MME*/NEP is a CRPS risk gene | <i class="fa-solid fa-circle-xmark"></i> Refuted | No association across GT repeat and 18 tag SNPs, 320 vs 376 ([20105452](https://pubmed.ncbi.nlm.nih.gov/20105452/)) |
| H4 | Pronociceptive IgM generated via an IL-6-dependent germinal centre links trauma to persistent pain | <i class="fa-solid fa-circle-check"></i> Supported | IL-6-/- and muMT protection, passive serum and IgM transfer, tofacitinib reversal ([33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/), [42444784](https://pubmed.ncbi.nlm.nih.gov/42444784/), [34902604](https://pubmed.ncbi.nlm.nih.gov/34902604/)) |
| H5 | Autonomic receptor autoantibodies are diagnostic for CRPS | <i class="fa-solid fa-circle-xmark"></i> Refuted | No receptor discriminated CRPS from other chronic pain ([42072485](https://pubmed.ncbi.nlm.nih.gov/42072485/)) |
| H6 | S1 somatotopic shrinkage maintains CRPS pain | <i class="fa-solid fa-circle-xmark"></i> Refuted | S1 maps comparable to unaffected hand and controls; asymmetry arises from the healthy hand ([31570533](https://pubmed.ncbi.nlm.nih.gov/31570533/), [25256887](https://pubmed.ncbi.nlm.nih.gov/25256887/), [23726046](https://pubmed.ncbi.nlm.nih.gov/23726046/)) |
| H7 | Nerve injury upregulates α1-adrenoceptors on nociceptors, giving a substrate for sympathetically maintained pain | <i class="fa-solid fa-circle-check"></i> Supported | Rat CCI and human CRPS skin, staining intensity tracks pain intensity (P < 0.05) ([24212069](https://pubmed.ncbi.nlm.nih.gov/24212069/), [25220453](https://pubmed.ncbi.nlm.nih.gov/25220453/)) |
| H8 | Sensory phenotype sorts by CRPS subtype | <i class="fa-solid fa-circle-xmark"></i> Refuted | Three QST clusters in 604 patients cut across the type I / type II division ([42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/)) |
| H9 | Soft tissue trauma alone is sufficient for CRPS-like chronic pain | <i class="fa-solid fa-circle-xmark"></i> Refuted | Exaggerated trauma resolved within 14 days; only CCI produced ongoing neuropathic pain ([16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/)) |
| H10 | SCS and DRG stimulation perform equivalently across subtypes | <i class="fa-solid fa-circle-xmark"></i> Refuted | SCS habituation occurred only in CRPS-I; DRG held 69.3-73.9% through 12 months ([31494275](https://pubmed.ncbi.nlm.nih.gov/31494275/)) |
| H11 | Imaging can exclude CRPS | <i class="fa-solid fa-circle-xmark"></i> Refuted | Sensitivity 13-45% and falling; 10 of 17 confirmed cases had normal MRI ([17515744](https://pubmed.ncbi.nlm.nih.gov/17515744/), [1898542](https://pubmed.ncbi.nlm.nih.gov/1898542/)) |
| H12 | Vitamin C prevents CRPS after wrist fracture | <i class="fa-solid fa-scale-balanced"></i> Mixed | RR 0.54 (95% CI 0.33-0.91) vs RR 0.45 (95% CI 0.18-1.13) from the same three trials ([28274883](https://pubmed.ncbi.nlm.nih.gov/28274883/), [26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/)) |
| H13 | HLA involvement is confined to genotype | <i class="fa-solid fa-circle-xmark"></i> Refuted | HLA recurs in transcriptome, qRT-PCR and methylome ([28713977](https://pubmed.ncbi.nlm.nih.gov/28713977/), [24244504](https://pubmed.ncbi.nlm.nih.gov/24244504/), [31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/)) |
| H14 | Small fibre loss in unilateral CRPS is confined to the affected limb | <i class="fa-solid fa-circle-xmark"></i> Refuted | IENFD reduced bilaterally, no affected-versus-contralateral difference ([30299507](https://pubmed.ncbi.nlm.nih.gov/30299507/)) |
| H15 | Pain intensity and autonomic dysfunction share a common driver | <i class="fa-solid fa-circle-xmark"></i> Refuted | No correlation between pain and autonomic dysfunction in 145 patients ([10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/)) |

---

## Evidence base

### Papers that establish the core claims

**Epidemiology and natural history.** [PMID: 12749974](https://pubmed.ncbi.nlm.nih.gov/12749974/) is the population-based anchor: incidence 5.46 and period prevalence 20.57 per 100,000, F:M 4:1, median onset 46, antecedent event in every case, 74% resolution. [PMID: 41974841](https://pubmed.ncbi.nlm.nih.gov/41974841/) supplies the only subtype-resolved incidence trend and supports the argument that type II has a more stable case definition. [PMID: 41718642](https://pubmed.ncbi.nlm.nih.gov/41718642/) and [PMID: 30890732](https://pubmed.ncbi.nlm.nih.gov/30890732/) give post-fracture risk at national-register scale.

**Genetics.** [PMID: 19523767](https://pubmed.ncbi.nlm.nih.gov/19523767/) is the primary HLA association. [PMID: 22795247](https://pubmed.ncbi.nlm.nih.gov/22795247/) both replicates (DQ8) and fails to replicate (B62), which is what establishes that the signal tracks motor phenotype. [PMID: 20105452](https://pubmed.ncbi.nlm.nih.gov/20105452/) is the negative candidate-gene result that rules out the leading non-HLA hypothesis. [PMID: 10894225](https://pubmed.ncbi.nlm.nih.gov/10894225/) and [PMID: 12749963](https://pubmed.ncbi.nlm.nih.gov/12749963/) extend the MHC signal to DR13 and a centromeric class I locus.

**Mechanism.** [PMID: 33636311](https://pubmed.ncbi.nlm.nih.gov/33636311/) carries the most weight in this report, because it combines knockout, passive transfer and antibody neutralization in one system. [PMID: 42444784](https://pubmed.ncbi.nlm.nih.gov/42444784/) independently reverses the phenotype with a pharmacological agent acting upstream. [PMID: 34902604](https://pubmed.ncbi.nlm.nih.gov/34902604/) extends the result to **patient-derived** antibodies, bridging the model-to-human gap. [PMID: 42072485](https://pubmed.ncbi.nlm.nih.gov/42072485/) challenges the diagnostic reading of the same biology while leaving the mechanistic reading intact. [PMID: 24212069](https://pubmed.ncbi.nlm.nih.gov/24212069/) and [PMID: 25220453](https://pubmed.ncbi.nlm.nih.gov/25220453/) are a matched rodent-human pair for the sympathetic arm, and the correlation with pain intensity in the human paper is what raises it from description to mechanism.

**Papers that challenge received views.** [PMID: 31570533](https://pubmed.ncbi.nlm.nih.gov/31570533/), [PMID: 25256887](https://pubmed.ncbi.nlm.nih.gov/25256887/) and [PMID: 23726046](https://pubmed.ncbi.nlm.nih.gov/23726046/) jointly dismantle the S1 reorganization account that earlier lower-resolution work supported. [PMID: 26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/) contradicts [PMID: 28274883](https://pubmed.ncbi.nlm.nih.gov/28274883/) on identical source data. [PMID: 19927072](https://pubmed.ncbi.nlm.nih.gov/19927072/) explicitly challenges the type I / type II construct, and [PMID: 40211731](https://pubmed.ncbi.nlm.nih.gov/40211731/) quantifies how poorly the construct is applied.

**Diagnostics.** [PMID: 17515744](https://pubmed.ncbi.nlm.nih.gov/17515744/) is the only prospective, blinded, consecutive-sampling comparison of four imaging modalities with repeated measurement, which makes its operating characteristics more trustworthy than referral-based series. [PMID: 22833066](https://pubmed.ncbi.nlm.nih.gov/22833066/) supplies the guideline-level statement of the type II diagnostic step.

**Treatment.** [PMID: 31494275](https://pubmed.ncbi.nlm.nih.gov/31494275/) is the single most useful treatment paper for this disease entry, because it is the only one reporting a subtype-stratified result. [PMID: 35104332](https://pubmed.ncbi.nlm.nih.gov/35104332/), [PMID: 25234478](https://pubmed.ncbi.nlm.nih.gov/25234478/) and [PMID: 29492826](https://pubmed.ncbi.nlm.nih.gov/29492826/) converge on bisphosphonates from three independent synthesis methods, which is why that conclusion is reported with more confidence than any other pharmacological claim.

**Models.** [PMID: 16675112](https://pubmed.ncbi.nlm.nih.gov/16675112/) is the head-to-head design that distinguishes the subtypes experimentally and is the basis for treating the nerve lesion as causally upstream.

### Evidence source types

| Claim category | Evidence type | Strength |
|---|---|---|
| No causal gene | Human clinical, database absence | <i class="fa-solid fa-circle-check"></i> Conclusive |
| HLA susceptibility | Human clinical, case-control with replication | Moderate (OR 1.6-2.1, no GWAS) |
| IL-6 / B cell / IgM mechanism | Model organism, interventional | <i class="fa-solid fa-circle-check"></i> Strong in model, unverified in type II humans |
| Patient antibody transfer | Model organism with human-derived material | Strong |
| α1-adrenoceptor upregulation | Model organism plus human immunohistochemistry | Strong |
| S1 reorganization | Human neuroimaging | <i class="fa-solid fa-circle-xmark"></i> Refuted |
| Phenotype frequencies | Human clinical, prospective | Strong |
| Imaging operating characteristics | Human clinical, prospective blinded | Strong |
| Bisphosphonate efficacy | Human clinical, meta-analysis of RCTs | Strong **in type I only** |
| DRG versus SCS subtype difference | Human clinical, RCT subgroup | Moderate (post hoc stratification) |
| Vitamin C prevention | Human clinical, conflicting meta-analyses | <i class="fa-solid fa-scale-balanced"></i> Weak |
| Omics findings | Human clinical, small-n discovery | Weak, hypothesis-generating |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The type II evidence base is almost entirely borrowed.** Zero randomized drug trials have been conducted exclusively in CRPS type 2. The pharmacological meta-analysis of 20 RCTs and 818 adults was restricted by design to type I. Every mechanistic step in section 6 was established in cohorts or models that do not separate the subtypes. The one exception is the ACCURATE subtype stratification, a post hoc subgroup analysis of a trial not powered for it.

<i class="fa-solid fa-triangle-exclamation"></i> **Diagnostic instability propagates into every other domain.** The 26% of referred patients judged not to have CRPS and the 33% of type I labels with an identifiable nerve injury ([PMID: 40211731](https://pubmed.ncbi.nlm.nih.gov/40211731/)) mean case and control groups are contaminated in both directions. This is the stated source of heterogeneity in the vitamin C meta-analyses ([PMID: 26197022](https://pubmed.ncbi.nlm.nih.gov/26197022/)), and the most plausible explanation for the non-replication of HLA-B62.

<i class="fa-solid fa-triangle-exclamation"></i> **Omics sample sizes are too small.** The transcriptomic discovery cohorts were n = 4 versus 5 and n = 4 versus 5. The methylation study was n = 9 versus 38 and used an unadjusted threshold of P < 0.005 for 47 of its 48 sites. The skin RNA-seq used 12 women. None of these supports a firm molecular claim. Their value lies in three of them independently pointing at HLA.

<i class="fa-solid fa-triangle-exclamation"></i> **Ancestry is restricted.** The HLA associations come from Dutch and German Caucasian cohorts. The epidemiology comes from the USA, Korea, Denmark and Iceland. No data exist for African, South Asian or Latin American populations.

<i class="fa-solid fa-triangle-exclamation"></i> **No human intervention has tested the autoimmune mechanism in CRPS type 2.** Anti-IL-6 therapy and JAK inhibition are supported only by rodent data, and the single IVIG RCT is unconfirmed.

<i class="fa-solid fa-triangle-exclamation"></i> **Model organisms do not reproduce the motor phenotype**, present in 97% of patients and the phenotype the HLA signal tracks. No animal model exhibits fixed dystonia.

<i class="fa-solid fa-triangle-exclamation"></i> **No quality-of-life instrument has been applied to CRPS type 2 specifically.** EQ-5D, SF-36 and PROMIS decrements per phenotype are unavailable.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Why is small fibre loss bilateral in a unilateral lesion? Why is α1-adrenoceptor upregulation also bilateral? Does surgical correction of the nerve lesion described in the historical causalgia literature ([PMID: 19927072](https://pubmed.ncbi.nlm.nih.gov/19927072/)) work when tested against a control? Is the HLA-B62 association with fixed dystonia real, given its failure to replicate in non-dystonic patients? Does the absence of naturally occurring CRPS in other species reflect biology or ascertainment?

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-arrow-right"></i> **Curation actions, executable now.**

1. Set the causal gene field for MONDO:0020572 to **"not applicable"**, not "not recorded". These are different claims: the first is a biological fact backed by the obligate trauma etiology, the second implies an unfilled gap.
2. Tag every mechanism, treatment and prevention annotation on this term with the provenance flag **"derived from mixed or CRPS type I cohorts"**. Without that flag the entry misrepresents the evidence.
3. Record HLA-B62 and HLA-DQ8 as **susceptibility associations**, never as causal or diagnostic alleles, with their odds ratios and the DQ8-replicates/B62-does-not asymmetry.
4. Do **not** enter S1 somatotopic reorganization as a pathophysiological step. Flag it as refuted, with the three refuting PMIDs, since it still circulates in review articles.
5. Enter the phenotype frequency table from [PMID: 10770524](https://pubmed.ncbi.nlm.nih.gov/10770524/) as obligate features (98%, 97%, 94%, 77%), and the QST cluster frequencies from [PMID: 42538249](https://pubmed.ncbi.nlm.nih.gov/42538249/) as the sensory stratification, since the clusters do not follow the subtype split.

<i class="fa-solid fa-flask"></i> **Research actions, in priority order.**

6. **The single study that would change this entry:** a prospective cohort or trial enrolling only patients with electrodiagnostically confirmed nerve lesions. Every claim in sections 6, 12 and 13 is currently an extrapolation. Given that type II is 14-16% of CRPS, this requires dedicated recruitment through peripheral nerve surgery and trauma services rather than pain clinics.
7. **Replicate the methylation study at scale.** [PMID: 31145213](https://pubmed.ncbi.nlm.nih.gov/31145213/) is the only molecular work in a documented-nerve-lesion population and the only design holding trauma exposure constant. With 9 cases, *COL11A1* and *HLA-DRB6* need confirmation in a cohort of at least 100 post-traumatic CRPS cases against trauma-matched neuropathic pain controls.
8. **Test anti-IL-6 or a JAK inhibitor in human CRPS.** The rodent evidence is interventional and convergent across two independent manipulations. Tofacitinib is already licensed, so a proof-of-concept trial is feasible. Stratify enrolment by the SG1/SG2 transcriptomic subgroups from [PMID: 40075262](https://pubmed.ncbi.nlm.nih.gov/40075262/), since the inflammatory SG2 group is the predicted responder.
9. **Resolve the vitamin C question with one adequately powered trial using Budapest criteria throughout.** Two meta-analyses of identical data reaching opposite conclusions is not a question more meta-analysis can settle, and the authors of the null analysis named diagnostic criteria as the source of heterogeneity.
10. **Run the ACCURATE stratification prospectively.** If DRG stimulation holds while tonic SCS habituates only in type I, that is a mechanistic claim about where the pain generator sits, and it is testable: pre-specify subtype, power for the interaction, and measure DRG-level afferent markers.
11. **Explain the bilateral findings.** Both IENFD and α1-adrenoceptor expression are abnormal contralaterally in unilateral disease, in two independent studies with different methods. A paired-biopsy study with longitudinal sampling from injury onward would establish whether contralateral change precedes, accompanies or follows the clinical syndrome, which distinguishes a pre-existing trait from a spreading process.
12. **Build a model with motor involvement.** No current model reproduces the dystonia that 97% of patients show and that the HLA signal tracks. Until one exists, the motor arm of the disease has no experimental system.

---

## Figures

| Figure | Content |
|---|---|
| Figure 1 (`plot_1.png`) | Replicated HLA odds ratios by motor phenotype; Korean nationwide CRPS type I versus type II incidence trends 2013-2022 |
| Figure 2 (`plot_2.png`) | ACCURATE trial percentage pain relief over 12 months, DRG versus tonic SCS; pooled pharmacological effect sizes in CRPS-I |
| Figure 3 (`plot_3.png`) | Vitamin C prevention forest plot; CRPS phenotype frequencies from 145 prospectively assessed patients |
| Figure 4 (`plot_4.png`) | Diagnostic test operating characteristics; convergence of the HLA signal across four molecular layers |
| Figure 5 (`plot_5.png`) | Ordered causal chain from nerve lesion to clinical manifestation, with branch points and evidence level per step |

---

*Report compiled across 5 autonomous discovery iterations, 15 recorded findings and 92 papers reviewed. Evidence current to December 2026.*


## Artifacts

- [OpenScientist final report](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Complex_Regional_Pain_Syndrome_Type_2-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 66 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 32 |
| Quoted claims found in source | 31 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 66 |
| On topic | 32 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35104332` *(abstract only)*: "Treatment with bisphosphonates showed a significant reduction in the values of the VAS/NRS pain scale compared with placebo or reference therapy (random effects weighted mean difference [WMD]: -23.8, 95% CI: -28.0 to -19.6; I2 = 36.4%)."
  - closest text in source: "Treatment with bisphosphonates showed a significant reduction in the values of the VAS/NRS pain scale compared with placebo or reference therapy (random effects weighted mean difference [WMD]: -23.8, 95% CI: -28.0 to -19.6; I2 = 36.4%)."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 9 |
| Terms whose name was checked | 8 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0020572` (5 mentions) - the report calls it "Mondo"; MONDO calls it **complex regional pain syndrome type 2**
- `NCIT:C1443` (1 mention) - the report calls it "WMD -23.8 VAS points (95% CI -28.0 to -19.6, I² = 36.4%)"; NCIT calls it **Organochlorine Compound**
- `NCIT:C1537` (1 mention) - the report calls it "Supported in early CRPS"; NCIT calls it **Bruceanol F**
- `NCIT:C61750` (1 mention) - the report calls it "NMDA antagonism"; NCIT calls it **Erdosteine**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0006306` (obsolete DNA methylation) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000198` (2 mentions) - the report calls it "Nociceptor terminal"; CL calls it **pain receptor cell**, and lists "nociceptor" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.