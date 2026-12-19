---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T12:36:03.020054'
end_time: '2026-12-05T13:18:41.739077'
duration_seconds: 2558.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Freeman-Sheldon Syndrome
  mondo_id: MONDO:0008675
  category: Mendelian
  causal_genes: MYH3
  omim_id: OMIM:193700
  synonyms: arthrogryposis, distal, type 2A (Freeman-Sheldon); Craniocarpotarsal dysplasia;
    Craniocarpotarsal dystrophy; Freeman Sheldon Syndrome; cranio-carpo-tarsal syndrome;
    distal arthrogryposis type 2A; whistling face syndrome; whistling face-windmill
    vane hand syndrome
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
provider_job_id: d466dcd2-5aef-4ef1-ba37-c724de5c5228
provider_job_url: https://www.openscientist.io/job/d466dcd2-5aef-4ef1-ba37-c724de5c5228
run_metadata:
  job_id: d466dcd2-5aef-4ef1-ba37-c724de5c5228
citation_count: 47
reference_validation:
  total_references: 48
  verified: 48
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 43
  quotes_valid: 41
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:32902138
  relevance_assessed: 48
  on_topic: 13
  off_topic: 2
  off_topic_references:
  - PMID:31133050
  - PMID:27016877
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 88
  verified: 82
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 41
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0008675
    reported_labels:
    - MONDO
    ontology_label: Freeman-Sheldon syndrome
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - RGD
  - SGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Freeman-Sheldon Syndrome
- **MONDO ID:** MONDO:0008675 (if available)
- **Causal gene(s):** MYH3
- **OMIM:** OMIM:193700
- **Synonyms:** arthrogryposis, distal, type 2A (Freeman-Sheldon); Craniocarpotarsal dysplasia; Craniocarpotarsal dystrophy; Freeman Sheldon Syndrome; cranio-carpo-tarsal syndrome; distal arthrogryposis type 2A; whistling face syndrome; whistling face-windmill vane hand syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Freeman-Sheldon Syndrome** covering all of the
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

# Freeman-Sheldon syndrome (MONDO:0008675, OMIM:193700): disease characteristics report

## Summary

Freeman-Sheldon syndrome (FSS, distal arthrogryposis type 2A) is caused by heterozygous missense variants in **MYH3** (HGNC:7573, NCBI Gene 4621, UniProt P11055, 17p13.1), the gene encoding **embryonic myosin heavy chain**. Three recurrent alleles, p.Thr178Ile, p.Arg672Cys and p.Arg672His, account for 39 of 43 mutation-positive kindreds (91%) in the only large genotype-phenotype cohort, and MYH3 variants were found in 43/46 (93%) of strictly defined FSS kindreds ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). The disease is a congenital, non-progressive myopathic contracture syndrome defined clinically by microstomia with a whistling-face appearance, an H- or V-shaped chin defect, prominent nasolabial folds, and two or more contractures of the hands and feet.

The mechanism is dominant-negative at the level of cross-bridge kinetics, and three independent lines of evidence exclude haploinsufficiency. gnomAD v4 records 130 observed heterozygous loss-of-function alleles in MYH3 against 238.0 expected (o/e 0.546, pLI 1.06e-18), so one working copy is compatible with health, while missense variation is constrained (Z = 4.57). Biallelic MYH3 null alleles produce a different, lethal recessive phenotype, CPSFS1B with pterygia and skeletal fusions ([PMID: 35484034](https://pubmed.ncbi.nlm.nih.gov/35484034/)). Recombinant human embryonic myosin carrying each of the three FSS alleles still binds and cycles, but slows the apparent ATP hydrolysis step 5-9 fold and reduces ATPase Vmax 2-35 fold ([PMID: 26945064](https://pubmed.ncbi.nlm.nih.gov/26945064/)). Mapping the recurrent residues onto the UniProt P11055 feature table resolves why two different substitutions converge on one phenotype: Thr178 sits immediately N-terminal to the Walker A P-loop (GESGAGKT, residues 179-186) that coordinates the ATP phosphates, while Arg672 lies inside the annotated actin-binding region 656-678. The two hotspots damage opposite halves of the same cross-bridge cycle, and both produce a fetal sarcomere that fails to relax.

The temporal behaviour of the disease follows from expression biology. MYH3 is transcriptionally silenced after birth: GTEx v8 median TPM in adult skeletal muscle is 6.2 for MYH3 against 1,068.0 for MYH2, 1,506.5 for MYH1 and 3,692.8 for MYH7, a 172 to 594-fold gap. The window of active pathogenesis therefore closes at birth, which explains a static muscle lesion, an orthopaedic rather than degenerative course, normal cognition in 32/32 strictly defined cases, and an entirely empty drug pipeline (zero interventional drug trials registered; all four FSS-specific ClinicalTrials.gov registrations terminated or withdrawn). What does progress after birth is the skeletal consequence: severe scoliosis in 85% of a strict-criteria cohort of 32, leading to thoracic restriction and restrictive lung disease, which is the mechanism in the one autopsied death. Two widely repeated claims were tested and downgraded: malignant hyperthermia susceptibility has never been genetically confirmed in FSS and has no mechanistic route from a sarcomeric motor gene, and muscle biopsy is not a diagnostic test, since the histology is non-specific fibrous replacement with normal nerves and spindles.

---

## 1. Disease information

**Overview.** FSS is a very rare multiple congenital contracture syndrome. The MONDO definition reads: "A very rare, multiple congenital contractures syndrome characterized by a microstomia with a whistling appearance of the mouth, distinctive facies, club foot and joint contractures. FSS is the most severe form of distal arthrogryposis." The three cardinal abnormalities recognised since the earliest anaesthesia literature are microstomia with pouting lips, camptodactyly with ulnar deviation of the fingers, and talipes equinovarus ([PMID: 10451140](https://pubmed.ncbi.nlm.nih.gov/10451140/)).

**Identifiers**, retrieved programmatically from MONDO via EBI OLS4 and cross-checked against Orphadata rd-cross-referencing:

| Resource | Identifier | Relation |
|---|---|---|
| MONDO | MONDO:0008675 | exact |
| OMIM (phenotype) | 193700 | exact |
| OMIM (gene) | 160720 (MYH3) | gene |
| Orphanet | ORPHA:2053 | exact |
| MeSH | C535483 | exact |
| UMLS | C0265224 | exact |
| MedGen | 120516 | exact |
| SNOMED CT | 52616002 | exact |
| NCIT | C98931 | exact |
| DOID | DOID:0111604, DOID:0111605 | two entries |
| GARD | 6466 | exact |
| NORD | 1161 | exact |
| ICD-10 | Q87.0 | ORPHAcode narrower than target |
| ICD-11 | LD26.4Y (Foundation 1314169421) | ORPHAcode narrower than target |
| HGNC (gene) | HGNC:7573 (MYH3) | causal gene |
| Ensembl | ENSG00000109063 | |
| UniProt | P11055 (MYH3_HUMAN) | |

<i class="fa-solid fa-triangle-exclamation"></i> Both ICD mappings are "narrower than" relations. Q87.0 is a general category for congenital malformation syndromes affecting facial appearance, and LD26.4Y is a residual "other specified" code. FSS has no dedicated ICD rubric in either revision, so administrative coding cannot identify cases, and any EHR-derived cohort will be contaminated by the whole Q87.0 group.

**Synonyms** (18 registered in MONDO): arthrogryposis distal type 2A; DA2A; FSS; craniocarpotarsal dysplasia; craniocarpotarsal dystrophy; cranio-carpo-tarsal syndrome; whistling face syndrome; whistling-face syndrome; whistling face-windmill vane hand syndrome; windmill-vane-hand syndrome; Freeman Sheldon syndrome. The craniofacial surgical literature renamed the condition **Freeman-Burian syndrome (FBS)** in 2019 ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)), which is not a separate MONDO term. Papers published under that name carry much of the surgical and physiotherapy evidence and must be searched separately.

**Information source.** All disease-level information in this report comes from aggregated resources (OMIM, Orphanet, HPO, ClinVar, gnomAD, GTEx, UniProt) and published case series. No EHR or registry dataset exists for FSS.

---

## 2. Etiology

**Causal factors.** FSS is a monogenic Mendelian disorder. The cause is a heterozygous missense variant in the **MYH3** motor domain, arising de novo in roughly half of cases or inherited in an autosomal dominant pattern ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). No infectious, toxic or metabolic cause contributes.

**Genetic risk factors.** The causal variants are the risk factors. Three recurrent alleles dominate: p.Thr178Ile, p.Arg672Cys and p.Arg672His, explaining 91% of mutation-positive FSS kindreds ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). A molecularly confirmed case from sub-Saharan Africa carried the de novo c.2015G>A (p.Arg672His) allele ([PMID: 28584669](https://pubmed.ncbi.nlm.nih.gov/28584669/)), showing the hotspot recurs across ancestries. No susceptibility loci, GWAS signals or polygenic contribution are reported, and none would be expected for a dominant de novo missense disorder.

**Modifier genes.** <i class="fa-solid fa-circle-question"></i> None identified. Severity varies significantly by genotype within MYH3 itself (P = 0.0055, [PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)), with p.T178I carriers the most severely affected, so most documented variance in expression is allelic. Reduced penetrance and variable expressivity are documented in distal arthrogryposis type 2 pedigrees ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/), [PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)) without an identified modifier locus.

**Environmental risk factors.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. No toxin, teratogen, occupational exposure, maternal age effect or lifestyle factor is associated with FSS.

**Protective factors.** <i class="fa-solid fa-circle-xmark"></i> None known, genetic or environmental.

**Gene-environment interactions.** <i class="fa-solid fa-circle-xmark"></i> None documented. The one interaction of practical consequence is pharmacological and iatrogenic: succinylcholine and volatile halogenated anaesthetic agents administered to already contractured, fibrotic muscle have produced masseter rigidity and rhabdomyolysis described as "MH-like", discussed in section 11.

---

## 3. Phenotypes

All 80 HPO annotations for OMIM:193700 were extracted from the ontology.jax.org API and restricted to terms carrying cohort denominators with N ≥ 10. Wilson 95% confidence intervals were computed for each. Most frequency data trace to the Stevenson natural history cohort ([PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/)).

{{figure:plot_1.png|caption=Phenotype frequency profile of Freeman-Sheldon syndrome from HPO cohort-annotated terms, with Wilson 95% confidence intervals. Contractures of the fingers and motor delay are universal in the annotated cohorts, scoliosis reaches 85%, and malignant hyperthermia is annotated at 15.8% but is not genetically confirmed (see section 11).}}

| Phenotype | HPO term | n/N | Frequency | Wilson 95% CI |
|---|---|---|---|---|
| Flexion contracture of finger | HP:0012785 | 28/28 | 100% | 88-100 |
| Motor delay | HP:0001270 | 28/28 | 100% | 88-100 |
| Dental crowding | HP:0000678 | 14/14 | 100% | 78-100 |
| Neck joint contracture | HP:0005997 | 24/27 | 88.9% | 72-96 |
| Wrist flexion contracture | HP:0001239 | 23/27 | 85.2% | 68-94 |
| Scoliosis | HP:0002650 | 22/26 | 84.6% | 66-94 |
| Hip contracture | HP:0003273 | 15/26 | 57.7% | 39-74 |
| Decreased fetal movement | HP:0001558 | 9/17 | 52.9% | 31-74 |
| Strabismus | HP:0000486 | 12/27 | 44.4% | 28-63 |
| Elbow flexion contracture | HP:0002987 | 11/25 | 44.0% | 27-63 |
| Cryptorchidism | HP:0000028 | 5/12 | 41.7% | |
| Recurrent respiratory infections | HP:0002205 | 9/27 | 33.3% | 19-52 |
| Hearing impairment | HP:0000365 | 8/27 | 29.6% | |
| Polyhydramnios | HP:0001561 | 5/17 | 29.4% | |
| Recurrent fractures | HP:0002757 | 6/23 | 26.1% | |
| Knee flexion contracture | HP:0006380 | 7/27 | 25.9% | |
| Hernia | HP:0100790 | 6/26 | 23.1% | |
| Arthralgia | HP:0002829 | 2/11 | 18.2% | |
| Malignant hyperthermia | HP:0002047 | 3/19 | 15.8% | 5.5-37.6 |
| Oligohydramnios | HP:0001562 | 2/17 | 11.8% | |
| Joint dislocation | HP:0001373 | 3/26 | 11.5% | |

**Craniofacial features without denominators.** These are the obligate diagnostic signs and are annotated qualitatively: whistling appearance HP:0000346, narrow mouth/microstomia HP:0000160, pursed lips HP:0000205, H-shaped chin crease HP:0011824, mask-like facies HP:0000298, blepharophimosis HP:0000581, deep-set eyes HP:0000490, long philtrum HP:0000343, micrognathia HP:0000347, high palate HP:0000218.

**Phenotype characteristics.** Onset is congenital in every case; contractures "are most severe at birth and non-progressive" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). Severity is variable and tracks genotype. The primary muscle lesion is stable. Secondary skeletal deformity progresses, because a fixed contracture deforms a growing spine. Duration is lifelong.

**Motor delay is mechanical, not cognitive.** Motor delay is annotated at 28/28 and children walked at a mean age of 19 months, yet "All individuals were cognitively normal" (0/32 cognitive impairment, Wilson CI 0.0-10.7, [PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/)) and "Neuro-cognitive function is not impaired" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)). This is the single most useful discriminator from the syndromes that mimic FSS.

**Quality of life.** <i class="fa-solid fa-triangle-exclamation"></i> No EQ-5D, SF-36 or PROMIS data exist. The only registered quality-of-life study, NCT01307475 *Study of Quality of Life in Freeman-Sheldon Syndrome and Related Conditions*, was TERMINATED. A systematic review protocol for psychosocial problems in non-intellectually impairing craniofacial conditions was registered as part of FBS guideline development (PROSPERO CRD42018093021, [PMID: 31133050](https://pubmed.ncbi.nlm.nih.gov/31133050/)), which states that research quality in this area is "fraught with methodological problems, inconsistencies, and considerable knowledge gaps". Functional impact is inferable from the hard outcomes: approximately 80% require ambulation-assist devices and a mean of approximately 10 surgeries are performed per child.

---

## 4. Genetic and molecular information

**Causal gene.** MYH3, HGNC:7573, NCBI Gene 4621, Ensembl ENSG00000109063, UniProt P11055, OMIM gene 160720, locus 17p13.1, chr17:10,628,526-10,657,309 (minus strand, GRCh38). The protein is myosin-3, 1,940 residues, 223.9 kDa.

**Variant classification in ClinVar.** The full classification spectrum was retrieved by E-utilities esearch (record counts, not unique alleles).

{{figure:plot_6.png|caption=MYH3 variant classification in ClinVar. Variants of uncertain significance outnumber pathogenic plus likely pathogenic records 5.9 to 1, and only 8.3% of classified records are actionable as disease-causing.}}

| Classification | Records | Share of classified |
|---|---|---|
| Pathogenic | 80 | 4.0% |
| Likely pathogenic | 85 | 4.3% |
| Uncertain significance | 980 | 49.3% |
| Likely benign | 672 | 33.8% |
| Benign | 171 | 8.6% |
| **Classified subtotal** | **1,988** | |
| Total MYH3 records | 2,031 | |

Of these, 214 records are annotated to Freeman-Sheldon syndrome. VUS outnumber pathogenic plus likely pathogenic by **5.9 to 1**, and only 165/1,988 (8.3%) are actionable as disease-causing.

<i class="fa-solid fa-lightbulb"></i> **Interpretation rule for a knowledge base.** A novel missense variant in MYH3 is, by base rates alone, about six times more likely to be a VUS than to be classified pathogenic, because MYH3 is a large gene sequenced on broad arthrogryposis panels and most of its observed missense variation is incidental. FSS stays molecularly tractable because it rarely requires novel interpretation: the hotspot alleles are already classified, absent from population databases, and recur independently across unrelated families, satisfying PS1/PM5 (same or different substitution at a known pathogenic residue), PM2 (absence from controls) and PS2 (de novo with confirmed parentage) at once. A hotspot allele at Thr178 or Arg672 in a child meeting strict clinical criteria is diagnostic. A novel MYH3 missense variant elsewhere should be treated as a VUS pending segregation or functional data. A heterozygous truncating MYH3 variant should not be called causal for FSS at all, since those are the alleles that produce recessive CPSFS1B when biallelic and are carried without a dominant phenotype.

**Variant type.** Dominant FSS alleles are exclusively missense, located in the myosin motor domain (residues 86-779). The recessive arm uses frameshift, nonsense and splice-site alleles.

**Allele frequency.** The recurrent FSS alleles are absent from gnomAD. Carrier frequency is not an applicable concept for a dominant de novo missense disorder.

**Population constraint.** gnomAD v4 for ENSG00000109063:

| Metric | Observed | Expected | o/e (90% CI) | Z | pLI |
|---|---|---|---|---|---|
| Loss of function | 130 | 238.0 | 0.546 (0.474-0.632) | 5.94 | 1.06e-18 |
| Missense | 1,853 | 2,374.9 | 0.780 (0.751-0.811) | 4.57 | |
| Synonymous | | | | 0.86 | |

The synonymous Z of 0.86 confirms no systematic coverage artefact. A missense Z of 4.57 against a near-zero pLI is the constraint signature of a gene whose dominant disease alleles are missense.

**Somatic versus germline.** All FSS variants are germline, either de novo in the proband or inherited. No somatic or mosaic FSS is described in the proband. Germline mosaicism in a transmitting parent is documented within the distal arthrogryposis group ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)). COSMIC has no FSS relevance.

**Functional consequence.** Dominant-negative or gain-of-function at the level of cross-bridge kinetics. Mutant heavy chains co-assemble into thick filaments with wild-type chains and act as a drag on relaxation. Three convergent arguments exclude loss of function: 130 heterozygous LoF carriers exist in gnomAD without an FSS phenotype; biallelic MYH3 nulls cause a different lethal disease; and the mutant motor still binds and cycles in vitro, since "These mutations therefore seriously disrupt myosin function" ([PMID: 26945064](https://pubmed.ncbi.nlm.nih.gov/26945064/)) without abolishing it.

**The MYH3 allelic series.** The same locus supports two mechanisms and a severity gradient.

| Disorder | Inheritance | Variant class | Representative allele | Evidence |
|---|---|---|---|---|
| DA1 | AD | missense | p.Phe437Ile | [PMID: 21531865](https://pubmed.ncbi.nlm.nih.gov/21531865/) |
| DA2B (Sheldon-Hall) | AD | missense | p.Ala234Thr | [PMID: 29314551](https://pubmed.ncbi.nlm.nih.gov/29314551/) |
| DA2A (Freeman-Sheldon) | AD | missense | p.Thr178Ile, p.Arg672Cys/His | [PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/) |
| CPSFS1A | AD | in-frame indel | p.E1015_D1016delinsVNLF | [PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/) |
| CPSFS1B (lethal) | AR | biallelic LoF | homozygous frameshift/nonsense | [PMID: 35484034](https://pubmed.ncbi.nlm.nih.gov/35484034/) |
| Recessive DA without CPSFS features | AR | biallelic missense | p.Glu1149Lys, p.Leu1587Pro | [PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/) |

Transgenic Drosophila carrying the orthologous DA1 (F437I) and DA2B (A234T) substitutions reproduced the human severity ordering: "DA2B flies showed dramatically stronger phenotypic defects compared to DA1 flies, mirroring the human condition" ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). On the recessive arm, minigene assays showed that a missense plus extended splice site combination "resulted in aberrant splicing, likely resulting in near complete loss of full-length MYH3 transcript" ([PMID: 35484034](https://pubmed.ncbi.nlm.nih.gov/35484034/)). A hypomorphic promoter-region allele c.-9+1G>A appears in trans in recessive cases mimicking Escobar variant multiple pterygium syndrome, with the diagnostic caveat that it "might remain undetected by routine exome sequenc[ing]" ([PMID: 32902138](https://pubmed.ncbi.nlm.nih.gov/32902138/)).

**Genetic heterogeneity of the clinical phenotype.** A Chinese family meeting classical strict FSS criteria had no MYH3 mutation and instead segregated TNNI2 c.493A>T (p.Ile165Phe), "located in the C-terminal region, which is critical for proper protein function" ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)). The 93% MYH3 yield in strict DA2A contrasts with roughly 50% explained by MYH3, TNNI2 or TNNT3 in Sheldon-Hall syndrome ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), confirming that strict FSS is close to a single-gene disorder while the broader distal arthrogryposis label is not.

**Epigenetics.** <i class="fa-solid fa-circle-xmark"></i> No DNA methylation, histone modification or chromatin study of FSS exists. The one relevant transcriptional fact is developmental: MYH3 is silenced at birth as part of the normal developmental myosin isoform switch, which has not been studied epigenetically in FSS patients.

**Chromosomal abnormalities.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. FSS is not caused by aneuploidy, translocation, inversion or copy number change. Chromosomal microarray and karyotyping have no diagnostic role.

---

## 5. Environmental information

<i class="fa-solid fa-circle-xmark"></i> **Environmental factors: not applicable.** No toxin, radiation, pollutant or occupational exposure is implicated. CTD records no environmental chemical association with FSS.

<i class="fa-solid fa-circle-xmark"></i> **Lifestyle factors: not applicable.** No smoking, diet, exercise or alcohol association. Maternal lifestyle during pregnancy has no documented effect on the FSS phenotype.

<i class="fa-solid fa-circle-xmark"></i> **Infectious agents: not applicable.** FSS is a germline Mendelian disorder with no infectious trigger and no transmission.

The one modifiable external variable is iatrogenic: the choice of anaesthetic agent and airway technique, covered in sections 11 and 12.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A heterozygous missense variant arises in **MYH3**, de novo in approximately half of cases, or is inherited from an affected or minimally expressing parent. *(Demonstrated: [PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/), [PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/))*
2. The variant **leads to** a single amino acid substitution in the myosin motor domain (residues 86-779), at the nucleotide pocket (Thr178) or the actin interface (Arg672). *(Demonstrated by sequence mapping against UniProt P11055)*
3. The mutant heavy chain **is** translated and assembles into fetal sarcomeres alongside wild-type chains, since the protein is made and the gene is not LoF-intolerant. *(Inferred from gnomAD constraint and from [PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/), where western blot and pathological staining of an affected fetus showed no significant abnormality)*
4. Incorporation **results in** altered cross-bridge kinetics. **The mechanism branches here:**
   - **4a. P-loop branch (T178I).** Thr178 abuts the Walker A motif GESGAGKT at 179-186, so the substitution **leads to** disturbed coordination of the ATP beta- and gamma-phosphates and **results in** slowed ATP hydrolysis, measured at 5-9 fold, with ATPase Vmax reduced 2-35 fold. *(Demonstrated in vitro: [PMID: 26945064](https://pubmed.ncbi.nlm.nih.gov/26945064/))*
   - **4b. Actin-interface branch (R672C/H).** Arg672 lies inside the actin-binding region 656-678, so the substitution **leads to** enhanced actin affinity in the post-hydrolysis state and **results in** delayed cross-bridge detachment. *(Demonstrated in patient muscle: [PMID: 25740846](https://pubmed.ncbi.nlm.nih.gov/25740846/); mechanism corroborated in Drosophila: [PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/))*
5. Both branches **converge on** a prolonged attached state: "a small subpopulation of myosin cross-bridges with greatly reduced detachment kinetics, resulting in a slower and less complete deactivation of thin filaments at the end of contractions" ([PMID: 25740846](https://pubmed.ncbi.nlm.nih.gov/25740846/)). *(Convergence inferred; each branch separately demonstrated)*
6. Failure to deactivate **results in** sustained residual tension and shortening of fetal muscle during the morphogenetic window, which **leads to** reduced fetal movement (decreased fetal movement HP:0001558 in 9/17). *(Inferred in humans from the clinical observation of reduced movement)*
7. Reduced fetal movement and sustained shortening **lead to** failure of normal joint cavitation and fixed congenital contractures of the distal limbs, face and neck. *(Demonstrated clinically; mechanism supported by [PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/), where mutations in MYH3 or MYH8 cause contractures and orofacial dysmorphism, "supporting the importance of muscle contractile activity and body movements in joint development and in shaping the form of the face during fetal development")*
8. In parallel, the affected muscle **undergoes** fibrous replacement: "White fibrous tissue within histologically normal muscle fibres and complete replacement of muscle by fibrous tissue, which behaves like tendinous tissue" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)), with nerves and spindles normal ([PMID: 4115001](https://pubmed.ncbi.nlm.nih.gov/4115001/)). *(Demonstrated histologically)*
9. The anatomical distribution **is determined by** which muscles express embryonic myosin longest, since developmental myosins "persist throughout adult stages in specialized muscles, such as the extraocular and jaw-closing muscles, and in the intrafusal fibers of the muscle spindles" ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)). *(Inferred: the correspondence between persistent-expression muscles and worst-affected muscles is strong but has not been tested directly)*
10. At birth, MYH3 **is silenced** (6.2 TPM against 1,068.0-3,692.8 for adult isoforms), which **results in** a static primary lesion and closes the therapeutic window for any agent acting on the mutant motor. *(Demonstrated: GTEx v8; clinically confirmed, "the contractures are most severe at birth and non-progressive", [PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/))*
11. **Secondary branch, axial.** Fixed contracture of axial muscle in a growing child **leads to** severe scoliosis in 85%, which **leads to** thoracic restriction, which **results in** restrictive lung disease, pulmonary and thoracic hypoplasia, and recurrent respiratory infection (33%). This is the mortality branch: autopsy in a 2-month-old who died 13 days after canthoplasty "demonstrated the hypoplasia of the lungs and thorax, atelectasis and bronchitis" ([PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/)). *(Demonstrated)*
12. **Secondary branch, craniofacial.** Microstomia, micrognathia, high-arched palate and short webbed neck **lead to** a difficult airway and feeding failure, which **result in** nasogastric feeding in 45% and gastrostomy in 17%, and contribute to anaesthetic or surgical complications in 50%. *(Demonstrated: [PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/), [PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/))*

```dot
digraph fss {
  rankdir=LR;
  "MYH3 missense\nde novo ~50%" -> "Substitution in\nmotor domain\n86-779";
  "Substitution in\nmotor domain\n86-779" -> "Assembly into\nfetal sarcomere";
  "Assembly into\nfetal sarcomere" -> "T178I\nP-loop 179-186";
  "Assembly into\nfetal sarcomere" -> "R672C/H\nactin site 656-678";
  "T178I\nP-loop 179-186" -> "ATP hydrolysis\nslowed 5-9x";
  "R672C/H\nactin site 656-678" -> "Detachment\ndelayed";
  "ATP hydrolysis\nslowed 5-9x" -> "Prolonged attached\nstate, failure\nto relax";
  "Detachment\ndelayed" -> "Prolonged attached\nstate, failure\nto relax";
  "Prolonged attached\nstate, failure\nto relax" -> "Reduced fetal\nmovement 53%" [style=dashed];
  "Reduced fetal\nmovement 53%" -> "Failed joint\ncavitation" [style=dashed];
  "Failed joint\ncavitation" -> "Fixed congenital\ncontractures";
  "Prolonged attached\nstate, failure\nto relax" -> "Fibrous replacement\nof muscle";
  "Fibrous replacement\nof muscle" -> "Fixed congenital\ncontractures";
  "Fixed congenital\ncontractures" -> "Scoliosis 85%";
  "Scoliosis 85%" -> "Thoracic restriction";
  "Thoracic restriction" -> "Restrictive lung\ndisease, death";
  "Fixed congenital\ncontractures" -> "Microstomia,\nmicrognathia";
  "Microstomia,\nmicrognathia" -> "Difficult airway,\nfeeding failure";
  "MYH3 silenced\nat birth 172-594x" -> "Static primary\nlesion, no\ndrug target";
}
```

{{figure:plot_2.png|caption=The recurrent FSS variants mapped onto the MYH3 domain architecture. Thr178 sits immediately N-terminal to the Walker A P-loop (GESGAGKT, residues 179-186) that coordinates ATP phosphates, and Arg672 lies inside the annotated actin-binding region 656-678. The two hotspots act on opposite halves of the same cross-bridge cycle.}}

### Detail by category

**Protein dysfunction.** UniProt P11055 feature table: myosin N-terminal SH3-like domain 33-82; motor domain 86-779; IQ domain 782-811 (light chain binding); coiled-coil rod 840-1933; nucleotide binding site 179-186; actin-binding regions 656-678 and 758-772. Sequence verification confirmed the wild-type identity of every residue in the allelic series: position 178 = T, 234 = A, 437 = F, 672 = R, 1149 = E, 1587 = L (6/6 match). Residues 174-190 read SILITGESGAGKTVNTK, placing the canonical Walker A motif at 179-186 with Thr178 immediately adjacent. Residues 656-678 read LNKLMSNLRTTHPHFVRCIIPNE, placing Arg672 inside the actin-binding region. <i class="fa-solid fa-triangle-exclamation"></i> These structural assignments are predictions from domain annotation; no solved structure of a mutant human MYH3 motor domain exists.

**Molecular pathways and cellular processes.** The affected pathway is the actomyosin cross-bridge cycle itself. No Wnt, MAPK, mTOR or PI3K-AKT involvement is reported. Relevant GO biological processes: muscle filament sliding GO:0030049, skeletal muscle contraction GO:0003009, sarcomere organization GO:0045214, face morphogenesis GO:0060325, embryonic limb morphogenesis GO:0030326. The last two are already annotated to MYH3 in UniProt and name exactly the two affected body regions. GO molecular functions: ATP hydrolysis activity GO:0016887, actin filament binding GO:0051015, ATP binding GO:0005524, calmodulin binding.

**Metabolic changes.** <i class="fa-solid fa-circle-xmark"></i> None reported. No alteration of energy, lipid or amino acid metabolism is documented. CHEBI entities relevant to the mechanism are the substrate and products of the motor, ATP (CHEBI:15422), ADP (CHEBI:16761) and phosphate (CHEBI:18367), and the triggering anaesthetic agents conventionally avoided, succinylcholine (CHEBI:9391) and halogenated volatile agents.

**Immune system involvement.** <i class="fa-solid fa-circle-xmark"></i> None. FSS has no autoimmune, immunodeficiency or chronic inflammatory component. Recurrent respiratory infection in 33% is mechanical, following thoracic restriction and impaired airway clearance.

**Tissue damage mechanism.** Fibrosis. The most constant pathological feature in arthrogryposis specimens was "a disorganization of the muscle fibres and fascicles by severe fibrosis" with nerves and spindles normal in all specimens ([PMID: 4115001](https://pubmed.ncbi.nlm.nih.gov/4115001/)). No oxidative stress, ischaemic or necrotic mechanism is documented.

**Molecular profiling.** <i class="fa-solid fa-triangle-exclamation"></i> No FSS-specific transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial dataset exists in GEO, ArrayExpress, PRIDE, MetaboLights or the Human Cell Atlas. The transcriptomic evidence used here is reference-tissue data from GTEx. No CRISPR or RNAi functional screen has been run on the FSS alleles.

{{figure:plot_3.png|caption=GTEx adult expression of MYH3 across 54 tissues. The median across all tissues is 3.15 TPM with a maximum of 17.2 TPM in testis, so no adult tissue shows meaningful embryonic myosin expression.}}

{{figure:plot_4.png|caption=Postnatal silencing of MYH3 in GTEx adult skeletal muscle. MYH3 at 6.2 TPM sits 172-fold below MYH2, 242-fold below MYH1 and 594-fold below MYH7, which explains the congenital non-progressive course and the absence of a postnatal drug target.}}

---

## 7. Anatomical structures affected

All UBERON and CL identifiers were resolved through EBI OLS4 and verified by canonical IRI lookup, since free-text search returned wrong-granularity terms for several anatomical concepts.

**Primary structures.**

| Structure | UBERON | Clinical correlate |
|---|---|---|
| Skeletal muscle tissue | UBERON:0001134 | the primary affected tissue |
| Face | UBERON:0001456 | mask-like facies, nasolabial folds |
| Mouth | UBERON:0000165 | microstomia |
| Orbicularis oris muscle | UBERON:0010933 | whistling-face appearance, pursed lips |
| Masseter muscle | UBERON:0001597 | jaw-closing, retains developmental myosin |
| Extraocular muscle (verified exemplars: superior oblique UBERON:0006321, medial rectus UBERON:0001602) | | strabismus 42% |
| Eyelid | UBERON:0001711 | blepharophimosis |
| Tongue | UBERON:0001723 | feeding and speech difficulty |
| Soft palate | UBERON:0001733 | high-arched palate |
| Mandible | UBERON:0001684 | micrognathia, H- or V-shaped chin defect |
| Forehead | UBERON:0008200 | |
| Neck | UBERON:0000974 | short webbed neck, contracture 88.9% |
| Limb | UBERON:0002101 | |
| Manus (hand) | UBERON:0002398 | windmill-vane hand |
| Pes (foot) | UBERON:0002387 | talipes equinovarus |
| Manual digit | UBERON:0002389 | camptodactyly, ulnar deviation |
| Tendon | UBERON:0000043 | fibrous tissue behaving as tendon |

<i class="fa-solid fa-triangle-exclamation"></i> UBERON:0001602 is medial rectus, not a generic extraocular muscle term. The two extraocular terms above are verified exemplars; a generic parent term was not confidently resolved.

**Secondary structures.** Vertebral column UBERON:0001130 (severe scoliosis 85%, [PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/)); thoracic cavity UBERON:0002224 and lung UBERON:0002048 (restrictive lung disease, pulmonary and thoracic hypoplasia at autopsy, [PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/), [PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/)).

**Body systems.** Musculoskeletal (primary), respiratory (secondary, mortality-generating), digestive (feeding failure), special sense organs (strabismus 42%, hearing impairment 30%), reproductive (cryptorchidism 41.7%). <i class="fa-solid fa-circle-xmark"></i> Cardiovascular, endocrine and nervous systems are not primarily affected; cognition is normal.

**Cell types.**

| Cell type | CL | Rationale |
|---|---|---|
| Skeletal muscle fiber | CL:0008002 | the affected effector cell |
| Fast muscle cell | CL:0000190 | the distal arthrogryposis genes "encode proteins of the contractile apparatus of fast twitch skeletal muscle fibers" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)) |
| Myoblast | CL:0000056 | developmental stage expressing MYH3 |
| Myotube | CL:0002372 | developmental stage expressing MYH3 |
| Skeletal muscle satellite cell | CL:0000594 | MYH3 is re-expressed during regeneration |
| Fibroblast | CL:0000057 | the fibrous replacement seen histologically ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)) |

**Subcellular compartments** (from UniProt P11055 GO-CC): myosin filament GO:0032982, muscle myosin complex GO:0005859, myosin II complex GO:0016460, sarcomere GO:0030017, cytosol GO:0005829.

**Lateralization.** Bilateral and broadly symmetric. Talipes equinovarus, camptodactyly with ulnar deviation and microstomia are described bilaterally across the case series, and no report retrieved describes unilateral or asymmetric FSS. Scoliosis is the one asymmetric feature, being by definition a lateral curvature, and it is secondary.

<i class="fa-solid fa-lightbulb"></i> The distribution is explained by expression biology. MYH3 is expressed throughout fetal skeletal muscle, so the restriction needs explaining. Two factors concentrate it: the orofacial and extraocular muscles retain developmental myosin into postnatal life and therefore experience the mutant motor longest, and the distal limb muscles are small and act across joints with little mechanical redundancy, so a modest relaxation deficit during the fetal movement window translates directly into a fixed contracture.

---

## 8. Temporal development

**Onset.** Congenital in every case. Prenatal onset is detectable from 18-20 weeks on anatomical ultrasound, and decreased fetal movement is reported in 9/17 (52.9%) with polyhydramnios in 29.4%. The onset pattern is chronic and intrauterine, with no acute phase.

**Progression.** The primary muscle lesion is static. "Typically, the contractures are most severe at birth and non-progressive" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), a statement independently explained by the GTEx finding that MYH3 is silenced postnatally. What progresses is the skeletal consequence: scoliosis develops and worsens with growth in 85%, carrying thoracic restriction behind it. Contractures can recur after surgical release, which is biomechanics and growth, not continuing myosin dysfunction. There is no staging system for FSS.

**Course and duration.** Chronic and lifelong. Not episodic, not relapsing-remitting, not degenerative.

**Remission.** <i class="fa-solid fa-circle-xmark"></i> No spontaneous remission. Treatment-induced improvement in function is achievable surgically and with physiotherapy, but the underlying anatomy does not revert.

**Critical periods.** <i class="fa-solid fa-clock"></i> The window of active pathogenesis is fetal myogenesis, the first and second trimesters, during which the mutant embryonic myosin is expressed and joint cavitation and facial form are established. This window is closed at birth and is not currently accessible to intervention. The postnatal critical periods are therapeutic: early craniofacial reconstruction and intensive physiotherapy in infancy and childhood, and spinal surveillance through the growth spurt.

---

## 9. Inheritance and population

**Prevalence.** Orphadata rd-epidemiology for ORPHA:2053 (retrieved programmatically): PrevalenceClass "<1 / 1 000 000", PrevalenceType "Point prevalence", PrevalenceGeographic "Worldwide", PrevalenceQualification "Class only", ValidationStatus "Validated". A second validated record gives PrevalenceType "Cases/families" with a mean value of 100.0, sourced to [PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) and PMID:23277889. Typology "Malformation syndrome". The anaesthesia literature agrees independently: FSS "is a congenital myopathy with a reported prevalence of less than 1 per 1 million" ([PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/)).

{{figure:plot_5.png|caption=Orphanet prevalence class for Freeman-Sheldon syndrome and the quantified natural history of the Stevenson strict-criteria cohort (N = 32), with Wilson 95% confidence intervals. Scoliosis at 85% and ambulation-assist dependence at 80% dominate the prognosis, and cognitive impairment is 0/32.}}

**Incidence.** <i class="fa-solid fa-circle-xmark"></i> Not available. FSS "is an exceedingly rare congenital disorder with an unspecified prevalence" ([PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/)). Orphanet assigns a prevalence band rather than a point estimate, and the supporting evidence is a count of published cases, so no incidence rate per 100,000 per year can be stated.

**Inheritance pattern.** Autosomal dominant. "SHS is inherited in an autosomal dominant pattern but about half the cases are sporadic" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)), i.e. de novo in the proband. The earliest systematic report describes the same pattern: FSS is "a rare genetic disease inherited as an autosomal dominant trait in some families but showing sporadic appearance in the majority of the reported cases" ([PMID: 856233](https://pubmed.ncbi.nlm.nih.gov/856233/)). That report also describes two affected children of normal consanguineous parents, suggesting a recessive form, which the modern MYH3 literature has since resolved into the CPSFS1B and recessive-DA arms of the allelic series.

**Penetrance and expressivity.** Reduced penetrance and variable expressivity. The distal arthrogryposes "are of variable expressivity and reduced penetrance" ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)). Two large Han Chinese DA2 families showed "incomplete penetrance and variable expressivity" ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)). The mildest documented expression is an adult family member with "isolated facial features consistent with FSS" and no limb contractures ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)).

<i class="fa-solid fa-triangle-exclamation"></i> **Counselling trap.** A parent can carry and transmit the allele while appearing unaffected on casual examination, so an apparently de novo case may be inherited from a minimally expressing parent. Parental examination with molecular testing, not pedigree inspection, settles this.

**Germline mosaicism.** Documented within the distal arthrogryposis group, where one MYBPC1 mutation was "introduced by germline mosacism" ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)). A recurrence risk of exactly zero therefore cannot be quoted to parents of a sporadic case; a small empiric risk should be stated and prenatal testing offered when the proband's variant is known.

**Genetic anticipation.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. FSS is not a repeat expansion disorder.

**Founder effects, consanguinity, carrier frequency.** <i class="fa-solid fa-circle-xmark"></i> No founder effect is reported for the dominant FSS alleles. Consanguinity is relevant only to the recessive MYH3 arm (CPSFS1B, recessive DA). Carrier frequency is not an applicable concept for a dominant de novo missense disorder, and the recurrent FSS alleles are absent from gnomAD.

**Population demographics.** No ethnic or geographic concentration is documented. Molecularly confirmed cases span sub-Saharan Africa ([PMID: 28584669](https://pubmed.ncbi.nlm.nih.gov/28584669/)), China ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/), [PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)), Europe and North America. <i class="fa-solid fa-circle-xmark"></i> No sex ratio and no age distribution can be stated, because the evidence base is case counts rather than population data. Survival to reproductive age in women is documented by two independent reports of pregnancy to caesarean delivery ([PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/), [PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/)).

---

## 10. Diagnostics

**Clinical criteria.** Diagnosis is clinical with molecular confirmation. The required features are "microstomia, whistling-face appearance (pursed lips), H or V-shaped chin defect, and prominent nasolabial folds" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)) together with two or more contractures of the hands and feet ([PMID: 26494722](https://pubmed.ncbi.nlm.nih.gov/26494722/)).

<i class="fa-solid fa-triangle-exclamation"></i> **Criteria are applied poorly in practice.** Of 73 individuals referred with a diagnosis of FSS, "Only 32 referred cases (approximately 40%) met diagnostic criteria for FSS" ([PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/)); the exact figure is 32/73 = 43.8% (Wilson 95% CI 33.0-55.2). Any FSS literature not using strict criteria or molecular confirmation is diluted by Sheldon-Hall syndrome and other distal arthrogryposes, which biases reported frequencies toward the milder end.

**Genetic testing.** Targeted MYH3 sequencing or exome sequencing. Diagnostic yield reaches 93% in clinically defined DA2A kindreds ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). Gene panels must be large: one recessive-DA study excluded 169 other arthrogryposis genes before accepting MYH3 ([PMID: 38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/)).

| Test | Utility in FSS |
|---|---|
| Single gene MYH3 sequencing | High when clinical criteria are strictly met; hotspot alleles are diagnostic |
| Arthrogryposis gene panel | High; required to separate FSS from TNNI2, TNNT3, TPM2, NALCN, ECEL1, RYR1, STAC3 causes |
| Whole exome sequencing | High; used in most recent cases including prenatal |
| Whole genome sequencing | Useful for the promoter-region hypomorphic allele c.-9+1G>A, which "might remain undetected by routine exome sequenc[ing]" ([PMID: 32902138](https://pubmed.ncbi.nlm.nih.gov/32902138/)) |
| Chromosomal microarray | <i class="fa-solid fa-circle-xmark"></i> No role |
| Karyotyping | <i class="fa-solid fa-circle-xmark"></i> No role |
| FISH | <i class="fa-solid fa-circle-xmark"></i> No role |
| Mitochondrial DNA testing | <i class="fa-solid fa-circle-xmark"></i> No role |
| Repeat expansion testing | <i class="fa-solid fa-circle-xmark"></i> No role |

**Prenatal diagnosis.** Feasible and documented in three independent reports. "Prenatal diagnosis by ultrasonography is feasible at 18-24 weeks of gestation" ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/)). A 19-week anatomical ultrasound showing deformities in more than two body areas prompted amniocentesis at 20 weeks, and "Complete fetal exome sequencing was a key factor in identifying the MYH3 gene mutation and confirmed that the deformities seen on ultrasound were associated with type 2A distal arthrogryposis" ([PMID: 38421226](https://pubmed.ncbi.nlm.nih.gov/38421226/)). Two novel MYH3 missense variants, c.1024T>G (p.Phe342Val) and c.3872A>C (p.Gln1291Pro), were characterised prenatally with distinct phenotypes ([PMID: 37705160](https://pubmed.ncbi.nlm.nih.gov/37705160/)). Abnormal fetal spinal segmentation and bone density on ultrasound directed WES to MYH3 in a further case ([PMID: 40600006](https://pubmed.ncbi.nlm.nih.gov/40600006/)).

**Imaging.** Prenatal ultrasound and fetal MRI detect scoliosis, vertebral fusion, joint developmental abnormalities and clubfoot ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). Postnatally, spine radiography is used for scoliosis surveillance and surgical planning.

**Biopsy and pathology.** <i class="fa-solid fa-circle-xmark"></i> **Muscle biopsy is not a diagnostic test for FSS.** The histology is non-specific: fibrous replacement of muscle with normal nerves and spindles ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/), [PMID: 4115001](https://pubmed.ncbi.nlm.nih.gov/4115001/)). It shows that the lesion is myogenic and not neurogenic, but cannot distinguish the arthrogryposis subtypes. In one prenatally diagnosed MYH3 case, western blot and pathological staining of skeletal muscle "did not indicate a significant change in the norm" ([PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)). Sequencing, not pathology, makes the diagnosis.

**Laboratory tests and biomarkers.** <i class="fa-solid fa-circle-xmark"></i> None. No biochemical biomarker, enzyme assay or metabolic screen exists for FSS. Creatine kinase is not reported as diagnostically useful. No FDA-listed biomarker. No omics-based diagnostic (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy) is available or in development.

**Electrophysiology.** EMG and nerve conduction studies have no established diagnostic role. They are consistent with a myopathic rather than neurogenic process, which the biopsy also shows.

**Differential diagnosis.**

| Condition | Gene | Distinguishing feature |
|---|---|---|
| Sheldon-Hall syndrome (DA2B) | MYH3, TNNI2, TNNT3 | Triangular facies with prominent nasolabial folds, no microstomia or H-shaped chin; milder |
| Distal arthrogryposis type 1 | MYH3 (F437I) and others | Clubfoot and mild hand contractures without facial involvement |
| CLIFAHDD | NALCN | Hypotonia and developmental delay; five individuals had been "putatively diagnosed with 'DA2A with severe neurological abnormalities'" ([PMID: 25683120](https://pubmed.ncbi.nlm.nih.gov/25683120/)) |
| Escobar variant multiple pterygium syndrome | CHRNG, recessive MYH3 | Pterygia; recessive MYH3 can mimic it ([PMID: 32902138](https://pubmed.ncbi.nlm.nih.gov/32902138/)) |
| CPSFS1A / 1B | MYH3 (in-frame indel / biallelic LoF) | Vertebral, carpal and tarsal fusions and pterygia, absent from FSS |
| Native American myopathy (CMYP13) | STAC3 | Cleft palate, ptosis, genuine malignant hyperthermia susceptibility ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)) |
| Distal arthrogryposis type 5D | ECEL1 | Knee extension contractures, overriding fingers ([PMID: 39681016](https://pubmed.ncbi.nlm.nih.gov/39681016/)) |
| RYR1-related FADS/AMC | RYR1 | Fetal akinesia deformation sequence, cores on biopsy ([PMID: 30652412](https://pubmed.ncbi.nlm.nih.gov/30652412/)) |
| Arthrogryposis multiplex congenita | heterogeneous | Proximal as well as distal joints |

<i class="fa-solid fa-lightbulb"></i> **Clean clinical discriminator.** FSS has normal cognition and normal tone. An infant with the contracture-plus-face pattern together with hypotonia and global developmental delay should be tested for NALCN rather than MYH3.

**Screening.** <i class="fa-solid fa-circle-xmark"></i> Newborn screening is not applicable: the phenotype is visible at birth and there is no presymptomatic treatment. Carrier screening is not applicable to a dominant de novo missense disorder. Cascade testing is appropriate within a family once the proband's variant is known.

---

## 11. Outcome and prognosis

The quantitative natural history rests on a single strict-criteria cohort of 32, with Wilson 95% confidence intervals computed here.

| Outcome | n/N | Frequency | Wilson 95% CI |
|---|---|---|---|
| Severe scoliosis | 27/32 | 85% | 68.2-93.1 |
| Ambulation-assist device required | 26/32 | ~80% | 64.7-91.1 |
| Anaesthetic and/or surgical complications | 16/32 | 50% | 33.6-66.4 |
| Nasogastric supplementary feeding in infancy | 14/32 | 45% | 28.2-60.7 |
| Strabismus | 13/32 | 42% | 25.5-57.7 |
| Hearing loss | 10/32 | 30% | 18.0-48.6 |
| Gastrostomy tube | 5/32 | 17% | 6.9-31.8 |
| <i class="fa-solid fa-circle-check"></i> Cognitive impairment | 0/32 | 0% | 0.0-10.7 |
| Referral accuracy (met strict criteria) | 32/73 | 43.8% | 33.0-55.2 |

Source: [PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/), which states: "Children walked by an average age of 19 months, but approximately 80% required ambulation-assist devices. An average of approximately 10 surgeries was performed on each child, and anesthetic and/or surgical complications were reported in 50% of individuals. All individuals were cognitively normal."

**Survival and mortality.** <i class="fa-solid fa-triangle-exclamation"></i> No survival rate, life expectancy figure or cohort mortality statistic exists for FSS. Survival to adulthood and to reproduction is documented ([PMID: 26494722](https://pubmed.ncbi.nlm.nih.gov/26494722/) describes a 29-year-old; [PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/) and [PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/) describe caesarean deliveries; [PMID: 26174733](https://pubmed.ncbi.nlm.nih.gov/26174733/) treated a woman at ages 24 and 28). The one documented death with autopsy is a 2-month-old boy who died 13 days after lateral canthoplasty: "Thirteen days after the operation he was found cyanotic and resuscitation was attempted but failed. Autopsy demonstrated the hypoplasia of the lungs and thorax, atelectasis and bronchitis" ([PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/)).

**Mortality mechanism.** Respiratory. The chain runs from congenital contracture of axial muscle to severe scoliosis in 85%, to thoracic restriction, to restrictive lung disease and pulmonary hypoplasia. This is the only part of the anatomy where damage progresses after birth, and it is what generates mortality. Restrictive lung disease secondary to scoliosis is a recognised complication ([PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/)).

**Morbidity.** A mean of approximately 10 surgeries per child, ambulation-assist dependence in 80%, feeding support in 45%, and sensory impairment (strabismus 42%, hearing loss 30%).

**Quality of life.** <i class="fa-solid fa-circle-xmark"></i> Unmeasured. No EQ-5D, SF-36 or PROMIS data.

**Prognostic factors.** Genotype is the one validated predictor: "Phenotypic severity varied significantly by genotype (P = 0.0055)" and "Individuals with p.T178I were the most severely affected with both facial contractures and congenital scoliosis" ([PMID: 25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/)). No prognostic biomarker exists.

### <i class="fa-solid fa-circle-xmark"></i> Malignant hyperthermia: a claim that does not hold

HPO annotates malignant hyperthermia HP:0002047 at 3/19 (15.8%), and nearly every FSS anaesthesia paper repeats the warning. The claim was tested and does not survive.

Across nine FSS anaesthesia reports retrieved ([PMID: 37438578](https://pubmed.ncbi.nlm.nih.gov/37438578/), [PMID: 35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/), [PMID: 32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/), [PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/), [PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/), [PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/), [PMID: 17122295](https://pubmed.ncbi.nlm.nih.gov/17122295/), [PMID: 16037204](https://pubmed.ncbi.nlm.nih.gov/16037204/), [PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/), [PMID: 10451140](https://pubmed.ncbi.nlm.nih.gov/10451140/)), no confirmed MH event occurred, including in cases using volatile agents. Richa and Yazbeck state the position directly: "Although an association with malignant hyperthermia has been suggested, this has not been confirmed" ([PMID: 18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/)). Hamilton and Sathyamoorthy separate the categories: challenges include "establishing IV access, intubating the trachea, risk of MH and MH-like symptoms, and postoperative pulmonary complications" ([PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/)).

The genetic counter-evidence is clean. A targeted search for arthrogryposis with genetically confirmed MH susceptibility returns only excitation-contraction coupling genes: STAC3 ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/), [PMID: 37626540](https://pubmed.ncbi.nlm.nih.gov/37626540/), [PMID: 36030003](https://pubmed.ncbi.nlm.nih.gov/36030003/), [PMID: 38378040](https://pubmed.ncbi.nlm.nih.gov/38378040/)), RYR1 ([PMID: 30652412](https://pubmed.ncbi.nlm.nih.gov/30652412/), [PMID: 29169929](https://pubmed.ncbi.nlm.nih.gov/29169929/)) and TPM2 ([PMID: 32092148](https://pubmed.ncbi.nlm.nih.gov/32092148/)), never MYH3. "STAC3 disorder, or Native American myopathy, is characterised by congenital myopathy, hypotonia, musculoskeletal and palatal anomalies, and susceptibility to malignant hyperthermia" ([PMID: 38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/)). MYH3 encodes a sarcomeric motor acting downstream of calcium release, with no annotated function in sarcoplasmic reticulum calcium handling, so there is no mechanistic route from an embryonic myosin mutation to uncontrolled calcium efflux. Reported "MH-like" episodes, masseter rigidity and rhabdomyolysis, are better explained by succinylcholine acting on already contractured, fibrotic muscle.

**Practical consequence.** Practice is unchanged: non-triggering total intravenous anaesthesia remains the prudent default given a myopathic phenotype and a 50% complication rate. The knowledge base should record MH susceptibility as **unconfirmed** and should not annotate FSS with an MH pharmacogenomic risk allele. The documented and quantified perioperative hazard is the airway: "Direct laryngoscopy and the insertion of a laryngeal mask airway were impossible due to microstomia with the limited opening as anticipated" ([PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/)), and one case required fibreoptic nasal intubation after failed Miller blade, GlideScope and laryngeal mask attempts ([PMID: 27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/)).

---

## 12. Treatment

<i class="fa-solid fa-circle-xmark"></i> **No disease-modifying therapy exists.** A ClinicalTrials.gov API v2 query for "MYH3" returned zero studies. Four FSS-specific registrations exist, all observational and none completed:

| NCT | Title | Status |
|---|---|---|
| NCT01307475 | Study of Quality of Life in Freeman-Sheldon Syndrome and Related Conditions | TERMINATED |
| NCT01144741 | Survey Study and Records Review of Treatment Outcomes in Freeman-Sheldon Syndrome | TERMINATED |
| NCT01306994 | Study of Resting and Exercising Body Functioning in Freeman-Sheldon Syndrome and Related Conditions | WITHDRAWN |
| NCT05419245 | (same survey protocol) | UNKNOWN |

Interventional trials relevant to the broader arthrogryposis population are devices and rehabilitation, not drugs: NCT06192134 (continuous passive motion device), NCT04789746 (physical fitness intervention), NCT01959581 and NCT02218593 (WREX movement-enhancing exoskeleton), NCT04798378 (NuroSleeve powered brace).

<i class="fa-solid fa-lightbulb"></i> **Why the pipeline is empty.** The mechanism explains it. MYH3 is silenced after birth (6.2 TPM against 1,068.0-3,692.8 for adult isoforms), so a postnatal drug aimed at the mutant motor has essentially no target. The postnatal disease is a fixed structural consequence, fibrous replacement of muscle and deformed joints, rather than ongoing myosin dysfunction. The window that is in principle actionable, fetal myogenesis, is not currently accessible.

**Pharmacotherapy.** <i class="fa-solid fa-circle-xmark"></i> None disease-modifying. Supportive only: analgesia and treatment of respiratory infection. Dexmedetomidine was used as an adjuvant for postoperative pain in an 8-year-old undergoing atrial septal defect closure, "contributing to adequate analgesia and early extubation without causing respiratory depression" ([PMID: 37438578](https://pubmed.ncbi.nlm.nih.gov/37438578/)).

**Pharmacogenomics.** <i class="fa-solid fa-circle-xmark"></i> No PharmGKB or CPIC entry. No validated MH pharmacogenomic annotation (see section 11). Agents avoided by convention rather than by confirmed genotype: succinylcholine, volatile halogenated agents, and dopamine antagonists ([PMID: 37438578](https://pubmed.ncbi.nlm.nih.gov/37438578/)).

**Gene therapy, cell therapy, RNA-based therapy, targeted therapy, immunotherapy.** <i class="fa-solid fa-circle-xmark"></i> None exists or is in development for FSS, for the expression-window reason above.

**Surgical and interventional.** The main active treatment.

| Intervention | Evidence | NCIT |
|---|---|---|
| Craniofacial reconstructive surgery | "Optimal care seems best achieved through a combination of early craniofacial reconstructive surgery and intensive physiotherapy for most other problems" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)) | Reconstructive Surgical Procedure NCIT:C15359 |
| Muscle-sparing lip reconstruction | "Using a muscle-sparing technique to reconstruct the upper and lower lips, better oral continence was achieved alongside markedly improved speech and an aesthetically pleasing result" ([PMID: 24225909](https://pubmed.ncbi.nlm.nih.gov/24225909/)) | Plastic Surgery NCIT:C15359 |
| Contracture release, clubfoot correction | Mean ~10 surgeries per child ([PMID: 16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/)) | Orthopedic Surgery NCIT:C15727 |
| Spinal deformity correction with preoperative halo traction | In CPSFS1B: halo-gravity traction 1 week plus halo-pelvic traction 7 weeks, then posterior Smith-Peterson osteotomy, correcting scoliosis from 100° to 54° and thoracic kyphosis from -35° to 11°, with satisfactory correction and regained activities of daily living at 2 years ([PMID: 40848153](https://pubmed.ncbi.nlm.nih.gov/40848153/)) | Orthopedic Surgery NCIT:C15727 |
| Non-operative passive manipulation | Performed without anaesthesia at ages 24 and 28: "To avoid possible FSS-associated complications of malignant hyperthermia and difficult intubation, and to reduce or eliminate need for surgery, we proceeded with passive manipulation without anaesthesia or sedation" ([PMID: 26174733](https://pubmed.ncbi.nlm.nih.gov/26174733/)) | Physical Therapy NCIT:C15415 |

<i class="fa-solid fa-triangle-exclamation"></i> Technique matters: "Operative procedures and techniques that do not account for the unique problems of the muscle and fibrous tissue replacement have poor clinical and functional outcomes" ([PMID: 30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/)).

**Supportive and rehabilitative.** Intensive physiotherapy for limb contractures (NCIT:C15415), occupational therapy (NCIT:C15316), speech therapy, and nutritional support (nasogastric feeding 45%, gastrostomy 17%). "Despite complexities and complications, early craniofacial surgery and aggressive physiotherapy for limb contractures can achieve excellent outcomes for patients" ([PMID: 26494722](https://pubmed.ncbi.nlm.nih.gov/26494722/)).

**Anaesthetic management.** The intervention with the clearest evidence base and the highest stakes, given a 50% complication rate.

| Approach | Case | Outcome |
|---|---|---|
| Laryngeal mask plus propofol/nitrous oxide, non-triggering, ilioinguinal block | 2-year-old, inguinal hernia repair ([PMID: 10451140](https://pubmed.ncbi.nlm.nih.gov/10451140/)) | Uneventful, no MH signs, same-day discharge |
| Folded laryngeal mask airway | ([PMID: 16037204](https://pubmed.ncbi.nlm.nih.gov/16037204/)) | Reported as successful |
| Combined spinal-epidural | child with difficult airway ([PMID: 17122295](https://pubmed.ncbi.nlm.nih.gov/17122295/)); parturient for caesarean ([PMID: 27016877](https://pubmed.ncbi.nlm.nih.gov/27016877/)) | Avoided airway instrumentation; difficult IV access and failure to identify the subarachnoid space reported |
| Fibreoptic nasotracheal intubation | 2-month-old after failed laryngoscopy and LMA ([PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/)) | Successful intubation; died 13 days postoperatively of respiratory causes |
| Non-triggering TIVA for open-heart surgery | 8-year-old, ASD closure ([PMID: 37438578](https://pubmed.ncbi.nlm.nih.gov/37438578/)) | Uncomplicated intubation despite microstomia; early extubation |

**Treatment algorithm.** Diagnose clinically against strict criteria and confirm by MYH3 sequencing or panel. Plan every anaesthetic in advance with a difficult-airway strategy including fibreoptic capability, non-triggering TIVA, and a plan for difficult venous access. Begin physiotherapy in infancy. Undertake craniofacial reconstruction early using muscle-sparing technique. Release limb contractures as function demands, accepting that recurrence with growth is expected. Monitor the spine through growth and intervene surgically for severe curves, considering preoperative traction for rigid deformity. Support feeding, and screen for strabismus and hearing loss. <i class="fa-solid fa-circle-xmark"></i> No combination therapy and no genotype-guided treatment exist, because there is no therapy to guide.

---

## 13. Prevention

**Primary prevention.** <i class="fa-solid fa-circle-xmark"></i> Not possible for de novo cases, which are roughly half of all FSS. For a known carrier parent, reproductive options prevent transmission: preimplantation genetic testing or prenatal diagnosis with the family variant.

**Secondary prevention.** Prenatal detection is the operative level. Ultrasound at 18-24 weeks with fetal exome sequencing identifies affected fetuses ([PMID: 19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/), [PMID: 38421226](https://pubmed.ncbi.nlm.nih.gov/38421226/)). "Prenatal ultrasound and fetal magnetic resonance imaging can reliably detect characteristic manifestations including scoliosis, joint developmental abnormalities, and clubfoot. Thus, regular prenatal surveillance plays a critical role in early disease identification" ([PMID: 40797438](https://pubmed.ncbi.nlm.nih.gov/40797438/)). This enables informed reproductive decisions and planned delivery with neonatal airway and respiratory support available.

**Tertiary prevention.** The level with the most to offer, since the secondary complications are the ones that kill and disable.

- Spinal surveillance through growth, to intervene before a curve becomes rigid and restricts the thorax.
- A planned anaesthetic strategy for every procedure, given a 50% complication rate and a mean of 10 surgeries per child.
- Respiratory care, including immunisation against influenza and pneumococcus and prompt treatment of lower respiratory infection, given 33% recurrent respiratory infection on a restrictive chest.
- Nutritional support to avoid growth failure from feeding difficulty.
- Screening and correction of strabismus (42%) and hearing loss (30%), both of which compound the functional burden in a child with normal cognition.

**Immunization.** Routine childhood schedule, with particular value from respiratory vaccines given restrictive lung disease. <i class="fa-solid fa-circle-xmark"></i> No disease-specific vaccine applies.

**Genetic counselling.** Recurrence risk is 50% for an affected parent and low but not zero for apparently unaffected parents of a sporadic case, because germline mosaicism is documented in this disease group ([PMID: 25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/)) and because a minimally expressing parent may carry the allele ([PMID: 23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/)). Parental molecular testing rather than examination settles the distinction. Prenatal molecular diagnosis is offered when the proband's variant is known. One reported CPSFS1A family used this pathway with selective termination after a genetically affected fetus was identified ([PMID: 32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/)).

**Behavioural and public health interventions, environmental interventions, prophylaxis.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. There is no modifiable environmental risk and no prophylactic medication.

---

## 14. Other species and natural disease

**Orthologs.** An Alliance of Genome Resources query for HGNC:7573 returned 13 orthologs across 7 species, ranked by concordant prediction methods.

| Species | NCBI Taxon | Gene | Database ID | Methods |
|---|---|---|---|---|
| *Homo sapiens* | 9606 | MYH3 | HGNC:7573 | reference |
| *Mus musculus* | 10090 | Myh3 | MGI:1339709 | 10/10, best score |
| *Rattus norvegicus* | 10116 | Myh3 | RGD:3138 | 10/10, best score |
| *Drosophila melanogaster* | 7227 | Mhc | FB:FBgn0264695 | 9, best score |
| *Caenorhabditis elegans* | 6239 | unc-54 (also myo-1, myo-2, myo-3, myo-5) | WB:WBGene00006789 | 8, best score |
| *Danio rerio* | 7955 | myhz1.2 | ZFIN:ZDB-GENE-070705-73 | 4 |
| *Xenopus tropicalis* | 8364 | LOC100495065 | | 7 |
| *Xenopus laevis* | 8355 | myh3.S, myh3.L | | |
| *Saccharomyces cerevisiae* | 4932 | MYO1 | SGD:S000001065 | 7 |

The gene is conserved from yeast to human, which is expected for the myosin II motor.

**Natural disease in other species.** <i class="fa-solid fa-circle-xmark"></i> **None.** OMIA has no Freeman-Sheldon or MYH3 entry. No naturally occurring MYH3 disease is documented in companion animals, livestock or wildlife.

**Breed.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. No VBO identifier applies, because no breed-associated MYH3 disease exists.

**Veterinary relevance.** <i class="fa-solid fa-circle-xmark"></i> None.

**Comparative pathology.** The only comparative pathology available is experimental, from transgenic Drosophila carrying orthologous DA substitutions, covered in section 15.

**Transmission.** <i class="fa-solid fa-circle-xmark"></i> Not applicable. FSS is a germline Mendelian condition with no zoonotic potential and no cross-species susceptibility.

---

## 15. Model organisms

<i class="fa-solid fa-triangle-exclamation"></i> **Model availability is the largest reagent gap in FSS research.**

**The only genetic disease models are invertebrate.** Transgenic *Drosophila melanogaster* express the orthologous DA1 (F437I) and DA2B (A234T) substitutions in Mhc: "We produced the first models of myosin-based DA1 (F437I) and DA2B (A234T) using transgenic Drosophila melanogaster and performed an integrative analysis of the effects of the mutations" ([PMID: 32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/)). The flies reproduced the human severity ordering, with "DA2B flies showed dramatically stronger phenotypic defects compared to DA1 flies, mirroring the human condition", and homozygotes worse than heterozygotes. Measured defects: myofibril assembly and stability problems, reduced power output, increased stiffness and force, reduced myosin ATPase activity, reduced in vitro actin motility, and evidence for an enhanced actin-affinity mechanism. The paper states the gap that motivated it: "As models of DA1 and DA2B do not exist, their disease mechanisms are poorly understood."

**Why Drosophila works.** The fly has a single muscle myosin heavy chain gene, so a knock-in allele is not diluted by paralogues. This gives a clean readout of cross-bridge kinetics in vivo.

**Model limitations.** <i class="fa-solid fa-circle-xmark"></i> Drosophila cannot model craniofacial morphogenesis, joint cavitation, scoliosis or fibrous muscle replacement, which are the clinically dominant features of FSS. It also models DA1 and DA2B, not FSS itself (DA2A); no fly carrying the orthologous T178I or R672C/H has been reported.

**No mammalian model of FSS exists.** PubMed searches for a Myh3 mouse model of arthrogryposis returned no results. <i class="fa-solid fa-circle-question"></i> No Myh3 knock-in mouse carrying R672C or T178I with a characterised contracture phenotype is published, and the IMPC/KOMP resources hold no FSS-relevant conditional allele.

**Human-derived and in vitro systems** carry the mechanistic evidence instead:

| System | Finding | PMID |
|---|---|---|
| Recombinant human embryonic myosin motor domain (in vitro) | ATP hydrolysis slowed 5-9 fold, ATPase Vmax reduced 2-35 fold for R672H, R672C, T178I | [26945064](https://pubmed.ncbi.nlm.nih.gov/26945064/) |
| Permeabilized single muscle cells and isolated myofibrils from two adult R672C carriers (human ex vivo) | Reduced specific force, prolonged time to relaxation, elevated residual force, longer slower initial relaxation phase | [25740846](https://pubmed.ncbi.nlm.nih.gov/25740846/) |
| Fetal skeletal muscle from a prenatally diagnosed CPSFS1A case (human ex vivo) | Western blot and pathological staining showed no significant abnormality, a notable negative | [32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/) |

<i class="fa-solid fa-circle-xmark"></i> No iPSC-derived myotube model, no organoid model and no FSS patient cell line in Cellosaurus is reported.

**Model databases.** MGI (Myh3 MGI:1339709), RGD (RGD:3138), ZFIN, FlyBase (Mhc FBgn0264695), WormBase, SGD, IMSR, EMMA, MMRRC, Alliance of Genome Resources.

---

## Mechanistic model and interpretation

Three facts, taken together, account for almost everything clinically observable in FSS.

**Fact 1: the mutation damages one motor, not the gene dose.** The gene tolerates heterozygous loss (130 LoF alleles in gnomAD, pLI 1.06e-18), biallelic loss causes a different disease, and the mutant motor still cycles. What the mutation does is make a fraction of the cross-bridges in a fetal sarcomere slow to let go.

**Fact 2: two hotspots, two halves of one cycle.** This resolved an apparent inconsistency. All three common alleles slow the ATPase, yet they do it by acting on different half-reactions. Thr178 sits one residue before the Walker A P-loop that coordinates the ATP phosphates, so T178I disturbs nucleotide binding and the hydrolysis step directly, which fits its position as the most severe genotype (facial contractures plus congenital scoliosis). Arg672 lies in the actin-binding surface, so R672C/H raises actin affinity in the post-hydrolysis state and delays detachment, which fits the elevated residual force measured in patient muscle. One clinical endpoint, two routes.

**Fact 3: the gene switches off at birth.** This single fact does four jobs. It explains why the muscle lesion is static and the course orthopaedic. It explains why there is no drug pipeline, because no postnatal target exists. It explains the orofacial and ocular predominance, because the worst-affected muscles (orbicularis oris, masseter, extraocular) are precisely those documented to retain developmental myosin postnatally. And it locates the only window in which a molecular therapy could act, fetal myogenesis, which is not currently accessible.

| Observation | Explained by |
|---|---|
| Contractures present and maximal at birth, non-progressive | Fetal expression window closes at birth (GTEx 172-594 fold silencing) |
| Orofacial and extraocular predominance | Persistent developmental myosin in exactly those muscles ([PMID: 26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/)) |
| Distal limb predominance | Small muscles with little mechanical redundancy across joints |
| Normal cognition 32/32 | MYH3 is a skeletal muscle gene with no neural function |
| Scoliosis 85% and progressive | Fixed axial contracture deforms a growing spine (secondary, mechanical) |
| Mortality from restrictive lung disease | Scoliosis leads to thoracic restriction ([PMID: 12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/)) |
| 50% anaesthetic and surgical complications | Microstomia and micrognathia create a predictably difficult airway |
| Zero drug trials | No postnatal target after silencing |
| Recessive MYH3 gives skeletal fusions, FSS does not | Quantitative protein deficit disturbs vertebral, carpal and tarsal segmentation ([PMID: 35484034](https://pubmed.ncbi.nlm.nih.gov/35484034/)) |
| MH susceptibility never confirmed | MYH3 acts downstream of calcium release, unlike STAC3, RYR1, TPM2 |

---

## Evidence base

| PMID | Role in this report | Evidence type |
|---|---|---|
| [25256237](https://pubmed.ncbi.nlm.nih.gov/25256237/) | Mutational spectrum: 43/46 (93%) kindreds MYH3-positive, three alleles explain 39/43 (91%); severity by genotype P = 0.0055, T178I most severe | Human clinical, N = 46 kindreds |
| [26945064](https://pubmed.ncbi.nlm.nih.gov/26945064/) | Kinetics of all three common FSS alleles: hydrolysis slowed 5-9 fold, Vmax 2-35 fold | In vitro, recombinant human protein |
| [25740846](https://pubmed.ncbi.nlm.nih.gov/25740846/) | R672C patient muscle: reduced force, prolonged relaxation, elevated residual force, explained by cross-bridges with greatly reduced detachment kinetics | Human ex vivo, 2 carriers |
| [32799913](https://pubmed.ncbi.nlm.nih.gov/32799913/) | First genetic animal model of the MYH3 series; DA2B worse than DA1, mirroring humans; enhanced actin affinity mechanism | Model organism, Drosophila |
| [35484034](https://pubmed.ncbi.nlm.nih.gov/35484034/) | Biallelic LoF gives lethal CPSFS1B; minigene assay shows near-complete loss of full-length transcript. Establishes that FSS is not haploinsufficiency | Human clinical plus functional, 3 fetuses |
| [26180627](https://pubmed.ncbi.nlm.nih.gov/26180627/) | Developmental myosins disappear shortly after birth but persist in extraocular, jaw-closing and spindle fibres; links contractile activity to joint and face morphogenesis | Review, developmental biology |
| [16510655](https://pubmed.ncbi.nlm.nih.gov/16510655/) | The only strict-criteria natural history cohort (N = 32 of 73 referred): scoliosis 85%, ambulation aids 80%, complications 50%, cognition normal in all | Human clinical, N = 32 |
| [30630514](https://pubmed.ncbi.nlm.nih.gov/30630514/) | Diagnostic criteria, fibrous replacement histology, standard of care, normal cognition; introduces the Freeman-Burian name | Review, craniofacial |
| [19309503](https://pubmed.ncbi.nlm.nih.gov/19309503/) | Inheritance (AD, ~half sporadic), non-progressive course, prenatal ultrasound window 18-24 weeks, fast-twitch gene family | Review |
| [23850728](https://pubmed.ncbi.nlm.nih.gov/23850728/) | Genetic heterogeneity: strict-criteria FSS family with TNNI2 p.I165F and no MYH3 variant; adult with isolated facial contractures; variable expressivity and reduced penetrance | Human clinical, 1 family |
| [12134659](https://pubmed.ncbi.nlm.nih.gov/12134659/) | Failed laryngoscopy and LMA due to microstomia; death at 13 days post-canthoplasty with autopsy showing pulmonary and thoracic hypoplasia | Human clinical, case |
| [18361019](https://pubmed.ncbi.nlm.nih.gov/18361019/) | States directly that the MH association has not been confirmed | Human clinical, case |
| [27111982](https://pubmed.ncbi.nlm.nih.gov/27111982/) | Enumerates perioperative hazards and separates MH from MH-like symptoms | Human clinical, case |
| [38824262](https://pubmed.ncbi.nlm.nih.gov/38824262/) | Genetically confirmed MH with arthrogryposis maps to STAC3, an excitation-contraction coupling gene, not MYH3 | Human clinical, case series |
| [25683120](https://pubmed.ncbi.nlm.nih.gov/25683120/) | Five individuals putatively diagnosed with "DA2A with severe neurological abnormalities" had NALCN variants; establishes the differential | Human clinical |
| [32902138](https://pubmed.ncbi.nlm.nih.gov/32902138/) | Recessive MYH3 mimics Escobar variant MPS; hypomorphic promoter allele may be missed by routine exome | Human clinical, 4 patients |
| [32767732](https://pubmed.ncbi.nlm.nih.gov/32767732/) | CPSFS1A five-generation family; negative western blot and pathology in affected fetal muscle | Human clinical plus functional |
| [38856159](https://pubmed.ncbi.nlm.nih.gov/38856159/) | First biallelic MYH3 distal arthrogryposis without CPSFS features; 169 arthrogryposis genes excluded | Human clinical, 2 sibs |
| [38421226](https://pubmed.ncbi.nlm.nih.gov/38421226/) | Prenatal pathway: 19-week ultrasound, amniocentesis at 20 weeks, fetal exome identified MYH3 | Human clinical, case |
| [4115001](https://pubmed.ncbi.nlm.nih.gov/4115001/) | Severe fibrosis disorganizing muscle fibres and fascicles as the most constant feature, with normal nerves and spindles | Human pathology |
| [26174733](https://pubmed.ncbi.nlm.nih.gov/26174733/) | Non-operative passive manipulation at 24 and 28 years, chosen explicitly to avoid anaesthesia | Human clinical, case |
| [24225909](https://pubmed.ncbi.nlm.nih.gov/24225909/) | Muscle-sparing lip reconstruction improved oral continence and speech | Human clinical, case |
| [40848153](https://pubmed.ncbi.nlm.nih.gov/40848153/) | Halo traction then Smith-Peterson osteotomy corrected scoliosis 100° to 54° in CPSFS1B | Human clinical, case |
| [25679999](https://pubmed.ncbi.nlm.nih.gov/25679999/) | Incomplete penetrance and variable expressivity in two large DA2 families; germline mosaicism documented | Human clinical, 2 families |
| [28584669](https://pubmed.ncbi.nlm.nih.gov/28584669/) | De novo c.2015G>A (p.Arg672His), first molecularly confirmed case from sub-Saharan Africa | Human clinical, case |
| [32008616](https://pubmed.ncbi.nlm.nih.gov/32008616/), [35141063](https://pubmed.ncbi.nlm.nih.gov/35141063/) | Independent confirmation that prevalence is below 1 per million and otherwise unspecified | Human clinical, reviews |
| [856233](https://pubmed.ncbi.nlm.nih.gov/856233/) | Early report of dominant inheritance with mostly sporadic occurrence, and a possible recessive form | Human clinical, historical |

Databases queried programmatically: EBI OLS4 (MONDO, UBERON, CL, GO), Orphadata rd-epidemiology and rd-cross-referencing, NCBI E-utilities (ClinVar), gnomAD v4 GraphQL, GTEx portal v2, UniProt REST (P11055), MyGene.info, ontology.jax.org (HPO), Alliance of Genome Resources, ClinicalTrials.gov API v2, Human Protein Atlas.

---

## Hypotheses: supported and refuted

<i class="fa-solid fa-circle-check"></i> **Supported: FSS acts by a dominant-negative mechanism, not haploinsufficiency.** gnomAD shows 130 observed heterozygous LoF alleles (o/e 0.546, pLI 1.06e-18) against missense constraint Z = 4.57. Biallelic nulls cause recessive CPSFS1B. The mutant motor still cycles in vitro. Three independent lines, one conclusion.

<i class="fa-solid fa-circle-check"></i> **Supported: the two hotspots act on different halves of the cross-bridge cycle.** Thr178 abuts the Walker A P-loop at 179-186; Arg672 lies inside actin-binding region 656-678. Kinetics match: all alleles slow hydrolysis, while R672C specifically shows impaired detachment and elevated residual force in patient muscle. <i class="fa-solid fa-triangle-exclamation"></i> The structural assignment is from domain annotation, not a solved mutant structure.

<i class="fa-solid fa-circle-check"></i> **Supported: postnatal MYH3 silencing explains the static course and the absent drug pipeline.** GTEx shows 6.2 TPM against 1,068.0-3,692.8 for adult isoforms (172-594 fold). Clinically, contractures are maximal at birth and non-progressive. ClinicalTrials.gov returns zero drug trials.

<i class="fa-solid fa-circle-check"></i> **Supported: the anatomical distribution tracks persistent developmental myosin expression.** The worst-affected muscles (orbicularis oris, masseter, extraocular) are those documented to retain developmental myosin postnatally. <i class="fa-solid fa-triangle-exclamation"></i> This correspondence is strong but has not been tested directly in a model.

<i class="fa-solid fa-circle-xmark"></i> **Refuted: malignant hyperthermia susceptibility is an established feature of FSS.** No confirmed MH event across nine anaesthesia reports including volatile-agent exposures. Genetically confirmed MH with arthrogryposis maps to STAC3, RYR1 and TPM2, never MYH3, which acts downstream of calcium release. The anaesthesia literature itself says the association "has not been confirmed". Record as unconfirmed; practice unchanged.

<i class="fa-solid fa-circle-xmark"></i> **Refuted: FSS is a progressive myopathy.** The muscle lesion is static after birth. What progresses is scoliosis, a mechanical consequence of a fixed contracture acting on a growing spine.

<i class="fa-solid fa-circle-xmark"></i> **Refuted: muscle biopsy is diagnostically useful in FSS.** The histology is non-specific fibrous replacement with normal nerves and spindles, and in one MYH3 case the muscle appeared normal by western blot and staining. Sequencing makes the diagnosis.

<i class="fa-solid fa-scale-balanced"></i> **Downgraded: FSS is a pure single-gene disorder.** The 93% MYH3 yield leaves a real remainder. One family meeting strict criteria carried TNNI2 p.I165F with no MYH3 variant.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **No FSS-specific omics dataset exists.** No patient transcriptome, proteome, metabolome, single-cell or spatial dataset is deposited in GEO, ArrayExpress, PRIDE, MetaboLights or the Human Cell Atlas. All expression evidence in this report is reference-tissue data from GTEx and the Human Protein Atlas, which describes normal adult biology rather than disease.

<i class="fa-solid fa-triangle-exclamation"></i> **No experimental structure of human MYH3 exists.** The P-loop and actin-interface assignments are predictions from the UniProt feature table and sequence verification. They are consistent with every published kinetic measurement but are not structurally demonstrated for the mutant protein.

<i class="fa-solid fa-triangle-exclamation"></i> **No vertebrate model of FSS exists.** Causal chain steps 5 to 7 (convergence on a prolonged attached state, reduced fetal movement, failed joint cavitation) and step 9 (distribution by persistent expression) are inferred rather than demonstrated in a vertebrate. The Drosophila models carry DA1 and DA2B alleles, not the FSS hotspots.

<i class="fa-solid fa-triangle-exclamation"></i> **Prognosis rests on one cohort of 32, published in 2006.** All frequency estimates have wide Wilson intervals (scoliosis 85%, CI 68.2-93.1). There is no survival analysis, no life expectancy figure and no cohort mortality statistic. The 43.8% referral accuracy in that same cohort means the wider literature is diluted by misdiagnosed cases.

<i class="fa-solid fa-triangle-exclamation"></i> **Quality of life is entirely unmeasured.** The only registered QoL study was terminated. No EQ-5D, SF-36 or PROMIS data exist for FSS.

<i class="fa-solid fa-triangle-exclamation"></i> **Epidemiology is class-level, not measured.** Orphanet assigns a prevalence band (<1/1,000,000) supported by a count of roughly 100 published cases. No incidence rate, sex ratio, age distribution or geographic concentration can be stated, and the absence of a dedicated ICD code blocks any administrative-data approach.

<i class="fa-solid fa-triangle-exclamation"></i> **The MH frequency annotation is likely to be an artefact.** HPO carries malignant hyperthermia at 3/19 (15.8%) with a wide CI of 5.5-37.6, derived from reports that describe MH-like episodes rather than confirmed MH. The knowledge base should carry the uncertainty with the number.

---

## Proposed follow-up experiments and actions

<i class="fa-solid fa-flask"></i> **Build a conditional Myh3 knock-in mouse carrying R672C or T178I.** This is the single missing reagent. It would test whether reduced fetal movement and failed joint cavitation (the inferred steps 5-7) occur as predicted, whether the contracture phenotype is reversible within a fetal window, and whether the orofacial and distal limb distribution follows persistent expression. An inducible system would let the mutant allele be switched off at defined gestational ages to map the critical period directly.

<i class="fa-solid fa-dna"></i> **Solve or model the mutant motor domain structure.** Cryo-EM of the R672C actomyosin complex in the post-hydrolysis state would test the enhanced-actin-affinity prediction directly, and a structure of T178I with bound nucleotide would test the P-loop prediction. AlphaFold3 complex prediction with ATP and actin is a cheaper first pass.

<i class="fa-solid fa-chart-column"></i> **Run a prospective natural history study with molecular confirmation.** The 2006 cohort predates routine MYH3 sequencing, so 43.8% of referrals were misdiagnosed. A genotype-confirmed cohort would give frequencies free of that dilution, allow genotype-stratified prognosis (T178I versus R672C versus R672H), and supply the survival data that does not currently exist.

<i class="fa-solid fa-heart-pulse"></i> **Measure quality of life with a validated instrument.** PROMIS or EQ-5D in a genotype-confirmed cohort, stratified by ambulation status and number of surgeries. The craniofacial literature has a registered systematic review protocol for psychosocial outcomes (PROSPERO CRD42018093021) that this would feed.

<i class="fa-solid fa-dna"></i> **Curate the MYH3 hotspot alleles formally through ClinGen.** With 980 VUS against 165 pathogenic and likely pathogenic records, an expert panel specification of ACMG criteria for MYH3 would reduce the VUS burden for the rest of the gene and codify the rule that heterozygous truncating variants are not causal for FSS.

<i class="fa-solid fa-vial"></i> **Generate patient iPSC-derived myotubes carrying the FSS hotspots.** Fetal myotubes express MYH3, so an iPSC model would recreate the only cell state in which the disease is active, allowing direct measurement of relaxation kinetics in a human cellular context and giving a platform on which a small-molecule screen could at least be attempted.

<i class="fa-solid fa-magnifying-glass"></i> **Resolve the non-MYH3 fraction of strict FSS.** Roughly 7% of strictly defined DA2A kindreds have no MYH3 variant. Genome sequencing of this group, including non-coding and promoter regions given the precedent of the hypomorphic c.-9+1G>A allele, would determine whether these are missed MYH3 variants or genuinely different genes beyond TNNI2.


## Artifacts

- [OpenScientist final report](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](Freeman-Sheldon_Syndrome-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 48 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 43 |
| Quoted claims found in source | 41 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 48 |
| On topic | 13 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32902138` *(abstract only)*: "might remain undetected by routine exome sequenc[ing]"
  - closest text in source: "Our findings underline the importance of analyzing MYH3 in the differential diagnosis of EVMPS, particularly as the hypomorphic MYH3 variant might remain undetected by routine exome sequencing."
- `PMID:32902138` *(abstract only)*: "might remain undetected by routine exome sequenc[ing]"
  - closest text in source: "Our findings underline the importance of analyzing MYH3 in the differential diagnosis of EVMPS, particularly as the hypomorphic MYH3 variant might remain undetected by routine exome sequencing."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:31133050` (3 mentions) - Epidemiology, prevention, diagnosis, treatment, and outcomes for psychosocial problems in patients and families affected by non-intellectually impairing craniofacial malformation conditions: a systematic review protocol of qualitative data.
  - shared terms: normal
- `PMID:27016877` (9 mentions) - Anesthetic considerations in a parturient with Freeman-Sheldon syndrome.
  - shared terms: none

Weighed against this report's own most characteristic terms: `fss`, `myh3`, `class`, `fa-solid`, `muscle`, `fa-circle-xmark`, `contracture`, `disease`, `allele`, `scoliosis`, `gene`, `motor`, `normal`, `confirmed`, `fetal`, `myosin`, `arthrogryposis`, `documented`, `joint`, `exist`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 88 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 44 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008675` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Freeman-Sheldon syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002398` (1 mention) - the report calls it "Manus (hand)"; UBERON calls it **manus**
- `UBERON:0002387` (1 mention) - the report calls it "Pes (foot)"; UBERON calls it **pes**, and lists "foot" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:2053` - called "Orphanet", "retrieved programmatically"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `RGD`, `SGD`.