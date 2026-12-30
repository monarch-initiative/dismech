---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T20:04:44.465495'
end_time: '2026-12-05T21:42:11.182429'
duration_seconds: 5846.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Deficiency of the Interleukin-1 Receptor Antagonist
  mondo_id: MONDO:0013021
  category: ''
  causal_genes: IL1RN
  omim_id: OMIM:612852
  synonyms: DIRA; Interleukin-1 receptor antagonist deficiency; OMPP; autoinflammatory
    disease due to interleukin-1 receptor antagonist deficiency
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
provider_job_id: 5dfd77d4-edb5-44dc-b1f0-a5939f5ed805
provider_job_url: https://www.openscientist.io/job/5dfd77d4-edb5-44dc-b1f0-a5939f5ed805
run_metadata:
  job_id: 5dfd77d4-edb5-44dc-b1f0-a5939f5ed805
citation_count: 46
reference_validation:
  total_references: 47
  verified: 44
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.064
  quotes_checked: 13
  quotes_valid: 13
  relevance_assessed: 44
  on_topic: 20
  unresolved_references:
  - PMID:28955793
  - PMID:36028805
  - PMID:30968643
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 80
  verified: 72
  not_found: 0
  obsolete: 4
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 24
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0013021
    reported_labels:
    - MONDO
    ontology_label: sterile multifocal osteomyelitis with periostitis and pustulosis
  - term_id: DOID:0061225
    reported_labels:
    - Disease Ontology
    ontology_label: interleukin-1 receptor antagonist deficiency
  - term_id: HP:0003811
    reported_labels:
    - Death in infancy
    ontology_label: Neonatal death
  - term_id: HP:0002797
    reported_labels:
    - Lytic bone lesions or osteopenia
    - Osteolysis
    ontology_label: Osteolysis
  labels_variant: 6
  obsolete_terms:
  - term_id: GO:0051092
    ontology_label: obsolete positive regulation of NF-kappaB transcription factor
      activity
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  - term_id: CL:0000215
    ontology_label: obsolete barrier cell
  - term_id: NCIT:C15282
    ontology_label: Oriental Medicine
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Deficiency of the Interleukin-1 Receptor Antagonist
- **MONDO ID:** MONDO:0013021 (if available)
- **Causal gene(s):** IL1RN
- **OMIM:** OMIM:612852
- **Synonyms:** DIRA; Interleukin-1 receptor antagonist deficiency; OMPP; autoinflammatory disease due to interleukin-1 receptor antagonist deficiency
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Deficiency of the Interleukin-1 Receptor Antagonist** covering all of the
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

# Deficiency of the interleukin-1 receptor antagonist (DIRA, MONDO:0013021, OMIM:612852, gene IL1RN)

## Summary

Deficiency of the interleukin-1 receptor antagonist (DIRA) is an autosomal recessive, neonatal-onset autoinflammatory disease of skin and bone caused by biallelic loss-of-function variants in **IL1RN** (HGNC:6000, NCBI Gene 3557, UniProt P18510, 2q14.1), the gene encoding the secreted interleukin-1 receptor antagonist (IL-1Ra). IL-1Ra is the one secreted protein whose only job is to occupy IL-1 receptor type 1 (IL-1R1) without recruiting the co-receptor IL-1RAcP. When both copies of IL1RN are lost, IL-1α and IL-1β occupy IL-1R1 without opposition, MyD88-dependent NF-kB and MAPK signalling runs continuously from birth, and the result is sterile neutrophilic pustulosis with sterile multifocal osteomyelitis and periostitis. The two 2009 reports that identified the gene also established the mechanism ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/), [PMID: 19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/)).

Across 22 individually described patients curated from 12 primary reports, pustulosis is present in 22/22 (100%, Wilson 95% CI 85.1-100%), sterile multifocal osteomyelitis in 15/22 (68.2%, 47.3-83.6%), periostitis in 9/22 (40.9%, 23.3-61.3%) and fever in only 3/22 (13.6%, 4.7-33.3%) despite C-reactive protein values tens of times the upper reference limit. The allele spectrum is 91% truncating or whole-gene loss and 82% homozygous, with four recurrent founder alleles. Twelve of 44 curated alleles (27.3%, 95% CI 16.3-41.8%) are genomic deletions that sequence-variant calling does not detect, led by the 175 kb contiguous-gene 2q13 deletion of northwest Puerto Rico. Hardy-Weinberg translation of the published founder allele frequency predicts 1 affected birth in 5,917 in that region against 1 in 3.2e+08 worldwide.

Replacing the missing protein corrects the disease. Pooled across 15 publications covering 25 patients, 22/25 reached complete clinical remission on continued anakinra (88%, 95% CI 70.0-95.8%), with mean haemoglobin +3.18 g/dL, erythrocyte sedimentation rate -53.4 mm/h and CRP -135.45 mg/L ([PMID: 38398338](https://pubmed.ncbi.nlm.nih.gov/38398338/)). Ligand coverage matters: a patient controlled by IL-1 receptor antagonism flared on an IL-1β-only blocker ([PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/)). The Il1rn-/- mouse reproduces the pathway lesion and the therapeutic rescue but only 5 of 11 scored clinical features (concordance index 0.41), with aortitis, colitis, autoantibodies and microbiota dependence present in mice and absent in patients.

---

## 1. Disease information

DIRA presents in the first days to weeks of life with sterile pustular skin disease, sterile multifocal osteomyelitis, periostitis and an extreme acute phase response, usually without fever. It belongs to the group of IL-1 mediated autoinflammatory diseases covered by the 2021 EULAR/American College of Rheumatology points to consider alongside CAPS, TRAPS and mevalonate kinase deficiency ([PMID: 35623638](https://pubmed.ncbi.nlm.nih.gov/35623638/)). That paper states: "When untreated, patients with severe clinical phenotypes have a poor prognosis, and diagnosis and management of these patients can be challenging."

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0013021 |
| OMIM (phenotype) | 612852 |
| OMIM (gene) | 147679 |
| Orphanet | ORPHA:210115 |
| Disease Ontology | DOID:0061225 |
| UMLS | C2748507 |
| MedGen | 411230 |
| MeSH | C557815 |
| ICD-10 | D84.8 |
| ICD-11 | 4A00.Y |
| SNOMED CT | 773702002 |
| NCIT | C119056 |
| Gene symbol | IL1RN |
| HGNC | HGNC:6000 |
| NCBI Gene | 3557 |
| Ensembl | ENSG00000136689 |
| UniProt | P18510 |
| Cytoband | 2q14.1 (older reports say 2q13) |
| GRCh38 locus | chr2:113,099,315-113,134,016 |
| MANE Select transcript | NM_173842.3 |

### Synonyms

DIRA; interleukin-1 receptor antagonist deficiency; deficiency of IL-1Ra; OMPP (osteomyelitis, sterile multifocal, with periostitis and pustulosis); autoinflammatory disease due to interleukin-1 receptor antagonist deficiency.

### Source of information

<i class="fa-solid fa-triangle-exclamation"></i> All quantitative statements in this report derive from aggregated disease-level resources (OMIM, Orphanet, ClinVar, gnomAD, HPO) and from case reports and case series in the primary literature. No electronic health record cohort, registry extract or omics dataset for DIRA was available. The patient-level frequencies here were curated by hand from published case descriptions, so a feature not mentioned in a report was scored absent and every frequency is a lower bound.

---

## 2. Etiology

### Causal factors

DIRA has a single cause: biallelic loss-of-function variants in IL1RN. No infectious, toxic or environmental contribution to disease occurrence has been described. The original cohort of nine children from six families all carried homozygous IL1RN mutations ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)): "The IL1RN mutations resulted in a truncated protein that is not secreted, thereby rendering cells hyperresponsive to interleukin-1beta stimulation."

### Genetic risk factors

The only genetic risk factor that confers disease is the IL1RN null genotype itself. Heterozygous carriers are unaffected: "At least three of the mutations are founder mutations; heterozygous carriers were asymptomatic, with no cytokine abnormalities in vitro" ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)). Roughly 50% of normal IL-1Ra output is therefore sufficient, which matches gnomAD v4.1 constraint metrics showing IL1RN is not loss-of-function intolerant (pLI 0.00198, LOEUF 1.236, observed/expected LoF 0.729).

Two sources of genetic risk operate at population level: consanguinity and founder alleles. Parental consanguinity was present in the Lebanese family of the index cohort, and four recurrent alleles cluster by geography (Puerto Rico, Newfoundland, the Netherlands, Brazil).

### Modifier genes

<i class="fa-solid fa-dna"></i> No human modifier gene has been mapped for DIRA. The genetic argument for modifiers comes from the mouse. Severity of the Il1rn-/- phenotype is controlled by strain background and by a quantitative trait locus on chromosome 1: BALB/c Il1rn-/- mice develop spontaneous arthritis while DBA/1 Il1rn-/- mice do not, and congenic transfer of the DBA/1 chromosome 1 interval into BALB/c delays onset and reduces severity, with Ifi202b the favoured candidate ([PMID: 25488730](https://pubmed.ncbi.nlm.nih.gov/25488730/), [PMID: 27480124](https://pubmed.ncbi.nlm.nih.gov/27480124/)). The same knockout moves bone mineral density in opposite directions on the two backgrounds ([PMID: 39191800](https://pubmed.ncbi.nlm.nih.gov/39191800/)): "The absence of IL-1rn decreases BMD in Balb/c mice but increases BMD in DBA/1-/- mice compared to their respective wild type counterparts."

One negative modifier result is on record. Deleting IL-25 in Il1rn-/- mice changed neither arthritis incidence, disease severity, synovial proliferation, polymorphonuclear infiltration nor bone erosion ([PMID: 28955793](https://pubmed.ncbi.nlm.nih.gov/28955793/)), which excludes IL-25 as a modifier of this pathway.

A second contributor to human expressivity is the content of the deleted interval. The 175 kb Puerto Rican deletion removes IL1RN together with IL1F10, IL36A, IL36B, IL36G and IL36RN ([PMID: 19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/)): "Genetic studies revealed a 175-kb homozygous deletion at chromosome 2q13, which encompasses several interleukin-1 family members, including the gene encoding the interleukin-1-receptor antagonist (IL1RN)." Those patients lose both the IL-1 and the IL-36 receptor antagonist, so the contiguous-gene genotype is expected to sit at the severe end of the spectrum.

### Protective factors

<i class="fa-solid fa-lightbulb"></i> One genetic protective mechanism is documented within IL1RN itself. The IL1RN variant creating the most upstream premature stop codon is hypomorphic because translation reinitiates downstream, so residual IL-1Ra is produced and disease is milder than the nonsense classification alone would predict ([PMID: 32185578](https://pubmed.ncbi.nlm.nih.gov/32185578/)). No environmental or dietary protective factor has been identified, and none is expected for a fully penetrant monogenic cause.

### Gene-environment interactions

<i class="fa-solid fa-circle-question"></i> No gene-environment interaction has been demonstrated in human DIRA. In mice there is a clear interaction with the intestinal microbiota: Il1rn-/- arthritis is attenuated under germ-free conditions and modified by selective antibiotics ([PMID: 28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/)). Whether this transfers to patients is untested. The IL1RN intron 2 VNTR (IL1RN*2, rs2234663) is a common polymorphism associated with rheumatoid arthritis, periodontitis, endometriosis, IgA nephropathy and Helicobacter pylori outcomes ([PMID: 28342152](https://pubmed.ncbi.nlm.nih.gov/28342152/), [PMID: 23637547](https://pubmed.ncbi.nlm.nih.gov/23637547/), [PMID: 36028805](https://pubmed.ncbi.nlm.nih.gov/36028805/)). It is a susceptibility allele for common inflammatory traits and has no role in DIRA. Confusing the two is the commonest annotation error at this locus.

---

## 3. Phenotypes

{{figure:plot_2.png|caption=DIRA phenotype frequencies across 22 individually described patients from 12 primary reports, with Wilson 95% confidence intervals, alongside the IL-1 causal chain. Pustulosis is present in every patient; fever is present in 3 of 22.}}

### Frequencies from patient-level curation

| Phenotype | HPO term | n/N | Frequency | Wilson 95% CI |
|---|---|---|---|---|
| Pustulosis | HP:0200039 | 22/22 | 100% | 85.1-100% |
| Sterile multifocal osteomyelitis | HP:0002754 | 15/22 | 68.2% | 47.3-83.6% |
| Elevated acute phase reactants | HP:0011227, HP:0003565 | 15/22 | 68.2% | 47.3-83.6% |
| Periostitis | HP:0040165 | 9/22 | 40.9% | 23.3-61.3% |
| Fever | HP:0001945 | 3/22 | 13.6% | 4.7-33.3% |
| Arthritis or arthralgia | HP:0001369 | 3/22 | 13.6% | 4.7-33.3% |
| Respiratory involvement | HP:0002098 | 3/22 | 13.6% | 4.7-33.3% |
| Venous thrombosis | HP:0004936 | 3/22 | 13.6% | 4.7-33.3% |
| Death in infancy | HP:0003811 | 2/22 | 9.1% | 2.5-27.8% |
| Lytic bone lesions or osteopenia | HP:0002797 | 1/22 | 4.5% | 0.8-21.8% |
| Nail change | HP:0008404, HP:0040049 | 1/22 | 4.5% | 0.8-21.8% |

### Frequencies from the curated HPO annotation set for OMIM:612852

{{figure:plot_5.png|caption=HPO annotation frequencies for OMIM:612852 with Wilson 95% confidence intervals, and the temporal course of DIRA from fetal life through treatment. Neonatal onset is annotated in 12 of 12 patients and fetal distress in 5 of 9.}}

| HPO term | Label | n/N | Frequency | Wilson 95% CI |
|---|---|---|---|---|
| HP:0200039 | Pustule | 13/13 | 100% | 77.2-100% |
| HP:0003623 | Neonatal onset | 12/12 | 100% | 75.8-100% |
| HP:0001386 | Joint swelling | 9/9 | 100% | 70.1-100% |
| HP:0000885 | Broad ribs | 9/9 | 100% | 70.1-100% |
| HP:0002797 | Osteolysis | 11/12 | 91.7% | 64.6-98.5% |
| HP:0002754 | Osteomyelitis | 11/12 | 91.7% | 64.6-98.5% |
| HP:0025092 | Epidermal acanthosis | 3/3 | 100% | 43.8-100% |
| HP:0000962 | Hyperkeratosis | 2/2 | 100% | 34.2-100% |
| HP:0025116 | Fetal distress | 5/9 | 55.6% | 26.7-81.1% |
| HP:0002949 | Fused cervical vertebrae | 4/8 | 50.0% | 21.5-78.5% |
| HP:0002206 | Pulmonary fibrosis | 1/9 | 11.1% | 2.0-43.5% |

### Phenotype types and characteristics

The skin manifestation is a physical sign: a sterile pustular eruption resembling generalised pustular psoriasis, often mistaken for infantile pustular psoriasis ([PMID: 22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/)). Histology shows neutrophil infiltration in the epidermis and subepidermal pustular dermatosis ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)). Onset is neonatal, severity is moderate to severe, and the course is continuous.

The bone manifestation combines clinical signs (joint swelling, bone pain, muscle contracture, fracture) with imaging findings. The radiological signature is distinctive ([PMID: 21789664](https://pubmed.ncbi.nlm.nih.gov/21789664/)): "The radiological manifestations of DIRA syndrome include multifocal osteitis of the ribs and long bones, heterotopic ossification and periarticular soft-tissue swelling."

Laboratory abnormalities are raised CRP (HP:0011227, LOINC 1988-5), raised ESR (HP:0003565, LOINC 4537-7), anaemia (HP:0001903), leukocytosis (HP:0001974) and thrombocytosis (HP:0001894).

Systemic complications include respiratory insufficiency, pneumonia and venous thrombosis ([PMID: 19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/)): "the main clinical features are pustular rash, marked osteopenia, lytic bone lesions, respiratory insufficiency, and thrombosis". The systematic review of 18 eligible articles ranks the symptoms differently ([PMID: 40060136](https://pubmed.ncbi.nlm.nih.gov/40060136/)): "The most common symptoms were fever, followed by osteoarticular manifestations (arthralgia, muscle contracture, fracture, osteolytic lesions, and osteomyelitis), nail changes, pneumonia, venous thrombosis, and, in severe cases, multiple organ fai[lure]."

<i class="fa-solid fa-scale-balanced"></i> The discrepancy between the 13.6% fever rate in patient-level abstracts and fever ranking first in the systematic review is real and matters clinically. DIRA neonates are frequently afebrile or hypothermic despite CRP values tens of times the upper reference limit, so fever is recorded inconsistently and is likely over-weighted when symptom lists are pooled across reports that include older children. A DIRA diagnosis must not be excluded by absence of fever.

### Quality of life

<i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36, PROMIS or disease-specific quality of life instrument has been administered in a DIRA cohort. Functional impact can be inferred only from reported outcomes: failure to thrive in infancy (HP:0001531, 2/2 annotated), motor delay (HP:0001270, 2/2), cervical vertebral fusion in 4/8, and in one case inability to walk independently before treatment with recovery of independent walking afterwards ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)).

### Suggested HPO term set

HP:0200039 pustule, HP:0002754 osteomyelitis, HP:0040165 periostitis, HP:0002758 abnormal cortical bone morphology, HP:0002797 osteolysis, HP:0000885 broad ribs, HP:0002949 fused cervical vertebrae, HP:0001386 joint swelling, HP:0001369 arthritis, HP:0011227 elevated CRP, HP:0003565 elevated ESR, HP:0001903 anaemia, HP:0001974 leukocytosis, HP:0001894 thrombocytosis, HP:0004936 venous thrombosis, HP:0002098 respiratory distress, HP:0002206 pulmonary fibrosis, HP:0025615 abscess, HP:0025092 epidermal acanthosis, HP:0000962 hyperkeratosis, HP:0008404 nail dystrophy, HP:0040049 onycholysis, HP:0003623 neonatal onset, HP:0025116 fetal distress, HP:0001531 failure to thrive in infancy, HP:0001270 motor delay, HP:0003811 neonatal death, HP:0000007 autosomal recessive inheritance.

---

## 4. Genetic and molecular information

{{figure:plot_1.png|caption=The published IL1RN pathogenic variant spectrum in DIRA, curated from primary reports, by variant class and by geographic origin. Truncating and whole-gene-loss alleles account for 91 percent of entries.}}

### Causal gene

IL1RN (HGNC:6000, OMIM 147679) encodes a 177 amino acid secreted precursor with a 25 amino acid signal peptide, plus three intracellular isoforms of 159, 180 and 143 amino acids produced from alternative first exons. The gene has 4 exons across chr2:113,099,315-113,134,016 (GRCh38).

### Variant spectrum

Curation of 14 primary reports giving 22 patient entries (44 alleles):

| Variant class | Alleles | Detectable by sequencing |
|---|---|---|
| Nonsense SNV | 10 | Yes |
| Frameshift indel | 9 | Yes |
| Other coding loss of function | 6 | Yes |
| In-frame deletion (15 bp) | 5 | Yes |
| Splice-site SNV | 2 | Yes |
| Multigene 2q13 deletion (175 kb) | 8 | No |
| Intragenic genomic deletion | 4 | No |

Truncating or whole-gene-loss alleles account for 20/22 patient entries (91%). Zygosity is homozygous in 18/22 (82%) and compound heterozygous in 4/22 (18%). <i class="fa-solid fa-lightbulb"></i> There is no appreciable missense contribution. That fits a small secreted protein whose function is competitive occupancy of IL-1R1: a substitution that preserves folding and secretion retains antagonist activity, so only truncation, deletion or secretion failure produces disease.

### Named recurrent alleles

| Allele | Population | Reports |
|---|---|---|
| 175 kb 2q13 contiguous-gene deletion (NC_000002.12:g.112960554_113135775del, ClinVar VCV000014678, OMIM 147679.0005, gnomAD SV DEL_chr2_4c72eda6) | Northwest Puerto Rico | [19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/), [19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/), [22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/), [22431772](https://pubmed.ncbi.nlm.nih.gov/22431772/) |
| c.156_157del | Newfoundland, Canada | [19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/) |
| c.229G>T p.Glu77Ter | Netherlands (three families) | [19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/), also one compound heterozygote [21792839](https://pubmed.ncbi.nlm.nih.gov/21792839/) |
| p.Asp72_Ile76del (15 bp in-frame) | Brazil | [22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/), [32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/) |

[PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/) states: "The mutation p.Asp72_Ile76del in IL1RN is presented in all Brazilian DIRA patients already described". The Brazilian in-frame deletion is an exception to the null-allele rule by nomenclature only: the mutant protein expressed in vitro had no affinity for the IL-1 receptor ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/)), so it is functionally null.

Other reported alleles include p.Arg26Ter (Turkey, [PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)), p.Thr133Profs*118 (Turkey, [PMID: 30968643](https://pubmed.ncbi.nlm.nih.gov/30968643/)), c.140delC p.Thr47TfsX4 (compound heterozygous with p.Glu77Ter, [PMID: 21792839](https://pubmed.ncbi.nlm.nih.gov/21792839/)), a 22,216 bp intragenic deletion of exons 1-4 (India, [PMID: 28503715](https://pubmed.ncbi.nlm.nih.gov/28503715/)) and c.318+2T>G in trans with a ~2,600 bp intragenic deletion (Spain, [PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)).

### Allele frequency in population databases

gnomAD SV v4 lists the founder deletion DEL_chr2_4c72eda6 at AC 7 / AN 126,092, AF 5.55e-05 global, 0 homozygotes, and 4.76e-04 in the admixed American grouping. The published targeted frequency in 119 geographically matched northwest Puerto Rican controls is 1.3% ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)), roughly 750-fold higher than the admixed American gnomAD value, because that grouping dilutes the Puerto Rican isolate.

### Germline versus somatic, and functional consequence

All DIRA variants are germline. No somatic or mosaic case has been reported. The functional consequence is complete loss of function of the secreted protein, demonstrated by immunoblot and secretion assay in the index cohort and by receptor-binding assay for the Brazilian allele.

### Classification

ClinVar classifies the recurrent alleles as pathogenic. ACMG/AMP evidence codes that apply to the typical DIRA allele are PVS1 (null variant in a gene where loss of function is the established mechanism), PM3 (detected in trans with a pathogenic variant in a recessive disorder), PP1 (cosegregation) and PP4 (phenotype highly specific). The two Spanish alleles were classified by combining DNA sequencing, mRNA analysis and intrafamilial segregation ([PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)).

### Epigenetic information

<i class="fa-solid fa-circle-question"></i> No DNA methylation, histone modification or chromatin study of the IL1RN locus in DIRA patients has been published. ENCODE and Roadmap Epigenomics contain reference tracks for the locus but no disease comparison.

### Chromosomal abnormalities

The 175 kb 2q13 deletion is the only recurrent structural abnormality and is a contiguous-gene deletion of the IL-1 family cluster. Smaller intragenic deletions of 2.6 kb and 22.2 kb have each been reported once. No karyotype-visible abnormality is associated with DIRA.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> No environmental factor causes or triggers DIRA. There is no reported toxic, radiation, pollution or occupational exposure contribution, no lifestyle or dietary association, and no infectious agent. The pustular and bone lesions are sterile by definition: cultures are negative and no organism is seen on histopathology, which is one of the features separating DIRA from bacterial osteomyelitis.

Two qualifications apply. Lesions can be secondarily infected, and before the correct diagnosis patients routinely receive broad-spectrum antimicrobial therapy without response ([PMID: 21792839](https://pubmed.ncbi.nlm.nih.gov/21792839/)). In the Il1rn-/- mouse the intestinal microbiota is required for the arthritis phenotype ([PMID: 28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/)), with Helicobacter overrepresented and Ruminococcus and Prevotella underrepresented, and faecal transfer moves the Th17 skew into wild-type mice. That microbial dependence has no demonstrated counterpart in patients.

---

## 6. Mechanism and pathophysiology

### The ordered causal chain

1. **Biallelic loss-of-function variants in IL1RN** (nonsense, frameshift, splice, in-frame deletion, or genomic deletion) **lead to** absent or non-secreted IL-1Ra protein. *Demonstrated* in human patient cells by immunoblot and secretion assay ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)), and by receptor-binding assay for p.Asp72_Ile76del ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/)).

2. **Loss of the competitive antagonist results in** IL-1α and IL-1β occupying IL-1R1 (GO:0004908 interleukin-1 receptor activity) without opposition. IL-1Ra normally binds the domain 1/2 junction of IL-1R1 and fails to recruit IL-1RAcP, so no signalling complex forms. *Demonstrated* structurally: "The antagonist peptide binds to the domain 1/2 junction of the receptor, which is a conserved binding site for IL-1beta and IL-1 receptor antagonist (IL-1ra)" ([PMID: 10903327](https://pubmed.ncbi.nlm.nih.gov/10903327/)), and "It also showed the importance of two loops of IL-1 receptor antagonist (IL-1Ra) in determining its antagonism" ([PMID: 20802483](https://pubmed.ncbi.nlm.nih.gov/20802483/)).

3. **IL-1R1 and IL-1RAcP heterodimerisation causes** MyD88-IRAK-TRAF6 complex assembly, **which leads to** NF-kB and MAPK activation (GO:0070498 interleukin-1-mediated signaling pathway, GO:0051092 positive regulation of NF-kappaB transcription factor activity). *Demonstrated* functionally in patient cells, which are hyperresponsive to IL-1β ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)) and in which "Mononuclear cells, obtained from the patient and cultured, produced large amounts of inflammatory cytokines, with increasing amounts secreted after stimulation with lipopolysaccharide" ([PMID: 19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/)). **This is the branch point.**

4. **Branch A, skin.** NF-kB activation in keratinocytes (CL:0000312) **drives** IL-1α production, **which induces** IL-36α, **which feeds back to raise** IL-1α, forming a self-amplifying loop that **produces** epidermal neutrophil accumulation and acanthosis. *Demonstrated in mouse, inferred for human DIRA*: "Although IL-36α expression was strongly induced in an IL-1 signaling-dependent manner during disease, expression of IL-1α was also dependent upon IL-36α. Hence, after being upregulated by IL-1α, IL-36α acts through a feedback mechanism to boost IL-1α levels" ([PMID: 26203636](https://pubmed.ncbi.nlm.nih.gov/26203636/)). No DIRA skin biopsy has been profiled for IL-36α, so this step is an inference from a psoriasiform mouse model. It carries weight because the Puerto Rican 175 kb deletion removes IL36RN as well as IL1RN, so those patients lose the IL-36 brake in addition to the IL-1 brake.

5. **Branch A continued.** Neutrophil chemokine production **recruits** neutrophils (CL:0000775) into the epidermis (UBERON:0001003), **producing** sterile pustules, hyperkeratosis and nail dystrophy. *Demonstrated* histologically ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)).

6. **Branch B, bone.** IL-1 signalling **induces** RANKL expression on synovial CD4+Foxp3+ regulatory T cells (CL:0000815), **which drives** RANKL-dependent osteoclast differentiation (CL:0000092, GO:0030316). *Demonstrated in mouse*: "Protection was accompanied by a reduction in synovial CD4+Foxp3+ Tregs that displayed preserved suppressive capacity and aerobic metabolism but aberrant expression of RANKL and a striking capacity to drive RANKL-dependent osteoclast differentiation" ([PMID: 34343136](https://pubmed.ncbi.nlm.nih.gov/34343136/)).

7. **Branch B continued.** Osteoclast activation **causes** bone resorption (GO:0045780) and periosteal reaction, **producing** sterile multifocal osteomyelitis, osteolysis, rib widening, heterotopic ossification and periarticular soft-tissue swelling. *Demonstrated* radiologically in patients ([PMID: 21789664](https://pubmed.ncbi.nlm.nih.gov/21789664/)).

8. **Branch C, systemic.** NF-kB-driven IL-6 production **amplifies** the acute phase response and vascular pathology. *Demonstrated in mouse*: anti-IL-6 receptor antibody cut aortitis in Il1rn-/- mice from 68% to 21% with no severe aortitis remaining, "Sixty-eight percent of the KO/IgG group developed aortitis (53% developed severe aortitis). In contrast, only 21% of the KO/MR high group developed mild aortitis, without severe aortitis (P<0.01, vs KO/IgG group)" ([PMID: 33064141](https://pubmed.ncbi.nlm.nih.gov/33064141/)). *Inferred for human*, where the correlate is extreme CRP and ESR elevation with anaemia of inflammation, and where aortitis is not observed.

9. **Reversal.** Supplying recombinant IL-1Ra **restores** receptor occupancy control and **reverses** the phenotype. *Demonstrated* in patients, 88% complete remission ([PMID: 38398338](https://pubmed.ncbi.nlm.nih.gov/38398338/)), and in mice, "IL-1Ra-deficient mice spontaneously develop inflammatory arthritis and skeletal abnormalities, which are almost completely reversed by a single systemic administration of the sIL-1Ra-expressing rAAV vector" ([PMID: 40931517](https://pubmed.ncbi.nlm.nih.gov/40931517/)).

```dot
digraph dira {
  rankdir=LR;
  node [shape=box, fontsize=10];

  "Biallelic IL1RN\nnull alleles" -> "No secreted\nIL-1Ra";
  "No secreted\nIL-1Ra" -> "Unopposed IL-1a/IL-1b\nat IL-1R1";
  "Unopposed IL-1a/IL-1b\nat IL-1R1" -> "IL-1R1 + IL-1RAcP\nMyD88-IRAK-TRAF6";
  "IL-1R1 + IL-1RAcP\nMyD88-IRAK-TRAF6" -> "NF-kB / MAPK\nactivation";

  "NF-kB / MAPK\nactivation" -> "Keratinocyte\nIL-1a / IL-36a loop" [style=dashed];
  "Keratinocyte\nIL-1a / IL-36a loop" -> "Neutrophil influx\ninto epidermis";
  "Neutrophil influx\ninto epidermis" -> "Sterile pustulosis\n22/22 patients";

  "NF-kB / MAPK\nactivation" -> "RANKL+ synovial\nTregs" [style=dashed];
  "RANKL+ synovial\nTregs" -> "Osteoclast\ndifferentiation";
  "Osteoclast\ndifferentiation" -> "Sterile osteomyelitis\nperiostitis 68%";

  "NF-kB / MAPK\nactivation" -> "IL-6, IL-17,\nchemokines";
  "IL-6, IL-17,\nchemokines" -> "CRP, ESR up,\nanaemia, thrombosis";

  "Anakinra or\nrilonacept" -> "Unopposed IL-1a/IL-1b\nat IL-1R1" [label="blocks", color=green];
  "Canakinumab\n(IL-1b only)" -> "Unopposed IL-1a/IL-1b\nat IL-1R1" [label="partial", style=dashed, color=orange];
}
```

### Molecular pathways

KEGG hsa04060 cytokine-cytokine receptor interaction, hsa04064 NF-kappa B signaling pathway, hsa04620 Toll-like receptor signaling pathway. Reactome R-HSA-446652 Interleukin-1 family signaling and R-HSA-9020702 Interleukin-1 signaling.

### Protein dysfunction

The defect is at the level of secretion, not only of transcript abundance. The index cohort's mutant alleles produced truncated protein retained intracellularly ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)). The Brazilian in-frame deletion produced a stable protein with no receptor affinity ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/)). In the Spanish family, mRNA production was markedly reduced in both parents and two novel truncated transcripts were identified ([PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)).

### Metabolic and biochemical changes

<i class="fa-solid fa-circle-question"></i> No metabolomic or lipidomic study of DIRA exists. The biochemical abnormality is receptor-level: loss of competitive antagonism at IL-1R1, with no enzyme deficiency or ion channel defect involved.

### Immune system involvement

DIRA is autoinflammatory. Patients do not have high-titre autoantibodies or antigen-specific T cell responses ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/)). The lesion is in innate immune regulation. The mouse does develop autoantibodies (rheumatoid factor, anti-dsDNA IgG), which is one of the species differences ([PMID: 25220583](https://pubmed.ncbi.nlm.nih.gov/25220583/)).

### Molecular profiling

<i class="fa-solid fa-triangle-exclamation"></i> No transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset from DIRA patient tissue has been published or deposited in GEO, ArrayExpress, PRIDE, MetaboLights or the Human Cell Atlas. The nearest available data are whole-genome expression profiles from spleen of five mouse strains in the Il1rn-/- congenic study, which identified T-cell receptor beta chain (Tcrb) and interferon-activatable protein (Ifi) gene clusters as differentially expressed ([PMID: 27480124](https://pubmed.ncbi.nlm.nih.gov/27480124/)). This is the single largest gap in the DIRA evidence base.

### Suggested ontology terms

GO biological process: GO:0070498 interleukin-1-mediated signaling pathway, GO:0051092 positive regulation of NF-kappaB transcription factor activity, GO:0006954 inflammatory response, GO:0030593 neutrophil chemotaxis, GO:0030316 osteoclast differentiation, GO:0045780 positive regulation of bone resorption. GO molecular function: GO:0005149 interleukin-1 receptor binding, GO:0005152 interleukin-1 receptor antagonist activity. GO cellular component: GO:0005615 extracellular space, GO:0005576 extracellular region, GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum (site of retention of the truncated protein), GO:0005794 Golgi apparatus, GO:0005829 cytosol (intracellular IL-1Ra isoforms).

CL cell types: CL:0000775 neutrophil, CL:0000312 keratinocyte, CL:0000576 monocyte, CL:0000235 macrophage, CL:0000092 osteoclast, CL:0000062 osteoblast, CL:0000815 regulatory T cell, CL:0000899 Th17 cell, CL:0000215 fibroblast-like synoviocyte, CL:0000115 endothelial cell.

CHEBI: the therapeutic agents are proteins, so NCIT and DrugBank are the better annotation sources. CHEBI:35341 corticosteroid applies to the partial-response steroid therapy used before diagnosis.

---

## 7. Anatomical structures affected

### Organ level

| Structure | UBERON | Involvement |
|---|---|---|
| Skin | UBERON:0002097 | Primary, 100% of patients |
| Epidermis | UBERON:0001003 | Primary, site of neutrophil pustules |
| Nail | UBERON:0001705 | Primary, dystrophy and onycholysis |
| Rib | UBERON:0002228 | Primary, multifocal osteitis, rib widening |
| Long bone | UBERON:0002495 | Primary, osteitis and periostitis |
| Vertebra | UBERON:0002412 | Primary, cervical fusion in 4/8 |
| Clavicle | UBERON:0001105 | Primary |
| Periosteum | UBERON:0002515 | Primary, periostitis |
| Bone marrow | UBERON:0002371 | Primary, sterile osteomyelitis |
| Synovial joint | UBERON:0002217 | Primary, joint swelling and arthritis |
| Lung | UBERON:0002048 | Secondary, interstitial disease, pneumonia, fibrosis in 1/9 |
| Blood vessel | UBERON:0001981 | Secondary, venous thrombosis in 3/22 |

Body systems involved: integumentary, skeletal, articular, immune, respiratory (secondary), cardiovascular (secondary). The nervous, digestive and endocrine systems are not primary targets in patients, although the Rag2-/-Il1rn-/- mouse develops colitis ([PMID: 24770649](https://pubmed.ncbi.nlm.nih.gov/24770649/)).

### Tissue and cell level

Affected tissues are stratified squamous epithelium of the epidermis, bone and periosteum, synovium and bone marrow. Cell populations are keratinocytes (CL:0000312), neutrophils (CL:0000775), monocytes and macrophages (CL:0000576, CL:0000235), osteoclasts (CL:0000092), osteoblasts (CL:0000062), synovial fibroblasts (CL:0000215), regulatory T cells (CL:0000815) and endothelial cells (CL:0000115).

### Subcellular level

GO:0005615 extracellular space is where IL-1Ra should act and does not. GO:0005783 endoplasmic reticulum and GO:0005794 Golgi apparatus are where the truncated protein is retained instead of being secreted. GO:0005886 plasma membrane is where the IL-1R1/IL-1RAcP complex assembles. GO:0005829 cytosol holds the three intracellular IL-1Ra isoforms, whose contribution to DIRA is untested.

### Localisation

Involvement is multifocal and bilateral but asymmetric. Skin lesions are generalised. Bone lesions favour the ribs, the metaphyses of long bones, the clavicles and the vertebrae, and appear at several sites simultaneously.

---

## 8. Temporal development

{{figure:plot_3.png|caption=Left, allele-level detectability of IL1RN pathogenic alleles by testing modality: 12 of 44 curated alleles are genomic deletions invisible to sequence-variant calling. Right, Hardy-Weinberg birth incidence of DIRA computed from published founder allele frequencies, log scale.}}

### Onset

Onset is congenital to neonatal. Neonatal onset (HP:0003623) is annotated in 12/12 patients and fetal distress (HP:0025116) in 5/9, which places the start of the inflammatory process before birth in about half of annotated cases. The onset pattern is acute at the skin and insidious at the bone, where lesions are often found on imaging after the rash has prompted investigation.

<i class="fa-solid fa-scale-balanced"></i> Late-onset DIRA exists and is uncommon. Two Turkish patients presented after the neonatal period: one developed pustular lesions at 1 year of age and arthritis at 12 years ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)), the other had a healthy neonatal period followed by late-onset pustular dermatosis and inflammatory arthritis with nail psoriasis and onychomycosis ([PMID: 31467740](https://pubmed.ncbi.nlm.nih.gov/31467740/)).

### Progression

The course is continuous from birth. This separates DIRA from the periodic fever syndromes. Severity ranges from neonatal lethality to onset in late infancy with the same class of null allele.

Stages are not formally defined. A practical description is: a presymptomatic prenatal phase (fetal distress), a neonatal inflammatory phase (pustulosis, raised CRP, respiratory distress), an established phase (multifocal bone lesions, failure to thrive, motor delay) and a damage phase (cervical vertebral fusion, heterotopic ossification, pulmonary fibrosis). Untreated severe disease progresses to multiple organ failure and death.

Disease duration is lifelong. Treatment must be continuous, because the disease is a protein deficiency.

### Patterns

Spontaneous remission is not reported. Remission is treatment-induced, reaching complete clinical remission in 88% on continued anakinra ([PMID: 38398338](https://pubmed.ncbi.nlm.nih.gov/38398338/)). Corticosteroids give partial responses ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/), [PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/)), which was the standard before IL-1 blockade.

<i class="fa-solid fa-clock"></i> The critical period is the first weeks of life. Cervical vertebral fusion in 4/8 annotated patients shows that untreated inflammation leaves permanent structural damage, so time from birth to starting anakinra is the main modifiable prognostic variable. Fetal distress in 5/9 sets the earliest possible window for intervention and is the rationale for prenatal diagnosis in families with a known allele.

---

## 9. Inheritance and population

### Epidemiology

Orphanet (ORPHA:210115) lists a point prevalence below 1 in 1,000,000 worldwide, with 17 reported cases at last curation. That global figure conceals a large regional difference.

| Population | Allele frequency q | Carrier frequency 2pq | Expected affected births q² |
|---|---|---|---|
| Northwest Puerto Rico, 175 kb 2q13 deletion ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/), 119 matched controls) | 0.013 | 2.57%, 1 in 39 | 1.69e-04, 1 in 5,917 |
| Newfoundland, Canada, c.156_157del | 0.002 | 0.40%, 1 in 251 | 4.0e-06, 1 in 250,000 |
| gnomAD SV v4, admixed American | 4.76e-04 | 0.095%, 1 in 1,051 | 2.27e-07, 1 in 4,413,530 |
| gnomAD SV v4, global | 5.55e-05 | 0.011%, 1 in 9,010 | 3.08e-09, 1 in 324,649,000 |

The Puerto Rican estimate of 1 in 5,917 agrees with the published estimate of about 1 in 6,300 births. <i class="fa-solid fa-triangle-exclamation"></i> gnomAD understates the local carrier risk by roughly 750-fold because the admixed American grouping dilutes the Puerto Rican isolate. gnomAD frequencies must not be used for counselling families from northwest Puerto Rico.

Incidence figures per 100,000 per year are not published for any national registry, because case counts are too small.

### Inheritance

Autosomal recessive (HP:0000007). Penetrance is complete in humans: no asymptomatic homozygote has been reported, and all carriers are asymptomatic with normal in vitro cytokine responses ([PMID: 19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/)). Expressivity is variable, ranging from neonatal death to presentation at 1 year of age.

Genetic anticipation does not apply: IL1RN contains no disease-causing repeat expansion. Germline mosaicism has not been reported in DIRA. Consanguinity contributes substantially, with 82% of patient entries homozygous and a consanguineous Lebanese family in the index cohort.

### Population demographics

Patients reported to date come from Puerto Rico (4), Turkey (4), the Netherlands (3), Brazil (3), Spain (2), Iran (2), and one each from India, Lebanon, Newfoundland and the continental USA. The systematic review of 18 articles reports that "DIRA appears to be more common in males around four years of age" ([PMID: 40060136](https://pubmed.ncbi.nlm.nih.gov/40060136/)). <i class="fa-solid fa-triangle-exclamation"></i> For an autosomal recessive disease a true male excess is biologically unexpected, and with case counts in the low tens this observation is more plausibly ascertainment noise than a real sex ratio. The reported mean age of around four years reflects age at publication, not age at onset, which is neonatal in 12/12 annotated patients.

---

## 10. Diagnostics

### Laboratory tests and biomarkers

CRP (LOINC 1988-5) and ESR (LOINC 4537-7) are markedly raised, with pretreatment-to-treatment mean falls of 135.45 mg/L and 53.4 mm/h respectively, the CRP change being roughly 27 times the upper reference limit. Supporting findings are anaemia (mean haemoglobin rise on treatment +3.18 g/dL), leukocytosis and thrombocytosis. Blood, skin and bone cultures are negative, which is a diagnostic requirement.

<i class="fa-solid fa-circle-question"></i> No validated circulating biomarker specific to DIRA exists. Serum IL-1Ra measurement is attractive in principle, since the disease is defined by its absence, but no standardised assay is in diagnostic use.

### Imaging

Plain radiography shows multifocal osteitis of ribs and long bones, rib widening, heterotopic ossification and periarticular soft-tissue swelling ([PMID: 21789664](https://pubmed.ncbi.nlm.nih.gov/21789664/)). MRI is the more sensitive modality for sterile bone inflammation and the standard for monitoring in the related condition chronic nonbacterial osteomyelitis: "MRI is more sensitive for detecting CNO and is considered the gold standard for monitoring the disease" ([PMID: 30031498](https://pubmed.ncbi.nlm.nih.gov/30031498/)). Whole-body MRI detects asymptomatic lesions ([PMID: 21788901](https://pubmed.ncbi.nlm.nih.gov/21788901/)).

### Biopsy and pathology

Skin biopsy shows neutrophil infiltration in the epidermis and subepidermal pustular dermatosis, with acanthosis and hyperkeratosis ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)). Bone biopsy shows sterile osteomyelitis with neutrophil predominance and no organisms.

### Genetic testing

<i class="fa-solid fa-dna"></i> **The most consequential diagnostic point in DIRA is that a negative IL1RN sequencing result does not exclude the disease.** Twelve of 44 curated alleles (27.3%, 95% CI 16.3-41.8%) are genomic deletions invisible to sequence-variant calling, and 7/22 patients (31.8%, 95% CI 16.4-52.7%) carry at least one.

| Modality | Utility in DIRA |
|---|---|
| Single gene IL1RN sequencing | Detects the 72.7% of alleles that are nonsense, frameshift, splice or in-frame indel. Misses all genomic deletions. |
| Gene panel (autoinflammatory / periodic fever panels including IL1RN, NLRP3, LPIN2, IL36RN, MEFV, MVK, TNFRSF1A) | First-line in practice. Useful only if the panel includes CNV calling from read depth. |
| Whole exome sequencing | Detects coding variants and, with depth-based CNV calling, larger deletions. Exome CNV calling across a 2.6 kb intragenic deletion is unreliable. |
| Whole genome sequencing | Best single test, because it calls both sequence variants and structural variants with breakpoint resolution. |
| Chromosomal microarray / SNP array | Detects the 175 kb 2q13 deletion and the 22.2 kb intragenic deletion. The Indian patient's deletion was found this way ([PMID: 28503715](https://pubmed.ncbi.nlm.nih.gov/28503715/)): "SNP array of the patient's genomic DNA revealed a previously unrecognized homozygous deletion of approximately 22.5 Kb." |
| MLPA | Targeted detection of intragenic IL1RN deletions and duplications. |
| Targeted breakpoint PCR | Appropriate first test in an infant of northwest Puerto Rican origin with unexplained pustulosis ([PMID: 22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/)): "A high carrier frequency of the 175-kb DIRA-associated genomic deletion in the Puerto Rican population strongly supports testing infants presenting with unexplained pustulosis in patients from this geographic region." |
| Karyotyping, FISH, mtDNA testing, repeat expansion testing | Not applicable. |

<i class="fa-solid fa-triangle-exclamation"></i> The specific failure mode is illustrated by two Spanish brothers who were compound heterozygous for c.318+2T>G and a ~2,600 bp intragenic deletion ([PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)). A copy-number-blind pipeline reports such a patient as a heterozygous carrier of one splice variant, which does not explain a recessive phenotype, and the diagnosis is missed. In that family the deletion was resolved by mRNA analysis in the parents: "IL1RN mRNA production was markedly decreased in both progenitors when compared with healthy subjects."

### Omics-based diagnostics

RNA sequencing of patient or parental RNA is the one omics modality with demonstrated diagnostic value, used in the Spanish family to characterise two novel truncated IL1RN transcripts ([PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)). Proteomics, metabolomics, epigenomics and liquid biopsy have no established role in DIRA.

### Clinical criteria

There are no formal numeric diagnostic criteria. The 2021 EULAR/ACR points to consider give 14 consensus statements on diagnosis for the IL-1 mediated autoinflammatory diseases including DIRA ([PMID: 35623638](https://pubmed.ncbi.nlm.nih.gov/35623638/), [PMID: 35621220](https://pubmed.ncbi.nlm.nih.gov/35621220/)), with practical implementation guidance in [PMID: 38376736](https://pubmed.ncbi.nlm.nih.gov/38376736/). The working clinical gestalt is: neonate, sterile pustulosis, sterile multifocal bone lesions with rib involvement, very high CRP, no fever, no response to antibiotics.

### Differential diagnosis

| Condition | Gene | Distinguishing features |
|---|---|---|
| Majeed syndrome | LPIN2 | Congenital dyserythropoietic anaemia with recurrent sterile osteomyelitis ([PMID: 37865862](https://pubmed.ncbi.nlm.nih.gov/37865862/)): "LPIN2-related Majeed syndrome should be considered as a differential diagnosis in an individual with clinical or radiological evidence of recurrent sterile osteomyelitis and chronic anaemia." |
| DITRA (IL-36 receptor antagonist deficiency) | IL36RN | Generalised pustular psoriasis flares with high fever, no sterile osteomyelitis ([PMID: 24019411](https://pubmed.ncbi.nlm.nih.gov/24019411/)) |
| Chronic nonbacterial osteomyelitis / CRMO | Polygenic | Later onset, no neonatal pustulosis, normal or near-normal inflammatory markers ([PMID: 30031498](https://pubmed.ncbi.nlm.nih.gov/30031498/)). IL1RN screening of 60 CRMO patients found one heterozygous missense variant and no biallelic alleles ([PMID: 22032624](https://pubmed.ncbi.nlm.nih.gov/22032624/)) |
| NOMID / CAPS | NLRP3 | Urticarial rash, aseptic meningitis, sensorineural hearing loss, epiphyseal overgrowth; patient cell cytokine pattern differs from DIRA ([PMID: 19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/)) |
| Infantile pustular psoriasis | Polygenic | The commonest misdiagnosis of DIRA ([PMID: 22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/)); no bone lesions |
| Bacterial osteomyelitis and neonatal sepsis | Not genetic | Positive cultures, response to antibiotics |
| Hereditary sensory and autonomic neuropathy type 2B | RETREG1 | Osteomyelitis is secondary to sensory loss and ulceration, with peripheral neuropathy ([PMID: 35332675](https://pubmed.ncbi.nlm.nih.gov/35332675/)) |

<i class="fa-solid fa-magnifying-glass"></i> Large language models reach internist-level accuracy at separating DIRA from familial Mediterranean fever on clinical vignettes (GPT-4 not significantly different from an internal medicine physician, GPT-3.5 and LLaMa 2 worse), which indicates the clinical picture is separable from text alone when it is written down ([PMID: 37927888](https://pubmed.ncbi.nlm.nih.gov/37927888/)).

### Screening

Cascade testing of siblings is standard once a proband's genotype is known. Targeted carrier screening for the 175 kb deletion is defensible in northwest Puerto Rico, where carrier frequency is 1 in 39, and is not justified elsewhere. DIRA is not on any national newborn screening panel.

---

## 11. Outcome and prognosis

### Survival and mortality

<i class="fa-solid fa-triangle-exclamation"></i> No formal survival analysis, life-table or registry mortality rate exists for DIRA. Deaths in infancy occurred in 2/22 curated patients (9.1%, 95% CI 2.5-27.8%), including two brothers with a fatal compound heterozygous genotype described as "a neonatal-onset, chronic disease characterized by severe skin and bone inflammatory manifestations and a fatal outcome in infancy" ([PMID: 38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/)). The mechanism of death is multiple organ failure. [PMID: 31467740](https://pubmed.ncbi.nlm.nih.gov/31467740/) states: "The DIRA disease can lead to death from multiple organ failures and if recognized early, the treatment with replacement of the deficient protein with biologic agents induces rapid and complete remission."

The 2021 EULAR/ACR statement is the authoritative prognostic summary: "When untreated, patients with severe clinical phenotypes have a poor prognosis" ([PMID: 35623638](https://pubmed.ncbi.nlm.nih.gov/35623638/)). With treatment the same source notes that "approved treatments targeting the proinflammatory cytokine IL-1 have been life changing and have significantly improved patient outcomes."

### Morbidity and function

Documented morbidity includes failure to thrive in infancy, motor delay, inability to walk independently before treatment, cervical vertebral fusion in 4/8, heterotopic ossification, pulmonary fibrosis in 1/9, venous thrombosis in 3/22 and respiratory insufficiency requiring intensive care. No ICF-coded disability outcome and no quality of life instrument has been reported.

### Complications

Secondary bacterial infection of pustular lesions, septicaemia, respiratory failure, venous thrombosis, permanent skeletal deformity, and the drug complications of pretreatment corticosteroid exposure.

### Recovery potential and prognostic factors

Recovery of inflammatory activity is close to complete with anakinra. Structural damage already present at diagnosis is permanent. The prognostic factors that follow from the data are: time from birth to starting IL-1 receptor antagonism (the main modifiable variable), genotype severity (the contiguous-gene 2q13 deletion removes the IL-36 brake as well), and whether the allele is hypomorphic through translation reinitiation ([PMID: 32185578](https://pubmed.ncbi.nlm.nih.gov/32185578/)). CRP and ESR are the practical monitoring biomarkers; no molecular prognostic biomarker is validated.

---

## 12. Treatment

{{figure:plot_4.png|caption=Left, anakinra treatment response in DIRA: 22 of 25 pooled patients reach complete remission, with the mean fall in CRP equal to about 27 times the upper reference limit. Right, phenotype concordance between human DIRA and the Il1rn-/- mouse across 11 scored features, concordance index 0.41.}}

### Pharmacotherapy

| Agent | Class and mechanism | Ligands blocked | NCIT | DrugBank | Evidence in DIRA |
|---|---|---|---|---|---|
| Anakinra | Non-glycosylated recombinant human IL-1Ra, competitive antagonist at IL-1R1 | IL-1α and IL-1β | C47704 | DB00026 | First line. 22/25 complete remission ([PMID: 38398338](https://pubmed.ncbi.nlm.nih.gov/38398338/)) |
| Rilonacept | IL-1 trap, soluble IL-1R1/IL-1RAcP-Fc fusion | IL-1α and IL-1β | C62060 | DB06372 | Same ligand coverage as anakinra; used in IL-1 mediated autoinflammatory disease ([PMID: 38376736](https://pubmed.ncbi.nlm.nih.gov/38376736/)) |
| Canakinumab | Anti-IL-1β monoclonal antibody | IL-1β only | C70941 | DB06168 | Mixed. Effective in one late-onset patient ([PMID: 26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/)); triggered a flare in a Brazilian patient ([PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/)); ineffective in another ([PMID: 31467740](https://pubmed.ncbi.nlm.nih.gov/31467740/)) |
| Corticosteroids | Broad transcriptional anti-inflammatory | n/a | C1361 | n/a | Partial response only ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/), [PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/)) |
| Adalimumab | Anti-TNF monoclonal antibody | n/a | C1876 | DB00051 | Full recovery in one late-onset patient who failed canakinumab ([PMID: 31467740](https://pubmed.ncbi.nlm.nih.gov/31467740/)) |
| Acitretin | Retinoid | n/a | C1312 | DB00459 | Initial skin improvement in one Brazilian patient ([PMID: 22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/)) |

<i class="fa-solid fa-pills"></i> **Ligand coverage is the decision point.** IL-1Ra blocks both IL-1α and IL-1β; canakinumab blocks IL-1β only. In a Brazilian patient "Corticosteroids was effective in controlling inflammation and anti-IL1 beta blocker triggered disease flare. Complete clinical control could be achieved using IL-1 receptor antagonist" ([PMID: 32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/)). That observation implicates IL-1α in driving DIRA, which agrees with the IL-1α/IL-36α keratinocyte loop at step 4 of the causal chain, and it argues for anakinra or rilonacept as the appropriate choice.

A broader review of IL-1 targeted dermatology therapy places DIRA among the conditions with strong cohort-level and series-level support ([PMID: 42264383](https://pubmed.ncbi.nlm.nih.gov/42264383/)): "Cohort- and series-level data demonstrate high efficacy in IL-1 receptor antagonist deficiency and steroid-refractory pyoderma gangrenosum."

### Pharmacogenomics

<i class="fa-solid fa-circle-question"></i> No PharmGKB or CPIC guideline applies to anakinra in DIRA. There is no cytochrome P450 metabolism to genotype for a recombinant protein. The relevant genotype-drug relationship is the disease genotype itself: a patient with a complete IL1RN deletion has never been exposed to endogenous IL-1Ra protein, so anti-drug antibody formation and anaphylaxis to anakinra are expected consequences of immunological naivety. One patient developed anaphylaxis and required desensitisation ([PMID: 28503715](https://pubmed.ncbi.nlm.nih.gov/28503715/)): "The patient developed anaphylaxis to anakinra and was subsequently desensitized."

### Advanced therapeutics

<i class="fa-solid fa-flask"></i> Gene therapy is the most advanced experimental approach and is preclinical. A single systemic dose of a recombinant AAV vector expressing inflammation-inducible secreted IL-1Ra almost completely reversed arthritis and skeletal abnormalities in Il1rn-/- mice ([PMID: 40931517](https://pubmed.ncbi.nlm.nih.gov/40931517/)). No human trial exists. NCIT:C15282 gene therapy.

Protein engineering offers a second route. Six structure-guided human IL-1Ra variants suppressed IL-1β and IL-6 expression by 25-53% in HMC-3 cells, with the E127Q variant most effective and active at lower concentrations than wild-type IL-1Ra ([PMID: 41424853](https://pubmed.ncbi.nlm.nih.gov/41424853/)). De novo designed miniprotein IL-1R1 antagonists with picomolar to low-nanomolar affinity are a third route ([PMID: 39152100](https://pubmed.ncbi.nlm.nih.gov/39152100/)). Neither has been tested in DIRA.

Cell therapy, RNA-based therapy and immunotherapy have no role. Haematopoietic stem cell transplantation (NCIT:C15431) is not standard and is not reported as a DIRA treatment.

### Surgical, supportive and rehabilitative care

No surgical intervention treats DIRA. Supportive care covers pain control, nutritional support for failure to thrive, wound care for pustular lesions, respiratory support where needed, and anticoagulation for venous thrombosis. Physiotherapy addresses contracture and motor delay.

### Experimental treatments and trials

<i class="fa-solid fa-circle-question"></i> No interventional clinical trial registered with an NCT identifier specifically enrols DIRA patients. The evidence base is case reports, case series and pooled secondary analyses, which is the expected position for a disease with fewer than 30 published patients.

### Treatment outcomes and adverse events

Response rate to anakinra is 88% complete remission (95% CI 70.0-95.8%). The principal adverse events are injection-site reactions and anaphylaxis requiring desensitisation ([PMID: 28503715](https://pubmed.ncbi.nlm.nih.gov/28503715/)). Daily subcutaneous dosing is burdensome in infancy, which is the motivation for the gene therapy work. Off-label anakinra in neonates and infants up to 3 months at 10 mg/kg/day was used with comparable efficacy by subcutaneous and intravenous routes ([PMID: 39804459](https://pubmed.ncbi.nlm.nih.gov/39804459/)).

### Treatment algorithm

<i class="fa-solid fa-arrow-right"></i> Suspect DIRA in a neonate with sterile pustulosis and sterile multifocal bone lesions. Send copy-number-aware IL1RN testing. Start anakinra without waiting for the genetic result if the clinical picture fits and infection has been excluded; the response is rapid and is itself diagnostic. Escalate the dose to control CRP and ESR. Continue indefinitely. If anaphylaxis occurs, desensitise rather than switch to an IL-1β-only agent. Reserve rilonacept for patients needing less frequent dosing. Use canakinumab only when IL-1Ra replacement is impossible, and monitor for flare. Combination therapy is not established.

---

## 13. Prevention

### Primary prevention

<i class="fa-solid fa-circle-xmark"></i> DIRA cannot be prevented by any behavioural, dietary, environmental or immunisation measure, because the cause is entirely genetic. Primary prevention at population level means reproductive genetic services: carrier screening, genetic counselling, prenatal diagnosis and preimplantation genetic testing.

Targeted carrier screening for the 175 kb 2q13 deletion is defensible in northwest Puerto Rico, where the Hardy-Weinberg carrier frequency is 2.57% (1 in 39) and the expected affected birth rate is 1 in 5,917. It is not justified in populations where the expected birth rate is 1 in 10<sup>6</sup> or lower. Consanguinity counselling applies in the populations where DIRA has appeared through consanguineous unions.

### Secondary prevention

Early detection is where the achievable gain lies. Targeted breakpoint PCR in a Puerto Rican infant with unexplained pustulosis ([PMID: 22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/)) and cascade testing of siblings of a proband both shorten time to treatment. DIRA is not on a national newborn screening panel, and adding the 175 kb deletion to a regional panel in Puerto Rico is the one screening proposal supported by the numbers here. NCIT:C93134 newborn screening.

### Tertiary prevention

Continuous anakinra prevents the complications that drive morbidity: cervical vertebral fusion, heterotopic ossification, pulmonary fibrosis, thrombosis and multiple organ failure. Monitoring follows the 2021 EULAR/ACR long-term statements, which set out disease-specific monitoring of inflammation-induced organ damage progression ([PMID: 35623638](https://pubmed.ncbi.nlm.nih.gov/35623638/)).

### Counselling

Recurrence risk for siblings of a proband is 25%. Carrier testing of relatives is informative once the familial alleles are known, and must include the copy-number assay if a deletion allele is in the family. NCIT:C15700 genetic counseling. <i class="fa-solid fa-triangle-exclamation"></i> Counselling for families from northwest Puerto Rico must use the locally measured 1.3% allele frequency, not the gnomAD admixed American value, which is 750-fold lower.

### Public health and prophylaxis

No sanitation, vector control, environmental or prophylactic drug measure applies.

---

## 14. Other species and natural disease

### Taxonomy and orthologues

| Species | NCBI Taxon | Gene | NCBI Gene | Database |
|---|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | IL1RN | 3557 | HGNC:6000 |
| Mus musculus | NCBITaxon:10090 | Il1rn | 16181 | MGI:96547 |
| Rattus norvegicus | NCBITaxon:10116 | Il1rn | 60582 | RGD |

### Natural disease in other species

<i class="fa-solid fa-circle-xmark"></i> **No naturally occurring IL1RN-deficiency disease is recorded in OMIA for any companion animal, production animal or wildlife species.** All animal evidence for DIRA comes from engineered knockouts. There is no breed association and no VBO identifier to assign. DIRA has no veterinary relevance as a spontaneous disease.

### Comparative biology

The IL-1 system is conserved across mammals, and the Il1rn-/- mouse confirms that loss of IL-1Ra alone is sufficient to produce spontaneous sterile inflammatory arthritis, dermatitis and bone remodelling abnormality. The comparative pathology differs in important ways, set out in section 15.

### Transmission

Not applicable. DIRA is monogenic and has no zoonotic potential or cross-species transmission.

---

## 15. Model organisms

### Models available

| Model | Type | Source |
|---|---|---|
| Il1rn-/- (BALB/c background) | Germline knockout, develops spontaneous arthritis | MGI, IMSR |
| Il1rn-/- (DBA/1 background) | Germline knockout, resistant to spontaneous arthritis | MGI, IMSR |
| BALB.D1-1-/- congenic | Chromosome 1 QTL from DBA/1 on BALB/c Il1rn-/- background | [PMID: 25488730](https://pubmed.ncbi.nlm.nih.gov/25488730/) |
| Reciprocal DBA/1 congenic carrying the BALB/c chromosome 1 interval | Becomes susceptible to arthritis after 9 weeks | [PMID: 25488730](https://pubmed.ncbi.nlm.nih.gov/25488730/) |
| Rag2-/-Il1rn-/- | Double knockout, spontaneous colitis with high mortality | [PMID: 24770649](https://pubmed.ncbi.nlm.nih.gov/24770649/) |
| Il17a-/-Il1rn-/- | Double knockout, prolonged survival | [PMID: 24770649](https://pubmed.ncbi.nlm.nih.gov/24770649/) |
| Il25-/-Il1rn-/- | Double knockout, no phenotype change | [PMID: 28955793](https://pubmed.ncbi.nlm.nih.gov/28955793/) |
| S100a9-/-Il1rn-/- | Double knockout, no change in inflammation or joint pathology | [PMID: 34412663](https://pubmed.ncbi.nlm.nih.gov/34412663/) |
| Tlr4-/-Il1rn-/- | Double knockout, altered microbiota and reduced arthritis | [PMID: 28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/) |
| Germ-free Il1rn-/- | Environmental manipulation, attenuated arthritis | [PMID: 28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/) |

No zebrafish, Drosophila, C. elegans, organoid or iPSC model of DIRA has been reported. In vitro work uses patient peripheral blood mononuclear cells and transfected cell lines expressing mutant IL-1Ra.

### Phenotype recapitulation

| Feature | Human DIRA | Il1rn-/- mouse |
|---|---|---|
| Neutrophilic pustular skin disease | Present (100%) | Present |
| Sterile osteomyelitis / periostitis | Present (68%) | Partial |
| Bone mineral density change | Present | Present (direction depends on strain) |
| Arthritis | Partial (13.6% reported) | Present (spontaneous) |
| Neonatal onset | Present (12/12) | Absent (young adult onset) |
| Complete penetrance | Present | Absent (strain dependent) |
| Reversal by IL-1Ra replacement | Present (88%) | Present |
| Aortitis | Absent | Present (68% of IgG-treated KO) |
| Colitis | Absent | Partial (Rag2-/- background) |
| Autoantibodies (rheumatoid factor, anti-dsDNA) | Absent | Present |
| Microbiota-dependent disease | Absent / untested | Present |

Scoring present as 1, partial as 0.5 and absent as 0, and computing concordance as 1 minus the mean absolute difference, gives a **concordance index of 0.41** with 5 of 11 features shared. Human-only features are neonatal onset and complete penetrance. Mouse-only features are aortitis, colitis, autoantibodies and microbiota dependence.

### Model limitations

<i class="fa-solid fa-triangle-exclamation"></i> The mouse is a good model of the pathway and a weak model of the syndrome. It cannot reproduce neonatal pustulosis with rib periostitis, which is the human presenting picture. It adds four lesions that patients do not have. Its penetrance depends on strain background, so a null genotype alone is insufficient for disease in mice while it is sufficient in humans.

### Research applications

The mouse established that loss of IL-1Ra alone is sufficient for spontaneous inflammatory disease, identified RANKL-expressing osteoclastogenic Tregs as the link from IL-1 to bone erosion ([PMID: 34343136](https://pubmed.ncbi.nlm.nih.gov/34343136/)), placed IL-6 downstream of IL-1 in vascular and cardiac pathology ([PMID: 33064141](https://pubmed.ncbi.nlm.nih.gov/33064141/)), showed IL-17 dependence and a microbiota contribution ([PMID: 28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/)), excluded IL-25 ([PMID: 28955793](https://pubmed.ncbi.nlm.nih.gov/28955793/)) and S100A8/A9 ([PMID: 34412663](https://pubmed.ncbi.nlm.nih.gov/34412663/)) as contributors, and is the system in which AAV-delivered IL-1Ra gene therapy was shown to work ([PMID: 40931517](https://pubmed.ncbi.nlm.nih.gov/40931517/)).

<i class="fa-solid fa-lightbulb"></i> The strain dependence is the most useful part of the human-mouse discrepancy. It shows that an IL-1Ra-null genotype needs permissive modifiers to produce disease in mice, and it names a chromosome 1 interval with Ifi202b as a candidate. That is where to look for the modifiers that could explain why human patients sharing the same IL1RN allele range from neonatal death to presentation at 1 year.

### Resources

MGI (Il1rn MGI:96547), IMSR, IMPC, KOMP, EuMMCR, EMMA, MMRRC, RGD, Alliance of Genome Resources.

---

## Mechanistic model and interpretation

DIRA is the clearest therapeutic proof of its own mechanism in the autoinflammatory disease group. The disease is the absence of one secreted protein, and giving that protein back produces complete remission in 88% of patients. Every other element of the model follows from that single fact.

The upstream lesion is the IL1RN null genotype and the loss of control over IL-1R1 occupancy. The downstream effectors are NF-kB-driven transcription, IL-6, IL-17, RANKL and neutrophil chemokines. The branch point sits at receptor-proximal signalling, where the same unopposed signal produces two different lesions in two different cell types: epidermal pustules through keratinocytes and sterile osteomyelitis through osteoclasts. The IL-1α/IL-36α amplification loop that explains the skin branch is the weakest demonstrated link in the chain, because it rests on a psoriasiform mouse model and not on DIRA tissue.

| Element | Evidence strength | Source type |
|---|---|---|
| <i class="fa-solid fa-circle-check"></i> IL1RN null alleles abolish secreted IL-1Ra | Demonstrated | Human clinical plus in vitro |
| <i class="fa-solid fa-circle-check"></i> IL-1Ra blocks IL-1R1 at the domain 1/2 junction without recruiting IL-1RAcP | Demonstrated | Structural, in vitro |
| <i class="fa-solid fa-circle-check"></i> Patient cells are IL-1 hyperresponsive and overproduce cytokines | Demonstrated | Human clinical, ex vivo |
| <i class="fa-solid fa-circle-question"></i> IL-1α/IL-36α keratinocyte loop drives the skin lesion | Inferred for human | Model organism |
| <i class="fa-solid fa-circle-question"></i> RANKL+ Tregs drive osteoclastogenesis and bone erosion | Inferred for human | Model organism |
| <i class="fa-solid fa-circle-question"></i> IL-6 amplifies the systemic and vascular phase | Inferred for human | Model organism |
| <i class="fa-solid fa-circle-check"></i> IL-1Ra replacement reverses disease | Demonstrated | Human clinical plus model organism |
| <i class="fa-solid fa-scale-balanced"></i> IL-1α contributes, so IL-1β-only blockade is insufficient | Mixed | Human clinical case reports |

---

## Evidence base

| PMID | Role in this report | Evidence type |
|---|---|---|
| [19494218](https://pubmed.ncbi.nlm.nih.gov/19494218/) | Gene discovery, nine children from six families, non-secreted truncated protein, IL-1β hyperresponsiveness, founder effects, silent carriers, Puerto Rican allele frequency | Human clinical, in vitro |
| [19494219](https://pubmed.ncbi.nlm.nih.gov/19494219/) | Independent gene discovery, 175 kb 2q13 contiguous-gene deletion, cytokine overproduction with LPS, clinical feature list, anakinra response | Human clinical, in vitro |
| [38398338](https://pubmed.ncbi.nlm.nih.gov/38398338/) | Pooled 25 patients from 15 reports, 88% complete remission, mean Hb, ESR and CRP changes | Human clinical, secondary analysis |
| [40060136](https://pubmed.ncbi.nlm.nih.gov/40060136/) | Systematic review of 18 articles, symptom ranking, sex and age distribution. Challenges the patient-level fever frequency | Human clinical, systematic review |
| [22431714](https://pubmed.ncbi.nlm.nih.gov/22431714/) | Puerto Rican carrier frequency and targeted screening recommendation; pustulosis mimicking infantile pustular psoriasis | Human clinical |
| [28503715](https://pubmed.ncbi.nlm.nih.gov/28503715/) | Indian patient, 22.5 kb deletion found by SNP array, anakinra anaphylaxis and desensitisation | Human clinical |
| [38646532](https://pubmed.ncbi.nlm.nih.gov/38646532/) | Spanish compound heterozygotes, c.318+2T>G plus ~2.6 kb deletion, reduced mRNA, fatal outcome, demonstrates the copy-number-blind failure mode | Human clinical, molecular |
| [22127713](https://pubmed.ncbi.nlm.nih.gov/22127713/) | Two Brazilian patients, p.Asp72_Ile76del founder allele, mutant protein with no receptor affinity, partial corticosteroid response | Human clinical, in vitro |
| [32819369](https://pubmed.ncbi.nlm.nih.gov/32819369/) | Canakinumab flare and control by IL-1 receptor antagonism; confirms the Brazilian allele in all Brazilian patients | Human clinical |
| [21792839](https://pubmed.ncbi.nlm.nih.gov/21792839/) | First compound heterozygote, E77X plus c.140delC, failed antimicrobials, anakinra response | Human clinical |
| [26100510](https://pubmed.ncbi.nlm.nih.gov/26100510/) | Late-onset Turkish patient, p.Arg26Ter, skin histology, canakinumab response | Human clinical |
| [31467740](https://pubmed.ncbi.nlm.nih.gov/31467740/) | Late-onset DIRA with nail psoriasis, adalimumab response after canakinumab failure, mortality statement | Human clinical |
| [30968643](https://pubmed.ncbi.nlm.nih.gov/30968643/) | Turkish patient, p.Thr133Profs*118, diagnostic delay, anakinra improvement | Human clinical |
| [32185578](https://pubmed.ncbi.nlm.nih.gov/32185578/) | Hypomorphic allele through translation reinitiation at the most upstream premature stop codon | Molecular |
| [21789664](https://pubmed.ncbi.nlm.nih.gov/21789664/) | Radiological signature: multifocal osteitis of ribs and long bones, heterotopic ossification, periarticular swelling | Human clinical, imaging |
| [35623638](https://pubmed.ncbi.nlm.nih.gov/35623638/) and [35621220](https://pubmed.ncbi.nlm.nih.gov/35621220/) | 2021 EULAR/ACR points to consider, 5 overarching principles, 14 diagnostic, 10 therapeutic, 9 monitoring statements; untreated poor prognosis | Clinical guideline |
| [38376736](https://pubmed.ncbi.nlm.nih.gov/38376736/) | Practical implementation of the EULAR/ACR recommendations for CAPS, TRAPS, MKD and DIRA | Clinical review |
| [10903327](https://pubmed.ncbi.nlm.nih.gov/10903327/) | X-ray structure locating the IL-1Ra binding site at the IL-1R1 domain 1/2 junction | Structural |
| [20802483](https://pubmed.ncbi.nlm.nih.gov/20802483/) | Structure of IL-1β with its receptors; two IL-1Ra loops determine antagonism | Structural |
| [26203636](https://pubmed.ncbi.nlm.nih.gov/26203636/) | IL-1α/IL-36α feedback loop in psoriasis-like skin inflammation | Model organism |
| [34343136](https://pubmed.ncbi.nlm.nih.gov/34343136/) | RANKL-expressing osteoclastogenic Tregs accelerate bone erosion | Model organism |
| [33064141](https://pubmed.ncbi.nlm.nih.gov/33064141/) | IL-6 receptor blockade cuts aortitis from 68% to 21% in Il1rn-/- mice | Model organism |
| [39191800](https://pubmed.ncbi.nlm.nih.gov/39191800/) | Background-dependent, opposite-direction bone mineral density effects of Il1rn loss | Model organism |
| [40931517](https://pubmed.ncbi.nlm.nih.gov/40931517/) | AAV-delivered inflammation-inducible secreted IL-1Ra reverses murine disease in one dose | Model organism |
| [25488730](https://pubmed.ncbi.nlm.nih.gov/25488730/) and [27480124](https://pubmed.ncbi.nlm.nih.gov/27480124/) | Chromosome 1 QTL controlling susceptibility; Ifi202b candidate; splenic expression profiling | Model organism |
| [28645307](https://pubmed.ncbi.nlm.nih.gov/28645307/) | Microbiota dependence, IL-17 and TLR4 requirement, germ-free attenuation | Model organism |
| [28955793](https://pubmed.ncbi.nlm.nih.gov/28955793/) | Negative result: IL-25 deletion does not change arthritis in Il1rn-/- mice | Model organism |
| [34412663](https://pubmed.ncbi.nlm.nih.gov/34412663/) | Negative result: S100A8/A9 deficiency does not change inflammation or joint pathology | Model organism |
| [24770649](https://pubmed.ncbi.nlm.nih.gov/24770649/) | Rag2-/-Il1rn-/- colitis driven by ILC3-derived IL-17, prolonged survival on IL-17A deletion | Model organism |
| [25220583](https://pubmed.ncbi.nlm.nih.gov/25220583/) | Schistosoma infection partially reduces arthritis but raises rheumatoid factor and anti-dsDNA IgG | Model organism |
| [37865862](https://pubmed.ncbi.nlm.nih.gov/37865862/) | Majeed syndrome as the principal monogenic differential, distinguished by chronic anaemia | Human clinical |
| [30031498](https://pubmed.ncbi.nlm.nih.gov/30031498/) | MRI as gold standard for monitoring sterile bone inflammation | Clinical review |
| [22032624](https://pubmed.ncbi.nlm.nih.gov/22032624/) | IL1RN screening of 60 CRMO patients found no biallelic alleles, separating CRMO from DIRA | Human clinical |
| [42264383](https://pubmed.ncbi.nlm.nih.gov/42264383/) | IL-1 blockade efficacy ranking across dermatological conditions, DIRA in the high-efficacy group | Clinical review |
| [41424853](https://pubmed.ncbi.nlm.nih.gov/41424853/) | Engineered IL-1Ra variants, E127Q most effective, 25-53% cytokine suppression | In vitro, computational, model organism |
| [39152100](https://pubmed.ncbi.nlm.nih.gov/39152100/) | De novo designed miniprotein IL-1R1 antagonists with picomolar to low-nanomolar affinity | Computational, in vitro |
| [37927888](https://pubmed.ncbi.nlm.nih.gov/37927888/) | GPT-4 matches an internist at separating DIRA from FMF on clinical vignettes | Computational |

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No DIRA patient omics data exist.** There is no transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset from DIRA skin, bone or blood in GEO, ArrayExpress, PRIDE, MetaboLights or the Human Cell Atlas. The skin and bone branches of the causal chain rest on mouse and in vitro evidence and not on direct observation in patients. This is the single largest gap.

**Patient-level frequencies come from hand curation of abstracts, not from a registry.** A feature not mentioned in a report was scored absent, so every frequency reported here is a lower bound. With N = 22 the confidence intervals are wide: the 68.2% osteomyelitis figure spans 47.3-83.6%.

**The fever discrepancy is unresolved by direct data.** Patient-level curation gives 13.6% and the systematic review ranks fever first. The explanation offered here, that DIRA neonates are often afebrile despite extreme acute phase responses, is an inference from the clinical picture and not a measured comparison.

**The reported male excess is probably ascertainment noise.** For an autosomal recessive disease a true sex ratio difference is unexpected, and case counts in the low tens cannot distinguish a real effect from chance.

**Penetrance is called complete on absence of evidence.** No asymptomatic IL1RN-null homozygote has been reported, but no population has been screened for null homozygotes, so a mild or subclinical end of the spectrum cannot be excluded.

**No quality of life instrument has ever been administered in DIRA**, so the functional impact statements in section 3 are inference from reported outcomes.

**No formal survival analysis exists.** The 9.1% infant mortality figure comes from published case reports, which over-represent both the most severe and the most instructive patients.

**No modifier gene has been mapped in humans**, and the chromosome 1 QTL evidence comes entirely from inbred mouse strains, which do not transfer directly.

**No registered clinical trial has enrolled DIRA patients**, so all treatment evidence is observational.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Profile DIRA skin and bone directly.** Single-cell RNA sequencing or spatial transcriptomics of a DIRA skin biopsy, compared with generalised pustular psoriasis and DITRA, would test whether the IL-1α/IL-36α loop operates in patient epidermis. That is the one inferred step in the causal chain with a feasible human test, and a single archived biopsy from a Puerto Rican patient with the contiguous-gene deletion, which removes IL36RN as well, would be the most informative sample.

<i class="fa-solid fa-dna"></i> **Audit diagnostic pipelines for copy-number blindness at IL1RN.** Re-analyse existing exome and panel data from patients with unexplained neonatal pustulosis or sterile osteomyelitis using read-depth CNV calling across chr2:113.0-113.2 Mb. The 27.3% deletion fraction predicts that undiagnosed patients exist in sequenced cohorts where the report said "no pathogenic variant in IL1RN".

<i class="fa-solid fa-vial"></i> **Measure serum IL-1Ra as a confirmatory assay.** An absent or very low serum IL-1Ra in an untreated neonate with the clinical picture would confirm the diagnosis in hours rather than weeks, which matters because the critical period is the first weeks of life. Standardising such an assay against healthy neonatal reference ranges is a tractable project.

<i class="fa-solid fa-chart-line"></i> **Test time to anakinra as a quantitative prognostic variable.** Collect, across all published and unpublished patients, days from birth to first anakinra dose against presence of cervical vertebral fusion, heterotopic ossification and pulmonary fibrosis at last follow-up. The hypothesis is that permanent structural damage scales with untreated duration. This needs an international registry and is the most useful observational study available.

<i class="fa-solid fa-magnifying-glass"></i> **Re-estimate the Puerto Rican carrier frequency on a modern sample.** The 1.3% figure comes from 119 geographically matched controls in 2009. A larger regional sample would set a defensible threshold for whether to add the 175 kb deletion to newborn screening there, where the predicted affected birth rate is 1 in 5,917.

<i class="fa-solid fa-pills"></i> **Resolve the canakinumab question.** Published outcomes with IL-1β-only blockade are split: effective in two late-onset patients, flare-inducing in one. A structured comparison of genotype (contiguous-gene deletion versus intragenic null versus hypomorphic) against response to IL-1β-only blockade would test whether IL-1α dependence varies with how much IL-36 regulation is also lost.

<i class="fa-solid fa-microscope"></i> **Advance IL-1Ra gene therapy toward a human protocol.** The murine result is a single systemic dose producing near-complete reversal ([PMID: 40931517](https://pubmed.ncbi.nlm.nih.gov/40931517/)). The step needed is dose-ranging and durability data in a large-animal or humanised system, together with an immunogenicity plan for patients who have never been exposed to endogenous IL-1Ra protein and are therefore at risk of anti-transgene immunity, the same reason anaphylaxis to anakinra occurs.

<i class="fa-solid fa-brain"></i> **Look for human modifiers at the mouse chromosome 1 QTL syntenic region.** Ifi202b has no direct human orthologue, but the human syntenic interval at 1q contains the IFI16/AIM2 interferon-inducible cluster. Genotyping that region in the handful of patients who share an identical IL1RN allele but differ in age of onset is a small, cheap test of a specific hypothesis.


## Artifacts

- [OpenScientist final report](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Deficiency_of_the_Interleukin-1_Receptor_Antagonist-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 44 |
| On topic | 20 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:28955793` (8 mentions) - Identifier did not resolve to a record
- `PMID:36028805` (3 mentions) - Identifier did not resolve to a record
- `PMID:30968643` (4 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 80 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 4 |
| Unverifiable | 4 |
| Terms whose name was checked | 34 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013021` (2 mentions) - the report calls it "MONDO"; MONDO calls it **sterile multifocal osteomyelitis with periostitis and pustulosis**
- `DOID:0061225` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **interleukin-1 receptor antagonist deficiency**
- `HP:0003811` (2 mentions) - the report calls it "Death in infancy"; HP calls it **Neonatal death**
- `HP:0002797` (3 mentions) - the report calls it "Lytic bone lesions or osteopenia", "Osteolysis"; HP calls it **Osteolysis**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0051092` (obsolete positive regulation of NF-kappaB transcription factor activity) (2 mentions)
- `GO:0005615` (obsolete extracellular space) (2 mentions) - replaced by `GO:0005576`
- `CL:0000215` (obsolete barrier cell) (2 mentions)
- `NCIT:C15282` (Oriental Medicine) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0200039` (3 mentions) - the report calls it "Pustulosis", "Pustule"; HP calls it **Pustule**, and lists "Pustules" among its other names
- `HP:0002754` (3 mentions) - the report calls it "Sterile multifocal osteomyelitis", "Osteomyelitis"; HP calls it **Osteomyelitis**
- `HP:0001369` (2 mentions) - the report calls it "Arthritis or arthralgia"; HP calls it **Arthritis**
- `HP:0002098` (2 mentions) - the report calls it "Respiratory involvement"; HP calls it **Respiratory distress**
- `UBERON:0001003` (2 mentions) - the report calls it "Epidermis"; UBERON calls it **skin epidermis**, and lists "epidermis" among its other names
- `UBERON:0002097` (1 mention) - the report calls it "Skin"; UBERON calls it **skin of body**, and lists "skin" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0200039` - called "Pustulosis", "Pustule"
- `HP:0002754` - called "Sterile multifocal osteomyelitis", "Osteomyelitis"
- `HP:0002797` - called "Lytic bone lesions or osteopenia", "Osteolysis"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.