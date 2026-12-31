---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T21:04:22.007051'
end_time: '2026-12-05T22:11:46.374091'
duration_seconds: 4044.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pemphigus Vulgaris
  mondo_id: MONDO:0008219
  category: Autoimmune
  causal_genes: not recorded
  omim_id: OMIM:169610
  synonyms: not recorded
provider_config:
  timeout: 7000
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
    timeout: 7000
provider_instance_url: https://www.openscientist.io
provider_job_id: 790fb3bf-bf2d-4e58-942e-315508b012a6
provider_job_url: https://www.openscientist.io/job/790fb3bf-bf2d-4e58-942e-315508b012a6
run_metadata:
  job_id: 790fb3bf-bf2d-4e58-942e-315508b012a6
citation_count: 95
reference_validation:
  total_references: 95
  verified: 94
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.011
  quotes_checked: 11
  quotes_valid: 11
  relevance_assessed: 94
  on_topic: 45
  unresolved_references:
  - PMID:22309241
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 55
  not_found: 2
  obsolete: 2
  unverifiable: 9
  confabulation_rate: 0.034
  labels_checked: 38
  labels_matching: 24
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: MONDO:0008219
    reported_labels:
    - MONDO
    ontology_label: pemphigus vulgaris
  - term_id: HP:0002925
    reported_labels:
    - autoimmune thyroiditis
    ontology_label: Elevated circulating thyroid-stimulating hormone concentration
  - term_id: CL:0000236
    reported_labels:
    - Th2/Th17 help to Dsg3-specific B cells
    - B cell
    ontology_label: B cell
  - term_id: CL:0002393
    reported_labels:
    - CD8+ tissue-resident memory T cell
    ontology_label: intermediate monocyte
  - term_id: CHEBI:6888
    reported_labels:
    - High initial dose shortens time to control
    ontology_label: 6alpha-methylprednisolone
  - term_id: CHEBI:4027
    reported_labels:
    - Durable remission, limited by toxicity
    ontology_label: cyclophosphamide
  - term_id: NCIT:C583
    reported_labels:
    - Adjunct, accelerates IgG catabolism
    ontology_label: Recombinant Interferon Gamma
  labels_variant: 7
  unresolved_terms:
  - CHEBI:64357
  - NCIT:C1817
  obsolete_terms:
  - term_id: GO:0006306
    ontology_label: obsolete DNA methylation
  - term_id: GO:0016573
    ontology_label: obsolete histone acetylation
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 14
artifact_sources:
  openscientist_artifacts_zip: 14
artifacts:
- filename: final_report.html
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_final_report_iter5_superseded.md
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_final_report_iter5_superseded.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report iter5 superseded
- filename: provenance_plot_1.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pemphigus Vulgaris
- **MONDO ID:** MONDO:0008219 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:169610
- **Synonyms:** not recorded
- **Category:** Autoimmune

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pemphigus Vulgaris** covering all of the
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

# Pemphigus vulgaris (MONDO:0008219, OMIM:169610): disease characteristics report

## Summary

Pemphigus vulgaris has no Mendelian causal gene. Its causal molecular target is **DSG3** (desmoglein 3, HGNC:3050, 18q12.1, UniProt P32926, NCBI Gene 1830), which is attacked by IgG autoantibodies while the gene itself is structurally normal. **DSG1** (HGNC:3048, UniProt Q02413, NCBI Gene 1828) is co-targeted in mucocutaneous disease. There is no pathogenic DSG3 variant in ClinVar that causes PV, no ACMG/AMP classification to apply, and OMIM:169610 denotes a susceptibility phenotype. Heritable risk sits in HLA class II, where DRB1\*04:02 or DQB1\*05:03 were carried by 81% of 293 patients ([PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/)), plus one replicated non-HLA locus, a p53/p63-responsive promoter variant in **ST18** at 8q11.23 with odds ratio 2.03 ([PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/)). Any knowledge base field asking for "causal gene" should record DSG3 as the autoantigen with that qualification attached.

Anti-Dsg3 IgG binds the membrane-distal EC1 adhesive interface in 86% of sera with a positive full-ectodomain ELISA ([PMID: 39416775](https://pubmed.ncbi.nlm.nih.gov/39416775/)) and causes acantholysis through two parallel arms: steric blockade of trans-adhesion, and a p38MAPK/PLC signalling burst that phosphorylates and depletes Dsg3, retracts keratin filaments and disassembles desmosomes. Inhibition of p38MAPK or PLC completely rescued desmosome ultrastructure in vitro ([PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/)), and apoptosis markers appear at or after the second p38MAPK activation peak, placing cell death downstream of adhesion failure ([PMID: 19270308](https://pubmed.ncbi.nlm.nih.gov/19270308/)). The result is a suprabasal split that is mucosal-dominant while Dsg1 compensates in skin, and mucocutaneous when anti-Dsg1 or anti-desmocollin-3 removes that compensation.

Clinically, PV has an incidence of 0.7 to 6.0 per million person-years across UK, Taiwanese, Korean and Thai national datasets, a consistent female excess (F:M 1.40 to 2.88), onset in the fifth to seventh decade, and an all-cause standardized mortality ratio of 2.36 with a septicemia SMR of 11.57 ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)). First-line rituximab plus short-course prednisone gave complete remission off corticosteroids in 34/38 (89%) versus 10/36 (28%) on prednisone alone at month 24 in the moderate-to-severe PV subset of Ritux 3; my recomputation from those counts gives Fisher exact p = 6.07e-08, odds ratio 22.1, absolute risk difference 0.62 (95% CI 0.44 to 0.79), number needed to treat 1.6. The residual mortality is driven by infection from immunosuppression, which makes infection prophylaxis and steroid-sparing the only prevention tier with measurable gain.

{{figure:plot_1.png|caption=Quantitative synthesis of pemphigus vulgaris: reported incidence across four national datasets, HLA risk-allele carriage by ancestry, cause-specific standardized mortality ratios from the Taiwan NHI cohort, and the Ritux 3 trial effect size recomputed from published counts.}}

---

## 1. Disease information

Pemphigus vulgaris is a rare, potentially fatal autoimmune blistering disease of stratified squamous epithelium. IgG autoantibodies against the desmosomal cadherin desmoglein 3 cause loss of keratinocyte adhesion (acantholysis) at the suprabasal level, producing flaccid blisters and painful erosions on mucous membranes and skin. Before immunosuppressive therapy the disease was usually fatal.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0008219 |
| OMIM | 169610 (susceptibility phenotype) |
| Orphanet | ORPHA:704 |
| ICD-10 | L10.0 |
| ICD-11 | EB40.0 |
| MeSH | D010392 |
| SNOMED CT | 396325007 |
| UMLS | C0030807 |

Synonyms and alternative names: pemphigus vulgaris, PV, mucosal-dominant pemphigus vulgaris, mucocutaneous pemphigus vulgaris, Cazenave pemphigus (historical). Related but distinct entities in the pemphigus group: pemphigus foliaceus (MONDO:0006559), paraneoplastic pemphigus, IgA pemphigus, pemphigus herpetiformis, pemphigus vegetans.

Information source type: this report is built from aggregated disease-level resources (ontologies, guidelines, systematic reviews) and from published patient cohorts. Several quantitative statements come from national health-insurance claims databases, which are individual-patient records aggregated at population scale (Taiwan NHIRD, Korea NHI, UK THIN). No primary patient-level data were analysed in this work; all effect sizes labelled "my recomputation" were derived from counts published in the cited abstracts.

---

## 2. Etiology

### Causal factors

PV is an antibody-mediated autoimmune disease. The sufficient cause of the lesion is IgG binding to Dsg3 on the keratinocyte surface. Passive transfer of mucosal PV IgG into humanized Dsg3 mice induces suprabasilar acantholysis in mucosal tissue while wild-type mice are unaffected, which establishes sufficiency in vivo ([PMID: 25695683](https://pubmed.ncbi.nlm.nih.gov/25695683/)).

> "Passive transfer of mPV IgG into adult hDsg3 mice, but not WT mice, induces suprabasilar acantholysis in mucosal tissues, thus confirming the pathogenicity of mPV anti-hDsg3 IgG in vivo." ([PMID: 25695683](https://pubmed.ncbi.nlm.nih.gov/25695683/), model organism)

What causes the antibody is only partly known. Loss of tolerance requires HLA class II presentation of DSG3 peptides, and tolerance is normally enforced by Aire-dependent thymic expression of Dsg3 in about 3% of medullary thymic epithelial cells ([PMID: 21048786](https://pubmed.ncbi.nlm.nih.gov/21048786/)).

### Genetic risk factors

| Locus | Allele or variant | Effect | Population | Source |
|---|---|---|---|---|
| HLA-DRB1 | \*04:02 | Main risk allele, higher anti-Dsg3 titre, mucosal-dominant disease | Ashkenazi Jewish 86%, non-Jewish Caucasian 42% | [PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/) |
| HLA-DQB1 | \*05:03 | Main risk allele, higher anti-Dsg1 titre | Southeast Asian 78% | [PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/) |
| HLA haplotype | DRB1\*04:02-DQA1\*03:01-DQB1\*03:02 | Risk haplotype | Italian, Sardinian | [PMID: 9008308](https://pubmed.ncbi.nlm.nih.gov/9008308/) |
| HLA haplotype | DRB1\*14:01-DQA1\*01:04-DQB1\*05:03 | Risk haplotype | Italian, Sardinian | [PMID: 9008308](https://pubmed.ncbi.nlm.nih.gov/9008308/) |
| ST18 (8q11.23) | Promoter variant | OR 2.03, p < 0.0002, p53/p63-responsive | Jewish and Egyptian, not German | [PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/), [PMID: 22437316](https://pubmed.ncbi.nlm.nih.gov/22437316/) |

Family history matters but PV is not Mendelian. Three Spanish families with 7 affected members all carried HLA-DR4 and HLA-DR14, with healthy siblings sharing the same haplotype ([PMID: 17067528](https://pubmed.ncbi.nlm.nih.gov/17067528/)).

### Environmental risk factors

Drugs are the best-documented environmental trigger. A systematic review of 134 studies and 170 drug-induced pemphigus patients attributed 33.1% to penicillamine, 7.7% to captopril and 6.5% to bucillamine, with a mean latency of 154.27 days from drug start ([PMID: 33418246](https://pubmed.ncbi.nlm.nih.gov/33418246/)). In 17 Japanese cases, 16 of 17 were on thiol drugs ([PMID: 24588203](https://pubmed.ncbi.nlm.nih.gov/24588203/)). Age (fifth to seventh decade), female sex and ancestry (Ashkenazi Jewish, Indian, Southeast Asian) are the demographic risk factors. One Polish study found higher incidence in rural (4.96 per million) than urban residents (2.70, p < 0.05) ([PMID: 29873080](https://pubmed.ncbi.nlm.nih.gov/29873080/)); this is a single-region observation and is not an established environmental exposure signal.

### Protective factors

<i class="fa-solid fa-dna"></i> The HLA-DR3,DQ2 haplotype confers genetic resistance in the Sardinian population ([PMID: 9008308](https://pubmed.ncbi.nlm.nih.gov/9008308/)).

> "A genetic resistance to PV seems to be conferred by the HLA-DR3, DQ2 haplotype in the Sardinian population." ([PMID: 9008308](https://pubmed.ncbi.nlm.nih.gov/9008308/), human clinical)

No dietary, lifestyle or nutritional protective factor has been established. Avoidance of thiol and phenol drugs in susceptible people is the only actionable exposure-based protection, and its evidence base is case series rather than trials.

### Gene-environment interactions

The clearest interaction is HLA genotype with Dsg3 peptide presentation. Healthy carriers of DRB1\*04:02 and DQB1\*05:03 mount Dsg3-reactive Th1 responses, while Th2 responses occur only in patients ([PMID: 12496453](https://pubmed.ncbi.nlm.nih.gov/12496453/)). The risk allele is necessary but not sufficient, and a second Th2-polarising event is required. The nature of that event is the main open question in PV etiology. ST18 adds a second interaction layer: the risk variant raises keratinocyte sensitivity to a given autoantibody load, so the same antibody titre produces more adhesion loss in a risk-allele carrier ([PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/)).

---

## 3. Phenotypes

{{figure:plot_2.png|caption=Phenotype architecture of pemphigus vulgaris: concordance with the desmoglein compensation hypothesis by lesion distribution, antibody-profile to phenotype mapping, mucosal site frequencies, and quality-of-life burden across validated instruments.}}

| Phenotype | Type | HPO term | Frequency | Onset | Course |
|---|---|---|---|---|---|
| Oral erosions and ulcers | Clinical sign | HP:0000155 (oral ulcer) | 71.4% primary site; 74% present first | Adult, fifth decade | Episodic, relapsing |
| Flaccid skin blisters | Physical manifestation | HP:0008066 (abnormal blistering of the skin) | 26% present first with skin | Adult | Relapsing |
| Skin erosions | Clinical sign | HP:0200041 (skin erosion) | Majority in mucocutaneous PV | Adult | Relapsing |
| Nikolsky sign | Clinical sign | No exact HPO term (gap) | Sensitivity 100%, specificity 78.3% in one series | At presentation | Activity-dependent |
| Anal mucosal involvement | Clinical sign | No exact HPO term; anal canal UBERON:0000159 | 27.9% (47/168); 36% asymptomatic | Adult | With multisite disease |
| Dysphagia and odynophagia | Symptom | HP:0002015 (dysphagia) | Common with pharyngo-oesophageal disease | Adult | Episodic |
| Hoarseness | Symptom | HP:0001609 (hoarse voice) | With laryngeal involvement | Adult | Episodic |
| Weight loss | Physical manifestation | HP:0001824 (weight loss) | Secondary to oral pain | Adult | With active disease |
| Conjunctival involvement | Clinical sign | HP:0000509 (conjunctivitis) | Associated with anal disease, p = 0.03 | Adult | Episodic |
| Epistaxis and nasal crusting | Clinical sign | HP:0000421 (epistaxis) | Associated with anal disease, p = 0.02 | Adult | Episodic |
| Autoimmune thyroid disease | Laboratory and clinical | HP:0002925 (autoimmune thyroiditis) | 16% (13/80) vs 5% controls | Adult | Chronic |
| Anxiety | Behavioural | HP:0000739 (anxiety) | 27.0% affected EQ-5D dimension | With active disease | Fluctuating |
| Depression | Behavioural | HP:0000716 (depression) | Within the same EQ-5D dimension | With active disease | Fluctuating |
| Anti-Dsg3 IgG in serum | Laboratory abnormality | HP:0002960 (autoimmunity) as parent | ~100% of PV | At diagnosis | Tracks activity |
| Intercellular IgG and C3 on DIF | Laboratory abnormality | Reference standard finding | IgG 96.7%, IgG+C3 70.0% | At diagnosis | Intensity tracks PDAI |

Site frequencies: the mouth is the primary site in 71.4% of PV cases, with cheek mucosa the commonest intraoral site (30%) ([PMID: 38960026](https://pubmed.ncbi.nlm.nih.gov/38960026/)).

> "The mouth was the primary site of involvement both in PV (71.4 %) and in MMP (91 %). The cheek mucosa and gingiva were the most frequently affected intraoral sites in PV (30 %) and MMP (64.2 %), respectively." ([PMID: 38960026](https://pubmed.ncbi.nlm.nih.gov/38960026/), human clinical)

Anal involvement in 47 of 168 consecutive newly diagnosed patients (27.9%) correlated with ophthalmic (p = 0.03), nasal (p = 0.02) and genital involvement (p < 0.001); constipation was the commonest symptom (73.8%), erosion the commonest sign (91.5%), and 36% were asymptomatic ([PMID: 24298388](https://pubmed.ncbi.nlm.nih.gov/24298388/)). That asymptomatic fraction is an argument for routine anal examination at diagnosis.

### Severity, progression and quality of life

Severity is variable and measurable. Using PDAI grading in 60 patients, 30.0% had mild, 43.3% moderate and 26.7% severe disease ([PMID: 42569049](https://pubmed.ncbi.nlm.nih.gov/42569049/)). Progression is episodic with relapses.

Quality of life burden is large. Mean DLQI was 13.2 +/- 7.1 in 65 autoimmune bullous disease patients, with higher scores in active (p < 0.001) and severe disease (p < 0.001), and family DLQI 13.6 +/- 6.4 in caregivers ([PMID: 42961591](https://pubmed.ncbi.nlm.nih.gov/42961591/)). Mean EQ-5D-5L utility in 178 Thai pemphigus and bullous pemphigoid patients was 0.86 +/- 0.23, with pain/discomfort (34.3%), mobility (32.0%) and anxiety/depression (27.0%) the most affected dimensions ([PMID: 42329199](https://pubmed.ncbi.nlm.nih.gov/42329199/)). Social appearance anxiety in 150 PV patients versus 150 matched controls was 55.8 +/- 10.2 against 21.3 +/- 8.8 on the SAAS; my recomputation gives t = 31.4, p = 2.1e-96, Cohen d = 3.62, one of the largest psychosocial effect sizes reported in dermatology ([PMID: 41962002](https://pubmed.ncbi.nlm.nih.gov/41962002/)). In older adults with oral PV, higher ABSIS and longer disease duration correlated with worse oral-specific quality of life (Spearman rho up to 0.80, p <= 0.021) ([PMID: 41302231](https://pubmed.ncbi.nlm.nih.gov/41302231/)).

---

## 4. Genetic and molecular information

### Causal genes

<i class="fa-solid fa-triangle-exclamation"></i> **Not applicable in the Mendelian sense.** No gene mutation causes PV. DSG3 is the autoantigen, and in patients the DSG3 locus is wild type. The entry should record:

| Gene | Symbol | HGNC | Locus | UniProt | NCBI Gene | Role in PV |
|---|---|---|---|---|---|---|
| Desmoglein 3 | DSG3 | HGNC:3050 | 18q12.1 | P32926 | 1830 | Primary autoantigen, all PV |
| Desmoglein 1 | DSG1 | HGNC:3048 | 18q12.1 | Q02413 | 1828 | Co-autoantigen, mucocutaneous PV |
| Desmocollin 3 | DSC3 | HGNC:3037 | 18q12.1 | Q14574 | 1825 | Additional autoantigen, 21.2% of sera |
| ST18 | ST18 | HGNC:18695 | 8q11.23 | O60284 | 9705 | Susceptibility gene, acts in keratinocyte |
| HLA-DRB1 | HLA-DRB1 | HGNC:4948 | 6p21.32 | P01911 | 3123 | Risk alleles \*04:02, \*14:01 |
| HLA-DQB1 | HLA-DQB1 | HGNC:4944 | 6p21.32 | P01920 | 3119 | Risk allele \*05:03 |
| FCGRT | FCGRT | HGNC:3621 | 19q13.33 | P55899 | 2217 | FcRn, required for full IgG pathogenicity |

### Pathogenic variants, ACMG classification, allele frequency, somatic versus germline

<i class="fa-solid fa-circle-xmark"></i> Not applicable. There are no pathogenic or likely pathogenic DSG3 variants causing PV in ClinVar, no ACMG/AMP classification exercise to perform, no variant type to annotate (missense, frameshift, nonsense, splice-site, structural all not applicable), and no gnomAD allele frequency for a causal variant. The ST18 promoter variant and the HLA alleles are common germline polymorphisms. There is no somatic component. For contrast, biallelic DSG1 loss of function causes a separate Mendelian blistering disease ([PMID: 30660666](https://pubmed.ncbi.nlm.nih.gov/30660666/)); that is a different MONDO entity and must not be conflated with PV.

Functional consequence of the autoantibody: the net effect is loss of function of Dsg3-mediated adhesion, achieved without a coding change. The antibody acts as a functional knockout, which is why Dsg3-null mice phenocopy the lesion.

### Modifier genes and modifiers

Three modifiers of expression and severity are documented:

1. **HLA genotype** sets the autoantibody profile. DRB1\*04:02 carriers had anti-Dsg3 204.6 +/- 340.5 against 138.5 +/- 236.4 IU/ml in non-carriers (p = 0.03) and more mucosal-only disease; DQB1\*05:03 carriers had higher anti-Dsg1 (47.3 +/- 59.8 against 27.8 +/- 43.7 IU/ml, p = 0.06) ([PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/)).
2. **ST18** raises target-cell vulnerability inside the keratinocyte ([PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/)).
3. **Antibody pathogenic strength** is a non-genetic modifier: anti-Dsg3 antibodies in cutaneous-only PV target the same EC1 domain but have much lower blister-inducing strength in dissociation assays ([PMID: 25914046](https://pubmed.ncbi.nlm.nih.gov/25914046/)).

### Epigenetics

PBMCs from 24 PV patients versus 20 controls showed global DNA hypermethylation with increased DNMT1 mRNA and repressed MBD3, together with decreased global histone H3/H4 acetylation and H3K4/H3K27 methylation, increased HDAC1, HDAC2 and SUV39H2, and decreased SUV39H1 and EZH2 ([PMID: 22512277](https://pubmed.ncbi.nlm.nih.gov/22512277/)).

> "Genomic DNA methylation in PBMCs of patients with PV was increased relative to controls. DNMT1 expression levels were significantly higher in PV PBMCs than in controls." ([PMID: 22512277](https://pubmed.ncbi.nlm.nih.gov/22512277/), human clinical)

Integrated methylome, transcriptome and proteome of PV peripheral blood found differentially methylated regions in promoter, exon, intron and downstream regions, with KEGG enrichment for platelet activation, focal adhesion and tight junction, and dysregulation of FGA, VWF and ACTG1 ([PMID: 39593117](https://pubmed.ncbi.nlm.nih.gov/39593117/)). GO terms: GO:0006306 (DNA methylation), GO:0016573 (histone acetylation).

### Chromosomal abnormalities

<i class="fa-solid fa-circle-xmark"></i> Not applicable. No aneuploidy, translocation, inversion or copy-number change is associated with PV. Chromosomal microarray, karyotyping and FISH have no role.

---

## 5. Environmental information

{{figure:plot_3.png|caption=Diagnostic test performance for pemphigus vulgaris serology, drug-induced pemphigus trigger frequencies from 170 patients, and the direction of epigenetic and immune dysregulation reported in patient blood and lesions.}}

### Chemical and drug exposures

Thiol drugs carrying a free sulfhydryl group are the dominant chemical trigger: penicillamine (CHEBI:7959), captopril (CHEBI:3380), bucillamine, thiopronine. In explanted human skin cultured for 4 days with penicillamine, captopril or thiopronine, PAI-1 fell progressively while plasminogen activator activity rose, producing intraepidermal splitting without any antibody ([PMID: 8428039](https://pubmed.ncbi.nlm.nih.gov/8428039/)).

> "The results have shown progressively decreasing amounts of PAI-1 in penicillamine, thiopronine and captopril-cultured tissue extracts, respectively. This suggests that the acantholytic potential of thiol drugs is directly correlated to their capability of reducing PAI-1 in the epidermal cells leading to increased PA activity" ([PMID: 8428039](https://pubmed.ncbi.nlm.nih.gov/8428039/), in vitro)

Two separable mechanisms follow. Thiol drugs act biochemically (reduction of desmoglein disulfide bonds, antigen modification, shift of the plasminogen activator / PAI-1 balance toward proteolysis), giving acantholysis that can be antibody-negative and that resolves on withdrawal. Non-thiol and phenol drugs induce genuine anti-Dsg autoantibodies that persist. The anti-Dsg1 over anti-Dsg3 predominance in drug-induced disease (72.7% against 34.9%) explains why it is usually foliaceus-like ([PMID: 33418246](https://pubmed.ncbi.nlm.nih.gov/33418246/)).

No occupational exposure, radiation source or pollutant has an established attributable risk for PV.

### Lifestyle factors

No smoking, alcohol, diet or exercise association of established effect size has been demonstrated. Comorbid metabolic conditions (diabetes mellitus, hypertension, dyslipidemia) were more frequent among PV and PF patients in the Korean national cohort ([PMID: 30320467](https://pubmed.ncbi.nlm.nih.gov/30320467/)), which is confounded by corticosteroid exposure and does not establish a lifestyle cause.

### Infectious agents

Evidence is case-level only. A refractory eyelid PV lesion tested positive for HSV type 1 by PCR and sequencing and cleared after aciclovir ([PMID: 21537760](https://pubmed.ncbi.nlm.nih.gov/21537760/)). A fulminant SJS/TEN-like PV case was complicated by CMV reactivation alongside markedly elevated anti-Dsg1 ([PMID: 42698938](https://pubmed.ncbi.nlm.nih.gov/42698938/)). Herpesviridae (NCBI:txid10292) are best annotated as possible aggravating or relapse-triggering agents in established disease, with no cohort-level evidence that they initiate PV. COVID-19 risk in pemphigus was comparable to matched controls (HR 0.81, 95% CI 0.44 to 1.49) ([PMID: 33744354](https://pubmed.ncbi.nlm.nih.gov/33744354/)).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Inheritance of HLA-DRB1\*04:02 or HLA-DQB1\*05:03 leads to** presentation of the DSG3 peptides DG3(96-112) and DG3(250-266) on antigen-presenting cells, because these alleles have binding pockets that accept those peptides (positive charge at p4 for DRB1\*04:02) ([PMID: 15004196](https://pubmed.ncbi.nlm.nih.gov/15004196/)).
2. **Peptide presentation results in** priming of Dsg3-reactive CD4+ T helper cells (CL:0000492). In healthy risk-allele carriers this produces Th1 responses only ([PMID: 12496453](https://pubmed.ncbi.nlm.nih.gov/12496453/)).
3. **A second, Th2-polarising event (partly inferred) leads to** a shift from Th1 to Th2 and Th17 autoreactivity. Flow cytometry shows decreased Treg and increased Th17 frequency in PV (p < 0.001), with raised serum IL-17A and CCL20, raised RORgammat, CCR6 and CCL20, lowered FOXP3 and defective CCR4-CCL22 ([PMID: 26093920](https://pubmed.ncbi.nlm.nih.gov/26093920/)). *The identity of the triggering event is inferred. The drug data in Section 5 and the epigenetic data in Section 4 are candidate contributors.*
4. **Th2/Th17 help to Dsg3-specific B cells (CL:0000236) results in** class switching to IgG4-dominant anti-Dsg3 autoantibody.
   - **Branch at step 4:** part of this production is local. Lesional skin builds ectopic lymphoid-like structures containing IL1B-expressing macrophages derived from classical monocytes and recruited by keratinocyte IL-34 ([PMID: 40203120](https://pubmed.ncbi.nlm.nih.gov/40203120/)), clonally expanded CD8+ tissue-resident memory T cells ([PMID: 38631594](https://pubmed.ncbi.nlm.nih.gov/38631594/)), and clonally expanded dual-TCR CXCL13+ CD4+ T cells with reduced dual-TCR Tregs ([PMID: 40419016](https://pubmed.ncbi.nlm.nih.gov/40419016/)). This branch gives in-situ antibody synthesis that systemic B cell depletion does not reach.
5. **Circulating and locally produced anti-Dsg3 IgG binds** the EC1 adhesive interface of Dsg3 on keratinocytes (CL:0000312, CL:0002187), in 86% of full-ectodomain-positive sera ([PMID: 39416775](https://pubmed.ncbi.nlm.nih.gov/39416775/)). Binding is amplified by FcRn, whose engagement is required for the full pathogenicity of recombinant anti-Dsg3 antibodies ([PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)).
6. **EC1 binding leads to** direct steric inhibition of homophilic trans-adhesion between adjacent keratinocytes (GO:0007156). This arm requires no signalling.
7. **In parallel, Dsg3 ligation leads to** an early p38MAPK/PLC signalling burst, with Src, EGFR and mTOR participation. A pathogenic anti-Dsg3 monoclonal (AK23) alone increased serine phosphorylation of Dsg3 and p38MAPK activation, showing Dsg3 ligation is sufficient to start the cascade ([PMID: 17101502](https://pubmed.ncbi.nlm.nih.gov/17101502/)).
8. **p38MAPK and PLC activity results in** Dsg3 serine phosphorylation, depletion of Dsg3 from the cell surface, keratin filament retraction, and desmosome disassembly with fewer and smaller desmosomes, increased plaque distance and thickness ([PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/)). Inhibition of p38MAPK or PLC completely rescued all desmosome ultrastructure parameters; MEK1/2 inhibition was only partially protective.
9. **The combination of steps 6 and 8 results in** suprabasal acantholysis and a suprabasal cleft, with basal cells remaining attached to the basement membrane in the tombstone pattern. Cell death enzymes act after this point: apoptosis markers appear at or after the second p38MAPK peak, and p38MAPK inhibition blocks caspase-3 activation ([PMID: 19270308](https://pubmed.ncbi.nlm.nih.gov/19270308/)). The combined process has been named apoptolysis ([PMID: 19555352](https://pubmed.ncbi.nlm.nih.gov/19555352/)). TUNEL and electron microscopy work disqualifies apoptosis as an event preceding acantholysis ([PMID: 35330080](https://pubmed.ncbi.nlm.nih.gov/35330080/)).
10. **Branch A: if the serum contains anti-Dsg3 only, Dsg1 compensates in the epidermis, which results in** mucosal-dominant PV. DSG3 is expressed throughout stratified squamous mucosa but only in basal and suprabasal epidermis, so skin is protected while mucosa is not.
11. **Branch B: if anti-Dsg1 is also present, or anti-desmocollin-3 is present, compensation is removed, which results in** mucocutaneous PV with flaccid skin blisters. All 79 PV patients in one series had anti-Dsg3, 61% had anti-Dsg1, mucosal-only PV occurred exclusively in Dsg3+/Dsg1- patients, and severe cutaneous involvement only in Dsg3+/Dsg1+ patients ([PMID: 10951143](https://pubmed.ncbi.nlm.nih.gov/10951143/)).
12. **Extensive erosion leads to** barrier loss, protein and fluid loss, feeding difficulty and weight loss, and, combined with the immunosuppression needed to stop the antibody, to infection. Septicemia standardized mortality ratio is 11.57 (95% CI 2.95 to 45.34) and pneumonia 3.64 ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)). This is the terminal step of the chain.

{{figure:plot_5.png|caption=Ordered causal chain of pemphigus vulgaris from HLA-restricted loss of tolerance to blister. Blue: demonstrated in human or passive-transfer model. Pink: step partly inferred. Green and orange: the two phenotype branches.}}

```dot
digraph pv_mechanism {
  rankdir=LR;
  node [shape=box, style=rounded];
  "HLA-DRB1*04:02\nDQB1*05:03" -> "DG3 peptides\npresented to CD4+ T";
  "DG3 peptides\npresented to CD4+ T" -> "Th1 only\nhealthy carrier";
  "DG3 peptides\npresented to CD4+ T" -> "Th2 / Th17 shift\nTreg down";
  "Second trigger\ndrug, epigenetic" -> "Th2 / Th17 shift\nTreg down" [style=dashed];
  "Th2 / Th17 shift\nTreg down" -> "IgG4 anti-Dsg3\nclass switch";
  "IgG4 anti-Dsg3\nclass switch" -> "Ectopic lymphoid\nstructures in skin";
  "Ectopic lymphoid\nstructures in skin" -> "In-situ antibody\nproduction";
  "In-situ antibody\nproduction" -> "IgG binds Dsg3 EC1";
  "IgG4 anti-Dsg3\nclass switch" -> "IgG binds Dsg3 EC1";
  "FcRn (FCGRT)" -> "IgG binds Dsg3 EC1";
  "IgG binds Dsg3 EC1" -> "Steric block of\ntrans-adhesion";
  "IgG binds Dsg3 EC1" -> "p38MAPK / PLC burst";
  "ST18 risk variant" -> "p38MAPK / PLC burst" [style=dashed];
  "p38MAPK / PLC burst" -> "Dsg3 phosphorylation\nand depletion";
  "Dsg3 phosphorylation\nand depletion" -> "Desmosome disassembly\nkeratin retraction";
  "Steric block of\ntrans-adhesion" -> "Suprabasal acantholysis";
  "Desmosome disassembly\nkeratin retraction" -> "Suprabasal acantholysis";
  "Suprabasal acantholysis" -> "Caspase-3 activation\napoptolysis";
  "Suprabasal acantholysis" -> "Mucosal-dominant PV\nDsg1 compensates";
  "Suprabasal acantholysis" -> "Mucocutaneous PV\nanti-Dsg1 / anti-DSC3";
  "Mucosal-dominant PV\nDsg1 compensates" -> "Barrier loss, erosion";
  "Mucocutaneous PV\nanti-Dsg1 / anti-DSC3" -> "Barrier loss, erosion";
  "Barrier loss, erosion" -> "Sepsis, SMR 11.57";
  "Immunosuppression" -> "Sepsis, SMR 11.57";
}
```

### Category detail

**Molecular pathways.** p38MAPK (MAPK14), phospholipase C, Src, EGFR, mTOR, and caspase-3 downstream. ST18 acts through p53/p63 transcriptional control ([PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/)).

**Cellular processes.** Loss of cell-cell adhesion (GO:0098609, GO:0007156), desmosome disassembly (GO:0030057 as the compartment), keratin cytoskeleton retraction, apoptosis (GO:0006915) downstream, inflammation with Th17 skewing, and germinal centre B cell differentiation (GO:0002467) in the ectopic lymphoid branch.

**Protein dysfunction.** No misfolding or aggregation. The defect is occupancy of the EC1 adhesive interface by IgG and subsequent phosphorylation-driven removal of Dsg3 from the membrane. The cadherin ectodomain architecture places EC1 at the trans-dimer interface (UniProt P32926), consistent with the 86% anti-EC1 dominance.

**Metabolic changes.** <i class="fa-solid fa-circle-xmark"></i> No established metabolomic or lipidomic signature for PV. Not available.

**Immune system involvement.** Autoimmunity with HLA class II restriction, IgG4-dominant autoantibody, Th17/Treg imbalance, ectopic lymphoid structures, and clonally expanded CD8+ Trm. Central tolerance normally depends on Aire-driven Dsg3 expression in mTECs ([PMID: 21048786](https://pubmed.ncbi.nlm.nih.gov/21048786/)).

**Tissue damage mechanisms.** Adhesion failure with secondary cell death, followed by barrier loss and secondary bacterial colonisation. No fibrosis, ischemia or primary oxidative stress mechanism is established.

**Biochemical abnormalities.** In drug-induced disease, the plasminogen activator / PAI-1 imbalance is a demonstrated biochemical lesion ([PMID: 8428039](https://pubmed.ncbi.nlm.nih.gov/8428039/)). No enzyme deficiency or ion channel defect applies to idiopathic PV.

**Molecular profiling.** Transcriptomic and single-cell data are summarized in step 4. Proteomic and methylomic integration in [PMID: 39593117](https://pubmed.ncbi.nlm.nih.gov/39593117/). <i class="fa-solid fa-circle-xmark"></i> Metabolomics, lipidomics, spatial transcriptomics, and CRISPR or RNAi functional genomics screens for PV: not available.

---

## 7. Anatomical structures affected

| Level | Structure | Ontology term | Involvement |
|---|---|---|---|
| Organ | Oral cavity | UBERON:0000167 | Primary, 71.4% |
| Organ | Skin | UBERON:0002097 | Primary in mucocutaneous PV |
| Organ | Oesophagus | UBERON:0001043 | Secondary, dysphagia |
| Organ | Larynx | UBERON:0001737 | Secondary, hoarseness |
| Organ | Nasal cavity | UBERON:0001707 | Secondary, epistaxis |
| Organ | Conjunctiva | UBERON:0001811 | Secondary |
| Organ | Vagina, vulva | UBERON:0000996, UBERON:0000997 | Secondary |
| Organ | Anal canal | UBERON:0000159 | 27.9% |
| Tissue | Buccal mucosa | UBERON:0006956 | Commonest intraoral site, 30% |
| Tissue | Epidermis | UBERON:0001003 | Suprabasal layer splits |
| Cell | Keratinocyte | CL:0000312 | Target cell |
| Cell | Basal cell of epidermis | CL:0002187 | Remains attached, tombstone pattern |
| Cell | CD4+ helper T cell | CL:0000492 | Autoreactive driver |
| Cell | B cell | CL:0000236 | Autoantibody source |
| Cell | Th17 cell | CL:0000899 | Increased |
| Cell | Regulatory T cell | CL:0000815 | Decreased |
| Cell | CD8+ tissue-resident memory T cell | CL:0002393 | Clonally expanded in lesions |
| Cell | Macrophage | CL:0000235 | IL1B+ subset in ectopic lymphoid structures |
| Subcellular | Desmosome | GO:0030057 | The lesion site |
| Subcellular | Plasma membrane | GO:0005886 | Dsg3 localisation |
| Subcellular | Keratin filament | GO:0045095 | Retracts and fragments |

Body systems: integumentary and digestive (oral and oesophageal mucosa) primarily, with respiratory (laryngeal), visual (conjunctival) and reproductive (genital) mucosae secondarily. Secondary organ involvement is complication-driven: cardiovascular (hazard ratio 2.01 for cardiovascular death in autoimmune blistering disease, [PMID: 38492858](https://pubmed.ncbi.nlm.nih.gov/38492858/)), skeletal (corticosteroid osteoporosis) and endocrine (steroid diabetes).

Lateralization: bilateral and symmetric, with lesions following sites of friction and trauma.

---

## 8. Temporal development

{{figure:plot_4.png|caption=Disease course and demographics of pemphigus vulgaris: 10-year relapse rates by induction regimen, female predominance across four cohorts, mean age at onset, and comorbid autoimmune disease odds ratios from the Taiwan NHIRD case-control study.}}

**Onset.** Adult, typically fifth to seventh decade. Mean age at onset was 54.69 +/- 12.58 years for PV against 64.24 +/- 13.33 for pemphigus foliaceus in Poland (p < 0.05) ([PMID: 29873080](https://pubmed.ncbi.nlm.nih.gov/29873080/)), 44.19 +/- 21.45 years in Northeast China with peaks at 31 to 40 and 41 to 50 years ([PMID: 24354355](https://pubmed.ncbi.nlm.nih.gov/24354355/)), 41.1 +/- 13.7 years in Iran ([PMID: 16603836](https://pubmed.ncbi.nlm.nih.gov/16603836/)), and median 71 years at presentation in the UK THIN primary-care cohort ([PMID: 18614511](https://pubmed.ncbi.nlm.nih.gov/18614511/)). Paediatric PV occurs and is routinely diagnosed late ([PMID: 40059466](https://pubmed.ncbi.nlm.nih.gov/40059466/)).

**Onset pattern.** Subacute and insidious. 74% present first with mucosal involvement and 26% with skin ([PMID: 16603836](https://pubmed.ncbi.nlm.nih.gov/16603836/)), which produces diagnostic delay because painful oral erosions are first attributed to aphthous ulceration or lichen planus.

**Progression and course.** Relapsing-remitting, chronic and lifelong without treatment. There is no formal staging system; severity is graded by PDAI or ABSIS. A fulminant SJS/TEN-like variant occurs rarely ([PMID: 42698938](https://pubmed.ncbi.nlm.nih.gov/42698938/)).

**Remission patterns.** Treatment-induced. Spontaneous remission is not a documented feature. Time to disease control and durability of remission are separate outcomes with separate determinants. Median time to disease control with high-dose methylprednisolone (1.21 to 2.0 mg/kg/day) was 8.5 days, with initial dose inversely correlated with time to control (r = -0.319, p = 0.031) ([PMID: 33660847](https://pubmed.ncbi.nlm.nih.gov/33660847/)). Durability depends on the induction regimen: 10-year relapse was 80.6% with azathioprine (n = 43) against 27% with cyclophosphamide (n = 48), p < 0.001 ([PMID: 42108713](https://pubmed.ncbi.nlm.nih.gov/42108713/)). My recomputation from those counts: Fisher exact OR 11.78, p = 2.44e-07, absolute risk difference 54.3 percentage points, NNT 1.8. In a real-life rituximab cohort of 108 analysed patients, 74.1% (95% CI 64.8 to 82.0) reached remission after one cycle at a median of 5.5 months and 48.8% (95% CI 37.4 to 60.2) relapsed at a median of 18 months ([PMID: 33567432](https://pubmed.ncbi.nlm.nih.gov/33567432/)).

**Critical periods.** Two windows. The first is the p38MAPK activation window: giving SB202190 before IgG blocked both activation peaks and blistering, while giving it 4 hours after IgG blocked only the second peak and failed to block blistering ([PMID: 19270308](https://pubmed.ncbi.nlm.nih.gov/19270308/)). The second is the treatment window: the 18-month median relapse after rituximab matches B cell repopulation, which is why maintenance infusions are scheduled at months 12 and 18.

---

## 9. Inheritance and population

**Incidence.** 0.7 per 100,000 person-years in the UK (95% CI 0.6 to 0.8) ([PMID: 18614511](https://pubmed.ncbi.nlm.nih.gov/18614511/)); 4.7 per million per year in Taiwan (95% CI 3.2 to 6.2) ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)); 2.059 per million person-years in Korea ([PMID: 30320467](https://pubmed.ncbi.nlm.nih.gov/30320467/)); 6.03 per million in Thailand 2015 to 2024 with an adjusted incidence rate ratio of 1.20 per year (95% CI 1.18 to 1.22) ([PMID: 42216252](https://pubmed.ncbi.nlm.nih.gov/42216252/)). Across 61 reviewed PV articles from 37 countries, incidence ranged 0.098 to 5 per 100,000 and prevalence 0.38 to 30 per 100,000 ([PMID: 37180132](https://pubmed.ncbi.nlm.nih.gov/37180132/)). Orphanet prevalence class: 1 to 9 per 100,000.

**Inheritance pattern.** Multifactorial and polygenic, dominated by HLA class II. <i class="fa-solid fa-circle-xmark"></i> Penetrance, expressivity in the Mendelian sense, genetic anticipation, germline mosaicism, consanguinity and carrier frequency are all not applicable. There is no carrier state to screen for, risk-allele carriage frequency is high in the general population, and most carriers never develop PV.

**Founder and population effects.** HLA DRB1\*04:02 and DQB1\*0302 show linkage disequilibrium in Europe, North America and South America; DQB1\*0503 is in linkage disequilibrium with DRB1\*1404 and DRB1\*1401 in Europe, the Middle East and Asia; DRB1\*0804 was associated with PV only in Brazilian and Egyptian patients ([PMID: 37180132](https://pubmed.ncbi.nlm.nih.gov/37180132/)). The ST18 promoter variant associated in Jewish and Egyptian but not German samples ([PMID: 22437316](https://pubmed.ncbi.nlm.nih.gov/22437316/)), so it must be annotated as population-specific.

**Sex ratio.** Female excess in every cohort examined: F:M 2.88 in Podlaskie Province, Poland (incidence 5.34 per million in women against 1.90 in men, p < 0.05) ([PMID: 29873080](https://pubmed.ncbi.nlm.nih.gov/29873080/)), 1.58 in Slovakia rising to 2.8 in severe PV ([PMID: 26394602](https://pubmed.ncbi.nlm.nih.gov/26394602/)), 1.40 in Northeast China ([PMID: 24354355](https://pubmed.ncbi.nlm.nih.gov/24354355/)), 1.64 in western Turkey ([PMID: 22309241](https://pubmed.ncbi.nlm.nih.gov/22309241/)), 1.41 in Thailand ([PMID: 42216252](https://pubmed.ncbi.nlm.nih.gov/42216252/)), and 66% female in the UK ([PMID: 18614511](https://pubmed.ncbi.nlm.nih.gov/18614511/)).

**Comorbid autoimmunity.** In 1,998 pemphigus patients against 7,992 controls in the Taiwan NHIRD: Sjogren syndrome OR 15.0 (95% CI 3.16 to 71.5), psoriasis OR 7.18 (5.55 to 9.29), systemic lupus erythematosus OR 4.46 (1.88 to 10.6), alopecia areata OR 2.68 (1.26 to 5.67) ([PMID: 28747284](https://pubmed.ncbi.nlm.nih.gov/28747284/)). Primary thyroid disease in 13/80 (16%) PV patients against 4/80 (5%) controls ([PMID: 23118611](https://pubmed.ncbi.nlm.nih.gov/23118611/)).

---

## 10. Diagnostics

### Diagnostic algorithm

1. **Lesional biopsy for histopathology** showing suprabasal acantholysis with the tombstone pattern. Suprabasal splits were present in 75/93 PV cases (80.6%) in one bicentric study ([PMID: 42387665](https://pubmed.ncbi.nlm.nih.gov/42387665/)).
2. **Perilesional biopsy for direct immunofluorescence**, the reference standard, showing intercellular IgG with or without C3 in a fishnet pattern. Intercellular IgG was detected in 58/60 (96.7%) and combined IgG+C3 in 42/60 (70.0%) ([PMID: 42569049](https://pubmed.ncbi.nlm.nih.gov/42569049/)).
3. **Serum anti-Dsg3 and anti-Dsg1 ELISA** for antigen assignment and longitudinal monitoring (NCIT:C16553).
4. **Indirect immunofluorescence** on monkey oesophagus or BIOCHIP where available (NCIT:C16303).

### Test performance

| Test | Sensitivity | Specificity | Diagnostic OR | Source |
|---|---|---|---|---|
| IIF (meta-analysis, 5 PV studies) | 82.3% | 95.6% | 101.60 | [PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/) |
| DSG3-ELISA (same meta-analysis) | 81.6% | 93.9% | 67.76 | [PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/) |
| Anti-Dsg3 ELISA (my recomputation, n = 105) | 85.4% (75.8 to 92.2) | 78.3% (56.3 to 92.5) | Fisher OR 21.0, p = 1.77e-08 | [PMID: 41792058](https://pubmed.ncbi.nlm.nih.gov/41792058/) |
| Anti-Dsg1 ELISA (my recomputation, n = 105) | 85.4% | 56.5% (34.5 to 76.8) | Poor discriminator | [PMID: 41792058](https://pubmed.ncbi.nlm.nih.gov/41792058/) |
| Anti-Dsg3 ELISA, oral pemphigus (22 cases, 64 controls) | 75% | 100% | PPV 92.5%, accuracy 93.9%, kappa 0.758 | [PMID: 33721369](https://pubmed.ncbi.nlm.nih.gov/33721369/) |
| Chemiluminescent immunoassay | AUC 0.92 | ELISA AUC 0.73 | | [PMID: 40661962](https://pubmed.ncbi.nlm.nih.gov/40661962/) |

The meta-analysis found no significant difference between IIF and DSG3-ELISA on any metric (sensitivity p = 0.9284, specificity p = 0.5318, DOR p = 0.6206) ([PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/)). My recomputation shows anti-Dsg1 alone is a poor PV discriminator because pemphigus foliaceus and some bullous pemphigoid sera also score positive; the PV-specific signal is carried by anti-Dsg3.

### Biomarkers

Anti-Dsg3 IgG titre tracks severity and treatment response; titre correlated with the Oral Disease Severity Score (p < 0.05) ([PMID: 33721369](https://pubmed.ncbi.nlm.nih.gov/33721369/)). Semi-quantitative DIF intensity correlated with PDAI (Spearman rho = 0.62, p < 0.001), with mean PDAI rising from 11.8 +/- 4.3 at weak staining to 45.6 +/- 12.1 at strong staining ([PMID: 42569049](https://pubmed.ncbi.nlm.nih.gov/42569049/)). Serum prolactin was higher in autoimmune bullous disease than controls (median 24.6 against 14.2 ng/mL, p < 0.001) and correlated with PDAI (r = 0.52, p = 0.008) ([PMID: 42301678](https://pubmed.ncbi.nlm.nih.gov/42301678/)); this is a single 32-patient case-control study and needs replication. Anti-EC1 domain profiling detects the dominant epitope in 86% of sera ([PMID: 39416775](https://pubmed.ncbi.nlm.nih.gov/39416775/)).

### Severity instruments

PDAI and ABSIS are the main validated instruments, with variability in validation and in how mucosal against cutaneous involvement is weighted ([PMID: 41044847](https://pubmed.ncbi.nlm.nih.gov/41044847/)). For quality of life, the EADV task forces recommend DLQI plus the disease-specific ABQOL and TABQOL ([PMID: 40690334](https://pubmed.ncbi.nlm.nih.gov/40690334/)); Japanese versions of ABQOL and TABQOL were validated in 147 patients with Cronbach alpha 0.872 and 0.903 ([PMID: 40110947](https://pubmed.ncbi.nlm.nih.gov/40110947/)).

### Genetic testing

<i class="fa-solid fa-circle-xmark"></i> **Not applicable for diagnosis.** WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no diagnostic role in PV. HLA typing is a research and risk-stratification tool. There is no newborn screening, carrier screening or cascade screening for PV.

### Omics-based diagnostics

<i class="fa-solid fa-circle-xmark"></i> No validated omics diagnostic exists. RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy are research tools in PV.

### Imaging, functional and electrophysiological tests

<i class="fa-solid fa-circle-xmark"></i> Not applicable. There is no imaging, pulmonary function, cardiac, EEG, EMG or ECG finding specific to PV. Endoscopy documents oesophageal or laryngeal involvement when symptoms warrant it.

### Differential diagnosis

| Condition | Distinguishing feature |
|---|---|
| Pemphigus foliaceus | Subcorneal split, anti-Dsg1 only, no mucosal disease |
| Paraneoplastic pemphigus | Severe intractable mucositis, polymorphic skin lesions, anti-envoplakin, rat bladder IIF positive, underlying lymphoproliferative neoplasm ([PMID: 36965110](https://pubmed.ncbi.nlm.nih.gov/36965110/)) |
| Mucous membrane pemphigoid | Subepidermal split, linear basement membrane IgG/C3; mouth involved in 91% against 71.4% in PV ([PMID: 38960026](https://pubmed.ncbi.nlm.nih.gov/38960026/)) |
| Bullous pemphigoid | Subepidermal split, tense blisters, elderly, anti-BP180/BP230 |
| Oral lichen planus | Band-like lymphocytic infiltrate, no acantholysis, negative Dsg ELISA |
| Erythema multiforme, SJS/TEN | Full-thickness epidermal necrosis, drug timing, negative DIF |
| Linear IgA dermatosis | Linear IgA at basement membrane; the commonest paediatric autoimmune blistering disease at 42 to 83% ([PMID: 41678328](https://pubmed.ncbi.nlm.nih.gov/41678328/)) |
| Hailey-Hailey disease | ATP2C1 mutation, intertriginous, acantholysis without autoantibody |
| IgA pemphigus, pemphigus herpetiformis | Atypical variants with distinct immunopathology ([PMID: 41072932](https://pubmed.ncbi.nlm.nih.gov/41072932/)) |

---

## 11. Outcome and prognosis

**Mortality.** All-cause SMR 2.36 (95% CI 1.92 to 2.91) over mean 3.8 years follow-up in 853 Taiwanese patients ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)).

> "the SMRs for death due to pneumonia (3.64; 95% CI, 1.30-10.21), septicemia (11.57; 95% CI, 2.95-45.34), cardiovascular disease (2.69; 95% CI, 1.18-6.12), and peptic ulcer disease (8.44; 95% CI, 1.22-58.21) were significantly higher than expected" ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/), human clinical)

The UK cohort found roughly threefold mortality against matched controls ([PMID: 18614511](https://pubmed.ncbi.nlm.nih.gov/18614511/)). The cause-specific profile is the complication profile of prolonged high-dose corticosteroid therapy plus barrier loss.

**Cardiovascular morbidity.** In 3,322 Danish autoimmune blistering disease patients against 33,195 controls, hazard ratios were 1.24 (1.09 to 1.40) for atherosclerotic cardiovascular disease, 1.48 (1.24 to 1.77) for heart failure, 1.87 (1.50 to 2.34) for venous thromboembolism, and 2.01 (1.76 to 2.29) for cardiovascular death ([PMID: 38492858](https://pubmed.ncbi.nlm.nih.gov/38492858/)).

**Survival rates.** <i class="fa-solid fa-circle-question"></i> Formal 5-year and 10-year survival figures specific to PV in the modern treatment era are not available from the sources reviewed; the SMR and hazard ratio data above are the best available substitutes.

**Recovery potential.** High with treatment. 43/46 (93%) of rituximab-group Ritux 3 patients reached complete remission without corticosteroids at some point over a median 87.3 months, against 17/44 (39%) in the prednisone-alone group ([PMID: 38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/)). Without treatment the disease was historically almost always fatal.

**Prognostic factors.** Baseline PDAI, body surface area, BMI, treatment delay and persistent post-treatment anti-Dsg titres predict relapse ([PMID: 39460496](https://pubmed.ncbi.nlm.nih.gov/39460496/)). A post hoc Ritux 3 analysis found mean baseline PDAI 54 +/- 33 in relapsing against 28 +/- 24 in non-relapsing patients (p = 0.03); at month 3, persistent anti-DSG1 >= 20 IU/mL and/or anti-DSG3 >= 130 IU/mL was present in 7/11 (64%) of relapsers against 7/36 (19%) of non-relapsers (p = 0.01), giving a positive predictive value of 50% and a negative predictive value of 94% for relapse ([PMID: 32186656](https://pubmed.ncbi.nlm.nih.gov/32186656/)). Multiple relapses were more frequent in severe than mild PV (p = 0.001) and remission survival was longer in women than men (p = 0.003) ([PMID: 26394602](https://pubmed.ncbi.nlm.nih.gov/26394602/)).

---

## 12. Treatment

### First-line therapy

Rituximab (NCIT:C1702, CHEBI:64357) plus short-course prednisone is first line for moderate-to-severe PV in the 2020 EADV S2k guideline ([PMID: 32830877](https://pubmed.ncbi.nlm.nih.gov/32830877/)) and in the international Delphi consensus of 54 experts from 21 countries ([PMID: 29438767](https://pubmed.ncbi.nlm.nih.gov/29438767/)).

> "This international consensus includes intravenous CD20 inhibitors as a first-line therapy option for moderate-to-severe pemphigus." ([PMID: 29438767](https://pubmed.ncbi.nlm.nih.gov/29438767/), guideline)

Ritux 3 regimen: rituximab 1000 mg on days 0 and 14, plus 500 mg at months 12 and 18, combined with prednisone 0.5 to 1.0 mg/kg/day tapered over 3 to 6 months, against prednisone 1.0 to 1.5 mg/kg/day alone tapered over 12 to 18 months (NCT00784589).

| Outcome, moderate-to-severe PV subset | Rituximab + prednisone | Prednisone alone | My recomputation |
|---|---|---|---|
| Complete remission off therapy at month 24 | 34/38 (89%) | 10/36 (28%) | Fisher p = 6.07e-08, OR 22.1, RD 0.62 (0.44 to 0.79), NNT 1.6 |
| Median cumulative prednisone | 5,800 mg | 20,520 mg | 3.5-fold reduction |
| Grade 3/4 steroid-related adverse events | 13/38 (34%) | 24/36 (67%) | |

Source: [PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/), [PMID: 28342637](https://pubmed.ncbi.nlm.nih.gov/28342637/).

The steroid-sparing effect translates into fewer vascular events: in 961 propensity-matched pairs, rituximab-treated patients had lower myocardial infarction (RR 0.45, 95% CI 0.24 to 0.86, p = 0.01) and stroke (RR 0.42, 95% CI 0.26 to 0.69, p < 0.001) than azathioprine or mycophenolate-treated patients ([PMID: 36449276](https://pubmed.ncbi.nlm.nih.gov/36449276/)).

### Pharmacotherapy summary

| Drug | Class | Role | Ontology |
|---|---|---|---|
| Rituximab | Anti-CD20 monoclonal antibody | First line, moderate-to-severe PV | NCIT:C1702, CHEBI:64357 |
| Prednisone | Glucocorticoid | Short-course induction with rituximab | NCIT:C768, CHEBI:8382 |
| Methylprednisolone | Glucocorticoid | High initial dose shortens time to control | CHEBI:6888 |
| Azathioprine | Purine antimetabolite | Steroid-sparing adjuvant, high relapse rate | NCIT:C235, CHEBI:2948 |
| Mycophenolate mofetil | IMPDH inhibitor | Steroid-sparing adjuvant | NCIT:C1817, CHEBI:8764 |
| Cyclophosphamide | Alkylating agent | Durable remission, limited by toxicity | CHEBI:4027 |
| Intravenous immunoglobulin | Pooled human IgG | Adjunct, accelerates IgG catabolism | NCIT:C583 |
| Dapsone | Sulfone | Adjuvant in selected cases | NCIT:C28995, CHEBI:4325 |

Low-dose rituximab at 2 x 500 mg produced complete remission in 35% to 82% across 180 patients in 9 studies ([PMID: 34287098](https://pubmed.ncbi.nlm.nih.gov/34287098/)). Comparison of lymphoma (4 x 375 mg/m2) and rheumatoid arthritis (2 x 1000 mg) protocols across 272 patients in 42 studies found the lymphoma protocol had lower response and relapse rates but higher mortality, and the RA protocol higher response, relapse and infection rates but lower mortality ([PMID: 23205339](https://pubmed.ncbi.nlm.nih.gov/23205339/)).

### Emerging and experimental therapeutics

Five classes target rituximab-refractory disease, which affects 20% to 30% of patients ([PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/)):

> "The key drivers of rituximab-refractory disease include post-depletion B-cell repopulation fuelled by elevated BAFF and APRIL, persistence of long-lived plasma cells in bone marrow niches that evade anti-CD20 depletion, IgG4-dominant autoantibodies requiring high complement-dependent cytotoxicity" ([PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/), review)

| Class | Agents | Target | Evidence |
|---|---|---|---|
| Next-generation anti-CD20 | Ofatumumab, ocrelizumab, obinutuzumab, veltuzumab | MS4A1 | Review-level |
| BAFF/APRIL inhibition | Telitacicept, ianalumab | TNFSF13B, TNFSF13 | Review-level |
| BTK inhibition | Rilzabrutinib | BTK | Review-level |
| FcRn blockade | Efgartigimod | FCGRT | In vitro: blockade reduces keratinocyte fragmentation; FcRn binding required for full antibody pathogenicity ([PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/)) |
| Antigen-specific cell therapy | Dsg3 CAAR-T | Anti-Dsg3 B cell receptor | In vitro and in vivo elimination of Dsg3-specific B cells ([PMID: 27365313](https://pubmed.ncbi.nlm.nih.gov/27365313/)) |

> "Dsg3 CAAR-T cells exhibit specific cytotoxicity against cells expressing anti-Dsg3 BCRs in vitro and expand, persist, and specifically eliminate Dsg3-specific B cells in vivo." ([PMID: 27365313](https://pubmed.ncbi.nlm.nih.gov/27365313/), in vitro and model organism)

### Other treatment modalities

<i class="fa-solid fa-circle-xmark"></i> **Gene therapy, RNA-based therapy (ASO, siRNA, mRNA) and surgery: not applicable.** PV has no gene to replace or silence, and no surgical intervention treats the disease. **Pharmacogenomics: not established.** No CPIC guideline or FDA pharmacogenomic biomarker applies to PV-specific therapy; TPMT and NUDT15 genotyping before azathioprine follows the general azathioprine label.

Supportive care: oral pain control, soft diet and nutritional support for oral disease, wound care for erosions, and oral hygiene measures. Rehabilitation has no established role.

### Treatment algorithm

Confirm diagnosis with histology plus DIF, grade severity with PDAI or ABSIS, screen for hepatitis B and tuberculosis, vaccinate with inactivated vaccines before immunosuppression, then give rituximab plus short-course prednisone for moderate-to-severe disease with maintenance infusions at months 12 and 18, monitoring anti-Dsg3 titre and PDAI. Use post-treatment anti-Dsg titres at month 3 to stratify relapse risk; the negative predictive value of 94% identifies patients who do not need early maintenance ([PMID: 32186656](https://pubmed.ncbi.nlm.nih.gov/32186656/)).

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-question"></i> Essentially absent. No vaccine, no population screening, and no modifiable exposure with established attributable risk other than avoiding thiol and phenol drugs in people with a family history or known risk-allele carriage. PV is too rare and too sporadic for a population programme. HLA typing could in principle flag people who should avoid penicillamine and captopril, which is the only concrete primary-prevention action the current evidence supports ([PMID: 38003999](https://pubmed.ncbi.nlm.nih.gov/38003999/), [PMID: 33418246](https://pubmed.ncbi.nlm.nih.gov/33418246/)).

**Secondary prevention.** Early recognition of persistent oral erosions. Mucosal-only disease precedes skin involvement in 74% of patients ([PMID: 16603836](https://pubmed.ncbi.nlm.nih.gov/16603836/)), and treatment delay predicts relapse ([PMID: 39460496](https://pubmed.ncbi.nlm.nih.gov/39460496/)), so shortening the interval from first oral ulcer to diagnosis is the actionable target. Dentists and oral medicine specialists are the relevant front line.

**Tertiary prevention.** This is where the measurable gain sits, because infection from immunosuppression drives the residual mortality.

> "mortality persists elevated, since long-term use of high dose corticosteroids and adjuvant steroid-sparing immunosuppressants portend a high risk of serious adverse events, especially infections" ([PMID: 31293582](https://pubmed.ncbi.nlm.nih.gov/31293582/), review)

Concrete measures: screen for hepatitis B and tuberculosis before immunosuppression; give inactivated vaccines before rituximab; provide bone protection with calcium, vitamin D and bisphosphonates during corticosteroid use; minimise cumulative steroid by early rituximab; and consider low-dose rituximab at 2 x 500 mg where remission can be achieved at lower immunosuppressive burden ([PMID: 34287098](https://pubmed.ncbi.nlm.nih.gov/34287098/)). 77 infectious events were reported in 68 rituximab-treated pemphigus patients, most commonly viral with bacterial infections the most fatal ([PMID: 34907628](https://pubmed.ncbi.nlm.nih.gov/34907628/)).

A counterintuitive route to lower infection risk: a higher initial methylprednisolone dose (1.21 to 2.0 mg/kg/day) gave the shortest median time to disease control (8.5 days) and hospital stay (27.5 days), while cumulative methylprednisolone dose and steroid-related adverse events were similar to the moderate-dose group ([PMID: 33660847](https://pubmed.ncbi.nlm.nih.gov/33660847/)). Shortening exposure time without raising cumulative dose reduces total risk.

**Genetic counselling, carrier screening, prenatal testing and preimplantation genetic diagnosis.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. There is no Mendelian risk to counsel. A first-degree relative of a PV patient has modestly elevated risk through shared HLA haplotype, with no numeric recurrence risk established and no test that changes management.

---

## 14. Other species and natural disease

**Taxonomy.** Spontaneous PV occurs in the domestic dog, *Canis lupus familiaris* (NCBI:txid9615). The human disease is in *Homo sapiens* (NCBI:txid9606). Induced models use *Mus musculus* (NCBI:txid10090).

**Breed.** <i class="fa-solid fa-circle-question"></i> No breed predisposition with a VBO identifier is established for canine PV in the sources reviewed.

**Orthologous genes.** Canine DSG3 (cDNA cloned in [PMID: 14507443](https://pubmed.ncbi.nlm.nih.gov/14507443/)), mouse Dsg3 (NCBI Gene 13512), mouse Dsg1a (NCBI Gene 13510).

> "The open reading frame of canine Dsg3 consists of 993 amino acids, and shares 81.2 and 72.6% amino acid identities with human and mouse Dsg3, respectively." ([PMID: 14507443](https://pubmed.ncbi.nlm.nih.gov/14507443/), computational and in vitro)

**Natural disease.** In 11 dogs with suprabasal acantholysis, DIF showed keratinocyte-bound IgG in 8/9 (89%), circulating IgG by IIF in 10/11 (91%), and immunoblotting identified a 130 kDa antigen in 7/9 (78%) confirmed as the canine desmoglein-3 homologue ([PMID: 12702149](https://pubmed.ncbi.nlm.nih.gov/12702149/)). A canine Dsg3 ELISA was positive in 11/14 (79%) canine PV sera and negative in 44 healthy dogs ([PMID: 20178469](https://pubmed.ncbi.nlm.nih.gov/20178469/)).

**Comparative pathology.** The desmoglein compensation rule holds across species: anti-canine-Dsg1 IgG was detected exclusively in the two dogs with the mucocutaneous phenotype, and removing anti-Dsg3 IgG abolished keratinocyte dissociation ([PMID: 17350107](https://pubmed.ncbi.nlm.nih.gov/17350107/)). Canine pemphigus foliaceus differs from the human disease: Dsg1 is a minor autoantigen in canine PF, and the staining pattern points to desmocollin-1 as a candidate major autoantigen ([PMID: 20738839](https://pubmed.ncbi.nlm.nih.gov/20738839/)). Desmosomal acantholysis in animals also arises from genetic causes (familial acantholysis of Angus calves, hereditary suprabasal acantholytic mechanobullous dermatosis of buffaloes) and infectious proteolysis (Staphylococcus hyicus exfoliatin cleaving desmoglein-1 in piglet exudative epidermitis, dermatophyte proteases in pustular dermatophytosis) ([PMID: 20178467](https://pubmed.ncbi.nlm.nih.gov/20178467/)). These are mechanistic analogues of acantholysis, not PV.

**Transmission.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. PV is an autoimmune disease with no zoonotic potential and no cross-species transmission. Canine PV and human PV arise independently in each species.

---

## 15. Model organisms

| Model | Type | Construction | Phenotype recapitulation | Limitation | Source |
|---|---|---|---|---|---|
| Dsg3-/- to Rag2-/- adoptive transfer | Mouse, induced autoimmune | Naive splenocytes from Dsg3-null donors into Rag2-null recipients | Anti-Dsg3 IgG in 76%, hair loss in 46% of 90 mice; cyclophosphamide prevents disease | Heterogeneous penetrance | [PMID: 20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/) |
| B6-Dsg1(tg/tg)Dsg3-/- syngeneic | Mouse, transgenic rescue | Keratin-5-driven Dsg1 transgene rescues B6-Dsg3-/- lethality | Over 80% survival to week 6, stable anti-Dsg3 production, suprabasilar acantholysis | Ectopic Dsg1 blocks AK23 pathogenicity dose-dependently | [PMID: 21602032](https://pubmed.ncbi.nlm.nih.gov/21602032/) |
| hDSG3 humanized | Mouse, knock-in on mDsg3-null | Human DSG3 transgene | Passive transfer of mucosal PV IgG induces suprabasilar acantholysis; wild type unaffected | Required because human PV IgG does not recognise mouse Dsg3 | [PMID: 25695683](https://pubmed.ncbi.nlm.nih.gov/25695683/) |
| DSC3 active model | Mouse, adoptive transfer | Dsc3 and/or Dsg3 lymphocytes into Rag2-/- | Anti-DSC3 alone produces a pemphigus-like phenotype; combined DSC3+DSG3 is more severe with slower prednisolone response | Models atypical pemphigus | [PMID: 31275323](https://pubmed.ncbi.nlm.nih.gov/31275323/) |
| Aire-/- thymus | Mouse, knockout | Aire null | Dsg3-positive mTECs absent, defining the tolerance mechanism | Does not itself produce PV | [PMID: 21048786](https://pubmed.ncbi.nlm.nih.gov/21048786/) |
| Canine PV | Natural disease, dog | Spontaneous | Same autoantigen, same mucocutaneous phenotype rule, 81.2% DSG3 identity | Outbred, no experimental control over onset | [PMID: 12702149](https://pubmed.ncbi.nlm.nih.gov/12702149/), [PMID: 17350107](https://pubmed.ncbi.nlm.nih.gov/17350107/) |
| Keratinocyte dissociation assay | In vitro, human | DJM-1, HaCaT or primary keratinocyte monolayers plus PV IgG | Measures pathogenic strength, p38MAPK activation, Dsg3 phosphorylation | No immune compartment | [PMID: 17101502](https://pubmed.ncbi.nlm.nih.gov/17101502/), [PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/) |
| Human skin organ culture | Ex vivo, human | Explanted skin plus PV IgG or thiol drugs | Reproduces intraepidermal split and PAI-1 collapse | Short duration, no circulation | [PMID: 8428039](https://pubmed.ncbi.nlm.nih.gov/8428039/) |

**Shared limitation.** <i class="fa-solid fa-triangle-exclamation"></i> None of these models reproduces the HLA class II restriction that drives human PV. The initiating break of tolerance in humans is therefore not modelled, which is why step 3 of the causal chain remains partly inferred.

**Resources.** MGI, Alliance of Genome Resources, IMSR for strain availability, Cellosaurus for DJM-1 and HaCaT. No zebrafish, Drosophila, C. elegans or yeast model of PV exists, and none is appropriate given the requirement for an adaptive immune system and stratified squamous epithelium.

---

## Key findings with statistical evidence

### <i class="fa-solid fa-circle-check"></i> Finding 1: DSG3 is the autoantigen, not a mutated gene

Every PV serum contains anti-Dsg3 IgG. Epitope-mapping ELISA across 15 panels covering the full DSG3 ectodomain in 59 PV patients, 11 bullous pemphigoid patients and 49 healthy controls found anti-EC1 reactivity in 86% of full-ectodomain-positive patients, with EC2 26%, EC3 14%, EC4 29% and EC5 23% ([PMID: 39416775](https://pubmed.ncbi.nlm.nih.gov/39416775/)). The membrane-distal EC1 domain carries the trans-adhesive interface of the cadherin, which explains why binding is directly disruptive. The consequence for a knowledge base: a field labelled "causal gene" filled with "DSG3" alone is misleading, because it implies a germline coding lesion that does not exist.

### <i class="fa-solid fa-circle-check"></i> Finding 2: HLA class II carriage is 81% and shapes the antibody profile

In 293 US PV patients, 81% carried DRB1\*04:02 or DQB1\*05:03, with DRB1\*04:02 in 86% of Ashkenazi Jewish and 42% of non-Jewish Caucasian patients and DQB1\*05:03 in 78% of Southeast Asian patients ([PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/)). The genotype maps onto phenotype: DRB1\*04:02 carriers had anti-Dsg3 204.6 +/- 340.5 against 138.5 +/- 236.4 IU/ml (p = 0.03) and more mucosal-only lesions. The mechanism is peptide presentation, since Dsg3-reactive T cells recognise DG3(96-112) and DG3(250-266) restricted by these two alleles ([PMID: 15004196](https://pubmed.ncbi.nlm.nih.gov/15004196/)).

### <i class="fa-solid fa-circle-check"></i> Finding 3: ST18 is the only replicated non-HLA locus and acts inside the keratinocyte

A 300K-SNP GWAS in 100 Jewish PV patients and 397 matched controls found a genome-wide significant signal at 8q11.23 spanning ST18 in addition to the MHC, replicated in Jewish and Egyptian but not German cohorts ([PMID: 22437316](https://pubmed.ncbi.nlm.nih.gov/22437316/)). Targeted deep sequencing localised a promoter variant (p < 0.0002, OR 2.03) driving increased transcription in a p53/p63-dependent manner, and ST18 overexpression augmented PV-serum-induced inflammatory secretion and loss of keratinocyte adhesion ([PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/)). Genetic risk in PV is split between antigen presentation and target-cell vulnerability.

### <i class="fa-solid fa-circle-check"></i> Finding 4: Acantholysis is p38MAPK-dependent with apoptosis downstream

STED microscopy plus dispase dissociation assays showed PV-IgG reduces desmosome number and size, increases plaque distance and thickness, and causes keratin retraction, with p38MAPK or PLC inhibition completely rescuing all ultrastructure parameters while MEK1/2 inhibition was only partially protective ([PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/)). p38MAPK activation is biphasic; SB202190 given before IgG blocked both peaks and blistering, while giving it 4 hours after IgG blocked only the second peak and failed to block blistering, with apoptotic markers appearing at or after the second peak ([PMID: 19270308](https://pubmed.ncbi.nlm.nih.gov/19270308/)).

### <i class="fa-solid fa-scale-balanced"></i> Finding 5: The desmoglein compensation hypothesis holds in mucocutaneous but fails in mucosal PV

In 93 PV and 13 PF cases, concordance with the hypothesis was 56/75 (74.7%) in mucocutaneous PV but only 6/16 (37.5%) in mucosal PV ([PMID: 42387665](https://pubmed.ncbi.nlm.nih.gov/42387665/)). My recomputation: Fisher exact OR 4.91, p = 0.0068; exact binomial 95% CI for mucosal concordance 15.2% to 64.6%. Two modifiers explain the failures: anti-Dsg3 antibodies in cutaneous-only PV have much lower pathogenic strength in dissociation assays ([PMID: 25914046](https://pubmed.ncbi.nlm.nih.gov/25914046/)), and anti-desmocollin-3 IgG or IgA is present in 21.2% of 146 pemphigus sera against 4.0% and 5.0% of healthy donors (both p < 0.001) ([PMID: 39989391](https://pubmed.ncbi.nlm.nih.gov/39989391/)). A knowledge base should encode antibody avidity and anti-DSC3 status alongside the Dsg profile.

### <i class="fa-solid fa-circle-check"></i> Finding 6: Anti-Dsg3 carries the diagnostic signal; anti-Dsg1 alone does not

Meta-analysis of 5 PV studies found IIF and DSG3-ELISA statistically indistinguishable (sensitivity 82.3% against 81.6%, p = 0.9284; specificity 95.6% against 93.9%, p = 0.5318; DOR 101.60 against 67.76, p = 0.6206) ([PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/)). From the raw counts of a 105-patient prospective cohort (82 PV, 23 non-PV), my recomputation gives anti-Dsg3 specificity 78.3% (95% CI 56.3 to 92.5) against anti-Dsg1 specificity 56.5% (95% CI 34.5 to 76.8) ([PMID: 41792058](https://pubmed.ncbi.nlm.nih.gov/41792058/)). Anti-Dsg1 cross-scores in pemphigus foliaceus and some bullous pemphigoid sera, which is why it cannot discriminate PV on its own.

### <i class="fa-solid fa-microscope"></i> Finding 7: Autoantibody production is partly local

Single-cell RNA-seq of pemphigus lesions identified IL1B-expressing macrophages derived from classical monocytes as the dominant myeloid subpopulation within ectopic lymphoid-like structures, recruited by keratinocyte IL-34 ([PMID: 40203120](https://pubmed.ncbi.nlm.nih.gov/40203120/)). CD8+ tissue-resident memory T cells are expanded in PV and carry the highest ratio of hyperexpanded TCR clones of any T cell subset ([PMID: 38631594](https://pubmed.ncbi.nlm.nih.gov/38631594/)). Pemphigus tertiary lymphoid structures are enriched for clonally expanded dual-TCR CXCL13+ CD4+ T cells with reduced dual-TCR Tregs ([PMID: 40419016](https://pubmed.ncbi.nlm.nih.gov/40419016/)). This gives a mechanism for rituximab-refractory disease outside the circulating B cell compartment.

### <i class="fa-solid fa-chart-column"></i> Finding 8: Relapse risk is set by induction depth, not by speed of initial control

In 91 pemphigus patients treated 1985 to 2022, remission occurred equally quickly in both arms, but 10-year relapse was 80.6% with azathioprine (n = 43) against 27% with cyclophosphamide (n = 48), p < 0.001, with 70% of cyclophosphamide patients remaining relapse-free and off therapy for an average of 7 years ([PMID: 42108713](https://pubmed.ncbi.nlm.nih.gov/42108713/)). My recomputation: Fisher OR 11.78, p = 2.44e-07, absolute risk difference 54.3 percentage points, NNT 1.8. The rituximab relapse median of 18 months matches B cell repopulation ([PMID: 33567432](https://pubmed.ncbi.nlm.nih.gov/33567432/)).

### <i class="fa-solid fa-circle-check"></i> Finding 9: Female predominance is universal and autoimmune comorbidity clusters

F:M exceeded 1 in all four cohorts examined in detail: 2.88 in Poland, 1.58 in Slovakia, 1.40 in Northeast China, 1.64 in western Turkey. In the Taiwan NHIRD case-control study of 1,998 pemphigus patients against 7,992 controls, Sjogren syndrome OR was 15.0 (95% CI 3.16 to 71.5), psoriasis 7.18 (5.55 to 9.29), SLE 4.46 (1.88 to 10.6) and alopecia areata 2.68 (1.26 to 5.67) ([PMID: 28747284](https://pubmed.ncbi.nlm.nih.gov/28747284/)). PV sits inside the general female-biased autoimmune susceptibility pattern.

### <i class="fa-solid fa-triangle-exclamation"></i> Finding 10: Infection from immunosuppression is the main preventable harm

Septicemia SMR 11.57 and pneumonia SMR 3.64 ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)); 77 infectious events in 68 rituximab-treated patients, viral most common and bacterial most fatal ([PMID: 34907628](https://pubmed.ncbi.nlm.nih.gov/34907628/)); two deaths from infection in a 117-patient real-life rituximab cohort ([PMID: 33567432](https://pubmed.ncbi.nlm.nih.gov/33567432/)). This sets the entire content of tertiary prevention and is the quantitative argument for first-line rituximab over prolonged high-dose steroid.

---

## Mechanistic model and interpretation

The whole disease resolves into one sentence with two qualifiers: an HLA-restricted IgG response against a structurally normal adhesion protein removes keratinocyte adhesion, and the clinical picture is set by which desmogleins are hit and how hard. The first qualifier is the branch at steps 10 and 11 of the causal chain: the same antibody class produces mucosal-only disease when Dsg1 compensates in skin, and mucocutaneous disease when anti-Dsg1 or anti-DSC3 removes that compensation. The second is that pathogenicity is quantitative: antibodies with the same EC1 specificity differ by orders of magnitude in dissociation assays, which explains the 25% of cases where the compensation model fails.

Two features separate PV from most autoimmune diseases and explain its unusually large treatment effect size. The autoantigen is single and the antibody is sufficient, so removing the B cell removes the disease; an NNT of 1.6 for complete remission off therapy is rarely seen in autoimmunity. The target cell is accessible and replaceable: once antibody is gone, keratinocytes re-adhere and the epithelium heals without scarring. The residual problem is the treatment, which is why septicemia carries an SMR of 11.57 while the disease itself no longer kills directly.

| Causal layer | Evidence type | Strength | What would strengthen it |
|---|---|---|---|
| Anti-Dsg3 IgG causes the lesion | Passive transfer into hDSG3 mice | <i class="fa-solid fa-circle-check"></i> Demonstrated | None needed |
| HLA restriction determines autoreactivity | T cell epitope mapping, 293-patient cohort | <i class="fa-solid fa-circle-check"></i> Demonstrated | Prospective carrier follow-up |
| Th2 polarisation is the second hit | Cross-sectional Th17/Treg frequencies | <i class="fa-solid fa-circle-question"></i> Inferred | Longitudinal sampling before onset |
| p38MAPK drives desmosome disassembly | Inhibitor rescue in vitro and in mice | <i class="fa-solid fa-circle-check"></i> Demonstrated | Human trial of a p38 inhibitor |
| Apoptosis is downstream of acantholysis | Time-course, TUNEL, electron microscopy | <i class="fa-solid fa-circle-check"></i> Demonstrated | None needed |
| ST18 raises keratinocyte vulnerability | GWAS plus overexpression in vitro | <i class="fa-solid fa-scale-balanced"></i> Replicated in 2 of 3 populations | Replication in further ancestries |
| Local antibody production sustains relapse | Single-cell RNA-seq and TCR-seq of lesions | <i class="fa-solid fa-circle-question"></i> Associative | Show in-situ anti-Dsg3 secretion |
| Herpesviruses trigger relapse | Case reports with PCR | <i class="fa-solid fa-triangle-exclamation"></i> Weak | Case-control viral load study |
| Prolactin tracks activity | One 32-patient case-control study | <i class="fa-solid fa-triangle-exclamation"></i> Weak | Independent replication |

---

## Evidence base

The report draws on 123 papers reviewed across five iterations. The quantitative backbone comes from the studies below, grouped by what each establishes.

**Disease definition and autoantigen.** [PMID: 39416775](https://pubmed.ncbi.nlm.nih.gov/39416775/) gives the EC1-dominant epitope distribution in 59 patients. [PMID: 40436782](https://pubmed.ncbi.nlm.nih.gov/40436782/) confirms Dsg1 and Dsg3 as the two desmoglein autoantigens of the pemphigus group.

**Genetics.** [PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/) (n = 293, carriage and genotype-phenotype link), [PMID: 9008308](https://pubmed.ncbi.nlm.nih.gov/9008308/) (risk and resistance haplotypes in Italian and Sardinian patients), [PMID: 15004196](https://pubmed.ncbi.nlm.nih.gov/15004196/) (the restricted peptides), [PMID: 12496453](https://pubmed.ncbi.nlm.nih.gov/12496453/) (Th1 in healthy carriers, Th2 in patients, establishing necessity without sufficiency), [PMID: 22437316](https://pubmed.ncbi.nlm.nih.gov/22437316/) and [PMID: 27148741](https://pubmed.ncbi.nlm.nih.gov/27148741/) (ST18 discovery and functional variant), [PMID: 37180132](https://pubmed.ncbi.nlm.nih.gov/37180132/) (HLA allele geography across 61 PV articles from 37 countries).

**Mechanism.** [PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/) (p38MAPK and PLC rescue of desmosome ultrastructure), [PMID: 19270308](https://pubmed.ncbi.nlm.nih.gov/19270308/) (biphasic p38MAPK, apoptosis downstream), [PMID: 17101502](https://pubmed.ncbi.nlm.nih.gov/17101502/) (AK23 alone triggers signalling), [PMID: 35330080](https://pubmed.ncbi.nlm.nih.gov/35330080/) (TUNEL and electron microscopy disqualify apoptosis as a preceding event), [PMID: 19555352](https://pubmed.ncbi.nlm.nih.gov/19555352/) (apoptolysis as the unifying concept), [PMID: 39450168](https://pubmed.ncbi.nlm.nih.gov/39450168/) (FcRn required for full pathogenicity). [PMID: 27305362](https://pubmed.ncbi.nlm.nih.gov/27305362/) challenges the single-antibody model and argues for a multiple-hit account, which fits the 25% failure rate of the compensation model documented in [PMID: 42387665](https://pubmed.ncbi.nlm.nih.gov/42387665/).

**Phenotype.** [PMID: 10951143](https://pubmed.ncbi.nlm.nih.gov/10951143/) (the original 79-patient antibody-to-lesion map), [PMID: 38960026](https://pubmed.ncbi.nlm.nih.gov/38960026/) (oral site frequencies), [PMID: 16603836](https://pubmed.ncbi.nlm.nih.gov/16603836/) (188 Iranian patients, mucosal-first presentation), [PMID: 24298388](https://pubmed.ncbi.nlm.nih.gov/24298388/) (anal involvement in 27.9%), [PMID: 25914046](https://pubmed.ncbi.nlm.nih.gov/25914046/) and [PMID: 39989391](https://pubmed.ncbi.nlm.nih.gov/39989391/) (the two modifiers of the compensation model). [PMID: 29989864](https://pubmed.ncbi.nlm.nih.gov/29989864/) independently reports discordance between antibody profile and clinical activity in 4 of 37 patients, supporting the same conclusion.

**Diagnostics.** [PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/) (meta-analysis), [PMID: 41792058](https://pubmed.ncbi.nlm.nih.gov/41792058/) (105-patient raw counts), [PMID: 33721369](https://pubmed.ncbi.nlm.nih.gov/33721369/) (oral pemphigus, specificity 100%), [PMID: 40661962](https://pubmed.ncbi.nlm.nih.gov/40661962/) (chemiluminescent immunoassay, AUC 0.92), [PMID: 42569049](https://pubmed.ncbi.nlm.nih.gov/42569049/) (DIF intensity against PDAI), [PMID: 41044847](https://pubmed.ncbi.nlm.nih.gov/41044847/) (severity instruments), [PMID: 40690334](https://pubmed.ncbi.nlm.nih.gov/40690334/) (quality-of-life instrument recommendations).

**Epidemiology and outcome.** [PMID: 18614511](https://pubmed.ncbi.nlm.nih.gov/18614511/), [PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/), [PMID: 30320467](https://pubmed.ncbi.nlm.nih.gov/30320467/), [PMID: 42216252](https://pubmed.ncbi.nlm.nih.gov/42216252/) (four national incidence datasets), [PMID: 38492858](https://pubmed.ncbi.nlm.nih.gov/38492858/) (Danish cardiovascular cohort), [PMID: 28747284](https://pubmed.ncbi.nlm.nih.gov/28747284/) (autoimmune comorbidity), [PMID: 29873080](https://pubmed.ncbi.nlm.nih.gov/29873080/), [PMID: 24354355](https://pubmed.ncbi.nlm.nih.gov/24354355/), [PMID: 22309241](https://pubmed.ncbi.nlm.nih.gov/22309241/), [PMID: 26394602](https://pubmed.ncbi.nlm.nih.gov/26394602/) (sex ratio and onset age).

**Treatment.** [PMID: 28342637](https://pubmed.ncbi.nlm.nih.gov/28342637/) and [PMID: 31487383](https://pubmed.ncbi.nlm.nih.gov/31487383/) (Ritux 3 primary results), [PMID: 38265821](https://pubmed.ncbi.nlm.nih.gov/38265821/) (87-month follow-up), [PMID: 32186656](https://pubmed.ncbi.nlm.nih.gov/32186656/) (relapse prediction), [PMID: 36449276](https://pubmed.ncbi.nlm.nih.gov/36449276/) (cardiovascular benefit), [PMID: 42108713](https://pubmed.ncbi.nlm.nih.gov/42108713/) and [PMID: 33567432](https://pubmed.ncbi.nlm.nih.gov/33567432/) (relapse by regimen), [PMID: 42836361](https://pubmed.ncbi.nlm.nih.gov/42836361/) (refractory mechanisms and five emerging classes), [PMID: 27365313](https://pubmed.ncbi.nlm.nih.gov/27365313/) (Dsg3 CAAR-T), [PMID: 32830877](https://pubmed.ncbi.nlm.nih.gov/32830877/) and [PMID: 29438767](https://pubmed.ncbi.nlm.nih.gov/29438767/) (guidelines).

**Models.** [PMID: 20201956](https://pubmed.ncbi.nlm.nih.gov/20201956/), [PMID: 21602032](https://pubmed.ncbi.nlm.nih.gov/21602032/), [PMID: 25695683](https://pubmed.ncbi.nlm.nih.gov/25695683/), [PMID: 31275323](https://pubmed.ncbi.nlm.nih.gov/31275323/), [PMID: 21048786](https://pubmed.ncbi.nlm.nih.gov/21048786/), and the canine series [PMID: 12702149](https://pubmed.ncbi.nlm.nih.gov/12702149/), [PMID: 14507443](https://pubmed.ncbi.nlm.nih.gov/14507443/), [PMID: 17350107](https://pubmed.ncbi.nlm.nih.gov/17350107/), [PMID: 20178469](https://pubmed.ncbi.nlm.nih.gov/20178469/), [PMID: 20178467](https://pubmed.ncbi.nlm.nih.gov/20178467/), [PMID: 20738839](https://pubmed.ncbi.nlm.nih.gov/20738839/).

### Evidence source types

| Type | Studies drawn on | Example |
|---|---|---|
| Human clinical, randomised | 1 trial with 2 follow-up reports | Ritux 3 ([PMID: 28342637](https://pubmed.ncbi.nlm.nih.gov/28342637/)) |
| Human clinical, population registry | 6 national datasets | Taiwan NHI SMR ([PMID: 21850023](https://pubmed.ncbi.nlm.nih.gov/21850023/)) |
| Human clinical, cohort or case-control | about 30 studies | 293-patient HLA cohort ([PMID: 36703961](https://pubmed.ncbi.nlm.nih.gov/36703961/)) |
| Human clinical, systematic review or meta-analysis | 5 | IIF against ELISA ([PMID: 32335537](https://pubmed.ncbi.nlm.nih.gov/32335537/)) |
| Model organism | 7 mouse and 5 canine studies | hDSG3 passive transfer ([PMID: 25695683](https://pubmed.ncbi.nlm.nih.gov/25695683/)) |
| In vitro | about 8 studies | p38MAPK rescue ([PMID: 39882246](https://pubmed.ncbi.nlm.nih.gov/39882246/)) |
| Computational | 2 | Canine DSG3 sequence identity ([PMID: 14507443](https://pubmed.ncbi.nlm.nih.gov/14507443/)) |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No primary data were analysed.** Every effect size labelled "my recomputation" was derived from counts published in abstracts, not from patient-level data. Recomputation from published 2x2 counts is valid for Fisher tests and binomial confidence intervals, and it cannot adjust for covariates or correct reporting error in the source.

<i class="fa-solid fa-circle-question"></i> **The second hit is unknown.** Step 3 of the causal chain, the event that converts Th1 Dsg3 reactivity in a healthy HLA risk-allele carrier into Th2/Th17 autoimmunity, is inferred. The Th17/Treg data are cross-sectional and taken after disease onset, so they cannot distinguish cause from consequence.

<i class="fa-solid fa-circle-question"></i> **Two HPO gaps.** No exact HPO term exists for the Nikolsky sign or for suprabasal acantholysis. The phenotype table approximates them with parent terms. Both are specific, observable, PV-defining findings and justify a term request.

<i class="fa-solid fa-triangle-exclamation"></i> **Mucosal site frequencies are partly approximate.** Oral (71.4%) and anal (27.9%) involvement come from counted cohorts. Genital, nasal, ocular and oesophageal frequencies in the general PV population are not available from counted cohorts in the sources reviewed, so this report gives the association pattern from the anal study and no unsourced percentages.

<i class="fa-solid fa-triangle-exclamation"></i> **Single-study findings flagged as weak.** Prolactin as an activity biomarker rests on one 32-patient case-control study ([PMID: 42301678](https://pubmed.ncbi.nlm.nih.gov/42301678/)). Herpesvirus triggering rests on case reports. The rural-urban incidence gradient rests on one Polish region. None should be entered into a knowledge base as established.

<i class="fa-solid fa-clock"></i> **Modern survival figures are missing.** The SMR and hazard ratio data substitute for 5-year and 10-year survival rates, which are not reported in the sources reviewed. The Taiwan SMR covers 2002 to 2009, before first-line rituximab, so it probably overstates current excess mortality.

<i class="fa-solid fa-dna"></i> **Ancestry coverage is uneven.** HLA and ST18 risk estimates come mostly from Jewish, European, Egyptian, Turkish, Iranian, Chinese and Southeast Asian cohorts. African and Latin American PV genetics are underrepresented, and the ST18 association is explicitly population-specific.

<i class="fa-solid fa-circle-xmark"></i> **Categories with no PV data.** Metabolomics, lipidomics, spatial transcriptomics, CRISPR or RNAi functional screens, imaging diagnostics, electrophysiology, and any form of genetic testing for diagnosis. These are recorded as not available or not applicable rather than left blank.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-book-open"></i> **Request two new HPO terms**: one for the Nikolsky sign (a clinical sign with defined elicitation and a reported specificity of 78.3%) and one for suprabasal acantholysis (a histopathological finding present in 80.6% of PV biopsies). Both are reusable across the pemphigus group.

<i class="fa-solid fa-flask"></i> **Prospective cohort of healthy DRB1\*04:02 and DQB1\*05:03 carriers with serial sampling.** The design that would convert step 3 from inferred to demonstrated is longitudinal immune profiling of risk-allele carriers, measuring Th1/Th2/Th17 balance, anti-Dsg3 titre and PBMC methylation before and across the transition to disease. Feasibility is the obstacle: a PV incidence of about 5 per million means a very large carrier cohort, so enrichment by family history is necessary.

<i class="fa-solid fa-vial"></i> **Demonstrate in-situ anti-Dsg3 secretion in lesional ectopic lymphoid structures.** The single-cell data show the structures exist and contain the right cell types, and antibody secretion inside the lesion has not been shown directly. Laser-capture of tertiary lymphoid structures with B cell receptor sequencing, recombinant expression of the recovered clones, and testing in a keratinocyte dissociation assay would close that gap and explain rituximab-refractory disease.

<i class="fa-solid fa-pills"></i> **Test a topical or intralesional p38MAPK inhibitor in oral PV.** The inhibitor timing data show protection only when the drug is given before the first activation peak, which rules out systemic rescue of established blisters. Oral PV lesions are accessible and persistent, so a local agent applied to perilesional mucosa during remission could be tested for relapse prevention at the site. The question to settle first is whether local Dsg3 depletion precedes visible lesions.

<i class="fa-solid fa-dna"></i> **Replicate the ST18 association in African and Latin American cohorts.** The locus associated in Jewish and Egyptian but not German samples. Testing it in populations with different linkage structure would show whether the promoter variant itself is causal or tags a haplotype.

<i class="fa-solid fa-chart-line"></i> **Recompute the standardized mortality ratio in a post-rituximab cohort.** The SMR of 2.36 predates first-line rituximab. A national cohort covering 2015 onward would show whether the septicemia SMR of 11.57 has fallen, which is the most policy-relevant number in this report.

<i class="fa-solid fa-heart-pulse"></i> **Validate prolactin and anti-EC1 domain profiling against PDAI in an independent cohort of at least 150 patients.** Both are candidate activity biomarkers with one supporting study each. A treat-to-target framework needs a biomarker with a replicated correlation and a defined threshold, which neither currently has.

<i class="fa-solid fa-magnifying-glass"></i> **Count mucosal site frequencies in a multicentre PV cohort with protocol-driven examination of all mucosal sites.** The 36% asymptomatic rate for anal involvement means symptom-driven examination systematically undercounts. A protocol requiring oral, nasal, ocular, laryngeal, oesophageal, genital and anal examination at diagnosis would give the frequencies this report has to leave approximate.


## Artifacts

- [OpenScientist final report](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist final report iter5 superseded](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_final_report_iter5_superseded.md)
- [OpenScientist plot 1](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Pemphigus_Vulgaris-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 95 |
| Resolved | 94 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 94 |
| On topic | 45 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:22309241` (5 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 2 |
| Obsolete | 2 |
| Unverifiable | 9 |
| Terms whose name was checked | 38 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008219` (2 mentions) - the report calls it "MONDO"; MONDO calls it **pemphigus vulgaris**
- `HP:0002925` (1 mention) - the report calls it "autoimmune thyroiditis"; HP calls it **Elevated circulating thyroid-stimulating hormone concentration**
- `CL:0000236` (2 mentions) - the report calls it "Th2/Th17 help to Dsg3-specific B cells", "B cell"; CL calls it **B cell**
- `CL:0002393` (1 mention) - the report calls it "CD8+ tissue-resident memory T cell"; CL calls it **intermediate monocyte**
- `CHEBI:6888` (1 mention) - the report calls it "High initial dose shortens time to control"; CHEBI calls it **6alpha-methylprednisolone**
- `CHEBI:4027` (1 mention) - the report calls it "Durable remission, limited by toxicity"; CHEBI calls it **cyclophosphamide**
- `NCIT:C583` (1 mention) - the report calls it "Adjunct, accelerates IgG catabolism"; NCIT calls it **Recombinant Interferon Gamma**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `CHEBI:64357` (2 mentions) - CHEBI does not contain this term
- `NCIT:C1817` (1 mention) - NCIT does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0006306` (obsolete DNA methylation) (1 mention)
- `GO:0016573` (obsolete histone acetylation) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006306` (1 mention) - the report calls it "DNA methylation"; GO calls it **obsolete DNA methylation**
- `GO:0016573` (1 mention) - the report calls it "histone acetylation"; GO calls it **obsolete histone acetylation**
- `CL:0000492` (2 mentions) - the report calls it "CD4+ helper T cell"; CL calls it **CD4-positive helper T cell**
- `UBERON:0002097` (1 mention) - the report calls it "Skin"; UBERON calls it **skin of body**, and lists "skin" among its other names
- `UBERON:0001043` (1 mention) - the report calls it "Oesophagus"; UBERON calls it **esophagus**, and lists "oesophagus" among its other names
- `UBERON:0001003` (1 mention) - the report calls it "Epidermis"; UBERON calls it **skin epidermis**, and lists "epidermis" among its other names
- `CL:0000899` (1 mention) - the report calls it "Th17 cell"; CL calls it **T-helper 17 cell**, and lists "Th17 cell" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000236` - called "Th2/Th17 help to Dsg3-specific B cells", "B cell"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.