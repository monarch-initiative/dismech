---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-11T03:29:58.966396'
end_time: '2026-12-11T04:03:59.687488'
duration_seconds: 2040.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Partington Syndrome
  mondo_id: MONDO:0010654
  category: Mendelian
  causal_genes: ARX
  omim_id: OMIM:309510
  synonyms: Partington syndrome, X-linked recessive; Partington-Mulley syndrome; X-linked
    intellectual disability-dystonia-dysarthria syndrome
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
provider_job_id: f721aad4-a49b-4b06-bf7e-7e3a87c040ee
provider_job_url: https://www.openscientist.io/job/f721aad4-a49b-4b06-bf7e-7e3a87c040ee
run_metadata:
  job_id: f721aad4-a49b-4b06-bf7e-7e3a87c040ee
citation_count: 42
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 42
  on_topic: 32
  validator_version: 0.8.0
term_validation:
  total_terms: 122
  verified: 100
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 99
  labels_matching: 98
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:559292
    reported_labels:
    - Budding yeast
    ontology_label: Saccharomyces cerevisiae S288C
  not_configured: 21
  not_configured_terms:
  - OMIM:309510
  - ORPHA:94083
  - DOID:14744
  - MedGen:163237
  - MGI:1097716
  - RGD:1562672
  - MGI:2429693
  - MGI:4359175
  - MGI:4359176
  - MGI:4359177
  - MGI:5559563
  - MGI:6472870
  - MGI:6472873
  - MGI:2679972
  - MGI:3803178
  - MGI:7522369
  - MGI:4353222
  - MGI:6195852
  - MGI:7295519
  - MGI:8364231
  - MGI:7432849
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Partington_Syndrome-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Partington_Syndrome-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Partington Syndrome
- **MONDO ID:** MONDO:0010654 (if available)
- **Causal gene(s):** ARX
- **OMIM:** OMIM:309510
- **Synonyms:** Partington syndrome, X-linked recessive; Partington-Mulley syndrome; X-linked intellectual disability-dystonia-dysarthria syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Partington Syndrome** covering all of the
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

# Partington syndrome (MONDO:0010654): a research report on an ARX allelic disorder

## Summary

Partington syndrome, MONDO:0010654 (Partington syndrome), is caused by mutation in **ARX** (HGNC:18060), the aristaless-related homeobox gene at Xp21.3. The characteristic allele is an in-frame 24 bp tandem duplication, written variously as c.428_451dup24, c.429_452dup24, c.431_454dup24 and c.441_464dup depending on the reference transcript, which lengthens the second polyalanine tract of the ARX protein from 12 to 20 residues (p.Ala148_Ala155dup). Affected males have mild to moderate intellectual disability, slow dystonic movements of the hands and dysarthria, with a structurally normal brain on imaging. Partington syndrome is the mild, non-malformative end of a single-gene allelic series that runs from non-syndromic X-linked intellectual disability through infantile spasms to lissencephaly with ambiguous genitalia.

The mechanism is hypomorphic. At the endogenous locus the expansion reduces ARX protein and abolishes its interaction with the corepressor TLE1. Target genes *Lmo1*, *Ebf3* and *Shox2* are derepressed and *Kdm5c* transcription falls, raising H3K4me3. The consequence is regionally selective: expanded ARX works normally in the dorsal telencephalon, which is why the brain is structurally normal, and fails in subpallial lineages, which arrests tangentially migrating GABAergic interneuron precursors at the ventral subpallium. Newborn mutant mice lose 40 to 50 percent of calbindin-positive cortical interneurons with somatostatin-positive and calretinin-positive subtypes spared. The cortex is left with reduced inhibition and a shifted excitatory to inhibitory balance.

Three results shape the clinical reading. Genotype does not determine phenotype: the identical dup24 allele produces West syndrome in some males and Partington syndrome in others, sometimes within one family. Which polyalanine tract expands biases the outcome, with PA1 expansions more strongly tied to infantile spasms than PA2. Epilepsy and cognition are dissociable outputs of the same lesion, since 17beta-estradiol reduces seizures in mutant mice without improving behaviour or cognition, and the behavioural deficits exist before seizures begin. The lesion is prenatal and fixed. No disease-modifying treatment exists, ClinicalTrials.gov holds zero studies for the disease, and only levodopa and baclofen give mild symptomatic benefit for the dystonia.

Evidence source types are marked throughout as **[human]**, **[mouse]**, **[in vitro]** or **[computational]**.

---

## 1. Disease information

### Identifiers

| Field | Value |
|---|---|
| Preferred label | Partington syndrome |
| MONDO | MONDO:0010654 (Partington syndrome) |
| OMIM | OMIM:309510 |
| Orphanet | ORPHA:94083 |
| DOID | DOID:14744 |
| MedGen | MedGen:163237 |
| UMLS | C0796250 |
| SNOMED CT | 702412005 |
| GARD | 0004235 |
| MeSH | C536300 |
| ICD-10 | G93.4 |
| ICD-11 | LD90.Y |
| Causal gene | ARX, HGNC:18060 |
| Category | Mendelian, HP:0001419 (X-linked recessive inheritance) |

All cross-references were retrieved on 2026-12-11 from the MONDO term record and the Orphanet ORDO term record through the EBI OLS4 API **[computational]**.

### Synonyms

Partington syndrome X-linked recessive; Partington-Mulley syndrome; X-linked intellectual disability-dystonia-dysarthria syndrome; Partington X-linked intellectual disability syndrome; MRXS1; PRTS; intellectual disability X-linked syndromic 1; intellectual disability X-linked with dystonic movements, ataxia and seizures; mental retardation X-linked 36.

### Overview and provenance of the information

Partington, Mulley, Sutherland, Hockey, Thode and Turner delineated the syndrome in 1988 ([PMID: 3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/)) **[human]** in a three-generation family with 10 affected males:

> "We describe a family with a syndrome of mental retardation, dystonic movements of the hands and dysarthria inherited in an X-linked recessive pattern. DNA marker studies gave a maximum lod score of 2.11 at theta of 0.00 for DXS41 with a likely localization of the gene to Xpter----Xp21."

Gedeon, Partington and Mulley refined the interval in 1994 ([PMID: 7943040](https://pubmed.ncbi.nlm.nih.gov/7943040/)) **[human]**: "The PRTS gene maps between DXS365 and DXS28, an interval estimated to be less than 15 cM. A peak lod score of 3.01 at a recombination fraction of zero was generated by 2-point linkage analysis with the marker DXS989." Stromme and colleagues identified ARX as the causal gene in 2002.

<i class="fa-triangle-exclamation"></i> The information in this report comes from aggregated disease-level resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, Alliance of Genome Resources) and from published case series. No EHR-derived individual-patient dataset exists for this disease, and no prospective natural history cohort has been published. The HPO frequency denominators derive largely from a single source publication, so the cases behind them are not independent of the ascertainment that defined the syndrome.

The Orphanet record still gives the cytogenetic band as Xp22.13, reflecting the historical linkage interval. The current assembly coordinate for ARX is chrX:25,003,694-25,016,420 (GRCh38), band Xp21.3.

---

## 2. Etiology

### Disease causal factors

Partington syndrome is monogenic. The cause is a germline variant in ARX on the X chromosome; affected individuals are hemizygous males. No infectious, nutritional or toxic cause contributes to the primary phenotype.

The lesion in the great majority of reported cases is expansion of polyalanine tract 2 (PA2) of ARX by eight CHEBI:16977 (L-alanine) residues, through an in-frame tandem duplication of 24 bp. Expansion of polyalanine tract 1 (PA1), typically c.333_334ins(GCG)7, is also seen but biases toward infantile spasms. Missense variants in or near the homeodomain and truncating variants produce different, more severe diseases in the same allelic series.

### Genetic risk factors

Shoubridge, Fullston and Gecz catalogued the series ([PMID: 20506206](https://pubmed.ncbi.nlm.nih.gov/20506206/)) **[human]**: "To date, close to 100 families and isolated cases have been reported to carry 44 different mutations, the majority of these (59%) being a result of polyalanine tract expansions." The dup24 allele alone accounts for roughly 40 percent of all ARX cases ([PMID: 22642246](https://pubmed.ncbi.nlm.nih.gov/22642246/)) **[human]**. ClinVar holds 1,202 ARX records of which 164 are pathogenic or likely pathogenic **[computational]**.

Ascertainment-dependent yield ([PMID: 21204215](https://pubmed.ncbi.nlm.nih.gov/21204215/), [PMID: 16235064](https://pubmed.ncbi.nlm.nih.gov/16235064/)) **[human]**:

> "Studies of patients not selected for specific clinical signs showed that the c.428_451dup is relatively frequent in families harboring X-linked MR (7.5%), but less common in familial cases compatible with X-linked NR (1%), and very rare in sporadic cases (0.1%)."

> "Together, these data showed the relatively high rate (9.5%) of ARX mutations in X-linked MR families and an expectedly low rate in families with affected brother pairs (2.2%)."

Yield rises to 18 percent when the cohort is selected for epilepsy or hand dystonia ([PMID: 21204215](https://pubmed.ncbi.nlm.nih.gov/21204215/)).

<i class="fa-circle-xmark"></i> **Important negative.** Contraction of the same polyalanine tract is not pathogenic ([PMID: 21204226](https://pubmed.ncbi.nlm.nih.gov/21204226/)) **[human]**. Two girls inherited a c.441_464del contraction of eight alanines from unaffected parents of either sex, and the authors conclude: "This finding supports the hypothesis that this contraction represents a rare, benign polymorphism." Only expansion causes disease, which rules out a simple quantitative requirement for tract length and points to a length-dependent loss of a specific interaction.

### Environmental risk factors

<i class="fa-circle-xmark"></i> None identified. No teratogen, infection, diet, maternal exposure or occupational factor has been linked to disease occurrence. Male sex and family history are the only demographic risk factors, both of which follow directly from X-linked recessive transmission.

### Protective factors

<i class="fa-circle-xmark"></i> No protective genetic variant or modifier allele has been mapped. The gnomAD constraint data (section 4) explain why: loss-of-function variation in ARX is essentially absent from the population, so there is no standing variation on which a protective allele could be identified. No environmental protective factor is known.

### Gene-environment interactions

The one demonstrated interaction is hormonal and comes from mouse work. 17beta-estradiol, CHEBI:16469 (17beta-estradiol), reduces seizures in Arx polyalanine expansion mice but only inside a developmental window that closes at postnatal day 30 ([PMID: 24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/)) **[mouse]**. This is a modifier of expression, not of occurrence, and has no demonstrated human counterpart. Fever, sleep deprivation and intercurrent illness lower seizure threshold generally but have not been studied specifically in ARX disease. Dystonic hand movements are task-induced and worsen with attempted fine motor action, an observation from clinical description ([PMID: 3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/), [PMID: 12376938](https://pubmed.ncbi.nlm.nih.gov/12376938/)) **[human]** rather than a controlled study.

---

## 3. Phenotypes

The HPO annotation set for OMIM:309510, curated primarily from a 2004 source publication and retrieved through the JAX ontology API on 2026-12-11, gives explicit numerators and denominators **[human]**. Frequencies are shown with Wilson score 95 percent confidence intervals.

| HPO term | Label | Type | n/N | Frequency (95% CI) |
|---|---|---|---|---|
| HP:0001249 | Intellectual disability | cognitive | 38/38 | 1.00 (0.91-1.00) |
| HP:0004373 | Focal dystonia | clinical sign | 21/34 | 0.62 (0.45-0.76) |
| HP:0001260 | Dysarthria | clinical sign | 15/28 | 0.54 (0.36-0.70) |
| HP:0001250 | Seizure | clinical sign | 12/40 | 0.30 (0.18-0.46) |
| HP:0000708 | Atypical behavior | behavioural | 8/28 | 0.29 (0.15-0.47) |
| HP:0012469 | Infantile spasms | clinical sign | 5/40 | 0.13 (0.05-0.27) |
| HP:0012385 | Camptodactyly | physical | 3/46 | 0.07 (0.02-0.18) |

{{figure:plot_1.png|caption=Phenotype frequencies in Partington syndrome from HPO disease annotations for OMIM:309510, with Wilson score 95 percent confidence intervals. Intellectual disability is universal (38/38); focal dystonia (21/34) and dysarthria (15/28) are the discriminating signs; seizures occur in a minority (12/40).}}

Additional annotated features without frequency data: HP:0002451 (Limb dystonia), HP:0000750 (Delayed speech and language development), HP:0002353 (EEG abnormality), HP:0002061 (Lower limb spasticity), HP:0001371 (Flexion contracture), HP:0000325 (Triangular face).

### Phenotype characteristics

**Intellectual disability**, HP:0001249. Onset in infancy to early childhood, severity mild to moderate in most reported males, stable and non-progressive. Turner et al. ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)) **[human]** note that within dup24 families the degree "ranged from mild to severe". Quality of life impact is the dominant one: it sets educational placement, employment prospects and the degree of lifelong support needed.

**Focal hand dystonia**, HP:0004373 and HP:0002451 (Limb dystonia). Onset in childhood, often not recognised before school age. The movements are slow, writhing and task-induced, best seen on reaching and grasping. A 2025 clinical paper calls it near-diagnostic ([PMID: 41025404](https://pubmed.ncbi.nlm.nih.gov/41025404/)) **[human]**: "Bilateral focal hand dystonia is an almost pathognomonic sign of Partington syndrome, frequently accompanied by intellectual disability and oromotor dyspraxia." Quality of life impact is on fine motor independence: writing, buttons, utensils.

**Dysarthria**, HP:0001260, with HP:0000750 (Delayed speech and language development). Recognised once speech is established, typically age 3 or later. Impact is on intelligibility and social participation, compounding the cognitive deficit.

**Seizures**, HP:0001250, and HP:0012469 (Infantile spasms) with HP:0002521 (Hypsarrhythmia) in the subset with the epileptic presentation. Infantile spasms begin at 3 to 7 months where they occur. Impact is severe where spasms occur, because they carry the prognosis of HP:0200134 (Epileptic encephalopathy).

**Behavioural features**, HP:0000708 (Atypical behavior) and HP:0000729 (Autistic behavior). Turner et al. ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)) found that in two dup24 families "one individual had autism and two had autistic behavior, one of whom had epilepsy."

### Deep phenotyping of the motor sign

The largest focused cohort (27 patients from 12 families, [PMID: 24528893](https://pubmed.ncbi.nlm.nih.gov/24528893/)) **[human]** characterises the motor phenotype precisely:

> "Neuropsychological and motor assessment indicated that the c.429_452dup24 mutation constitutes a recognizable clinical syndrome: ARX patients exhibiting Intellectual Disability, without primary motor impairment, but with a very specific upper limb distal motor apraxia associated with a pathognomonic hand-grip."

Detailed neurological phenotyping in two brothers ([PMID: 12376938](https://pubmed.ncbi.nlm.nih.gov/12376938/)) **[human]** adds facial muscle weakness, HP:0002075 (Dysdiadochokinesis) described as severe, slow dystonic hand movements and mild hand HP:0001257 (Spasticity), explicitly without ataxia and without leg spasticity. Behaviour in those two was friendly and quiet, with periods of depressed mood and outbursts of anger in the elder brother.

<i class="fa-circle-question"></i> **Quality of life instruments.** No EQ-5D, SF-36, PROMIS or disease-specific quality of life study has been published for Partington syndrome. The statements above are clinical inference from the described functional deficits.

### Laboratory abnormalities

<i class="fa-circle-xmark"></i> None. There is no biochemical marker, no enzyme deficiency and no characteristic laboratory abnormality. Routine blood and urine chemistry are normal. This is a purely clinical and molecular diagnosis.

---

## 4. Genetic and molecular information

### Gene and protein

ARX, HGNC:18060, NCBI Gene 170302, Ensembl ENSG00000004848, chrX:25,003,694-25,016,420 (GRCh38), Xp21.3, five exons, protein UniProt Q96QS3, 562 amino acids.

Protein architecture from UniProt **[computational, curated]**:

- Four polyalanine tracts, three encoded in exon 2 and one in exon 4. PA2 lies within a low-complexity region at residues 141-155.
- Acidic compositional bias, residues 223-253.
- Paired-type homeodomain, residues 328-387, giving GO:0003700 (DNA-binding transcription factor activity).
- Octapeptide and OAR/aristaless domain, residues 530-543.

{{figure:plot_3.png|caption=ARX protein domain architecture with the mutation classes of the allelic series mapped onto it. Polyalanine tract expansions in the low-complexity N-terminal region spare the homeodomain and give non-malformation phenotypes; homeodomain missense and truncating variants give brain malformation.}}

### Molecular function

ARX is a bifunctional transcription factor with GO:0001227 (DNA-binding transcription repressor activity, RNA polymerase II-specific) and GO:0045944 (positive regulation of transcription by RNA polymerase II) activity, acting mainly through GO:0000122 (negative regulation of transcription by RNA polymerase II) in neural lineages, localised to GO:0005634 (nucleus). Annotated biological processes: GO:0030900 (forebrain development), GO:1904936 (interneuron migration), GO:0021800 (cerebral cortex tangential migration), GO:0097154 (GABAergic neuron differentiation), GO:0048666 (neuron development), GO:0008283 (cell population proliferation), GO:0031018 (endocrine pancreas development), GO:0008584 (male gonad development).

### Variant classification and type

ClinVar holds 1,202 ARX records **[computational, retrieved 2026-12-11]**: 125 Pathogenic, 30 Likely pathogenic, 9 Pathogenic/Likely pathogenic, 388 VUS, 371 Likely benign, 14 Benign, 51 with conflicting interpretations. Among the 164 P/LP records the dominant classes are deletions (41), copy number losses (40), SNVs (34), duplications (23) and copy number gains (19). Conditions attached to P/LP records: developmental and epileptic encephalopathy 1 (49), ARX-related X-linked intellectual disability with or without seizures (45), X-linked lissencephaly with abnormal genitalia (18), agenesis of corpus callosum with abnormal genitalia (7), Partington syndrome (4).

All disease-causing ARX variants are germline. <i class="fa-circle-xmark"></i> ARX is not a somatic cancer driver and has no COSMIC relevance to this disease. Somatic mosaicism for the germline-type allele does occur (section 9).

### Allele frequency and population constraint

gnomAD v4 constraint, retrieved through the gnomAD GraphQL API **[computational]**:

| Metric | Observed | Expected | o/e (90% CI) | Score |
|---|---|---|---|---|
| Loss of function | 1 | 23.13 | 0.043 (0.015-0.205) | pLI 0.99994, LoF Z 3.90 |
| Missense | 380 | 527.53 | 0.720 (0.662-0.784) | mis Z 2.74 |

{{figure:plot_2.png|caption=gnomAD v4 constraint profile for ARX. One observed loss-of-function variant against 23.13 expected gives o/e 0.043 and LOEUF 0.205, placing ARX in the most constrained decile. Missense constraint is moderate (o/e 0.720, Z 2.74) because tolerance differs sharply between the conserved homeodomain and the rest of the protein.}}

LOEUF 0.205 places ARX in the most constrained decile. One observed loss-of-function allele against 23 expected is near-complete depletion. This matches the clinical picture: true null alleles cause MONDO:0010268 (X-linked lissencephaly with abnormal genitalia), which is lethal or near-lethal in infancy and so is not transmitted. The practical consequence is that population carrier screening on allele-frequency grounds has no basis, and risk assessment is entirely family-based.

### Functional consequence

The expansion alleles are hypomorphic, producing reduced protein with a specific broken interface (section 6). Homeodomain missense variants differ in their severity by how much DNA binding survives ([PMID: 22252899](https://pubmed.ncbi.nlm.nih.gov/22252899/)) **[in vitro]**: "Mutations in the homeodomain show a loss of DNA binding activity, while the T333N and P353R homeodomain mutants still possess DNA binding activities, although less than the wild type." <i class="fa-circle-xmark"></i> There is no evidence for a gain-of-function or dominant-negative mechanism at physiological expression.

### The allelic series and the tract-position rule

{{figure:plot_4.png|caption=The ARX allelic series as a gradient of residual protein function. Polyalanine expansions leave the homeodomain intact and give structurally normal brains; homeodomain missense and null alleles give agenesis of the corpus callosum, lissencephaly and ambiguous genitalia.}}

1. Short PA1 or PA2 expansions and some non-homeodomain missense: non-syndromic MONDO:0100284 (X-linked intellectual disability).
2. c.428_451dup24 (PA2 plus 8 alanines): **Partington syndrome, MONDO:0010654**.
3. c.333_334ins(GCG)7 (PA1) and larger expansions: MONDO:0018097 (infantile spasms), West syndrome / ISSX.
4. Homeodomain missense such as p.Thr333Asn: XMESID, X-linked myoclonic epilepsy with spasticity and intellectual disability.
5. Homeodomain missense p.Arg358His: MONDO:0010224 (corpus callosum agenesis-abnormal genitalia syndrome), Proud syndrome.
6. Truncating variants and whole-gene deletions: MONDO:0010268 (X-linked lissencephaly with abnormal genitalia).

<i class="fa-lightbulb"></i> **Which tract expands biases which syndrome appears.** Kato ([PMID: 16806828](https://pubmed.ncbi.nlm.nih.gov/16806828/)) **[human, review]** states it directly: "An expansion mutation of the first polyalanine tract of ARX is more strongly related to infantile spasms than is that of the second polyalanine tract." The same review adds a point that breaks any simple severity ordering: ARX lissencephaly "is associated with the most severe form of epilepsy but never results in West syndrome nor infantile spasms". Null alleles and PA1 alleles produce different seizure types, not more of the same seizure.

<i class="fa-scale-balanced"></i> **The rule is a bias, not a determinant.** Shoubridge et al. ([PMID: 20506206](https://pubmed.ncbi.nlm.nih.gov/20506206/)) summarise: "The striking intra- and interfamilial pleiotropy together with genetic heterogeneity (same clinical entities associated with different ARX mutations) are becoming a hallmark of ARX mutations." Turner et al. ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)) demonstrated it at one allele: "On review, manifestations of both West and Partington syndromes were found in some individuals from both families."

### Modifier genes

<i class="fa-circle-question"></i> No modifier locus has been mapped. Within-family variability at a fixed allele requires that modifiers, X-inactivation in carriers, or stochastic developmental variation exist, but none has been identified. This is an open question with a clear experimental route (section on follow-up).

### Epigenetic information

ARX directly regulates KDM5C, an H3K4 demethylase, through a conserved non-coding element ([PMID: 23246292](https://pubmed.ncbi.nlm.nih.gov/23246292/)) **[mouse, in vitro]**. Polyalanine-elongated ARX shows decreased trans-activity and reduced binding to that element; *Kdm5c* mRNA falls sharply in Arx-knockout embryonic and neural stem cells, lowering KDM5C protein during neuronal differentiation and raising H3K4me3. The authors conclude: "We established that ARX polyA alterations damage the regulation of KDM5C expression, and we propose a potential ARX-dependent path acting via chromatin remodeling." <i class="fa-circle-xmark"></i> No DNA methylation signature or episignature has been reported for Partington syndrome.

### Chromosomal abnormalities

Whole-gene ARX deletions and copy number losses exist (40 copy number loss records and 41 deletion records among the P/LP set) but they cause the severe malformation end of the series, not Partington syndrome. <i class="fa-circle-xmark"></i> No aneuploidy, translocation or inversion causes this disease.

### Structural evidence

The RCSB PDB search API returns no entries for UniProt accession Q96QS3 (HTTP 204, queried 2026-12-11) **[computational]**. There is no experimental structure of any part of human ARX. The only structural model is AlphaFold AF-Q96QS3-F1 version 6, covering all 562 residues. Structure-based pathogenicity prediction for ARX homeodomain missense variants therefore rests on homology to other paired-type homeodomains, and the polyalanine tracts sit in a low-complexity region where model confidence is expected to be low.

---

## 5. Environmental information

<i class="fa-circle-xmark"></i> No environmental exposure causes Partington syndrome. The disease is fully explained by the ARX genotype in hemizygous males. No infectious agent, toxin, radiation exposure, occupational exposure or pollutant is implicated, so no NCBITaxon pathogen term applies.

Factors that modify expression rather than occurrence:

- **Hormonal milieu.** CHEBI:16469 (17beta-estradiol) reduces seizure frequency in ARX polyalanine expansion mice by 32 percent (PA1) and 14 percent (PA2), effective only before postnatal day 30 ([PMID: 24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/), [PMID: 33711494](https://pubmed.ncbi.nlm.nih.gov/33711494/)) **[mouse]**.
- **Voluntary motor effort.** Dystonic hand movements are task-induced, a universal property of focal dystonia, documented clinically rather than experimentally in this disease.

<i class="fa-circle-xmark"></i> **A genuine negative.** The developmental apoptosis wave in ARX mutant mouse cortex during the first postnatal week is unaffected by either estradiol or CHEBI:3892 (corticotropin) ([PMID: 32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/)) **[mouse]**, though both restore neocortical Arx-positive cell density. The structural lesion is not pharmacologically rescuable postnatally by these agents.

No lifestyle factor (smoking, diet, exercise, alcohol) has any demonstrated relationship to this disease.

---

## 6. Mechanism and pathophysiology

### Causal chain

{{figure:plot_5.png|caption=Causal chain from the ARX PA2 expansion to the Partington phenotype. Branch A (dorsal telencephalon) explains the structurally normal MRI; branch B (ventral telencephalon) explains the clinical features. The two downstream outputs, seizures and the cognitive/motor phenotype, are dissociable.}}

1. A tandem in-frame duplication of 24 bp in ARX exon 2 (c.428_451dup24) **leads to** insertion of eight extra CHEBI:16977 (L-alanine) residues into polyalanine tract 2, giving p.Ala148_Ala155dup and a 20-alanine tract in place of 12.
2. The lengthened tract **results in** reduced steady-state ARX protein in vivo. Knock-in mice carrying the expansion at the endogenous locus show decreased Arx protein with no detectable aggregates ([PMID: 24122442](https://pubmed.ncbi.nlm.nih.gov/24122442/)) **[mouse]**.
3. In parallel, the lengthened tract **causes** loss of the ARX-TLE1 protein-protein interaction. Expanded ARX retains DNA binding but can no longer recruit the Groucho/TLE corepressor ([PMID: 22108177](https://pubmed.ncbi.nlm.nih.gov/22108177/)) **[mouse, in vitro]**.
4. Loss of the corepressor interface **leads to** derepression of a specific subset of ARX targets, including *Lmo1*, *Ebf3* and *Shox2* ([PMID: 18799476](https://pubmed.ncbi.nlm.nih.gov/18799476/)) **[mouse]**, and reduced *Kdm5c* transcription with a consequent rise in H3K4me3 ([PMID: 23246292](https://pubmed.ncbi.nlm.nih.gov/23246292/)) **[mouse]**.

   **Branch point.** Because TLE1-dependent corepression matters in the subpallium and not in the dorsal pallium, the consequences diverge:

   - **Branch A, dorsal telencephalon (excitatory lineage).** Expanded ARX functions essentially normally. Cortical progenitor proliferation and radial migration proceed. This is why Partington patients have normal MRI, and it is directly demonstrated ([PMID: 22108177](https://pubmed.ncbi.nlm.nih.gov/22108177/)) **[mouse]**.
   - **Branch B, ventral telencephalon (GABAergic lineage).** Target misregulation is functionally consequential in UBERON:0004023 (ganglionic eminence) progenitors.

5. In branch B, misregulation **results in** abnormal cell-cycle exit of CL:0011020 (neural progenitor cell) populations ([PMID: 18509041](https://pubmed.ncbi.nlm.nih.gov/18509041/)) **[mouse]**.
6. The affected progenitors **fail to complete** GO:0021800 (cerebral cortex tangential migration) and GO:1904936 (interneuron migration), arresting in the ventral subpallium instead of reaching UBERON:0000956 (cerebral cortex). ARX protein is localised to GABAergic neurons throughout this process ([PMID: 14992814](https://pubmed.ncbi.nlm.nih.gov/14992814/)) **[mouse, human]**.
7. Migration arrest **leads to** a 40 to 50 percent deficit of calbindin-positive CL:0010011 (cerebral cortex GABAergic interneuron) in the newborn cortex, with somatostatin-positive and calretinin-positive subtypes spared ([PMID: 28627419](https://pubmed.ncbi.nlm.nih.gov/28627419/)) **[mouse]**. Parvalbumin-expressing interneurons are preferentially lost and a caudal-to-medial ganglionic eminence fate shift occurs ([PMID: 41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/)) **[mouse]**.
8. The interneuron deficit **results in** reduced cortical CHEBI:16865 (gamma-aminobutyric acid) inhibition and a shifted excitatory to inhibitory balance, demonstrated transcriptomically and in adult basolateral amygdala physiology in the humanised dup24 line ([PMID: 29659809](https://pubmed.ncbi.nlm.nih.gov/29659809/)) **[mouse]**.
9. The shifted balance **causes** two partly separable outputs:
   - **Output 1, epilepsy.** Network hyperexcitability produces spasms and seizures. Lineage dissection attributes this specifically to Arx loss in the ganglionic eminence ([PMID: 41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/)) **[mouse]**.
   - **Output 2, cognitive and motor phenotype.** Permanently altered cortical and UBERON:0002420 (basal ganglion) circuit composition yields intellectual disability, dysarthria and dystonic hand movements. <i class="fa-triangle-exclamation"></i> *The step from interneuron deficit to HP:0004373 (Focal dystonia) is inferred, not demonstrated.* No model reproduces the human dystonia; the link is extrapolated from the known role of striatal CL:0011005 (GABAergic interneuron) and CL:0000108 (cholinergic neuron) in UBERON:0002435 (striatum) motor control.
10. The two outputs are **dissociable**, which is demonstrated rather than inferred: estradiol reduces seizures in mutant mice without improving behaviour or cognition, and the behavioural deficits are present before seizure onset ([PMID: 33711494](https://pubmed.ncbi.nlm.nih.gov/33711494/)) **[mouse]**. The cognitive lesion is prenatal and fixed; the epilepsy is a secondary consequence of the same lesion acting on postnatal network maturation.

```dot
digraph mechanism {
  rankdir=TB;
  "ARX c.428_451dup24\nPA2 12 to 20 Ala" -> "reduced ARX protein\nno aggregates in vivo";
  "ARX c.428_451dup24\nPA2 12 to 20 Ala" -> "loss of ARX-TLE1\ncorepressor interface";
  "reduced ARX protein\nno aggregates in vivo" -> "derepressed Lmo1, Ebf3, Shox2\nreduced Kdm5c, raised H3K4me3";
  "loss of ARX-TLE1\ncorepressor interface" -> "derepressed Lmo1, Ebf3, Shox2\nreduced Kdm5c, raised H3K4me3";
  "derepressed Lmo1, Ebf3, Shox2\nreduced Kdm5c, raised H3K4me3" -> "Branch A: dorsal telencephalon\nARX works normally";
  "derepressed Lmo1, Ebf3, Shox2\nreduced Kdm5c, raised H3K4me3" -> "Branch B: ganglionic eminence\nprogenitors misregulated";
  "Branch A: dorsal telencephalon\nARX works normally" -> "structurally normal MRI";
  "Branch B: ganglionic eminence\nprogenitors misregulated" -> "abnormal cell cycle exit\ntangential migration arrest";
  "abnormal cell cycle exit\ntangential migration arrest" -> "40-50% loss of calbindin+\ncortical interneurons";
  "40-50% loss of calbindin+\ncortical interneurons" -> "reduced cortical GABA\nE/I imbalance";
  "reduced cortical GABA\nE/I imbalance" -> "seizures and\ninfantile spasms";
  "reduced cortical GABA\nE/I imbalance" -> "intellectual disability\ndysarthria";
  "reduced cortical GABA\nE/I imbalance" -> "focal hand dystonia" [style=dashed];
}
```

### Detail: resolution of a published contradiction

<i class="fa-scale-balanced"></i> An apparent conflict dominated the early ARX literature. Overexpression of expanded ARX in cell culture and brain slices produced ubiquitinated filamentous intranuclear inclusions, recruited Hsp70 and increased cell death ([PMID: 15533998](https://pubmed.ncbi.nlm.nih.gov/15533998/)) **[in vitro]**: "Transfection of these constructs results in nuclear protein aggregation, filamentous nuclear inclusions, and an increase in cell death. These inclusions are ubiquitinated and recruit Hsp70." This supported a polyalanine aggregation model analogous to polyglutamine disease.

Knock-in mice carrying the same expansion at the endogenous locus show the opposite ([PMID: 24122442](https://pubmed.ncbi.nlm.nih.gov/24122442/)) **[mouse]**: "Neither model showed evidence of protein aggregates; however, a marked reduction of Arx protein abundance within the developing forebrain was striking."

<i class="fa-circle-check"></i> The resolution is cofactor loss ([PMID: 22108177](https://pubmed.ncbi.nlm.nih.gov/22108177/)) **[mouse, in vitro]**: "We found that although Arx(E) functions normally in the dorsal brain, its function in subpallial-derived populations of neurons is compromised. These contrasting functions are associated with the misregulation of Arx targets through the loss of the ability of Arx(E) to interact with the Arx cofactor Tle1." Aggregation is an artefact of supraphysiological expression. The real lesion is protein destabilisation plus a broken protein-protein interface whose regional dependence explains why Partington patients have structurally normal brains while truncating-allele patients have lissencephaly. The same resolution explains why contractions are benign: shortening the tract does not break the TLE1 interface.

### The ARX regulon

A genome-wide screen in Arx-null subpallium identified 84 dysregulated genes enriched for cell migration, axon guidance, neurogenesis and transcriptional regulation ([PMID: 18799476](https://pubmed.ncbi.nlm.nih.gov/18799476/)) **[mouse]**: "Additionally, we found Arx directly repressed three of the identified transcription factors: Lmo1, Ebf3 and Shox2." ChIP plus expression microarray identified approximately 1,000 Arx-bound promoters in N2a cells and embryonic mouse brain; intersecting with interneuron-enriched genes narrowed this to 14 targets (Cxcr7, Meis1, Ppap2a, Slc12a5, Ets2, Phlda1, Egr1, Igf1, Lmo3, Sema6, Lgi1, Alk, Tgfb3, Napb) ([PMID: 22355284](https://pubmed.ncbi.nlm.nih.gov/22355284/)) **[mouse, in vitro]**.

### Molecular profiling

**Transcriptomics.** The humanised dup24 mouse ([PMID: 29659809](https://pubmed.ncbi.nlm.nih.gov/29659809/)) **[mouse]**: "Transcriptome analysis of Arxdup24/0 forebrains at E15.5 showed a down-regulation of genes specific to interneurons and an up-regulation of genes normally not expressed in this cell type, suggesting abnormal interneuron development."

**Single-cell analysis.** The most recent characterisation combines single-cell RNA-seq with ChIP-seq in Gad2-Cre and Nkx2.1-Cre conditional mutants ([PMID: 41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/)) **[mouse]**: "we observed defects in cell cycle exit, a biased loss of the marginal zone migration stream of cINs, shifts in cell fate from caudal ganglionic eminence to medial ganglionic eminence identity, and a reduced number of parvalbumin⁺ and somatostatin⁺ cINs, with parvalbumin⁺ cINs being more severely affected".

**Proteomics, metabolomics, lipidomics, spatial transcriptomics, CRISPR screens.** <i class="fa-circle-xmark"></i> None published for this disease.

### Processes not involved

<i class="fa-circle-xmark"></i> No immune or inflammatory component. Transcriptomic and immunohistochemical profiling of inflammation markers in Arx(GCG)10+7 cortex found no innate immune activation despite a transient apoptosis wave ([PMID: 32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/)) **[mouse]**. No metabolic pathway defect, no enzyme deficiency, no ion channel defect, no oxidative stress, ischaemia, fibrosis or necrosis. The tissue is not damaged; it is built wrong.

---

## 7. Anatomical structures affected

### Organ and system level

The nervous system is the only system affected in Partington syndrome. Primary sites:

- UBERON:0000956 (cerebral cortex): depleted of GABAergic interneurons, otherwise structurally normal on imaging.
- UBERON:0004023 (ganglionic eminence) and UBERON:0004024 (medial ganglionic eminence): the site of the initiating cellular failure during prenatal development.
- UBERON:0002420 (basal ganglion) and UBERON:0002435 (striatum): the presumed substrate of the dystonic hand movements and the site of the reduced dopamine transporter signal reported in one adult ([PMID: 36816814](https://pubmed.ncbi.nlm.nih.gov/36816814/)) **[human]**.

Involvement is bilateral and symmetric. Lateralisation is not a feature; the hand dystonia is described as bilateral ([PMID: 41025404](https://pubmed.ncbi.nlm.nih.gov/41025404/)).

### Structures affected in other alleles of the series but not in Partington syndrome

- UBERON:0002336 (corpus callosum): agenesis in MONDO:0010224 (corpus callosum agenesis-abnormal genitalia syndrome) and MONDO:0010268 (X-linked lissencephaly with abnormal genitalia).
- UBERON:0001876 (amygdala) and UBERON:0002264 (olfactory bulb): ARX-dependent GABAergic-rich regions in adult brain ([PMID: 14992814](https://pubmed.ncbi.nlm.nih.gov/14992814/)), with altered amygdala inhibitory/excitatory balance in the dup24 mouse, not separately implicated clinically.
- UBERON:0000473 (testis): abnormal differentiation in null alleles, reflecting GO:0008584 (male gonad development). Genitalia are normal in Partington syndrome.
- UBERON:0001264 (pancreas): ARX specifies CL:0000171 (pancreatic A cell) via GO:0031018 (endocrine pancreas development). Human ARX-null pancreas shows complete deficiency of glucagon- and pancreatic-polypeptide-producing cells plus exocrine abnormality ([PMID: 20538404](https://pubmed.ncbi.nlm.nih.gov/20538404/)) **[human]**. <i class="fa-circle-xmark"></i> No pancreatic phenotype is reported in Partington syndrome, a notable negative given this strong null-allele phenotype.

### Tissue and cell level

Nervous tissue only. Affected cell populations:

- CL:0010011 (cerebral cortex GABAergic interneuron): the calbindin-positive fraction reduced 40 to 50 percent.
- CL:4023063 (medial ganglionic eminence derived interneuron) and CL:4023069 (medial ganglionic eminence derived GABAergic interneuron): the lineage that fails to migrate.
- CL:0011005 (GABAergic interneuron) generally, with parvalbumin-expressing cells preferentially lost.
- CL:0011020 (neural progenitor cell): abnormal cell-cycle exit.

### Subcellular level

GO:0005634 (nucleus). ARX is a nuclear transcription factor, and the entire molecular pathology is nuclear: DNA binding, corepressor recruitment and chromatin state. No mitochondrial, endoplasmic reticulum or lysosomal compartment is involved.

---

## 8. Temporal development

| Period | Event | Evidence |
|---|---|---|
| Embryonic, mouse E12.5-E16.5 | ARX expression peaks in ganglionic eminence progenitors; interneuron specification and tangential migration occur; the lesion is established here. Loss of Lmo1 repression appears at 12.5 dpc in PA1 and 14.5 dpc in PA2, tracking clinical severity | **[mouse]** [PMID: 24122442](https://pubmed.ncbi.nlm.nih.gov/24122442/), [PMID: 18509041](https://pubmed.ncbi.nlm.nih.gov/18509041/) |
| Birth | 40-50 percent calbindin interneuron deficit already present in newborn cortex | **[mouse]** [PMID: 28627419](https://pubmed.ncbi.nlm.nih.gov/28627419/) |
| First postnatal week (mouse) | Transient wave of elevated, non-cell-autonomous apoptosis in cortex, without innate immune activation | **[mouse]** [PMID: 32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/) |
| Human birth to 6 months | Usually unremarkable, or non-specific HP:0001263 (Global developmental delay). In the epileptic presentation, HP:0012469 (Infantile spasms) with HP:0002521 (Hypsarrhythmia) begin, typically 3-7 months | **[human]** [PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/) |
| 1-3 years | HP:0000750 (Delayed speech and language development) evident; motor milestones delayed | **[human]** [PMID: 3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/) |
| 3-10 years | Dystonic hand movements become apparent; HP:0001260 (Dysarthria) recognised once speech is established. Orphanet records age of onset as "Childhood" | **[human]** [PMID: 3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/), [PMID: 7943040](https://pubmed.ncbi.nlm.nih.gov/7943040/) |
| Adolescence to adulthood | Phenotype stable. HP:0001371 (Flexion contracture) and HP:0012385 (Camptodactyly) in a minority | **[human]** HPO annotations |

Mouse timeline: PA1 knock-in mice develop myoclonic seizures from P18 with 70 percent penetrance, PA2 mice from P19 with 80 percent penetrance ([PMID: 28602636](https://pubmed.ncbi.nlm.nih.gov/28602636/)) **[mouse]**.

### Onset pattern, course and critical period

Onset is insidious and developmental, not acute. The course is chronic and lifelong. <i class="fa-circle-xmark"></i> There are no disease stages, no relapsing-remitting pattern and no remission, spontaneous or treatment-induced.

<i class="fa-clock"></i> **The critical period is prenatal, with a narrow postnatal extension for seizure prevention only.** The migration defect is complete by birth. The estradiol window in mouse closes at P30 ([PMID: 24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/)): "brief estradiol (E2) administration during early postnatal development prevented spasms in infancy and seizures in adult mutants. E2 was ineffective when delivered after puberty or 30 days after birth." Any disease-modifying intervention aimed at the cognitive phenotype would have to act before birth.

### <i class="fa-scale-balanced"></i> Is the dystonia progressive?

The literature disagrees. Frints et al. ([PMID: 12376938](https://pubmed.ncbi.nlm.nih.gov/12376938/)) state: "The symptoms were nonprogressive and extrapyramidal, and without cerebellar involvement." Gedeon et al. ([PMID: 7943040](https://pubmed.ncbi.nlm.nih.gov/7943040/)) state: "Dystonic movements may be progressive and could be overlooked in children." The most parsimonious reading is that the underlying lesion is static but the observable sign emerges and intensifies with increasing motor demand through childhood, so apparent progression is a detection effect of age at examination. No longitudinal quantitative motor study exists to settle it.

---

## 9. Inheritance and population

### Inheritance

HP:0001419 (X-linked recessive inheritance). Affected males are hemizygous. An affected male transmits the variant to all daughters (obligate carriers) and no sons. A carrier mother transmits to 50 percent of sons (affected) and 50 percent of daughters (carriers).

**Penetrance in males** is complete for intellectual disability (38/38) but incomplete for each other feature: focal dystonia 62 percent, dysarthria 54 percent, seizures 30 percent.

**Expressivity is variable**, within as well as between families, at a fixed allele ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)). <i class="fa-triangle-exclamation"></i> The practical consequence for counselling is that a male found to carry c.428_451dup24 cannot be told whether he will have infantile spasms, dystonia, autism or isolated intellectual disability.

<i class="fa-circle-xmark"></i> **No genetic anticipation.** Despite being a repeat expansion, the ARX polyalanine duplication is stable in transmission and does not lengthen across generations.

### Carrier females

<i class="fa-triangle-exclamation"></i> The X-linked recessive label understates the risk to carriers. About half of female mice carrying a single mutant Arx allele with Dlx5/6-CRE conditional deletion developed seizures, and the same study reports ([PMID: 19439424](https://pubmed.ncbi.nlm.nih.gov/19439424/)) **[mouse, human]**: "We also found that a subset of human female carriers have seizures and neurocognitive deficits." Shoubridge et al. ([PMID: 20506206](https://pubmed.ncbi.nlm.nih.gov/20506206/)) add: "Although males are predominantly affected, some mutations associated with malformation phenotypes in males also show a phenotype in carrier females." Where Partington syndrome occurs in females the signs are generally less severe, presumably reflecting skewed X-inactivation.

### Mosaicism

Male somatic mosaicism is documented ([PMID: 24727054](https://pubmed.ncbi.nlm.nih.gov/24727054/)) **[human]**: a five-year-old boy mosaic for c.431_454dup24 presented with mild-to-moderate developmental delay and hand dystonia as the only Partington-suggestive sign. <i class="fa-triangle-exclamation"></i> Recurrence risk in an apparently de novo case cannot be set to zero without testing for parental mosaicism.

### Technical note on carrier detection

Sanger sequencing is unreliable for heterozygous females and for mosaic males carrying an in-frame duplication, because of preferential amplification of the normal allele. The authors state it plainly ([PMID: 24727054](https://pubmed.ncbi.nlm.nih.gov/24727054/)): "This study shows that in males with a phenotype of mild Partington syndrome and in heterozygous females fragment length analysis should be preferred over DNA sequencing."

### Epidemiology

Orphanet ORPHA:94083 assigns a worldwide point prevalence class of **less than 1 per 1,000,000** (fewer than 0.1 cases per 100,000), records 2 families in its epidemiological entry, and states "So far, less than 20 cases have been described in the literature." Age of onset: childhood. <i class="fa-circle-xmark"></i> No incidence figure has been published.

<i class="fa-scale-balanced"></i> **This figure conflicts with ARX mutation frequency and the conflict is informative.** ARX variants are found in 9.5 percent of X-linked intellectual disability families, and dup24 alone accounts for about 40 percent of ARX cases. A Polish review estimates ARX mutations in 1 in 12,000 live male births ([PMID: 18975239](https://pubmed.ncbi.nlm.nih.gov/18975239/)) **[human, review]**. The resolution is that Partington syndrome is a *clinical label* applied only when the triad is recognised. Most males carrying the same allele are reported under a different label, non-syndromic X-linked intellectual disability or infantile spasms. The true frequency of the *genotype* is far higher than the recorded prevalence of the *named syndrome*.

### Population and geographic distribution

Reported families are of European, Australian, Brazilian, Iranian, Thai, Cypriot and Central African origin, which covers most sampled populations without showing enrichment in any. <i class="fa-circle-xmark"></i> No founder effect. The 24 bp duplication arises recurrently, as expected for a tandem repeat prone to replication slippage, and is not a single ancestral mutation. <i class="fa-circle-xmark"></i> Consanguinity has no role, as expected for an X-linked condition.

**Sex ratio.** Overwhelmingly male. Females appear as carriers, a subset mildly symptomatic.

**Carrier frequency.** <i class="fa-circle-xmark"></i> Not estimable from population data. gnomAD contains no common pathogenic ARX allele, and the strong loss-of-function constraint (LOEUF 0.205) means no basis exists for population carrier screening.

---

## 10. Diagnostics

### Clinical suspicion

A male with intellectual disability, slow dystonic hand movements and dysarthria, especially with affected maternal male relatives. Diagnostic yield of ARX testing rises to 18 percent when cohorts are selected for epilepsy or hand dystonia ([PMID: 21204215](https://pubmed.ncbi.nlm.nih.gov/21204215/)).

### Genetic testing: recommended approach

<i class="fa-dna"></i> **The order matters, because the commonest allele is a short GC-rich tandem duplication that short-read pipelines miss.**

1. **Targeted ARX fragment length analysis** of exon 2 polyalanine tracts by PCR sizing. Detects dup24 and PA1 insertions, works in heterozygous females and in mosaic males, and is superior to sequencing in both ([PMID: 24727054](https://pubmed.ncbi.nlm.nih.gov/24727054/)).
2. **Sanger sequencing** of all five ARX exons for missense and truncating variants.
3. **Targeted gene panel** for intellectual disability or epilepsy, or NCIT:C101295 (Whole Exome Sequencing). <i class="fa-triangle-exclamation"></i> A negative panel does not exclude ARX. A four-generation Cypriot family went through years of negative testing before the variant was found by deliberately re-inspecting poorly covered chrX regions ([PMID: 41153441](https://pubmed.ncbi.nlm.nih.gov/41153441/)) **[human]**: manual inspection of chrX:25013469-25013696 (hg38) "revealed a recurrent pathogenic ARX variant NM_139058.3:c.441_464dup p.(Ala148_Ala155dup) (ARXdup24)". Whole genome sequencing with explicit attention to low-coverage regions improves on exome capture here.
4. **Chromosomal microarray** to detect whole-gene deletions. These cause the severe end of the series, so a positive result redirects the diagnosis.
5. **MLPA or dosage analysis** if sequencing is negative and the pedigree supports Xp21.

<i class="fa-circle-xmark"></i> Karyotyping, FISH and mitochondrial DNA testing have no role. Repeat expansion testing in the trinucleotide-disease sense (Southern blot, long-read sizing of large expansions) is not needed; the ARX expansion is 24 bp and sizes on a standard fragment analyser.

### Supporting studies

| Study | Expected result | Purpose |
|---|---|---|
| <i class="fa-microscope"></i> Brain MRI | Normal | Excludes MONDO:0010268 (X-linked lissencephaly with abnormal genitalia) and MONDO:0010224 (corpus callosum agenesis-abnormal genitalia syndrome). A normal MRI with dystonia and intellectual disability in a male is the strongest pointer to ARX |
| <i class="fa-heart-pulse"></i> EEG | HP:0002353 (EEG abnormality) in a minority; HP:0002521 (Hypsarrhythmia) if spasms present | Detects and classifies seizures |
| <i class="fa-microscope"></i> Dopamine transporter SPECT | Reduced basal ganglia signal reported in one adult | Research interest only; small-n |
| Laboratory chemistry | Normal | No biomarker exists |
| Biopsy, histopathology | Not indicated | No tissue diagnosis is available or useful |

<i class="fa-circle-xmark"></i> **Omics-based diagnostics.** No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists for this disease. No episignature has been reported.

### Clinical criteria and differential diagnosis

<i class="fa-circle-xmark"></i> No formal society-published diagnostic criteria exist. Diagnosis is the triad plus a confirmed ARX variant.

| Alternative | Discriminating feature |
|---|---|
| MONDO:0010383 (fragile X syndrome) | Macroorchidism, long face, FMR1 CGG expansion; no focal hand dystonia. The commonest cause of XLID, so usually excluded first |
| MONDO:0010726 (Rett syndrome), male MECP2 variants | Regression, hand stereotypies (wringing, not dystonic), acquired HP:0000252 (Microcephaly) |
| MONDO:0010298 (Lesch-Nyhan syndrome) | Self-mutilation, hyperuricaemia, choreoathetosis; HPRT1 |
| MONDO:0016812 (dopa-responsive dystonia) | Diurnal fluctuation, dramatic and sustained levodopa response; GCH1 |
| MONDO:0018097 (infantile spasms) from other causes | Requires gene panel; ARX is one of several causes, alongside CDKL5 |
| MONDO:0800491 (early-infantile DEE) | Earlier onset, burst suppression, more severe course |
| Other MONDO:0100284 (X-linked intellectual disability) syndromes | Absence of the dystonia and dysarthria combination |
| Dyskinetic cerebral palsy | Perinatal history, asymmetric findings, abnormal MRI |

### Screening

<i class="fa-circle-xmark"></i> Partington syndrome is not on any newborn screening panel and should not be, since no presymptomatic intervention changes outcome. Population carrier screening has no basis (section 9). **Cascade testing** of at-risk female relatives in a known family is appropriate and uses NCIT:C62694 (Mutation Carrier Screening) by fragment analysis.

---

## 11. Outcome and prognosis

Partington syndrome is non-lethal and non-degenerative. That statement rests on the original family of 10 affected males across three generations ([PMID: 3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/)) and on the explicit observation that "The symptoms were nonprogressive and extrapyramidal, and without cerebellar involvement" ([PMID: 12376938](https://pubmed.ncbi.nlm.nih.gov/12376938/)) **[human]**.

**Life expectancy and mortality.** <i class="fa-circle-question"></i> No systematic mortality study exists. Three-generation transmission in the index family implies affected males reach reproductive age. No organ failure, progressive neurodegeneration or disease-specific cause of death is reported. Expected life expectancy is near normal, with the caveats that attach to severe epilepsy where present. <i class="fa-circle-xmark"></i> Survival rates and disease-specific mortality figures are not available and would not be meaningful for a non-lethal developmental condition.

**Intellectual outcome.** Mild to moderate intellectual disability in the great majority, with the range extending to severe ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)). Most affected males acquire speech, dysarthric, and achieve partial independence in daily living with support.

**Motor outcome.** Focal hand dystonia persists. It is functionally limiting for fine motor tasks and does not generalise to trunk or legs. Ambulation is preserved. The deep-phenotyping cohort characterises it as "upper limb distal motor apraxia" with intact primary motor function ([PMID: 24528893](https://pubmed.ncbi.nlm.nih.gov/24528893/)).

**Epilepsy outcome.** Where infantile spasms occur they carry the usual poor cognitive prognosis of an epileptic encephalopathy. In the Partington presentation seizures affect 30 percent (95 percent CI 0.18-0.46) and are generally more manageable.

**Adult course.** One report of reduced DAT signal with poor antiparkinsonian response ([PMID: 36816814](https://pubmed.ncbi.nlm.nih.gov/36816814/)) raises the possibility of an adult nigrostriatal component. <i class="fa-triangle-exclamation"></i> This is a single case and should not be generalised.

**Prognostic factors.** The informative ones are allele class (PA2 expansion predicts the milder phenotype, PA1 and homeodomain alleles predict worse) and presence of infantile spasms (predicts worse cognitive outcome). <i class="fa-circle-xmark"></i> No prognostic biomarker exists.

**Quality of life.** <i class="fa-circle-question"></i> No EQ-5D, SF-36, PROMIS or disease-specific instrument has been applied to this population.

---

## 12. Treatment

<i class="fa-circle-xmark"></i> **No disease-modifying therapy exists.** ClinicalTrials.gov (API v2, queried 2026-12-11) returns **zero studies** for "Partington syndrome". Of 7 hits for "ARX gene", only NCT07745608 (*Occupational Therapy Approach in ARX-Related Epilepsy*, completed) is ARX-specific; NCT05450822 (*Precision Medicine in the Treatment of Epilepsy*, recruiting) is a general genetic-epilepsy platform that may enrol ARX patients. No interventional drug trial targets ARX.

### Pharmacotherapy for the movement disorder

<i class="fa-pills"></i> The only systematic pharmacological series ([PMID: 41025404](https://pubmed.ncbi.nlm.nih.gov/41025404/)) **[human]** tested levodopa, trihexyphenidyl, tetrabenazine, benzodiazepines and botulinum toxin, including a blinded dystonia protocol in one patient:

> "Through a systematic review of the literature, we found that only l-dopa and baclofen might result in mild improvement, whereas propranolol, gabapentin, and haloperidol were reported as ineffective."

| Agent | NCIT | CHEBI | Effect |
|---|---|---|---|
| Levodopa | NCIT:C611 (Levodopa) | CHEBI:15765 (L-dopa) | <i class="fa-arrow-trend-up"></i> Mild improvement |
| Baclofen | NCIT:C28858 (Baclofen) | CHEBI:2972 (baclofen) | <i class="fa-arrow-trend-up"></i> Mild improvement |
| Propranolol | NCIT:C62073 (Propranolol) | CHEBI:8499 (propranolol) | <i class="fa-circle-xmark"></i> Ineffective |
| Gabapentin | NCIT:C1108 (Gabapentin) | CHEBI:42797 (gabapentin) | <i class="fa-circle-xmark"></i> Ineffective |
| Haloperidol | NCIT:C537 (Haloperidol) | CHEBI:5613 (haloperidol) | <i class="fa-circle-xmark"></i> Ineffective |
| Trihexyphenidyl | NCIT:C61988 (Trihexyphenidyl) | CHEBI:9720 (Trihexyphenidyl) | Tested, no demonstrated benefit |
| Tetrabenazine | NCIT:C81095 (Tetrabenazine) | | Tested, no demonstrated benefit |
| Benzodiazepines | NCIT:C1012 (Benzodiazepine) | | Tested, no demonstrated benefit |
| Botulinum toxin | NCIT:C163032 (Botulinum Toxin) | | Tested; reasonable for task-specific hand dystonia on general grounds |

<i class="fa-lightbulb"></i> The levodopa response is mild, which distinguishes Partington syndrome from MONDO:0016812 (dopa-responsive dystonia) where the response is dramatic and sustained. A levodopa trial is still justified: the drug is cheap, safe at low dose, and the test is diagnostic as well as therapeutic. NCIT:C21024 (Deep Brain Stimulation) has not been reported in this disease and would be considered only in refractory generalised dystonia.

### Epilepsy management

NCIT:C264 (Anticonvulsant Agent) therapy follows standard practice for the seizure type. For infantile spasms: NCIT:C87611 (Vigabatrin), CHEBI:63638 (vigabatrin), and NCIT:C2282 (Corticotropin), CHEBI:3892 (corticotropin), are first line. CHEBI:39867 (valproic acid) and benzodiazepines are used for other seizure types. <i class="fa-circle-xmark"></i> No ARX-specific anticonvulsant efficacy data exist.

### Supportive and rehabilitative care

This carries most of the practical benefit:

- NCIT:C15302 (Physical Therapy) and NCIT:C121351 (Occupational Therapy). The latter is the subject of the only completed ARX-specific trial, NCT07745608.
- Speech and language therapy for dysarthria and language delay.
- Educational support appropriate to the degree of intellectual disability.
- Behavioural support where HP:0000729 (Autistic behavior) is present.

<i class="fa-circle-xmark"></i> No surgical intervention is indicated. No nutritional or pain-control issue is specific to this disease.

### Experimental directions

<i class="fa-flask"></i> **17beta-estradiol in mouse.** Brief early postnatal administration prevented spasms in infancy and seizures in adulthood in Arx(GCG)10+7 mice, altered mRNA levels of Shox2, Ebf3 and Lgi1, and restored depleted interneuron populations without increasing GABAergic synaptic density ([PMID: 24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/)). In the two polyalanine strains, 40 ng/g daily reduced observed seizures by 32 percent (PA1) and 14 percent (PA2), n=14 per treatment per genotype, and abolished spontaneous seizures at 7 weeks in PA2.

<i class="fa-triangle-exclamation"></i> **The translational message is the dissociation** ([PMID: 33711494](https://pubmed.ncbi.nlm.nih.gov/33711494/)): "Despite the reduction in seizures, 17β-estradiol treated mice showed no improvement in behavioural or cognitive outcomes in adulthood. For the first time we show that these deficits due to mutations in Arx are already present before seizure onset and do not worsen with seizures." Stopping the seizures does not fix the brain.

NCIT:C15238 (Gene Therapy) and NCIT:C1291 (Antisense Oligonucleotides) are conceptually attractive because the lesion is hypomorphic, so raising wild-type ARX dose should help. <i class="fa-triangle-exclamation"></i> The critical window closes before birth, so any such approach would require prenatal delivery, which is not currently feasible.

<i class="fa-circle-xmark"></i> **Pharmacogenomics.** No PharmGKB or CPIC entry applies. No genotype-guided drug selection exists beyond allele-class prognostication.

---

## 13. Prevention

<i class="fa-circle-xmark"></i> **Primary prevention of the mutation is not possible.** The dup24 arises recurrently by replication slippage. No vaccination, dietary or behavioural intervention has any bearing on occurrence, and no immunisation, public health or environmental intervention applies.

**Reproductive options for families with a known variant:**

- NCIT:C15240 (Genetic Counseling) with pedigree-based risk assessment, for all families.
- Carrier testing of at-risk female relatives using fragment length analysis, since sequencing alone misses in-frame duplications in heterozygotes ([PMID: 24727054](https://pubmed.ncbi.nlm.nih.gov/24727054/)).
- Prenatal diagnosis by chorionic villus sampling or amniocentesis with targeted variant testing where the familial variant is known.
- Preimplantation genetic testing for monogenic disease.
- <i class="fa-triangle-exclamation"></i> Sex selection is not an appropriate substitute for variant testing, since carrier daughters may be mildly symptomatic.
- <i class="fa-triangle-exclamation"></i> Documented male somatic mosaicism means an apparently de novo case still carries a non-zero recurrence risk until parental mosaicism is excluded.

**Secondary prevention** (preventing complications rather than the disease): early EEG in infants carrying a known familial variant, to detect spasms before they become established; early occupational therapy for hand function; early speech therapy.

**Tertiary prevention**: seizure control, contracture prevention through physiotherapy, and educational and behavioural support.

<i class="fa-circle-xmark"></i> No prenatal or perinatal intervention has been shown to prevent or reduce the severity of the neurological phenotype. No prophylactic medication exists.

---

## 14. Other species and natural disease

<i class="fa-circle-xmark"></i> **No naturally occurring ARX disease is documented in any non-human species.** All animal phenotypes in the literature come from engineered alleles. There is no breed-associated condition, so no VBO term applies, and the veterinary relevance of this disorder is nil. <i class="fa-circle-xmark"></i> No zoonotic potential and no cross-species transmission, since the disease is genetic.

ARX orthologs from the Alliance of Genome Resources **[computational, curated]**:

| Species | NCBITaxon | Gene | Identifiers |
|---|---|---|---|
| Mouse | NCBITaxon:10090 | Arx | MGI:1097716, NCBI Gene 11878, chrX 41.05 cM |
| Rat | NCBITaxon:10116 | Arx | RGD:1562672, NCBI Gene 317268, Xq22 |
| Zebrafish | NCBITaxon:7955 | arxa, arxb | ZDB-GENE-990415-15, ZDB-GENE-121109-2 |
| Western clawed frog | NCBITaxon:8364 | arx | |
| African clawed frog | NCBITaxon:8355 | arx.L, arx.S | |
| Fruit fly | NCBITaxon:7227 | hbn (homeobrain), al (aristaless) | FBgn0008636, FBgn0000061 |
| Budding yeast | NCBITaxon:559292 | YHP1 | |

The *aristaless* name derives from the Drosophila mutant. The vertebrate gene retained the homeodomain and the OAR/aristaless domain and was redeployed for forebrain GABAergic development.

<i class="fa-triangle-exclamation"></i> Only two of these orthologs are mammalian. The yeast YHP1 and fly hbn/al calls reflect homeodomain homology rather than functional conservation of the disease mechanism, so useful disease modelling is confined to mouse, rat and zebrafish.

**Comparative pathology.** The mouse null recapitulates the human null phenotype closely, including the forebrain and testis components ([PMID: 12379852](https://pubmed.ncbi.nlm.nih.gov/12379852/)) **[mouse, human]**: "Male embryonic mice with mutations in the X-linked aristaless-related homeobox gene (Arx) developed with small brains due to suppressed proliferation and regional deficiencies in the forebrain." The pancreatic component is shared: human ARX-null pancreas lacks glucagon- and pancreatic-polypeptide-producing cells ([PMID: 20538404](https://pubmed.ncbi.nlm.nih.gov/20538404/)) **[human]**, matching the known role of ARX in CL:0000171 (pancreatic A cell) specification.

**Evolutionary conservation.** The homeodomain is conserved from Drosophila to human. Combined with the gnomAD constraint (LOEUF 0.205), this indicates strong purifying selection on ARX function over more than 600 million years.

---

## 15. Model organisms

Mouse is the only informative model system. The Alliance of Genome Resources lists 204 Arx allele records, of which **15 are named engineered alleles**: MGI:2429693 (tm1Kki), MGI:4359175 (tm2Kki), MGI:4359176 (tm3Kki), MGI:4359177 (tm4Kki), MGI:5559563 (tm5Kki), MGI:6472870 (tm6Kki), MGI:6472873 (tm7Kki), MGI:2679972 (tm1Pgr), MGI:3803178 (tm1Gldn), MGI:7522369 (tm1.1Gldn), MGI:4353222 (tm1.1Jno), MGI:6195852 (tm1.1Ics), MGI:7295519 (em1Gpt), MGI:8364231 (em2Gpt), MGI:7432849 (em1Sjm). Eight carry phenotype annotations and seven carry disease annotations.

| Model | Type | Phenotype | Maps to | Evidence |
|---|---|---|---|---|
| *Arx* null | Knockout | Small brain, suppressed proliferation, aberrant GABAergic migration, abnormal testicular differentiation, neonatal lethality | MONDO:0010268 (X-linked lissencephaly with abnormal genitalia) | [PMID: 12379852](https://pubmed.ncbi.nlm.nih.gov/12379852/) |
| Arx(GCG)7 (PA1) | Knock-in | Impaired learning and memory, reduced activity, increased anxiety, reduced sociability; myoclonic seizures in 70 percent of males from P18 | West syndrome / ISSX end | [PMID: 28602636](https://pubmed.ncbi.nlm.nih.gov/28602636/) |
| Arx432-455dup24 (PA2) | Knock-in | Same behavioural profile, milder; seizures in 80 percent from P19 | Partington / ISSX boundary | [PMID: 28602636](https://pubmed.ncbi.nlm.nih.gov/28602636/) |
| Arx dup24 (tm1.1Ics) | Humanised knock-in | Hyperactivity, stereotypies, altered contextual fear memory, **reaching and grasping defect** | **Partington hand phenotype** | [PMID: 29659809](https://pubmed.ncbi.nlm.nih.gov/29659809/) |
| *Dlx5/6-CRE* conditional | Conditional | Infantile-spasm-like seizures in males; seizures in ~50 percent of heterozygous females | Branch B; carrier-female phenotype | [PMID: 19439424](https://pubmed.ncbi.nlm.nih.gov/19439424/) |
| Gad2-Cre, Nkx2.1-Cre conditionals | Conditional | Perinatal lethality, reduced interneuron density, preferential parvalbumin loss | Interneuron lineage specificity | [PMID: 41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/) |

<i class="fa-circle-check"></i> **What the models capture.** The interneuron migration defect, the calbindin-positive deficit, the excitatory/inhibitory imbalance, the epilepsy, the behavioural deficit, and the regional specificity of the expansion allele. The two polyalanine knock-ins reproduce the human severity ordering ([PMID: 28602636](https://pubmed.ncbi.nlm.nih.gov/28602636/)): "Both strains were found to have impaired learning and memory, reduced activity, increased anxiety and reduced sociability; with PA1 mice generally displaying greater behavioural deficits in keeping with the more severe phenotype reported in patients." The humanised dup24 line gives the only animal correlate of the pathognomonic hand phenotype ([PMID: 29659809](https://pubmed.ncbi.nlm.nih.gov/29659809/)): "In addition, Arxdup24/0 males had fine motor defects with alteration of reaching and grasping abilities."

<i class="fa-circle-check"></i> **The lineage experiment is the strongest causal result in the field** ([PMID: 41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/)): "We previously demonstrated that the loss of Arx in the mouse ganglionic eminence, the birthplace of cINs, is associated with seizures, whereas its loss in cortical excitatory neuron progenitor cells results in structural anomalies but no seizures."

<i class="fa-triangle-exclamation"></i> **What the models do not capture.** No mouse shows dystonia as a clinically recognisable sign. None shows dysarthria, which is not assessable in mouse. None shows adult parkinsonian features. Mice show myoclonic seizures in 70 to 80 percent of males whereas only about 30 percent of Partington patients have seizures. The core human motor phenotype therefore lacks a validated animal readout, which is the main obstacle to preclinical development for the movement disorder as opposed to the epilepsy.

**Other systems.** Zebrafish *arxa*/*arxb* and Drosophila *hbn*/*al* inform gene function and evolutionary conservation but are not disease models. <i class="fa-circle-xmark"></i> No patient-derived iPSC line, organoid model, large-animal model or non-human primate model has been reported for this disease.

**Resources.** MGI and the Alliance of Genome Resources hold the mouse alleles; RGD, ZFIN and FlyBase hold the orthologs.

---

## Key findings in brief

| # | Finding | Status |
|---|---|---|
| F1 | Universal intellectual disability (38/38) with focal hand dystonia 62 percent, dysarthria 54 percent, seizures 30 percent | <i class="fa-circle-check"></i> Confirmed |
| F2 | ARX allelic series: 59 percent of 44 mutations are polyalanine expansions; expansions give non-malformation phenotypes, truncating and homeodomain alleles give malformation | <i class="fa-circle-check"></i> Confirmed |
| F3 | Mechanism is protein reduction and selective 40-50 percent calbindin interneuron loss, not aggregation | <i class="fa-circle-check"></i> Confirmed |
| F4 | ARX is under near-complete loss-of-function constraint (pLI 0.99994, LOEUF 0.205), so no carrier screening basis and no protective alleles | <i class="fa-circle-check"></i> Confirmed |
| F5 | Only levodopa and baclofen help mildly; estradiol prevents seizures in mice without rescuing cognition | <i class="fa-circle-check"></i> Confirmed |
| F6 | Complete identifier and ontology cross-reference map assembled | <i class="fa-circle-check"></i> Confirmed |
| F7 | The lesion is loss of the TLE1 corepressor interface, which resolves the aggregation contradiction | <i class="fa-circle-check"></i> Confirmed |
| F8 | 15 engineered mouse alleles; conditional deletion separates seizures (interneuron lineage) from malformation (excitatory lineage) | <i class="fa-circle-check"></i> Confirmed |
| F9 | Carrier females are not uniformly unaffected; fragment analysis required over sequencing | <i class="fa-circle-check"></i> Confirmed |
| F10 | Orphanet prevalence under 1 per 1,000,000; zero disease-specific clinical trials | <i class="fa-circle-check"></i> Confirmed |
| F11 | The identical dup24 allele produces both West and Partington phenotypes within single families | <i class="fa-circle-check"></i> Confirmed |
| F12 | PA1 expansions bias toward infantile spasms, PA2 toward Partington; no experimental ARX structure exists | <i class="fa-circle-check"></i> Confirmed |

### Hypotheses refuted or not supported

| Claim | Status | Basis |
|---|---|---|
| Polyalanine aggregation is the pathogenic mechanism at physiological expression | <i class="fa-circle-xmark"></i> Refuted | No aggregates in knock-in mice ([PMID: 24122442](https://pubmed.ncbi.nlm.nih.gov/24122442/)); aggregation seen only on overexpression ([PMID: 15533998](https://pubmed.ncbi.nlm.nih.gov/15533998/)) |
| Polyalanine tract length is a simple quantitative determinant | <i class="fa-circle-xmark"></i> Refuted | Contractions are benign polymorphisms ([PMID: 21204226](https://pubmed.ncbi.nlm.nih.gov/21204226/)) |
| Partington syndrome is a distinct genetic entity from West syndrome | <i class="fa-circle-xmark"></i> Refuted | One allele gives both, within families ([PMID: 12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/)) |
| A meaningful levodopa-responsive dopaminergic deficiency underlies the dystonia | <i class="fa-circle-xmark"></i> Not supported | Benefit is mild ([PMID: 41025404](https://pubmed.ncbi.nlm.nih.gov/41025404/)); antiparkinsonian response poor despite reduced DAT signal ([PMID: 36816814](https://pubmed.ncbi.nlm.nih.gov/36816814/)) |
| The developmental lesion can be rescued pharmacologically after birth | <i class="fa-circle-xmark"></i> Not supported | Neither estradiol nor corticotropin alters the apoptosis wave ([PMID: 32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/)); estradiol window closes at P30 ([PMID: 24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/)) |
| An innate immune or inflammatory process contributes | <i class="fa-circle-xmark"></i> Refuted | No innate immune activation detected in mutant cortex ([PMID: 32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/)) |

---

## Mechanistic model and interpretation

One gene produces at least ten named clinical entities. The organising principle is that ARX function is required in two separate lineages with different thresholds, and the allele determines which thresholds are crossed.

In the dorsal telencephalon, ARX supports progenitor proliferation and radial migration. Only a near-total loss of function crosses that threshold, which is why lissencephaly and agenesis of the corpus callosum appear with truncating alleles and homeodomain missense, and never with polyalanine expansions. In the ventral telencephalon, ARX acts with TLE1 to repress *Lmo1*, *Ebf3*, *Shox2* and to drive *Kdm5c*, and this is sensitive to a partial loss. The PA2 expansion breaks exactly that interface while leaving the homeodomain and dorsal function intact. The result is an interneuron disease on a structurally normal brain.

The mild clinical label follows from where the lesion stops. Partington patients are not spared because the molecular defect is small. They are spared the malformation because the defect is regionally confined. Within the confined region the defect is substantial: 40 to 50 percent of calbindin interneurons never arrive.

Three observations constrain how the model can be used clinically.

First, the same allele gives different syndromes. Tract position (PA1 versus PA2) sets a bias, but the identical dup24 produces West syndrome in one brother and Partington syndrome in another. Something downstream of the allele, modifier loci or stochastic developmental variation, decides which output dominates. No modifier has been mapped, so this is prediction-limiting.

Second, epilepsy and cognition come apart. The estradiol experiments show seizure rescue with no cognitive rescue, and behavioural deficits that precede seizure onset. The cognitive phenotype is therefore not a consequence of the epilepsy. It is the direct consequence of the interneuron deficit established before birth. Treating seizures is worth doing on its own terms and will not improve cognition.

Third, the dystonia is the least explained part of the phenotype. It is the most clinically distinctive sign, called near-pathognomonic, and it is the one step in the causal chain that is inferred rather than demonstrated. No mouse model shows dystonia. The link from a cortical and striatal interneuron deficit to a task-induced hand movement disorder is plausible and untested.

| Lineage | ARX requirement | Threshold crossed by | Clinical result |
|---|---|---|---|
| Dorsal pallium, excitatory progenitors | Proliferation, radial migration | Null, truncating, homeodomain missense | Lissencephaly, ACC, ambiguous genitalia |
| Ganglionic eminence, GABAergic lineage | TLE1-dependent repression, tangential migration | Polyalanine expansion (partial), and all more severe alleles | Interneuron deficit, seizures, intellectual disability, dystonia |

---

## Evidence base

### Human clinical evidence

| PMID | Contribution | Relation to findings |
|---|---|---|
| [3177452](https://pubmed.ncbi.nlm.nih.gov/3177452/) | Original 1988 delineation, three-generation family, 10 affected males, Xpter-Xp21 linkage | Defines the triad and the inheritance pattern |
| [7943040](https://pubmed.ncbi.nlm.nih.gov/7943040/) | Linkage refinement to DXS989, lod 3.01 | Enabled positional identification of ARX; also the source of the "may be progressive" claim |
| [12376938](https://pubmed.ncbi.nlm.nih.gov/12376938/) | Two brothers, detailed neurology | Characterises the movement disorder as non-progressive extrapyramidal, contradicting PMID:7943040 |
| [12376946](https://pubmed.ncbi.nlm.nih.gov/12376946/) | Two dup24 families re-reviewed | <i class="fa-circle-check"></i> Direct demonstration that one allele gives both West and Partington phenotypes |
| [24528893](https://pubmed.ncbi.nlm.nih.gov/24528893/) | 27 patients, 12 families, deep motor phenotyping | Defines the hand-grip sign and distal motor apraxia without primary motor impairment |
| [41025404](https://pubmed.ncbi.nlm.nih.gov/41025404/) | Systematic review plus 2 cases, blinded dystonia protocol | The only systematic treatment evidence |
| [16235064](https://pubmed.ncbi.nlm.nih.gov/16235064/), [21204215](https://pubmed.ncbi.nlm.nih.gov/21204215/) | European XLMR Consortium screens, 354 families | Ascertainment-dependent diagnostic yield |
| [21204226](https://pubmed.ncbi.nlm.nih.gov/21204226/) | Two girls with inherited tract contraction | <i class="fa-circle-xmark"></i> Establishes contractions as benign, refuting a pure length model |
| [24727054](https://pubmed.ncbi.nlm.nih.gov/24727054/) | Mosaic male with c.431_454dup24 | Mosaicism and the fragment-analysis requirement |
| [41153441](https://pubmed.ncbi.nlm.nih.gov/41153441/) | Four-generation Cypriot family found by re-inspecting dark chrX regions | Shows why standard NGS pipelines miss this variant |
| [36816814](https://pubmed.ncbi.nlm.nih.gov/36816814/) | Adult with p.(Pro187dup), reduced DAT signal | Raises an adult nigrostriatal component; single case |
| [20538404](https://pubmed.ncbi.nlm.nih.gov/20538404/) | ARX-null human pancreas pathology | Confirms the pancreatic role of ARX in null alleles |
| [20506206](https://pubmed.ncbi.nlm.nih.gov/20506206/), [16806828](https://pubmed.ncbi.nlm.nih.gov/16806828/) | Reviews of the allelic series | Mutation spectrum, pleiotropy, the PA1/PA2 tract-position rule |

### Model organism evidence

| PMID | System | Contribution |
|---|---|---|
| [12379852](https://pubmed.ncbi.nlm.nih.gov/12379852/) | *Arx* null mouse | The XLAG model; forebrain and testis phenotype |
| [24122442](https://pubmed.ncbi.nlm.nih.gov/24122442/) | PA1 and PA2 knock-in mice | <i class="fa-circle-xmark"></i> No aggregates; protein reduction; *Lmo1* derepression timing tracks severity |
| [22108177](https://pubmed.ncbi.nlm.nih.gov/22108177/) | Expanded Arx, dorsal vs ventral | <i class="fa-circle-check"></i> The TLE1 cofactor-loss mechanism that resolves the contradiction |
| [28627419](https://pubmed.ncbi.nlm.nih.gov/28627419/) | Both expansion strains, newborn cortex | 40-50 percent calbindin deficit (p=0.024 PA2, p=0.011 PA1), ex vivo migration assay p=0.0002 |
| [29659809](https://pubmed.ncbi.nlm.nih.gov/29659809/) | Humanised dup24 mouse | Transcriptome, E/I imbalance, reaching and grasping defect |
| [28602636](https://pubmed.ncbi.nlm.nih.gov/28602636/) | PA1 and PA2 strains | Behavioural profile and the 70/80 percent seizure penetrance |
| [19439424](https://pubmed.ncbi.nlm.nih.gov/19439424/) | Dlx5/6-CRE conditional | Carrier-female seizures in mouse and human |
| [41630162](https://pubmed.ncbi.nlm.nih.gov/41630162/) | scRNA-seq plus ChIP-seq, conditional mutants | Lineage dissection separating seizures from malformation |
| [18509041](https://pubmed.ncbi.nlm.nih.gov/18509041/) | In utero knockdown | Premature cell-cycle exit and migration failure |
| [18799476](https://pubmed.ncbi.nlm.nih.gov/18799476/), [22355284](https://pubmed.ncbi.nlm.nih.gov/22355284/) | Target identification | *Lmo1*, *Ebf3*, *Shox2*; ~1000 bound promoters, 14-gene interneuron shortlist |
| [23246292](https://pubmed.ncbi.nlm.nih.gov/23246292/) | ARX-KDM5C regulatory path | The chromatin arm of the mechanism |
| [24452264](https://pubmed.ncbi.nlm.nih.gov/24452264/), [33711494](https://pubmed.ncbi.nlm.nih.gov/33711494/) | Estradiol trials in mice | The P30 window; <i class="fa-circle-check"></i> seizure/cognition dissociation |
| [32033960](https://pubmed.ncbi.nlm.nih.gov/32033960/) | Apoptosis and inflammation profiling | <i class="fa-circle-xmark"></i> No innate immune activation; apoptosis not rescued by E2 or ACTH |
| [14992814](https://pubmed.ncbi.nlm.nih.gov/14992814/) | Arx neuroanatomical distribution | GABAergic localisation in developing and adult brain |

### In vitro and computational evidence

[PMID: 15533998](https://pubmed.ncbi.nlm.nih.gov/15533998/) (overexpression aggregation, superseded as a disease mechanism), [PMID: 22252899](https://pubmed.ncbi.nlm.nih.gov/22252899/) (DNA binding of homeodomain mutants). Database queries on 2026-12-11: EBI OLS4 (MONDO, ORDO, HP, GO, CL, UBERON, CHEBI, NCIT term resolution), JAX HPO annotation API, NCBI E-utilities (ClinVar, Gene), gnomAD GraphQL, UniProt, AlphaFold, RCSB PDB search, Alliance of Genome Resources, ClinicalTrials.gov API v2.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **No prospective natural history cohort exists.** Every prognostic statement is reconstructed from case series totalling fewer than 50 well-characterised males. Life expectancy, mortality and functional outcome figures are inferences, not measurements.

<i class="fa-triangle-exclamation"></i> **The HPO frequency denominators come largely from one source publication.** The confidence intervals given are wide and the underlying cases are not independent of the ascertainment that defined the syndrome. A frequency of 62 percent for focal dystonia in a syndrome partly defined by focal dystonia is circular to an unknown degree.

<i class="fa-triangle-exclamation"></i> **The step from interneuron deficit to focal hand dystonia is inferred.** No model reproduces the dystonia, and no human neuropathology from a Partington syndrome brain has been published.

<i class="fa-triangle-exclamation"></i> **Mechanistic evidence is overwhelmingly mouse-derived.** No patient-derived iPSC interneuron study was identified. The human-specific aspects of interneuron development, which are substantial, are untested in this disease.

<i class="fa-triangle-exclamation"></i> **The Orphanet prevalence class measures label recognition, not genotype frequency.** Under 1 per 1,000,000 for the named syndrome sits against an estimated ARX mutation rate of 1 in 12,000 live male births. The two numbers answer different questions and should not be used interchangeably.

<i class="fa-triangle-exclamation"></i> **Variant nomenclature is inconsistent across the literature.** c.428_451dup24, c.429_452dup24, c.431_454dup24 and c.441_464dup all denote the same event. This complicates literature aggregation and database curation and has probably caused double-counting in mutation tallies.

<i class="fa-circle-question"></i> **Open questions.** No modifier locus is mapped. No quality of life instrument has been applied. No experimental ARX structure exists, so homeodomain missense interpretation lacks structural anchoring. Whether the dystonia progresses through childhood is unresolved. Whether the adult nigrostriatal finding generalises beyond one case is unknown.

---

## Proposed follow-up experiments

<i class="fa-flask"></i> **1. Genotype-first phenotyping cohort.** Recall every carrier of c.428_451dup24 identified in epilepsy and intellectual disability panels across several centres, and phenotype them uniformly for hand dystonia, dysarthria and cognition. This is the only way to get an unbiased estimate of Partington phenotype penetrance at a fixed allele, and it directly addresses the circularity in the current frequency data. It also provides the denominator needed to reconcile the prevalence discrepancy.

<i class="fa-dna"></i> **2. Modifier mapping in discordant families.** Whole genome sequencing of dup24 families with discordant phenotypes (one brother with infantile spasms, another with isolated intellectual disability). Small n, but a fixed causal allele with divergent outcomes is the cleanest possible design for modifier discovery.

<i class="fa-vial"></i> **3. Patient-derived iPSC MGE-patterned interneurons.** Differentiate dup24 and isogenic-corrected lines to MGE interneuron fate. Test whether the migration defect, the TLE1 interaction loss and the *LMO1*/*EBF3*/*SHOX2* derepression reproduce in human cells. This closes the largest evidence gap, which is that the entire mechanism rests on mouse.

<i class="fa-chart-line"></i> **4. Longitudinal kinematic hand tracking.** Quantitative motion capture of the hand-grip sign across childhood in a cohort of 15 to 20 affected males, measured annually. This settles the Frints versus Gedeon disagreement about progression and would give the first objective outcome measure for any future trial.

<i class="fa-microscope"></i> **5. Differential ChIP-seq in human dorsal versus ventral progenitors.** Wild-type versus expanded ARX in matched human neural progenitors patterned to dorsal and ventral fates, with TLE1 co-immunoprecipitation. This tests the regional-selectivity model directly in human cells rather than inferring it from mouse.

<i class="fa-brain"></i> **6. Build a dystonia readout.** The absence of any animal correlate of the dystonia blocks preclinical development for the most distinctive sign. Fine-grained forelimb kinematic analysis in the humanised dup24 mouse, going beyond the reach-and-grasp scoring already reported, is the most direct route to one.

---

## Figures

- `plot_1.png`: Phenotype frequencies with Wilson score 95 percent confidence intervals.
- `plot_2.png`: gnomAD loss-of-function and missense constraint for ARX.
- `plot_3.png`: ARX protein domain architecture with mutation classes mapped onto it.
- `plot_4.png`: ARX allelic series severity gradient against residual protein function.
- `plot_5.png`: Causal chain from the dup24 allele to the clinical phenotype, with the dorsal/ventral branch point.

## Primary references

PMID:3177452, PMID:7943040, PMID:12376938, PMID:12376946, PMID:12379852, PMID:14631200, PMID:14992814, PMID:15533998, PMID:16235064, PMID:16762829, PMID:16806828, PMID:17613295, PMID:17641262, PMID:18509041, PMID:18799476, PMID:18975239, PMID:19439424, PMID:19507262, PMID:20506206, PMID:20538404, PMID:21204215, PMID:21204226, PMID:22108177, PMID:22252899, PMID:22355284, PMID:22642246, PMID:23246292, PMID:23622180, PMID:24122442, PMID:24452264, PMID:24528893, PMID:24727054, PMID:28602636, PMID:28627419, PMID:29659809, PMID:30088852, PMID:32033960, PMID:33711494, PMID:36816814, PMID:41025404, PMID:41153441, PMID:41630162.


## Artifacts

- [OpenScientist final report](Partington_Syndrome-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Partington_Syndrome-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Partington_Syndrome-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Partington_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 42 |
| On topic | 32 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 122 |
| Resolved | 100 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 21 |
| Terms whose name was checked | 99 |
| Terms named correctly | 98 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:559292` (1 mention) - the report calls it "Budding yeast"; NCBITaxon calls it **Saccharomyces cerevisiae S288C**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:309510` (3 mentions), reported as "OMIM"
- `ORPHA:94083` (2 mentions), reported as "Orphanet"
- `DOID:14744` (1 mention), reported as "DOID"
- `MedGen:163237` (1 mention), reported as "MedGen"
- `MGI:1097716` (1 mention)
- `RGD:1562672` (1 mention)
- `MGI:2429693` (1 mention), reported as "tm1Kki"
- `MGI:4359175` (1 mention), reported as "tm2Kki"
- `MGI:4359176` (1 mention), reported as "tm3Kki"
- `MGI:4359177` (1 mention), reported as "tm4Kki"
- `MGI:5559563` (1 mention), reported as "tm5Kki"
- `MGI:6472870` (1 mention), reported as "tm6Kki"
- `MGI:6472873` (1 mention), reported as "tm7Kki"
- `MGI:2679972` (1 mention), reported as "tm1Pgr"
- `MGI:3803178` (1 mention), reported as "tm1Gldn"
- `MGI:7522369` (1 mention), reported as "tm1.1Gldn"
- `MGI:4353222` (1 mention), reported as "tm1.1Jno"
- `MGI:6195852` (1 mention), reported as "tm1.1Ics"
- `MGI:7295519` (1 mention), reported as "em1Gpt"
- `MGI:8364231` (1 mention), reported as "em2Gpt"
- `MGI:7432849` (1 mention), reported as "em1Sjm"