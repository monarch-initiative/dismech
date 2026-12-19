---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-15T22:34:02.336320'
end_time: '2026-12-15T23:17:48.274585'
duration_seconds: 2625.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dominant-Negative STAT5B Deficiency
  mondo_id: MONDO:0100219
  category: Mendelian
  causal_genes: STAT5B
  omim_id: OMIM:618985
  synonyms: growth hormone insensitivity with immune dysregulation 2, autosomal dominant;
    GHISID2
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
provider_job_id: 58ba4f9e-93c6-414e-8ee5-9bbc92609ce3
provider_job_url: https://www.openscientist.io/job/58ba4f9e-93c6-414e-8ee5-9bbc92609ce3
run_metadata:
  job_id: 58ba4f9e-93c6-414e-8ee5-9bbc92609ce3
citation_count: 22
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 26
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 87
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 57
  labels_matching: 56
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0100211
    reported_labels:
    - GHISID1
    - Recessive STAT5B deficiency
    ontology_label: growth hormone insensitivity with immune dysregulation 1, autosomal
      recessive
  not_configured: 18
  not_configured_terms:
  - NCBIGene:6777
  - OMIM:618985
  - OMIM:245590
  - MGI:103035
  - DOID:0080837
  - GARD:0018312
  - MEDGEN:1723138
  - UMLS:C5436546
  - Orphanet:220465
  - MESH:C537871
  - SCTID:724179008
  - ORPHA:220465
  - NCBIGene:20851
  - NCBIGene:25126
  - NCBIGene:369197
  - NCBIGene:445474
  - NCBIGene:282376
  - NCBIGene:490969
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dominant-Negative STAT5B Deficiency
- **MONDO ID:** MONDO:0100219 (if available)
- **Causal gene(s):** STAT5B
- **OMIM:** OMIM:618985
- **Synonyms:** growth hormone insensitivity with immune dysregulation 2, autosomal dominant; GHISID2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dominant-Negative STAT5B Deficiency** covering all of the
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

# Dominant-negative STAT5B deficiency (GHISID2, MONDO:0100219)

A disease knowledge-base report. Compiled 2026-12-15 from ClinVar (639 STAT5B records),
gnomAD v4, HPO (phenotype.hpoa, 289,954 annotation rows), MONDO, Orphanet, UniProt,
Reactome, NCBI Gene, NCBI GTR, MGI via the Alliance of Genome Resources,
ClinicalTrials.gov and PubMed (81 papers reviewed). All database figures were retrieved
programmatically on that date.

---

## Summary

Dominant-negative STAT5B deficiency is caused by heterozygous missense variants in
**STAT5B**, HGNC:11367 (STAT5B), NCBIGene:6777, 17q21.2, UniProt P51692, the transcription
factor that carries the growth hormone signal from the GH receptor to the *IGF1* promoter in
hepatocytes. The disease is MONDO:0100219 (growth hormone insensitivity syndrome with immune
dysregulation 2, autosomal dominant), OMIM:618985, abbreviated GHISID2. It is the dominant
counterpart of the older and more severe recessive disease MONDO:0100211 (growth hormone
insensitivity with immune dysregulation 1, autosomal recessive), OMIM:245590.

The two diseases are easy to confuse and must be kept apart. The recessive disease comes from
biallelic truncating or inactivating variants and presents with severe short stature plus
lymphocytic interstitial pneumonia that can be fatal. The dominant disease comes from a single
missense allele whose protein product is still made, still phosphorylated on Tyr699, and still
able to enter a dimer with the wild-type protein, which it then disables. Its patients have
growth failure, eczema and raised IgE, and the lung is spared. Klammt et al. 2018
([PMID: 29844444](https://pubmed.ncbi.nlm.nih.gov/29844444/)) is the defining cohort and the
source of every HPO annotation attached to OMIM:618985: "Here we report dominant-negative,
inactivating STAT5B germline mutations in patients with growth failure, eczema, and elevated
IgE but without severe immune and pulmonary problems."

Five results carry the report. Variant class predicts inheritance mode: all four curated
dominant alleles are missense, while the recessive pathogenic set is dominated by 21 nonsense
or frameshift alleles, because dominant negativity requires an intact dimerization surface.
The two diseases share no HPO term. The dual phenotype follows from pathway membership, since
STAT5B sits in 21 Reactome pathways of which 1 is the growth hormone axis and 7 are lymphoid
cytokine pathways, which makes STAT5B deficiency a growth hormone insensitivity syndrome and a
Tregopathy at the same time. The dominant alleles are absent from gnomAD v4 and the gene is
strongly constrained (pLI = 1.00, LoF o/e = 0.195, missense z = 5.95). Recombinant IGF-1
(NCIT:C2262 (Mecasermin)) is the mechanistically correct therapy because it enters the axis
below the blocked transcriptional step, while recombinant growth hormone (NCIT:C837
(Somatropin)) acts above it.

---

## Key findings

### <i class="fa-solid fa-dna"></i> F1. Variant class predicts inheritance mode in STAT5B

A systematic ClinVar query (NCBI eutils, `STAT5B[gene]`, 639 records) returned 33 Pathogenic,
8 Likely pathogenic, 301 VUS, 248 Likely benign, 13 Benign/Likely benign, 12 Benign and 13
conflicting records. Molecular consequence across all records: 280 missense, 188 synonymous,
120 intronic, 15 nonsense, 10 frameshift, 7 splice acceptor, 4 splice donor. Condition
assignment is lopsided: 525 records are tagged to the recessive disease and 21 to the dominant
disease.

Only three alleles carry a P/LP classification under the autosomal dominant condition, and all
three are missense: NM_012448.4:c.530A>C p.(Gln177Pro) Pathogenic, c.1421A>G p.(Gln474Arg)
Pathogenic, and c.1896G>T p.(Lys632Asn) Likely pathogenic. All three are absent from gnomAD v4
in both exomes and genomes (AF = 0), which supports ACMG criterion PM2. The P/LP set under the
recessive condition is dominated by truncating alleles: 21 nonsense or frameshift, including
p.Gln6Ter, p.Arg152Ter, p.Gln368fs, p.Trp631Ter and p.Gln636Ter, plus splice-site changes.

This split is mechanistically necessary. Dominant negativity requires a stable protein that can
still enter a dimer with wild type. Truncation removes the dimerization surfaces, so a
truncating allele is simply null and the disease reverts to recessive. The three dominant
alleles map to three different functional modules: Gln177 in the coiled-coil region that
carries nuclear import determinants, Gln474 in the DNA-binding region, Lys632 in the SH2 domain
(UniProt annotates SH2 at residues 589-686).

{{figure:plot_2.png|caption=ClinVar pathogenic and likely pathogenic STAT5B variants on the protein domain track. Dominant GHISID2 alleles and recessive GHISID1 alleles are plotted separately. Every dominant allele is missense; the recessive set is dominated by nonsense and frameshift changes.}}

gnomAD v4 constraint for ENSG00000173757 gives observed 21 against expected 107.8
loss-of-function variants, o/e = 0.195 (90% CI 0.138-0.280), pLI = 1.00, LoF z = 7.09; missense
observed 565 against expected 1008, o/e = 0.56, z = 5.95. STAT5B tolerates both loss of function
and missense change poorly.

{{figure:plot_1.png|caption=gnomAD v4 constraint for STAT5B: 21 observed loss-of-function variants against 107.8 expected, o/e 0.195, pLI 1.00. The gene is strongly depleted of loss-of-function variation in the general population.}}

<i class="fa-solid fa-triangle-exclamation"></i> One tension to record rather than resolve:
pLI = 1.00 implies selection against heterozygous loss of function, yet obligate heterozygous
parents in recessive families are clinically well. The likely resolution is a subclinical height
effect visible only in aggregate, by analogy with *IGFALS*, where Wit et al. 2012
([PMID: 23182818](https://pubmed.ncbi.nlm.nih.gov/23182818/)) report that "a heterozygous
IGFALS mutation decreases height by 1 SD". This has not been measured for STAT5B.

### <i class="fa-solid fa-chart-column"></i> F2. The dominant and recessive diseases share no HPO term

The full phenotype.hpoa file contains 12 annotations for OMIM:618985, all sourced to
[PMID: 29844444](https://pubmed.ncbi.nlm.nih.gov/29844444/), and 9 for OMIM:245590. The two sets
share no term except by ancestry (HP:0004322 (Short stature) against HP:0003510 (Severe short
stature)).

| HPO term | GHISID2 frequency | Type | Onset | Course |
|---|---|---|---|---|
| HP:0003212 (Increased circulating IgE concentration) | 8/9 | laboratory | childhood | stable or rising |
| HP:0004322 (Short stature) | 6/9 | physical sign | from infancy | progressive untreated |
| HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) | 4/9 | laboratory | from infancy | stable |
| HP:0000252 (Microcephaly) | 3/9 | physical sign | postnatal | provisional |
| HP:0000964 (Eczematoid dermatitis) | 2/3 | clinical sign | infancy or early childhood | fluctuating |
| HP:0002719 (Recurrent infections) | 1/3 | clinical sign | childhood | episodic |
| HP:0100646 (Thyroiditis) | 1/9 | clinical sign | childhood to adolescence | progressive |
| HP:0002608 (Celiac disease) | 1/9 | clinical sign | childhood | chronic |
| HP:0002750 (Delayed skeletal maturation) | not stated | imaging | childhood | chronic |
| HP:0008897 (Postnatal growth retardation) | not stated | physical sign | postnatal | progressive |
| HP:0000823 (Delayed puberty) | not stated | clinical sign | adolescence | resolves |
| HP:0000006 (Autosomal dominant inheritance) | - | inheritance | - | - |

The recessive annotation set is: HP:0003510 (Severe short stature), HP:0006527 (Lymphocytic
interstitial pneumonia) with onset HP:0011463 (Childhood onset), HP:0002098 (Respiratory
distress), HP:0001508 (Failure to thrive) with onset HP:0003593 (Infantile onset), HP:0000824
(Decreased response to growth hormone stimulation test), HP:0011220 (Prominent forehead),
HP:0011120 (Concave nasal ridge), HP:0001620 (Abnormally high-pitched voice), HP:0000007
(Autosomal recessive inheritance).

No pulmonary term is annotated to the dominant disease. That is the single most useful
discriminator at the bedside. The HPO curation encodes a gene-dosage gradient: one mutant allele
acting dominant-negatively leaves enough residual STAT5B output to spare the lung and keep
growth failure moderate, so the most frequent feature is a laboratory abnormality (IgE raised in
8 of 9). Two null alleles remove STAT5B output and add the life-limiting pulmonary arm. The
microcephaly annotation at 3/9 is unexpected in a disease of postnatal growth, rests on one
cohort, and head circumference tracks height SDS in severe GH insensitivity, so treat it as
provisional.

{{figure:plot_3.png|caption=HPO annotation frequencies for GHISID2 (OMIM:618985). All 12 annotations derive from a single cohort of 9 patients, PMID 29844444, so every denominator is 3 or 9.}}

### <i class="fa-solid fa-flask"></i> F3. A zebrafish co-injection assay separates a poison allele from a dead one

Landi et al. 2023 ([PMID: 37162340](https://pubmed.ncbi.nlm.nih.gov/37162340/)) overexpressed
human STAT5B mRNA, wild type or carrying p.Ala630Pro (SH2), p.Gln474Arg (DNA-binding) or
p.Lys632Asn (SH2), in NCBITaxon:7955 (Danio rerio) embryos. The discriminating test is
co-injection with wild-type mRNA: "Although co-injection of WT and p.Gln474Arg and WT and
p.Lys632Asn STAT5B mRNA in zebrafish embryos partially or fully rescues the length and the
developmental malformations in zebrafish embryos, co-injection of WT and p.Ala630Pro STAT5B
mRNA leads to a greater number of embryos with developmental malformations and a reduction in
body length of these embryos."

The assay logic is the mechanism made visible. A mutant that poisons wild type stays in the
dimer pool, so adding wild type does not dilute the defect and can worsen it. A mutant that is
simply inactive is diluted out and the phenotype is rescued. On this evidence p.Ala630Pro is the
strongest dominant negative of the three, even though it is curated as a recessive allele
because it was found homozygous.

The shared property across these alleles is that phosphorylation is intact while the step after
phosphorylation fails. Klammt et al. 2018: "These STAT5B missense mutants are robustly tyrosine
phosphorylated upon stimulation, but are unable to nuclear localize, or fail to bind canonical
STAT5B DNA response elements. Importantly, each variant retains the ability to dimerize with
wild-type STAT5B, disrupting the normal transcriptional functions of wild-type STAT5B." The
recessive SH2 allele p.Phe646Ser behaves the same way at the protein level
([PMID: 22419735](https://pubmed.ncbi.nlm.nih.gov/22419735/)): "The phosphorylated p.Phe646Ser,
however, could not drive transcription."

<i class="fa-solid fa-circle-xmark"></i> This rules out phospho-STAT5 as a functional readout
for this disease. A phosphorylation assay will look normal in a patient who has the disease.

### <i class="fa-solid fa-database"></i> F4. One transcription factor, 21 pathways: why a growth gene gives an immune disease

Reactome maps UniProt P51692 to 21 human pathways.

| Group | n | Pathways |
|---|---|---|
| Growth hormone axis | 1 | R-HSA-982772 Growth hormone receptor signaling |
| Lymphoid cytokine | 7 | R-HSA-9020558 (IL-2), R-HSA-1266695 (IL-7), R-HSA-8983432 (IL-15), R-HSA-9020958 (IL-21), R-HSA-8985947 (IL-9), R-HSA-8854691 (IL-20 family), R-HSA-9976102 (Th2 differentiation) |
| Myeloid and erythroid | 5 | R-HSA-512988 (IL-3/IL-5/GM-CSF), R-HSA-9027283 (EPO activates STAT5), R-HSA-9674555 and R-HSA-9705462 (CSF3/G-CSF), R-HSA-1433557 (SCF-KIT) |
| Other hormones | 2 | R-HSA-1170546 (prolactin), R-HSA-2586552 (leptin) |
| Oncogenic kinase fusions | 4 | R-HSA-1839117, R-HSA-9670439, R-HSA-9702518, R-HSA-9703465 |
| Core | 2 | R-HSA-9645135 STAT5 Activation, R-HSA-186763 Downstream signal transduction |

{{figure:plot_5.png|caption=STAT5B Reactome pathway membership by ligand class. One pathway is the growth hormone axis; seven are lymphoid cytokine pathways. The same lesion is read out through two receptor families.}}

Consonni et al. 2021 ([PMID: 34277517](https://pubmed.ncbi.nlm.nih.gov/34277517/)) states the
immune half: "CD25, Signal transducer and activator of transcription 5B (STAT5B) and Forkhead
box P3 (FOXP3) are critical mediators of Interleukin-2 (IL-2) signaling pathway in regulatory T
cells (Tregs). CD25 (i.e., IL-2 Receptor α) binds with high affinity to IL-2, activating
STAT5B-mediated signaling that eventually results in transcription of FOXP3, a master regulator
of Treg function." Hwa et al. 2021
([PMID: 33029712](https://pubmed.ncbi.nlm.nih.gov/33029712/)) states the growth half: "Mutations
in IGF1 and signaling component STAT5B disrupt IGF-I production, while defects in IGFALS and
PAPPA2, disrupt transport and release of circulating IGF-I, respectively, affecting
bioavailability of the growth-promoting IGF-I." Cepika et al. 2018
([PMID: 30527062](https://pubmed.ncbi.nlm.nih.gov/30527062/)) places the disease among the
Tregopathies: "Multiorgan autoimmunity is a dominant symptom when genetic mutations lead to
defects in molecules essential for the development, survival, and/or function of regulatory T
(Treg) cells."

The mouse annotation spread matches the pathway spread. MGI:103035 via the Alliance of Genome
Resources carries 89 distinct phenotype annotations: growth and body size 10, immune and
lymphoid 15, liver and metabolic 10, reproductive and mammary 7, haematopoietic 6, skeletal 0,
other 41.

{{figure:plot_4.png|caption=Mouse Stat5b phenotype annotations (MGI:103035, 89 distinct terms) grouped by organ system. Growth, immune, liver, mammary and erythroid systems are all represented; skeletal annotations are absent.}}

<i class="fa-solid fa-lightbulb"></i> The mouse annotations predict human arms that have never
been looked for systematically in dominant-negative patients: anaemia, impaired glucose
tolerance with raised insulin, and lactation failure in affected women. The absence of skeletal
annotations in the mouse, set against human HP:0002750 (Delayed skeletal maturation), suggests
the bone phenotype is secondary to low IGF-1 and not a direct growth-plate action of STAT5B.
That is an inference.

### <i class="fa-solid fa-scale-balanced"></i> F5. The registries disagree, and the dominant form has no code of its own

MONDO:0100219 carries five cross-references: DOID:0080837, GARD:0018312, MEDGEN:1723138,
OMIM:618985, UMLS:C5436546. It has no Orphanet, no MeSH and no SNOMED CT mapping. The recessive
sibling MONDO:0100211 carries nine, including Orphanet:220465, MESH:C537871, SCTID:724179008.
Orphanet ORPHA:220465 "Laron syndrome with immunodeficiency" maps as broader than both
OMIM:245590 and OMIM:618985, so one Orphanet code covers both diseases. ICD-10 D82.2 and ICD-11
5A61.0 are both annotated "ORPHAcode is narrower than the targeted code". Point prevalence class
is "<1 / 1 000 000" worldwide (ORPHANET, validated), with a count of 10 cases/families
worldwide (EXPERT, validated).

That count is of the same order as the 9 patients in the single defining cohort, so the registry
number is a literature tally more than an epidemiological estimate. The practical consequence is
that EHR-derived and claims-derived case finding cannot separate dominant from recessive STAT5B
disease.

UniProt and ClinVar also disagree on the allele list. UniProt P51692 curates p.Gln177Pro
("exhibits strong growth hormone-induced phosphorylation, but no subsequent nuclear
localization"), p.Gln474Arg and p.Ala478Val (both "loss of DNA-binding ability") as GHISID2, and
p.Ala630Pro and p.Phe646Ser as GHISID1. ClinVar lists p.Gln177Pro, p.Gln474Arg and p.Lys632Asn
under the dominant condition but not p.Ala478Val. The union is four dominant alleles at four
positions. NCBI GTR lists 95 registered tests containing STAT5B, of which only 3 name the
recessive disease and 2 name the dominant disease as an indication.

### <i class="fa-solid fa-pills"></i> F6. rhIGF-1 is the right drug, on case-series evidence only

Muthuvel et al. 2024 ([PMID: 37586336](https://pubmed.ncbi.nlm.nih.gov/37586336/)) treated three
siblings homozygous for STAT5B p.Trp631Ter with rhIGF-1 titrated from 40 to 110-120
micrograms/kg twice daily subcutaneously.

| Patient | Baseline height SDS | Baseline IGF-I (ng/mL) | Baseline IGFBP-3 (ng/mL) | Pre-treatment HV (cm/yr) | HV years 1-3 (cm/yr) | HV at last visit (cm/yr) |
|---|---|---|---|---|---|---|
| P1 | -6.5 | 14.7 | 796 | 3.0 | 5.2-6.0 | 4.7 |
| P2 | -4.9 | 14.1 | 603 | 3.0 | 4.8-7.1 | 3.8 |
| P3 | -5.3 | 10.8 | 475 | 5.2 | 5.5-7.4 | 4.3 |

Cumulative height SDS change was +2.21 in P1 and +0.93 in P2 over 6 years, and -0.62 in P3 over
5 years, where dose escalation was limited by lipohypertrophy and hypoglycaemia. The response
peaks in the first years and then falls back toward baseline.

In the comparable GHR 6-psi pseudoexon cohort
([PMID: 29500309](https://pubmed.ncbi.nlm.nih.gov/29500309/), n = 15, mean dose 114
micrograms/kg twice daily, mean 5.3 years): "Mean baseline height velocity of 4.7 ± 1.1 cm/year
increased to 7.4 ± 1.8 cm/year (P = 0.001) during year 1 of therapy." Year-3 height SDS improved
from -4.3 ± 0.8 to -3.2 ± 1.0 (p = 0.03), and mean cumulative height SDS gain after 5 years was
1.4 ± 0.9.

<i class="fa-solid fa-circle-xmark"></i> The IGF1 generation test fails as a diagnostic gate.
Coutant et al. 2012 ([PMID: 22048966](https://pubmed.ncbi.nlm.nih.gov/22048966/)) surveyed 112
paediatric endocrinologists in 30 countries, found more than 10 protocols in use and sensitivity
of 77-91% in molecularly proven GH insensitivity: "Given the limitations of the IGFGT in the
most severe cases of GHI syndrome (GHIS), the ability of the IGFGT to detect less severe GHIS is
doubtful. In a pragmatic approach, the IGFGT may not be useful for the diagnosis of GHIS."

ClinicalTrials.gov returns no study that enrols by STAT5B genotype. A query on "STAT5B" returns
8 studies, none with STAT5B deficiency as an enrolment condition. Three studies address rhIGF-1
in GH insensitivity: NCT00571727 (completed), NCT00572156 (terminated), NCT00747604
(terminated). The only open study a patient could enter is NCT00903110, the Increlex global
safety registry, which monitors rather than tests.

---

## Mechanistic model

### The causal chain

1. A heterozygous missense variant arises in **STAT5B** (p.Gln177Pro, p.Gln474Arg, p.Ala478Val
   or p.Lys632Asn), which **leads to** a full-length, stably expressed mutant protein instead of
   a null allele. *Demonstrated in vitro: the mutants are detectable and expressed in
   reconstitution studies (PMID 29844444).*
2. Growth hormone or an IL-2-family cytokine binds its receptor and activates JAK2, which
   **results in** phosphorylation of Tyr699 on both wild-type and mutant STAT5B, GO:0018108
   (peptidyl-tyrosine phosphorylation). *Demonstrated: the mutants are "robustly tyrosine
   phosphorylated upon stimulation".*
3. The phosphorylated mutant **leads to** formation of mutant-wild-type heterodimers through the
   SH2-phosphotyrosine interaction, GO:0046983 (protein dimerization activity), because "each
   variant retains the ability to dimerize with wild-type STAT5B". On random pairing a
   heterozygote has only 25% pure wild-type dimers, so one allele **results in** loss of roughly
   75% of functional dimers. *The 75% figure is an inference from binomial pairing, not a
   measurement.*
4. **The mechanism branches by which module the allele hits.**
   - 4a. Coiled-coil allele (p.Gln177Pro): the dimer **fails** to enter the nucleus, GO:0006606
     (protein import into nucleus), and is retained in GO:0005829 (cytosol). UniProt records
     "strong growth hormone-induced phosphorylation, but no subsequent nuclear localization".
     *Demonstrated.*
   - 4b. DNA-binding allele (p.Gln474Arg, p.Ala478Val): the dimer reaches GO:0005634 (nucleus)
     but **fails** to bind GAS response elements, GO:0003700 (DNA-binding transcription factor
     activity). UniProt records "loss of DNA-binding ability". *Demonstrated.*
   - 4c. SH2 allele (p.Lys632Asn): the block is not separately resolved. By analogy with the
     recessive SH2 allele p.Phe646Ser, which is phosphorylated yet "could not drive
     transcription", the failure is at or after DNA binding. *Inferred.*
5. Either branch **results in** reduced STAT5B-driven transcription at target promoters,
   GO:0045944 (positive regulation of transcription by RNA polymerase II).
6. **The consequence branches again, by receptor.**
   - 6a. **Growth branch.** Reduced output at R-HSA-982772, GO:0060397 (growth hormone receptor
     signaling pathway via JAK-STAT), in CL:0000182 (hepatocyte) in UBERON:0002107 (liver),
     **leads to** reduced transcription of *IGF1*, *IGFBP3* and *IGFALS*, which **results in**
     HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) and reduced
     longitudinal growth at UBERON:0002516 (epiphyseal plate), giving HP:0004322 (Short stature)
     and HP:0002750 (Delayed skeletal maturation). *Demonstrated in patients and in Stat5b-null
     mice; the growth-plate step is inferred from IGF-1 biology.*
   - 6b. **Regulatory T cell branch.** Reduced output at R-HSA-9020558 (IL-2 signaling) **leads
     to** reduced *FOXP3* transcription and reduced CL:0000815 (regulatory T cell) output,
     GO:0045066 (regulatory T cell differentiation), which **results in** loss of peripheral
     tolerance: HP:0100646 (Thyroiditis) 1/9, HP:0002608 (Celiac disease) 1/9. *Demonstrated in
     the recessive disease (PMID 33090292); inferred for the dominant disease.*
   - 6c. **Atopy branch.** Reduced Treg restraint, with R-HSA-9976102 (Th2 differentiation) also
     STAT5B-dependent, **leads to** CL:0000236 (B cell) hyperactivity and IgE class switching,
     which **results in** HP:0003212 (Increased circulating IgE concentration) 8/9 and
     HP:0000964 (Eczematoid dermatitis) in UBERON:0002097 (skin of body). *Demonstrated in the
     recessive disease; the dominant disease shows the same laboratory signature.*
7. In the recessive disease only, residual STAT5B activity falls below the threshold needed in
   UBERON:0002048 (lung), which **results in** HP:0006527 (Lymphocytic interstitial pneumonia)
   and progressive respiratory failure. One mutant allele leaves enough output to stay above this
   threshold, which **is why** the dominant disease spares the lung. *The threshold model is an
   inference from the phenotype difference, not a measured dose response.*

```dot
digraph stat5b {
  rankdir=LR;
  "Heterozygous\nmissense allele" -> "Stable mutant\nSTAT5B protein";
  "Stable mutant\nSTAT5B protein" -> "pTyr699\nby JAK2";
  "pTyr699\nby JAK2" -> "Mutant/WT\nheterodimer";
  "Mutant/WT\nheterodimer" -> "No nuclear import\n(Gln177Pro)";
  "Mutant/WT\nheterodimer" -> "No GAS binding\n(Gln474Arg, Ala478Val)";
  "Mutant/WT\nheterodimer" -> "SH2 block\n(Lys632Asn)" [style=dashed];
  "No nuclear import\n(Gln177Pro)" -> "Reduced STAT5B\ntranscription";
  "No GAS binding\n(Gln474Arg, Ala478Val)" -> "Reduced STAT5B\ntranscription";
  "SH2 block\n(Lys632Asn)" -> "Reduced STAT5B\ntranscription" [style=dashed];
  "Reduced STAT5B\ntranscription" -> "GH receptor arm\nR-HSA-982772";
  "Reduced STAT5B\ntranscription" -> "IL-2 receptor arm\nR-HSA-9020558";
  "Reduced STAT5B\ntranscription" -> "Th2 arm\nR-HSA-9976102";
  "GH receptor arm\nR-HSA-982772" -> "Low hepatic IGF1,\nIGFBP3, IGFALS";
  "Low hepatic IGF1,\nIGFBP3, IGFALS" -> "Short stature 6/9\nLow IGF-1 4/9";
  "IL-2 receptor arm\nR-HSA-9020558" -> "Reduced FOXP3+\nTreg output";
  "Reduced FOXP3+\nTreg output" -> "Thyroiditis 1/9\nCeliac disease 1/9";
  "Th2 arm\nR-HSA-9976102" -> "B cell\nhyperactivity";
  "B cell\nhyperactivity" -> "Raised IgE 8/9\nEczema 2/3";
  "Reduced STAT5B\ntranscription" -> "Lung spared in\nheterozygotes" [style=dashed];
}
```

{{figure:plot_6.png|caption=Causal chain for dominant-negative STAT5B deficiency. One allele poisons the shared dimer pool, the lesion branches at the protein level by domain and again at the receptor level, and the three output branches give the growth, autoimmune and atopic features. Frequencies from phenotype.hpoa, source PMID 29844444.}}

### Why the two diseases differ

| Feature | GHISID2 (MONDO:0100219) | GHISID1 (MONDO:0100211) |
|---|---|---|
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | HP:0000007 (Autosomal recessive inheritance) |
| Variant class | missense, 4 of 4 | truncating in 21 of the P/LP set |
| Mechanism | dominant negative, poisons WT dimers | loss of function, null or misfolded |
| Phosphorylation | intact | intact in missense alleles, absent in truncations |
| Stature | HP:0004322 (Short stature), 6/9 | HP:0003510 (Severe short stature), to -6.5 SDS |
| Lung | spared | HP:0006527 (Lymphocytic interstitial pneumonia), can be fatal |
| Dominant lab finding | raised IgE, 8/9 | low IGF-1, failed GH response |
| Registry coding | no Orphanet, MeSH or SNOMED code | Orphanet:220465, MESH:C537871, SCTID:724179008 |

---

## The 15 knowledge-base sections

### 1. Disease information

A Mendelian growth hormone insensitivity syndrome with immune dysregulation, caused by a
heterozygous missense variant in STAT5B acting as a dominant negative. Growth hormone secretion
is normal or high; the defect is in the cell's ability to respond. Serum IGF-1 and IGFBP-3 are
low and do not rise with exogenous GH.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0100219 (growth hormone insensitivity syndrome with immune dysregulation 2, autosomal dominant) |
| OMIM | 618985 |
| Causal gene | HGNC:11367 (STAT5B); gene OMIM 604260 |
| DOID | DOID:0080837 |
| GARD | GARD:0018312 |
| MedGen | MEDGEN:1723138 |
| UMLS | C5436546 |
| Orphanet | none specific; both STAT5B diseases map to ORPHA:220465 |
| MeSH | none specific; MESH:C537871 is recessive only |
| SNOMED CT | none specific; SCTID:724179008 is recessive only |
| ICD-10 / ICD-11 | D82.2 / 5A61.0, through ORPHA:220465, both coded broader |

Synonyms: GHISID2; growth hormone insensitivity with immune dysregulation 2, autosomal dominant;
dominant-negative STAT5B deficiency. Orphanet synonyms covering both forms: "Laron-like
syndrome", "Short stature due to STAT5b deficiency", "Growth hormone insensitivity due to
postreceptor defect".

Information source: case-level throughout, from published cohorts and case reports. No registry,
EHR series or population dataset exists for this disease.

### 2. Etiology

The causal factor is a single heterozygous missense variant in STAT5B. No environmental,
infectious or multifactorial contribution to causation is reported.

Genetic risk factors: the variant is the disease. Four dominant alleles are curated across
ClinVar and UniProt.

| Allele | cDNA (NM_012448.4) | Module | ClinVar under GHISID2 | UniProt |
|---|---|---|---|---|
| p.Gln177Pro | c.530A>C | coiled-coil | Pathogenic | GHISID2 |
| p.Gln474Arg | c.1421A>G | DNA-binding | Pathogenic | GHISID2 |
| p.Ala478Val | - | DNA-binding | not listed | GHISID2 |
| p.Lys632Asn | c.1896G>T | SH2 (589-686) | Likely pathogenic | not listed |

Allele frequency: all three ClinVar dominant alleles are absent from gnomAD v4 (AF = 0),
supporting PM2. Gene-level constraint is given in F1.

Protective factors, gene-environment interaction, modifier genes: none reported, and none
expected for a monogenic disease of this kind.

### 3. Phenotypes

See the table in F2 for the 12 HPO annotations with type, onset, course and frequency. Severity
is moderate. Growth failure in the dominant disease is milder than the -5 to -6 SDS of the
recessive disease. Landi et al. 2023: "Although STAT5B deficiency was established as an
autosomal recessive disorder, heterozygous dominant-negative STAT5B variants have been reported
in patients with less severe growth deficit and milder immune dysfunction."

Quality of life: no EQ-5D, SF-36 or PROMIS data exist for this disease, so per-phenotype impact
can be stated qualitatively only. Short stature carries the psychosocial burden documented for
GH insensitivity generally. Eczema and pruritus affect sleep and school attendance. Thyroiditis
and celiac disease require lifelong monitoring and dietary change.

### 4. Genetic and molecular information

Causal gene HGNC:11367 (STAT5B), 17q21.2, NCBIGene:6777, ENSG00000173757, UniProt P51692,
787 amino acids, RefSeq NM_012448.

Protein architecture (UniProt P51692): one annotated domain, SH2 at 589-686; a region 232-321
required for interaction with NMI; five modified residues, phosphotyrosine 90, phosphoserine 128,
phosphoserine 193, phosphotyrosine 682 and phosphotyrosine 699, the activating site modified by
HCK, JAK and PTK6. Tyr699 lies 13 residues C-terminal to the SH2 domain, which matters because
the mutants are phosphorylated normally there and still fail downstream.

Variant classification, type and allele frequency: see F1.

Functional consequence: dominant negative, demonstrated in vitro and in vivo. The mechanism is
neither gain of function nor simple haploinsufficiency.

Somatic against germline: all disease alleles reported are germline. STAT5B is separately
recurrently mutated somatically in T-cell leukaemias and lymphomas (activating N642H and related
alleles), a distinct biology that should not be merged into this entry.

Modifier genes: none identified. Epigenetics: no methylation, histone or chromatin study of
patient tissue exists. STAT5B binds chromatin (GO:0000785 (chromatin), GO:0003682 (chromatin
binding)) and sits in GO:0090575 (RNA polymerase II transcription regulator complex), so the
downstream consequence is an altered transcriptional programme, unmeasured in patients.
Chromosomal abnormalities: none reported; microarray and karyotyping have no diagnostic role.

### 5. Environmental information

No environmental, toxicological, lifestyle, dietary, occupational or infectious factor is
reported to cause, trigger or modify this disease. Infections occur as a consequence of the
immune defect (HP:0002719 (Recurrent infections), 1/3), not as a cause. This section is not
applicable.

### 6. Mechanism and pathophysiology

The ordered causal chain, the branch points and the Graphviz diagram are in the Mechanistic
model section above. Remaining checklist items:

**Cellular processes.** Reduced Treg differentiation; skewing of the T cell compartment toward
memory (CL:0000909 (CD8-positive, alpha-beta memory T cell), CL:0000913 (effector memory
CD8-positive, alpha-beta T cell)); B cell hyperactivity; reduced NK cell number in the mouse
(CL:0000623 (natural killer cell)). No apoptosis, autophagy or cell-cycle defect is reported.
Foley et al. 2021 ([PMID: 33090292](https://pubmed.ncbi.nlm.nih.gov/33090292/)): "Progressive
dysregulation of FOXP3+ regulatory T cells and CD8+ memory T cell subsets reveal a crucial role
of STAT5B in T cell homeostasis."

**Metabolic changes.** Not characterised in patients. The Stat5b-null mouse shows impaired
glucose tolerance, increased circulating insulin and enlarged liver, so disordered handling of
CHEBI:17234 (glucose) is predicted and unmeasured in GHISID2.

**Biochemical abnormalities.** Low serum IGF-1 and IGFBP-3 with normal or raised GH. Walenkamp
et al. 2007 ([PMID: 17287404](https://pubmed.ncbi.nlm.nih.gov/17287404/)) found in a homozygous
STAT5B patient that "Prolactin secretion was increased by sixfold", consistent with the
prolactin receptor pathway (R-HSA-1170546) running through the same transcription factor.
CHEBI:81580 (Prolactin).

**Tissue damage.** No fibrosis, ischaemia, oxidative stress or necrosis mechanism applies to the
dominant disease. In the recessive disease the lung lesion is lymphocytic infiltration.

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, lipidomic, single-cell or
spatial dataset from GHISID2 patients exists in GEO, PRIDE, MetaboLights or the Human Cell
Atlas. No CRISPR or RNAi screen addresses this disease. This is a real gap.

### 7. Anatomical structures affected

Primary organs: UBERON:0002107 (liver), the site of GH-driven IGF1 transcription and the origin
of the growth failure; UBERON:0002097 (skin of body), the site of eczema; UBERON:0002370
(thymus) and secondary lymphoid tissue, where Treg development is impaired (inferred from mouse
and recessive human data).

Secondary involvement: thyroid in thyroiditis; small intestine in celiac disease; skeleton
through reduced growth at UBERON:0002516 (epiphyseal plate), secondary to low IGF-1.
UBERON:0002196 (adenohypophysis) is functionally intact, since GH secretion is normal or raised,
which is the defining feature of insensitivity.

Spared: UBERON:0002048 (lung) in the dominant disease.

Body systems: endocrine, immune, integumentary, skeletal, digestive.

Cell types: CL:0000182 (hepatocyte), CL:0000815 (regulatory T cell), CL:0000236 (B cell),
CL:0000909 (CD8-positive, alpha-beta memory T cell), CL:0000623 (natural killer cell).

Subcellular: the lesion is a failure of trafficking and DNA engagement between two compartments,
GO:0005829 (cytosol), where the coiled-coil mutant is retained, and GO:0005634 (nucleus), which
the DNA-binding mutant reaches but cannot act in. Other annotated compartments: GO:0005737
(cytoplasm), GO:0005654 (nucleoplasm), GO:0000785 (chromatin), GO:0090575 (RNA polymerase II
transcription regulator complex).

Lateralization: bilateral and symmetric throughout, with no distinguishing value.

### 8. Temporal development

Onset is postnatal and insidious. Birth size is normal or near normal, because fetal growth is
largely GH-independent. Growth failure (HP:0008897 (Postnatal growth retardation)) appears in the
first years of life. Eczema typically starts in infancy or early childhood. Raised IgE is
detectable once tested. Autoimmune features appear later, in childhood to adolescence.

Height SDS falls progressively through childhood without treatment, because the deficit
accumulates year on year. Eczema fluctuates. Autoimmune complications are chronic once
established. The disease is lifelong with no spontaneous remission.

No formal staging exists. A practical division: infancy, normal size with eczema as the only
sign; childhood, progressive height deviation with low IGF-1 and raised IgE; adolescence,
delayed puberty and continued height deficit; adulthood, fixed short stature with ongoing
autoimmune risk.

<i class="fa-solid fa-clock"></i> The critical window for intervention closes at epiphyseal
fusion. The treatment data show why: height velocity rose for three years on rhIGF-1 and then
fell back toward baseline, so the window of useful growth response is finite and earlier
treatment captures more of it.

### 9. Inheritance and population

Inheritance: autosomal dominant, HP:0000006 (Autosomal dominant inheritance).

Prevalence: unknown for the dominant disease specifically. The Orphanet point prevalence class
"<1 / 1 000 000" and the count of 10 cases/families attach to ORPHA:220465, which covers both
diseases, so the figure is an upper bound on GHISID2. Record as "unknown, below 1 per 1,000,000
for the combined STAT5B disorder". Incidence is not measured.

Penetrance appears complete for the biochemical phenotype in reported families, but with fewer
than 20 published patients and ascertainment through short stature clinics it cannot be
estimated reliably. Mild carriers would not be ascertained.

Expressivity is variable: short stature in 6/9 against raised IgE in 8/9 within the same cohort,
so the biochemical phenotype is more consistent than the growth phenotype.

Anticipation: not applicable, no repeat expansion mechanism. Germline mosaicism: not reported,
and it cannot be excluded for apparently de novo cases. Founder effects: none, since all four
dominant alleles are absent from gnomAD v4 and 1000 Genomes. Consanguinity: relevant to the
recessive disease, where several reported families are consanguineous, and not to the dominant
disease. Carrier frequency: not applicable in the usual sense, because a heterozygote for a
dominant allele is an affected person. For the recessive disease, gnomAD v4 holds 21 LoF alleles
genome-wide against 107.8 expected, so recessive carrier frequency is very low.

Demographics: reported patients come from Europe, North and South America and the Middle East,
with no ethnic concentration. No sex ratio can be computed from the published cohorts. The
disease is autosomal and no human sex bias is expected, although Stat5b-null mice show a stronger
growth phenotype in males. Paul et al. 2019
([PMID: 31230596](https://pubmed.ncbi.nlm.nih.gov/31230596/)) states the discrepancy: "it
remains unclear why these effects are sex- and species-specific, because the loss of STAT5B
retards growth in girls, but not in male mice". Patients are ascertained in childhood, typically
between ages 2 and 12.

### 10. Diagnostics

Laboratory tests: serum IGF-1 low (HP:0030353); serum IGFBP-3 low; GH normal or raised on
provocation, which separates insensitivity from deficiency; total IgE raised in 8/9; lymphocyte
subsets looking for reduced Tregs and a shift toward memory T cells; autoantibody screen
including thyroid antibodies and tissue transglutaminase; prolactin, which may be raised.

<i class="fa-solid fa-triangle-exclamation"></i> Two tests to avoid relying on. The IGF1
generation test lacks protocol standardisation and positive predictive value (PMID 22048966).
Phosphorylation-based functional assays mislead here, because the mutants are phosphorylated
normally.

Genetic testing is the recommended route: whole exome (NCIT:C101295 (Whole Exome Sequencing)) or
whole genome sequencing, or a short stature or inborn errors of immunity panel containing
STAT5B. Single-gene STAT5B sequencing is reasonable when the phenotype is characteristic.
Niehues et al. 2024 ([PMID: 39381601](https://pubmed.ncbi.nlm.nih.gov/39381601/)) argues the
general case: "Upfront genome-wide analysis by whole genome sequencing (WGS) will shorten the
time to diagnosis, save patients from unnecessary investigations, and reduce morbidity and
mortality."

Interpretation problem: ClinVar holds 301 STAT5B VUS, so most novel missense findings will be
uninterpretable on sequence alone and will need a functional assay. The zebrafish co-injection
assay answers the specific question that dominance poses.

Not indicated: chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, repeat
expansion testing. No omics-based diagnostic exists.

Imaging and functional tests: bone age radiograph for HP:0002750 (Delayed skeletal maturation);
thyroid ultrasound if thyroiditis is suspected; pulmonary function testing and chest imaging to
confirm the lung is spared. No biopsy is required for diagnosis.

Differential diagnosis:

| Condition | Distinguishing feature |
|---|---|
| GHR deficiency (Laron syndrome) | No eczema or raised IgE; low GH-binding protein |
| Recessive STAT5B deficiency (MONDO:0100211) | Biallelic truncating variants; severe short stature; lymphocytic interstitial pneumonia |
| IGFALS deficiency | Very low IGFBP-3 relative to IGF-1; no immune features |
| IGF1R defects | IGF-1 normal or raised, not low |
| IPEX (FOXP3) | Severe early enteropathy and endocrinopathy; no GH insensitivity |
| CD25 (IL2RA) deficiency | Shares the Treg defect; no IGF-1 deficiency |
| QSOX2 deficiency ([PMID: 39341815](https://pubmed.ncbi.nlm.nih.gov/39341815/)) | Short stature with eczema and GI disease; "Loss of QSOX2 disrupts Growth hormone-mediated STAT5B nuclear translocation despite enhanced Growth hormone-induced STAT5B phosphorylation" |
| Hyper-IgE syndromes (STAT3, DOCK8) | Raised IgE and eczema without IGF-1 deficiency |

Screening: no newborn screening, no population carrier screening. Cascade testing of
first-degree relatives is appropriate once a familial variant is identified, since each child of
an affected parent has a 50% risk.

### 11. Outcome and prognosis

Survival is not reduced by the dominant disease on current evidence, because the pulmonary
complication that causes death in the recessive disease is absent. No survival, life expectancy
or mortality figure has been published for GHISID2. By contrast the recessive disease carries
"severe immune dysregulation manifesting as progressive worsening of pulmonary function"
([PMID: 22419735](https://pubmed.ncbi.nlm.nih.gov/22419735/)), which is life-limiting.

Morbidity: fixed adult short stature is the dominant long-term outcome, with chronic eczema and
a lifelong risk of further organ-specific autoimmunity. Delayed puberty resolves. No cognitive
or motor impairment is reported; functional limitation comes from stature and chronic skin
disease. No quality-of-life instrument has been applied.

Complications: autoimmune thyroid disease, celiac disease, recurrent infection, chronic skin
infection secondary to eczema.

Recovery potential: none of the genetic defect; partial recovery of growth with rhIGF-1, bounded
by epiphyseal fusion.

Prognostic factors: age at treatment start and baseline height SDS determine achievable height
gain. Which functional module the allele hits may matter, since the zebrafish assay shows alleles
differ in how strongly they poison wild type, but no genotype-outcome correlation has been
established in patients. Prognostic biomarkers: serum IGF-1 and height velocity on treatment.
No molecular prognostic marker exists.

### 12. Treatment

The mechanistic principle: the block lies below the GH receptor and below Tyr699
phosphorylation, at nuclear import or DNA binding. Any therapy acting above that point cannot
work. NCIT:C837 (Somatropin) acts above it. Recombinant IGF-1 enters below it.

**rhIGF-1 (mecasermin): NCIT:C2262 (Mecasermin), NCIT:C835 (Recombinant Insulin-Like Growth
Factor).** Dose and response data are in F6. Adverse effects of mecasermin in general use are
hypoglycaemia, tonsillar hypertrophy and injection-site lipohypertrophy; dosing with food
mitigates hypoglycaemia. In the three-sibling series, one patient developed severe local
lipohypertrophy and hypoglycaemia that limited dose escalation.

**Eczema.** NCIT:C29505 (Topical Corticosteroid), NCIT:C122078 (Topical Corticosteroid Therapy),
emollients, standard atopic dermatitis care.

**Autoimmunity.** Levothyroxine for hypothyroidism from thyroiditis; gluten-free diet for celiac
disease. NCIT:C15261 (Immunosuppressive Therapy) if organ-specific autoimmunity escalates.
NCIT:C121331 (Intravenous Immunoglobulin Therapy) if antibody deficiency is documented, which is
not a usual feature of the dominant disease.

**Curative therapy.** NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) or
NCIT:C15431 (Hematopoietic Cell Transplantation) can in principle correct the haematopoietic arm
but not the hepatic growth arm, since the liver would retain the mutant allele. It is used in
severe Tregopathies and has not been reported in dominant-negative STAT5B deficiency. With no
life-threatening immune phenotype, the risk-benefit balance does not support it here.

**Gene therapy, gene editing, RNA therapy.** None exists. A dominant-negative allele is in
principle an allele-specific silencing target, since removing the mutant transcript would restore
wild-type function. That is a theoretical possibility, with no programme in development.

**Pharmacogenomics.** No PharmGKB or CPIC guidance applies.

**Clinical trials.** See F6. No study enrols by STAT5B genotype.

**Treatment algorithm.** Confirm the genotype by sequencing. Start rhIGF-1 as early as possible
before epiphyseal fusion, titrating from a low dose with attention to hypoglycaemia. Do not use
recombinant GH as monotherapy. Manage eczema topically. Screen annually for thyroid autoimmunity
and celiac disease. Monitor height velocity and IGF-1. Offer genetic counselling.

### 13. Prevention

Primary prevention is not possible, since the disease comes from a germline variant with no
environmental contribution. Reproductive options are the only lever: preimplantation genetic
testing or prenatal diagnosis where a familial variant is known. No NCIT term was found for
these procedures in the lookups performed, so none is assigned.

Secondary prevention: early detection through growth monitoring. A child whose height velocity
is falling, whose IGF-1 is low and who has eczema with raised IgE should be sequenced instead of
being worked up through the IGF1 generation test. Cascade testing of relatives of a proband
follows. No newborn or population screening programme exists or is justified at this prevalence.

Tertiary prevention: early rhIGF-1 to limit the accumulated height deficit; annual autoimmune
screening (thyroid function and antibodies, tissue transglutaminase); standard eczema care to
prevent secondary skin infection.

Immunization: routine childhood vaccination is appropriate. Live vaccines warrant individual
assessment in any patient with documented T cell dysfunction, although the dominant disease does
not usually produce a combined immunodeficiency.

Counselling: NCIT:C15240 (Genetic Counseling). Each child of an affected person has a 50% risk.
De novo occurrence has been reported and germline mosaicism cannot be excluded, so recurrence
risk after an apparently de novo case is low and not zero. Counselling should state explicitly
that this disease is distinct from the recessive STAT5B disease, since families searching the
literature will find the severe pulmonary phenotype and the prognosis it carries.

Public health and environmental interventions: not applicable.

### 14. Other species and natural disease

NCBITaxon:9606 (Homo sapiens) is the only species in which the disease occurs naturally.
Engineered models exist in NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio).
NCBITaxon:10116 (Rattus norvegicus) carries the orthologue with no model of this disease.

Orthologous genes (NCBI Gene): human NCBIGene:6777; mouse NCBIGene:20851; rat NCBIGene:25126;
zebrafish NCBIGene:369197 and NCBIGene:445474 (stat5.1 and stat5.2); cattle NCBIGene:282376; dog
NCBIGene:490969. No hit was returned for *Gallus gallus* or *Sus scrofa*.

Natural disease in other species: none recorded. The OMIA API returned no STAT5B disease entry.
A PubMed search for STAT5B variation in cattle, dog, cat, horse or pig returns 14 records, all
concerning production-trait quantitative genetics and not a Mendelian disease. There is no
veterinary disease counterpart and no breed association, so no VBO term applies.

Comparative pathology: the growth arm is conserved. The immune arm is partly conserved, since
mouse Stat5b annotations include reduced CD8-positive T cells and reduced NK cells, while
lymphocytic interstitial pneumonia is absent from the mouse. Zebrafish stat5.1 mutants are
smaller with increased adiposity and reduced T cells across the lifespan
([PMID: 36995466](https://pubmed.ncbi.nlm.nih.gov/36995466/)), so both arms appear in fish. The
sex difference is reversed between mouse and human, which limits how far mouse growth data
transfer.

### 15. Model organisms

**Mouse, MGI:103035.** 89 distinct phenotype annotations, grouped in F4. Model types available:
germline knockout, Stat5a/Stat5b double knockout, hepatocyte-specific conditional deletion, and a
Stat5b-overexpressing NOD transgenic ([PMID: 22789848](https://pubmed.ncbi.nlm.nih.gov/22789848/)).
Resources: MGI, IMSR, IMPC.

Phenotype recapitulation. Udy et al. 1997
([PMID: 9207075](https://pubmed.ncbi.nlm.nih.gov/9207075/)): "the dwarfism, elevated plasma GH,
low plasma insulin-like growth factor I, and development of obesity seen in STAT5b-/- mice are
all characteristics of Laron-type dwarfism". Davey et al. 2001
([PMID: 11517160](https://pubmed.ncbi.nlm.nih.gov/11517160/)) showed GH induces liver Igf-I mRNA
in hypophysectomised male wild-type mice but not in hypophysectomised male Stat5b-null mice,
despite normal hepatic GH receptor expression, which places the defect at signal transduction
and not at receptor availability. Hepatocyte-specific Stat5a/Stat5b deletion
([PMID: 17317776](https://pubmed.ncbi.nlm.nih.gov/17317776/)) gave normal postnatal body weight
gain despite a 50% fall in serum IGF-I, which shows the growth phenotype is not purely
hepatocyte-autonomous.

<i class="fa-solid fa-triangle-exclamation"></i> Limitations. The mouse models the biallelic
null state, not the heterozygous dominant-negative state that defines GHISID2. No knock-in mouse
carrying p.Gln177Pro, p.Gln474Arg, p.Ala478Val or p.Lys632Asn has been reported. The mouse shows
no skeletal phenotype and no lymphocytic interstitial pneumonia, and its sex bias is the reverse
of the human situation.

**Zebrafish.** Two uses. A CRISPR stat5.1 mutant line (PMID 36995466) models the null state. The
overexpression and co-injection assay (PMID 37162340) measures dominance directly and is the
natural route to reclassifying some of the 301 STAT5B VUS. Resource: ZFIN.

**In vitro.** Reconstitution in STAT5B-null cell backgrounds with GH or interferon-gamma
stimulation, reading out tyrosine phosphorylation, nuclear localisation, GAS-element binding and
reporter transcription (PMID 29844444, PMID 22419735). This assay set established the
dominant-negative mechanism. Patient-derived dermal fibroblasts have been used for related genes
(PMID 39341815). No iPSC or organoid model of this disease exists.

---

## Evidence base

| PMID | Study | Evidence type | What it supports | Weight |
|---|---|---|---|---|
| [29844444](https://pubmed.ncbi.nlm.nih.gov/29844444/) | Klammt 2018, 9 patients | human clinical plus in vitro | The defining cohort; dominant-negative mechanism; source of all 12 HPO annotations | Landmark |
| [37162340](https://pubmed.ncbi.nlm.nih.gov/37162340/) | Landi 2023 | model organism, in vivo | Dominance measured by co-injection; separates poison from dead alleles | Strong |
| [22419735](https://pubmed.ncbi.nlm.nih.gov/22419735/) | Scaglia 2012 | human clinical plus in vitro | Phosphorylation-competent, transcriptionally dead SH2 allele; recessive pulmonary arm | Strong |
| [33090292](https://pubmed.ncbi.nlm.nih.gov/33090292/) | Foley 2021, 3 siblings | human clinical, longitudinal | B cell hyperactivity, raised IgE, progressive Treg and CD8 memory dysregulation | Strong |
| [34277517](https://pubmed.ncbi.nlm.nih.gov/34277517/) | Consonni 2021 | review | IL-2 to STAT5B to FOXP3 axis | Supporting |
| [30527062](https://pubmed.ncbi.nlm.nih.gov/30527062/) | Cepika 2018 | review | STAT5B deficiency among the Tregopathies, with multiorgan autoimmunity | Supporting |
| [33029712](https://pubmed.ncbi.nlm.nih.gov/33029712/) | Hwa 2021 | review | STAT5B disrupts IGF-I production in the GHI spectrum | Supporting |
| [33122102](https://pubmed.ncbi.nlm.nih.gov/33122102/) | Hwa 2021 | review | "Only AR STAT5B defects, however, confer additional characteristics of immune dysfunction which can manifest as chronic, potentially fatal, pulmonary disease." | Strong for the AD/AR split |
| [26703237](https://pubmed.ncbi.nlm.nih.gov/26703237/) | Hwa 2016 | review | Recessive contrast case: "a novel, potentially fatal, primary immunodeficiency, which can manifest as chronic pulmonary disease" | Supporting |
| [37586336](https://pubmed.ncbi.nlm.nih.gov/37586336/) | Muthuvel 2024, 3 siblings | human clinical | rhIGF-1 height velocity response and its waning | Case series |
| [29500309](https://pubmed.ncbi.nlm.nih.gov/29500309/) | GHR pseudoexon cohort, n = 15 | human clinical | rhIGF-1 outcomes in comparable GHI; HV 4.7 to 7.4 cm/yr, p = 0.001 | Strongest treatment data available |
| [22048966](https://pubmed.ncbi.nlm.nih.gov/22048966/) | Coutant 2012, 112 clinicians | survey | IGF1 generation test unreliable | Strong negative |
| [17287404](https://pubmed.ncbi.nlm.nih.gov/17287404/) | Walenkamp 2007 | human clinical | Sixfold raised prolactin in STAT5B deficiency | Single case |
| [23160480](https://pubmed.ncbi.nlm.nih.gov/23160480/) | STAT5b A630P folding study | in vitro | Contrasting recessive mechanism: "aberrant folding, diminished solubility, and propensity for aggregation" | Challenges a single mechanism for all alleles |
| [31902742](https://pubmed.ncbi.nlm.nih.gov/31902742/) | p.Lys632Asn report | human clinical plus in vitro | "p.K632N-STAT5b is an inactivating variant that impairs STAT5b activity through abolished phosphorylation" | Challenges the uniform "phosphorylation intact" claim |
| [36265659](https://pubmed.ncbi.nlm.nih.gov/36265659/) | Atypical recessive case | human clinical | Truncated STAT5B peptides "could not be activated by GH, nor mobilise to the nucleus"; no pulmonary disease despite a recessive genotype | Challenges the strict AR/AD phenotype split |
| [9207075](https://pubmed.ncbi.nlm.nih.gov/9207075/) | Udy 1997 | model organism | Stat5b-null mouse is a Laron-type dwarfism model | Landmark |
| [11517160](https://pubmed.ncbi.nlm.nih.gov/11517160/) | Davey 2001 | model organism | Hepatic Igf1 transcription is the STAT5B-dependent step | Strong |
| [31230596](https://pubmed.ncbi.nlm.nih.gov/31230596/) | Paul 2019 | model organism | Reversed sex bias between mouse and human | Limits mouse translation |
| [17317776](https://pubmed.ncbi.nlm.nih.gov/17317776/) | Hepatocyte-conditional deletion | model organism | Normal weight gain despite a 50% fall in serum IGF-I | Challenges a liver-only model |
| [36995466](https://pubmed.ncbi.nlm.nih.gov/36995466/) | Heidary 2023 | model organism | stat5.1 zebrafish: smaller, increased adiposity, reduced T cells | Supporting |
| [39381601](https://pubmed.ncbi.nlm.nih.gov/39381601/) | Niehues 2024 | review | Upfront genome sequencing for primary atopic disorders | Supporting diagnostic strategy |
| [39341815](https://pubmed.ncbi.nlm.nih.gov/39341815/) | QSOX2 deficiency | human clinical plus in vitro | Phenocopy; nuclear translocation block with intact phosphorylation | Differential diagnosis |
| [23182818](https://pubmed.ncbi.nlm.nih.gov/23182818/) | Wit 2012 | review | Heterozygous IGFALS mutation decreases height by 1 SD; model for subclinical carrier effects | Supporting an inference |
| [21900382](https://pubmed.ncbi.nlm.nih.gov/21900382/) | GHR c.899dupC | in vitro | Precedent for a dominant-negative allele in the same axis: the variant "effectively abolished the GH-induced STAT5b activities" | Analogy |

<i class="fa-solid fa-scale-balanced"></i> Two papers in this set complicate the clean story.
[PMID: 31902742](https://pubmed.ncbi.nlm.nih.gov/31902742/) reports that p.Lys632Asn "impairs
STAT5b activity through abolished phosphorylation", which does not fit the "phosphorylated but
blocked downstream" description that applies to p.Gln177Pro and p.Gln474Arg. That allele may act
by a different route, and it is the one allele ClinVar calls dominant that UniProt does not
curate. [PMID: 36265659](https://pubmed.ncbi.nlm.nih.gov/36265659/) describes a homozygous
frameshift patient with eczema and raised prolactin and no pulmonary disease, which shows the
recessive genotype does not always bring the lung lesion, so the AR/AD phenotype split is a
tendency and not a rule.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The entire dominant-disease phenotype rests on
one cohort of 9 patients (PMID 29844444), so every frequency has a denominator of 3 or 9 and
wide binomial uncertainty. A frequency of 8/9 has a 95% confidence interval of roughly
0.52-0.997, which is compatible with anything from "most patients" to "nearly all".

No prevalence, incidence, survival or quality-of-life figure specific to GHISID2 exists. The
Orphanet figure is for a composite entity and is close to a literature tally.

No transcriptomic, proteomic, metabolomic or single-cell dataset from patients exists in any
public repository, so the downstream transcriptional consequence of the lesion has never been
measured in human tissue.

No knock-in animal model of a dominant allele exists. Every animal model carries the biallelic
null genotype, which is the wrong genotype for this disease.

Treatment evidence is case-series level and extrapolated from GHR-deficient patients. No trial
has enrolled by STAT5B genotype. The three-sibling series that does carry a STAT5B genotype
(PMID 37586336) is recessive, not dominant.

Database curation of the dominant allele set is inconsistent between ClinVar and UniProt, and
one allele (p.Lys632Asn) has a published mechanism that conflicts with the cohort description.

Ascertainment through short stature clinics means mild cases, in which eczema and raised IgE
might be the only features, are probably missed, so the phenotype as described is likely biased
toward its growth arm.

---

## Proposed follow-up

<i class="fa-solid fa-flask"></i> **Test whether p.Ala630Pro is dominant in humans.** It is
curated as recessive because it was found homozygous, yet it is the strongest dominant negative
of the three alleles tested in zebrafish. Prediction: heterozygous carriers of p.Ala630Pro have
measurable growth impairment. Measure height SDS and serum IGF-1 in the obligate heterozygous
parents of published homozygous probands.

<i class="fa-solid fa-chart-column"></i> **Measure the subclinical heterozygote effect.** Pool
parental heights across all published recessive STAT5B families and test against population
norms, by analogy with the 1 SD height reduction reported for heterozygous IGFALS
(PMID 23182818). This would resolve the tension between pLI = 1.00 and clinically well carriers.

<i class="fa-solid fa-dna"></i> **Build the knock-in mouse.** A heterozygous Stat5b p.Gln474Arg
or p.Gln177Pro knock-in is the missing model. It would test the 75% dimer-poisoning prediction
directly and show whether the lung is spared for the dose reason proposed here.

<i class="fa-solid fa-vial"></i> **Scale the zebrafish co-injection assay to the VUS backlog.**
301 STAT5B VUS sit in ClinVar. The co-injection design distinguishes dominant-negative from
merely inactive alleles, which is the question that determines inheritance mode and therefore
family counselling.

<i class="fa-solid fa-heart-pulse"></i> **Look for the mouse-predicted human arms.** Measure
haemoglobin and red cell indices, oral glucose tolerance with insulin, and lactation history in
reported and newly diagnosed patients. The mouse carries annotations for anaemia, impaired
glucose tolerance and hypolactation; none has been looked for systematically in patients.

<i class="fa-solid fa-book-open"></i> **Request an Orphanet code for the dominant form.** Until
MONDO:0100219 has its own Orphanet, MeSH and SNOMED mappings, no EHR or claims study can count
these patients separately from the recessive disease.

<i class="fa-solid fa-circle-question"></i> **Resolve the p.Lys632Asn mechanism.** One report
says phosphorylation is abolished; the cohort description says phosphorylation is intact across
dominant alleles. A side-by-side reconstitution of all four dominant alleles in one laboratory,
reading phosphorylation, localisation and GAS binding, would settle whether the dominant alleles
share one mechanism or two.


## Artifacts

- [OpenScientist final report](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Dominant-Negative_STAT5B_Deficiency-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 87 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 18 |
| Terms whose name was checked | 57 |
| Terms named correctly | 56 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0100211` (4 mentions) - the report calls it "GHISID1", "Recessive STAT5B deficiency"; MONDO calls it **growth hormone insensitivity with immune dysregulation 1, autosomal recessive**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0100219` - called "GHISID2", "growth hormone insensitivity syndrome with immune dysregulation 2, autosomal dominant"
- `MONDO:0100211` - called "GHISID1", "Recessive STAT5B deficiency"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NCBIGene:6777` (3 mentions)
- `OMIM:618985` (6 mentions), reported as "Here we report dominant-negative"
- `OMIM:245590` (3 mentions)
- `MGI:103035` (3 mentions)
- `DOID:0080837` (2 mentions), reported as "DOID"
- `GARD:0018312` (2 mentions), reported as "GARD"
- `MEDGEN:1723138` (2 mentions), reported as "MedGen"
- `UMLS:C5436546` (1 mention)
- `Orphanet:220465` (2 mentions)
- `MESH:C537871` (3 mentions)
- `SCTID:724179008` (3 mentions)
- `ORPHA:220465` (4 mentions)
- `NCBIGene:20851` (1 mention)
- `NCBIGene:25126` (1 mention)
- `NCBIGene:369197` (1 mention)
- `NCBIGene:445474` (1 mention), reported as "stat5.1 and stat5.2"
- `NCBIGene:282376` (1 mention)
- `NCBIGene:490969` (1 mention)