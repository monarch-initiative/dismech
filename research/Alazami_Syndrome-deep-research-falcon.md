---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T11:22:39.055778'
end_time: '2026-12-14T11:29:01.948154'
duration_seconds: 382.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Alazami Syndrome
  mondo_id: MONDO:0014031
  category: Mendelian
  causal_genes: LARP7
  omim_id: OMIM:615071
  synonyms: ALAZS
provider_config:
  trajectory_id: 9724477b-e190-40d4-ae35-9e387fdd5d8c
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9724477b-e190-40d4-ae35-9e387fdd5d8c
trajectory_id: 9724477b-e190-40d4-ae35-9e387fdd5d8c
answer_status: successful
citation_count: 56
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 7
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 7
  not_configured: 1
  not_configured_terms:
  - OMIM:615071
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Alazami_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Alazami_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000058 I have extracted Figure 4, which shows
    the LARP7 pathogenic variant domain map. This lollipop chart illustrates various
    deleterious'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Alazami Syndrome
- **MONDO ID:** MONDO:0014031 (if available)
- **Causal gene(s):** LARP7
- **OMIM:** OMIM:615071
- **Synonyms:** ALAZS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Alazami Syndrome** covering all of the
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

# Alazami syndrome: disease-characteristics research report

**Alazami syndrome is caused by biallelic pathogenic variants in *LARP7*.** It is a rare, autosomal-recessive developmental disorder in which impaired growth, intellectual disability, developmental delay, and recognizable—but variable—facial features predominate. The foundational study linked a *LARP7* loss-of-function variant to depletion of the regulatory 7SK RNA in affected-family cells. This report concerns **MONDO:0014031 (Alazami syndrome)** and **OMIM:615071**, not a similarly named disorder caused by another gene. The clinical evidence consists principally of published, individually evaluated patients and small families, subsequently assembled into disease-level reviews; it is not a population-based electronic-health-record cohort. (alazami2012lossoffunction pages 1-2, alazami2012lossoffunction pages 4-5, fauntleroylove2023a2yearoldchild pages 1-2)

**Evidence and curation conventions.** “Human” below denotes findings in affected people or their cells; “model” denotes experimental animals or cultured cells. A proposed association in one patient is not treated as an established syndrome feature. Numerical phenotype fractions describe *reported, assessed cases*, not population frequencies. Publications from 2025–2026 are included where they materially update the 2023–2024 evidence; the zebrafish study is identified as a **preprint**. Citations link to retrieved publications; a PMID is not supplied where it could not be verified in the retrieved material.

## 1. Disease information and identifiers

The syndrome was clinically delineated by Alazami and colleagues in 2012 after an earlier report implicated *LARP7* in recessive intellectual disability. Names used in the literature include **Alazami syndrome**, **ALAZS**, and descriptive terms such as *LARP7-related neurodevelopmental disorder* or *syndromic primordial dwarfism*. The supported disease identifier is **MONDO:0014031 (Alazami syndrome)**, supplied for this research entry; the retrieved clinical papers explicitly identify **OMIM:615071**. A verified syndrome-specific Orphanet, ICD-10/ICD-11, or MeSH identifier was not established from the accessed sources and should not be entered by inference. (zhao2025developmentandcharacterization pages 1-6, fauntleroylove2023a2yearoldchild pages 1-2, sharafeldin2026expandingthephenotypic pages 1-2)

The original paper’s abstract describes “a syndromic form of PD associated with severe intellectual disability and distinct facial features,” and attributes it to “depletion of 7SK … due to mutation of its chaperone LARP7.” These are direct statements of the investigators, not estimates of how often the disorder occurs. **Source:** *Human Mutation*, published online **3 August 2012**; DOI [10.1002/humu.22175](https://doi.org/10.1002/humu.22175). (alazami2012lossoffunction pages 1-2)

## 2. Etiology, risk and protective factors

**Established cause:** germline, usually homozygous or compound-heterozygous, *LARP7* variants that impair protein function. Frameshift, nonsense, splice-altering, and larger deletion alleles predominate; rare disease-associated missense alleles are now reported. A 2025 study classified homozygous **NM_016648.4:c.161A>T, p.Asp54Val** as *likely pathogenic* after additional evidence, and **c.651_655delGAAGA, p.Lys219Glu\*** as *pathogenic*. It cautioned that structural modeling alone requires confirmation. The 2026 seven-person study reported **c.1113_1116del**, **c.997+2T>C**, and **c.518T>C, p.Phe173Ser**; its splice prediction and missense modeling should not be mistaken for direct functional confirmation of every allele. (ambrose2025functionalcharacterizationof pages 1-2, ambrose2025functionalcharacterizationof pages 3-5, sharafeldin2026expandingthephenotypic pages 2-4)

**Familial risk:** two carrier parents can have an affected child under recessive inheritance; consanguinity increases the probability that both parents carry the same rare allele, but is **not required**. A nonconsanguineous 2024 family illustrates another route: maternal chromosome-4 isodisomy rendered a maternally transmitted *LARP7* frameshift homozygous. This changes counseling for that family and does **not** imply that uniparental disomy is the usual cause. Family-specific recurrence assessment therefore depends on parental segregation and, where indicated, copy-number and uniparental-disomy analysis. (amelie2024exomesequencingdetects pages 1-2, amelie2024exomesequencingdetects pages 3-4, fauntleroylove2023a2yearoldchild pages 1-2)

No validated susceptibility locus, disease-severity modifier, protective allele, environmental cause, protective diet or lifestyle, or specific gene–environment interaction has been demonstrated for this Mendelian syndrome. Intercurrent infection can affect a patient’s clinical course—as in a child whose stroke occurred during meningitis—but is not its genetic cause. Claims of a male predisposition to immune abnormalities remain preliminary: the 2026 observation involved only **three affected males**. (fauntleroylove2023a2yearoldchild pages 1-2, sharafeldin2026expandingthephenotypic pages 5-8, sharafeldin2026expandingthephenotypic pages 2-4)

## 3. Phenotypes and functioning

**Core features.** Growth restriction may begin prenatally or appear postnatally; short stature, low weight, motor and speech delay, intellectual disability, and facial dysmorphism are prominent. Reported facial findings include triangular or long face, prominent forehead, midface/malar hypoplasia, deep-set eyes, broad nasal tip or root, short philtrum, and low-set ears. Severity and combination vary between families and even siblings. These are principally **clinical signs**; intellectual, language, and behavioral difficulties affect learning, communication, independence, and daily care. No validated syndrome-specific EQ-5D, SF-36, or comparable quality-of-life distribution was located. (ambrose2025functionalcharacterizationof pages 3-5, sharafeldin2026expandingthephenotypic pages 2-4, alazami2012lossoffunction pages 3-4, sharafeldin2026expandingthephenotypic pages 1-2)

The following evidence sets should **not be pooled**. The 2025 preprint’s review uses different denominators depending on whether a feature was reported; the later seven-person cohort has marked ascertainment and family clustering. A separate 2025 peer-reviewed review described a **51-person** neurodevelopmental dataset and roughly **one-third** with skeletal or cardiac findings; differing case-selection rules prevent treating its denominator as interchangeable with the preprint’s **49 people**. (ambrose2025functionalcharacterizationof pages 3-5, zhao2025developmentandcharacterization pages 1-6, sharafeldin2026expandingthephenotypic pages 2-4)

| Evidence set | Phenotype | Observed fraction | Source |
|---|---|---:|---|
| Literature review of 49 reported individuals | Intellectual disability | 49/49 | 2025 preprint; DOI: [10.21203/rs.3.rs-6375206/v1](https://doi.org/10.21203/rs.3.rs-6375206/v1) (zhao2025developmentandcharacterization pages 1-6) |
| Literature review of 49 reported individuals | Motor developmental delay | 48/48 | 2025 preprint; same source (zhao2025developmentandcharacterization pages 1-6) |
| Literature review of 49 reported individuals | Facial dysmorphism | 44/44 | 2025 preprint; same source (zhao2025developmentandcharacterization pages 1-6) |
| Literature review of 49 reported individuals | Short stature | 43/47 | 2025 preprint; same source (zhao2025developmentandcharacterization pages 1-6) |
| Literature review of 49 reported individuals | Low weight | 29/38 | 2025 preprint; same source (zhao2025developmentandcharacterization pages 1-6) |
| Literature review of 49 reported individuals | Microcephaly | 24/39 | 2025 preprint; same source (zhao2025developmentandcharacterization pages 1-6) |
| Seven-patient cohort | Short stature | 7/7 | 2026 peer-reviewed cohort; DOI: [10.1007/s00431-026-06801-0](https://doi.org/10.1007/s00431-026-06801-0) (sharafeldin2026expandingthephenotypic pages 2-4, sharafeldin2026expandingthephenotypic pages 1-2) |
| Seven-patient cohort | Intellectual disability | 7/7 | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 2-4) |
| Seven-patient cohort | Microcephaly | 4/7 | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 2-4) |
| Seven-patient cohort | Prominent premaxilla | 7/7 | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 2-4) |
| Seven-patient cohort | Enamel hypoplasia/hypocalcification | 5/7 | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 2-4) |
| Seven-patient cohort | Autistic features | 6/7 | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 2-4) |
| Seven-patient cohort | Recurrent infections among males | 3/3 males | 2026 peer-reviewed cohort; same source (sharafeldin2026expandingthephenotypic pages 5-8, sharafeldin2026expandingthephenotypic pages 2-4) |
| Interpretation constraint | Cohort fractions | Not population prevalence | These selected, incompletely assessed case series must not be pooled or generalized as epidemiologic prevalence. |


*Table: Reported phenotype fractions from a 2025 preprint literature review and a separate 2026 peer-reviewed seven-patient cohort. The cohorts are not pooled, and these selection-sensitive fractions are not population-prevalence estimates.*

**Additional, variably reported manifestations:** microcephaly; skeletal deformities including scoliosis, contractures, arachnodactyly, and toe abnormalities; congenital heart abnormalities; hearing impairment and recurrent otitis; feeding difficulty or aspiration; renal/genitourinary anomalies; seizures in approximately **10%** according to a 2025 literature review; and behavioral findings including anxiety, inattention, and autistic *features*—which should not automatically be coded as a formal autism diagnosis. The seven-person 2026 cohort observed a thin corpus callosum in **7/7**, but other reported brain MRIs were normal, so this is not pathognomonic. That cohort additionally documented prominent premaxilla **7/7**, anterior open bite **5/7**, and enamel hypoplasia/hypocalcification **5/7**. (ambrose2025functionalcharacterizationof pages 3-5, sharafeldin2026expandingthephenotypic pages 5-8, fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4)

A 2023 single-patient report described periventricular nodular heterotopia, anemia, a poor pneumococcal vaccine response, and a stroke during *Haemophilus influenzae* meningitis. The patient also had Factor V Leiden and elevated lipoprotein(a); **stroke cannot therefore be assigned to *LARP7* alone**. Recurrent infections in all three males in the 2026 cohort and a poor post-vaccination response in one male warrant attention, but normal quantitative immunoglobulins and lymphocyte subsets in assessed patients do not establish a uniform immunodeficiency. (fauntleroylove2023a2yearoldchild pages 1-2, fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4)

**Ontology-ready annotation.** A published patient examination explicitly supplies **HP:0000506 (Telecanthus)**, **HP:0000494 (Downslanted palpebral fissures)**, **HP:0000455 (Broad nasal tip)**, **HP:0002002 (Deep philtrum)**, **HP:0000233 (Thin lips)**, and **HP:0000369 (Low-set ears)**. The published terms should be checked against the current HPO release before import; importantly, these are *one patient’s* features, not universal diagnostic requirements. Further concepts to map against HPO, **without guessing identifiers**, are intellectual disability, global developmental delay, speech delay, short stature, low weight, microcephaly, enamel hypoplasia, thin corpus callosum, scoliosis, congenital heart defect, hearing loss, and recurrent infection. (amelie2024exomesequencingdetects pages 2-3, sharafeldin2026expandingthephenotypic pages 2-4)

## 4. Genetic and molecular information

*LARP7*, at chromosome **4q25**, encodes an RNA-binding protein with an N-terminal La module and a C-terminal RNA-recognition region. The original affected Saudi pedigree contained **nine affected people across three related nuclear families** and a homozygous truncating lesion. Patient lymphoblasts and fibroblasts had substantially reduced LARP7 and 7SK RNA; introducing LARP7 restored 7SK in patient fibroblasts. These human-cell results support **loss of function**, rather than a demonstrated dominant-negative or gain-of-function mechanism. (alazami2012lossoffunction pages 4-5, alazami2012lossoffunction pages 3-4, sharafeldin2026expandingthephenotypic pages 1-2)

**Variant-level population example:** the 2024 chromosome-4-isodisomy case carried **NM_016648.3:c.1091_1094delAAGA, p.(Lys364Argfs*12)**, **rs775657157**. The paper reports a **gnomAD v4.1 allele frequency of approximately 2.02 × 10⁻⁵**, no observed homozygotes in that database, and five pathogenic/likely-pathogenic submissions at its time of analysis. This is an *allele-specific* observation, not a carrier-frequency estimate for all pathogenic *LARP7* variants. Confirm transcript accession and genome assembly when transferring coordinates across reports. (amelie2024exomesequencingdetects pages 3-4)

A 2025 variant-domain diagram depicts multiple frameshift and splice alleles and the then newly reported missense allele; this visual supports the variant-class distinction, **not** a reliable population mutation rate. No established modifier gene, syndrome-specific DNA-methylation signature, recurrent causal aneuploidy, or characteristic pathogenic chromosomal rearrangement was identified. Chromosome-4 isodisomy is an exceptional *mechanism producing recessive homozygosity*, not a universal chromosomal signature. The HGNC identifier for *LARP7* was not independently verified and is left uncoded. (amelie2024exomesequencingdetects pages 1-2, ambrose2025functionalcharacterizationof pages 7-8, ambrose2025functionalcharacterizationof media f9ff1613)

## 5. Environmental, lifestyle, and infectious information

There is **no evidence that smoking, diet, occupational toxins, radiation, pollution, or a pathogen causes Alazami syndrome**. General nutrition, vaccination, and infection prevention remain clinically relevant, especially for an individual with feeding difficulties or recurrent infections. The reported invasive *H. influenzae* infection was a complication in one genetically affected child; an incomplete vaccination schedule and additional vascular risk factors complicate attribution of that child’s stroke. No syndrome-specific chemical exposure, pathogen, or CHEBI-coded disease trigger is justified by these studies. (fauntleroylove2023a2yearoldchild pages 1-2, fauntleroylove2023a2yearoldchild pages 2-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain; experimentally supported steps are distinguished from inference:**

1. **Biallelic germline *LARP7* dysfunction leads to reduced functional LARP7 protein**; some alleles produce a stable but altered protein rather than simple protein absence. This initiating lesion is demonstrated in affected people and their cells. (hasler2020thealazamisyndromeassociated pages 11-12, alazami2012lossoffunction pages 4-5)
2. **Reduced functional LARP7 leads to diminished stability of 7SK RNA and disruption of its regulatory complex**, demonstrated in original patient-derived cells and rescue experiments. This **branches** into transcriptional regulation and other RNA-handling functions. (alazami2012lossoffunction pages 1-2, alazami2012lossoffunction pages 4-5)
3. **Transcription branch:** impaired 7SK-mediated sequestration of P-TEFb *can lead to* altered RNA-polymerase-II pause release and transcriptional programs. This is strongly grounded in molecular and mouse studies, but the exact magnitude in every patient tissue is **inferred**: one patient-cell study observed unchanged polymerase-II Ser2 phosphorylation and only mildly reduced CDK9. (hasler2020thealazamisyndromeassociated pages 11-12, fang2026enhancedptefbactivity pages 1-2)
4. **Splicing branch:** impaired LARP7 bridging of U6 snRNA and C/D-box small nucleolar RNAs **leads to reduced U6 2′-O-methylation**; altered U6 modification **leads to** changed alternative-splice-site selection and reduced splicing robustness. U6 defects were measured in cells from **two affected siblings** as well as engineered cells. Contribution to the children’s developmental phenotype is biologically plausible but **inferred**, not proven by a therapeutic rescue in humans. (hasler2020thealazamisyndromeassociated pages 13-14, hasler2020thealazamisyndromeassociated pages 11-12, hasler2020thealazamisyndromeassociated pages 15-16, hasler2020thealazamisyndromeassociated pages 1-3)
5. **Developmental cell branch:** experimentally increased P-TEFb activity following neural *Larp7* or *Hexim1* deletion **leads to** enhanced self-renewal programs in mouse dentate-gyrus transit-amplifying progenitors, **resulting in** less neurogenesis and a smaller neonatal dentate gyrus. Translating this precise circuit to human intellectual disability remains **inferred**. (fang2026enhancedptefbactivity pages 1-2)
6. **Other proposed branches:** LARP7–TRIM28 recruitment and histone deacetylation at the *SLUG* promoter **restrain** mouse endocardial transition and valve overgrowth; LARP7 depletion in cultured osteogenic cells **leads to** altered extracellular-matrix and splice programs; LARP7/MePCE depletion in cell systems **leads to** impaired telomerase-RNA maturation and telomere shortening. Their contributions to particular human cardiac, skeletal, or hematologic features are **not established**. (ozisin2025theeffectof pages 1-2, kao2024larp3larp7and pages 1-2, liang2021larp7suppressesendothelialtomesenchymal pages 1-2)
7. **Tissue-level consequences—an inference integrating human observations and models—result in** restricted growth, altered nervous-system development, delayed cognition and movement, and variable craniofacial, skeletal, cardiac, renal, and possibly immune manifestations. A single patient-fibroblast RNA-sequencing experiment found **1,224 dysregulated genes**, but its extracellular-matrix, cell-cycle, immune, STAT3-associated, and SMAD3-linked signatures require replication and should not be called validated causal pathways. (hassan2026anovellarp7 pages 1-2, hassan2026anovellarp7 pages 2-4, fang2026enhancedptefbactivity pages 1-2)

**Upstream versus downstream:** the inherited protein defect is upstream; 7SK depletion, abnormal transcription control, U6 modification defects, and altered RNA maturation are intermediate; impaired progenitor behavior, organ development, and clinical disability are downstream. LARP7 is an **RNA-binding scaffold/chaperone, not an established deficient metabolic enzyme**. No reproducible syndrome-specific metabolomic, lipidomic, proteomic, single-cell, spatial-transcriptomic, or integrated multi-omics signature was established in the retrieved studies. The 2026 fibroblast data are **N-of-1 versus an unrelated control**, without biological replicates; they generate hypotheses rather than population-generalizable pathway effects. An endothelial study supplies an experimentally observed histone-deacetylation mechanism in mice, **not** a validated patient DNA-methylation biomarker. (hassan2026anovellarp7 pages 2-4, ozisin2025theeffectof pages 1-2, liang2021larp7suppressesendothelialtomesenchymal pages 1-2)

**Ontology suggestions requiring external validation:** biological processes—7SK-mediated regulation of transcription elongation, RNA stability, U6 modification, alternative splicing, neurogenesis, and osteogenesis; cell types—neuronal progenitors, neurons, endocardial endothelial cells, osteogenic mesenchymal cells, renal tubular epithelial cells, and B lymphocytes; compartments—nucleus, 7SK ribonucleoprotein complex, and spliceosomal U6 complex. No GO or CL CURIE is supplied because an exact identifier–label pair was not verified in the available evidence. (hasler2020thealazamisyndromeassociated pages 11-12, fang2026enhancedptefbactivity pages 1-2, wang2024extracerebralrecombinationactivity pages 1-2, ozisin2025theeffectof pages 1-2, liang2021larp7suppressesendothelialtomesenchymal pages 1-2)

## 7. Anatomical structures affected

The **developing brain and growth-related somatic tissues** are most consistently implicated clinically; facial bones, dentition, and the skeleton are frequently involved. Variable reported sites include heart and valves, kidneys/urinary tract, ears, eyes, and gastrointestinal/feeding structures. Brain findings may affect the corpus callosum or, exceptionally, the periventricular region; no consistent unilateral or bilateral brain-lesion pattern defines the syndrome. Mouse experiments implicate dentate-gyrus neuronal progenitors, endocardial cells in cardiac cushions, and renal tubular or glomerular compartments, but those model cell populations have not all been shown to be directly diseased in human tissue. The principal molecular compartment is **nuclear** RNA-processing/transcriptional machinery. Corresponding UBERON, CL, and GO cellular-component CURIEs require independent ontology lookup before database entry. (fang2026enhancedptefbactivity pages 1-2, sharafeldin2026expandingthephenotypic pages 5-8, wang2024extracerebralrecombinationactivity pages 1-2, liang2021larp7suppressesendothelialtomesenchymal pages 1-2, sharafeldin2026expandingthephenotypic pages 2-4)

## 8. Temporal development

Growth restriction can be recognized **in utero** or in infancy; developmental and speech delays generally emerge in **early childhood**. The course is **lifelong** and variable, not a documented relapsing–remitting disorder. Some milestones are acquired slowly: two sisters in the 2025 report reached two-word phrases at approximately **3 and 4 years** respectively, and differed in cardiac and behavioral manifestations. Structural findings may be present from birth; seizures, feeding difficulties, hearing problems, and infections require individual surveillance rather than assignment to fixed disease stages. There is no validated staging system, progression-rate estimate, spontaneous-remission pattern, or proven disease-specific therapeutic window. Early detection matters pragmatically for developmental support and treatable complications. (ambrose2025functionalcharacterizationof pages 2-3, ambrose2025functionalcharacterizationof pages 3-5, sharafeldin2026expandingthephenotypic pages 2-4, sharafeldin2026expandingthephenotypic pages 1-2)

## 9. Inheritance, epidemiology, and population

Inheritance is **autosomal recessive**, with substantial **variable expressivity** among affected relatives; heterozygous parents in a 2025 family were clinically unaffected despite reduced blood *LARP7* expression. A precise penetrance estimate, carrier frequency, sex ratio in an unbiased population, variant-specific founder frequency, anticipation, and germline-mosaicism frequency have **not** been established. Reports from Saudi Arabia, Iran, North Africa, Europe, and the United States demonstrate that the syndrome is **not confined to a single ethnicity or geography**. Families with consanguinity are prominent in ascertainment, but affected children of nonconsanguineous parents are documented. (amelie2024exomesequencingdetects pages 1-2, ambrose2025functionalcharacterizationof pages 3-5, ambrose2025functionalcharacterizationof pages 5-7, fauntleroylove2023a2yearoldchild pages 1-2)

**Prevalence and incidence per 100,000: unknown.** “Fewer than 50” in a 2024 paper, “fewer than 60” in a 2025 paper, and the **seven additional patients** reported in 2026 are counts of publications or reviewed cases with different inclusion criteria, **not** epidemiologic rates and not safely additive. The original Saudi family comprised **nine** affected people; the 2026 cohort comprised **three males and four females**, a study composition rather than a population sex ratio. (ambrose2025functionalcharacterizationof pages 1-2, amelie2024exomesequencingdetects pages 1-2, sharafeldin2026expandingthephenotypic pages 2-4, alazami2012lossoffunction pages 3-4)

## 10. Diagnostics and differential diagnosis

**Molecular confirmation:** evaluate compatible developmental and growth features with **trio exome sequencing**, or a sufficiently comprehensive neurodevelopmental/growth-disorder panel containing *LARP7*, followed by clinical variant interpretation and parental segregation. Genome sequencing can be considered when exome/panel testing is negative or a noncoding, complex structural, or copy-number cause is suspected, but a syndrome-specific incremental diagnostic yield has not been demonstrated. A familial known variant permits targeted testing. Interpret missense or splice variants with segregation and, when needed, RNA/protein functional evidence; do not upgrade a VUS solely on predicted structure. (ambrose2025functionalcharacterizationof pages 3-5, fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4)

If apparently homozygous findings conflict with parental inheritance, investigate **copy number and runs of homozygosity/uniparental disomy**. In the 2024 case, exome reanalysis and SNP array showed approximately **45 Mb** of loss of heterozygosity; array-CGH and MLPA helped exclude a deletion. Chromosomal microarray can thus clarify genomic context but does not replace sequence testing. Routine karyotyping, FISH, mitochondrial-DNA testing, and repeat-expansion tests are not syndrome-specific first-line assays. (amelie2024exomesequencingdetects pages 3-4, amelie2024exomesequencingdetects pages 1-2)

**Clinical characterization, not standalone diagnosis:** growth measures, developmental assessment, hearing evaluation, cardiac examination/echocardiography, renal–bladder ultrasound, and assessment for feeding/aspiration and skeletal findings are reasonable. Brain MRI can identify malformations, with EEG for suspected seizures; CBC and immunoglobulins/lymphocyte subsets plus **functional vaccine-antibody assessment when clinically indicated** may identify treatable coexisting abnormalities. No single blood chemistry, metabolite, imaging pattern, biopsy, telomere-length measurement, RNA-seq profile, or epigenetic signature is validated as a diagnostic biomarker. The original pedigree’s plasma amino acids, acylcarnitines, urine organic acids, very-long-chain fatty acids, blood count, renal, and bone profiles were unrevealing. (fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4, alazami2012lossoffunction pages 3-4)

**Differential diagnosis:** other causes of primordial or marked short stature with intellectual disability and dysmorphism, and other syndromic neurodevelopmental disorders, warrant evaluation by phenotype and sequencing. Additional diagnoses can explain outlier features: one patient’s bilateral deafness co-occurred with recessive **OTOG** variants, and another child had both Alazami syndrome and **phenylketonuria**. A report describing a *single* *LARP7* allele alongside another syndrome should **not** be used as proof of classic biallelic *LARP7* Alazami syndrome. No validated stand-alone clinical diagnostic score was identified. (ambrose2025functionalcharacterizationof pages 3-5, fauntleroylove2023a2yearoldchild pages 2-4)

## 11. Outcome and prognosis

The principal documented morbidity is lifelong developmental, cognitive, speech, motor, and growth impairment, often requiring educational adaptation and varying assistance with daily activities. Heart disease, feeding or respiratory complications, seizures, hearing loss, and infections can materially change an individual’s course. Some affected people survive into **early adulthood**, but there are **no reliable five- or ten-year survival rates, median life expectancy, attributable mortality rate, recovery rate, validated prognostic score, or prognostic molecular biomarker**. A 2026 author summary explicitly states, “Life expectancy is currently unknown.” (ambrose2025functionalcharacterizationof pages 3-5, fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4, sharafeldin2026expandingthephenotypic pages 1-2)

## 12. Treatment and real-world care

**No established *LARP7*-correcting pharmacotherapy, gene or cell therapy, RNA therapy, targeted inhibitor, or syndrome-specific randomized treatment-response rate was identified.** Searches of the available clinical-trial registry tool did not retrieve a clearly syndrome-specific interventional trial or an NCT identifier; absence from this search should not be construed as proof that none exists anywhere. Care is **individualized and supportive**. The 2023 case report offers a *proposed* checklist, not consensus guidance: developmental and educational support; speech, occupational, and physical therapy; growth and nutritional assessment, swallowing investigation and feeding support where needed; cardiac, renal, hearing, vision, and orthopedic assessment; and neurologic or immune evaluation according to symptoms. (fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 1-2)

**Documented examples, not proven syndrome-specific regimens:** a child with epilepsy received **levetiracetam and topiramate**, with **atomoxetine** reported for attention/behavioral concerns in one case. A different child with obstructive sleep apnea underwent **adenoidectomy and supraglottoplasty**, received a feeding tube for swallowing problems, and was started on **subcutaneous immunoglobulin** after invasive infection and an inadequate pneumococcal antibody response. These interventions address the patient’s assessed complication; they do not correct the underlying disorder, and neither comparative efficacy nor adverse-event rates can be estimated from case reports. Experimental suggestion of P-TEFb inhibition after a **mouse** neurogenesis study is **not a human treatment recommendation**. NCIT intervention identifiers were not verified and are intentionally not guessed. (fang2026enhancedptefbactivity pages 1-2, fauntleroylove2023a2yearoldchild pages 2-4, alsharif2022alazamisyndromein pages 2-3)

## 13. Prevention and genetic counseling

**Primary prevention of the inherited molecular lesion:** no lifestyle modification or immunization prevents *LARP7* Alazami syndrome. Genetic counseling can establish parental variants, distinguish ordinary recessive segregation from an exceptional UPD case, and discuss reproductive options such as familial-variant carrier testing, prenatal diagnosis, or preimplantation testing where available and desired. For two confirmed heterozygous carrier parents, the conventional recurrence risk is **25% for each pregnancy**; **do not automatically apply that estimate** to the chromosome-4 UPD family. Population newborn biochemical screening specifically for this disorder has not been established. (amelie2024exomesequencingdetects pages 1-2, fauntleroylove2023a2yearoldchild pages 2-4, amelie2024exomesequencingdetects pages 3-4)

**Secondary and tertiary prevention:** prompt molecular diagnosis can facilitate early developmental therapy and recognition of cardiac, renal, feeding, hearing, seizure, or infection problems. Follow standard age- and indication-appropriate immunization and assess unusual or recurrent infections clinically; vaccine-response testing is a diagnostic tool in selected patients, not a disease-preventing vaccine specific to Alazami syndrome. Procedures or medicines to prevent syndrome onset or progression are not established. (fauntleroylove2023a2yearoldchild pages 2-4, sharafeldin2026expandingthephenotypic pages 2-4, sharafeldin2026expandingthephenotypic pages 1-2)

## 14. Other species and natural disease

The documented naturally occurring **Alazami syndrome is a human genetic disease**. Orthologous *Larp7/larp7* genes have been studied in mouse and zebrafish, and a fly 7SK-complex model has been reported; these are **experimental comparative systems**, not evidence that an analogous naturally occurring syndrome has been verified in veterinary patients. No affected animal breed, VBO identifier, natural veterinary incidence, zoonotic transmission, or cross-species infection risk is applicable or established. NCBITaxon and species-specific NCBI Gene identifiers were not verified here and should be looked up before structured import. (zhao2025developmentandcharacterization pages 1-6, fang2026enhancedptefbactivity pages 1-2, wang2024extracerebralrecombinationactivity pages 1-2)

## 15. Model organisms and experimental applications

- **Human patient-derived cells:** original lymphoblasts/fibroblasts showed 7SK depletion and rescue after LARP7 replacement; two siblings’ lymphoblastoid cells demonstrated U6 modification and splice-selection defects. A 2026 **single-patient fibroblast** RNA-seq study reported 1,224 dysregulated genes and tetralogy of Fallot in that patient, but its unrelated-control, no-biological-replicate design limits causal inference. These models permit RNA/protein assays, not direct inference of every affected organ. (hasler2020thealazamisyndromeassociated pages 11-12, hassan2026anovellarp7 pages 1-2, hassan2026anovellarp7 pages 2-4, alazami2012lossoffunction pages 4-5)
- **Cultured engineered cells:** LARP7 knockout/rescue in HEK293-derived cells supports U6 modification and alternative-splicing effects; one analysis found **370 genes** with significant splicing changes at false-discovery rate ≤0.05. Mesenchymal-cell knockdown perturbs osteogenic extracellular-matrix and splicing programs; telomerase work uses cell/extract assays. Such experiments test molecular branches, not full syndrome recapitulation. (hasler2020thealazamisyndromeassociated pages 10-11, ozisin2025theeffectof pages 1-2, kao2024larp3larp7and pages 1-2)
- **Mouse:** neural conditional deletion, reported in **2026**, reduces neonatal dentate-gyrus neurogenesis and impairs cognitive function; deleting *Hexim1* provides a mechanistic comparison. A **2024** study found elevated blood urea nitrogen following nestin-Cre-driven *Larp7* deletion, while warning that this Cre driver also recombines in the **kidney**. Endocardial deletion increases endothelial-to-mesenchymal transition and valve enlargement. Thus promoter specificity and species differences constrain interpretation of human symptoms. (fang2026enhancedptefbactivity pages 1-2, wang2024extracerebralrecombinationactivity pages 1-2, liang2021larp7suppressesendothelialtomesenchymal pages 1-2)
- **Zebrafish:** a **7 May 2025 preprint** reports CRISPR/Cas9 homozygous *larp7* knockout, reduced larval length and eye spacing, delayed hatching, impaired locomotion and stimulus response, and increased aberrant splicing; adult behavior suggested anxiety-like changes. It is useful for developmental experiments, but eye spacing is only a proxy for human microcephaly, behavioral assays do not measure human intellectual disability, and independent peer-reviewed confirmation should be checked. Earlier knockdown observations also suggested severely stunted organogenesis. (zhao2025developmentandcharacterization pages 1-6, zhao2025developmentandcharacterization pages 6-10, alazami2012lossoffunction pages 5-6)

**Primary-source index and direct abstract extracts.** Alazami *et al.* (**2012**) [DOI:10.1002/humu.22175](https://doi.org/10.1002/humu.22175): “depletion of 7SK … due to mutation of its chaperone LARP7.” Hasler *et al.* (**5 March 2020**) [DOI:10.1016/j.molcel.2020.01.001](https://doi.org/10.1016/j.molcel.2020.01.001): “we identified defects in 2′-O-methylation of the U6 snRNA in Alazami syndrome siblings.” Fauntleroy-Love *et al.* (**2023**) [DOI:10.1177/2329048X231190784](https://doi.org/10.1177/2329048X231190784): “He developed stroke during a hospitalization for Hemophilus influenzae meningitis.” Buisine-Sbraggia *et al.* (**online October 2024; 2025 journal issue**) [DOI:10.1002/ajmg.a.63891](https://doi.org/10.1002/ajmg.a.63891): “the first reported case of Alazami syndrome due to uniparental disomy.” Wang *et al.* (**16 October 2024**) [DOI:10.3389/fcell.2024.1480217](https://doi.org/10.3389/fcell.2024.1480217): “Larp7 knockout using nestin-Cre, but not Emx1-Cre, results in elevated blood urea nitrogen.” Sharaf-Eldin *et al.* (**11 March 2026**) [DOI:10.1007/s00431-026-06801-0](https://doi.org/10.1007/s00431-026-06801-0): “The current study presents 7 new patients, including 3 males and 4 females from 3 unrelated families.” Quoted text preserves the wording of the accessed abstracts; DOI links are provided in lieu of unverified PMIDs. (alazami2012lossoffunction pages 1-2, amelie2024exomesequencingdetects pages 1-2, fauntleroylove2023a2yearoldchild pages 1-2, wang2024extracerebralrecombinationactivity pages 1-2, hasler2020thealazamisyndromeassociated pages 1-3, sharafeldin2026expandingthephenotypic pages 1-2)

References

1. (alazami2012lossoffunction pages 1-2): Anas M. Alazami, Mohammad Al-Owain, Fatema Alzahrani, Taghreed Shuaib, Hussain Al-Shamrani, Yahya H. Al-Falki, Saleh M. Al-Qahtani, Tarfa Alsheddi, Dilek Colak, and Fowzan S. Alkuraya. Loss of function mutation in larp7, chaperone of 7sk ncrna, causes a syndrome of facial dysmorphism, intellectual disability, and primordial dwarfism. Human Mutation, 33:1429-1434, Oct 2012. URL: https://doi.org/10.1002/humu.22175, doi:10.1002/humu.22175. This article has 105 citations and is from a domain leading peer-reviewed journal.

2. (alazami2012lossoffunction pages 4-5): Anas M. Alazami, Mohammad Al-Owain, Fatema Alzahrani, Taghreed Shuaib, Hussain Al-Shamrani, Yahya H. Al-Falki, Saleh M. Al-Qahtani, Tarfa Alsheddi, Dilek Colak, and Fowzan S. Alkuraya. Loss of function mutation in larp7, chaperone of 7sk ncrna, causes a syndrome of facial dysmorphism, intellectual disability, and primordial dwarfism. Human Mutation, 33:1429-1434, Oct 2012. URL: https://doi.org/10.1002/humu.22175, doi:10.1002/humu.22175. This article has 105 citations and is from a domain leading peer-reviewed journal.

3. (fauntleroylove2023a2yearoldchild pages 1-2): Kristin D. Fauntleroy-Love, Theodore E. Wilson, Nurcicek Padem, and Meredith R. Golomb. A 2-year-old child with alazami syndrome with newly reported findings of immune deficiency, periventricular nodular heterotopia, and stroke; broadening the phenotype of alazami. Child Neurology Open, Jan 2023. URL: https://doi.org/10.1177/2329048x231190784, doi:10.1177/2329048x231190784. This article has 8 citations and is from a peer-reviewed journal.

4. (zhao2025developmentandcharacterization pages 1-6): Peiwei Zhao, Xiankai Zhang, Shan Hu, Yanqiu Hu, Lei Zhang, Li Tan, and Xuelian He. Development and characterization of a larp7 knockout zebrafish model for alazami syndrome. May 2025. URL: https://doi.org/10.21203/rs.3.rs-6375206/v1, doi:10.21203/rs.3.rs-6375206/v1.

5. (sharafeldin2026expandingthephenotypic pages 1-2): Wessam Sharaf-Eldin, Raghda M. Ghorab, Karima Rafat, Heba Mahmoud, Nehal Hassib, Abdelaziz Alahlafi, Reza Maroofian, Joseph G. Gleeson, Mona Essawi, and Maha S. Zaki. Expanding the phenotypic and immunological landscape of alazami syndrome: evidence from seven new patients with larp7 gene variants. European Journal of Pediatrics, Mar 2026. URL: https://doi.org/10.1007/s00431-026-06801-0, doi:10.1007/s00431-026-06801-0. This article has 2 citations and is from a peer-reviewed journal.

6. (ambrose2025functionalcharacterizationof pages 1-2): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

7. (ambrose2025functionalcharacterizationof pages 3-5): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

8. (sharafeldin2026expandingthephenotypic pages 2-4): Wessam Sharaf-Eldin, Raghda M. Ghorab, Karima Rafat, Heba Mahmoud, Nehal Hassib, Abdelaziz Alahlafi, Reza Maroofian, Joseph G. Gleeson, Mona Essawi, and Maha S. Zaki. Expanding the phenotypic and immunological landscape of alazami syndrome: evidence from seven new patients with larp7 gene variants. European Journal of Pediatrics, Mar 2026. URL: https://doi.org/10.1007/s00431-026-06801-0, doi:10.1007/s00431-026-06801-0. This article has 2 citations and is from a peer-reviewed journal.

9. (amelie2024exomesequencingdetects pages 1-2): Buisine‐Sbraggia Amélie, Thevenon Julien, Yauy Kevin, Naud Marie‐Emmanuelle, Costa Jean‐Marc, Dubois‐Teklali Fanny, Willems Marjolaine, Dieterich Klaus, Satre Véronique, Coutton Charles, and Pauline Le Tanno. Exome sequencing detects uniparental disomy of chromosome 4 revealing a larp7 pathogenic variant responsible for alazami syndrome: a case report. American Journal of Medical Genetics Part A, Oct 2024. URL: https://doi.org/10.1002/ajmg.a.63891, doi:10.1002/ajmg.a.63891. This article has 5 citations.

10. (amelie2024exomesequencingdetects pages 3-4): Buisine‐Sbraggia Amélie, Thevenon Julien, Yauy Kevin, Naud Marie‐Emmanuelle, Costa Jean‐Marc, Dubois‐Teklali Fanny, Willems Marjolaine, Dieterich Klaus, Satre Véronique, Coutton Charles, and Pauline Le Tanno. Exome sequencing detects uniparental disomy of chromosome 4 revealing a larp7 pathogenic variant responsible for alazami syndrome: a case report. American Journal of Medical Genetics Part A, Oct 2024. URL: https://doi.org/10.1002/ajmg.a.63891, doi:10.1002/ajmg.a.63891. This article has 5 citations.

11. (sharafeldin2026expandingthephenotypic pages 5-8): Wessam Sharaf-Eldin, Raghda M. Ghorab, Karima Rafat, Heba Mahmoud, Nehal Hassib, Abdelaziz Alahlafi, Reza Maroofian, Joseph G. Gleeson, Mona Essawi, and Maha S. Zaki. Expanding the phenotypic and immunological landscape of alazami syndrome: evidence from seven new patients with larp7 gene variants. European Journal of Pediatrics, Mar 2026. URL: https://doi.org/10.1007/s00431-026-06801-0, doi:10.1007/s00431-026-06801-0. This article has 2 citations and is from a peer-reviewed journal.

12. (alazami2012lossoffunction pages 3-4): Anas M. Alazami, Mohammad Al-Owain, Fatema Alzahrani, Taghreed Shuaib, Hussain Al-Shamrani, Yahya H. Al-Falki, Saleh M. Al-Qahtani, Tarfa Alsheddi, Dilek Colak, and Fowzan S. Alkuraya. Loss of function mutation in larp7, chaperone of 7sk ncrna, causes a syndrome of facial dysmorphism, intellectual disability, and primordial dwarfism. Human Mutation, 33:1429-1434, Oct 2012. URL: https://doi.org/10.1002/humu.22175, doi:10.1002/humu.22175. This article has 105 citations and is from a domain leading peer-reviewed journal.

13. (fauntleroylove2023a2yearoldchild pages 2-4): Kristin D. Fauntleroy-Love, Theodore E. Wilson, Nurcicek Padem, and Meredith R. Golomb. A 2-year-old child with alazami syndrome with newly reported findings of immune deficiency, periventricular nodular heterotopia, and stroke; broadening the phenotype of alazami. Child Neurology Open, Jan 2023. URL: https://doi.org/10.1177/2329048x231190784, doi:10.1177/2329048x231190784. This article has 8 citations and is from a peer-reviewed journal.

14. (amelie2024exomesequencingdetects pages 2-3): Buisine‐Sbraggia Amélie, Thevenon Julien, Yauy Kevin, Naud Marie‐Emmanuelle, Costa Jean‐Marc, Dubois‐Teklali Fanny, Willems Marjolaine, Dieterich Klaus, Satre Véronique, Coutton Charles, and Pauline Le Tanno. Exome sequencing detects uniparental disomy of chromosome 4 revealing a larp7 pathogenic variant responsible for alazami syndrome: a case report. American Journal of Medical Genetics Part A, Oct 2024. URL: https://doi.org/10.1002/ajmg.a.63891, doi:10.1002/ajmg.a.63891. This article has 5 citations.

15. (ambrose2025functionalcharacterizationof pages 7-8): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

16. (ambrose2025functionalcharacterizationof media f9ff1613): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

17. (hasler2020thealazamisyndromeassociated pages 11-12): Daniele Hasler, Rajyalakshmi Meduri, Maciej Bąk, Gerhard Lehmann, Leonhard Heizinger, Xin Wang, Zhi-Tong Li, François M. Sement, Astrid Bruckmann, Anne-Catherine Dock-Bregeon, Rainer Merkl, Reinhard Kalb, Eva Grauer, Erdmute Kunstmann, Mihaela Zavolan, Mo-Fang Liu, Utz Fischer, and Gunter Meister. The alazami syndrome-associated protein larp7 guides u6 small nuclear rna modification and contributes to splicing robustness. Molecular Cell, 77:1014-1031.e13, Mar 2020. URL: https://doi.org/10.1016/j.molcel.2020.01.001, doi:10.1016/j.molcel.2020.01.001. This article has 79 citations and is from a highest quality peer-reviewed journal.

18. (fang2026enhancedptefbactivity pages 1-2): Yin Fang, Tong Qiu, Ping Wang, Shu-Jun Bai, Min Wang, Chao Yang, Yan Wang, Pei-Hua Zhang, He Wang, Shan-Ling Liu, Xue Xiao, and Qin-Tong Li. Enhanced p-tefb activity compromises dentate gyrus neurogenesis in mice. The EMBO Journal, 45(9):3102-3123, Mar 2026. URL: https://doi.org/10.1038/s44318-026-00752-w, doi:10.1038/s44318-026-00752-w. This article has 1 citations.

19. (hasler2020thealazamisyndromeassociated pages 13-14): Daniele Hasler, Rajyalakshmi Meduri, Maciej Bąk, Gerhard Lehmann, Leonhard Heizinger, Xin Wang, Zhi-Tong Li, François M. Sement, Astrid Bruckmann, Anne-Catherine Dock-Bregeon, Rainer Merkl, Reinhard Kalb, Eva Grauer, Erdmute Kunstmann, Mihaela Zavolan, Mo-Fang Liu, Utz Fischer, and Gunter Meister. The alazami syndrome-associated protein larp7 guides u6 small nuclear rna modification and contributes to splicing robustness. Molecular Cell, 77:1014-1031.e13, Mar 2020. URL: https://doi.org/10.1016/j.molcel.2020.01.001, doi:10.1016/j.molcel.2020.01.001. This article has 79 citations and is from a highest quality peer-reviewed journal.

20. (hasler2020thealazamisyndromeassociated pages 15-16): Daniele Hasler, Rajyalakshmi Meduri, Maciej Bąk, Gerhard Lehmann, Leonhard Heizinger, Xin Wang, Zhi-Tong Li, François M. Sement, Astrid Bruckmann, Anne-Catherine Dock-Bregeon, Rainer Merkl, Reinhard Kalb, Eva Grauer, Erdmute Kunstmann, Mihaela Zavolan, Mo-Fang Liu, Utz Fischer, and Gunter Meister. The alazami syndrome-associated protein larp7 guides u6 small nuclear rna modification and contributes to splicing robustness. Molecular Cell, 77:1014-1031.e13, Mar 2020. URL: https://doi.org/10.1016/j.molcel.2020.01.001, doi:10.1016/j.molcel.2020.01.001. This article has 79 citations and is from a highest quality peer-reviewed journal.

21. (hasler2020thealazamisyndromeassociated pages 1-3): Daniele Hasler, Rajyalakshmi Meduri, Maciej Bąk, Gerhard Lehmann, Leonhard Heizinger, Xin Wang, Zhi-Tong Li, François M. Sement, Astrid Bruckmann, Anne-Catherine Dock-Bregeon, Rainer Merkl, Reinhard Kalb, Eva Grauer, Erdmute Kunstmann, Mihaela Zavolan, Mo-Fang Liu, Utz Fischer, and Gunter Meister. The alazami syndrome-associated protein larp7 guides u6 small nuclear rna modification and contributes to splicing robustness. Molecular Cell, 77:1014-1031.e13, Mar 2020. URL: https://doi.org/10.1016/j.molcel.2020.01.001, doi:10.1016/j.molcel.2020.01.001. This article has 79 citations and is from a highest quality peer-reviewed journal.

22. (ozisin2025theeffectof pages 1-2): M. Samil Ozisin, Gozde Imren, Busra Aydin, Beren Karaosmanoglu, and Ekim Z. Taskiran. The effect of larp7 on gene expression during osteogenesis. Molecular biology reports, 52 1:120, Jan 2025. URL: https://doi.org/10.1007/s11033-024-10216-1, doi:10.1007/s11033-024-10216-1. This article has 2 citations and is from a peer-reviewed journal.

23. (kao2024larp3larp7and pages 1-2): Tsai-Ling Kao, Yu-Cheng Huang, Yi-Hsuan Chen, Peter Baumann, and Chi-Kang Tseng. Larp3, larp7, and mepce are involved in the early stage of human telomerase rna biogenesis. Nature Communications, Jul 2024. URL: https://doi.org/10.1038/s41467-024-50422-w, doi:10.1038/s41467-024-50422-w. This article has 11 citations and is from a highest quality peer-reviewed journal.

24. (liang2021larp7suppressesendothelialtomesenchymal pages 1-2): Xiaodong Liang, Shuwen Wu, Zilong Geng, Li Liu, Shasha Zhang, Shiyan Wang, Yan Zhang, Yu Huang, and Bing Zhang. Larp7 suppresses endothelial-to-mesenchymal transition by coupling with trim28. Circulation Research, 129:843-856, Oct 2021. URL: https://doi.org/10.1161/circresaha.121.319590, doi:10.1161/circresaha.121.319590. This article has 30 citations and is from a highest quality peer-reviewed journal.

25. (hassan2026anovellarp7 pages 1-2): Mozan Hassan, Manal Irshaid, Aalia Batool, Wadima Aldhaheri, Latifa Ba Qehaizel, Shamma Alzaabi, Shamma Alnuaimi, Sara Saeed, Fatma Al Jasmi, and Nadia Akawi. A novel larp7 variant expands the phenotypic spectrum of alazami syndrome and reveals transcriptomic dysregulation of developmental and extracellular matrix pathways. Frontiers in Cell and Developmental Biology, Oct 2026. URL: https://doi.org/10.3389/fcell.2026.1904805, doi:10.3389/fcell.2026.1904805. This article has 0 citations.

26. (hassan2026anovellarp7 pages 2-4): Mozan Hassan, Manal Irshaid, Aalia Batool, Wadima Aldhaheri, Latifa Ba Qehaizel, Shamma Alzaabi, Shamma Alnuaimi, Sara Saeed, Fatma Al Jasmi, and Nadia Akawi. A novel larp7 variant expands the phenotypic spectrum of alazami syndrome and reveals transcriptomic dysregulation of developmental and extracellular matrix pathways. Frontiers in Cell and Developmental Biology, Oct 2026. URL: https://doi.org/10.3389/fcell.2026.1904805, doi:10.3389/fcell.2026.1904805. This article has 0 citations.

27. (wang2024extracerebralrecombinationactivity pages 1-2): Min Wang, Xiaojuan Liu, Yin Fang, and Qintong Li. Extra-cerebral recombination activity of emx1-cre and nestin-cre in the kidney. Frontiers in Cell and Developmental Biology, Oct 2024. URL: https://doi.org/10.3389/fcell.2024.1480217, doi:10.3389/fcell.2024.1480217. This article has 5 citations.

28. (ambrose2025functionalcharacterizationof pages 2-3): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

29. (ambrose2025functionalcharacterizationof pages 5-7): Anastasia Ambrose, Oana Caluseriu, and Saadet Mercimek-Andrews. Functional characterization of variants in larp7: report of three new individuals with alazami syndrome and a literature review. Human Mutation, Jan 2025. URL: https://doi.org/10.1155/humu/6490124, doi:10.1155/humu/6490124. This article has 3 citations and is from a domain leading peer-reviewed journal.

30. (alsharif2022alazamisyndromein pages 2-3): Fawzia Alsharif, Hussein O. Taher, Mohammed Ashoor, Sara A. AlKhamis, Zainab E. Alobaidi, Hossam Alawady, Ahmad W. Alyafi, Refan H. Alshareef, Israa A. Peeran, Hisham Almuzaini, and Abdullah Alharthy. Alazami syndrome in a saudi girl: a case report. World Family Medicine Journal /Middle East Journal of Family Medicine, Jan 2022. URL: https://doi.org/10.5742/mewfm.2023.95251583, doi:10.5742/mewfm.2023.95251583. This article has 1 citations.

31. (hasler2020thealazamisyndromeassociated pages 10-11): Daniele Hasler, Rajyalakshmi Meduri, Maciej Bąk, Gerhard Lehmann, Leonhard Heizinger, Xin Wang, Zhi-Tong Li, François M. Sement, Astrid Bruckmann, Anne-Catherine Dock-Bregeon, Rainer Merkl, Reinhard Kalb, Eva Grauer, Erdmute Kunstmann, Mihaela Zavolan, Mo-Fang Liu, Utz Fischer, and Gunter Meister. The alazami syndrome-associated protein larp7 guides u6 small nuclear rna modification and contributes to splicing robustness. Molecular Cell, 77:1014-1031.e13, Mar 2020. URL: https://doi.org/10.1016/j.molcel.2020.01.001, doi:10.1016/j.molcel.2020.01.001. This article has 79 citations and is from a highest quality peer-reviewed journal.

32. (zhao2025developmentandcharacterization pages 6-10): Peiwei Zhao, Xiankai Zhang, Shan Hu, Yanqiu Hu, Lei Zhang, Li Tan, and Xuelian He. Development and characterization of a larp7 knockout zebrafish model for alazami syndrome. May 2025. URL: https://doi.org/10.21203/rs.3.rs-6375206/v1, doi:10.21203/rs.3.rs-6375206/v1.

33. (alazami2012lossoffunction pages 5-6): Anas M. Alazami, Mohammad Al-Owain, Fatema Alzahrani, Taghreed Shuaib, Hussain Al-Shamrani, Yahya H. Al-Falki, Saleh M. Al-Qahtani, Tarfa Alsheddi, Dilek Colak, and Fowzan S. Alkuraya. Loss of function mutation in larp7, chaperone of 7sk ncrna, causes a syndrome of facial dysmorphism, intellectual disability, and primordial dwarfism. Human Mutation, 33:1429-1434, Oct 2012. URL: https://doi.org/10.1002/humu.22175, doi:10.1002/humu.22175. This article has 105 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Alazami_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000058 I have extracted Figure 4, which shows the LARP7 pathogenic variant domain map. This lollipop chart illustrates various deleterious](Alazami_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 7 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615071` (2 mentions)

7 of 8 terms resolved to a current term; the rest could not be looked up either way.