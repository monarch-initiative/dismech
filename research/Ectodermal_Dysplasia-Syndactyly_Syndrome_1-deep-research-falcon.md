---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:03:47.164588'
end_time: '2026-12-12T09:09:46.867697'
duration_seconds: 359.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ectodermal Dysplasia-Syndactyly Syndrome 1
  mondo_id: MONDO:0024565
  category: Mendelian
  causal_genes: NECTIN4
  omim_id: OMIM:613573
  synonyms: NECTIN4 ectodermal dysplasia-syndactyly syndrome; ectodermal dysplasia-syndactyly
    syndrome caused by mutation in NECTIN4
provider_config:
  trajectory_id: c95ccc7a-ace1-46ae-9634-ef863d35587b
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: c95ccc7a-ace1-46ae-9634-ef863d35587b
trajectory_id: c95ccc7a-ace1-46ae-9634-ef863d35587b
answer_status: successful
citation_count: 43
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Ectodermal_Dysplasia-Syndactyly_Syndrome_1-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Ectodermal_Dysplasia-Syndactyly_Syndrome_1-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000035 The clinical and molecular features of
    patients with ectodermal dysplasia-syndactyly syndrome (EDSS1) due to NECTIN4
    mutations are '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ectodermal Dysplasia-Syndactyly Syndrome 1
- **MONDO ID:** MONDO:0024565 (if available)
- **Causal gene(s):** NECTIN4
- **OMIM:** OMIM:613573
- **Synonyms:** NECTIN4 ectodermal dysplasia-syndactyly syndrome; ectodermal dysplasia-syndactyly syndrome caused by mutation in NECTIN4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ectodermal Dysplasia-Syndactyly Syndrome 1** covering all of the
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

# Disease-characteristics report: ectodermal dysplasia–syndactyly syndrome 1

**Ectodermal dysplasia–syndactyly syndrome 1 (EDSS1) is a Mendelian disorder caused by biallelic germline variants in NECTIN4**, formerly *PVRL4*, which encodes the epithelial cell-adhesion protein nectin-4. Its defining combination is abnormal hair and teeth with partial **cutaneous**, rather than primarily bony, syndactyly; nails and palmoplantar skin are variably affected. The evidence base consists predominantly of individual patients and families, not a population registry or electronic-health-record cohort. Brancati and colleagues established the gene–disease association in two families in 2010. (brancati2010mutationsinpvrl4 pages 1-2, brancati2010mutationsinpvrl4 pages 2-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

**Evidence and identifier caution.** The supplied disease identifiers are OMIM **613573** and **MONDO:0024565**; the latter could not be independently reconciled with the retrieved resources. Open Targets instead returns **MONDO:0013311 (ectodermal dysplasia-syndactyly syndrome)** for its NECTIN4 association. These two MONDO identifiers should **not** be asserted equivalent without checking their current ontology records. The retrieved material does not verify an EDSS1-specific Orphanet, ICD-10/ICD-11 or MeSH identifier. Likewise, exact HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon and NECTIN4 HGNC numerical identifiers were not established by the available sources; descriptive ontology *candidates* appear below, without invented CURIEs. Open Targets lists NECTIN4 as “nectin cell adhesion molecule 4” and Ensembl ENSG00000143217. (OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4, hajra2023anovelhomozygous pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

## 1. Disease information

EDSS1, NECTIN4-associated ectodermal dysplasia–syndactyly syndrome and PVRL4-associated EDSS are appropriate search synonyms. This is distinct from other numbered ectodermal dysplasia–syndactyly conditions and from NECTIN1-associated cleft lip/palate–ectodermal dysplasia. The evidence cited here is mainly family-level clinical examination, pedigree and molecular testing, supplemented by patient-cell experiments, rather than systematically aggregated individual records. (brancati2010mutationsinpvrl4 pages 1-2, hajra2023anovelhomozygous pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2, mollo2015p63dependentandindependent pages 1-5)

## 2. Etiology, risk and protection

**Established cause:** two disease-associated NECTIN4 alleles, homozygous or compound heterozygous, impair nectin-4-mediated epithelial adhesion. An Algerian pedigree mapped to chromosome 1q23.3 with a maximum two-point LOD score of **3.08**; an Italian family carried two different parental alleles. Consanguinity raises the probability of homozygosity and is frequent among published pedigrees, but is neither required nor itself a molecular cause. Family history is therefore clinically useful. (brancati2010mutationsinpvrl4 pages 2-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8)

**Not established:** a protective allele, disease-specific susceptibility locus beyond the causal gene, confirmed modifier gene, environmental or lifestyle cause, protective diet/exposure, or quantified gene–environment interaction. Abnormal heat tolerance in some patients is a *consequence* of impaired sweating, not evidence that hot weather causes the genotype. NECTIN1 and the epithelial regulators IRF6 and p63 offer biologically relevant interaction or regulatory context; none is a validated modifier of NECTIN4-EDSS1 severity. (hajra2023anovelhomozygous pages 2-5, mollo2015p63dependentandindependent pages 1-5)

## 3. Phenotypes and functional impact

The following are **case-series observations**, not population penetrance estimates. The 2021 review’s Table 1 describes approximately **30 patients across its tabulated study groups** and marks hypotrichosis and toe syndactyly in every group; reporting is incomplete, group entries are not patient-level measurements, and subsequent case ascertainment differs. Consequently, assigning a pooled percentage to most manifestations would be misleading. In that review, **nine previously described cases** appears in the abstract, whereas the full text describes three sporadic cases and six multiplex families: it is unsafe to treat “nine” as the total number of affected *people*. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome media 30f8e5dc, rotunno2021ectodermaldysplasiasyndactylysyndrome media cec3b57f)

| Manifestation and phenotype type | Onset, course, severity, frequency and practical impact | Suggested HPO concept for subsequent identifier lookup |
|---|---|---|
| Sparse, brittle, coarse or kinky scalp hair; sparse brows/lashes; pili torti or broken shafts (**physical signs**) | Often recognizable in infancy or childhood; alopecia can **progress** into adulthood, whereas congenital nonprogressive hair changes were reported in another family. Prominent across published families; possible appearance-related distress, although EDSS1-specific quality-of-life scores are unavailable. | Hypotrichosis; sparse eyebrow; sparse eyelashes; pili torti; alopecia. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, assab2025novelnectin4mutationsb pages 1-3, hajra2023anovelhomozygous pages 5-7) |
| Widely spaced, peg-shaped or conical teeth; enamel defects; sometimes hypodontia (**physical/dental signs**) | Apparent as teeth erupt; dental structure does not spontaneously normalize. One adult had implants. Chewing, dental care and self-image may be affected, but formal disease-specific functional data are unavailable. | Widely spaced teeth; conical tooth; enamel hypoplasia; hypodontia. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5, assab2025novelnectin4mutationsb pages 1-3) |
| Partial cutaneous syndactyly of toes and/or fingers (**congenital physical sign**) | Congenital and usually anatomically stable; generally bilateral in early reports but unilateral left-toe involvement occurred in a 2025 patient. Severity ranges from barely visible toe 2–3 webbing to multiple fingers/toes; digit function may justify assessment for surgery. | Cutaneous syndactyly; syndactyly of toes; syndactyly of fingers. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, assab2025novelnectin4mutationsb pages 1-3) |
| Nail hypoplasia/dystrophy; dry skin; palmoplantar hyperkeratosis (**physical signs**) | Variable rather than universal; may cause skin-care needs or hand/foot discomfort. Published studies do not quantify their impact on daily activities. | Nail dystrophy; nail hypoplasia; xerosis; palmoplantar keratoderma. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, caroppo2023anovelpathogenic pages 1-2, hajra2023anovelhomozygous pages 2-5) |
| Reduced/absent sweating and heat intolerance (**symptom and clinical sign**) | **Not universal:** all six original patients had normal sweating, whereas a Pakistani family reported negligible sweating and heat intolerance; a 2023 child had mildly reduced sweating. Heat exposure can exacerbate symptoms in those affected. | Hypohidrosis; heat intolerance. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, caroppo2023anovelpathogenic pages 1-2, hajra2023anovelhomozygous pages 2-5) |
| Upper-lip cleft (**uncommon physical sign**) | Reported in **one of four** affected relatives in a 2023 Kashmiri family; causation as an EDSS1 feature is not settled and the finding should not displace more characteristic features. | Cleft upper lip. (ali2023arecurrentnonsense pages 2-3, ali2023arecurrentnonsense pages 1-2) |

These are **HPO label suggestions only**, not verified HP identifier–label assignments. No reproducible EDSS1-specific behavioral phenotype, laboratory-metabolite abnormality, EQ-5D, SF-36 or other validated quality-of-life dataset was identified. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, caroppo2023anovelpathogenic pages 2-2)

## 4. Genetic and molecular information

**Gene and variant interpretation.** NECTIN4 is on chromosome 1q23; the protein has three extracellular immunoglobulin-like domains, a transmembrane segment and a cytoplasmic region that interacts with afadin. Reported germline variant classes include missense, nonsense, frameshift, exon deletion and a proposed canonical splice-donor variant. The original c.851G>A, p.Arg284Gln substitution **also causes exon 4 skipping** in patient RNA: calling it only a missense variant would omit its demonstrated pathogenic mechanism. The 2021 c.1150delC, p.Gln384ArgfsTer7 variant was explicitly classified **pathogenic under ACMG criteria** in its case report. Do not assign that same formal classification automatically to every reported novel allele. (brancati2010mutationsinpvrl4 pages 2-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 8-9, assab2025novelnectin4mutationsb pages 3-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5)

The case-study matrix distinguishes sequenced patients from the 2026 phenotype-only case and records exact published nomenclature and limitations:

| Study (year); cohort | NECTIN4 genotype | Distinguishing clinical/diagnostic evidence | Key limitation | DOI/source |
|---|---|---|---|---|
| Brancati et al. (2010); 2 families, 6 affected | Family A: homozygous c.851G>A, p.Arg284Gln; experimentally caused exon 4 skipping and p.Phe244CysfsTer22. Family B: compound heterozygous c.554C>T, p.Thr185Met and c.906delT, p.Pro304HisfsTer2 | Hair and dental abnormalities, progressive alopecia, pili torti, and partial cutaneous syndactyly; patient keratinocytes showed markedly reduced nectin-4 and nearly abolished nectin-1 binding. | Small discovery cohort; clinical frequencies cannot establish population prevalence. | [10.1016/j.ajhg.2010.07.003](https://doi.org/10.1016/j.ajhg.2010.07.003) (brancati2010mutationsinpvrl4 pages 1-2, brancati2010mutationsinpvrl4 pages 2-4, brancati2010mutationsinpvrl4 pages 4-5) |
| Fortugno et al. (2014); 1 consanguineous family, 3 affected siblings | Homozygous c.724G>A, p.Val242Met | Progressive alopecia, hypoplastic/widely spaced teeth, variable finger and toe syndactyly; cellular studies showed reduced nectin-4, altered nectin-1 clustering, Rac1-pathway disturbance, and delayed adherens-junction assembly. | Functional assays modeled junction kinetics in cultured cells; they do not fully reproduce embryonic digit or follicle development. | [10.1038/jid.2014.119](https://doi.org/10.1038/jid.2014.119) (fortugno2014nectin4mutationscausing pages 1-2, fortugno2014nectin4mutationscausing pages 5-7, fortugno2014nectin4mutationscausing pages 7-7) |
| Rotunno et al. (2021); 1 affected child | Homozygous c.1150delC, p.Gln384ArgfsTer7; both healthy parents heterozygous | Minimal toe-only 2–3 syndactyly, brittle hypotrichotic hair, sparse brows/lashes, conical widely spaced teeth, enamel defects, hypodontia, toenail dystrophy, and mild palmoplantar keratoderma; ACMG-classified pathogenic. | Single case; proposed milder effect of a cytoplasmic-tail truncation is a preliminary genotype–phenotype hypothesis, not an established correlation. | [10.3390/genes12050748](https://doi.org/10.3390/genes12050748) (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 8-9, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2) |
| Hajra et al. (2023); pedigree with 15 affected, 3 affected members directly sequenced | Homozygous c.163C>T, p.Arg55Ter; heterozygous in an unaffected relative and absent from 50 ethnically matched controls | Sparse scalp/facial hair, absent body hair, enamel hypoplasia, hypoplastic discolored nails, palmoplantar keratoderma, extensive cutaneous syndactyly, negligible sweating, and heat intolerance. | Predicted loss of function was supported computationally, but the authors reported that gene-expression/functional studies were absent. | [10.1016/j.abd.2022.07.009](https://doi.org/10.1016/j.abd.2022.07.009) (hajra2023anovelhomozygous pages 1-2, hajra2023anovelhomozygous pages 2-5, hajra2023anovelhomozygous pages 5-7) |
| Ali et al. (2023); 1 consanguineous family, 4 affected | Homozygous NM_030916:c.181C>T, p.Gln61Ter; segregated with disease and absent from 50 in-house exomes | Core hair, dental, nail, palmoplantar, and bilateral finger/toe syndactyly findings; upper-lip cleft in one affected member broadened the reported phenotype. | No direct functional assay; the single cleft observation may be coincidental or modified by other genetic factors. | [10.1155/2023/9999660](https://doi.org/10.1155/2023/9999660) (ali2023arecurrentnonsense pages 1-2, ali2023arecurrentnonsense pages 2-3) |
| Caroppo et al. (2023); 1 affected child | Homozygous c.1117C>T, p.Arg373Ter; reported as a “missense” variant, although p.Arg373Ter is a stop-gain; parents not tested | Sparse brittle hair, conical teeth, nail dystrophy, palmoplantar hyperkeratosis, xerosis, heat intolerance, slightly reduced sweating, toe 2–3 and minimal finger 3–4 syndactyly. | Segregation was not tested; the nomenclature/class description is internally inconsistent, and no functional assay was reported. | [10.4103/idoj.idoj_160_22](https://doi.org/10.4103/idoj.idoj_160_22) (caroppo2023anovelpathogenic pages 1-2, caroppo2023anovelpathogenic pages 2-2) |
| Assab et al. (2025); 2 families, 6 affected | Five affected members homozygous c.680A>G, p.His227Arg; one compound heterozygote for c.680A>G and c.79+1G>A. The latter is a canonical +1 splice-site variant despite being called “missense” in the article. | Infantile/childhood brittle or sparse hair, pili torti, progressive alopecia, peg/conical teeth, and predominantly toe syndactyly; no examined patient reported abnormal sweating. | No functional validation of either novel variant; reported molecular classification of c.79+1G>A is inconsistent with its splice-donor position. | IMAJ 2025;27:353–357; no DOI reported in the retrieved article (assab2025novelnectin4mutationsb pages 1-3, assab2025novelnectin4mutationsb pages 3-4, assab2025novelnectin4mutationsb pages 4-5) |
| Aburajab et al. (2026); 1 clinically diagnosed child | Not sequenced; NECTIN4 testing was offered but declined | Phenotype-supported diagnosis with affected sibling and consanguinity; topical minoxidil 2% twice daily plus tretinoin 0.025% nightly improved hair density/thickness by 3 months, partial relapse followed tretinoin withdrawal, and improvement was sustained after reintroduction over 2 years. | Phenotype-only diagnosis and uncontrolled single-patient, off-label treatment observation; neither molecular confirmation nor generalizable efficacy evidence. | [10.1002/ccr3.72839](https://doi.org/10.1002/ccr3.72839) (aburajab2026two‐yearfollow‐upof pages 1-2, aburajab2026two‐yearfollow‐upof pages 4-5) |


*Table: Study-level matrix of reported NECTIN4-associated EDSS1 cohorts, exact variant nomenclature, distinguishing findings, and major evidentiary limitations. The final row is clinically suspected but genetically unconfirmed and is therefore separated by its stated limitation.*

**Two nomenclature corrections matter for database entry.** A 2023 report calls **c.1117C>T, p.Arg373Ter** “missense,” despite its protein notation describing a **stop-gain**; its parents were not tested. A 2025 report calls **c.79+1G>A** “missense,” although the +1 intronic position is a **splice-donor-site** change; splice consequences were not experimentally shown. Moreover, the 2025 article’s abstract says five patients were homozygous for p.His227Arg, while its individual genotype paragraph explicitly names four homozygotes and one compound heterozygote without assigning the sixth individual there; retain the published aggregate cautiously. A recurrent **c.181C>T, p.Gln61Ter** is described in a later Kashmiri family, so the 2021 statement that all then-known variants were private is no longer a general rule. The 2023 Pakistani **p.Arg55Ter** allele was absent from the authors’ ExAC/1000 Genomes searches and from **50** ethnically matched controls; the 2023 **p.Arg373Ter** allele was described as absent from gnomAD. These are **reported absence observations**, not a verified numerical current gnomAD frequency. (caroppo2023anovelpathogenic pages 1-2, assab2025novelnectin4mutationsb pages 1-3, assab2025novelnectin4mutationsb pages 3-4, ali2023arecurrentnonsense pages 1-2, hajra2023anovelhomozygous pages 2-5)

There is **no proven EDSS1-specific severity modifier**, pathogenic epigenetic alteration or recurrent chromosomal rearrangement in these studies. A cardiac defect in one case should not be generalized to a characteristic NECTIN4 manifestation. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 8-9)

## 5. Environmental information

No toxin, radiation, pollutant, medication, diet, smoking behavior, occupation, bacterial/fungal/viral infection or lifestyle exposure has been shown to initiate inherited EDSS1. Environmental conditions can modify *experienced symptoms*—for example, heat in a person with hypohidrosis—but this is not evidence for an environmental cause of the congenital condition. Nectin-4 can participate in viral entry in other research contexts; that fact must not be misrepresented as an infectious cause of EDSS1. (brancati2010mutationsinpvrl4 pages 1-2, hajra2023anovelhomozygous pages 2-5, brancati2010mutationsinpvrl4 pages 4-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain, with evidence boundaries:**

1. **Biallelic germline NECTIN4 variation leads to** absent, reduced or dysfunctional nectin-4; exon 4 skipping and diminished expression were demonstrated for the original alleles, while several later truncations are predicted rather than functionally tested. (brancati2010mutationsinpvrl4 pages 2-4, hajra2023anovelhomozygous pages 2-5)
2. **Defective nectin-4 leads to** impaired nectin-1/nectin-4 contact-dependent binding and nectin–afadin organization at epithelial cell junctions; binding loss was measured directly in patient keratinocytes. (brancati2010mutationsinpvrl4 pages 1-2, brancati2010mutationsinpvrl4 pages 2-4)
3. **Impaired nectin-dependent junction organization leads to** disturbed cadherin–catenin localization, F-actin organization and Rac1-dependent early adherens-junction formation. The first two alterations were observed in patient hair follicles; delayed aggregation and E-cadherin recruitment were studied in cells. Junctions can eventually assemble, so this is a **kinetic defect**, not a demonstrated universal absence of epithelial junctions. (brancati2010mutationsinpvrl4 pages 4-5, fortugno2014nectin4mutationscausing pages 1-2, fortugno2014nectin4mutationscausing pages 5-7)
4. **Hair/skin branch:** abnormal junction organization in developing or differentiating follicular and epidermal epithelia **leads to** impaired appendage morphology, consistent with brittle hair, hypotrichosis and variable skin/nail findings; linking each patient phenotype to a specific cellular step remains **inferred**. (brancati2010mutationsinpvrl4 pages 4-5, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)
5. **Digit branch:** impaired epithelial adhesion during embryonic digit separation **is inferred to lead to** persistent cutaneous webbing and syndactyly. Mouse *Pvrl4* expression in separating interdigital tissue supports timing and location, but the available human studies do **not** directly prove a particular apoptosis defect in EDSS1 digits. (brancati2010mutationsinpvrl4 pages 4-5, caroppo2023anovelpathogenic pages 1-2)
6. **Dental branch:** impaired adhesion during ectodermal organogenesis **is inferred to lead to** altered dental shape, spacing and enamel formation; a fully demonstrated NECTIN4-specific tooth-development cascade is not available. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

**Upstream versus downstream evidence.** Nectin-4 is a calcium-independent adhesion receptor, not a proven primary Wnt, MAPK, mTOR or PI3K–AKT defect in EDSS1. Its extracellular region mediates cell contacts; its intracellular tail links through afadin to actin. E-cadherin/catenins and Rac1 are relevant downstream junctional effectors. The 2021 authors proposed that a cytoplasmic-tail frameshift disrupting afadin interaction explains mild toe-only disease, but this is a **single-case hypothesis**, not an established genotype–phenotype law. The transcriptional evidence that IRF6 depletion lowers *Pvrl4* in keratinocytes describes upstream normal epidermal regulation; it does not demonstrate IRF6 mutations as a cause of this specific syndrome. (brancati2010mutationsinpvrl4 pages 4-5, fortugno2014nectin4mutationscausing pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 8-9, mollo2015p63dependentandindependent pages 1-5)

**Cell types and annotation candidates:** epidermal keratinocytes; suprabasal keratinocytes; hair-bulb, matrix and inner/outer-root-sheath epithelial cells; developing interdigital epithelial cells; and, more tentatively, embryonic periderm cells. Candidate GO processes are cell–cell adhesion, adherens-junction organization, actin-cytoskeleton organization, Rac protein signal transduction, epidermis development and hair-follicle development. These are descriptive candidates; **CL and GO accession numbers have not been verified**. Patient-cell assays and mouse expression studies support the first cell populations, whereas periderm participation in human EDSS1 remains an extrapolation. No disease-specific metabolomics, lipidomics, single-cell or spatial transcriptomic atlas, multi-omics signature, epigenomic biomarker, or NECTIN4-EDSS1 CRISPR-screen result was established. (brancati2010mutationsinpvrl4 pages 2-4, brancati2010mutationsinpvrl4 pages 4-5, akankshya2023theroleof pages 1-6)

## 7. Anatomical structures affected

**Primary sites:** scalp and other hair follicles; epidermis and palms/soles; nail units; teeth and enamel; and interdigital skin of hands and feet. Original staining located nectin-4 at suprabasal epidermal cell contacts and hair-shaft cortex, inner root sheath and outer-root-sheath layers; the patient’s hair follicle showed localized afadin/cadherin–catenin and F-actin disruption. The implicated **subcellular** sites are the epithelial plasma-membrane adherens junction and associated cortical actin cytoskeleton, not a demonstrated mitochondrial or lysosomal lesion. Toe/finger syndactyly is commonly bilateral but can be minimal, toe-only or asymmetric. Suggested anatomical labels for later UBERON lookup are epidermis, hair follicle, tooth, nail, palm, sole, finger, toe and interdigital skin; no UBERON numerical accession was verified. Dental and digit problems are primary developmental findings; sweating/heat intolerance, when present, are functional consequences. (brancati2010mutationsinpvrl4 pages 4-5, brancati2010mutationsinpvrl4 pages 1-2, assab2025novelnectin4mutationsb pages 1-3, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

## 8. Temporal development

The syndrome begins during development: syndactyly is **congenital**, hair differences can be evident in infancy, and dental manifestations become assessable with tooth eruption. The anatomical webbing usually persists; hair loss may progress from sparse fragile hair to alopecia in the second decade or adulthood, although another family described congenital, nonprogressive changes. There is no established formal stage system, predictable progression rate, spontaneous remission pattern or disease-wide critical treatment window. Childhood offers practical opportunities for dental evaluation, assessment of hand function and management of heat intolerance when relevant. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, assab2025novelnectin4mutationsb pages 1-3, hajra2023anovelhomozygous pages 5-7)

## 9. Inheritance and population

Inheritance is **autosomal recessive**: original affected Algerian siblings inherited a homozygous allele from carrier parents; Italian siblings carried one variant from each parent. In 2021, investigators reported **seven consanguineous families** among the families they reviewed. A 2023 Pakistani pedigree described **15 affected relatives**, with **three affected people directly sequenced** for c.163C>T; a separate 2023 Kashmiri family described **four** affected members; the 2025 Palestinian-origin series described **six** affected people in **two** families. These figures describe **ascertained pedigrees**, not independent incidence, prevalence, carrier frequency or population rates. (brancati2010mutationsinpvrl4 pages 2-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, hajra2023anovelhomozygous pages 1-2, hajra2023anovelhomozygous pages 2-5, ali2023arecurrentnonsense pages 2-3, assab2025novelnectin4mutationsb pages 1-3)

There is no validated EDSS1 prevalence per 100,000, annual incidence, founder allele frequency, sex ratio, penetrance percentage, geographic-risk estimate, anticipation pattern or germline-mosaicism rate. Families have been described in Europe, North Africa, South Asia and the Middle East; their locations do **not** establish ethnic restriction or endemicity. The approximately **7/10,000 births** figure sometimes cited in these articles pertains to **ectodermal dysplasias collectively**, **not EDSS1**, and must not be entered as EDSS1 prevalence. Variable expressivity is supported by toe-only versus extensive syndactyly and variable sweating. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, hajra2023anovelhomozygous pages 1-2, assab2025novelnectin4mutationsb pages 1-3, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

## 10. Diagnosis

**Clinical recognition:** examine scalp and shaft morphology, eyebrows/lashes, teeth and enamel, nails, palmoplantar skin and *carefully inspect toes as well as fingers* for subtle cutaneous webbing. Assess sweating/heat tolerance because normal sweating does not exclude EDSS1. Tooth radiography can clarify hypodontia; hair microscopy or trichoscopy can show pili torti. Neither is a substitute for molecular confirmation. A palmar biopsy showing absent sweat glands was reported in one family with heat intolerance, not established as a required diagnostic test. No characteristic routine blood-chemistry biomarker, electrophysiologic test or organ imaging signature has been validated. (brancati2010mutationsinpvrl4 pages 1-2, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8, caroppo2023anovelpathogenic pages 1-2, assab2025novelnectin4mutationsb pages 1-3)

**Molecular confirmation:** identify two plausibly pathogenic germline NECTIN4 alleles with appropriate transcript-level interpretation, assess exon–intron boundaries and relevant copy-number variation if sequencing is unrevealing, and test relatives to establish phase and segregation. For a characteristic family, NECTIN4 sequencing is a reasonable targeted first approach; a broad ectodermal-dysplasia/limb-malformation panel or **whole-exome sequencing** is appropriate for atypical or genetically unresolved presentations. Both targeted sequencing and exome/panel approaches have yielded molecular diagnoses in the published studies. **Whole-genome sequencing** may help investigate unresolved noncoding or structural variation but has no established EDSS1-specific diagnostic yield. Chromosomal microarray can evaluate an alternative syndromic diagnosis if indicated; routine karyotype, FISH, mitochondrial-DNA, repeat-expansion, RNA/proteomic, metabolomic, epigenomic or liquid-biopsy testing has no demonstrated EDSS1-specific role. Classify each finding using current ACMG/AMP criteria; a matching phenotype alone is insufficient to label a new variant pathogenic. (hajra2023anovelhomozygous pages 1-2, brancati2010mutationsinpvrl4 pages 2-4, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2, ali2023arecurrentnonsense pages 1-2, assab2025novelnectin4mutationsb pages 1-3)

**Differential diagnosis:** NECTIN1-related cleft lip/palate–ectodermal dysplasia can overlap in hair, tooth and digit findings, but clefting is much more characteristic of that condition; a single EDSS1 family reported an upper-lip cleft. Other ectodermal dysplasias, p63-associated syndromes and disorders with predominantly bony/complex syndactyly require phenotype-guided assessment. The 2026 treatment report illustrates a **clinically suspected** diagnosis where genetic testing was offered and declined; it must not be treated as a genotype-confirmed NECTIN4 case. No EDSS1-specific standardized diagnostic scoring rule or universal newborn screening program was established. (brancati2010mutationsinpvrl4 pages 1-2, ali2023arecurrentnonsense pages 1-2, aburajab2026two‐yearfollow‐upof pages 1-2)

## 11. Outcome and prognosis

The available publications report children and adults, including a **58-year-old** woman in 2025, but do not provide disease-specific survival, life expectancy, mortality, hospitalization, validated disability endpoints or prognostic biomarkers. Persistent digit webbing, dental abnormalities, progressive alopecia in some families, and occasional heat intolerance are the documented longer-term concerns. The presence of one atrial septal defect or one upper-lip cleft does not establish their prognostic frequency or causation. No EDSS1-specific EQ-5D, SF-36 or PROMIS outcome was found. (assab2025novelnectin4mutationsb pages 1-3, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5, ali2023arecurrentnonsense pages 2-3)

## 12. Treatment and current applications

**Current practice is phenotype-directed; no established therapy corrects the inherited junction defect.** Dental assessment, restoration or prosthetic management may address abnormal or missing teeth; one reported adult received dental implants. Hand/foot specialist assessment can determine whether digit separation is warranted for function; an originally described adult had prior corrective finger surgery. Emollients, urea and other keratolytics were used for xerosis and palmoplantar keratosis in a 2023 case. Heat-management advice is sensible when sweating is impaired. Occupational therapy or psychosocial support can be individualized, but EDSS1-specific trials of these interventions are unavailable. Corresponding **NCIT candidate intervention labels** for later lookup are dental prosthesis/implant, syndactyly release, emollient therapy, keratolytic therapy and occupational therapy; exact NCIT identifiers were not verified. (assab2025novelnectin4mutationsb pages 1-3, brancati2010mutationsinpvrl4 pages 1-2, caroppo2023anovelpathogenic pages 1-2, hajra2023anovelhomozygous pages 2-5)

**Emerging but very low-certainty treatment evidence:** a **June 2026** single-child report used **2% topical minoxidil twice daily plus 0.025% topical tretinoin nightly** for hypotrichosis, reported denser/thicker hair after **three months**, partial relapse when tretinoin stopped, and improvement after restarting over **two years**, without reported adverse effects. This was **off-label**, uncontrolled and **not molecularly confirmed**, so it establishes neither a response rate nor standard therapy. The proposed mechanisms of minoxidil and tretinoin are pharmacologic rationales, not demonstrated rescue of NECTIN4 adhesion. Suggested NCIT intervention labels for later verification are topical minoxidil therapy and topical tretinoin therapy; exact NCIT and CHEBI identifiers remain unverified. (aburajab2026two‐yearfollow‐upof pages 1-2, aburajab2026two‐yearfollow‐upof pages 4-5)

No EDSS1-specific approved drug, pharmacogenomic prescribing rule, gene replacement/editing, RNA therapy, stem-cell therapy, immunotherapy, or disease-targeted trial with an NCT identifier was found in the retrieved clinical-trial searches. **Enfortumab vedotin targets nectin-4 in cancer; it is not an EDSS1 treatment** and should not be transferred into this disease’s treatment field. (aburajab2026two‐yearfollow‐upof pages 1-2, fortugno2014nectin4mutationscausing pages 5-7)

## 13. Prevention

**Primary prevention** by changing diet, exposure, vaccination or behavior is not applicable to the underlying germline genotype. Genetic counseling, identification of both familial alleles and carrier testing enable informed reproductive choices; once a familial genotype is established, prenatal or preimplantation testing may be discussed through appropriate clinical services. For two confirmed heterozygous carrier parents, the standard autosomal-recessive Mendelian risk is **25% affected per pregnancy**, subject to correct variant interpretation and parentage/phase. **Secondary prevention** is early recognition and molecular diagnosis, including cascade assessment of relatives; **tertiary prevention** is timely dental, skin, digit-function and heat-tolerance care. No EDSS1-targeted vaccine, population screening program, environmental-control program or prophylactic medicine was identified. (brancati2010mutationsinpvrl4 pages 2-4, hajra2023anovelhomozygous pages 1-2, hajra2023anovelhomozygous pages 2-5, rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2)

## 14. Other species and naturally occurring disease

The demonstrated human disease concerns **Homo sapiens**. Orthologous murine *Pvrl4/Nectin4* was detected in mouse follicular structures and separating embryonic digits, supporting conservation of expression. These experiments do **not** establish a naturally occurring NECTIN4-EDSS1-like disorder in a particular animal species or breed. No verified veterinary case, VBO breed, NCBI Taxon numerical identifier, ortholog NCBI Gene numerical identifier or zoonotic transmission applies on the available evidence. The condition is inherited, not transmissible between species. (brancati2010mutationsinpvrl4 pages 1-2, brancati2010mutationsinpvrl4 pages 4-5)

## 15. Models and research uses

**Patient-derived models:** cultured keratinocytes from affected individuals revealed diminished surface nectin-4, nearly abolished nectin-1 binding, abnormal junctional organization and altered actin distribution. **Engineered in-vitro models:** epithelial-cell expression of wild-type and mutant nectin-4, aggregation assays and calcium-switch assays tested the kinetics of E-cadherin recruitment and Rac1-related adhesion. These systems directly interrogate molecular function but do not recreate a developing human hand, tooth or complete hair follicle. (brancati2010mutationsinpvrl4 pages 2-4, brancati2010mutationsinpvrl4 pages 4-5, fortugno2014nectin4mutationscausing pages 1-2, fortugno2014nectin4mutationscausing pages 7-7)

**Mouse models:** *Pvrl4* expression mapping places the gene in interdigital tissue at approximately embryonic day **E15.5**, with limb expression rising after **E14.5** and peaking around **E16.5**. Experimental simultaneous epithelial knockdown of *Nectin1* and *Nectin4* causes palatal defects and, in a **2023 undergraduate thesis**, loss of embryonic backskin periderm; single-knockdown effects are milder in the reported palatal experiments. Such models test adhesion redundancy and epithelial fusion, but are **not a validated faithful knock-in model of a specified human NECTIN4 EDSS1 allele** and their cleft-palate outcome should not be assigned as a typical EDSS1 phenotype. The thesis is preliminary research, not equivalent to a peer-reviewed patient study. No confirmed EDSS1-specific zebrafish, rat, fly, worm, organoid or iPSC disease model was established in the retrieved evidence. Relevant resource names for future model verification include MGI and IMPC, but no strain or allele accession was verified here. (brancati2010mutationsinpvrl4 pages 4-5, akankshya2023theroleof pages 1-6, akankshya2023theroleof pages 6-11, lough2020disruptionofthe pages 3-5)

### Primary-source abstract excerpts and source links

* **Brancati et al., 13 August 2010**, *American Journal of Human Genetics*. “In patient keratinocytes, mutated nectin-4 lost its capability to bind nectin-1.” DOI: https://doi.org/10.1016/j.ajhg.2010.07.003. Open Targets associates this foundational publication with **PMID 20691405**. (brancati2010mutationsinpvrl4 pages 1-2, OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4)
* **Rotunno et al., 17 May 2021**, *Genes*. “Our case ... expands the phenotypic and molecular spectrum of EDSS1.” DOI: https://doi.org/10.3390/genes12050748. Open Targets lists **PMID 34067522** among supporting literature. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2, OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4)
* **Hajra et al., online 12 May 2023**, *Anais Brasileiros de Dermatologia*. “Gene expression studies are absent that would have strengthened the findings of computational analysis.” DOI: https://doi.org/10.1016/j.abd.2022.07.009. (hajra2023anovelhomozygous pages 1-2)
* **Ali et al., 4 October 2023**, *Genetics Research*. “The variant segregated perfectly with the disorder within the family.” DOI: https://doi.org/10.1155/2023/9999660. Open Targets includes **PMID 37829154** in the supporting literature array. (ali2023arecurrentnonsense pages 1-2, OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4)
* **Assab et al., June 2025**, *Israel Medical Association Journal* **27:353–357**. “Six patients from two unrelated families were diagnosed with EDSS.” The retrieved article did not provide a DOI or PMID. (assab2025novelnectin4mutationsb pages 1-3)
* **Aburajab et al., June 2026**, *Clinical Case Reports*. “Genetic testing was offered but declined.” DOI: https://doi.org/10.1002/ccr3.72839. This excerpt pertains to a clinically suspected, **not genetically proven**, case. (aburajab2026two‐yearfollow‐upof pages 1-2)

**Citation qualification:** the PMID numbers above are literature identifiers supplied by Open Targets and correlated with the named primary reports; the retrieved full-text pages themselves did not print those PubMed IDs. DOI links and the accompanying source citations remain the directly checked bibliographic anchors. (OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4)

References

1. (brancati2010mutationsinpvrl4 pages 1-2): Francesco Brancati, Paola Fortugno, Irene Bottillo, Marc Lopez, Emmanuelle Josselin, Omar Boudghene-Stambouli, Emanuele Agolini, Laura Bernardini, Emanuele Bellacchio, Miriam Iannicelli, Alfredo Rossi, Amina Dib-Lachachi, Liborio Stuppia, Giandomenico Palka, Stefan Mundlos, Sigmar Stricker, Uwe Kornak, Giovanna Zambruno, and Bruno Dallapiccola. Mutations in pvrl4, encoding cell adhesion molecule nectin-4, cause ectodermal dysplasia-syndactyly syndrome. American journal of human genetics, 87 2:265-73, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.003, doi:10.1016/j.ajhg.2010.07.003. This article has 153 citations and is from a highest quality peer-reviewed journal.

2. (brancati2010mutationsinpvrl4 pages 2-4): Francesco Brancati, Paola Fortugno, Irene Bottillo, Marc Lopez, Emmanuelle Josselin, Omar Boudghene-Stambouli, Emanuele Agolini, Laura Bernardini, Emanuele Bellacchio, Miriam Iannicelli, Alfredo Rossi, Amina Dib-Lachachi, Liborio Stuppia, Giandomenico Palka, Stefan Mundlos, Sigmar Stricker, Uwe Kornak, Giovanna Zambruno, and Bruno Dallapiccola. Mutations in pvrl4, encoding cell adhesion molecule nectin-4, cause ectodermal dysplasia-syndactyly syndrome. American journal of human genetics, 87 2:265-73, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.003, doi:10.1016/j.ajhg.2010.07.003. This article has 153 citations and is from a highest quality peer-reviewed journal.

3. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 1-2): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

4. (OpenTargets Search: ectodermal dysplasia-syndactyly syndrome 1-NECTIN4): Open Targets Query (ectodermal dysplasia-syndactyly syndrome 1-NECTIN4, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

5. (hajra2023anovelhomozygous pages 1-2): Bibi Hajra, Abdullah, Nousheen Bibi, Fibhaa Syed, Asmat Ullah, Wasim Ahmad, and Umm-e-Kalsoom. A novel homozygous nonsense mutation in nectin4 gene in a pakistani family with ectodermal dysplasia syndactyly syndrome 1. Sep 2023. URL: https://doi.org/10.1016/j.abd.2022.07.009, doi:10.1016/j.abd.2022.07.009. This article has 5 citations and is from a peer-reviewed journal.

6. (mollo2015p63dependentandindependent pages 1-5): Maria Rosaria Mollo, Dario Antonini, Karen Mitchell, Paola Fortugno, Antonio Costanzo, Jill Dixon, Francesco Brancati, and Caterina Missero. P63-dependent and independent mechanisms of nectin-1 and nectin-4 regulation in the epidermis. Experimental Dermatology, 24:114-119, Jan 2015. URL: https://doi.org/10.1111/exd.12593, doi:10.1111/exd.12593. This article has 50 citations and is from a domain leading peer-reviewed journal.

7. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 5-8): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

8. (hajra2023anovelhomozygous pages 2-5): Bibi Hajra, Abdullah, Nousheen Bibi, Fibhaa Syed, Asmat Ullah, Wasim Ahmad, and Umm-e-Kalsoom. A novel homozygous nonsense mutation in nectin4 gene in a pakistani family with ectodermal dysplasia syndactyly syndrome 1. Sep 2023. URL: https://doi.org/10.1016/j.abd.2022.07.009, doi:10.1016/j.abd.2022.07.009. This article has 5 citations and is from a peer-reviewed journal.

9. (rotunno2021ectodermaldysplasiasyndactylysyndrome media 30f8e5dc): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

10. (rotunno2021ectodermaldysplasiasyndactylysyndrome media cec3b57f): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

11. (assab2025novelnectin4mutationsb pages 1-3): DA Assab. Novel nectin4 mutations in ectodermal dysplasia syndactyly syndrome in two families. Unknown journal, 2025.

12. (hajra2023anovelhomozygous pages 5-7): Bibi Hajra, Abdullah, Nousheen Bibi, Fibhaa Syed, Asmat Ullah, Wasim Ahmad, and Umm-e-Kalsoom. A novel homozygous nonsense mutation in nectin4 gene in a pakistani family with ectodermal dysplasia syndactyly syndrome 1. Sep 2023. URL: https://doi.org/10.1016/j.abd.2022.07.009, doi:10.1016/j.abd.2022.07.009. This article has 5 citations and is from a peer-reviewed journal.

13. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 2-5): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

14. (caroppo2023anovelpathogenic pages 1-2): Francesca Caroppo, Laura Fagotto, and AnnaBelloni Fortina. A novel pathogenic variant of nectin4 gene in a child with ectodermal dysplasia-syndactyly syndrome. Jan 2023. URL: https://doi.org/10.4103/idoj.idoj\_160\_22, doi:10.4103/idoj.idoj\_160\_22. This article has 2 citations.

15. (ali2023arecurrentnonsense pages 2-3): Ghazanfar Ali, Sadia Sadia, Syeda Ain-ul- Batool, Zahid Azeem, Naheed Bashir Awan, Syed Akif Raza Kazmi, Zia- Ur- Rehman, Zeeshan Anjum, Fazal- Ur- Rehman, Abdul Wali, Kafaitullah Khan, Nasib Zaman, Muhammad Ayub, Muhammad Sajid, and Noor Hassan. A recurrent nonsense mutation in nectin4 underlying ectodermal dysplasia-syndactyly syndrome with a novel phenotype in a consanguineous kashmiri family. Genetics Research, 2023:1-8, Oct 2023. URL: https://doi.org/10.1155/2023/9999660, doi:10.1155/2023/9999660. This article has 2 citations and is from a peer-reviewed journal.

16. (ali2023arecurrentnonsense pages 1-2): Ghazanfar Ali, Sadia Sadia, Syeda Ain-ul- Batool, Zahid Azeem, Naheed Bashir Awan, Syed Akif Raza Kazmi, Zia- Ur- Rehman, Zeeshan Anjum, Fazal- Ur- Rehman, Abdul Wali, Kafaitullah Khan, Nasib Zaman, Muhammad Ayub, Muhammad Sajid, and Noor Hassan. A recurrent nonsense mutation in nectin4 underlying ectodermal dysplasia-syndactyly syndrome with a novel phenotype in a consanguineous kashmiri family. Genetics Research, 2023:1-8, Oct 2023. URL: https://doi.org/10.1155/2023/9999660, doi:10.1155/2023/9999660. This article has 2 citations and is from a peer-reviewed journal.

17. (caroppo2023anovelpathogenic pages 2-2): Francesca Caroppo, Laura Fagotto, and AnnaBelloni Fortina. A novel pathogenic variant of nectin4 gene in a child with ectodermal dysplasia-syndactyly syndrome. Jan 2023. URL: https://doi.org/10.4103/idoj.idoj\_160\_22, doi:10.4103/idoj.idoj\_160\_22. This article has 2 citations.

18. (rotunno2021ectodermaldysplasiasyndactylysyndrome pages 8-9): Roberta Rotunno, Andrea Diociaiuti, Maria Lisa Dentici, Martina Rinelli, Michele Callea, Chiara Retrosi, Giovanna Zambruno, Emanuele Bellacchio, and May El Hachem. Ectodermal dysplasia-syndactyly syndrome with toe-only minimal syndactyly due to a novel mutation in nectin4: a case report and literature review. Genes, 12:748, May 2021. URL: https://doi.org/10.3390/genes12050748, doi:10.3390/genes12050748. This article has 9 citations.

19. (assab2025novelnectin4mutationsb pages 3-4): DA Assab. Novel nectin4 mutations in ectodermal dysplasia syndactyly syndrome in two families. Unknown journal, 2025.

20. (brancati2010mutationsinpvrl4 pages 4-5): Francesco Brancati, Paola Fortugno, Irene Bottillo, Marc Lopez, Emmanuelle Josselin, Omar Boudghene-Stambouli, Emanuele Agolini, Laura Bernardini, Emanuele Bellacchio, Miriam Iannicelli, Alfredo Rossi, Amina Dib-Lachachi, Liborio Stuppia, Giandomenico Palka, Stefan Mundlos, Sigmar Stricker, Uwe Kornak, Giovanna Zambruno, and Bruno Dallapiccola. Mutations in pvrl4, encoding cell adhesion molecule nectin-4, cause ectodermal dysplasia-syndactyly syndrome. American journal of human genetics, 87 2:265-73, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.003, doi:10.1016/j.ajhg.2010.07.003. This article has 153 citations and is from a highest quality peer-reviewed journal.

21. (fortugno2014nectin4mutationscausing pages 1-2): Paola Fortugno, Emmanuelle Josselin, Konstantinos Tsiakas, Emanuele Agolini, Gianluca Cestra, Massimo Teson, René Santer, Daniele Castiglia, Giuseppe Novelli, Bruno Dallapiccola, Ingo Kurth, Marc Lopez, Giovanna Zambruno, and Francesco Brancati. Nectin-4 mutations causing ectodermal dysplasia with syndactyly perturb the rac1 pathway and the kinetics of adherens junction formation. The Journal of investigative dermatology, 134 8:2146-2153, Aug 2014. URL: https://doi.org/10.1038/jid.2014.119, doi:10.1038/jid.2014.119. This article has 52 citations.

22. (fortugno2014nectin4mutationscausing pages 5-7): Paola Fortugno, Emmanuelle Josselin, Konstantinos Tsiakas, Emanuele Agolini, Gianluca Cestra, Massimo Teson, René Santer, Daniele Castiglia, Giuseppe Novelli, Bruno Dallapiccola, Ingo Kurth, Marc Lopez, Giovanna Zambruno, and Francesco Brancati. Nectin-4 mutations causing ectodermal dysplasia with syndactyly perturb the rac1 pathway and the kinetics of adherens junction formation. The Journal of investigative dermatology, 134 8:2146-2153, Aug 2014. URL: https://doi.org/10.1038/jid.2014.119, doi:10.1038/jid.2014.119. This article has 52 citations.

23. (fortugno2014nectin4mutationscausing pages 7-7): Paola Fortugno, Emmanuelle Josselin, Konstantinos Tsiakas, Emanuele Agolini, Gianluca Cestra, Massimo Teson, René Santer, Daniele Castiglia, Giuseppe Novelli, Bruno Dallapiccola, Ingo Kurth, Marc Lopez, Giovanna Zambruno, and Francesco Brancati. Nectin-4 mutations causing ectodermal dysplasia with syndactyly perturb the rac1 pathway and the kinetics of adherens junction formation. The Journal of investigative dermatology, 134 8:2146-2153, Aug 2014. URL: https://doi.org/10.1038/jid.2014.119, doi:10.1038/jid.2014.119. This article has 52 citations.

24. (assab2025novelnectin4mutationsb pages 4-5): DA Assab. Novel nectin4 mutations in ectodermal dysplasia syndactyly syndrome in two families. Unknown journal, 2025.

25. (aburajab2026two‐yearfollow‐upof pages 1-2): Bana O. Aburajab, Hamza M. A. Ghaith, Nada Ishti, and Muawia O. Aburajab. Two‐year follow‐up of ectodermal dysplasia‐syndactyly syndrome 1 in a palestinian child successfully treated with topical minoxidil and tretinoin: a case report. Clinical Case Reports, Jun 2026. URL: https://doi.org/10.1002/ccr3.72839, doi:10.1002/ccr3.72839. This article has 0 citations.

26. (aburajab2026two‐yearfollow‐upof pages 4-5): Bana O. Aburajab, Hamza M. A. Ghaith, Nada Ishti, and Muawia O. Aburajab. Two‐year follow‐up of ectodermal dysplasia‐syndactyly syndrome 1 in a palestinian child successfully treated with topical minoxidil and tretinoin: a case report. Clinical Case Reports, Jun 2026. URL: https://doi.org/10.1002/ccr3.72839, doi:10.1002/ccr3.72839. This article has 0 citations.

27. (akankshya2023theroleof pages 1-6): Akankshya Jena. The role of nectin receptors in periderm development. Text, 2023. URL: https://doi.org/10.17615/z6y1-ph53, doi:10.17615/z6y1-ph53. This article has 0 citations and is from a peer-reviewed journal.

28. (akankshya2023theroleof pages 6-11): Akankshya Jena. The role of nectin receptors in periderm development. Text, 2023. URL: https://doi.org/10.17615/z6y1-ph53, doi:10.17615/z6y1-ph53. This article has 0 citations and is from a peer-reviewed journal.

29. (lough2020disruptionofthe pages 3-5): Kendall J. Lough, Danielle C. Spitzer, Abby J. Bergman, Jessica J. Wu, Kevin M. Byrd, and Scott E. Williams. Disruption of the nectin-afadin complex recapitulates features of the human cleft lip/palate syndrome clped1. Development, Jan 2020. URL: https://doi.org/10.1242/dev.189241, doi:10.1242/dev.189241. This article has 31 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Ectodermal_Dysplasia-Syndactyly_Syndrome_1-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000035 The clinical and molecular features of patients with ectodermal dysplasia-syndactyly syndrome (EDSS1) due to NECTIN4 mutations are ](Ectodermal_Dysplasia-Syndactyly_Syndrome_1-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.