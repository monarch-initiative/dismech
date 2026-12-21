---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T11:22:38.981194'
end_time: '2026-12-14T11:29:06.225797'
duration_seconds: 387.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Bruck Syndrome 2
  mondo_id: MONDO:0012217
  category: Mendelian
  causal_genes: PLOD2
  omim_id: OMIM:609220
  synonyms: Bruck syndrome caused by mutation in PLOD2; Bruck syndrome type 2; PLOD2
    Bruck syndrome
provider_config:
  trajectory_id: af6e64cc-71bf-40b4-a73f-2109d97ff057
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: af6e64cc-71bf-40b4-a73f-2109d97ff057
trajectory_id: af6e64cc-71bf-40b4-a73f-2109d97ff057
answer_status: successful
citation_count: 93
reference_validation:
  total_references: 16
  verified: 15
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.062
  relevance_assessed: 15
  on_topic: 9
  unresolved_references:
  - DOI:10.1002/jbm4.10454
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Bruck_Syndrome_2-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Bruck_Syndrome_2-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000041 Figure 3A displays Scleraxis-GFP labeled
    forelimb tendons in E18.5 embryos. In the $Plod2^{fs/fs}$ embryo (rightmost panel),
    the ex'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Bruck Syndrome 2
- **MONDO ID:** MONDO:0012217 (if available)
- **Causal gene(s):** PLOD2
- **OMIM:** OMIM:609220
- **Synonyms:** Bruck syndrome caused by mutation in PLOD2; Bruck syndrome type 2; PLOD2 Bruck syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Bruck Syndrome 2** covering all of the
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

# Bruck syndrome type 2: disease-characteristics research report

**Bruck syndrome type 2 (BRKS2) is caused by biallelic germline variants in *PLOD2*,** which encodes lysyl hydroxylase 2 (LH2). It is a rare, autosomal-recessive collagen-processing disorder within the osteogenesis imperfecta (OI) spectrum. Bone fragility and recurrent fractures commonly coexist with congenital or developing joint contractures, but **contractures are not required** for a molecular diagnosis. This report concerns *PLOD2*, not the clinically overlapping *FKBP10*-associated Bruck syndrome type 1. Its evidence consists principally of published patients and families, tissue analyses, and experimental models—not an individual electronic health record or a population-based registry. [Leal et al., 2018, https://doi.org/10.1002/jbmr.3348; Trofimova et al., 2023, https://doi.org/10.17816/PTORS569365.] (leal2018expandingtheclinical pages 1-5, trofimova2023phenotypicvariabilityin pages 1-3)

**Evidence conventions.** “Patient” denotes a person studied clinically; “family-level frequency” denotes the proportion of published families with a reported feature. These are not interchangeable. The cited 2026 synthesis provides the broadest *PLOD2*-specific descriptive counts located here, while the 2023–2024 studies provide especially informative recent primary evidence. Publication dates and URLs are supplied with the cited studies; **PMIDs are not supplied where they could not be verified**, rather than inferred from a DOI. Ontology CURIEs are included only when their identifiers and labels could be checked in the material consulted. (paveta2026extendingtheglobal pages 6-7, trofimova2023phenotypicvariabilityin pages 1-3)

## 1. Disease information and identifiers

The requested disease identifier is **MONDO:0012217 (Bruck syndrome 2)**; the disease OMIM entry is **609220**, whereas **OMIM 601865 refers to the *PLOD2* gene**, not the disease. Names used in the literature include *Bruck syndrome type 2*, *Bruck syndrome II*, *PLOD2-related Bruck syndrome*, and *OI/Bruck syndrome caused by PLOD2*. The separate *FKBP10*-related disorder is Bruck syndrome type 1, OMIM 259450. A *PLOD2* result may also be described clinically as OI without contractures or, at the severe end, a bent-bone dysplasia. An independently verified BRKS2-specific Orphanet identifier, ICD-10/ICD-11 code, and MeSH descriptor were **not established** in the retrieved evidence; assigning a broad OI code as a uniquely BRKS2-specific code would be misleading. [Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (leal2018expandingtheclinical pages 1-5, paveta2026extendingtheglobal pages 1-2)

## 2. Etiology, risk, protection, and gene–environment interaction

**Primary cause:** pathogenic or likely pathogenic *PLOD2* variants affecting both alleles. Reported molecular classes include missense, nonsense, frameshift, splice-site, and multiexon-deletion variants; deficient LH2 activity compromises collagen telopeptide modification. A 2026 literature synthesis counted 20/35 families with homozygous and 15/35 with compound-heterozygous *PLOD2* variants. These are ascertained families, **not** genotype frequencies in the population. [van der Slot et al., October 2003, https://doi.org/10.1074/jbc.M307380200; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (slot2003identificationofplod2 pages 2-3, paveta2026extendingtheglobal pages 6-7)

**Risk context:** consanguinity increases the chance that two carriers transmit the same rare allele; healthy heterozygous parents of the affected siblings with p.Thr629Ala demonstrate this pattern. Recurrent alleles were reported in certain families, including c.1559dupC in four Egyptian families, but a variant’s recurrence alone does not establish a general population risk or a universal founder effect. No validated susceptibility locus, modifier gene, protective allele, or BRKS2-specific carrier frequency was established. [Trofimova et al., December 20, 2023, https://doi.org/10.17816/PTORS569365; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (trofimova2023phenotypicvariabilityin pages 3-4, paveta2026extendingtheglobal pages 6-7)

**Non-genetic factors:** no toxin, occupation, lifestyle, diet, pathogen, or exposure has been shown to *cause* this Mendelian disorder. Trauma and mechanical loading affect when a fragile bone fractures; impaired mobility may compound skeletal morbidity. Adequate nutrition, rehabilitation, and fracture prevention are supportive measures, **not demonstrated protection against inheriting BRKS2**. No quantified *PLOD2*-specific gene–environment interaction was found. (gistelinck2021abnormalbonecollagen pages 2-4, zhou2014novelmutationsin pages 2-4)

## 3. Phenotypes and functional impact

**Onset and course.** Contractures, clubfeet, bowed bones, or fractures may be present prenatally or at birth. Other children first come to attention through fractures in infancy or childhood; spinal deformity, recurrent fractures, and functional limitations can evolve over years. Severity ranges from moderate OI with normal joints to prenatal/infantile lethal skeletal dysplasia. In a 2018 primary series of **six individuals from four families**, all six had multiple fractures, but their joint involvement varied greatly. The authors’ abstract states: **“Other features ranged from prenatal lethal severe angulation of the long bones … through classical Bruck syndrome to moderate OI with normal joints.”** [Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348.] (leal2018expandingtheclinical pages 1-5)

The following descriptive frequencies refer specifically to **32 well-characterized published *PLOD2* families**, extracted from a 2026 synthesis. They do **not** estimate the percentage of affected individuals or population prevalence. (paveta2026extendingtheglobal pages 6-7)

| Feature | Affected families | Percent |
|---|---:|---:|
| Recurrent fractures | 31/32 | 97% |
| Skeletal deformity | 28/32 | 88% |
| Congenital joint contracture | 26/32 | 81% |
| Kyphoscoliosis | 15/32 | 47% |
| Blue/grey sclerae | 13/32 | 41% |
| Wormian bones | 10/32 | 31% |
| Clubfoot/talipes | 7/32 | 22% |
| Prenatal/early lethal outcome | 6/32 | 19% |
| Camptodactyly | 5/32 | 16% |
| Cleft palate | 3/32 | 9% |


*Table: Features reported among 32 selected, well-characterized published families with PLOD2-related Bruck syndrome 2 (paveta2026extendingtheglobal pages 6-7). These family-level proportions are subject to ascertainment and publication bias and are not individual-level frequencies or population rates.*

**Phenotype characterization for knowledge-base use:** recurrent fractures and low bone density are clinical events/imaging findings, often beginning prenatally or in childhood and sometimes continuing lifelong; severity and rate vary. Congenital large-joint contractures are physical signs, usually affecting elbows, knees, hips or ankles; they may be bilateral, restrict walking and self-care, and can be absent despite a confirmed *PLOD2* genotype. Pterygia, clubfeet and camptodactyly are variable physical findings contributing to fixed deformity and impaired mobility. Kyphoscoliosis and vertebral compression are potentially progressive structural findings that can affect sitting, ambulation and, in severe cases, neurologic or respiratory function. Short stature, long-bone bowing, Wormian bones and occasional scleral-color or dental changes broaden the phenotype; none alone identifies the causal gene. Severe bone pain and recurrent operations add functional burden. The 2026 table above supplies frequencies where available; **no validated phenotype-by-phenotype BRKS2 quality-of-life scores** or independently checked HPO identifiers were available. [Ha-Vinh et al., December 2004, https://doi.org/10.1002/ajmg.a.30231; Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (ha‐vinh2004phenotypicandmolecular pages 2-3, leal2018expandingtheclinical pages 1-5, paveta2026extendingtheglobal pages 6-7)

**A controlled comparison within a family:** in the 2023 report, a **10-year-old boy** homozygous for c.1885A>G, p.Thr629Ala had congenital elbow/knee flexion contractures, relatively few fractures and severe kyphoscoliosis. His **13-year-old sister**, with the same homozygous variant, had **no congenital contractures**, more fractures and more severe osteoporosis. This demonstrates variable expressivity; it does not quantify penetrance. The abstract states: **“The girl had no congenital joint contractures but had kyphoscoliosis, more severe osteoporosis, and a history of having more fractures than her younger brother.”** [Trofimova et al., published December 20, 2023, https://doi.org/10.17816/PTORS569365.] (trofimova2023phenotypicvariabilityin pages 1-3)

## 4. Genetic and molecular information

*PLOD2* lies in the chromosome 3q23–q24 region reported in the original work and encodes the short LH2a and longer, alternatively spliced **LH2b** isoforms. LH2b includes exon 13A. The 2003 discovery study identified *PLOD2* variants in two Bruck-syndrome families and linked the gene to telopeptide lysyl hydroxylation. The paper’s abstract says: **“we found two missense mutations in exon 17 of PLOD2, thereby identifying PLOD2 as a putative TLH gene.”** This biochemical pathway, rather than a *COL1A1/COL1A2* primary-chain defect, is central to BRKS2. [van der Slot et al., October 2003, https://doi.org/10.1074/jbc.M307380200.] (slot2003identificationofplod2 pages 2-3, slot2003identificationofplod2 pages 1-2)

**Examples of reported germline variants, retaining each study’s interpretation:**

* **c.1624delT, p.Tyr542Thrfs*18**, in trans with **c.1880T>C, p.Val627Ala**: a Chinese affected adult; each unaffected parent carried one allele. These are an observed frameshift/missense combination, not evidence that every missense variant at this position is pathogenic. [Zhou et al., September 2014, https://doi.org/10.1371/journal.pone.0107594.] (zhou2014novelmutationsin pages 2-4)
* **c.1754A>T, p.Asp585Val** and **c.497C>G, p.Ser166***: classified **likely pathogenic** by the investigators in two affected fetuses. For p.Ser166*, the authors reported **61/276,822 gnomAD alleles**, all heterozygous in their queried dataset, with concentration in Finnish ancestry; these historical figures are variant-specific and should not be treated as a current gnomAD estimate. The accompanying p.Asp585Val was absent in that queried dataset and 1,000 Swedish controls. Other reported phenotypes included homozygous **p.Trp561***, **p.His687Arg**, and a *possibly pathogenic* **p.Trp588Cys**: the last designation warrants particular caution. [Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348.] (leal2018expandingtheclinical pages 1-5, leal2018expandingtheclinical pages 5-8)
* Homozygous **c.1856G>A, p.Arg619His**: observed with heterozygous unaffected relatives; transfected HEK293T cells had reduced LH2 and collagen-I protein despite increased *PLOD2* transcript, supporting a functional effect but not a complete quantitative clinical prediction. Homozygous **c.1885A>G, p.Thr629Ala**: observed in the two clinically discordant siblings; its engineered-cell effects were studied in 2024. [Wang et al., May 2022, https://doi.org/10.3389/fped.2022.878172; Trofimova et al., December 2023, https://doi.org/10.17816/PTORS569365; Bolshakova et al., December 2024, https://doi.org/10.3390/ijms252413379.] (wang2022geneticanalysisand pages 10-11, trofimova2023phenotypicvariabilityin pages 3-4, bolshakova2024cellularandmolecular pages 2-5)
* **c.1559dupC, p.Val523Cysfs*7**: a long-isoform-disrupting variant modeled in mice in 2024. A published **partial *PLOD2* multiexon deletion** shows that structural alleles are possible, although sequence variants predominate among described families. [Kot et al., August 2024, https://doi.org/10.1093/jbmr/zjae124; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (kot2024lossofthe pages 1-2, paveta2026extendingtheglobal pages 1-2)

In the 2026 compilation, **41/70 reported alleles (58.6%) were missense**, 10/70 nonsense, 10/70 frameshift, 7/70 splice-site and 2/70 deletion alleles. These are **published disease alleles**, not frequencies in gnomAD or the general population. Variant-level ACMG/AMP classification must be checked against the specific transcript, segregation, functional evidence and current ClinVar submissions: a candidate missense call is not automatically pathogenic. No established somatic mechanism, epigenetic signature, repeat expansion, aneuploidy or validated severity-modifier gene was identified for BRKS2. [Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938; Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348.] (paveta2026extendingtheglobal pages 6-7, leal2018expandingtheclinical pages 5-8)

## 5. Environmental, lifestyle and infectious information

BRKS2 is **not an infection or environmentally acquired condition** and has no zoonotic transmission. Fracture risk can be influenced by ordinary handling, falls, physical activity and the disability associated with deformities; these are downstream modifiers of injury, not established etiologic exposures. Calcium/vitamin-D adequacy and safe mobility form part of supportive bone-health care, but no diet, supplement, smoking, alcohol or toxin exposure has a demonstrated BRKS2-specific preventive effect. (ha‐vinh2004phenotypicandmolecular pages 2-3, gistelinck2021abnormalbonecollagen pages 2-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established observations versus inference:**

1. **Biallelic *PLOD2* variants lead to** reduced, absent or altered LH2/LH2b function in collagen-producing cells; the precise effect varies by allele. Human case tissue and engineered cells support this step. (gistelinck2021abnormalbonecollagen pages 1-2, wang2022geneticanalysisand pages 10-11, kot2024lossofthe pages 5-6)
2. **LH2 dysfunction leads to** deficient hydroxylation of type-I-collagen **telopeptide lysines** during procollagen processing in the endoplasmic reticulum. Human affected bone and *Plod2*-deficient animal bone demonstrate this biochemical defect. (gistelinck2021abnormalbonecollagen pages 1-2, kot2024lossofthe pages 5-6, tsuneizumi2024generationofbonespecific pages 1-2)
3. **Telopeptide under-hydroxylation leads to** a shift away from stable hydroxylysine-aldehyde-derived intermolecular collagen cross-links toward less stable lysine/allysine-derived cross-linking; this **results in** abnormal collagen-fibril organization and matrix mechanics. Bone biopsy and experimental structural analyses support the link. (gistelinck2021abnormalbonecollagen pages 1-2, tsuneizumi2024generationofbonespecific pages 1-2, gistelinck2016lossoftype pages 1-5)
4. **Bone-matrix weakness leads to** fragile, deformable bones and fractures, followed by progressive skeletal deformity and restricted mobility. The contribution of altered matrix mechanics to each individual clinical outcome is a **well-supported causal inference**, not a measured patient-specific fracture-force threshold. (gistelinck2021abnormalbonecollagen pages 1-2, leal2018expandingtheclinical pages 12-15, leal2018expandingtheclinical pages 1-5)
5. **Branch—tendon development:** impaired LH2b-dependent tendon collagen organization **leads to** loss/abnormality of embryonic extensor tendons in the 2024 mouse; extensor–flexor imbalance **results in** contractures. Tendon transection reduced contracture in the mouse. Its precise contribution to every *human* contracture remains **inferred**, because affected people can have no congenital contractures. (kot2024lossofthe pages 5-6, kot2024lossofthe media ee03e381, trofimova2023phenotypicvariabilityin pages 1-3)
6. **Branch—cellular stress:** a patient-muscle expression signature **suggests**, but does not prove, disturbed mitochondrial metabolism and apoptosis-related responses; a pathway-enrichment result must **not** be promoted to a demonstrated cause of fractures or contractures. (bolshakova2024cellularandmolecular pages 11-14, bolshakova2024cellularandmolecular pages 8-11)

**Biochemical specificity.** In an affected child’s femoral bone, type-I-collagen telopeptide lysine hydroxylation was selectively diminished while triple-helical lysine hydroxylation was normal; stable trivalent cross-links were essentially absent and labile aldol links predominated. Urinary cartilage type-II-collagen cross-linked peptides retained normally hydroxylated telopeptides. Thus, one cannot assume that every tissue or urinary collagen measurement reports the same defect. [Gistelinck et al., January 2021, https://doi.org/10.1002/jbm4.10454.] (gistelinck2021abnormalbonecollagen pages 1-2)

**2024 causal experiments:** a mouse carrying the human-associated LH2b-disrupting frameshift had **0%** bone-collagen telopeptide lysine hydroxylation versus **70% in wild-type** embryonic bone. All observed homozygous E18.5 embryos had four-limb contractures; extensor tendons formed through E14.5 but were missing beginning around E16.5. Figure 3A–B shows the Scleraxis-GFP tendon deficit and reduced contracture after opposing flexor-tendon transection. At E18.5, however, femoral mineralization measures were not detectably different, illustrating that a collagen-quality defect can precede detectable embryonic mineral-density change. [Kot et al., August 2024, https://doi.org/10.1093/jbmr/zjae124.] (kot2024lossofthe pages 5-6, kot2024lossofthe media ee03e381)

A separate osteocalcin-Cre, bone-lineage conditional *Plod2* knockout examined **8-week-old** mouse femurs: LH2 immunostaining and telopeptide-derived cross-links fell; fibrils became irregular and larger (**mean diameter 51.02 versus 38.09 nm**); bone density and mechanical properties were impaired. The adult conditional and embryonic LH2b-specific models test different alleles, cell compartments and developmental stages, so their bone-density results are not contradictory. This experiment included femur proteomic profiling but is **not** human BRKS2 proteomic validation. [Tsuneizumi et al., September 2024, https://doi.org/10.1016/j.bbrep.2024.101790.] (tsuneizumi2024generationofbonespecific pages 1-2, tsuneizumi2024generationofbonespecific pages 4-6)

**Molecular profiling and limits:** Bolshakova et al. engineered p.Thr629Ala LH2 in HEK293 and human fibroblast cultures and compared one affected child’s quadriceps muscle transcriptome with four external quadriceps controls. Under stringent reported thresholds, **112 genes were upregulated and 2,500 downregulated**; muscle-contractile and mitochondrial-process signals appeared. Enrichment of 55 genes for **GO:0097193 (intrinsic apoptotic signaling pathway)** is a *computational annotation*, not a measured apoptosis phenotype. A single patient, external controls and transient overexpression limit causal interpretation. No validated BRKS2-specific clinical metabolomic, lipidomic, single-cell, spatial-transcriptomic or CRISPR-screen signature was found. [Bolshakova et al., December 2024, https://doi.org/10.3390/ijms252413379.] (bolshakova2024cellularandmolecular pages 5-8, bolshakova2024cellularandmolecular pages 11-14, bolshakova2024cellularandmolecular pages 8-11)

This disorder is principally a **collagen post-translational modification/cross-linking pathway defect**, not a demonstrated primary Wnt, MAPK, mTOR, PI3K–AKT, inflammatory or immune disorder. FKBP65, encoded by the *different* Bruck-syndrome gene *FKBP10*, interacts with LH2; pathway overlap explains similar phenotypes but does not change BRKS2’s causal gene. Osteoblast-lineage cells, tendon-forming cells and other collagen-producing connective-tissue cells are implicated; verified CL, additional GO and CHEBI identifiers for them were not available and are deliberately not guessed. [Kot et al., 2024, https://doi.org/10.1093/jbmr/zjae124; Gistelinck et al., 2021, https://doi.org/10.1002/jbm4.10454.] (kot2024lossofthe pages 5-6, gistelinck2021abnormalbonecollagen pages 2-4)

## 7. Anatomical structures affected

**Primary sites** are bone extracellular matrix—particularly long bones, vertebrae and ribs—and periarticular/tendon connective tissue at the elbows, knees, hips, ankles and feet. Bone deformity, vertebral collapse, abnormal spinal curvature and clubfoot can coexist. The 2024 embryonic mouse work implicates forelimb extensor and patellar tendons specifically. **Secondary sites** can include muscles weakened by disuse, the cervical spinal cord when vertebral deformity causes compression, and respiratory structures affected by major thoracic or spinal deformity. At the **subcellular** level, LH2 participates in procollagen modification in the endoplasmic reticulum; the resulting pathological material is extracellular collagen fibril matrix. Contractures may affect multiple limbs, often bilaterally, whereas fracture location and severity need not be symmetric. Specific UBERON, CL and GO-cellular-component CURIEs were not independently verified. [Ha-Vinh et al., 2004, https://doi.org/10.1002/ajmg.a.30231; Kot et al., 2024, https://doi.org/10.1093/jbmr/zjae124; Awad et al., 2026, https://doi.org/10.1093/jbmrpl/ziag146.] (ha‐vinh2004phenotypicandmolecular pages 2-3, kot2024lossofthe pages 5-6, awad2026phenotypicspectrumand pages 4-5)

## 8. Temporal development

The molecular lesion is present from conception. Severe skeletal bowing can be detectable by early prenatal imaging; contractures and fractures may be congenital, with further fractures in infancy or childhood. In the 2023 sibling report, the girl’s first documented femoral fracture was at **age three years**, with vertebral compression fractures by **age four** and later progressive spinal curvature. The course is generally **lifelong and variable**, with episodic fractures superimposed on potentially progressive deformity; there is no validated BRKS2 staging system, progression rate or established spontaneous remission pattern. Some severely affected fetuses or infants do not survive, whereas other affected people reach adulthood. Skeletal development and childhood bone accrual are especially important windows for identifying deformity and preserving function, although a BRKS2-specific optimal treatment window has not been established. [Leal et al., 2018, https://doi.org/10.1002/jbmr.3348; Trofimova et al., 2023, https://doi.org/10.17816/PTORS569365; Zhou et al., 2014, https://doi.org/10.1371/journal.pone.0107594.] (leal2018expandingtheclinical pages 1-5, trofimova2023phenotypicvariabilityin pages 3-4, zhou2014novelmutationsin pages 2-4)

## 9. Inheritance and population

**Inheritance is autosomal recessive:** two affected *PLOD2* alleles in trans are expected; documented carrier parents can be clinically unaffected. For two confirmed heterozygous carrier parents, ordinary Mendelian transmission predicts a **25% affected, 50% heterozygous-carrier and 25% non-carrier probability per pregnancy**, assuming the alleles are disease-causing and no unusual genetic circumstance. Neither genetic anticipation nor a disease-specific germline-mosaicism rate has been established. Intrafamilial variation shows that molecular diagnosis does not precisely predict expressivity; penetrance has not been measured in an unbiased cohort. [Zhou et al., September 2014, https://doi.org/10.1371/journal.pone.0107594; Trofimova et al., December 2023, https://doi.org/10.17816/PTORS569365.] (zhou2014novelmutationsin pages 2-4, trofimova2023phenotypicvariabilityin pages 3-4)

The 2026 *PLOD2*-specific review collated **44 patients in 35 families**, including families from different regions; these are literature counts, not global case ascertainment. A statement that Bruck syndrome *overall* occurs in fewer than one per million does **not** supply a measured BRKS2 incidence or prevalence. No reliable BRKS2-specific incidence, sex ratio, population carrier frequency, geographic risk map or lifetime-survival distribution was available. [Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (paveta2026extendingtheglobal pages 6-7, paveta2026extendingtheglobal pages 1-2)

## 10. Diagnostics

**Clinical evaluation:** document family history, joint range of motion, congenital pterygia/clubfeet, fracture chronology, growth and mobility. Obtain skeletal radiographs for long-bone fractures, deformity, Wormian bones and vertebral compression; assess spinal/cervical complications when indicated. DXA can track bone mineral density with pediatric size- and age-aware interpretation, but **normal bone biochemistry does not exclude BRKS2**: one affected pedigree had normal measured calcium, phosphate, alkaline phosphatase, PTH and 25-hydroxyvitamin D. An early case used urinary collagen cross-link degradation products and hydroxyproline, while a later affected-bone biopsy with mass spectrometry directly established the telopeptide/cross-link defect. These specialized tissue or urine measurements are supportive research/diagnostic observations, **not universally available or validated stand-alone screening tests**. [Ha-Vinh et al., 2004, https://doi.org/10.1002/ajmg.a.30231; Wang et al., 2022, https://doi.org/10.3389/fped.2022.878172; Gistelinck et al., 2021, https://doi.org/10.1002/jbm4.10454.] (ha‐vinh2004phenotypicandmolecular pages 2-3, wang2022geneticanalysisand pages 10-11, gistelinck2021abnormalbonecollagen pages 1-2)

**Molecular confirmation:** identify and classify biallelic *PLOD2* variants using an OI/skeletal-dysplasia gene panel, targeted sequencing when a familial variant is known, or exome/genome sequencing when the phenotype is broad or the panel is unrevealing. Check coverage, relevant splice regions and possible copy-number changes; establish trans phase by testing parents when possible. Exome, genome, targeted-panel and Sanger/segregation approaches have each been used in primary *PLOD2* reports. Chromosomal microarray can investigate a suspected larger deletion or an alternative diagnosis but is **not a substitute for sequence analysis**. Routine karyotyping, FISH, mitochondrial-genome testing, repeat-expansion assays, liquid biopsy and clinical multi-omics are not indicated solely by suspected BRKS2. [Leal et al., 2018, https://doi.org/10.1002/jbmr.3348; Trofimova et al., 2023, https://doi.org/10.17816/PTORS569365; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (leal2018expandingtheclinical pages 5-8, trofimova2023phenotypicvariabilityin pages 3-4, paveta2026extendingtheglobal pages 1-2)

**Differential diagnosis:** *FKBP10*-related Bruck syndrome 1 is often clinically indistinguishable; consider other molecular OI forms, including collagen-chain disorders, and other bent-bone or arthrogryposis syndromes. Prenatal severe bowing prompted evaluation of *SOX9*-related campomelic dysplasia in one study; molecular testing resolved the *PLOD2* cause. **Absence of contractures does not exclude *PLOD2*.** No BRKS2-specific universally standardized clinical diagnostic criteria or routine population/newborn screening programme was established in the consulted sources. [Leal et al., 2018, https://doi.org/10.1002/jbmr.3348; Trofimova et al., 2023, https://doi.org/10.17816/PTORS569365.] (leal2018expandingtheclinical pages 1-5, leal2018expandingtheclinical pages 5-8, trofimova2023phenotypicvariabilityin pages 1-3)

## 11. Outcome and prognosis

Long-term morbidity can include repeated fractures, chronic pain, scoliosis, persistent/recurrent contractures, operations and impaired walking; in one *PLOD2*-affected child, **80–90 fractures by age ten** were reported despite longstanding care, with predominantly wheelchair-based mobility. An affected sister with the same family’s molecular condition had fewer fractures and no contractures. A separate 2026 case series describes a *PLOD2* patient with severe cervical cord compression and major respiratory/feeding support needs; this is **possible severe involvement, not a typical population rate**. [Gistelinck et al., 2021, https://doi.org/10.1002/jbm4.10454; Awad et al., 2026, https://doi.org/10.1093/jbmrpl/ziag146.] (gistelinck2021abnormalbonecollagen pages 2-4, awad2026phenotypicspectrumand pages 4-5)

In a selected published-family synthesis, prenatal/early lethality was recorded in **6/32 families**. A descriptive genotype grouping reported lethal outcomes in **5/10 families with biallelic loss-of-function**, **1/16 with biallelic missense**, and **1/9 with missense/null** combinations; these small, publication-biased fractions are **not prospective survival probabilities**. Severe disease is possible with some missense alleles, and siblings can differ markedly. No validated BRKS2-specific five- or ten-year survival, life expectancy, mortality rate, EQ-5D/SF-36 estimate or prognostic biomarker was identified. [Leal et al., 2018, https://doi.org/10.1002/jbmr.3348; Paveta et al., 2026, https://doi.org/10.1016/j.bonr.2026.101938.] (leal2018expandingtheclinical pages 1-5, paveta2026extendingtheglobal pages 6-7)

## 12. Treatment and real-world implementation

**Management is individualized and multidisciplinary**, aiming to prevent injury, improve bone mass and pain, maintain mobility, and manage contractures, fractures and spinal complications. **Bisphosphonates**—including intravenous pamidronate and zoledronic acid—are used as antiresorptive supportive therapy, **not correction of the *PLOD2* defect**. In one *PLOD2* patient described in 2018, lumbar-spine DXA Z-score improved from **−2.3 to −0.7 after three years of pamidronate**, yet stress fractures continued; zoledronic acid subsequently reduced pain. A 2004 *PLOD2* child underwent cyclic intravenous pamidronate, clubfoot correction and knee-contracture release, but treatment could not fully resolve impaired walking. [Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348; Ha-Vinh et al., December 2004, https://doi.org/10.1002/ajmg.a.30231.] (leal2018expandingtheclinical pages 12-15, ha‐vinh2004phenotypicandmolecular pages 2-3)

A mixed *FKBP10*/*PLOD2* Indian pediatric series had **two *PLOD2* patients among 14**. Pamidronate response was described as partial **for the combined cohort**; soft-tissue release and bone-shortening surgery were partially successful, whereas one growth-modulation approach failed after implant failure. These **14-patient aggregate results cannot be attributed specifically to the two *PLOD2* patients**. Fracture fixation, deformity correction, clubfoot casting, bracing, physiotherapy, occupational support and spinal surveillance are applied according to the individual’s anatomy and complications. In a *PLOD2*-affected 2021 patient, casting and physiotherapy improved some contractures but knee contractures recurred after release. [Selina et al., June 2024 preprint, https://doi.org/10.21203/rs.3.rs-4379907/v1; Gistelinck et al., January 2021, https://doi.org/10.1002/jbm4.10454.] (selina2024clinicalandgenetic pages 1-3, gistelinck2021abnormalbonecollagen pages 2-4)

The evidence remains **case reports and small observational series**: increased DXA density or a fracture-free interval does not establish a controlled BRKS2 fracture-prevention response rate. The searched trial records did not establish a BRKS2-specific interventional NCT study. No approved BRKS2-specific gene replacement/editing, RNA, cell, immunotherapy or genotype-directed pharmacogenomic regimen was identified; concepts developed for OI generally should not be presented as proven for *PLOD2*. Standard treatment monitoring must consider drug tolerability, bone biochemistry and orthopedic risks; one 2014 patient changed from oral alendronate to zoledronic acid after gastrointestinal adverse effects, but treatment allocation and response must be checked against that study’s *PLOD2* proband rather than generalized. NCIT intervention identifiers were not independently verified, so intervention names are supplied without guessed NCIT CURIEs. [Zhou et al., September 2014, https://doi.org/10.1371/journal.pone.0107594; Leal et al., April 2018, https://doi.org/10.1002/jbmr.3348.] (zhou2014novelmutationsin pages 2-4, leal2018expandingtheclinical pages 12-15)

## 13. Prevention and counseling

**Primary prevention of the inherited molecular defect** is not possible through vaccination, infection control, diet or environmental remediation. Once a familial pathogenic *PLOD2* genotype is known, genetic counseling enables carrier testing of relatives, reproductive risk assessment, and discussion of prenatal diagnosis or preimplantation genetic testing according to local clinical practice and patient preference. One 2023 family used fetal testing for its known variant. **Secondary prevention** means recognizing suspicious congenital deformity or early fractures, confirming the cause molecularly and assessing occult skeletal complications. **Tertiary prevention** aims to reduce fractures, preserve movement and monitor progressive spine/neurologic complications through safe handling, appropriate rehabilitation, bone-health measures and individualized orthopedic care. No BRKS2-specific vaccine, universal newborn screen or proven prophylactic medication was established. [Trofimova et al., December 2023, https://doi.org/10.17816/PTORS569365; Leal et al., 2018, https://doi.org/10.1002/jbmr.3348.] (trofimova2023phenotypicvariabilityin pages 3-4, leal2018expandingtheclinical pages 5-8)

## 14. Other species and natural disease

The verified clinical disorder in these sources concerns **humans**. Orthologous *plod2/Plod2* is studied experimentally in zebrafish and mice; **induced model phenotypes should not be recorded as naturally occurring veterinary BRKS2**. No independently documented companion-animal breed, VBO breed identifier, spontaneous nonhuman *PLOD2*-associated Bruck syndrome, cross-species infection or zoonotic risk was established. NCBITaxon and species-specific NCBI Gene numeric identifiers were not independently verified and are not guessed. (gistelinck2016lossoftype pages 8-12, kot2024lossofthe pages 5-6)

## 15. Model organisms and research applications

**Zebrafish, induced nonsense allele:** homozygous *plod2* p.Y679X mutants had deficient type-I-collagen telopeptide hydroxylation, abnormal bone fibril architecture, scoliosis, vertebral changes and fractures. Six-month mutants measured **20.1 ± 1.2 mm versus 27.9 ± 0.7 mm** in controls in the reported comparison. They model matrix and skeletal consequences, but a fish spine and joints do not reproduce the entire human contracture or treatment phenotype. The authors’ abstract states: **“plod2 mutant zebrafish show molecular and tissue abnormalities in the musculoskeletal system that are concordant with clinical findings in BS patients.”** [Gistelinck et al., August 2016, https://doi.org/10.1002/jbmr.2977.] (gistelinck2016lossoftype pages 8-12, gistelinck2016lossoftype pages 1-5)

**Mouse, LH2b frameshift:** the 2024 *Plod2*fs/fs model reproduces the biochemical hydroxylation defect and embryonic contractures, identifies loss of extensor tendons, and permits study later in gestation than a global null. **Limitations:** non-Mendelian recovery, variable embryonic loss and death around birth preclude direct study of adult chronic fractures in this model. **Mouse, bone-lineage conditional knockout:** an osteocalcin-Cre model survives for adult femur collagen, mineral-density and bending investigations, but does not represent whole-body human *PLOD2* loss or establish the cause of human contractures. [Kot et al., August 2024, https://doi.org/10.1093/jbmr/zjae124; Tsuneizumi et al., September 2024, https://doi.org/10.1016/j.bbrep.2024.101790.] (kot2024lossofthe pages 5-6, tsuneizumi2024generationofbonespecific pages 1-2, tsuneizumi2024generationofbonespecific pages 4-6)

**Cellular/in-vitro systems:** human HEK293 and fibroblast overexpression of wild-type versus p.Thr629Ala LH2 assesses localization, viability and cell behavior; a p.Arg619His-transfected system assesses reduced protein abundance. Overexpression and non-bone cell types limit direct translation to patient osteoblasts. The model set is valuable for testing isoform function, collagen cross-link formation and developmental tendon hypotheses, but no validated patient-derived organoid, therapeutic rescue or BRKS2-specific clinical model-treatment response was identified. [Bolshakova et al., December 2024, https://doi.org/10.3390/ijms252413379; Wang et al., May 2022, https://doi.org/10.3389/fped.2022.878172.] (bolshakova2024cellularandmolecular pages 5-8, bolshakova2024cellularandmolecular pages 2-5, wang2022geneticanalysisand pages 10-11)

**Knowledge-base annotation boundary:** the disease CURIE **MONDO:0012217 (Bruck syndrome 2)** is supplied by the target record, and the exploratory transcriptomic pathway explicitly documents **GO:0097193 (intrinsic apoptotic signaling pathway)**. The latter is *enrichment evidence*, not an established primary disease mechanism. No other requested HP, HGNC, GO, CL, UBERON, CHEBI, NCIT or NCBITaxon identifier was sufficiently verified in the consulted material to assign a reliable identifier–label pair; retaining the descriptive concept without an unverified CURIE is preferable to fabricating an annotation. (bolshakova2024cellularandmolecular pages 11-14, leal2018expandingtheclinical pages 1-5)

References

1. (leal2018expandingtheclinical pages 1-5): Gabriela Ferraz Leal, Gen Nishimura, Ulrika Voss, Débora Romeo Bertola, Eva Åström, Johan Svensson, Guilherme Lopes Yamamoto, Anna Hammarsjö, Eva Horemuzova, Nikos Papadogiannakis, Erik Iwarsson, Giedre Grigelioniene, and Emma Tham. Expanding the clinical spectrum of phenotypes caused by pathogenic variants in plod2. Journal of Bone and Mineral Research, 33:753-760, Apr 2018. URL: https://doi.org/10.1002/jbmr.3348, doi:10.1002/jbmr.3348. This article has 34 citations and is from a highest quality peer-reviewed journal.

2. (trofimova2023phenotypicvariabilityin pages 1-3): Svetlana I. Trofimova, Evgeniia A. Kochenova, Olga E. Agranovich, Dmitry S. Buklaev, Elena S. Merkuryeva, and Tatiana V. Markova. Phenotypic variability in children with bruck syndrome type 2: clinical cases. Pediatric Traumatology, Orthopaedics and Reconstructive Surgery, 11:537-545, Dec 2023. URL: https://doi.org/10.17816/ptors569365, doi:10.17816/ptors569365. This article has 2 citations.

3. (paveta2026extendingtheglobal pages 6-7): Devina Afraditya Paveta, Agustini Utari, Ferdy Kurniawan Cayami, Alessandra Maugeri, Aare Märtson, Sulev Kõks, Andrii Pashenko, Sergii Khmyzov, Elisabeth Marelise W. Eekhoff, Katre Maasalu, Dimitra Micha, and Lidiia Zhytnik. Extending the global landscape of bruck syndrome: case series of indonesian and ukrainian patients with plod2 pathogenic variants and literature review. Bone Reports, 30:101938, Sep 2026. URL: https://doi.org/10.1016/j.bonr.2026.101938, doi:10.1016/j.bonr.2026.101938. This article has 1 citations and is from a peer-reviewed journal.

4. (paveta2026extendingtheglobal pages 1-2): Devina Afraditya Paveta, Agustini Utari, Ferdy Kurniawan Cayami, Alessandra Maugeri, Aare Märtson, Sulev Kõks, Andrii Pashenko, Sergii Khmyzov, Elisabeth Marelise W. Eekhoff, Katre Maasalu, Dimitra Micha, and Lidiia Zhytnik. Extending the global landscape of bruck syndrome: case series of indonesian and ukrainian patients with plod2 pathogenic variants and literature review. Bone Reports, 30:101938, Sep 2026. URL: https://doi.org/10.1016/j.bonr.2026.101938, doi:10.1016/j.bonr.2026.101938. This article has 1 citations and is from a peer-reviewed journal.

5. (slot2003identificationofplod2 pages 2-3): Annemarie J. van der Slot, Anne-Marie Zuurmond, Alfons F.J. Bardoel, Cisca Wijmenga, Hans E.H. Pruijs, David O. Sillence, Jürgen Brinckmann, David J. Abraham, Carol M. Black, Nicole Verzijl, Jeroen DeGroot, Roeland Hanemaaijer, Johan M. TeKoppele, Tom W.J. Huizinga, and Ruud A. Bank. Identification of plod2 as telopeptide lysyl hydroxylase, an important enzyme in fibrosis*. Journal of Biological Chemistry, 278:40967-40972, Oct 2003. URL: https://doi.org/10.1074/jbc.m307380200, doi:10.1074/jbc.m307380200. This article has 539 citations and is from a domain leading peer-reviewed journal.

6. (trofimova2023phenotypicvariabilityin pages 3-4): Svetlana I. Trofimova, Evgeniia A. Kochenova, Olga E. Agranovich, Dmitry S. Buklaev, Elena S. Merkuryeva, and Tatiana V. Markova. Phenotypic variability in children with bruck syndrome type 2: clinical cases. Pediatric Traumatology, Orthopaedics and Reconstructive Surgery, 11:537-545, Dec 2023. URL: https://doi.org/10.17816/ptors569365, doi:10.17816/ptors569365. This article has 2 citations.

7. (gistelinck2021abnormalbonecollagen pages 2-4): C. Gistelinck, M. Weis, J. Rai, U. Schwarze, D. Niyazov, Kit M Song, P. Byers, and D. Eyre. Abnormal bone collagen cross‐linking in osteogenesis imperfecta/bruck syndrome caused by compound heterozygous plod2 mutations. JBMR Plus, Jan 2021. URL: https://doi.org/10.1002/jbm4.10454, doi:10.1002/jbm4.10454. This article has 43 citations and is from a peer-reviewed journal.

8. (zhou2014novelmutationsin pages 2-4): Peiran Zhou, Yi Liu, Fang Lv, Min Nie, Yan Jiang, Ou Wang, Weibo Xia, Xiaoping Xing, and Mei Li. Novel mutations in fkbp10 and plod2 cause rare bruck syndrome in chinese patients. PLoS ONE, 9:e107594, Sep 2014. URL: https://doi.org/10.1371/journal.pone.0107594, doi:10.1371/journal.pone.0107594. This article has 42 citations and is from a peer-reviewed journal.

9. (ha‐vinh2004phenotypicandmolecular pages 2-3): Russia Ha‐Vinh, Yasemin Alanay, Ruud A. Bank, Ana Belinda Campos‐Xavier, Andreas Zankl, Andrea Superti‐Furga, and Luisa Bonafé. Phenotypic and molecular characterization of bruck syndrome (osteogenesis imperfecta with contractures of the large joints) caused by a recessive mutation in plod2. American Journal of Medical Genetics Part A, 131A:115-120, Dec 2004. URL: https://doi.org/10.1002/ajmg.a.30231, doi:10.1002/ajmg.a.30231. This article has 249 citations.

10. (slot2003identificationofplod2 pages 1-2): Annemarie J. van der Slot, Anne-Marie Zuurmond, Alfons F.J. Bardoel, Cisca Wijmenga, Hans E.H. Pruijs, David O. Sillence, Jürgen Brinckmann, David J. Abraham, Carol M. Black, Nicole Verzijl, Jeroen DeGroot, Roeland Hanemaaijer, Johan M. TeKoppele, Tom W.J. Huizinga, and Ruud A. Bank. Identification of plod2 as telopeptide lysyl hydroxylase, an important enzyme in fibrosis*. Journal of Biological Chemistry, 278:40967-40972, Oct 2003. URL: https://doi.org/10.1074/jbc.m307380200, doi:10.1074/jbc.m307380200. This article has 539 citations and is from a domain leading peer-reviewed journal.

11. (leal2018expandingtheclinical pages 5-8): Gabriela Ferraz Leal, Gen Nishimura, Ulrika Voss, Débora Romeo Bertola, Eva Åström, Johan Svensson, Guilherme Lopes Yamamoto, Anna Hammarsjö, Eva Horemuzova, Nikos Papadogiannakis, Erik Iwarsson, Giedre Grigelioniene, and Emma Tham. Expanding the clinical spectrum of phenotypes caused by pathogenic variants in plod2. Journal of Bone and Mineral Research, 33:753-760, Apr 2018. URL: https://doi.org/10.1002/jbmr.3348, doi:10.1002/jbmr.3348. This article has 34 citations and is from a highest quality peer-reviewed journal.

12. (wang2022geneticanalysisand pages 10-11): Ruo-li Wang, Dan-dan Ruan, Ya-nan Hu, Yu-mian Gan, Xin-fu Lin, Zhu-ting Fang, Li-sheng Liao, Fa-qiang Tang, Wu-bing He, and Jie-wei Luo. Genetic analysis and functional study of a pedigree with bruck syndrome caused by plod2 variant. Frontiers in Pediatrics, May 2022. URL: https://doi.org/10.3389/fped.2022.878172, doi:10.3389/fped.2022.878172. This article has 5 citations.

13. (bolshakova2024cellularandmolecular pages 2-5): Olga I. Bolshakova, Evgenia M. Latypova, Artem E. Komissarov, Alexandra D. Slobodina, Elena V. Ryabova, Elena Yu. Varfolomeeva, Olga E. Agranovich, Sergey F. Batkin, and Svetlana V. Sarantseva. Cellular and molecular effects of the bruck syndrome-associated mutation in the plod2 gene. International Journal of Molecular Sciences, 25:13379, Dec 2024. URL: https://doi.org/10.3390/ijms252413379, doi:10.3390/ijms252413379. This article has 3 citations.

14. (kot2024lossofthe pages 1-2): Alexander Kot, Cora Chun, Jorge H Martin, Davis Wachtell, David Hudson, MaryAnn Weis, Haley Marks, Siddharth Srivastava, David R Eyre, Ivan Duran, Jennifer Zieba, and Deborah Krakow. Loss of the long form of <i>plod2</i> phenocopies contractures of bruck syndrome—osteogenesis imperfecta. Journal of Bone and Mineral Research, 39:1240-1252, Aug 2024. URL: https://doi.org/10.1093/jbmr/zjae124, doi:10.1093/jbmr/zjae124. This article has 8 citations and is from a highest quality peer-reviewed journal.

15. (gistelinck2021abnormalbonecollagen pages 1-2): C. Gistelinck, M. Weis, J. Rai, U. Schwarze, D. Niyazov, Kit M Song, P. Byers, and D. Eyre. Abnormal bone collagen cross‐linking in osteogenesis imperfecta/bruck syndrome caused by compound heterozygous plod2 mutations. JBMR Plus, Jan 2021. URL: https://doi.org/10.1002/jbm4.10454, doi:10.1002/jbm4.10454. This article has 43 citations and is from a peer-reviewed journal.

16. (kot2024lossofthe pages 5-6): Alexander Kot, Cora Chun, Jorge H Martin, Davis Wachtell, David Hudson, MaryAnn Weis, Haley Marks, Siddharth Srivastava, David R Eyre, Ivan Duran, Jennifer Zieba, and Deborah Krakow. Loss of the long form of <i>plod2</i> phenocopies contractures of bruck syndrome—osteogenesis imperfecta. Journal of Bone and Mineral Research, 39:1240-1252, Aug 2024. URL: https://doi.org/10.1093/jbmr/zjae124, doi:10.1093/jbmr/zjae124. This article has 8 citations and is from a highest quality peer-reviewed journal.

17. (tsuneizumi2024generationofbonespecific pages 1-2): Kenta Tsuneizumi, Atsushi Kasamatsu, Tomoaki Saito, Reo Fukushima, Yuki Taga, Kazunori Mizuno, Masataka Sunohara, Katsuhiro Uzawa, and Mitsuo Yamauchi. Generation of bone-specific lysyl hydroxylase 2 knockout mice and their phenotypes. Sep 2024. URL: https://doi.org/10.1016/j.bbrep.2024.101790, doi:10.1016/j.bbrep.2024.101790. This article has 8 citations and is from a peer-reviewed journal.

18. (gistelinck2016lossoftype pages 1-5): Charlotte Gistelinck, Paul Eckhard Witten, Ann Huysseune, Sofie Symoens, Fransiska Malfait, Daria Larionova, Pascal Simoens, Manuel Dierick, Luc Van Hoorebeke, Anne De Paepe, Ronald Y Kwon, MaryAnn Weis, David R Eyre, Andy Willaert, and Paul J Coucke. Loss of type i collagen telopeptide lysyl hydroxylation causes musculoskeletal abnormalities in a zebrafish model of bruck syndrome. Journal of Bone and Mineral Research, 31:1930-1942, Aug 2016. URL: https://doi.org/10.1002/jbmr.2977, doi:10.1002/jbmr.2977. This article has 96 citations and is from a highest quality peer-reviewed journal.

19. (leal2018expandingtheclinical pages 12-15): Gabriela Ferraz Leal, Gen Nishimura, Ulrika Voss, Débora Romeo Bertola, Eva Åström, Johan Svensson, Guilherme Lopes Yamamoto, Anna Hammarsjö, Eva Horemuzova, Nikos Papadogiannakis, Erik Iwarsson, Giedre Grigelioniene, and Emma Tham. Expanding the clinical spectrum of phenotypes caused by pathogenic variants in plod2. Journal of Bone and Mineral Research, 33:753-760, Apr 2018. URL: https://doi.org/10.1002/jbmr.3348, doi:10.1002/jbmr.3348. This article has 34 citations and is from a highest quality peer-reviewed journal.

20. (kot2024lossofthe media ee03e381): Alexander Kot, Cora Chun, Jorge H Martin, Davis Wachtell, David Hudson, MaryAnn Weis, Haley Marks, Siddharth Srivastava, David R Eyre, Ivan Duran, Jennifer Zieba, and Deborah Krakow. Loss of the long form of <i>plod2</i> phenocopies contractures of bruck syndrome—osteogenesis imperfecta. Journal of Bone and Mineral Research, 39:1240-1252, Aug 2024. URL: https://doi.org/10.1093/jbmr/zjae124, doi:10.1093/jbmr/zjae124. This article has 8 citations and is from a highest quality peer-reviewed journal.

21. (bolshakova2024cellularandmolecular pages 11-14): Olga I. Bolshakova, Evgenia M. Latypova, Artem E. Komissarov, Alexandra D. Slobodina, Elena V. Ryabova, Elena Yu. Varfolomeeva, Olga E. Agranovich, Sergey F. Batkin, and Svetlana V. Sarantseva. Cellular and molecular effects of the bruck syndrome-associated mutation in the plod2 gene. International Journal of Molecular Sciences, 25:13379, Dec 2024. URL: https://doi.org/10.3390/ijms252413379, doi:10.3390/ijms252413379. This article has 3 citations.

22. (bolshakova2024cellularandmolecular pages 8-11): Olga I. Bolshakova, Evgenia M. Latypova, Artem E. Komissarov, Alexandra D. Slobodina, Elena V. Ryabova, Elena Yu. Varfolomeeva, Olga E. Agranovich, Sergey F. Batkin, and Svetlana V. Sarantseva. Cellular and molecular effects of the bruck syndrome-associated mutation in the plod2 gene. International Journal of Molecular Sciences, 25:13379, Dec 2024. URL: https://doi.org/10.3390/ijms252413379, doi:10.3390/ijms252413379. This article has 3 citations.

23. (tsuneizumi2024generationofbonespecific pages 4-6): Kenta Tsuneizumi, Atsushi Kasamatsu, Tomoaki Saito, Reo Fukushima, Yuki Taga, Kazunori Mizuno, Masataka Sunohara, Katsuhiro Uzawa, and Mitsuo Yamauchi. Generation of bone-specific lysyl hydroxylase 2 knockout mice and their phenotypes. Sep 2024. URL: https://doi.org/10.1016/j.bbrep.2024.101790, doi:10.1016/j.bbrep.2024.101790. This article has 8 citations and is from a peer-reviewed journal.

24. (bolshakova2024cellularandmolecular pages 5-8): Olga I. Bolshakova, Evgenia M. Latypova, Artem E. Komissarov, Alexandra D. Slobodina, Elena V. Ryabova, Elena Yu. Varfolomeeva, Olga E. Agranovich, Sergey F. Batkin, and Svetlana V. Sarantseva. Cellular and molecular effects of the bruck syndrome-associated mutation in the plod2 gene. International Journal of Molecular Sciences, 25:13379, Dec 2024. URL: https://doi.org/10.3390/ijms252413379, doi:10.3390/ijms252413379. This article has 3 citations.

25. (awad2026phenotypicspectrumand pages 4-5): Mohammad Hosny Awad, Rania Eladl, Asmahan Tagelsir Abdalla, Ibrar Majid, Mohamed Kenaway, Mason Alnouri, Sattar Alshryda, Manal Mustafa, Sarah Ehtisham, Asma Deeb, and Mohamed Zulficar Mughal. Phenotypic spectrum and quality of life in pediatric bruck syndrome due to fkbp10 and plod2 variants: a 2-center united arab emirates experience. JBMR Plus, Aug 2026. URL: https://doi.org/10.1093/jbmrpl/ziag146, doi:10.1093/jbmrpl/ziag146. This article has 0 citations and is from a peer-reviewed journal.

26. (selina2024clinicalandgenetic pages 1-3): Agnes Selina, Madhavi Kandagaddala, Sumita Danda, and Vrisha Madhuri. Clinical and genetic landscape of bruck syndrome in the indian population. Unknown journal, Jun 2024. URL: https://doi.org/10.21203/rs.3.rs-4379907/v1, doi:10.21203/rs.3.rs-4379907/v1.

27. (gistelinck2016lossoftype pages 8-12): Charlotte Gistelinck, Paul Eckhard Witten, Ann Huysseune, Sofie Symoens, Fransiska Malfait, Daria Larionova, Pascal Simoens, Manuel Dierick, Luc Van Hoorebeke, Anne De Paepe, Ronald Y Kwon, MaryAnn Weis, David R Eyre, Andy Willaert, and Paul J Coucke. Loss of type i collagen telopeptide lysyl hydroxylation causes musculoskeletal abnormalities in a zebrafish model of bruck syndrome. Journal of Bone and Mineral Research, 31:1930-1942, Aug 2016. URL: https://doi.org/10.1002/jbmr.2977, doi:10.1002/jbmr.2977. This article has 96 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Bruck_Syndrome_2-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000041 Figure 3A displays Scleraxis-GFP labeled forelimb tendons in E18.5 embryos. In the $Plod2^{fs/fs}$ embryo (rightmost panel), the ex](Bruck_Syndrome_2-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/jbm4.10454` (17 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.