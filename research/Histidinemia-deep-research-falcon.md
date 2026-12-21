---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-11T19:54:16.309803'
end_time: '2026-12-11T20:04:41.172065'
duration_seconds: 624.86
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Histidinemia
  mondo_id: MONDO:0009345
  category: Mendelian
  causal_genes: HAL
  omim_id: OMIM:235800
  synonyms: HIS deficiency; Hal deficiency; Histidinuria; histidase deficiency; histidine
    ammonia-lyase deficiency; hyperhistidinemia
provider_config:
  trajectory_id: 6f24c757-9bec-4a3c-ace4-8e9caa8fb597
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 6f24c757-9bec-4a3c-ace4-8e9caa8fb597
trajectory_id: 6f24c757-9bec-4a3c-ace4-8e9caa8fb597
answer_status: successful
citation_count: 68
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009345
    reported_labels:
    - Knowledge-base identifiers
    ontology_label: histidinemia
  unresolvable_prefixes:
  - OMIM
  - Taxonomy
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Histidinemia-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Histidinemia-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000062 Figure 4, panels c, d, and e, present
    the findings related to histidinemia. Panel c displays the metabolic pathway where
    histidine '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Histidinemia
- **MONDO ID:** MONDO:0009345 (if available)
- **Causal gene(s):** HAL
- **OMIM:** OMIM:235800
- **Synonyms:** HIS deficiency; Hal deficiency; Histidinuria; histidase deficiency; histidine ammonia-lyase deficiency; hyperhistidinemia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Histidinemia** covering all of the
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

# Histidinemia: disease-characteristics research report

**Scope and evidence standard.** Histidinemia is the autosomal-recessive biochemical disorder caused by deficiency of **HAL**, which encodes histidine ammonia-lyase (*histidase*). This report concerns **MONDO:0009345 / OMIM:235800**, not another disorder involving histidine or another gene. The strongest evidence establishes persistently increased histidine and altered histidine catabolism; whether histidinemia itself ordinarily causes clinical illness is a separate question. Longitudinal newborn-screened cohorts suggest that it usually does not. The information below combines **aggregated disease identifiers** with specifically identified human cohorts and experiments; it is **not** an analysis of an individual patient’s electronic health record (EHR). (OpenTargets Search: histidinemia-HAL, lam1996histidinaemiaabenign pages 1-2, yu2015associationofrare pages 1-2)

The following evidence matrix puts the main quantitative findings in context. (lam1996histidinaemiaabenign pages 1-2, yu2015associationofrare pages 2-3, barresi2011increasedsensitivityof pages 1-2, coene2018nextgenerationmetabolicscreening pages 13-14)

| Domain | Key quantitative finding | Evidence type and key source | Interpretation / caveat |
|---|---|---|---|
| Epidemiology / natural history | Northwest England screening identified 108 infants; 104 patients were followed prospectively, with an estimated incidence of **1:11,083**. | Human newborn-screened cohort; Lam et al., 1996, DOI: [10.1136/adc.74.4.343](https://doi.org/10.1136/adc.74.4.343) (lam1996histidinaemiaabenign pages 1-2) | Strongest longitudinal human evidence; supports a predominantly benign biochemical phenotype, but incidence may vary by population and historical screening method. |
| Treatment / neurodevelopment | **47** children received a low-histidine diet and **57** did not; only **2/104 (1.9%)** raised intellectual-development concerns. DQ/IQ did not correlate with histidine, and diet showed no benefit. | Human prospective comparison; Lam et al., 1996, DOI: [10.1136/adc.74.4.343](https://doi.org/10.1136/adc.74.4.343) (lam1996histidinaemiaabenign pages 2-3, lam1996histidinaemiaabenign pages 3-4) | Not randomized; treated children initially had higher histidine. Evidence does **not** support routine dietary histidine restriction. |
| Diagnostic biochemistry | Historical cohort diagnosis required persistent plasma histidine **>0.3 mmol/L**, plus urinary histidine and imidazole metabolites; reference plasma histidine was **0.061–0.119 mmol/L**. | Human clinical laboratory criteria; Lam et al., 1996, DOI: [10.1136/adc.74.4.343](https://doi.org/10.1136/adc.74.4.343) (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3) | Historical threshold, not a universally standardized modern criterion; biochemical confirmation should be paired with biallelic **HAL** variant analysis when clinically relevant. |
| Human population genetics | Among **1,152** African-American participants, **24 heterozygous** HAL loss-of-function carriers had a **29.7%** higher geometric-mean histidine level; variants explained **4.8%** of variance. | Human exome–metabolite association; Yu et al., 2015, DOI: [10.1161/CIRCGENETICS.114.000697](https://doi.org/10.1161/CIRCGENETICS.114.000697) (yu2015associationofrare pages 2-3) | Demonstrates dosage-sensitive biochemical effects in carriers, **not** dominant histidinemia or proof that a single allele causes clinical disease. |
| Emerging metabolomics | In plasma from a **single histidinemia case**, histidine was **6.9-fold** increased and a candidate imidazole-lactate feature was **13.6-fold** increased versus controls. | Human untargeted LC-QTOF study; Coene et al., 2018, DOI: [10.1007/s10545-017-0131-6](https://doi.org/10.1007/s10545-017-0131-6) (coene2018nextgenerationmetabolicscreening pages 11-13, coene2018nextgenerationmetabolicscreening pages 13-14, coene2018nextgenerationmetabolicscreening media 85403a89) | Candidate imidazole lactate lacked reference-standard or orthogonal confirmation; 2024 reviews recapitulate this **2018** result rather than reporting a new discovery. |
| Experimental models | Histidinemic mice had **410-fold** higher stratum-corneum histidine, approximately **0.1-fold** normal urocanate, and about **40%** more UVB-induced cyclobutane pyrimidine dimers; topical urocanate reduced damage. Separate murine HAL cDNA transfer restored histidase activity toward normal. | Mouse studies; Barresi et al., 2011, DOI: [10.1038/jid.2010.231](https://doi.org/10.1038/jid.2010.231); Mellor et al., 2004, DOI: [10.1111/j.1478-3231.2004.0929.x](https://doi.org/10.1111/j.1478-3231.2004.0929.x) (barresi2011increasedsensitivityof pages 1-2, barresi2011increasedsensitivityof pages 3-4, barresi2011increasedsensitivityof pages 2-3, mellor2004characteristicsofmurine pages 1-2) | Establishes urocanate-dependent photoprotection and experimental biochemical rescue in mice; human photosensitivity and clinical benefit from gene transfer remain unproven. |


*Table: Compact evidence matrix summarizing the principal human clinical, biochemical, genetic, metabolomic, and animal-model findings for HAL-associated histidinemia. Human observations are explicitly separated from experimental mouse evidence and unvalidated biomarker findings.*

## 1. Disease information and identifiers

**Definition.** Histidinemia, also spelled *histidinaemia*, is an inherited defect in the first major step of histidine degradation: histidase converts L-histidine to trans-urocanate and ammonia. Deficiency produces **hyperhistidinemia**, **histidinuria**, and excess urinary imidazole metabolites. *Histidinemia* denotes the inherited condition; *hyperhistidinemia* can also describe a laboratory finding and should not, alone, be taken as molecular confirmation. “Histidase deficiency,” “histidine ammonia-lyase deficiency,” and “HAL deficiency” are more specific synonyms. Historical terminology includes “HIS deficiency.” (lam1996histidinaemiaabenign pages 1-2, coene2018nextgenerationmetabolicscreening pages 11-13, mellor2004characteristicsofmurine pages 1-2)

**Knowledge-base identifiers:** [MONDO:0009345](https://monarchinitiative.org/disease/MONDO:0009345); [OMIM phenotype 235800](https://omim.org/entry/235800); **HAL** [OMIM gene 609457](https://omim.org/entry/609457), [Ensembl ENSG00000084110](https://www.ensembl.org/Homo_sapiens/Gene/Summary?g=ENSG00000084110). Open Targets explicitly links MONDO:0009345 to HAL; two weakly scored, unsupported target associations in its output must **not** be interpreted as additional causal genes. An Orphanet identifier, disease-specific MeSH descriptor, and exact ICD-10/ICD-11 mapping were **not independently verified** here; a generic amino-acid-metabolism billing code should not be entered as a validated histidinemia-specific identifier. (OpenTargets Search: histidinemia-HAL, yu2015associationofrare pages 1-2)

## 2. Etiology, risk, protection, and gene–environment interaction

The **primary cause** is inherited reduction or loss of HAL activity, generally requiring pathogenic changes in **both** HAL alleles. This is not an infectious, toxic, or lifestyle-acquired disease. Affected siblings and an affected parent’s offspring are relevant to family assessment, but clinical effects and biochemical effects must be considered separately: a single loss-of-function allele can measurably raise histidine without establishing recessive histidinemia. Environmental histidine intake changes circulating concentrations, particularly when catabolic capacity is impaired; it does **not** change the inherited genotype. No established protective human HAL modifier allele, environmental exposure preventing the disease, or validated HAL-specific gene–environment risk model was identified. (lam1996histidinaemiaabenign pages 1-2, yu2015associationofrare pages 2-3, mellor2004characteristicsofmurine pages 1-2)

**Experimental interactions:** Histidine loading increased urinary histidine and imidazoles in heterozygous mice, illustrating a diet–enzyme-capacity interaction. UVB exposure elicited more epidermal DNA damage in histidase-deficient mice because cutaneous urocanate was depleted. These results do **not** establish that dietary histidine causes neurodevelopmental disease or that people with histidinemia develop clinically important photosensitivity. Likewise, *C. elegans* **haly-1** deficiency and dietary histidine increased resistance to excess zinc and nickel, probably through metal binding; this is not a demonstrated protective strategy in humans. (bulfield1974histidinaemiainmouse pages 2-3, barresi2011increasedsensitivityof pages 1-2, murphy2011histidineprotectsagainst pages 1-2)

## 3. Phenotypes and suggested HPO annotations

**Core, reproducible phenotype:** elevated plasma/serum histidine (**laboratory abnormality; present by infancy and generally persistent**), increased urinary histidine (**laboratory abnormality**), and urinary imidazole derivatives, notably imidazolepyruvate and imidazolelactate (**laboratory abnormalities**). Lower urocanate or histidase activity is mechanistically expected, but a standardized percentage of affected human subjects with each measurement is unavailable. Appropriate HPO *term concepts* to verify against the current HPO release before importing IDs are **hyperhistidinemia**, **histidinuria**, **abnormal histidine metabolism**, and **abnormal urinary imidazole metabolites**. Historical Manchester diagnostic criteria required persistent plasma histidine **>0.3 mmol/L** plus urinary histidine and imidazole metabolites; the laboratory’s stated normal plasma interval was **0.061–0.119 mmol/L**. These are historical study criteria, not universal contemporary reference limits. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3, armstrong1975maternalhistidinaemia. pages 1-2)

**Clinical findings require an uncertainty qualifier.** In 104 followed children, **two (1.9%)** raised concerns about intellectual development; one child had significant speech delay that investigators considered more likely attributable to middle-ear disease. Growth and overall developmental and IQ measures were normal across the cohort. A separate previously reported newborn-screened series of 124 children described symptoms in **22%**, including speech defects, behavioral disturbance, motor delay, and recurrent infections, but had **no unaffected control group**; attributable frequencies cannot therefore be calculated. Historical reports of seizures, autism, schizophrenia, and liver disease must **not** be entered as established HAL-disease manifestations on this evidence. If retaining possible associations, suggest HPO concepts **developmental delay**, **delayed speech and language development**, **behavioral abnormality**, or **seizure**, each marked *historically reported; causal attribution unproven*, rather than assigning a disease-specific frequency. There is no demonstrated characteristic progression or disease-specific validated quality-of-life score; functioning was usually normal in the screened cohort. (lam1996histidinaemiaabenign pages 2-3, lam1996histidinaemiaabenign pages 3-4, lam1996histidinaemiaabenign pages 4-4)

## 4. Genetic and molecular information

**HAL** is the implicated human gene and encodes a cytosolic enzyme, EC **4.3.1.3**. Biallelic disease-associated **missense** changes were described in the primary molecular-characterization study by Kawai and colleagues, *Human Genetics* **2005;116:340–346**, [DOI:10.1007/s00439-004-1232-5](https://doi.org/10.1007/s00439-004-1232-5); Open Targets associates its evidence with **PMID:15806399**. Its full report could not be checked for the four specific substitutions, functional measurements, transcript accession, or current ClinVar classifications. These must be retrieved and verified before recording variant-level **pathogenic/likely pathogenic/VUS** calls. HAL is on human chromosome **12**, historically localized to **12q22–q24.1**; do not confuse this older broad band assignment with a clinically established structural-variant mechanism. No recurrent causative translocation, aneuploidy, epigenetic defect, modifier gene, somatic mechanism, anticipation, or repeat expansion was established. (OpenTargets Search: histidinemia-HAL, lam1996histidinaemiaabenign pages 4-4)

**Distinct carrier evidence.** Yu *et al.* studied 1,152 African-American ARIC participants and found **24 heterozygotes** for three HAL loss-of-function alleles: stop-gain **c.964C>T, p.Arg322Ter (rs34457757)** and splice variants including **c.1287+2T>C (rs141634423)** and **rs76945459**. The study’s cohort-specific minor-allele frequencies were **0.95%** for rs34457757 and **0.04%** for rs141634423; the combined variant burden associated with **29.7% higher geometric-mean histidine**, explaining **4.8%** of variance. These are **study frequencies**, not substitutes for a current gnomAD ancestry-stratified estimate or ClinVar interpretation. The cohort contained no biallelic carriers of these three alleles. An independent exome-array analysis associated HAL coding variation with plasma histidine, reinforcing the biochemical gene association, **not** dominant clinical disease. Do not substitute the mouse **p.Arg322Gln** allele for the human population **p.Arg322Ter** allele. Human disease alleles are germline; somatic HAL findings in unrelated tumors do not establish histidinemia. (yu2015associationofrare pages 2-3, rhee2016anexomearray pages 1-2, yu2015associationofrare pages 12-14)

## 5. Environmental and lifestyle information

**Dietary histidine** is an essential nutrient and a source of substrate for the deficient enzyme; historically prescribed restriction lowered plasma histidine but did not improve clinical outcomes. There is no persuasive evidence implicating smoking, alcohol, physical inactivity, pollution, radiation, occupational chemicals, or pathogens as causes of inherited HAL deficiency. **UVB is an experimental challenge to the skin photoprotection branch** in mice, not a proven environmental cause of the human metabolic condition. Normal nutrition should not be confused with treatment by eliminating an essential amino acid. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3, barresi2011increasedsensitivityof pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain — established biochemical steps and explicitly identified inferences:**

1. **Biallelic HAL dysfunction leads to** reduced functional cytosolic histidine ammonia-lyase in liver and epidermis; direct human disease-gene evidence supports this association, while a specific protein-destabilization mechanism was demonstrated in the spontaneous **mouse** allele. (OpenTargets Search: histidinemia-HAL, lam1996histidinaemiaabenign pages 1-2, barresi2011increasedsensitivityof pages 4-5)
2. **Reduced histidase activity leads to** less conversion of **L-histidine → trans-urocanate + ammonia**, establishing the upstream metabolic block. (lam1996histidinaemiaabenign pages 1-2, mellor2004characteristicsofmurine pages 1-2)
3. **The block leads to** increased histidine in blood and urine and **results in** greater flux through alternative histidine-transamination products, including imidazolepyruvate and imidazolelactate; characteristic urinary products are observed in humans. (lam1996histidinaemiaabenign pages 1-2, armstrong1975maternalhistidinaemia. pages 1-2, coene2018nextgenerationmetabolicscreening pages 11-13)
4. **Branch A, liver/systemic:** persistent biochemical changes **lead to** a detectable newborn or incidental laboratory phenotype, but **do not demonstrably lead to** intellectual disability in most affected humans. Any specific histidine-to-neurotoxicity causal step is **inferred and unsupported** by the prospective cohort’s lack of a concentration–IQ relationship. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3)
5. **Branch B, epidermis:** reduced urocanate **leads to** lower ultraviolet absorption; in **Hal-mutant mice** this **results in** more UVB-induced cyclobutane pyrimidine dimers and keratinocyte apoptosis. Extrapolating this branch to a clinical human photosensitivity syndrome is **inferred, not demonstrated**. (barresi2011increasedsensitivityof pages 1-2, barresi2011increasedsensitivityof pages 2-3)
6. **Branch C, fetal vestibular development:** maternal histidinemia **leads to** vestibular injury and circling in mouse offspring, whereas a corresponding human fetal-injury chain remains **unproven**; a report of one affected woman described four normally developing sons. (bulfield1974histidinaemiainmouse pages 1-2, armstrong1975maternalhistidinaemia. pages 1-2)

**Molecular and cell-level detail.** This is primarily an **amino-acid catabolic flux disorder**, not an established Wnt/MAPK/mTOR/PI3K-AKT signaling disease. The principal directly implicated cells are **hepatocytes**, where systemic histidine catabolism occurs, and **differentiating epidermal keratinocytes**, where urocanate contributes to the cornified-layer UV chromophore. In mouse skin, stratum-corneum histidine was **410-fold higher** and trans-urocanate approximately **one-tenth** of wild type; UVB caused approximately **40% more** cyclobutane pyrimidine dimers at one tested adult dose, with increased apoptotic markers. Topical urocanate reduced UVB-induced DNA damage in mice. This establishes **photoproduct formation**, not a generalized oxidative-stress disorder in human histidinemia. Cytosolic histidine catabolism is upstream; epidermal apoptosis is a **UVB-dependent downstream consequence**. Proposed GO *concepts* for verification are **histidine catabolic process**, **urocanate metabolic process**, **cellular response to UV**, **DNA damage response**, and **apoptotic process**; GO cellular component **cytosol**. Proposed Cell Ontology concepts are **hepatocyte** and **keratinocyte**; do not designate a diseased neuronal subtype without direct human evidence. Chemical concepts: ChEBI entries for **L-histidine**, **trans-urocanate**, **ammonia**, **imidazolepyruvate**, and **imidazolelactate** require ID-level verification before importing. No reproducible HAL-patient transcriptomic, proteomic, lipidomic, epigenetic, single-cell, spatial, CRISPR-screen, or integrated multi-omic disease mechanism was established. (lam1996histidinaemiaabenign pages 1-2, barresi2011increasedsensitivityof pages 1-2, barresi2011increasedsensitivityof pages 4-5, barresi2011increasedsensitivityof pages 2-3, mellor2004characteristicsofmurine pages 1-2)

## 7. Anatomical structures affected

**Direct biochemical sites:** liver parenchyma/hepatocyte cytosol and epidermis, particularly the granular and cornified layers; **blood and urine** carry measurable downstream metabolites. The central nervous system has been discussed because histidine can increase in cerebrospinal fluid, but the human cohorts do not establish an anatomical brain lesion. In mice, vestibular structures are involved specifically in the maternal-effect phenotype, and epidermal keratinocytes display UVB-induced damage. Suggested UBERON *concepts* are **liver**, **skin epidermis**, **stratum corneum**, **blood**, **urine**, and—for the explicitly mouse-only maternal phenotype—**vestibular system**; assign exact ontology IDs only after checking their current records. There is no demonstrated unilateral/bilateral or focal anatomical pattern of human disease. (lam1996histidinaemiaabenign pages 1-2, barresi2011increasedsensitivityof pages 1-2, barresi2011increasedsensitivityof pages 2-3, bulfield1974histidinaemiainmouse pages 1-2)

## 8. Temporal development

The enzyme defect is **congenital**, even when discovered incidentally later. In the Manchester screened cohort the **mean age at diagnosis was 11 days** (range **9–18 days**); histidine elevation persisted when normal diet was resumed. Growth and developmental measures were evaluated into childhood and, for some participants, adolescence. There is no validated sequence of early/intermediate/end-stage disease, episodic crisis, progressive decline, or clinically meaningful remission pattern. Dietary restriction changed metabolite levels temporarily; that is **biochemical responsiveness**, not demonstrated clinical remission. Evidence for a human fetal critical window analogous to maternal PKU is insufficient. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3, armstrong1975maternalhistidinaemia. pages 1-2)

## 9. Inheritance and population

Inheritance is **autosomal recessive**. The Manchester regional newborn-screening program diagnosed **108 infants** during **1966–1990**, estimating **1 per 11,083 births**, approximately **9.0 per 100,000 births**; its followed group contained **51 female and 53 male** children. A review describes an historical Japanese birth incidence of approximately **1:8,400**, but this estimate comes from different screening circumstances and is not a present-day population prevalence. Birth detection frequency is **not annual incidence per 100,000 person-years**. No robust modern global point prevalence, ancestry-specific biallelic carrier frequency, founder allele, penetrance of an *adverse clinical phenotype*, or systematic consanguinity estimate was established. Penetrance of **biochemical elevation** and penetrance of **illness** must not be conflated. Genetic anticipation and germline mosaicism have not been established as characteristic; ordinary recessive recurrence counseling applies when two parents carry qualifying alleles. (brosnan2020histidinemetabolismand pages 2-3, lam1996histidinaemiaabenign pages 1-2, yu2015associationofrare pages 2-3)

## 10. Diagnosis, differential diagnosis, and screening

**Biochemical approach:** confirm a persistent increase with **quantitative plasma amino-acid analysis**; examine **urinary histidine and imidazole metabolites** rather than relying on a single elevated newborn dried-blood-spot result. The historical diagnostic cutoff was **>0.3 mmol/L** plasma histidine *with* urinary abnormalities. Urinary N-acetylhistidine was measured in a historical affected adult, but is not a validated stand-alone diagnostic threshold. Histidase activity assays may provide functional evidence where available. The molecular follow-up is targeted sequencing of **HAL** with assessment of both alleles, phase, and ACMG/AMP evidence; an amino-acid-metabolism panel or WES/WGS may be appropriate for an uncertain or broader phenotype, but should not replace metabolite confirmation or make a VUS diagnostic. Copy-number analysis is considered if sequencing fails to explain a compelling phenotype; CMA, karyotyping, FISH, mitochondrial sequencing, and repeat-expansion testing are **not routine primary tests** for this single-enzyme condition. Imaging, EEG, biopsy, and electrophysiology are driven by independently present symptoms, **not** routine histidinemia criteria. A characteristic imidazole metabolite pattern and the upstream HAL block help distinguish it from **urocanase deficiency** or downstream formiminoglutamate-pathway disorders; those diagnoses must not be conflated merely because they involve histidine metabolism. There is no demonstrated unique histidinemia MRI or histopathological signature. (lam1996histidinaemiaabenign pages 1-2, wurth2024anevaluationof pages 1-3, armstrong1975maternalhistidinaemia. pages 1-2, wurth2024anevaluationof pages 17-18)

**Screening:** historical newborn amino-acid screening detected histidinemia, but widespread inclusion is **not justified simply because the biochemical finding is detectable**: population follow-up found no benefit from treatment. Current screening menus are jurisdiction-specific; this report did not verify a contemporary jurisdiction routinely screening specifically for histidinemia. In the *2018* primary untargeted-metabolomics study, a histidinemia plasma specimen had **6.9-fold** higher histidine and a **13.6-fold** higher feature *putatively* assigned to imidazolelactate; that feature lacked reference-compound/orthogonal confirmation. A **2024** review repeated this biomarker example; it was **not** a new 2024 validation study. A separate **2024** critical review enumerated only **one histidinemia plasma patient** across its summarized untargeted-metabolomics studies and stressed replication and analytical identification. The directly inspected Figure 4, panels c–e, provides visual support for the two fold changes. The article’s prose and figure caption give **different m/z values** for the candidate feature; do not import either as a verified chemical identifier. (brosnan2020histidinemetabolismand pages 2-3, coene2018nextgenerationmetabolicscreening pages 11-13, coene2018nextgenerationmetabolicscreening pages 13-14, coene2018nextgenerationmetabolicscreening media 85403a89, wurth2024anevaluationof pages 17-18)

## 11. Outcomes and prognosis

The best-followed newborn-screened cohort found **normal overall growth**, normal developmental and IQ measures, and **no plasma-histidine–IQ correlation**; two of 104 children had intellectual-development concerns, without demonstrating HAL causation. In another series, **22%** had reported symptoms but lacked a control group, preventing attribution. No histidinemia-specific survival curve, mortality rate, reduced life expectancy, validated complication prediction score, prognostic genotype, EQ-5D/SF-36 result, or organ-failure rate was identified. These missing outcomes should be recorded as **unknown**, not as a measured zero risk. Observational adult work connected higher circulating histidine with reduced coronary-heart-disease incidence, but the **HAL loss-of-function alleles themselves were not significantly associated with incident coronary disease** in the reported meta-analysis; it is inappropriate to label histidinemia cardioprotective. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 4-4, yu2015associationofrare pages 1-2)

## 12. Treatment and interventions

**Clinical approach:** biochemical confirmation and genetic counseling; maintain **normal, adequate nutrition** and assess any actual developmental concern on its own merits. There is **no demonstrated benefit from routinely restricting histidine**. In the Manchester study, **47** infants received historical low-histidine diets averaging **21 months** and **57** did not; diet lowered mean plasma histidine to approximately **0.30 versus 0.59 mmol/L** but did not improve developmental quotient, IQ, growth, or general health. The groups were not randomized and differed in baseline histidine. Because histidine is essential, restriction also introduces nutritional burden without a demonstrated benefit. Speech-language, hearing, or developmental services should be provided when individually indicated, not assumed to treat a HAL-mediated neurologic syndrome. There is no HAL-histidinemia-specific established medication, pharmacogenomic regimen, surgery, immunotherapy, or human gene/cell/RNA therapy. Disease-specific **NCIT drug/intervention codes should therefore not be fabricated**; the terms **genetic counseling**, **nutritional assessment**, and **speech-language therapy** may be mapped to current NCIT entries if actually provided. (lam1996histidinaemiaabenign pages 1-2, lam1996histidinaemiaabenign pages 2-3, lam1996histidinaemiaabenign pages 3-4, armstrong1975maternalhistidinaemia. pages 1-1)

**Preclinical only:** normal hepatocyte transplantation and histidase-cDNA transfer restored mouse histidase activity or histidine catabolism, and topical urocanate reduced mouse UVB DNA damage. These are mechanistic experiments, **not clinical recommendations or response rates in people**. The ClinicalTrials.gov search did not identify a relevant histidinemia intervention trial with an NCT identifier. (barresi2011increasedsensitivityof pages 1-2, mellor2004characteristicsofmurine pages 1-2)

## 13. Prevention and counseling

**Primary prevention of inheritance** is not possible by lifestyle change or vaccination; informed carrier testing, family variant testing when appropriate, and reproductive counseling may help families plan. For two confirmed carriers of an autosomal-recessive condition, the conventional recurrence probabilities are **25% affected, 50% carrier, and 25% neither per pregnancy**; counseling should also explain that biochemical affection generally does **not** predict severe clinical disease. **Secondary prevention** means appropriately confirming an incidental or historical screening result and avoiding misdiagnosis and unnecessary treatment, rather than presuming a proven benefit from universal HAL screening. **Tertiary care** addresses any independently established speech or developmental difficulty and avoids nutritional harm from unsupported restriction. No HAL-specific vaccine, antimicrobial prophylaxis, environmental-remediation program, or validated preventive drug applies. The limited report of a histidinemic mother with four normally developing sons does not justify either declaring all pregnancy risks absent or imposing a histidine-deficient pregnancy diet. (lam1996histidinaemiaabenign pages 1-2, armstrong1975maternalhistidinaemia. pages 1-2, armstrong1975maternalhistidinaemia. pages 1-1)

## 14. Other species and naturally occurring disease

**Mouse (*Mus musculus*, NCBI Taxonomy:10090):** a spontaneous autosomal-recessive **Hal/his** variant produces histidase activity **<5% of normal**, raised histidine across several tissues, and reduced urocanate. The historical line is referred to as **Peruvian histidinemic mice**; this names a research line, not a verified VBO domestic breed. The mouse ortholog is **Hal**. **Nematode (*Caenorhabditis elegans*, NCBI Taxonomy:6239):** mutations of the HAL-like gene **haly-1** cause histidine accumulation and increased tolerance to zinc and nickel toxicity. These experiments demonstrate evolutionary conservation of a histidine-catabolic step, while the metal-tolerance phenotype is not a verified human histidinemia characteristic. Species-specific NCBI Gene accession numbers and OMIA/VBO records were not independently verified and should not be guessed. There is no infectious agent, zoonotic transmission, or established naturally occurring companion-animal clinical syndrome documented by the evidence reviewed. (bulfield1974histidinaemiainmouse pages 1-2, murphy2011histidineprotectsagainst pages 1-2, mellor2004characteristicsofmurine pages 1-2)

## 15. Model systems, recapitulation, and limitations

The spontaneous **Hal-mutant mouse** recapitulates human **biochemical** hallmarks and supports liver-enzyme restoration experiments. Its epidermis reveals a specific mechanistic phenotype: high histidine, reduced urocanate, increased UVB DNA photoproducts and keratinocyte apoptosis, partially reversible with topical urocanate. A notable **limitation** is its maternal-effect circling/vestibular phenotype: homozygous mice from heterozygous mothers may appear grossly normal, while offspring of affected mothers can show vestibular damage; an analogous human syndrome is **not established**. Histidase transduction of cultured mouse hepatocytes and retroviral liver delivery provide **in-vitro and in-vivo biochemical rescue**, not a clinical treatment. The *C. elegans haly-1* mutant provides a distinct functional-genetics and diet–metal interaction model. The bacterial histidase biochemistry literature may illuminate enzyme catalysis, but bacterial enzymes are **not** human disease models or clinical variants. Relevant resources to consult for accession-level annotation are **MGI/IMPC**, **Alliance of Genome Resources**, **WormBase**, and the respective NCBI Gene orthology records; model-accession numbers were not verified for this report. (bulfield1974histidinaemiainmouse pages 1-2, barresi2011increasedsensitivityof pages 1-2, barresi2011increasedsensitivityof pages 2-3, mellor2004characteristicsofmurine pages 1-2, murphy2011histidineprotectsagainst pages 1-2)

### Primary-source quotations and source record

These **short, exact excerpts** distinguish what investigators actually reported from interpretation:

- Lam *et al.* (**1996**, human prospective cohort): “**Growth was normal in all patients. There was no apparent benefit from a low histidine diet in early childhood.**” [*Archives of Disease in Childhood* 74:343–346; DOI](https://doi.org/10.1136/adc.74.4.343). (lam1996histidinaemiaabenign pages 1-2)
- Yu *et al.* (**2015**, human population genetics): “**However, LoF variants in HAL were not directly significantly associated with incident CHD after meta-analyzing results from the CHARGE Consortium.**” [*Circulation: Cardiovascular Genetics* 8:351–355; DOI](https://doi.org/10.1161/CIRCGENETICS.114.000697). (yu2015associationofrare pages 1-2)
- Mellor *et al.* (**2004**, mouse intervention): “**Histidase cDNA expression restored histidase activity in vivo and in vitro towards normal levels**”. [*Liver International* 24:354–360; DOI](https://doi.org/10.1111/j.1478-3231.2004.0929.x). (mellor2004characteristicsofmurine pages 1-2)
- Murphy *et al.* (**2011**, nematode forward-genetic screen): “**mutations of the C. elegans histidine ammonia lyase (haly-1) gene promote zinc tolerance**”. [*PLoS Genetics* 7:e1002013; DOI](https://doi.org/10.1371/journal.pgen.1002013). (murphy2011histidineprotectsagainst pages 1-2)
- Coene *et al.* (**published online 16 February 2018**, single-platform metabolomics): “**Based on this IEM-panel approach, we provided the correct diagnosis for 42 of 46 IEMs.**” This is performance **across distinct disorders**, not an estimated sensitivity specifically for histidinemia. [*Journal of Inherited Metabolic Disease* 41:337–353; DOI](https://doi.org/10.1007/s10545-017-0131-6). (coene2018nextgenerationmetabolicscreening pages 1-2, coene2018nextgenerationmetabolicscreening pages 8-10)

**Recent authoritative interpretation:** Ashenden *et al.*, *International Journal of Neonatal Screening* (**June 2024**), [DOI:10.3390/ijns10030042](https://doi.org/10.3390/ijns10030042), describes the potential and limits of integrating metabolomics with genomic newborn screening and cites the **2018**, not newly discovered 2024, histidinemia biomarker. Wurth *et al.*, *Molecular Genetics and Metabolism* (**January 2024**), [DOI:10.1016/j.ymgme.2023.108115](https://doi.org/10.1016/j.ymgme.2023.108115), emphasizes that small disease-specific metabolomics cohorts and unconfirmed feature identities need independent validation. For the founding human molecular report, [Kawai *et al.*, *Human Genetics*, 2005, DOI:10.1007/s00439-004-1232-5](https://doi.org/10.1007/s00439-004-1232-5) is associated with **PMID:15806399** in Open Targets; its inaccessible full text prevents independently confirming its variant list or abstract wording. Other PMIDs were not independently verified and are intentionally omitted rather than invented. (OpenTargets Search: histidinemia-HAL, ashenden2024themultiomicapproach pages 10-12, wurth2024anevaluationof pages 1-3, wurth2024anevaluationof pages 6-8)

References

1. (OpenTargets Search: histidinemia-HAL): Open Targets Query (histidinemia-HAL, 3 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (lam1996histidinaemiaabenign pages 1-2): W K Lam, M. A. Cleary, J. E. Wraith, and J. H. Walter. Histidinaemia: a benign metabolic disorder. Archives of Disease in Childhood, 74:343-346, Apr 1996. URL: https://doi.org/10.1136/adc.74.4.343, doi:10.1136/adc.74.4.343. This article has 49 citations and is from a domain leading peer-reviewed journal.

3. (yu2015associationofrare pages 1-2): Bing Yu, Alexander H. Li, Donna Muzny, Narayanan Veeraraghavan, Paul S. de Vries, Joshua C. Bis, Solomon K. Musani, Danny Alexander, Alanna C. Morrison, Oscar H. Franco, André Uitterlinden, Albert Hofman, Abbas Dehghan, James G. Wilson, Bruce M. Psaty, Richard Gibbs, Peng Wei, and Eric Boerwinkle. Association of rare loss-of-function alleles in hal, serum histidine: levels and incident coronary heart disease. Circulation: Cardiovascular Genetics, 8:351-355, Apr 2015. URL: https://doi.org/10.1161/circgenetics.114.000697, doi:10.1161/circgenetics.114.000697. This article has 73 citations.

4. (yu2015associationofrare pages 2-3): Bing Yu, Alexander H. Li, Donna Muzny, Narayanan Veeraraghavan, Paul S. de Vries, Joshua C. Bis, Solomon K. Musani, Danny Alexander, Alanna C. Morrison, Oscar H. Franco, André Uitterlinden, Albert Hofman, Abbas Dehghan, James G. Wilson, Bruce M. Psaty, Richard Gibbs, Peng Wei, and Eric Boerwinkle. Association of rare loss-of-function alleles in hal, serum histidine: levels and incident coronary heart disease. Circulation: Cardiovascular Genetics, 8:351-355, Apr 2015. URL: https://doi.org/10.1161/circgenetics.114.000697, doi:10.1161/circgenetics.114.000697. This article has 73 citations.

5. (barresi2011increasedsensitivityof pages 1-2): Caterina Barresi, Caroline Stremnitzer, Veronika Mlitz, Sanja Kezic, Arthur Kammeyer, Minoo Ghannadan, Katja Posa-Markaryan, Clare Selden, Erwin Tschachler, and Leopold Eckhart. Increased sensitivity of histidinemic mice to uvb radiation suggests a crucial role of endogenous urocanic acid in photoprotection. The Journal of investigative dermatology, 131 1:188-94, Jan 2011. URL: https://doi.org/10.1038/jid.2010.231, doi:10.1038/jid.2010.231. This article has 161 citations.

6. (coene2018nextgenerationmetabolicscreening pages 13-14): Karlien L. M. Coene, Leo A. J. Kluijtmans, Ed van der Heeft, Udo F. H. Engelke, Siebolt de Boer, Brechtje Hoegen, Hanneke J. T. Kwast, Maartje van de Vorst, Marleen C. D. G. Huigen, Irene M. L. W. Keularts, Michiel F. Schreuder, Clara D. M. van Karnebeek, Saskia B. Wortmann, Maaike C. de Vries, Mirian C. H. Janssen, Christian Gilissen, Jasper Engel, and Ron A. Wevers. Next-generation metabolic screening: targeted and untargeted metabolomics for the diagnosis of inborn errors of metabolism in individual patients. Journal of Inherited Metabolic Disease, 41:337-353, Feb 2018. URL: https://doi.org/10.1007/s10545-017-0131-6, doi:10.1007/s10545-017-0131-6. This article has 241 citations and is from a peer-reviewed journal.

7. (lam1996histidinaemiaabenign pages 2-3): W K Lam, M. A. Cleary, J. E. Wraith, and J. H. Walter. Histidinaemia: a benign metabolic disorder. Archives of Disease in Childhood, 74:343-346, Apr 1996. URL: https://doi.org/10.1136/adc.74.4.343, doi:10.1136/adc.74.4.343. This article has 49 citations and is from a domain leading peer-reviewed journal.

8. (lam1996histidinaemiaabenign pages 3-4): W K Lam, M. A. Cleary, J. E. Wraith, and J. H. Walter. Histidinaemia: a benign metabolic disorder. Archives of Disease in Childhood, 74:343-346, Apr 1996. URL: https://doi.org/10.1136/adc.74.4.343, doi:10.1136/adc.74.4.343. This article has 49 citations and is from a domain leading peer-reviewed journal.

9. (coene2018nextgenerationmetabolicscreening pages 11-13): Karlien L. M. Coene, Leo A. J. Kluijtmans, Ed van der Heeft, Udo F. H. Engelke, Siebolt de Boer, Brechtje Hoegen, Hanneke J. T. Kwast, Maartje van de Vorst, Marleen C. D. G. Huigen, Irene M. L. W. Keularts, Michiel F. Schreuder, Clara D. M. van Karnebeek, Saskia B. Wortmann, Maaike C. de Vries, Mirian C. H. Janssen, Christian Gilissen, Jasper Engel, and Ron A. Wevers. Next-generation metabolic screening: targeted and untargeted metabolomics for the diagnosis of inborn errors of metabolism in individual patients. Journal of Inherited Metabolic Disease, 41:337-353, Feb 2018. URL: https://doi.org/10.1007/s10545-017-0131-6, doi:10.1007/s10545-017-0131-6. This article has 241 citations and is from a peer-reviewed journal.

10. (coene2018nextgenerationmetabolicscreening media 85403a89): Karlien L. M. Coene, Leo A. J. Kluijtmans, Ed van der Heeft, Udo F. H. Engelke, Siebolt de Boer, Brechtje Hoegen, Hanneke J. T. Kwast, Maartje van de Vorst, Marleen C. D. G. Huigen, Irene M. L. W. Keularts, Michiel F. Schreuder, Clara D. M. van Karnebeek, Saskia B. Wortmann, Maaike C. de Vries, Mirian C. H. Janssen, Christian Gilissen, Jasper Engel, and Ron A. Wevers. Next-generation metabolic screening: targeted and untargeted metabolomics for the diagnosis of inborn errors of metabolism in individual patients. Journal of Inherited Metabolic Disease, 41:337-353, Feb 2018. URL: https://doi.org/10.1007/s10545-017-0131-6, doi:10.1007/s10545-017-0131-6. This article has 241 citations and is from a peer-reviewed journal.

11. (barresi2011increasedsensitivityof pages 3-4): Caterina Barresi, Caroline Stremnitzer, Veronika Mlitz, Sanja Kezic, Arthur Kammeyer, Minoo Ghannadan, Katja Posa-Markaryan, Clare Selden, Erwin Tschachler, and Leopold Eckhart. Increased sensitivity of histidinemic mice to uvb radiation suggests a crucial role of endogenous urocanic acid in photoprotection. The Journal of investigative dermatology, 131 1:188-94, Jan 2011. URL: https://doi.org/10.1038/jid.2010.231, doi:10.1038/jid.2010.231. This article has 161 citations.

12. (barresi2011increasedsensitivityof pages 2-3): Caterina Barresi, Caroline Stremnitzer, Veronika Mlitz, Sanja Kezic, Arthur Kammeyer, Minoo Ghannadan, Katja Posa-Markaryan, Clare Selden, Erwin Tschachler, and Leopold Eckhart. Increased sensitivity of histidinemic mice to uvb radiation suggests a crucial role of endogenous urocanic acid in photoprotection. The Journal of investigative dermatology, 131 1:188-94, Jan 2011. URL: https://doi.org/10.1038/jid.2010.231, doi:10.1038/jid.2010.231. This article has 161 citations.

13. (mellor2004characteristicsofmurine pages 1-2): N. Mellor, M. Themis, C. Selden, M. Jones, and H. J. F. Hodgson. Characteristics of murine histidinaemia and its potential for genetic manipulation. Liver International, 24:354-360, Aug 2004. URL: https://doi.org/10.1111/j.1478-3231.2004.0929.x, doi:10.1111/j.1478-3231.2004.0929.x. This article has 2 citations and is from a peer-reviewed journal.

14. (bulfield1974histidinaemiainmouse pages 2-3): G. Bulfield and H. Kacser. Histidinaemia in mouse and man. Archives of Disease in Childhood, 49:545-552, Jul 1974. URL: https://doi.org/10.1136/adc.49.7.545, doi:10.1136/adc.49.7.545. This article has 50 citations and is from a domain leading peer-reviewed journal.

15. (murphy2011histidineprotectsagainst pages 1-2): John T. Murphy, Janelle J. Bruinsma, Daniel L. Schneider, Sara Collier, James Guthrie, Asif Chinwalla, J. David Robertson, Elaine R. Mardis, and Kerry Kornfeld. Histidine protects against zinc and nickel toxicity in caenorhabditis elegans. PLoS Genetics, 7:e1002013, Mar 2011. URL: https://doi.org/10.1371/journal.pgen.1002013, doi:10.1371/journal.pgen.1002013. This article has 78 citations and is from a domain leading peer-reviewed journal.

16. (armstrong1975maternalhistidinaemia. pages 1-2): M. D. Armstrong. Maternal histidinaemia. Archives of Disease in Childhood, 50:831-832, Oct 1975. URL: https://doi.org/10.1136/adc.50.10.831, doi:10.1136/adc.50.10.831. This article has 12 citations and is from a domain leading peer-reviewed journal.

17. (lam1996histidinaemiaabenign pages 4-4): W K Lam, M. A. Cleary, J. E. Wraith, and J. H. Walter. Histidinaemia: a benign metabolic disorder. Archives of Disease in Childhood, 74:343-346, Apr 1996. URL: https://doi.org/10.1136/adc.74.4.343, doi:10.1136/adc.74.4.343. This article has 49 citations and is from a domain leading peer-reviewed journal.

18. (rhee2016anexomearray pages 1-2): Eugene P. Rhee, Qiong Yang, Bing Yu, Xuan Liu, Susan Cheng, Amy Deik, Kerry A. Pierce, Kevin Bullock, Jennifer E. Ho, Daniel Levy, Jose C. Florez, Sek Kathiresan, Martin G. Larson, Ramachandran S. Vasan, Clary B. Clish, Thomas J. Wang, Eric Boerwinkle, Christopher J. O’Donnell, and Robert E. Gerszten. An exome array study of the plasma metabolome. Nature Communications, Jul 2016. URL: https://doi.org/10.1038/ncomms12360, doi:10.1038/ncomms12360. This article has 87 citations and is from a highest quality peer-reviewed journal.

19. (yu2015associationofrare pages 12-14): Bing Yu, Alexander H. Li, Donna Muzny, Narayanan Veeraraghavan, Paul S. de Vries, Joshua C. Bis, Solomon K. Musani, Danny Alexander, Alanna C. Morrison, Oscar H. Franco, André Uitterlinden, Albert Hofman, Abbas Dehghan, James G. Wilson, Bruce M. Psaty, Richard Gibbs, Peng Wei, and Eric Boerwinkle. Association of rare loss-of-function alleles in hal, serum histidine: levels and incident coronary heart disease. Circulation: Cardiovascular Genetics, 8:351-355, Apr 2015. URL: https://doi.org/10.1161/circgenetics.114.000697, doi:10.1161/circgenetics.114.000697. This article has 73 citations.

20. (barresi2011increasedsensitivityof pages 4-5): Caterina Barresi, Caroline Stremnitzer, Veronika Mlitz, Sanja Kezic, Arthur Kammeyer, Minoo Ghannadan, Katja Posa-Markaryan, Clare Selden, Erwin Tschachler, and Leopold Eckhart. Increased sensitivity of histidinemic mice to uvb radiation suggests a crucial role of endogenous urocanic acid in photoprotection. The Journal of investigative dermatology, 131 1:188-94, Jan 2011. URL: https://doi.org/10.1038/jid.2010.231, doi:10.1038/jid.2010.231. This article has 161 citations.

21. (bulfield1974histidinaemiainmouse pages 1-2): G. Bulfield and H. Kacser. Histidinaemia in mouse and man. Archives of Disease in Childhood, 49:545-552, Jul 1974. URL: https://doi.org/10.1136/adc.49.7.545, doi:10.1136/adc.49.7.545. This article has 50 citations and is from a domain leading peer-reviewed journal.

22. (brosnan2020histidinemetabolismand pages 2-3): Margaret E Brosnan and John T Brosnan. Histidine metabolism and function. The Journal of nutrition, 150 Supplement_1:2570S-2575S, Oct 2020. URL: https://doi.org/10.1093/jn/nxaa079, doi:10.1093/jn/nxaa079. This article has 436 citations.

23. (wurth2024anevaluationof pages 1-3): Rachel Wurth, Coleman Turgeon, Zinandré Stander, and Devin Oglesbee. An evaluation of untargeted metabolomics methods to characterize inborn errors of metabolism. Molecular Genetics and Metabolism, 141:108115, Jan 2024. URL: https://doi.org/10.1016/j.ymgme.2023.108115, doi:10.1016/j.ymgme.2023.108115. This article has 25 citations and is from a peer-reviewed journal.

24. (wurth2024anevaluationof pages 17-18): Rachel Wurth, Coleman Turgeon, Zinandré Stander, and Devin Oglesbee. An evaluation of untargeted metabolomics methods to characterize inborn errors of metabolism. Molecular Genetics and Metabolism, 141:108115, Jan 2024. URL: https://doi.org/10.1016/j.ymgme.2023.108115, doi:10.1016/j.ymgme.2023.108115. This article has 25 citations and is from a peer-reviewed journal.

25. (armstrong1975maternalhistidinaemia. pages 1-1): M. D. Armstrong. Maternal histidinaemia. Archives of Disease in Childhood, 50:831-832, Oct 1975. URL: https://doi.org/10.1136/adc.50.10.831, doi:10.1136/adc.50.10.831. This article has 12 citations and is from a domain leading peer-reviewed journal.

26. (coene2018nextgenerationmetabolicscreening pages 1-2): Karlien L. M. Coene, Leo A. J. Kluijtmans, Ed van der Heeft, Udo F. H. Engelke, Siebolt de Boer, Brechtje Hoegen, Hanneke J. T. Kwast, Maartje van de Vorst, Marleen C. D. G. Huigen, Irene M. L. W. Keularts, Michiel F. Schreuder, Clara D. M. van Karnebeek, Saskia B. Wortmann, Maaike C. de Vries, Mirian C. H. Janssen, Christian Gilissen, Jasper Engel, and Ron A. Wevers. Next-generation metabolic screening: targeted and untargeted metabolomics for the diagnosis of inborn errors of metabolism in individual patients. Journal of Inherited Metabolic Disease, 41:337-353, Feb 2018. URL: https://doi.org/10.1007/s10545-017-0131-6, doi:10.1007/s10545-017-0131-6. This article has 241 citations and is from a peer-reviewed journal.

27. (coene2018nextgenerationmetabolicscreening pages 8-10): Karlien L. M. Coene, Leo A. J. Kluijtmans, Ed van der Heeft, Udo F. H. Engelke, Siebolt de Boer, Brechtje Hoegen, Hanneke J. T. Kwast, Maartje van de Vorst, Marleen C. D. G. Huigen, Irene M. L. W. Keularts, Michiel F. Schreuder, Clara D. M. van Karnebeek, Saskia B. Wortmann, Maaike C. de Vries, Mirian C. H. Janssen, Christian Gilissen, Jasper Engel, and Ron A. Wevers. Next-generation metabolic screening: targeted and untargeted metabolomics for the diagnosis of inborn errors of metabolism in individual patients. Journal of Inherited Metabolic Disease, 41:337-353, Feb 2018. URL: https://doi.org/10.1007/s10545-017-0131-6, doi:10.1007/s10545-017-0131-6. This article has 241 citations and is from a peer-reviewed journal.

28. (ashenden2024themultiomicapproach pages 10-12): Alex J. Ashenden, Ayesha Chowdhury, Lucy T. Anastasi, Khoa Lam, Tomas Rozek, Enzo Ranieri, Carol Wai-Kwan Siu, Jovanka King, Emilie Mas, and Karin S. Kassahn. The multi-omic approach to newborn screening: opportunities and challenges. International Journal of Neonatal Screening, 10:42, Jun 2024. URL: https://doi.org/10.3390/ijns10030042, doi:10.3390/ijns10030042. This article has 22 citations.

29. (wurth2024anevaluationof pages 6-8): Rachel Wurth, Coleman Turgeon, Zinandré Stander, and Devin Oglesbee. An evaluation of untargeted metabolomics methods to characterize inborn errors of metabolism. Molecular Genetics and Metabolism, 141:108115, Jan 2024. URL: https://doi.org/10.1016/j.ymgme.2023.108115, doi:10.1016/j.ymgme.2023.108115. This article has 25 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Histidinemia-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000062 Figure 4, panels c, d, and e, present the findings related to histidinemia. Panel c displays the metabolic pathway where histidine ](Histidinemia-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009345` (6 mentions) - the report calls it "Knowledge-base identifiers"; MONDO calls it **histidinemia**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Taxonomy`.