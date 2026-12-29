---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T07:05:54.118705'
end_time: '2026-12-07T08:10:23.410711'
duration_seconds: 3869.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 27 Without Anosmia
  mondo_id: MONDO:0030684
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:619755
  synonyms: HH27
provider_config:
  timeout: 6600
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
    timeout: 6600
provider_instance_url: https://www.openscientist.io
provider_job_id: 2cbb3b3a-63d9-4c44-ae53-c5216c7c84bd
provider_job_url: https://www.openscientist.io/job/2cbb3b3a-63d9-4c44-ae53-c5216c7c84bd
run_metadata:
  job_id: 2cbb3b3a-63d9-4c44-ae53-c5216c7c84bd
citation_count: 24
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 62
  not_found: 1
  obsolete: 1
  unverifiable: 7
  confabulation_rate: 0.016
  labels_checked: 9
  labels_matching: 5
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0030684
    reported_labels:
    - MONDO
    ontology_label: hypogonadotropic hypogonadism 27 without anosmia
  labels_variant: 3
  unresolved_terms:
  - CL:0004028
  obsolete_terms:
  - term_id: NCIT:C861
    ontology_label: Testolactone (Therapeutic)
  unresolvable_prefixes:
  - OMIM
  - MGI
  - GARD
  - UMLS
  - RGD
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 11
artifact_sources:
  openscientist_artifacts_zip: 11
artifacts:
- filename: final_report.html
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 27 Without Anosmia
- **MONDO ID:** MONDO:0030684 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:619755
- **Synonyms:** HH27
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 27 Without Anosmia** covering all of the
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

# Hypogonadotropic hypogonadism 27 without anosmia (HH27)

**MONDO:0030684 | OMIM:619755 | causal gene NHLH2 (HGNC:7818)**

---

## Summary

Hypogonadotropic hypogonadism 27 without anosmia is caused by biallelic loss-of-function variants in **NHLH2** (nescient helix-loop-helix 2, HGNC:7818, OMIM \*162361, cytoband 1p13.1), a 135-amino-acid class II basic helix-loop-helix transcription factor expressed in hypothalamic neurons. The research template listed the causal gene as "not recorded". The gene is NHLH2, established by Topaloglu and colleagues in 2022 ([PMID: 35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/)) and recorded in OMIM 619755 as an autosomal recessive relationship with provisional status, marked by the "?" prefix because only one homozygous patient has been described.

The disease is defined by a single published family. A 19-year-old Turkish man, born to first-cousin parents, was homozygous for NM_005599.3:c.235C>T p.(Arg79Cys) and presented with absent puberty, low LH and FSH, a blunted response to GnRH stimulation, a normal sense of smell, and obesity that began at age 12 to 13. His unaffected parents and sister were heterozygous. Arg79 sits in the invariant basic DNA-contacting region of the bHLH domain. The variant abolishes NHLH2 binding to the MC4R promoter and reduces transactivation of the KISS1 promoter, which gives the disease two mechanistic arms: a reproductive arm running through kisspeptin and GnRH neurons, and a metabolic arm running through leptin, PC1/3 and melanocortin signalling. The same transcription factor joins energy status to reproductive competence, which is why absent puberty and adolescent-onset obesity appear in the same patient.

Evidence for this entity is asymmetric and that asymmetry should be carried into any knowledge-base entry. The human clinical evidence is n = 1, and no NHLH2 single-nucleotide variant is currently classified pathogenic in ClinVar. The supporting evidence from the Nhlh2-null mouse (73 MGI phenotype annotations covering both arms with no olfactory phenotype), from in vitro promoter assays, from 7-species conservation of Arg79, and from gnomAD constraint showing an absence of haploinsufficiency (pLI 0.0027) is substantial and internally consistent. Five quantitative analyses were run during this investigation: cross-species conservation of the bHLH domain, population constraint and carrier-frequency modelling, regional missense depletion within the protein, mouse-to-human phenotype concordance scoring, and tissue expression retrieval. All five point the same way.

---

## Key findings

### F001. HH27 is caused by biallelic inactivating NHLH2 variants

OMIM 619755 lists NHLH2 as the causal gene with autosomal recessive inheritance and provisional status. Topaloglu and colleagues exome-screened 354 Turkish probands with idiopathic hypogonadotropic hypogonadism and found one 19-year-old man homozygous for p.Arg79Cys. The variant was absent from Turkish controls and from public databases, and segregated with disease in the consanguineous pedigree.

Two functional assays establish the variant as inactivating. The paper states: *"In vitro heterologous expression studies demonstrated that the variant p.R79C impairs Nhlh2 binding to the Mc4r promoter. Furthermore, p.R79C and other variants show impaired transactivation of the human KISS1 promoter."* ([PMID: 35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/)). The same report concludes: *"These are the first inactivating human variants that support NHLH2's critical role in human puberty and body weight control. Failure to carry out this function results in the absence of pubertal development and late-onset obesity in humans."*

UniProt Q02577 annotates three natural variants to HH27: p.Ala9Leu, p.Val31Met and p.Arg79Cys, all currently "uncertain significance". p.Ala9Leu requires two nucleotide substitutions and appears in ClinVar as two separate alleles. The p.Val31Met patient also carries KISS1 and PROKR2 variants, so that case is oligogenic and does not establish monogenic causality on its own.

### F002. Arg79 is invariant across vertebrates and lies in the basic DNA-binding region

Seven vertebrate NHLH2 orthologs were aligned to human coordinates: human Q02577, mouse Q64221, rat D4A265, chicken A0A3Q2TV70, *Xenopus tropicalis* A0A8J1J342, zebrafish Q6P0A8 and fugu H2S7Z4. Arg79 is identical in 7 of 7 species. The two other reported variant positions are less conserved: Ala9 in 5 of 7, Val31 in 4 of 7. Mean per-residue identity to human across the bHLH domain (residues 77 to 129) is 0.880, versus 0.697 across the N-terminal disordered region (residues 1 to 76), Mann-Whitney U = 1880, p = 2.0e-7.

Arg79 falls inside the UniProt-annotated basic-residue stretch at 68 to 80, immediately N-terminal to helix 1 of the bHLH fold. In a class II bHLH factor this is the segment that inserts into the major groove and contacts the E-box (CANNTG). Replacing an invariant arginine with cysteine there removes a direct base or phosphate contact, which explains the measured loss of MC4R promoter occupancy without needing to invoke misfolding or dimerisation failure. This supports ACMG criteria PM1 and PP3.

An independent in silico survey of NHLH2 missense variants reached the same regional conclusion: *"These 37 variants cluster around the basic-helix-loop-helix and DNA binding domains of the transcription factor"* ([PMID: 36834605](https://pubmed.ncbi.nlm.nih.gov/36834605/)).

{{figure:plot_1.png|caption=Per-residue identity of human NHLH2 to six vertebrate orthologs. The bHLH domain (77 to 129) and the basic region (68 to 80) are shaded. Arg79, the HH27 index variant position, is identical in all seven species; Ala9 and Val31 are not. Mean identity in the bHLH domain is 0.880 versus 0.697 in the N-terminal disordered region, Mann-Whitney p = 2.0e-7.}}

### F003. NHLH2 has two separable transcriptional outputs

**Reproductive arm.** NHLH2 transactivates the human KISS1 promoter, and p.Arg79Cys reduces that transactivation ([PMID: 35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/)). Nhlh2-null mice reproduce the human reproductive phenotype: *"Male Nhlh2-/- mice are microphallic, hypogonadal and infertile with alterations in circulating gonadotropins, a defect in spermatogenesis and a loss of instinctual male sexual behaviour."* ([PMID: 9090387](https://pubmed.ncbi.nlm.nih.gov/9090387/)). A developmental defect sits upstream of the hormonal one: *"We found that loss of Nscl-2 results in aberrant migration of GnRH neurons in Nscl-2 mutant mice causing a lineage switch of ectopically located GnRH neurons."* ([PMID: 23785158](https://pubmed.ncbi.nlm.nih.gov/23785158/)), a study that also reports reduced POMC neuron number in specific hypothalamic nuclei and visceral obesity. Female nulls show truncated estrus, prolonged proestrus, more than 50% reduction in hormone-stimulated lordosis quotient, and more than 50% fewer ovulated oocytes with age ([PMID: 15465527](https://pubmed.ncbi.nlm.nih.gov/15465527/)).

**Metabolic arm.** NHLH2 is downstream of leptin and works with STAT3 at the prohormone convertase promoter: *"Nhlh2 binds to E-box motifs found adjacent to STAT3 sites in the PC1/3 promoter both in vitro and in chromatin immunoprecipitation assays."* ([PMID: 18356286](https://pubmed.ncbi.nlm.nih.gov/18356286/)). Leptin-induced PC1/3 expression is abolished in null mice. The dosage relationship runs in both directions: arcuate lentiviral NHLH2 overexpression in mouse produced *"an 80% attenuation in body mass gain, reduced whole-body adiposity, increased brown adipose tissue temperature, reduced hypothalamic inflammation, and reduced liver steatosis"* ([PMID: 34675088](https://pubmed.ncbi.nlm.nih.gov/34675088/)). NHLH2 also transcriptionally regulates monoamine oxidase A and underlies motivated exercise behaviour ([PMID: 26196864](https://pubmed.ncbi.nlm.nih.gov/26196864/), [PMID: 32168170](https://pubmed.ncbi.nlm.nih.gov/32168170/)).

### F004. NHLH2 is the convergence point with Prader-Willi syndrome

NHLH2 protein and transcript are reduced in PWS patient iPSC-derived neurons: *"we found that protein and transcript levels of nescient helix loop helix 2 (NHLH2) and the prohormone convertase PC1 (encoded by PCSK1) were reduced in PWS patient induced pluripotent stem cell-derived (iPSC-derived) neurons"* ([PMID: 27941249](https://pubmed.ncbi.nlm.nih.gov/27941249/)). The same holds in fasted *Snord116* paternal-knockout mouse hypothalamus. The mechanism is post-transcriptional: SNORD116 binds a conserved interaction domain in the NHLH2 3'UTR, and *"the upregulation occurred through increased stability of the Nhlh2 mRNA in the 45 minutes immediately following transcription"* ([PMID: 33856031](https://pubmed.ncbi.nlm.nih.gov/33856031/)). A single-nucleotide change that weakens the predicted SNORD116:NHLH2 duplex reduces this stabilisation.

A separate regulatory element sits at the promoter: *"A single-exon transcript of the human nescient helix loop helix 2 (NHLH2) gene is flanked by the longest CA-repeat detected in a human protein-coding gene core promoter"* ([PMID: 32877896](https://pubmed.ncbi.nlm.nih.gov/32877896/)). The 21-repeat allele occurs at frequency 0.56 in Iranian controls and is depleted in late-onset neurocognitive disorder (p < 0.0001), with disease-only genotypes in 16 of 290 patients versus 0 of 365 controls (p < 0.0003). That association is neurocognitive, not reproductive, so the repeat is a modifier candidate rather than an HH27 risk allele.

HH27 sits at the monogenic end of a dosage-sensitive axis. Complete biallelic loss gives HH27; partial reduction of NHLH2 expression, as produced by SNORD116 loss in PWS, gives the overlapping PWS endocrine phenotype of central hypogonadism, obesity and reduced physical activity.

### F005. NHLH2 is not haploinsufficient, which matches recessive inheritance and predicts extreme rarity outside consanguinity

gnomAD v4 for ENSG00000177551 (GRCh38 chr1:115,836,377-115,843,917):

| Metric | Value |
|---|---|
| Observed / expected LoF | 7 / 7.28, o/e 0.96 (90% CI 0.55-1.81) |
| LOEUF | 1.81 |
| pLI | 0.0027 |
| LoF Z | 0.09 |
| Observed / expected missense | 155 / 194.0, o/e 0.80 |
| Missense Z | 1.19 |
| pLoF variants / cumulative AF | 22 / 1.85e-5 |
| pLoF homozygotes observed | 0 in ~730,000 exomes |

Carrier frequency for truncating alleles is 1 in 26,971. Under random mating the predicted biallelic birth prevalence is 3.4e-10, that is 1 in 2.9 billion. With first-cousin parents (F = 0.0625) it is 1.2e-6, that is 1 in 862,845, a **3,372-fold enrichment**.

Within the protein, gnomAD missense variants are depleted across residues 68 to 129, the basic region plus bHLH: 85 of 252 missense variants in 46% of the coding sequence, binomial p = 1e-4. That is purifying selection on the DNA-binding and dimerisation surface.

ClinVar holds 30 NHLH2 records: 19 uncertain significance, 2 likely benign, 8 pathogenic. <i class="fa-triangle-exclamation"></i> All 8 pathogenic entries are large multigenic 1p copy-number variants (VCV002685577, VCV001527270, VCV001047871, VCV000443336, VCV000442387, VCV000442386, VCV000154886, VCV000058084), not NHLH2 point variants. This is a trap for automated knowledge-base ingestion: those CNV classifications are not NHLH2-attributable. The index allele c.235C>T p.(Arg79Cys) is VCV001326288, uncertain significance, and is absent from gnomAD v4. The only gnomAD variants at codon 79 are p.Arg79His at AF 6.9e-7 and the synonymous p.Arg79= at AF 8.3e-6.

{{figure:plot_2.png|caption=Predicted HH27 birth prevalence from gnomAD v4 truncating alleles. Carrier frequency is 1 in 26,971. Random mating predicts 1 in 2.9 billion; first-cousin parentage (F = 0.0625) predicts 1 in 862,845, a 3,372-fold enrichment. The model uses truncating alleles only and therefore underestimates the true figure, since both reported patients carry missense alleles.}}

### F006. The complete HPO profile is eight terms, all from one patient, with anosmia explicitly excluded

HPO annotations for OMIM:619755, all sourced to [PMID: 35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/):

| HPO term | Phenotype | Frequency |
|---|---|---|
| HP:0008197 | Absence of pubertal development | 1/1 |
| HP:0030344 | Decreased circulating luteinizing hormone level | 1/1 |
| HP:0030341 | Decreased circulating FSH concentration | 1/1 |
| HP:0020159 | Reduced response to GnRH stimulation test | 1/1 |
| HP:0001513 | Obesity | 1/1 |
| HP:0003621 | Juvenile onset | 1/1 |
| HP:0000458 | Anosmia | **0/1, explicitly absent** |
| HP:0000007 | Autosomal recessive inheritance | n/a |

The 0/1 anosmia annotation distinguishes HH27 from the Kallmann forms of CHH and is the basis for "without anosmia" in the disease name. Every frequency is 1/1 from n = 1, so none are population frequencies. The knowledge-base entry should carry the phenotype set without the percentages.

The clinical course matters mechanistically. The patient was not obese as a child, gained weight from age 12 to 13, had BMI 27.2 at age 14 rising to 35.1 by 19, was **not hyperphagic**, and had a low activity level. Obesity here is a parallel output of the same transcriptional lesion, arriving alongside rather than before the pubertal failure, which rules out the reverse causation seen in functional hypogonadism of obesity. The absence of hyperphagia separates NHLH2 from the classic MC4R-pathway hyperphagic obesities and points towards reduced energy expenditure and reduced motivated activity as the driver.

### F007. The Nhlh2-null mouse reproduces both arms and predicts untested human features

The Alliance of Genome Resources returned **73 distinct phenotype statements across 118 allele and variant records** for MGI:97324.

| System | Count | Representative terms |
|---|---|---|
| Reproductive | 20 | absent testes, small testis, small penis, azoospermia, bilateral cryptorchism, decreased Leydig cell number, seminiferous tubule degeneration, absent seminal vesicle, male infertility, absent ovary, absent corpus luteum, impaired ovarian folliculogenesis, abnormal estrous cycle, delayed vaginal opening, early reproductive senescence, decreased litter size, small uterus |
| Endocrine | 3 | decreased circulating FSH, decreased circulating testosterone, decreased circulating estradiol |
| Adiposity and metabolism | 11 | obese, increased body weight, increased total body fat, increased percent body fat, increased white and abdominal adipose tissue, increased susceptibility to age-related obesity, decreased lean body mass, polyphagia, abnormal cholesterol homeostasis, decreased core body temperature |
| Skeletal | 3 | decreased bone mineral density, decreased bone mineral content, abnormal bone structure |
| Nervous system | 7 | ectopic neuron, decreased neuron number, increased neuron number, abnormal neuron morphology, abnormal voluntary movement, abnormal motor coordination |
| Other | remainder | preweaning lethality with incomplete penetrance, abnormal anogenital distance, small preputial gland, increased ALT and AST, increased spleen weight, decreased kidney weight |

Concordance against the 7-term human profile: **5 of 7 terms have a direct mouse counterpart**, 1 is partially supported (decreased LH, through the gonadotropin alterations in [PMID: 9090387](https://pubmed.ncbi.nlm.nih.gov/9090387/)), and 1 is untested in mouse (reduced response to GnRH stimulation, never assayed).

<i class="fa-circle-check"></i> **No olfactory bulb or olfactory function abnormality appears among the 73 annotations.** This concordant absence is the model-organism basis for the normosmic designation: Nhlh2 acts on GnRH neuron migration and on KNDy output without being required for olfactory bulb morphogenesis, unlike ANOS1, FGFR1 or CHD7.

Twenty mouse phenotypes have no human counterpart yet, because only one patient exists. These are predictions, not discrepancies: cryptorchidism, azoospermia, decreased Leydig cell number, decreased bone mineral density, polyphagia, decreased lean mass and early reproductive senescence should be specifically assessed in any future case.

{{figure:plot_3.png|caption=Mouse-to-human phenotype concordance for NHLH2. Left: each of the seven human HPO terms for HH27 against its Nhlh2-null mouse counterpart, with 5 recapitulated, 1 untested and 1 a concordant absence (anosmia, absent in both). Right: 20 further mouse phenotypes with no human counterpart yet, which are testable predictions for future patients.}}

### F008. The identifier set is sparse, with no Orphanet, ICD or MeSH code

EBI OLS4 query on MONDO:0030684 returned the label "hypogonadotropic hypogonadism 27 without anosmia", the single synonym HH27, and exactly four cross-references: GARD:0025611, MEDGEN:1810165, OMIM:619755, UMLS:C5676921. There is no Orphanet code, no ICD-10 or ICD-11 code, no MeSH descriptor, no DOID, and no textual definition in MONDO.

HH27 is nosologically young. It cannot be counted in administrative health data and has no rare-disease registry footprint. Coding in practice falls back on generic hypogonadotropic hypogonadism codes (ICD-10 E23.0 hypopituitarism, ICD-11 5A61 central hypogonadism), which must be stated as an inference rather than an assigned mapping.

### F009. All treatment evidence is extrapolated from CHH generally

No HH27-specific or NHLH2-specific trial, treatment series or guideline exists. The applicable framework comes from congenital hypogonadotropic hypogonadism. Dwyer, McDonald and Quinton 2024 state: *"Both pulsatile GnRH treatment and combined gonadotropin therapy effectively induce spermatogenesis in 75%-80% of males with CHH"* ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)), and that female CHH fertility outcomes on gonadotropin treatment are indistinguishable from reproductively normal women. Older series agree: 42 men, testicular volume doubled within 5 to 12 months, sperm induced in 54 of 57 courses, pregnancies in 26 of 36 courses ([PMID: 9758439](https://pubmed.ncbi.nlm.nih.gov/9758439/)); 8 of 9 men desiring fertility fathered a child on pulsatile GnRH ([PMID: 2122732](https://pubmed.ncbi.nlm.nih.gov/2122732/)); successful induction in previously failed cases ([PMID: 3055820](https://pubmed.ncbi.nlm.nih.gov/3055820/)).

The European Consensus Statement reports that about 10% to 20% of CHH patients show spontaneous recovery of reproductive function, and that anosmia is present in roughly 50% of CHH patients across more than 25 causal genes ([PMID: 26194704](https://pubmed.ncbi.nlm.nih.gov/26194704/)). A Chinese expert consensus lists more than 50 genes with at least 20% of cases oligogenic ([PMID: 37312458](https://pubmed.ncbi.nlm.nih.gov/37312458/)), and a case series puts recognised digenic or oligogenic transmission at 1.5% to 15% ([PMID: 37108593](https://pubmed.ncbi.nlm.nih.gov/37108593/)).

For the obesity arm, setmelanotide is FDA approved only for POMC, PCSK1 and LEPR deficiency and for Bardet-Biedl syndrome, with at least 10% body-weight reduction at one year and adverse events of injection-site reaction 96%, skin hyperpigmentation 78%, nausea 56%, headache 41%, diarrhoea 37% ([PMID: 36311304](https://pubmed.ncbi.nlm.nih.gov/36311304/)). A real-world cohort of 17 patients achieved about 20% weight reduction within the first year, with hunger down 62% and food craving down 41% over a mean 14.4 months ([PMID: 40897637](https://pubmed.ncbi.nlm.nih.gov/40897637/)). NHLH2 sits transcriptionally upstream of two of the three approved monogenic indications, so an MC4R agonist acts downstream of the lesion. Two arguments caution against assuming benefit: the index patient was not hyperphagic, and hyperphagia reduction is how setmelanotide produces weight loss in approved indications; and heterozygote use has produced disappointing results in POMC and LEPR ([PMID: 37092539](https://pubmed.ncbi.nlm.nih.gov/37092539/), [PMID: 39561769](https://pubmed.ncbi.nlm.nih.gov/39561769/)).

### F010. NHLH2 expression is brain-enriched and the protein is nucleoplasmic

Human Protein Atlas for ENSG00000177551: RNA tissue specificity "Group enriched", RNA tissue distribution "Detected in some", tissue-specific nTPM brain 6.6, skin 3.1, esophagus 2.2, retina 1.9, RNA brain regional specificity "Low region specificity", subcellular location "Nucleoplasm" and "Nuclear bodies". Absolute levels are low everywhere, which matches a transcription factor confined to a small neuronal population and diluted in bulk tissue. The low regional specificity across brain regions does not contradict restricted hypothalamic function, since arcuate KNDy and POMC neurons are a tiny fraction of any bulk brain sample. Functional localisation comes from mouse work instead.

The anatomical footprint of HH27 is narrow. Nothing in the expression data suggests olfactory involvement, which fits the normosmic designation, and the absence of meaningful expression in liver, muscle, kidney or heart argues against systemic organ complications beyond those secondary to sex steroid deficiency and obesity.

---

## Mechanistic model

### Causal chain

1. **Biallelic inactivating NHLH2 variants** (c.235C>T p.Arg79Cys in the index case) **cause** a homozygous amino-acid substitution at an invariant arginine. *Demonstrated: human clinical, PMID 35066646.*
2. The substitution **places a cysteine at position 79 inside the basic DNA-contacting region (residues 68 to 80)**, which **abolishes sequence-specific contact with E-box (CANNTG) elements** while leaving the dimerisation surface intact. *Demonstrated in vitro by ChIP on the MC4R promoter; the structural interpretation is inferred from UniProt domain annotation and 7-species conservation, since no NHLH2 structure exists in the PDB.*
3. Loss of E-box occupancy **results in loss of NHLH2 transcriptional output in hypothalamic neurons**, where the protein is nuclear. *Demonstrated in vitro and in mouse.*

   **Branch point.** NHLH2 target genes fall into two programmes.

**Branch A, reproductive.**

4a. Loss of NHLH2 **reduces transactivation of the KISS1 promoter** in arcuate KNDy neurons and, separately, **disrupts GnRH neuron migration** with a lineage switch of the ectopic neurons. *In vitro luciferase (PMID 35066646) and model organism (PMID 23785158).*

5a. Reduced kisspeptin drive onto GnRH neurons, combined with fewer correctly positioned GnRH neurons, **results in deficient pulsatile GnRH release into the hypophyseal portal circulation at the median eminence**. *Inferred in humans, supported in mouse.*

6a. Deficient GnRH pulses **cause** failure of pituitary gonadotropes to secrete LH and FSH, giving low basal values and a blunted response to exogenous GnRH. *Demonstrated: human clinical, 1/1.*

7a. Absent gonadotropin drive **causes** absent gonadal steroidogenesis and gametogenesis: absence of pubertal development in the patient, and microphallus, cryptorchidism, azoospermia and infertility in the mouse.

**Branch B, metabolic.**

4b. Loss of NHLH2 **removes the STAT3:NHLH2 heterodimer from E-boxes adjacent to STAT3 sites in the PCSK1 promoter** and **abolishes NHLH2 binding to the MC4R promoter**. Leptin-induced PC1/3 expression is lost in null mice. *Model organism and in vitro, PMIDs 18356286, 35066646.*

5b. Reduced PC1/3 **reduces proteolytic processing of POMC to alpha-MSH** in arcuate POMC neurons; the conditional model also shows fewer POMC neurons with visceral obesity. *Model organism.*

6b. Reduced alpha-MSH plus reduced MC4R transcription **weakens melanocortin satiety and thermogenic tone**, and loss of Nhlh2 regulation of MAO-A **reduces motivated physical activity**. *Model organism.*

7b. Reduced energy expenditure with intact or near-normal intake **causes** post-pubertal weight gain: BMI 27.2 at 14 rising to 35.1 at 19, without hyperphagia. *Human clinical, 1/1.*

**Inferred cross-talk.** Sex steroid deficiency reduces lean mass and resting energy expenditure, which would worsen branch B; obesity raises leptin and aromatase activity, which would further perturb branch A. Neither direction has been measured in an NHLH2 patient. Both arms are unified by leptin, which is the upstream signal for NHLH2 transcription and also permits pubertal onset, so a single transcription factor sits at the node where energy status is translated into reproductive competence.

**Why olfaction is spared.** NHLH2 acts on GnRH neuron migration after the neurons have left the olfactory placode, and no olfactory phenotype appears among 73 mouse annotations. This is the mechanistic basis for "without anosmia", in contrast with ANOS1, FGFR1, SEMA3A or CHD7, where the olfactory and GnRH defects share a developmental origin.

```dot
digraph hh27 {
  rankdir=LR;
  "Biallelic NHLH2\np.Arg79Cys" -> "Cys at invariant Arg79\nin basic region 68-80";
  "Cys at invariant Arg79\nin basic region 68-80" -> "Loss of E-box\n(CANNTG) binding";
  "Loss of E-box\n(CANNTG) binding" -> "Reduced KISS1\ntransactivation";
  "Loss of E-box\n(CANNTG) binding" -> "Aberrant GnRH\nneuron migration";
  "Loss of E-box\n(CANNTG) binding" -> "Loss of STAT3:NHLH2\nat PCSK1 promoter";
  "Loss of E-box\n(CANNTG) binding" -> "Loss of MC4R\npromoter binding";
  "Loss of E-box\n(CANNTG) binding" -> "Reduced MAO-A\nmotivated activity";
  "Reduced KISS1\ntransactivation" -> "Deficient pulsatile\nGnRH release";
  "Aberrant GnRH\nneuron migration" -> "Deficient pulsatile\nGnRH release";
  "Deficient pulsatile\nGnRH release" -> "Low LH and FSH\nblunted GnRH test";
  "Low LH and FSH\nblunted GnRH test" -> "Absent pubertal\ndevelopment HP:0008197";
  "Loss of STAT3:NHLH2\nat PCSK1 promoter" -> "Reduced PC1/3\nPOMC to alpha-MSH";
  "Reduced PC1/3\nPOMC to alpha-MSH" -> "Weak melanocortin\nsatiety tone";
  "Loss of MC4R\npromoter binding" -> "Weak melanocortin\nsatiety tone";
  "Reduced MAO-A\nmotivated activity" -> "Weak melanocortin\nsatiety tone";
  "Weak melanocortin\nsatiety tone" -> "Obesity from age 12-13\nHP:0001513";
  "Absent pubertal\ndevelopment HP:0008197" -> "Obesity from age 12-13\nHP:0001513" [style=dashed, label="inferred\ncross-talk"];
  "Leptin" -> "Loss of E-box\n(CANNTG) binding" [style=dashed, label="upstream input"];
  "SNORD116 (PWS)" -> "Biallelic NHLH2\np.Arg79Cys" [style=dashed, label="mRNA stability"];
}
```

{{figure:plot_4.png|caption=HH27 causal chain from the biallelic NHLH2 lesion through the branch point into the reproductive and metabolic arms, with dashed links marking inferred steps. Lower panels give NHLH2 tissue expression from the Human Protein Atlas (brain nTPM 6.6, group enriched) and the evidence hierarchy for the disease.}}

### Ontology terms

| Category | Terms |
|---|---|
| GO biological process | GO:0045944 positive regulation of transcription by RNA polymerase II; GO:0001764 neuron migration; GO:0032098 regulation of appetite; GO:0033210 leptin-mediated signaling pathway; GO:0042698 ovulation cycle; GO:0008584 male gonad development; GO:0007548 sex differentiation |
| GO molecular function | GO:0070888 E-box binding; GO:0046982 protein heterodimerization activity; GO:0046983 protein dimerization activity; GO:0000981 DNA-binding transcription factor activity, RNA polymerase II-specific |
| GO cellular component | GO:0005654 nucleoplasm; GO:0016604 nuclear body; GO:0005634 nucleus |
| Cell Ontology | CL:0008037 GnRH neuron; CL:0004028 POMC neuron; CL:0000173 pituitary gonadotroph; CL:0000178 Leydig cell; CL:0000216 Sertoli cell |
| UBERON | UBERON:0001898 hypothalamus; UBERON:0001882 arcuate nucleus; UBERON:0001928 preoptic area; UBERON:0002139 median eminence; UBERON:0002196 anterior pituitary; UBERON:0000473 testis; UBERON:0000992 ovary; UBERON:0001013 adipose tissue; UBERON:0001474 bone; UBERON:0002264 olfactory bulb (spared) |
| CHEBI | CHEBI:17347 testosterone; CHEBI:16469 estradiol; CHEBI:28790 serotonin; CHEBI:18243 dopamine |

---

## The fifteen template sections

### 1. Disease information

HH27 is a monogenic form of congenital hypogonadotropic hypogonadism in which GnRH deficiency occurs with a normal sense of smell (normosmic CHH). Among more than 50 recognised CHH genes, NHLH2 is unusual in that the same transcription factor also governs hypothalamic control of body weight, so the reported phenotype pairs absent puberty with obesity.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0030684 |
| OMIM phenotype | 619755 (provisional, "?" prefix) |
| OMIM gene | \*162361 NHLH2 |
| GARD | GARD:0025611 |
| MedGen | MEDGEN:1810165 |
| UMLS | C5676921 |
| Orphanet | <i class="fa-circle-xmark"></i> none assigned |
| ICD-10 / ICD-11 | <i class="fa-circle-xmark"></i> none assigned; generic fallback ICD-10 E23.0, ICD-11 5A61 (inference) |
| MeSH | <i class="fa-circle-xmark"></i> no specific descriptor; nearest D007006 Hypogonadism |
| DOID | none |

| Gene field | Value |
|---|---|
| Approved symbol / name | NHLH2 / nescient helix-loop-helix 2 |
| HGNC | HGNC:7818 |
| Aliases | NSCL2, bHLHa34; previous symbol HEN2 |
| Location | 1p13.1, GRCh38 chr1:115,836,377-115,843,917 |
| NCBI Gene | 4808 |
| Ensembl | ENSG00000177551 |
| UniProt | Q02577, 135 aa |
| Mouse / rat orthologs | MGI:97324 / RGD:1308294 |

Synonym: HH27, the only one in MONDO. All human information derives from one peer-reviewed case report within a cohort screening study, not from EHR data or a registry. HPO annotations carry a frequency denominator of 1/1 for every term.

### 2. Etiology

The causal factor is homozygous or compound heterozygous inactivating NHLH2 variants. Only missense variants have been reported in patients, despite 22 pLoF variants existing in gnomAD v4. No GWAS associates NHLH2 with hypogonadism. The NHLH2 core-promoter CA repeat is the only reported common regulatory polymorphism and is associated with a neurocognitive, not reproductive, phenotype ([PMID: 32877896](https://pubmed.ncbi.nlm.nih.gov/32877896/)).

No modifier gene is established. Candidates on mechanistic grounds: PCSK1, MC4R, KISS1, KISS1R, LEPR, STAT3, SNORD116 dosage, the NHLH2 3'UTR SNORD116-binding motif, and the known CHH oligogenic partners (FGFR1, PROKR2, GNRHR, TACR3, CHD7). Given that oligogenic transmission is recognised in 1.5% to 15% of CHH cases ([PMID: 37108593](https://pubmed.ncbi.nlm.nih.gov/37108593/)), a second hit should be sought in any NHLH2 case.

No protective variant is known. Heterozygosity is benign rather than protective: gnomAD shows no depletion of NHLH2 LoF carriers, so one null allele carries no detectable cost. Unrelated parentage is the only protective circumstance, reducing predicted biallelic risk about 3,400-fold relative to a first-cousin union.

One gene-environment interaction is documented in principle. The metabolic arm is downstream of leptin, so NHLH2 output depends on nutritional state, and Nhlh2 transcription itself falls with fasting. The prediction, untested in humans, is that positive energy balance unmasks or worsens the obesity arm while leaving the reproductive arm unchanged, which fits the index patient's normal childhood weight followed by gain from age 12 to 13. Evidence type: model organism and in vitro.

### 3. Phenotypes

The eight-term HPO profile is given in F006 above. Characteristics by phenotype:

| HPO term | Type | Onset | Severity | Course |
|---|---|---|---|---|
| HP:0008197 Absence of pubertal development | Clinical sign | Failure apparent from ~14 y | Severe, complete | Stable without treatment |
| HP:0030344 Decreased LH | Laboratory | Prepubertal onward | Severe | Stable |
| HP:0030341 Decreased FSH | Laboratory | Prepubertal onward | Severe | Stable |
| HP:0020159 Reduced GnRH-stimulation response | Functional | At testing, 19 y | Marked | Stable |
| HP:0001513 Obesity | Physical | 12 to 13 y | Moderate to severe, BMI 27.2 to 35.1 | Progressive |
| HP:0000458 Anosmia | Clinical sign | Absent (0/1) | n/a | n/a |

Phenotypes expected but not yet documented in a patient, derived from the mouse and from CHH generally: micropenis (HP:0000054), cryptorchidism (HP:0000028), small testes (HP:0008734), azoospermia (HP:0000027), decreased testosterone (HP:0040171), reduced bone mineral density (HP:0004349), delayed bone age (HP:0002750), eunuchoid body proportions (HP:0003100), and in females primary amenorrhoea (HP:0000786) and absent breast development (HP:0003187). The index patient's "low activity level" was reported in free text but not coded.

No disease-specific quality-of-life data exist. For CHH generally, the untreated condition carries documented psychosexual burden and infertility distress, the obesity arm adds the usual weight-related decrement, and lifelong treatment imposes an adherence and injection burden ([PMID: 26194704](https://pubmed.ncbi.nlm.nih.gov/26194704/)). No EQ-5D or SF-36 data for this disease.

### 4. Genetic and molecular information

Covered in F001, F002, F004 and F005. Additional points:

**Variant table.**

| Variant | ClinVar | Classification | Type |
|---|---|---|---|
| c.235C>T p.(Arg79Cys) | VCV001326288 | Uncertain significance | Missense |
| c.25G>T p.(Ala9Ser) | VCV001326289 | Uncertain significance | Missense |
| c.26C>T p.(Ala9Val) | VCV001326268 | Uncertain significance | Missense |
| c.91G>A p.(Val31Met) | VCV001326269 | Uncertain significance | Missense |

**Protein.** 135 aa. UniProt features: chain 1-135; bHLH domain 77-129; disordered region 1-80; compositional bias "basic residues" 68-80; compositional bias "basic and acidic residues" 10-21. The molecule is a DNA-binding and dimerisation module on a disordered N-terminal tail, with no catalytic activity.

**Functional consequence.** Loss of sequence-specific DNA binding. A dominant-negative mechanism cannot be formally excluded for a dimerising bHLH protein, but the recessive pedigree and the absence of LoF constraint both argue for simple loss of function in a recessive state.

**Somatic versus germline.** Germline. NHLH2 is not a COSMIC cancer gene and no somatic role is reported.

**Epigenetics.** No methylation or histone data specific to HH27. The relevant adjacent biology is the SNORD116 connection described in F004: NHLH2 is a downstream effector of an imprinting disorder even though HH27 itself is not imprinted.

**Chromosomal abnormalities.** NHLH2 lies within 1p13.1. Deletions of this interval appear as pathogenic CNVs in ClinVar, but they are multigenic and their phenotypes are not NHLH2-attributable. A monoallelic 1p13.1 deletion should be silent for HH27 given the recessive model.

### 5. Environmental information

No environmental toxin, radiation or occupational exposure is implicated, and CTD lists no NHLH2-chemical interaction relevant to hypogonadism. Energy balance is the one lifestyle factor with a mechanistic link (section 2). The index patient had low physical activity, which in the mouse is itself partly a consequence of Nhlh2 loss acting through MAO-A ([PMID: 26196864](https://pubmed.ncbi.nlm.nih.gov/26196864/)), so the direction of causality in the patient is unresolved. No infectious agent is involved; HH27 is not infectious and has no reported infectious trigger.

### 6. Mechanism and pathophysiology

Presented in full above under "Mechanistic model", with the ordered causal chain, the branch point, the Graphviz diagram and the ontology term table.

**Pathways.** Leptin-JAK/STAT signalling as the upstream input; the melanocortin pathway POMC to alpha-MSH to MC4R as the downstream output; the kisspeptin-GNRH1-gonadotropin-gonadal axis as the reproductive output.

**Molecular profiling.** Human Protein Atlas consensus expression is given in F010. No HH27 patient transcriptome, proteome, metabolome, lipidome, single-cell or spatial dataset exists. The nearest transcriptomic resource is the PWS iPSC neuron and *Snord116* mouse hypothalamus work ([PMID: 27941249](https://pubmed.ncbi.nlm.nih.gov/27941249/)). No CRISPR or RNAi screen implicates NHLH2 in a hypothalamic context in DepMap. The one genomic structural feature of note is the core-promoter CA repeat, the longest in any human protein-coding gene core promoter ([PMID: 32877896](https://pubmed.ncbi.nlm.nih.gov/32877896/)).

### 7. Anatomical structures affected

**Organ level.** Primary: hypothalamus (UBERON:0001898), arcuate nucleus (UBERON:0001882), preoptic area (UBERON:0001928), median eminence (UBERON:0002139). Secondary: anterior pituitary (UBERON:0002196), testis (UBERON:0000473), ovary (UBERON:0000992), adipose tissue (UBERON:0001013), bone (UBERON:0001474). Spared: olfactory bulb (UBERON:0002264). Body systems: endocrine and nervous primarily, reproductive and musculoskeletal secondarily.

**Tissue and cell level.** Nervous tissue of the hypothalamus. Affected populations: GnRH neuron (CL:0008037), POMC neuron (CL:0004028), arcuate kisspeptin/KNDy neurons. Secondarily affected through hormone withdrawal: pituitary gonadotroph (CL:0000173), Leydig cell (CL:0000178), Sertoli cell (CL:0000216).

**Subcellular level.** Nucleoplasm (GO:0005654) and nuclear bodies (GO:0016604), per Human Protein Atlas immunolocalisation. No mitochondrial, ER or lysosomal involvement.

**Lateralisation.** Bilateral and symmetric. The hypothalamic nuclei involved are paired midline structures and no asymmetry is reported. Gonadal involvement is bilateral; the mouse shows bilateral cryptorchidism.

### 8. Temporal development

The genetic lesion is congenital and the GnRH neuron migration defect occurs in embryonic life (model organism evidence). Clinically the disease is silent through childhood and declares itself at the expected age of puberty. In the index patient, obesity began at 12 to 13 y, absent puberty was evident by 14 y, and diagnosis was made at 19 y. HPO onset term HP:0003621 juvenile onset. A neonatal minipuberty defect is expected but was not assessed. Onset pattern is insidious; there is no acute presentation.

No formal staging exists. A practical description: latent, birth to ~11 y, with a possible absent minipuberty window in the first 6 months; declarative, 11 to 16 y, failure of Tanner progression with concurrent weight gain; established, adulthood, persistent hypogonadism, infertility, progressive obesity and accruing bone loss.

The hypogonadism is stable rather than progressive, since the deficit is complete from the outset. The obesity is progressive: BMI 27.2 to 35.1 over five years, an increase of 7.9 kg/m2. The condition is chronic and lifelong.

No spontaneous remission occurred in the one reported patient. In CHH generally, 10% to 20% show spontaneous recovery of reproductive function ([PMID: 26194704](https://pubmed.ncbi.nlm.nih.gov/26194704/)), so a trial of treatment withdrawal is standard practice. Whether reversal occurs in HH27 is unknown, and the structural GnRH migration defect in the mouse argues it may be less likely than in genes affecting GnRH neuron function alone.

Critical periods: adolescence for inducing normal pubertal development and peak bone mass, since delayed induction costs bone mineral density permanently. The embryonic GnRH migration window is not therapeutically accessible.

### 9. Inheritance and population

Prevalence is not established; one published patient worldwide. CHH overall has a prevalence of roughly 1 to 10 per 100,000, with NHLH2 accounting for an unmeasured and very small fraction. In the source study, 1 of 354 Turkish IHH probands (0.28%) carried a homozygous NHLH2 variant. Incidence is not measurable. The computational prevalence model is given in F005.

| Parameter | Status |
|---|---|
| Inheritance | Autosomal recessive (HP:0000007) |
| Penetrance | Not estimable from n = 1. Heterozygotes (both parents, one sister) unaffected, so carrier penetrance is zero for the reproductive phenotype |
| Expressivity | Unknown |
| Anticipation | Not applicable, no coding repeat expansion |
| Germline mosaicism | Not reported |
| Founder effect | None identified; the Turkish origin reflects ascertainment in a high-consanguinity cohort |
| Consanguinity | Central, 3,372-fold predicted risk enrichment for first cousins |
| Carrier frequency | 1 in 26,971 for truncating alleles |

Affected populations: one Turkish patient. Any population with high consanguinity rates carries elevated risk on the model above. No ethnic-specific variant is known and geographic distribution is not established. Sex ratio is unknown; the single patient is male. Males with CHH present earlier because absent puberty is more conspicuous, so male ascertainment bias should be expected. The female Nhlh2-null mouse has a clear reproductive phenotype ([PMID: 15465527](https://pubmed.ncbi.nlm.nih.gov/15465527/)), so affected females should exist. Presentation is at adolescence with diagnosis typically delayed into the late teens or twenties.

### 10. Diagnostics

**Laboratory.** Basal LH and FSH (LOINC 10501-5, 15067-2), low or inappropriately normal against a low sex steroid. Total testosterone (LOINC 2986-8) in males, estradiol (LOINC 2243-4) in females. GnRH stimulation test showing a blunted LH and FSH response. Inhibin B and anti-Mullerian hormone as markers of Sertoli cell mass; low inhibin B supports CHH over constitutional delay. Full pituitary panel (TSH, free T4, prolactin, ACTH/cortisol, IGF-1) to confirm isolated gonadotropin deficiency. Given the metabolic arm: fasting glucose, HbA1c, lipid panel, leptin. Karyotype in males to exclude Klinefelter syndrome, which presents with elevated gonadotropins instead.

**Biomarkers.** No HH27-specific biomarker. Low inhibin B with low LH/FSH and normal smell is the biochemical signature of normosmic CHH generally.

**Imaging and functional tests.** Pituitary MRI to exclude a structural lesion and to assess olfactory bulbs and sulci, which are expected to be normal in HH27 and so act as a positive discriminator against Kallmann syndrome. Formal quantitative olfactory testing (UPSIT or Sniffin' Sticks), since self-reported normal smell is unreliable and documenting normosmia objectively is what places a patient in the HH27 differential. DXA for bone mineral density at diagnosis and in follow-up; CHH patients have reduced peak bone mass and increased osteoporosis risk despite hormone replacement ([PMID: 22248317](https://pubmed.ncbi.nlm.nih.gov/22248317/)). Bone age radiograph in adolescents. Testicular ultrasound if cryptorchidism is suspected. No electrophysiology or biopsy is indicated and there are no pathognomonic histopathological findings.

**Genetic testing.** A CHH gene panel or exome sequencing. NHLH2 is new enough that it is absent from some commercial CHH panels, so exome or genome sequencing with reanalysis is preferable when a panel is negative. Confirm biallelic status by parental segregation, which is what distinguishes a causal recessive genotype from two incidental VUS. WES has high utility; the index case was found by exome screening of 354 probands. WGS adds coverage of the 3'UTR, relevant because of the SNORD116 interaction domain, and of the CA-repeat core promoter. Single-gene testing has low yield as a first test given CHH's heterogeneity. CMA detects 1p13.1 deletions, but such deletions are multigenic and a single deleted allele would not cause HH27. Karyotype has a role in the differential (Klinefelter, Turner), not in diagnosing HH27. Mitochondrial DNA and repeat expansion testing are not indicated.

<i class="fa-triangle-exclamation"></i> **Interpretation caveat.** Because no NHLH2 SNV is classified pathogenic in ClinVar and the OMIM gene-disease relationship is provisional, a biallelic NHLH2 missense result will be reported as VUS. Applicable ACMG criteria: PM1 (missense-depleted bHLH basic region, binomial p = 1e-4), PP3 (invariant across 7 vertebrates), PM2 (absent from gnomAD), PP1 where segregation is available, PS3 if functional assays are performed.

**Omics-based diagnostics.** Not applicable. No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy test is available or indicated.

**Clinical criteria.** No HH27-specific criterion set. Diagnosis follows CHH criteria: absent or incomplete puberty by age 18, low sex steroids with low or normal gonadotropins, normal remaining pituitary function and normal pituitary imaging. The specific diagnosis then requires biallelic NHLH2 variants.

| Differential | Distinguishing feature |
|---|---|
| Constitutional delay of growth and puberty | Eventual spontaneous puberty; delayed bone age with preserved growth potential. The hardest and most common distinction |
| Kallmann syndrome | Anosmia or hyposmia, olfactory bulb aplasia on MRI |
| Other normosmic CHH (GNRHR, TACR3, KISS1R, FGFR1) | Distinguished by genotype; no obesity arm |
| Leptin, LEPR, POMC, PCSK1 deficiency | Also combine hypogonadotropic hypogonadism with obesity, but with severe early-onset hyperphagic obesity from infancy; HH27 obesity began at 12 to 13 y without hyperphagia |
| Prader-Willi syndrome | Neonatal hypotonia, feeding difficulty then hyperphagia, developmental delay, 15q11-q13 methylation abnormality. Mechanistically adjacent through SNORD116-NHLH2 |
| Bardet-Biedl syndrome | Retinal dystrophy, polydactyly, renal anomalies |
| Klinefelter syndrome | Hypergonadotropic, 47,XXY |
| Acquired hypopituitarism | Abnormal MRI, other pituitary axes affected, later onset |
| Functional hypogonadotropic hypogonadism | Reversible, with an identifiable cause (energy deficit, exercise, chronic illness, opioids, steroids) |

**Screening.** No newborn screening exists or is warranted. Carrier screening is not offered for NHLH2 and would not be justified at a carrier frequency of 1 in 27,000 outside a known family. Cascade testing of siblings in an identified family is reasonable once a biallelic genotype is confirmed.

### 11. Outcome and prognosis

Survival is not reduced by the hypogonadism itself and no deaths are attributable to HH27. The obesity arm carries the cardiometabolic mortality risk of class II obesity if uncontrolled. No HH27-specific survival figure exists.

Morbidity: infertility, absent secondary sexual characteristics, reduced muscle mass, osteopenia or osteoporosis with fracture risk, obesity and its sequelae, and psychosexual morbidity. No motor or cognitive disability is reported in the human case; the mouse shows abnormal motor coordination, which has no human counterpart so far and should be treated as a species difference until tested. No EQ-5D, SF-36 or PROMIS data exist.

Complications: osteoporotic fracture, metabolic syndrome and type 2 diabetes secondary to obesity, infertility, and psychological sequelae of delayed puberty. With treatment, secondary sexual characteristics develop fully and fertility is achievable in most CHH patients. Without treatment there is no recovery except in the 10% to 20% who reverse spontaneously.

Prognostic factors, extrapolated from CHH: baseline testicular volume, absence of cryptorchidism and detectable inhibin B predict better spermatogenic response; earlier initiation of pubertal induction predicts better bone outcome. The obesity arm has no established predictor. Prognostic biomarkers: inhibin B and testicular volume for fertility response, none specific to NHLH2.

### 12. Treatment

<i class="fa-triangle-exclamation"></i> No HH27-specific or NHLH2-specific trial, treatment series or guideline exists. All of the following is extrapolated from CHH generally, and that extrapolation should be stated explicitly in any clinical use of this entry.

**Pubertal induction and maintenance.**

| Intervention | NCIT | Notes |
|---|---|---|
| Testosterone replacement | NCIT:C861 Testosterone | Low-dose escalating intramuscular or transdermal regimen in males |
| Estradiol then combined oestrogen-progestin | NCIT:C2295 Estradiol; NCIT:C566 Progesterone | Pubertal induction in females, then cyclic maintenance |
| Human chorionic gonadotropin | NCIT:C1680 Chorionic Gonadotropin | Alternative induction preserving testicular growth |

The lesion is hypothalamic, so gonadal steroidogenesis is intact and responds normally to downstream stimulation. Sex steroid replacement treats the secondary sexual characteristics and bone, but not fertility and not the obesity arm.

**Fertility induction.**

| Intervention | NCIT | Evidence |
|---|---|---|
| Pulsatile GnRH (gonadorelin pump) | NCIT:C564 Gonadorelin | 75% to 80% spermatogenesis in CHH males ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)); 8 of 9 men fathered a child ([PMID: 2122732](https://pubmed.ncbi.nlm.nih.gov/2122732/)) |
| hCG plus FSH | NCIT:C1680; NCIT:C584 Follicle Stimulating Hormone | 42 men, testicular volume doubled in 5 to 12 months, sperm in 54 of 57 courses, pregnancies in 26 of 36 ([PMID: 9758439](https://pubmed.ncbi.nlm.nih.gov/9758439/)) |
| Ovulation induction in women | NCIT:C564; NCIT:C584 | Female CHH fertility outcomes on gonadotropin treatment indistinguishable from reproductively normal women ([PMID: 39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/)) |

Mechanistic prediction specific to NHLH2: pulsatile GnRH bypasses the lesion at the hypothalamic level, substituting entirely for the missing hypothalamic output, and hCG/FSH bypasses it at the pituitary level. Both should work. Neither has been tried in an NHLH2 patient.

**The obesity arm.**

| Intervention | NCIT | Status |
|---|---|---|
| Lifestyle, diet, structured exercise | NCIT:C15816 Dietary Intervention; NCIT:C16567 Exercise | First-line. Reduced motivated activity may itself be part of the phenotype |
| Setmelanotide | NCIT:C165432 Setmelanotide | Approved for POMC, PCSK1, LEPR deficiency and Bardet-Biedl syndrome; not approved for NHLH2. See F009 for efficacy and adverse-event figures |
| GLP-1 receptor agonists | NCIT:C182215 Semaglutide; NCIT:C98087 Liraglutide | Not studied in HH27. Mechanism-agnostic with respect to the NHLH2 lesion, so a reasonable empirical option |
| Bariatric surgery | NCIT:C15308 Bariatric Surgery | No HH27 data. Hypothalamic obesity responds less well than common obesity |

<i class="fa-lightbulb"></i> **The setmelanotide case, stated carefully.** NHLH2 sits transcriptionally upstream of two of the three approved monogenic indications: it transactivates the PCSK1 promoter as a STAT3:NHLH2 heterodimer downstream of leptin ([PMID: 18356286](https://pubmed.ncbi.nlm.nih.gov/18356286/)) and it binds the MC4R promoter, binding abolished by p.Arg79Cys ([PMID: 35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/)). An MC4R agonist acts downstream of both defects. Two arguments caution against assuming benefit: the index patient was not hyperphagic, and hyperphagia reduction is how setmelanotide works in approved indications; and heterozygote use has disappointed in POMC and LEPR ([PMID: 37092539](https://pubmed.ncbi.nlm.nih.gov/37092539/), [PMID: 39561769](https://pubmed.ncbi.nlm.nih.gov/39561769/)). The phase 3 EMANATE trial (NCT05093634) in heterozygous carriers of melanocortin-pathway variants missed its primary endpoint in all four substudies, which fits those two reports. HH27 patients carry biallelic, not heterozygous, lesions, so EMANATE does not settle the question either way. This is a hypothesis deserving a formal n-of-1 trial, not a recommendation. Supporting proof of concept is model-organism only ([PMID: 34675088](https://pubmed.ncbi.nlm.nih.gov/34675088/)).

**Advanced therapeutics.** No gene, cell or RNA therapy exists or is in trial. The arcuate lentiviral NHLH2 overexpression experiment in mouse is the only gene-delivery proof of concept and is preclinical. No PharmGKB or CPIC entry for NHLH2, so no genotype-guided dosing. Orchidopexy if cryptorchidism is present; no other surgical or rehabilitative intervention is specific to this disease. No ClinicalTrials.gov entry enrols on a diagnosis of NHLH2 deficiency or HH27.

**Treatment strategy.** Confirm biallelic NHLH2 with parental segregation and document normosmia objectively. Induce puberty with escalating sex steroid in adolescence. Manage weight in parallel from diagnosis, since the two arms do not respond to the same treatment. Switch to pulsatile GnRH or hCG/FSH when fertility is desired. Monitor DXA. Attempt a supervised treatment withdrawal in adulthood to test for the CHH reversal phenotype. Combination of sex steroid with a weight-directed agent is the expected steady state.

### 13. Prevention

Primary prevention is not possible for a congenital recessive condition. The only modifiable population-level factor is consanguinity, and consanguinity counselling is a sensitive matter to be handled within the community context rather than as a medical directive. The quantitative basis is real: first-cousin parentage carries a predicted 3,372-fold risk enrichment.

Secondary prevention is early recognition of absent pubertal progression. A boy with no testicular enlargement by 14 or a girl with no breast development by 13 warrants evaluation. Early diagnosis permits timely pubertal induction, which protects peak bone mass, and permits attention to the obesity arm before BMI reaches the range seen in the index patient.

Tertiary prevention: sex steroid replacement with calcium and vitamin D to prevent osteoporosis; DXA surveillance; weight management and metabolic screening (HbA1c, lipids, blood pressure); fertility preservation counselling. Immunisation is not applicable.

Genetic screening: carrier screening is not warranted in the general population. Within a family with a confirmed proband, cascade carrier testing and, where requested, prenatal diagnosis or preimplantation genetic testing are technically available for a known biallelic genotype. The limiting factor is that the variants are currently VUS, which complicates reproductive decision-making.

Genetic counselling: standard autosomal recessive counselling, 25% recurrence risk per pregnancy for carrier parents, 2/3 carrier risk among unaffected siblings, offspring of an affected individual are obligate carriers. In a consanguineous population the partner carrier risk is higher than the population figure. Counsel explicitly that fertility is achievable with treatment, so an affected individual can have biological children, and that the obesity arm is a separate problem requiring separate management. Public health and environmental interventions and prophylaxis are not applicable.

### 14. Other species and natural disease

| Species | NCBI Taxon | Gene / ortholog ID |
|---|---|---|
| *Homo sapiens* | 9606 | Gene 4808, HGNC:7818 |
| *Mus musculus* | 10090 | Gene 18072, MGI:97324 |
| *Rattus norvegicus* | 10116 | RGD:1308294 |
| *Gallus gallus* | 9031 | UniProt A0A3Q2TV70 |
| *Xenopus tropicalis* | 8364 | UniProt A0A8J1J342 |
| *Danio rerio* | 7955 | UniProt Q6P0A8 |
| *Takifugu rubripes* | 31033 | UniProt H2S7Z4 |

No breed-associated NHLH2 disease is recorded in the Vertebrate Breed Ontology. <i class="fa-circle-xmark"></i> **No naturally occurring NHLH2 disease is recorded in OMIA or in veterinary literature**, and no companion animal or wildlife condition is attributed to this gene. All animal data come from engineered laboratory models. Veterinary relevance: none identified.

Conservation is strong and functionally meaningful: Arg79 is identical in all 7 vertebrate orthologs examined, and the bHLH domain is significantly more conserved than the N-terminal region (0.880 vs 0.697, p = 2.0e-7). The hypothalamic control of reproduction through kisspeptin and GnRH is conserved across mammals, and the mouse reproduces both human arms, so the disease mechanism is evolutionarily conserved. Transmission is not applicable: no zoonotic potential, no cross-species transmission.

### 15. Model organisms

| Model | Type | Description | PMID |
|---|---|---|---|
| N2KO whole-body *Nhlh2* null | Mammalian, knockout | The original and principal model | [9090387](https://pubmed.ncbi.nlm.nih.gov/9090387/) |
| Conditional *Nscl-2* inactivation | Mammalian, conditional | GnRH-neuron-specific and POMC-neuron-specific | [23785158](https://pubmed.ncbi.nlm.nih.gov/23785158/) |
| Arcuate lentiviral NHLH2 overexpression | Mammalian, gain of function | +40% expression, therapeutic proof of concept | [34675088](https://pubmed.ncbi.nlm.nih.gov/34675088/) |
| *Snord116* paternal deletion | Mammalian, PWS model | Reduced hypothalamic Nhlh2 | [27941249](https://pubmed.ncbi.nlm.nih.gov/27941249/), [33856031](https://pubmed.ncbi.nlm.nih.gov/33856031/) |
| N29/2 cells | In vitro | Immortalised mouse hypothalamic neuronal line | [18356286](https://pubmed.ncbi.nlm.nih.gov/18356286/) |
| PWS patient iPSC-derived neurons | Human cellular | Reduced NHLH2 and PCSK1 | [27941249](https://pubmed.ncbi.nlm.nih.gov/27941249/) |

Phenotype recapitulation is covered in F007: 5 of 7 human terms directly recapitulated, 1 partially, 1 untested, and a concordant absence of olfactory phenotype.

**Model limitations.** Twenty mouse phenotypes have no human counterpart, which reflects n = 1 in humans rather than model failure. Genuine divergences: the mouse is polyphagic while the index patient was explicitly not hyperphagic; the mouse shows abnormal motor coordination and preweaning lethality with incomplete penetrance, neither reported in the patient; the mouse models a complete null whereas the patient carries a missense allele that may retain partial function. Decreased bone mineral density in the mouse is mechanistically ambiguous, since sex steroid deficiency alone would produce it.

**Other systems.** Rat ortholog annotated (RGD:1308294) with no disease model published. No *nhlh2* disease model in zebrafish, *Drosophila*, *C. elegans* or yeast; zebrafish has the ortholog and would suit GnRH neuron migration imaging, but no such study exists. No hypothalamic organoid model is published.

**Resources.** MGI (MGI:97324), Alliance of Genome Resources, IMPC, RGD, UniProt, Human Protein Atlas, gnomAD v4, ClinVar.

---

## Evidence base

| PMID | Study | Evidence type | How it supports or challenges the findings |
|---|---|---|---|
| [35066646](https://pubmed.ncbi.nlm.nih.gov/35066646/) | *Inactivating NHLH2 variants cause idiopathic hypogonadotropic hypogonadism and obesity in humans* | Human clinical + in vitro | The disease-defining paper. Supplies the pedigree, the p.Arg79Cys allele, the ChIP showing loss of MC4R promoter binding and the KISS1 luciferase result. Everything human in this report traces back here |
| [9090387](https://pubmed.ncbi.nlm.nih.gov/9090387/) | *Hypogonadism and obesity in mice with a targeted deletion of the Nhlh2 gene* | Model organism | Establishes that the null mouse is microphallic, hypogonadal and infertile with altered gonadotropins. The source of the reproductive MGI annotations |
| [23785158](https://pubmed.ncbi.nlm.nih.gov/23785158/) | *Loss of NSCL-2 in GnRH neurons leads to reduction of POMC neurons and causes visceral obesity* | Model organism | Shows a developmental GnRH neuron migration defect with lineage switch, placing a structural lesion upstream of the hormonal one, and links the two arms in a single conditional model |
| [18356286](https://pubmed.ncbi.nlm.nih.gov/18356286/) | *Nhlh2 interacts with STAT3 to regulate transcription of prohormone convertase 1/3* | In vitro + model organism | Defines the metabolic arm molecularly: E-boxes adjacent to STAT3 sites in the PC1/3 promoter, the STAT3:Nhlh2 heterodimer, loss of leptin-induced PC1/3 in nulls |
| [34675088](https://pubmed.ncbi.nlm.nih.gov/34675088/) | *Arcuate nucleus overexpression of NHLH2 reduces body mass* | Model organism | The converse experiment. 80% attenuation of body-mass gain with increased BAT temperature establishes NHLH2 dosage as directly controlling body mass |
| [15465527](https://pubmed.ncbi.nlm.nih.gov/15465527/) | *The Nhlh2 transcription factor is required for female sexual behavior and reproductive longevity* | Model organism | Supplies the female phenotype absent from human data: truncated estrus, >50% reduction in lordosis quotient, >50% fewer ovulated oocytes with age |
| [27941249](https://pubmed.ncbi.nlm.nih.gov/27941249/) | *Deficiency in prohormone convertase PC1 impairs prohormone processing in Prader-Willi syndrome* | Human cellular + model organism | Places NHLH2 downregulation inside the PWS mechanism, in patient iPSC neurons and in *Snord116* mouse hypothalamus |
| [33856031](https://pubmed.ncbi.nlm.nih.gov/33856031/) | *Snord116 post-transcriptionally increases Nhlh2 mRNA stability* | In vitro + model organism | Gives the post-transcriptional regulatory mechanism, a candidate modifier of HH27 severity |
| [32877896](https://pubmed.ncbi.nlm.nih.gov/32877896/) | *Natural selection at the NHLH2 core promoter exceptionally long CA-repeat* | Human genetic | Documents the only known common NHLH2 regulatory polymorphism. Challenges simple interpretation by associating it with a neurocognitive, not reproductive, phenotype |
| [36834605](https://pubmed.ncbi.nlm.nih.gov/36834605/) | *In silico examination of single nucleotide missense mutations in NHLH2* | Computational | Independent confirmation that predicted-damaging NHLH2 variants cluster in the bHLH and DNA-binding domains, matching the conservation and gnomAD depletion results |
| [26194704](https://pubmed.ncbi.nlm.nih.gov/26194704/) | *European Consensus Statement on congenital hypogonadotropic hypogonadism* | Human clinical guideline | Source for the 10% to 20% reversal rate, the ~50% anosmia proportion in CHH, and the lifelong-treatment framework |
| [39190467](https://pubmed.ncbi.nlm.nih.gov/39190467/) | *Current landscape of fertility induction in males with congenital hypogonadotropic hypogonadism* | Human clinical review | The 75% to 80% spermatogenesis figure and the female fertility equivalence statement |
| [9758439](https://pubmed.ncbi.nlm.nih.gov/9758439/) | *Pulsatile GnRH or hCG/hMG in 42 men with hypogonadotropic hypogonadism* | Human clinical | Quantitative fertility outcomes and the observation that unilateral cryptorchidism does not preclude fertility |
| [2122732](https://pubmed.ncbi.nlm.nih.gov/2122732/) | *GnRH deficiency in men: diagnosis and treatment with exogenous GnRH* | Human clinical | 8 of 9 men desiring fertility fathered a child on pulsatile GnRH |
| [3055820](https://pubmed.ncbi.nlm.nih.gov/3055820/) | *Induction of spermatogenesis and fertility by intravenous pulsatile GnRH* | Human clinical | Demonstrates pulsatile GnRH rescuing cases that failed hCG/hMG |
| [36311304](https://pubmed.ncbi.nlm.nih.gov/36311304/) | *Setmelanotide: a novel targeted treatment for monogenic obesity* | Human clinical review | Approved indications, at least 10% weight loss at 1 year, adverse-event frequencies |
| [40897637](https://pubmed.ncbi.nlm.nih.gov/40897637/) | *Real-world efficacy and safety of setmelanotide* | Human clinical cohort | n = 17, about 20% weight reduction in year 1, hunger down 62%, craving down 41%, mean follow-up 14.4 months |
| [37092539](https://pubmed.ncbi.nlm.nih.gov/37092539/) | *Heterozygous pathogenic variants in POMC are not responsible for monogenic obesity* | Human genetic | Challenges the assumption that partial pathway impairment justifies MC4R agonist use |
| [39561769](https://pubmed.ncbi.nlm.nih.gov/39561769/) | *Monoallelic pathogenic variants in LEPR do not cause obesity* | Human genetic + in vitro | Same challenge for LEPR. Together these two papers are the main argument for caution about setmelanotide in NHLH2 deficiency |
| [37312458](https://pubmed.ncbi.nlm.nih.gov/37312458/) | *Expert consensus on genetic counseling for congenital hypogonadotropic hypogonadism* | Human clinical guideline | More than 50 CHH genes, at least 20% oligogenic |
| [37108593](https://pubmed.ncbi.nlm.nih.gov/37108593/) | *Genetic analysis of patients with congenital hypogonadotropic hypogonadism: a case series* | Human genetic | Digenic or oligogenic transmission recognised in 1.5% to 15% of cases |
| [22248317](https://pubmed.ncbi.nlm.nih.gov/22248317/) | *Bone mineral density, body composition and bone turnover in congenital hypogonadotropic hypogonadism* | Human clinical | 33 patients. Reduced peak bone mass and osteoporosis risk despite long-term hormone replacement, with worse BMD after treatment pauses of 5 years or more |
| [26196864](https://pubmed.ncbi.nlm.nih.gov/26196864/), [32168170](https://pubmed.ncbi.nlm.nih.gov/32168170/) | *A genetic basis for motivated exercise*; *POMC neurons and the transcriptional regulation of motivated exercise* | Model organism + review | NHLH2 transcriptionally regulates MAO-A and underlies motivated exercise, the mechanism behind the low activity component of the obesity arm |

**Databases queried directly in this investigation:** OMIM 619755 and \*162361, MONDO via EBI OLS4, HGNC via genenames.org, UniProt Q02577, gnomAD v4 GraphQL, ClinVar via NCBI eutils, HPO via ontology.jax.org, Alliance of Genome Resources / MGI, Human Protein Atlas.

---

## Limitations and knowledge gaps

<i class="fa-triangle-exclamation"></i> **n = 1.** Every human frequency, severity and onset statement rests on one patient. The HPO frequencies of 1/1 should not be read as 100% penetrance, and no percentage in section 3 is a population frequency.

<i class="fa-triangle-exclamation"></i> **No NHLH2 SNV is classified pathogenic in ClinVar**, and the OMIM gene-disease relationship is flagged provisional. The reported variants are VUS under current ACMG application. The 8 pathogenic ClinVar entries at this locus are multigenic 1p CNVs and are not NHLH2-attributable.

<i class="fa-triangle-exclamation"></i> **No truncating allele has been reported in a patient.** All reported alleles are missense, so the clinical consequence of true biallelic null in humans is unknown. Twenty-two pLoF alleles exist in gnomAD, all heterozygous.

<i class="fa-triangle-exclamation"></i> **No female patient has been reported**, so the female phenotype is extrapolated from mouse alone.

<i class="fa-triangle-exclamation"></i> **No treatment evidence is disease-specific.** The 75% to 80% spermatogenesis figure and the 10% to 20% reversal rate come from CHH cohorts dominated by other genes. The reversal rate in particular may not transfer, since reversal is best documented for genes affecting GnRH neuron function rather than genes with an additional structural migration defect.

<i class="fa-triangle-exclamation"></i> **No prevalence estimate is empirical.** The 1 in 862,845 figure for first-cousin unions is a Hardy-Weinberg model on truncating alleles only and underestimates the true figure, since the actual disease alleles are missense.

<i class="fa-triangle-exclamation"></i> **No structure exists.** The structural interpretation of Arg79 rests on UniProt domain annotation and conservation, not on a solved NHLH2-DNA complex. AlphaFold models of a 135-residue protein that is 59% disordered have limited interpretive value.

<i class="fa-circle-question"></i> **Open questions.** Does an HH27 patient respond to pulsatile GnRH? Is the minipuberty window affected? Is bone mineral density reduced as the mouse predicts? Does the obesity respond to an MC4R agonist in the absence of hyperphagia? Are there affected females, and do they show the early reproductive senescence seen in the mouse?

---

## Proposed follow-up

<i class="fa-arrow-right"></i> **Find more patients.** Reverse-phenotype exome and genome cohorts of normosmic CHH with obesity, with priority on consanguineous populations, searching for biallelic NHLH2. GeneMatcher and MatchMaker Exchange submission for NHLH2 should be standing. A second unrelated family would move the OMIM relationship from provisional to definitive and would allow PS4 to be applied to the variants.

<i class="fa-arrow-right"></i> **Phenotype any new patient against the mouse prediction list.** Specifically: cryptorchidism and testicular volume, inhibin B and AMH, DXA bone mineral density, quantitative olfactory testing (UPSIT or Sniffin' Sticks rather than self-report), indirect calorimetry for resting energy expenditure, accelerometry for spontaneous physical activity, and formal eating-behaviour assessment to confirm the absence of hyperphagia.

<i class="fa-flask"></i> **Test the level of the lesion directly.** Administer pulsatile GnRH to an NHLH2 patient and measure LH pulse restoration. A normal gonadotrope response would confirm the lesion is purely hypothalamic and would validate the fertility-induction prediction. A kisspeptin-10 bolus test would additionally probe whether the GnRH neuron population is responsive, following the protocol used in CHH reversal studies.

<i class="fa-dna"></i> **Strengthen the variant evidence.** Perform saturation or targeted functional assays on the full set of reported NHLH2 missense alleles using the MC4R ChIP and KISS1 luciferase readouts already established, so that PS3 can be applied. Sequence the 3'UTR SNORD116 interaction domain and the core-promoter CA repeat in any new case, since both are candidate expression modifiers and are missed by exome capture.

<i class="fa-pills"></i> **Consider a formal n-of-1 setmelanotide trial** for the obesity arm, with the explicit caveat that the absence of hyperphagia predicts a weaker response than in approved indications, and with pre-specified endpoints of body weight, hunger score and resting energy expenditure. A GLP-1 receptor agonist arm would give a mechanism-agnostic comparator.

<i class="fa-microscope"></i> **Zebrafish *nhlh2* knockout** for live imaging of GnRH neuron migration, which is the one mechanistic step currently inferred rather than observed in a tractable system, and which would test whether the migration defect is separable from the kisspeptin transcriptional defect.

<i class="fa-database"></i> **Request ontology curation.** Submit MONDO:0030684 for an Orphanet mapping and a textual definition, and submit the predicted phenotype set as candidate HPO annotations flagged as model-derived, so the entity becomes findable in rare-disease infrastructure.


## Artifacts

- [OpenScientist final report](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Hypogonadotropic_Hypogonadism_27_Without_Anosmia-deep-research-openscientist_artifacts/provenance_plot_4.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 7 |
| Terms whose name was checked | 9 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030684` (4 mentions) - the report calls it "MONDO"; MONDO calls it **hypogonadotropic hypogonadism 27 without anosmia**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `CL:0004028` (2 mentions) - CL does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `NCIT:C861` (Testolactone (Therapeutic)) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0030341` (2 mentions) - the report calls it "Decreased circulating FSH concentration"; HP calls it **Decreased circulating follicle stimulating hormone concentration**
- `HP:0020159` (2 mentions) - the report calls it "Reduced response to GnRH stimulation test"; HP calls it **Reduced response to gonadotropin-releasing hormone stimulation test**, and lists "Reduce response to GnRH stimulation test" among its other names
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "Autosomal recessive"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Autosomal recessive"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MEDGEN:1810165` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `GARD`, `UMLS`, `RGD`.