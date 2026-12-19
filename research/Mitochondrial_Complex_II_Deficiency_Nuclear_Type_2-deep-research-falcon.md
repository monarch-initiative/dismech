---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-08T15:51:58.131403'
end_time: '2026-12-08T16:10:53.539158'
duration_seconds: 1135.41
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex II Deficiency, Nuclear Type 2
  mondo_id: MONDO:0030935
  category: Mendelian
  causal_genes: SDHAF1
  omim_id: OMIM:619166
  synonyms: MC2DN2
provider_config:
  trajectory_id: 9441ae87-8fcd-4def-bbbd-2c55a96c0a5c
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9441ae87-8fcd-4def-bbbd-2c55a96c0a5c
trajectory_id: 9441ae87-8fcd-4def-bbbd-2c55a96c0a5c
answer_status: successful
citation_count: 42
reference_validation:
  total_references: 12
  verified: 10
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 1
  relevance_assessed: 10
  on_topic: 2
  unresolved_references:
  - DOI:10.1136/jmedgenet-2012-101146
  - DOI:10.3390/ijms21113847
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:619166
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Mitochondrial_Complex_II_Deficiency_Nuclear_Type_2-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Mitochondrial_Complex_II_Deficiency_Nuclear_Type_2-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000047 Table 1 summarizes the clinical, neuroradiological,
    biochemical, and genetic features of five patients with SDHAF1 mutations (Patie'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex II Deficiency, Nuclear Type 2
- **MONDO ID:** MONDO:0030935 (if available)
- **Causal gene(s):** SDHAF1
- **OMIM:** OMIM:619166
- **Synonyms:** MC2DN2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex II Deficiency, Nuclear Type 2** covering all of the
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

# Mitochondrial complex II deficiency, nuclear type 2: disease-characteristics report

**Disease identity and evidence standard.** Mitochondrial complex II deficiency, nuclear type 2 (**MC2DN2**) is an autosomal-recessive disorder caused by **biallelic germline variants in SDHAF1**, which encodes a factor required to assemble succinate dehydrogenase (SDH, respiratory-chain complex II). Its characteristic presentation is early-childhood neurological regression with leukoencephalopathy and succinate accumulation in affected brain white matter. The verified disease mapping is MONDO:0030935 (mitochondrial complex 2 deficiency, nuclear type 2); OMIM:619166 is the identifier supplied for this entry. This report does **not** transfer findings from similarly named SDHA-, SDHB-, SDHD-, or SDHAF2-related disorders to MC2DN2. Its evidence comes from published patients and aggregated research cohorts, **not** an individual electronic health record. (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1, ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, maio2016diseasecausingsdhaf1mutations pages 1-3)

**Ontology and identifier policy.** MONDO:0030935 (mitochondrial complex 2 deficiency, nuclear type 2) and its SDHAF1 association were directly verified. The reviewed sources did not supply authoritative identifier–label pairs for the requested HP, GO, CL, UBERON, CHEBI, NCIT, HGNC, or NCBITaxon terms; consequently, relevant concepts are named below **without invented CURIEs**. An Orphanet identifier, disease-specific MeSH heading, and disease-specific ICD-10/ICD-11 code likewise could not be verified. A general mitochondrial-disease code should not be presented as a uniquely mapped MC2DN2 code. (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1, ghezzi2009sdhaf1encodinga pages 18-26, ohlenbusch2012leukoencephalopathywithaccumulated pages 4-5)

## 1. Disease information

Other useful descriptive names are *SDHAF1-related complex II deficiency*, *SDH-defective infantile leukoencephalopathy*, and *leukoencephalopathy with accumulated succinate*. Complex II is unusual because it both oxidizes succinate to fumarate in the tricarboxylic-acid cycle and passes electrons toward ubiquinone in the respiratory chain. The defining SDHAF1 defect concerns **assembly**, rather than a primary mutation in one of complex II’s four structural-subunit genes. The first disease-gene report appeared in **June 2009**. Its abstract states: “We report mutations in SDHAF1, encoding a new LYR-motif protein, in infantile leukoencephalopathy.” [Ghezzi et al., *Nature Genetics* 2009; DOI: https://doi.org/10.1038/ng.378; PMID: **19465911**.] (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1, ghezzi2009sdhaf1encodinga pages 1-7, maio2016diseasecausingsdhaf1mutations pages 1-3)

## 2. Etiology, risks, protection, and gene–environment interactions

**Established cause:** recessive SDHAF1 loss of function or severe dysfunction. A family history of similarly affected siblings or parental consanguinity increases the probability of inheriting two pathogenic alleles; consanguinity does not itself cause the biochemical lesion. Both missense and premature-stop alleles have been documented. No reproducible disease-specific susceptibility locus, genetic protective allele, modifier gene, environmental cause, occupational exposure, toxin, lifestyle cause, or pathogen was established in the reviewed human cases. In particular, an SDH inhibitor can experimentally reproduce a cellular defect without being the cause of this inherited disease. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, maio2016diseasecausingsdhaf1mutations pages 3-4, maio2016diseasecausingsdhaf1mutations pages 8-9)

A febrile illness preceded regression in some patients, and decompensation after illness was observed in the broader SDH-leukoencephalopathy cohort; this supports *possible illness-triggered expression or worsening*, not proof of an infectious etiology or a quantified SDHAF1-specific gene–environment interaction. Riboflavin is a potential therapeutic cofactor, **not a demonstrated protective factor against inheriting MC2DN2**. There are no validated SDHAF1-specific effects of smoking, exercise, diet, sex, or age-related exposures on disease risk. (ghezzi2009sdhaf1encodinga pages 18-26, helman2016magneticresonanceimaging pages 1-3, maio2016diseasecausingsdhaf1mutations pages 9-11)

## 3. Phenotypes and functioning

The following are **patient- or cohort-observed features**, not population-level prevalence estimates. Descriptive HPO candidates are provided as words rather than unverified HP identifiers. In the 2012 study, **all five selected SDHAF1-positive children** had bilateral leukoencephalopathy and a white-matter succinate peak; the four biochemically complex-II-deficient children **without** this imaging phenotype did **not** have SDHAF1 variants. This is a finding in a deliberately selected nine-person cohort, not a claim of perfect sensitivity or specificity. [Ohlenbusch et al., *Orphanet Journal of Rare Diseases*, **September 2012**; https://doi.org/10.1186/1750-1172-7-69; PMID: **22995659**.] (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, ohlenbusch2012leukoencephalopathywithaccumulated media 7d1969fb)

| Phenotype; descriptive HPO candidate | Type, onset and course | Frequency or impact that can actually be supported |
|---|---|---|
| Leukoencephalopathy; abnormal cerebral white-matter morphology | MRI sign, commonly infantile; lesions can persist after an acute deterioration | Bilateral disease in **5/5 selected SDHAF1-positive** children in the 2012 series. May cause severe mobility and developmental impairment; no validated quality-of-life scale was reported. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |
| Developmental or psychomotor regression | Clinical sign, usually after initial development; may be rapid and followed by a more stable phase | Present in the originally described syndrome and several later children; no reliable SDHAF1-specific population percentage. Threatens motor, speech, and self-care skills. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |
| Spasticity, spastic tetraparesis or paraplegia; dystonia | Neurological signs beginning during early childhood; severity variable | Turkish siblings became severely motor-disabled, whereas one Norwegian child attended ordinary school at 16 years despite spastic paraplegia. Do not equate physical and cognitive disability. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |
| White-matter succinate accumulation | Biochemical/imaging abnormality detected by proton magnetic-resonance spectroscopy (¹H-MRS), around **2.40 ppm** | Seen in **5/5 selected SDHAF1-positive** children in 2012; clinically useful but not unique to the gene. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |
| Reduced SDH/complex II activity | Enzyme-assay abnormality in muscle, fibroblasts or lymphocytes | Observed in affected cases; estimates vary by tissue and individual, and a comparatively high fibroblast residual measurement does not rule out severe disease. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |
| Elevated lactate, impaired growth, seizures, or Leigh-like neuropathology | Variable laboratory, growth, neurological or pathological findings | Reported in particular individuals; **one** of the five 2012 children had Leigh-syndrome neuropathology. None is established as obligatory or has a reliable SDHAF1-specific frequency. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4) |

The five individual observations below provide the most transparent available small-series denominators and outcomes; enzyme percentages are normalized measurements from **different tissues**, not directly interchangeable severity scores. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, ohlenbusch2012leukoencephalopathywithaccumulated media 7d1969fb)

| Patient / ancestry | Homozygous allele | Onset | Brain MRI / MRS | Residual complex II activity | Last observed outcome |
|---|---|---:|---|---|---|
| 1 / Turkish | p.Arg55Pro | 10 months | Bilateral leukoencephalopathy; succinate peak | Muscle 46%; fibroblasts 24% | Died at 18 months |
| 2 / Turkish | p.Arg55Pro | 10 months | Bilateral leukoencephalopathy; succinate peak | Fibroblasts 74% | Died at 11 years |
| 3 / Norwegian | p.Gln8* | 20 months | Bilateral leukoencephalopathy; succinate peak | Fibroblasts 16% | Alive at 16 years with spastic paraparesis |
| 4 / Palestinian | p.Gly57Glu | 14 months | Bilateral leukoencephalopathy; succinate peak | Lymphocytes 39% | Died at 5 years from pneumonia |
| 5 / Palestinian | p.Gly57Glu | 4 months | Bilateral leukoencephalopathy; succinate peak | Lymphocytes 58% | Alive at 3 years |
| **Interpretive caution** | — | — | All five were SDHAF1-positive selected cases | Percentages were measured in different tissues and are not directly comparable | Small, partly related and overlapping nonpopulation sample; outcomes are neither penetrance nor prognostic estimates (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, ohlenbusch2012leukoencephalopathywithaccumulated media 7d1969fb) |


*Table: Clinical, imaging, biochemical, and outcome data for the five SDHAF1-positive individuals reported by Ohlenbusch et al. The selected, related cases and tissue-dependent enzyme measurements must not be interpreted as population frequencies or prognostic estimates.*

A separate 2016 study reviewed **19 patients across SDH-related genes**, **10** of whom had SDHAF1 mutations. In the **mixed-gene** group, onset was within two years in 19/19; motor dysfunction occurred in 19/19, spasticity in 17/19, corpus-callosum abnormalities in 18/19, and a succinate peak in 10/11 who had MRS. These percentages **must not** be entered as SDHAF1-specific phenotype frequencies; the cohort also included SDHB, SDHA and biochemically diagnosed cases and may overlap earlier reports. [Helman et al., *Annals of Neurology*, **March 2016**; https://doi.org/10.1002/ana.24572; PMID: **26749241**.] (helman2016magneticresonanceimaging pages 3-5)

## 4. Genetic and molecular information

The causal gene is **SDHAF1**, also called **LYRM8**; an independently verified HGNC identifier and gene-specific OMIM number were not available in the reviewed materials. Reported **homozygous** germline variants include **c.164G>C, p.Arg55Pro**; **c.169G>C, p.Gly57Arg**; **c.170G>A, p.Gly57Glu**; **c.22C>T, p.Gln8\***; and **c.103G>T, p.Glu35\***. The first three are missense changes; the last two predict premature termination. Variant nomenclature follows the primary reports, with p.Gln8X/p.E35* and p.Gln8*/p.Glu35* referring to stop variants. The disease association of particular alleles is supported by segregation and/or functional evidence, but **current allele-by-allele ClinVar ACMG classifications, reference-transcript normalization and gnomAD allele frequencies were not independently verified** and should not be invented. [Ghezzi 2009; Ohlenbusch 2012; Maio et al., *Cell Metabolism*, **February 2016**, https://doi.org/10.1016/j.cmet.2015.12.005, PMID: **26642834**.] (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, maio2016diseasecausingsdhaf1mutations pages 1-3, maio2016diseasecausingsdhaf1mutations pages 9-11)

These are inherited **nuclear**, not mitochondrial-genome, variants; the disease should not be described as a somatic SDH tumor syndrome. No convincing MC2DN2-specific chromosomal rearrangement, methylation defect, anticipation, germline mosaicism, or validated modifier locus was identified. SDHAF3 participates in the same assembly process but has **not** thereby become an established modifier of clinical SDHAF1 disease. (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1, maio2016diseasecausingsdhaf1mutations pages 3-4, na2014thelyrfactors pages 1-2)

## 5. Environmental information

No non-genetic exposure or infectious agent is established as a cause. Fever/illness can coincide with deterioration, so prompt management of intercurrent illness is a reasonable precaution, but its preventive effect in SDHAF1 carriers has not been measured. No SDHAF1-specific evidence establishes benefit from a particular diet, exercise program, toxin avoidance regimen, vaccine, or pollution intervention. The experimental SDH inhibitor 3-nitropropionic acid served as a **laboratory comparator**, not a documented patient exposure. (ghezzi2009sdhaf1encodinga pages 18-26, helman2016magneticresonanceimaging pages 1-3, maio2016diseasecausingsdhaf1mutations pages 8-9)

## 6. Mechanism and pathophysiology

**Ordered causal chain — established biochemical steps first; tissue-level links explicitly qualified:**

1. **Biallelic SDHAF1 pathogenic variants lead to** defective SDHAF1 assembly-factor function or absence of functional protein. (ghezzi2009sdhaf1encodinga pages 1-7, maio2016diseasecausingsdhaf1mutations pages 3-4)
2. **Impaired SDHAF1 binding to SDHB and recruitment of the ISCU–HSC20–HSPA9 iron–sulfur transfer apparatus leads to** impaired iron–sulfur cofactor incorporation into SDHB. The human-cell binding and iron-incorporation defects were experimentally demonstrated; a proposed precise coupling arrangement of donor clusters remains a model. (maio2016diseasecausingsdhaf1mutations pages 1-3, maio2016diseasecausingsdhaf1mutations pages 3-4, maio2016diseasecausingsdhaf1mutations pages 8-9)
3. **Defective SDHB maturation leads to** reduced SDHB stability and LONP1-mediated degradation, which **results in** impaired holo-complex-II assembly and succinate:ubiquinone oxidoreductase activity. Re-expression of normal SDHAF1 rescued SDHB abundance and enzyme function in patient-derived cells. (maio2016diseasecausingsdhaf1mutations pages 3-4, maio2016diseasecausingsdhaf1mutations pages 7-8, maio2016diseasecausingsdhaf1mutations pages 5-7)
4. **Insufficient complex-II function leads to** impaired succinate oxidation and electron transfer, which **results in** elevated succinate in patient cells and affected white matter and can constrain oxidative metabolism. White-matter succinate and selective complex-II deficiency are observed clinically; a precise patient-brain ATP deficit was **inferred**, not directly measured. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, maio2016diseasecausingsdhaf1mutations pages 1-3, maio2016diseasecausingsdhaf1mutations pages 8-9)
5. **Branch A:** Succinate accumulation **is associated with** raised HIF-1α/HIF-2α in patient fibroblasts; inhibition of α-ketoglutarate-dependent prolyl hydroxylases is a plausible causal explanation, **not** an established mechanism of white-matter damage in patients. **Branch B:** In other SDH-deficient contexts, succinate **can inhibit** DNA/histone demethylases; SDHAF1-specific patient-brain epigenetic reprogramming has **not** been shown. (maio2016diseasecausingsdhaf1mutations pages 7-8, estebanamo2024succinatedehydrogenaseand pages 2-4, maio2016diseasecausingsdhaf1mutations pages 8-9)
6. **The combined metabolic lesion is inferred to lead to** injury of vulnerable developing neural/white-matter systems, which **results in** regression, spasticity and MRI-visible leukoencephalopathy. Human MRI establishes anatomical involvement, but the exact initiating cell population and relative roles of energy failure, oxidative injury, demyelination and cell death remain undetermined. (ghezzi2009sdhaf1encodinga pages 1-7, helman2016magneticresonanceimaging pages 1-3, na2014thelyrfactors pages 1-2)

The upstream pathway is mitochondrial **iron–sulfur-cluster delivery and complex-II assembly**; its immediate downstream pathways are **succinate oxidation, the tricarboxylic-acid cycle and respiratory electron transfer**. This is more specific than attributing disease to Wnt, MAPK, PI3K–AKT or mTOR, none of which was established as a causal SDHAF1 patient pathway. Yeast experiments implicate protection of assembly intermediates from oxidants, but that is not proof of a particular human-brain oxidative-stress mechanism. Neither primary autoimmunity nor immunodeficiency is established. Relevant *uncoded* GO candidates for subsequent ontology curation are iron–sulfur-cluster assembly, mitochondrial respiratory-chain complex-II assembly, succinate dehydrogenase activity, tricarboxylic-acid-cycle process, electron transport and mitochondrial matrix/inner-membrane localization. [Na et al., *Cell Metabolism*, **August 2014**; https://doi.org/10.1016/j.cmet.2014.05.014; Maio et al. 2016.] (maio2016diseasecausingsdhaf1mutations pages 1-3, maio2016diseasecausingsdhaf1mutations pages 3-4, na2014thelyrfactors pages 1-2, na2014thelyrfactors pages 2-4)

**Profiling and newer research.** Immunoblots, enzyme assays, iron incorporation, metabolite quantification and rescue experiments provide *targeted proteomic/metabolic evidence*, rather than a validated diagnostic multi-omics signature. A **September 2024** expert review discusses succinate-linked metabolic and epigenetic adaptations largely in **SDH-deficient tumors or experimental cells**; these must not be relabeled as demonstrated SDHAF1 infant-brain changes. No disease-specific single-cell atlas, spatial-transcriptomic map, lipidomic biomarker, or disease-validated CRISPR screening result was established from the retrieved clinical studies. [Esteban-Amo et al., *Biomedicines* 2024; https://doi.org/10.3390/biomedicines12092050.] (estebanamo2024succinatedehydrogenaseand pages 2-4, maio2016diseasecausingsdhaf1mutations pages 8-9, estebanamo2024succinatedehydrogenaseand pages 1-2)

## 7. Anatomical structures affected

**Organ/system:** the brain’s white matter and motor pathways are the principal documented sites; cerebral and cerebellar white matter, corpus callosum, corticospinal tracts, pons and sometimes spinal cord or thalamus can be involved. The particularly detailed distribution comes from a **mixed SDHA/SDHB/SDHAF1 cohort**, whereas cerebral and cerebellar leukoencephalopathy with relative peripheral U-fiber sparing was also described in SDHAF1 patients. Bilateral involvement is usual in reported imaging. A single SDHAF1 patient had Leigh-type neuropathology; heart, liver and kidney involvement described in other complex-II genotypes should not automatically be attributed to this subtype. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, helman2016magneticresonanceimaging pages 1-3)

**Tissue/cells:** white-matter lesions implicate oligodendroglial/myelin and axonal circuitry as **candidate** affected populations, but cell-type-selective patient pathology was not established. Fibroblasts are **experimental assay cells**, not evidence that skin is a primary symptomatic organ. **Subcellular:** SDHAF1 acts in mitochondria during maturation of SDHB; the mature SDH catalytic core associates with the inner mitochondrial membrane. Suggested *uncoded* Cell Ontology candidates are oligodendrocyte and neuron; suggested *uncoded* anatomical candidates are cerebral white matter, cerebellar white matter, corpus callosum, pons and spinal cord. (maio2016diseasecausingsdhaf1mutations pages 1-3, helman2016magneticresonanceimaging pages 1-3, na2014thelyrfactors pages 1-2)

## 8. Temporal development

Reported onset in the individually described 2012 SDHAF1 cases ranged from **4 to 20 months**. The original kindreds often had approximately **6–11 months** of apparently normal early development, then abrupt or subacute motor regression. There is no validated formal staging scheme: a practical descriptive sequence is an initial developmental period, a deterioration episode, and either later stabilization/residual disability or further progression and complications. One Norwegian child had largely unchanged lesions between ages four and nine and was alive at 16; other children died in infancy or childhood. These cases establish **variable course**, not a predictable genotype-specific trajectory. Spontaneous recovery, remission probability and an optimal intervention window have not been quantified. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4)

## 9. Inheritance and population

Inheritance is **autosomal recessive**: reported affected children carry homozygous variants, with heterozygous unaffected relatives in documented families. For two carrier parents, the *Mendelian expectation* is 25% affected, 50% carrier and 25% noncarrier offspring per pregnancy; these are reproductive probabilities, **not** measured penetrance. Cases were described in Turkish, Italian, Norwegian and Palestinian families; this does not establish ethnic-specific prevalence, geographic restriction, or a founder allele. Several pedigrees were consanguineous. Available observations do not support robust numerical estimates of penetrance, carrier frequency, incidence, prevalence, sex ratio, anticipation or mosaicism. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4)

A frequent numerical pitfall is interpreting a figure for **all isolated complex-II deficiency**—approximately **2% of respiratory-chain deficiency diagnoses** in one older report—as prevalence of SDHAF1 disease. Likewise, **5/9** in Ohlenbusch’s *preselected complex-II-deficient* cohort and **10/19** in Helman’s *selected SDH-leukoencephalopathy* cohort are diagnostic-series fractions, not population rates. [Alston et al., *Journal of Medical Genetics* 2012; https://doi.org/10.1136/jmedgenet-2012-101146.] (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, maio2016diseasecausingsdhaf1mutations pages 1-3, helman2016magneticresonanceimaging pages 3-5)

## 10. Diagnostics

**Practical diagnostic pathway:** recognize infantile regression and spasticity; obtain brain **MRI including diffusion imaging and proton MRS**; investigate respiratory-chain enzyme function; and identify **biallelic pathogenic SDHAF1 variants** with appropriate segregation and, for uncertain alleles, functional corroboration. MRI may show symmetric white-matter and motor-tract changes with relative U-fiber sparing; an MRS singlet near **2.40 ppm** raises suspicion for excess succinate but does not on its own identify the gene. One prospective diagnostic expert assessment emphasizes combining MRI pattern recognition with sequencing rather than relying on imaging alone. [Helman et al. 2016; Alves and Whitehead, *Neurotherapeutics*, **January 2024**, https://doi.org/10.1016/j.neurot.2024.e00324.] (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, helman2016magneticresonanceimaging pages 1-3)

**Functional/laboratory tests:** assay succinate dehydrogenase and preferably complex-II succinate:ubiquinone activity in muscle or cultured fibroblasts, normalized against appropriate laboratory controls such as citrate synthase; lymphocyte testing was informative in some cases. Assess other complexes to determine whether the defect is relatively isolated. SDHB abundance and assembly on immunoblot/native gel, plus experimental wild-type gene rescue when necessary, can strengthen variant interpretation. Lactate may be abnormal but is nonspecific and need not be elevated. A normal or higher residual activity in one tissue should not override compelling molecular and clinical evidence. No blood or urine marker has been validated as a standalone MC2DN2 screening test. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, maio2016diseasecausingsdhaf1mutations pages 7-8, mosegaard2020riboflavindeficiency—implicationsfor pages 14-15)

**Genetic-testing choice:** a comprehensive nuclear mitochondrial-disease/leukodystrophy panel should include **SDHAF1**, SDH structural genes and relevant mimics; exome or genome sequencing is appropriate if the initial panel is unrevealing or the presentation is atypical. Targeted familial-variant testing is useful after an allele is established. A **May 2024** French genetically confirmed mitochondrial-disorder/mimic cohort included **397 people**, found variants across **172 genes**, and identified **253 novel variants**; these figures support broad genomic evaluation but **are not SDHAF1-specific performance estimates**. WES/WGS was particularly useful for phenocopies in that cohort. [Rouzier et al., *Annals of Clinical and Translational Neurology* 2024; https://doi.org/10.1002/acn3.52062.] (rouzier2024primarymitochondrialdisorders pages 4-6, rouzier2024primarymitochondrialdisorders pages 1-2, helman2016magneticresonanceimaging pages 1-3)

**Tests with limited or no routine role for this single-gene disorder:** chromosomal microarray, karyotype and FISH are not the primary tests for sequence variants; mitochondrial-DNA sequencing alone cannot rule out a nuclear SDHAF1 defect. Repeat-expansion testing, liquid biopsy, tumor SDHB immunohistochemistry, broad RNA-seq/proteomics, and epigenetic profiling are not established routine MC2DN2-specific tests. EEG is warranted if seizures are suspected, but no characteristic SDHAF1 EEG, ECG or nerve-conduction signature was established. Differential diagnoses include SDHA/SDHB/SDHD-related complex-II disease and other mitochondrial leukodystrophies; the combination of **genotype plus enzyme defect** resolves the gene-specific diagnosis. (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, helman2016magneticresonanceimaging pages 3-5)

## 11. Outcomes and prognosis

The 2012 report documented death at **18 months, five years and 11 years** in three of five described SDHAF1-positive children, with two alive at the reported ages of **three and 16 years**. The 16-year-old had spastic paraplegia but normal-range tested cognition and ordinary school attendance with facilitation. In the 2016 **mixed-gene** SDH cohort, **six of 19** died, often from pneumonia or respiratory failure; that proportion is **not an SDHAF1 mortality rate**. Severe motor disability, loss of milestones, respiratory complications and care needs can markedly affect daily function, but no validated disease-specific EQ-5D, SF-36, PROMIS, median survival, or lifetime risk estimates were found. Neither residual enzyme percentages from differing tissues nor an individual allele is a validated prognostic biomarker. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, helman2016magneticresonanceimaging pages 3-5)

## 12. Treatment and applications

**Riboflavin, an FAD precursor, has the strongest disease-specific treatment rationale but limited clinical evidence.** Primary authors reported neurologically stable or improved SDHAF1 patients receiving **50–100 mg/day orally**, with monitoring described for **up to 80 months**. The available primary passage does **not** establish how many independent treated patients benefited, a controlled response rate, or reversal of brain MRI abnormalities. A later review tabulated improvement in **three reported patients**, but those observations may overlap and cannot support a 100% success claim. [Maio et al. 2016; Mosegaard et al., *International Journal of Molecular Sciences*, **May 2020**, https://doi.org/10.3390/ijms21113847.] (mosegaard2020riboflavindeficiency—implicationsfor pages 14-15, maio2016diseasecausingsdhaf1mutations pages 9-11)

**Mechanistic distinction:** in SDHAF1 patient fibroblasts, **14 days of 2 mg/L riboflavin** increased SDHA flavinylation approximately **five- to sixfold**, approximately doubled measured SDH catalytic activity, and decreased cellular succinate and HIF. It **did not restore the full complex-II succinate:ubiquinone activity**, because the SDHB assembly lesion persisted. These are **in-vitro effects**, not a patient dose, plasma response rate or proof of neurological efficacy. A **2026** systematic review of riboflavin in inherited metabolic disease classified its effectiveness in *complex I and II deficiency* as **uncertain** and advised clearly defined outcome criteria where a trial is considered; it did not establish an MC2DN2-specific standard regimen. [Maio et al. 2016; Jaeger et al., *Journal of Inherited Metabolic Disease*, **April 2026**, https://doi.org/10.1002/jimd.70190.] (maio2016diseasecausingsdhaf1mutations pages 8-9, maio2016diseasecausingsdhaf1mutations pages 9-11)

**Care delivery:** individualized metabolic/neurological assessment, nutritional and swallowing support as required, treatment of seizures when present, management of respiratory infections and rehabilitation for spasticity, mobility, communication and activities of daily living are reasonable symptom-directed measures; controlled SDHAF1-specific outcomes are unavailable. No disease-specific approved gene replacement, genome editing, RNA therapy, cell therapy, immunotherapy, targeted oncometabolite drug, surgery, or validated combination algorithm was identified. Searches of the available trial registry returned **no clearly SDHAF1-specific interventional trial**; absence from a search does not prove none exists worldwide. SDHAF1-specific pharmacogenomic rules, treatment response rates and adverse-event rates were not established. Because an authoritative intervention-ontology lookup was not available, NCIT identifiers are intentionally omitted rather than guessed. (edvardson2016complexiideficiency pages 4-7, maio2016diseasecausingsdhaf1mutations pages 9-11)

## 13. Prevention

**Primary:** ordinary lifestyle or vaccination cannot prevent inheritance of two pathogenic SDHAF1 alleles. Offer family genetic counseling, parental carrier confirmation, reproductive risk assessment and, when the familial variants are known, discussion of prenatal or preimplantation testing according to patient preferences and local practice. **Secondary:** promptly evaluate at-risk siblings and symptomatic children with familial-variant testing and clinical/imaging assessment as appropriate; no MC2DN2-specific population newborn-screening assay was established. **Tertiary:** monitor neurological, nutritional and respiratory health and address preventable complications; an illness-management plan is prudent but not proven to prevent regression. Vaccination follows routine clinical judgment rather than an MC2DN2-specific vaccine schedule or contraindication. Population environmental control and antimicrobial prophylaxis have no established disease-specific role. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4, helman2016magneticresonanceimaging pages 1-3)

## 14. Other species and naturally occurring disease

The **documented natural patient disease is human**. The yeast *Saccharomyces cerevisiae* SDHAF1 functional counterpart is reported as **Sdh6/YDR379C-A**; its experimental loss does **not** establish a naturally occurring veterinary case. The retrieved sources did not establish spontaneous SDHAF1-associated disease in a companion-animal breed, an applicable breed identifier, veterinary frequency, or a cross-species clinical syndrome. Because the disorder is an inherited assembly defect rather than an infection, **zoonotic transmission is not applicable**. Species-taxonomy and ortholog-gene database identifiers were not independently verified and are not assigned here. (na2014thelyrfactors pages 1-2, na2014thelyrfactors pages 2-4, ghezzi2009sdhaf1encodinga pages 7-12)

## 15. Models and research uses

**Patient-derived cells:** SDHAF1-mutant fibroblasts and SDHAF1 knockdown cells exhibit reduced SDHB maturation and complex-II activity; wild-type SDHAF1 re-expression provides a useful functional rescue assay. These models support biochemical causality and riboflavin mechanism but cannot reproduce a developing brain’s motor disability or white-matter anatomy. (maio2016diseasecausingsdhaf1mutations pages 3-4, maio2016diseasecausingsdhaf1mutations pages 7-8, maio2016diseasecausingsdhaf1mutations pages 9-11)

**Yeast:** deletion of **Sdh6/YDR379C-A** produces a selective SDH/respiratory-growth defect rescued by the normal yeast allele, while disease-analog substitutions fail to rescue. Yeast is informative for assembly and variant testing but lacks the human brain phenotype. The widely cited fly mutant with muscular and neuronal dysfunction disrupts **SDHAF3**, **not SDHAF1**; zebrafish **sdhb** models and other SDH-subunit models must also not be catalogued as MC2DN2 models. No disease-validated SDHAF1-specific mouse, zebrafish, fly, organoid or iPSC neurodevelopmental model was substantiated by the reviewed sources. (na2014thelyrfactors pages 1-2, na2014thelyrfactors pages 2-4, ghezzi2009sdhaf1encodinga pages 7-12)

### Evidence-interpretation summary

The strongest **human clinical** evidence is the genotype–phenotype series and MRI/MRS observations from **2009, 2012 and 2016**; the strongest **experimental causal** evidence is patient-cell rescue and iron–sulfur transfer work published in **2016**. The **2024** reviews and sequencing cohort refine pathway interpretation and diagnostic practice but do not supply a new, population-representative SDHAF1 natural-history estimate. No disease-specific prevalence, robust phenotype frequencies across all affected people, penetrance, validated survival model, or controlled therapeutic response rate should be entered into a knowledge base on the basis of these small and potentially overlapping series. (ghezzi2009sdhaf1encodinga pages 1-7, ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2, maio2016diseasecausingsdhaf1mutations pages 1-3, rouzier2024primarymitochondrialdisorders pages 4-6, estebanamo2024succinatedehydrogenaseand pages 2-4, helman2016magneticresonanceimaging pages 3-5)

References

1. (OpenTargets Search: mitochondrial complex II deficiency nuclear type 2-SDHAF1): Open Targets Query (mitochondrial complex II deficiency nuclear type 2-SDHAF1, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (ghezzi2009sdhaf1encodinga pages 1-7): Daniele Ghezzi, Paola Goffrini, Graziella Uziel, Rita Horvath, Thomas Klopstock, Hanns Lochmüller, Pio D'Adamo, Paolo Gasparini, Tim M Strom, Holger Prokisch, Federica Invernizzi, Ileana Ferrero, and Massimo Zeviani. Sdhaf1, encoding a lyr complex-ii specific assembly factor, is mutated in sdh-defective infantile leukoencephalopathy. Nature Genetics, 41:654-656, Jun 2009. URL: https://doi.org/10.1038/ng.378, doi:10.1038/ng.378. This article has 335 citations and is from a highest quality peer-reviewed journal.

3. (ohlenbusch2012leukoencephalopathywithaccumulated pages 1-2): Andreas Ohlenbusch, Simon Edvardson, Johannes Skorpen, Alf Bjornstad, Ann Saada, Orly Elpeleg, Jutta Gärtner, and Knut Brockmann. Leukoencephalopathy with accumulated succinate is indicative of sdhaf1 related complex ii deficiency. Orphanet Journal of Rare Diseases, 7:69-69, Sep 2012. URL: https://doi.org/10.1186/1750-1172-7-69, doi:10.1186/1750-1172-7-69. This article has 72 citations and is from a peer-reviewed journal.

4. (maio2016diseasecausingsdhaf1mutations pages 1-3): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

5. (ghezzi2009sdhaf1encodinga pages 18-26): Daniele Ghezzi, Paola Goffrini, Graziella Uziel, Rita Horvath, Thomas Klopstock, Hanns Lochmüller, Pio D'Adamo, Paolo Gasparini, Tim M Strom, Holger Prokisch, Federica Invernizzi, Ileana Ferrero, and Massimo Zeviani. Sdhaf1, encoding a lyr complex-ii specific assembly factor, is mutated in sdh-defective infantile leukoencephalopathy. Nature Genetics, 41:654-656, Jun 2009. URL: https://doi.org/10.1038/ng.378, doi:10.1038/ng.378. This article has 335 citations and is from a highest quality peer-reviewed journal.

6. (ohlenbusch2012leukoencephalopathywithaccumulated pages 4-5): Andreas Ohlenbusch, Simon Edvardson, Johannes Skorpen, Alf Bjornstad, Ann Saada, Orly Elpeleg, Jutta Gärtner, and Knut Brockmann. Leukoencephalopathy with accumulated succinate is indicative of sdhaf1 related complex ii deficiency. Orphanet Journal of Rare Diseases, 7:69-69, Sep 2012. URL: https://doi.org/10.1186/1750-1172-7-69, doi:10.1186/1750-1172-7-69. This article has 72 citations and is from a peer-reviewed journal.

7. (ohlenbusch2012leukoencephalopathywithaccumulated pages 2-4): Andreas Ohlenbusch, Simon Edvardson, Johannes Skorpen, Alf Bjornstad, Ann Saada, Orly Elpeleg, Jutta Gärtner, and Knut Brockmann. Leukoencephalopathy with accumulated succinate is indicative of sdhaf1 related complex ii deficiency. Orphanet Journal of Rare Diseases, 7:69-69, Sep 2012. URL: https://doi.org/10.1186/1750-1172-7-69, doi:10.1186/1750-1172-7-69. This article has 72 citations and is from a peer-reviewed journal.

8. (maio2016diseasecausingsdhaf1mutations pages 3-4): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

9. (maio2016diseasecausingsdhaf1mutations pages 8-9): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

10. (helman2016magneticresonanceimaging pages 1-3): Guy Helman, Ljubica Caldovic, Matthew T. Whitehead, Cas Simons, Knut Brockmann, Simon Edvardson, Renkui Bai, Isabella Moroni, J. Michael Taylor, Keith Van Haren, Ryan J. Taft, Adeline Vanderver, and Marjo S. van der Knaap. Magnetic resonance imaging spectrum of succinate dehydrogenase–related infantile leukoencephalopathy. Annals of Neurology, 79:379-386, Mar 2016. URL: https://doi.org/10.1002/ana.24572, doi:10.1002/ana.24572. This article has 54 citations and is from a highest quality peer-reviewed journal.

11. (maio2016diseasecausingsdhaf1mutations pages 9-11): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

12. (ohlenbusch2012leukoencephalopathywithaccumulated media 7d1969fb): Andreas Ohlenbusch, Simon Edvardson, Johannes Skorpen, Alf Bjornstad, Ann Saada, Orly Elpeleg, Jutta Gärtner, and Knut Brockmann. Leukoencephalopathy with accumulated succinate is indicative of sdhaf1 related complex ii deficiency. Orphanet Journal of Rare Diseases, 7:69-69, Sep 2012. URL: https://doi.org/10.1186/1750-1172-7-69, doi:10.1186/1750-1172-7-69. This article has 72 citations and is from a peer-reviewed journal.

13. (helman2016magneticresonanceimaging pages 3-5): Guy Helman, Ljubica Caldovic, Matthew T. Whitehead, Cas Simons, Knut Brockmann, Simon Edvardson, Renkui Bai, Isabella Moroni, J. Michael Taylor, Keith Van Haren, Ryan J. Taft, Adeline Vanderver, and Marjo S. van der Knaap. Magnetic resonance imaging spectrum of succinate dehydrogenase–related infantile leukoencephalopathy. Annals of Neurology, 79:379-386, Mar 2016. URL: https://doi.org/10.1002/ana.24572, doi:10.1002/ana.24572. This article has 54 citations and is from a highest quality peer-reviewed journal.

14. (na2014thelyrfactors pages 1-2): Un Na, Wendou Yu, James Cox, Daniel K. Bricker, Knut Brockmann, Jared Rutter, Carl S. Thummel, and Dennis R. Winge. The lyr factors sdhaf1 and sdhaf3 mediate maturation of the iron-sulfur subunit of succinate dehydrogenase. Cell metabolism, 20 2:253-66, Aug 2014. URL: https://doi.org/10.1016/j.cmet.2014.05.014, doi:10.1016/j.cmet.2014.05.014. This article has 151 citations and is from a highest quality peer-reviewed journal.

15. (maio2016diseasecausingsdhaf1mutations pages 7-8): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

16. (maio2016diseasecausingsdhaf1mutations pages 5-7): Nunziata Maio, Daniele Ghezzi, Daniela Verrigni, Teresa Rizza, Enrico Bertini, Diego Martinelli, Massimo Zeviani, Anamika Singh, Rosalba Carrozzo, and Tracey A. Rouault. Disease-causing sdhaf1 mutations impair transfer of fe-s clusters to sdhb. Cell metabolism, 23 2:292-302, Feb 2016. URL: https://doi.org/10.1016/j.cmet.2015.12.005, doi:10.1016/j.cmet.2015.12.005. This article has 135 citations and is from a highest quality peer-reviewed journal.

17. (estebanamo2024succinatedehydrogenaseand pages 2-4): María J. Esteban-Amo, Patricia Jiménez-Cuadrado, Pablo Serrano-Lorenzo, Miguel Á. de la Fuente, and María Simarro. Succinate dehydrogenase and human disease: novel insights into a well-known enzyme. Biomedicines, 12:2050, Sep 2024. URL: https://doi.org/10.3390/biomedicines12092050, doi:10.3390/biomedicines12092050. This article has 66 citations.

18. (na2014thelyrfactors pages 2-4): Un Na, Wendou Yu, James Cox, Daniel K. Bricker, Knut Brockmann, Jared Rutter, Carl S. Thummel, and Dennis R. Winge. The lyr factors sdhaf1 and sdhaf3 mediate maturation of the iron-sulfur subunit of succinate dehydrogenase. Cell metabolism, 20 2:253-66, Aug 2014. URL: https://doi.org/10.1016/j.cmet.2014.05.014, doi:10.1016/j.cmet.2014.05.014. This article has 151 citations and is from a highest quality peer-reviewed journal.

19. (estebanamo2024succinatedehydrogenaseand pages 1-2): María J. Esteban-Amo, Patricia Jiménez-Cuadrado, Pablo Serrano-Lorenzo, Miguel Á. de la Fuente, and María Simarro. Succinate dehydrogenase and human disease: novel insights into a well-known enzyme. Biomedicines, 12:2050, Sep 2024. URL: https://doi.org/10.3390/biomedicines12092050, doi:10.3390/biomedicines12092050. This article has 66 citations.

20. (mosegaard2020riboflavindeficiency—implicationsfor pages 14-15): Signe Mosegaard, Graziana Dipace, Peter Bross, Jasper Carlsen, Niels Gregersen, and Rikke Katrine Jentoft Olsen. Riboflavin deficiency—implications for general human health and inborn errors of metabolism. International Journal of Molecular Sciences, 21:3847, May 2020. URL: https://doi.org/10.3390/ijms21113847, doi:10.3390/ijms21113847. This article has 264 citations.

21. (rouzier2024primarymitochondrialdisorders pages 4-6): Cécile Rouzier, Emmanuelle Pion, Annabelle Chaussenot, Céline Bris, Samira Ait‐El‐Mkadem Saadi, Valérie Desquiret‐Dumas, Naïg Gueguen, Konstantina Fragaki, Patrizia Amati‐Bonneau, Giulia Barcia, Pauline Gaignard, Julie Steffann, Alessandra Pennisi, Jean‐Paul Bonnefont, Elise Lebigot, Sylvie Bannwarth, Bruno Francou, Benoit Rucheton, Damien Sternberg, Marie‐Laure Martin‐Negrier, Aurélien Trimouille, Gaëlle Hardy, Stéphane Allouche, Cécile Acquaviva‐Bourdain, Cécile Pagan, Anne‐Sophie Lebre, Pascal Reynier, Mireille Cossee, Shahram Attarian, Véronique Paquis‐Flucklinger, and Vincent Procaccio. Primary mitochondrial disorders and mimics: insights from a large french cohort. Annals of Clinical and Translational Neurology, 11:1478-1491, May 2024. URL: https://doi.org/10.1002/acn3.52062, doi:10.1002/acn3.52062. This article has 22 citations and is from a peer-reviewed journal.

22. (rouzier2024primarymitochondrialdisorders pages 1-2): Cécile Rouzier, Emmanuelle Pion, Annabelle Chaussenot, Céline Bris, Samira Ait‐El‐Mkadem Saadi, Valérie Desquiret‐Dumas, Naïg Gueguen, Konstantina Fragaki, Patrizia Amati‐Bonneau, Giulia Barcia, Pauline Gaignard, Julie Steffann, Alessandra Pennisi, Jean‐Paul Bonnefont, Elise Lebigot, Sylvie Bannwarth, Bruno Francou, Benoit Rucheton, Damien Sternberg, Marie‐Laure Martin‐Negrier, Aurélien Trimouille, Gaëlle Hardy, Stéphane Allouche, Cécile Acquaviva‐Bourdain, Cécile Pagan, Anne‐Sophie Lebre, Pascal Reynier, Mireille Cossee, Shahram Attarian, Véronique Paquis‐Flucklinger, and Vincent Procaccio. Primary mitochondrial disorders and mimics: insights from a large french cohort. Annals of Clinical and Translational Neurology, 11:1478-1491, May 2024. URL: https://doi.org/10.1002/acn3.52062, doi:10.1002/acn3.52062. This article has 22 citations and is from a peer-reviewed journal.

23. (edvardson2016complexiideficiency pages 4-7): Simon Edvardson and Ann Saada (Reisch). Complex ii deficiency: leukoencephalopathy due to mutated sdhaf1. ArXiv, pages 265-272, Jan 2016. URL: https://doi.org/10.1016/b978-0-12-800877-5.00030-9, doi:10.1016/b978-0-12-800877-5.00030-9. This article has 0 citations.

24. (ghezzi2009sdhaf1encodinga pages 7-12): Daniele Ghezzi, Paola Goffrini, Graziella Uziel, Rita Horvath, Thomas Klopstock, Hanns Lochmüller, Pio D'Adamo, Paolo Gasparini, Tim M Strom, Holger Prokisch, Federica Invernizzi, Ileana Ferrero, and Massimo Zeviani. Sdhaf1, encoding a lyr complex-ii specific assembly factor, is mutated in sdh-defective infantile leukoencephalopathy. Nature Genetics, 41:654-656, Jun 2009. URL: https://doi.org/10.1038/ng.378, doi:10.1038/ng.378. This article has 335 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Mitochondrial_Complex_II_Deficiency_Nuclear_Type_2-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000047 Table 1 summarizes the clinical, neuroradiological, biochemical, and genetic features of five patients with SDHAF1 mutations (Patie](Mitochondrial_Complex_II_Deficiency_Nuclear_Type_2-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 10 |
| On topic | 2 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1136/jmedgenet-2012-101146` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.3390/ijms21113847` (6 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/ng.378`: "We report mutations in SDHAF1, encoding a new LYR-motif protein, in infantile leukoencephalopathy."
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619166` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.