---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-11T19:54:37.459350'
end_time: '2026-12-11T20:05:14.789129'
duration_seconds: 637.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Atrichia With Papular Lesions
  mondo_id: MONDO:0008847
  category: Mendelian
  causal_genes: HR
  omim_id: OMIM:209500
  synonyms: papular atrichia
provider_config:
  trajectory_id: 9aafa66d-4233-4a5d-a990-6737d4aea179
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9aafa66d-4233-4a5d-a990-6737d4aea179
trajectory_id: 9aafa66d-4233-4a5d-a990-6737d4aea179
answer_status: successful
citation_count: 129
reference_validation:
  total_references: 24
  verified: 23
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.042
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - DOI:10.2340/00015555-0466
  quotes_not_checkable: 1
  relevance_assessed: 23
  on_topic: 3
  unresolved_references:
  - DOI:10.12300/j.issn.1674-5817.2023.055
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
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
  path: Atrichia_With_Papular_Lesions-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Atrichia_With_Papular_Lesions-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000045 Figure 2C shows the H3K9me1 demethylation
    activity of wild-type HR compared to patient-specific mutant HR found in APL patients
    (D1'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Atrichia With Papular Lesions
- **MONDO ID:** MONDO:0008847 (if available)
- **Causal gene(s):** HR
- **OMIM:** OMIM:209500
- **Synonyms:** papular atrichia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Atrichia With Papular Lesions** covering all of the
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

# Atrichia with papular lesions: disease-characteristics research report

**Atrichia with papular lesions (APL) is an autosomal-recessive disorder caused by biallelic pathogenic variants of *HR*, the gene encoding the hairless lysine demethylase and nuclear-receptor corepressor.** Its defining course is loss of neonatal hair without regrowth, followed by keratin-filled follicular cysts that appear as papules. This report concerns *HR*-related **MONDO:0008847 (atrichia with papular lesions); OMIM 209500**, not clinically similar alopecia caused by *VDR* variants or autoimmune alopecia universalis. The underlying evidence consists principally of published patients and families, biopsies, and laboratory or animal experiments—not a population registry or patient-level electronic health records. (OpenTargets Search: atrichia with papular lesions-HR, yip2008atrichiawithpapular pages 1-3, miller2001atrichiacausedby pages 1-3)

**Evidence and terminology note.** References below identify study design and provide DOI URLs; a PubMed identifier is not supplied where it could not be verified. The disease-level MONDO identifier above was verified. The available sources did not establish reliable identifiers *and labels* for the requested HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon or HGNC entries; consequently, no such CURIEs are invented. Descriptive concepts are supplied for subsequent ontology lookup. Likewise, no disease-specific Orphanet, ICD-10/11 or MeSH identifier was verified; a generic alopecia code should not be represented as an APL-specific code. (OpenTargets Search: atrichia with papular lesions-HR, yip2008atrichiawithpapular pages 1-3)

## 1. Disease information

Also called **papular atrichia** or **congenital atrichia with papular lesions**, APL is a Mendelian follicular disorder in which scalp and often body hair disappear permanently in infancy. Smooth, whitish or milia-like papules subsequently arise on the scalp, face and sometimes extremities. The clinical name alone is insufficient to establish an *HR* genotype: molecularly confirmed *VDR*-related vitamin-D-resistant rickets can be clinically and histologically indistinguishable. The disease-level entry should therefore retain the *HR* causal-gene requirement and separately record suspected, biopsy-supported and molecularly confirmed cases. Yip and colleagues' primary report expressly identifies “papular atrichia, OMIM 209500.” [Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Miller et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01438.x.] (yip2008atrichiawithpapular pages 1-3, yip2008atrichiawithpapular pages 3-4, miller2001atrichiacausedby pages 1-3)

## 2. Etiology, risk and protection

**Established cause:** disease-causing *HR* variants on both alleles, either homozygous or compound heterozygous. A family history or parental consanguinity increases the probability of observing a recessive genotype but is neither necessary nor sufficient: three unrelated-parent families had affected compound-heterozygous children. In two consanguineous Pakistani families, five affected individuals were homozygous for the reported *HR* deletion while parents were unaffected heterozygotes. [Paller et al., 2003, https://doi.org/10.1046/j.1523-1747.2003.12370.x; Ajmal et al., published online August 2020/volume 2021, https://doi.org/10.17582/journal.pjz/20190712080701.] (paller2003compoundheterozygousmutations pages 1-2, ajmal2021relationshipofa pages 1-2)

There is **no established causal toxin, dietary pattern, infection, occupational exposure, smoking association or lifestyle trigger**, and no demonstrated protective variant, modifier allele, protective diet or gene–environment interaction for this particular Mendelian condition in the examined studies. Its relationship to vitamin-D signaling reflects interaction of HR with the vitamin D receptor, **not evidence that nutritional vitamin-D deficiency causes *HR*-APL**. Likewise, the 2023 report of *HR* variants in autoimmune alopecia areata examined a *different disease* and must not be used to annotate APL risk. [Hsieh et al., 2010, https://doi.org/10.1002/jcb.22578; Ortiz-Ramírez et al., 2023, https://doi.org/10.3390/cimb45040194.] (hsieh2010analysisofhairless pages 1-2, ortizramirez2023hrgenevariants pages 1-2)

## 3. Phenotypes and impact

The table separates clinical findings from experimentally observed mechanisms; **none of its qualitative phenotype descriptors is a validated penetrance percentage**. Candidate HPO lookup concepts are *generalized atrichia/alopecia*, *scalp alopecia*, *absent or sparse eyebrows*, *absent or sparse eyelashes*, *absent axillary and pubic hair*, *follicular papules*, *follicular cysts* and *hypopigmented scalp streaks*. These are suggestions by label, not assigned HP codes. (yip2008atrichiawithpapular pages 3-4, panteleyev2001clinicalandmolecular pages 2-4)

| Phenotype or finding | Typical onset and course | Evidence type and key evidence | Frequency and evidence limits |
|---|---|---|---|
| Early, irreversible generalized atrichia | Hair may be normal or sparse at birth, is shed during the first weeks or months, and usually does not regrow; alopecia is generally complete within the first year. | Human clinical and genetic evidence: Yip et al. 2008, DOI: [10.2340/00015555-0466](https://doi.org/10.2340/00015555-0466); Panteleyev et al. 2001, DOI: [10.1046/j.0022-202x.2001.01618.x](https://doi.org/10.1046/j.0022-202x.2001.01618.x) (yip2008atrichiawithpapular pages 1-3, panteleyev2001clinicalandmolecular pages 1-2) | Defining phenotype, but no reliable percentage from a population-based or sufficiently large natural-history cohort. |
| Smooth whitish, milia-like or keratotic papules | Usually emerge during infancy or early childhood, often around age 2–3 years; involve the scalp, face, arms, elbows, thighs or knees. Number and distribution vary, and facial lesions may regress with age. | Human clinical evidence: Yip et al. 2008, DOI: [10.2340/00015555-0466](https://doi.org/10.2340/00015555-0466); Antakanavar et al. 2024, DOI: [10.25259/CSDM_143_2024](https://doi.org/10.25259/CSDM_143_2024) (yip2008atrichiawithpapular pages 3-4, antakanavar2024diffuselossof pages 1-2) | Defining but variably expressed; no valid percentage estimate. |
| Absent or sparse eyebrows and eyelashes; absent axillary, pubic and other body hair | Develops with generalized hair loss in infancy; eyelashes may be partly preserved in some patients. Secondary body hair usually fails to develop. | Human case-series evidence: Panteleyev et al. 2001, DOI: [10.1046/j.0022-202x.2001.01618.x](https://doi.org/10.1046/j.0022-202x.2001.01618.x); Yip et al. 2008, DOI: [10.2340/00015555-0466](https://doi.org/10.2340/00015555-0466) (panteleyev2001clinicalandmolecular pages 2-4, yip2008atrichiawithpapular pages 3-4) | Common diagnostic feature, but variable and not quantified reliably. |
| Whitish hypopigmented scalp streaks | Observed after scalp alopecia develops; persistence and natural history are poorly characterized. | Human clinical evidence: Panteleyev et al. 2001 first emphasized this sign; Yip et al. 2008 retained it as a minor criterion. DOI: [10.1046/j.0022-202x.2001.01618.x](https://doi.org/10.1046/j.0022-202x.2001.01618.x); [10.2340/00015555-0466](https://doi.org/10.2340/00015555-0466) (panteleyev2001clinicalandmolecular pages 2-4, yip2008atrichiawithpapular pages 3-4) | Minor, inconsistent feature; no valid frequency. |
| Ordinarily normal teeth, nails, sweating, growth and development | Remain normal throughout life in uncomplicated HR-related disease; abnormalities should prompt evaluation for ectodermal dysplasia, vitamin-D-resistant rickets or another diagnosis. | Human clinical evidence: Panteleyev et al. 2001 and Yip et al. 2008 diagnostic criteria (panteleyev2001clinicalandmolecular pages 2-4, yip2008atrichiawithpapular pages 3-4) | Typical negative phenotype rather than an absolute rule; no robust percentage. |
| Mature follicles absent and replaced by keratin- or cornified-material-filled cysts | Becomes evident after failed postnatal hair cycling; cysts at multiple dermal levels correspond clinically to papules. | Human biopsy evidence: Panteleyev et al. 2001 found absent mature follicles and cornified follicular remnants; Antakanavar et al. 2024 found stratified-squamous-lined dermal cysts containing keratin. DOI: [10.1046/j.0022-202x.2001.01618.x](https://doi.org/10.1046/j.0022-202x.2001.01618.x); [10.25259/CSDM_143_2024](https://doi.org/10.25259/CSDM_143_2024) (panteleyev2001clinicalandmolecular pages 2-4, antakanavar2024diffuselossof pages 1-2) | Characteristic diagnostic histology, but biopsy is not performed in every genetically confirmed patient. |
| Little or no inflammatory infiltrate on scalp biopsy | Present once follicular disruption and cyst formation are established; contrasts with active inflammatory alopecia areata, although chronic alopecia areata may also show little inflammation. | Human biopsy evidence: Panteleyev et al. 2001 and Antakanavar et al. 2024 reported no signs of inflammation. DOI: [10.1046/j.0022-202x.2001.01618.x](https://doi.org/10.1046/j.0022-202x.2001.01618.x); [10.25259/CSDM_143_2024](https://doi.org/10.25259/CSDM_143_2024) (panteleyev2001clinicalandmolecular pages 2-4, antakanavar2024diffuselossof pages 1-2) | Characteristic but not pathognomonic; no valid frequency. |
| Reduced Wnt/β-catenin signaling and altered epithelial fate | Detected near the onset of first-cycle hair loss in an Hr-mutant mouse; progenitor keratinocytes were redirected toward epidermal or sebaceous rather than hair-cell fates. | Model-organism evidence only: Zhu et al. 2017 found scalp β-catenin expression reduced to 0.32-fold relative to preserved chin or vibrissal skin in Hr-mutant mice, DOI: [10.1016/j.bbrc.2017.07.164](https://doi.org/10.1016/j.bbrc.2017.07.164) (zhu2017hairlesscontrolshair pages 1-2, zhu2017hairlesscontrolshair pages 2-3) | Mechanistic model finding, not a measured human clinical phenotype or frequency. |
| Loss of HR-mediated H3K9me1 and H3K9me2 demethylation | Constitutive molecular defect for functionally tested pathogenic HR variants; likely disrupts context-dependent transcription required for follicular homeostasis. | Functional human-protein and cell evidence: Liu et al. 2014 showed that wild-type HR demethylated H3K9me1 and H3K9me2, whereas APL-associated D1012N and V1056M markedly reduced activity, DOI: [10.1096/fj.13-237677](https://doi.org/10.1096/fj.13-237677) (liu2014hairlessisa pages 3-4, liu2014hairlessisa pages 4-6, liu2014hairlessisa media 479b00a3) | Demonstrated for selected missense variants; not established for every pathogenic allele and not a clinical frequency. |
| Rarity in clinical practice | Congenital presentation with a lifelong course. | Referral-cohort observation: Shetty et al. 2021 identified one APL case among 170 pediatric hair-loss referrals, DOI: [10.4103/ijt.ijt_56_19](https://doi.org/10.4103/ijt.ijt_56_19) (shetty2021hairlossin pages 4-6) | **1/170 (0.59%) in a selected dermatology referral cohort—not population prevalence, phenotype penetrance or incidence.** No defensible population prevalence or incidence is available. |


*Table: Evidence matrix summarizing the clinical, histopathological and experimentally supported molecular features of HR-related atrichia with papular lesions. Frequency statements are restricted to defensible observations and distinguish referral data from population prevalence.*

**Clinical course and variation.** Hair can be normal or sparse at birth, then shed over the first months; absent secondary hair persists. Papules vary in number and location and may sometimes regress on the face in older patients, although scalp hair does not return. One 2024 patient reported complete hair loss from two months and papules from age three; a 2008 family showed preserved eyelashes in one affected child and declining facial papules in another. Normal growth, nails, teeth and sweating are typical *supporting findings*, not absolute exclusion rules. [Antakanavar et al., published 24 September 2024, https://doi.org/10.25259/CSDM_143_2024; Yip et al., 2008, https://doi.org/10.2340/00015555-0466.] (antakanavar2024diffuselossof pages 1-2, yip2008atrichiawithpapular pages 1-3, yip2008atrichiawithpapular pages 3-4)

**Function and well-being.** Persistent conspicuous alopecia can create substantial cosmetic and psychosocial burdens and prompt ineffective treatment. Published APL case management includes psychological support, but APL-specific EQ-5D, SF-36, PROMIS scores and phenotype-by-phenotype quality-of-life estimates were not identified. Quantitative psychological estimates from *alopecia areata* must not be transferred to APL. [Alibrahim et al., May 2026, https://doi.org/10.1177/03000605261446471; Doolan et al., published 29 March 2023, https://doi.org/10.1093/bjd/ljad102.] (alibrahim2026atrichiawithpapular pages 1-3, doolan2023areviewof pages 1-2)

## 4. Genetic and molecular information

***HR* and pathogenic alleles.** The verified disease–target association identifies approved symbol *HR*, approved name “HR lysine demethylase and nuclear receptor corepressor,” and Ensembl ENSG00000168453. Open Targets also returned *HRURF* with **zero underlying association-evidence items**; its upstream open reading frame must not be substituted for biallelic *HR* coding-gene loss in APL. Sources variously describe the cytogenetic locus as 8p12 or 8p21.3; confirm the transcript and genome assembly before assigning coordinates. [Open Targets disease–target record; Yip et al., 2008, https://doi.org/10.2340/00015555-0466.] (OpenTargets Search: atrichia with papular lesions-HR, yip2008atrichiawithpapular pages 1-3, ortizramirez2023hrgenevariants pages 1-2)

**Illustrative primary-study variants—not an exhaustive ClinVar list:**

- In two Pakistani families, *HR* **c.429delC**, reported as **p.P144LfsX23**, segregated homozygously in five affected relatives and heterozygously in their unaffected parents; the authors predict a 166-residue truncated protein. Protein nomenclature should be re-normalized against a specified current reference transcript before import. [Ajmal et al., 2020/2021, https://doi.org/10.17582/journal.pjz/20190712080701.] (ajmal2021relationshipofa pages 1-2)
- An Australian child in Yip et al. inherited a maternal nonsense **Q719X** allele and a paternal five-base insertion reported as **342insCCAGG**; two affected Arab siblings had a homozygous 16-base exon-3 duplication. These are historical publication notations, not necessarily current HGVS representations. [Yip et al., 2008, https://doi.org/10.2340/00015555-0466.] (yip2008atrichiawithpapular pages 1-3, yip2008atrichiawithpapular pages 3-4)
- Three nonconsanguineous families carried compound-heterozygous nonsense, missense or splice-site alleles; examples include historical **Q478X** paired with **1557−1G>T**, and **C622G** paired with **2847−3C>G**. The authors screened 40–83 controls depending on the allele; this is **not** a contemporary population-allele-frequency estimate. [Paller et al., 2003, https://doi.org/10.1046/j.1523-1747.2003.12370.x.] (paller2003compoundheterozygousmutations pages 1-2)
- In a separate consanguineous family, homozygous **V1056M** segregated with disease and was absent among **276 tested control alleles**; later functional work found reduced demethylase activity for V1056M and D1012N proteins. Absence in 276 sampled alleles does not establish a gnomAD frequency or an ACMG classification for another submitted variant. [Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x; Liu et al., 2014, https://doi.org/10.1096/fj.13-237677.] (panteleyev2001clinicalandmolecular pages 2-4, liu2014hairlessisa pages 4-6, liu2014hairlessisa media 479b00a3)

These are inherited **germline** examples. Frameshift/nonsense alleles generally predict reduced functional protein; selected missense alleles experimentally impair enzymatic function. Individual ACMG/AMP **pathogenic/likely pathogenic/VUS classifications, transcript-normalized HGVS names and gnomAD allele frequencies require variant-by-variant ClinVar/gnomAD verification**, which the retrieved evidence did not provide. No disease-defining aneuploidy, translocation, mosaicism, repeat expansion, mitochondrial variant or validated severity-modifier gene was established. Importantly, dominant **Marie Unna hereditary hypotrichosis** has a different mechanism—excess *HR* expression associated with upstream translational regulation—and should not be collapsed into recessive APL. [Liu et al., 2014, https://doi.org/10.1096/fj.13-237677; Kim et al., 2010, https://doi.org/10.1093/hmg/ddp509.] (liu2014hairlessisa pages 2-3, liu2014hairlessisa pages 4-6, kim2010overexpressionofhr pages 2-3, kim2010overexpressionofhr pages 1-2)

## 5. Environmental and infectious information

APL is not an infectious alopecia, and the examined disease-specific reports do not establish environmental, occupational, radiation or lifestyle causes. Absence of such evidence does **not** imply that exposure cannot affect scalp comfort, cyst symptoms or quality of life; it means those interactions have not been established as causes of the inherited disorder. No causative bacterial, viral, fungal or parasitic agent or zoonotic transmission has been identified. (yip2008atrichiawithpapular pages 1-3, panteleyev2001clinicalandmolecular pages 1-2, antakanavar2024diffuselossof pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established observations distinguished from inference:**

1. **Biallelic damaging germline *HR* variants lead to reduced or abnormal hairless protein function.** Human segregation demonstrates the genetic link; the degree of loss varies by allele. (ajmal2021relationshipofa pages 1-2, paller2003compoundheterozygousmutations pages 1-2)
2. **Impaired HR leads to disrupted nuclear-receptor-dependent transcriptional repression and, for functionally tested JmjC missense alleles, reduced H3K9me1/me2 demethylation.** Protein binding and enzymatic assays directly establish these molecular effects; their precise contributions in each patient's follicle are **inferred**. (hsieh2010analysisofhairless pages 1-2, liu2014hairlessisa pages 3-4, liu2014hairlessisa pages 4-6, liu2014hairlessisa media 479b00a3)
3. **Altered follicular gene regulation leads to defective epithelial progenitor fate and first-cycle follicle maintenance.** Reduced Wnt/β-catenin signaling and a shift toward epidermal/sebaceous differentiation were observed in an *Hr*-mutant mouse; the identical pathway sequence in human APL is **inferred**, not proven. (zhu2017hairlesscontrolshair pages 1-2, zhu2017hairlesscontrolshair pages 2-3)
4. **Abnormal first catagen and inability to re-establish productive anagen result in permanent postnatal hair loss.** Human natural history and mouse histology support this link; proposed premature hair-bulb apoptosis and disrupted dermal-papilla–epithelium contacts are best characterized in models and are **not quantified in human APL**. (panteleyev2001clinicalandmolecular pages 1-2, liu2010molecularbasisfor pages 1-2, curry2020atrichiawithpapular pages 2-3)
5. **A branch follows failed follicle remodeling:** residual follicular epithelium **forms and fills keratinized cysts, leading to milia-like papules**; loss of functional follicles and hair shafts **leads to scalp and body atrichia**. Human biopsy directly demonstrates absent mature follicles and cornified-material-filled cysts. (panteleyev2001clinicalandmolecular pages 2-4, antakanavar2024diffuselossof pages 1-2)

**Molecular detail and evidence type.** HR is a predominantly nuclear transcriptional regulator with zinc-finger and JmjC regions. In cultured-cell experiments, HR interacts with the vitamin D receptor (*VDR*) and thyroid-hormone receptor; several alopecia-associated mutant proteins retain receptor association but lose normal transcriptional repression, showing why loss of binding alone is an incomplete explanation. HR also recruits chromatin-modifying machinery. Purified HR demethylated H3K9me1 and H3K9me2 in vitro; overexpressed wild-type HR reduced these marks in cultured human cells, while APL-associated D1012N and V1056M reduced activity. ChIP experiments implicated targets including *WISE*, *MXI1* and *CASP14*, but target-gene responses differed by cellular context. These **in-vitro and biochemical** findings do not establish a validated clinical epigenetic biomarker. [Hsieh et al., 2010, https://doi.org/10.1002/jcb.22578; Liu et al., 2014, https://doi.org/10.1096/fj.13-237677.] (hsieh2010analysisofhairless pages 1-2, liu2014hairlessisa pages 1-2, liu2014hairlessisa pages 3-4, liu2014hairlessisa pages 4-6)

In an **animal-model** study, *Hr*-mutant mouse scalp β-catenin expression was reported as **0.32-fold relative to the preserved chin region** at postnatal day 12; this is a regional mouse comparison, **not a case–control effect size in human APL**. Keratinized, lipid-containing mouse cysts implicated abnormal epithelial/sebaceous fate. A different rhino-mouse model found altered expression of 120 genes before overt morphological disease; **57/120** mapped to immune-response annotations. That enrichment **does not show that human APL is autoimmune**: human biopsies generally show little inflammation, unlike active alopecia areata. [Zhu et al., 2017, https://doi.org/10.1016/j.bbrc.2017.07.164; Liu et al., 2010, https://doi.org/10.1177/0300985809352970; Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x.] (zhu2017hairlesscontrolshair pages 1-2, zhu2017hairlesscontrolshair pages 2-3, liu2010molecularbasisfor pages 5-6, panteleyev2001clinicalandmolecular pages 2-4)

**Suggested ontology-label lookup**, without unverified codes: biological processes *hair follicle development/cycling*, *epithelial-cell differentiation*, *canonical Wnt signaling*, *apoptotic process*, *chromatin remodeling* and *histone H3-K9 demethylation*; cellular components *nucleus/chromatin* and *hair-follicle epithelium*; cell types *follicular keratinocyte*, *outer-root-sheath/bulge epithelial cell*, *dermal papilla cell* and *sebocyte*. The iron- and α-ketoglutarate-containing biochemical demethylation assay is a laboratory mechanistic result, **not an established patient metabolic deficiency**; no patient-specific metabolomic, lipidomic, proteomic, single-cell, spatial, multi-omic or CRISPR-screen signature was verified. (liu2014hairlessisa pages 2-3, liu2014hairlessisa pages 3-4, liu2014hairlessisa pages 4-6, zhu2017hairlesscontrolshair pages 1-2)

The **retrieved cropped Figure 2C** from Liu et al. visually compares wild-type HR with patient-associated D1012N and V1056M, both of which had markedly reduced H3K9me1-demethylating activity. This provides functional support for *those alleles*, not for all *HR* variants. [Liu et al., 2014, https://doi.org/10.1096/fj.13-237677.] (liu2014hairlessisa media 479b00a3, liu2014hairlessisa pages 4-6)

## 7. Anatomical structures affected

**Primary organ/system:** skin and its pilosebaceous units, especially scalp follicles, with involvement of eyebrow, eyelash and other body-hair regions. **Tissue level:** follicular epithelium, bulb and outer-root-sheath/bulge region; dermal papilla interactions are mechanistically implicated. The clinical papules correspond to keratin-filled dermal follicular remnants. HR activity in the **nucleus/chromatin** is a subcellular mechanism; hair loss is not established as a mitochondrial, lysosomal or systemic metabolic lesion. Sites are commonly widespread rather than reliably unilateral or lateralized. Sweat glands, teeth and nails are ordinarily preserved; individual biopsies differ, so absence of sebaceous glands in one case must not be asserted as universal. Suggested anatomy-label lookups are *skin of scalp*, *hair follicle*, *hair follicle bulge*, *hair bulb*, *dermal papilla*, *eyebrow* and *eyelash*. [Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x; Alibrahim et al., 2026, https://doi.org/10.1177/03000605261446471.] (panteleyev2001clinicalandmolecular pages 2-4, alibrahim2026atrichiawithpapular pages 1-3, liu2014hairlessisa pages 4-6)

## 8. Temporal development

The initiating defect is **germline**, while the distinctive permanent alopecia is **postnatal**: neonatal hairs usually shed in the first months and fail to regrow during subsequent cycling. Follicular papules generally emerge later in infancy or childhood and can vary or partly regress with age; there is no validated formal staging system, episodic–remitting pattern of the alopecia, typical progression rate in cases per year or therapeutic window proven to restore follicles. Hair loss is lifelong in reported patients. **Critical diagnostic period:** early infantile shedding before papules become obvious, when autoimmune alopecia can be suspected mistakenly. [Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x.] (yip2008atrichiawithpapular pages 1-3, panteleyev2001clinicalandmolecular pages 1-2, yip2008atrichiawithpapular pages 3-4, panteleyev2001clinicalandmolecular pages 2-4)

## 9. Inheritance and population

The inheritance pattern is **autosomal recessive**, including biallelic variants in unrelated-parent families; unaffected heterozygous relatives are documented. For counseling, if **both parents are confirmed heterozygous for the same recessive condition**, the conventional Mendelian probability for *each pregnancy* is **25% affected, 50% heterozygous carrier and 25% neither familial allele**, assuming standard segregation; this is a calculation, not an observed APL population incidence. Consanguinity raises the chance that both parents carry the same rare allele. A pedigree resembling dominant transmission may reflect pseudodominance rather than a different APL mechanism. [Ajmal et al., 2020/2021, https://doi.org/10.17582/journal.pjz/20190712080701; Paller et al., 2003, https://doi.org/10.1046/j.1523-1747.2003.12370.x; Zlotogorski et al., 2002, https://doi.org/10.1046/j.1523-1747.2002.01740.x.] (ajmal2021relationshipofa pages 1-2, paller2003compoundheterozygousmutations pages 1-2, yip2008atrichiawithpapular pages 1-3)

**Population statistics require caution.** A 2023 clinical review lists approximately **60 published APL cases**; a 2008 diagnostic paper described approximately **70 cases** known to its authors. Different searches and inclusion methods make those historical counts non-comparable; neither is prevalence. A South Indian pediatric hair-loss clinic observed **one APL case among 170 referrals** (approximately **0.59% of that selected clinic sample**), not 0.59% of children or of the general population. No defensible population prevalence or incidence, sex ratio, global geographic rate, birth-cohort penetrance estimate, carrier frequency, founder-allele frequency, anticipation or germline-mosaicism rate was established. Cases occur in several ancestries, including both consanguineous and nonconsanguineous families; geography of published families should not be mistaken for endemicity. [Rand et al., 2023, https://doi.org/10.4103/ijt.ijt_70_22; Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Shetty et al., 2021, https://doi.org/10.4103/ijt.ijt_56_19.] (rand2023commonlyassociateddisorders pages 2-3, yip2008atrichiawithpapular pages 3-4, shetty2021hairlossin pages 4-6)

## 10. Diagnostics and screening

**Recognize the pattern:** document neonatal hair history, age at irreversible shedding, family history, later follicular papules, absent secondary hair and preserved growth, teeth, nails and sweating. Dermoscopy can reveal grouped white/yellow cyst-like dots (“cluster of stars”) and absent ostia, although these observations are supportive rather than validated sensitivity/specificity criteria. A **scalp punch biopsy**, if indicated, shows markedly reduced or absent mature follicles with cornified-material-filled follicular cysts and usually little inflammation. These findings can support diagnosis when sequencing is inaccessible but do **not** identify the causal gene. [Yadav et al., 2025, https://doi.org/10.4103/ijd.ijd_508_23; Antakanavar et al., 2024, https://doi.org/10.25259/CSDM_143_2024; Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x.] (yadav2025atrichiawithpapular pages 1-2, antakanavar2024diffuselossof pages 1-2, panteleyev2001clinicalandmolecular pages 2-4)

**Published clinical framework:** Yip et al. proposed **four of five major criteria**: (1) permanent complete scalp-hair loss in the first months; (2) characteristic infancy/childhood papules; (3) follicles replaced by cornified cysts on scalp histology; (4) *HR* variant(s) on testing; and (5) clinical and/or molecular exclusion of vitamin-D-dependent rickets. Supplementary criteria are family consanguinity, loss of secondary body hair/sparse facial hair, normal growth and ectodermal structures, whitish scalp streaks, and treatment nonresponse. This is a **published specialist proposal**, not a formally validated test with measured accuracy. In a clinically convincing patient, sequence the **entire *HR* coding region and splice junctions**, using a single-gene assay or relevant hereditary-alopecia panel; exome or genome sequencing can be useful when phenotype or targeted testing is inconclusive. Determine phase in relatives and interpret individual alleles with current variant-classification standards. Biopsy is particularly valuable when molecular testing is unavailable or results are uncertain. [Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Paller et al., 2003, https://doi.org/10.1046/j.1523-1747.2003.12370.x.] (yip2008atrichiawithpapular pages 3-4, paller2003compoundheterozygousmutations pages 1-2, alibrahim2026atrichiawithpapular pages 6-7)

**Differential diagnosis matters:** autoimmune alopecia areata/universalis may show inflammatory features, retain follicles and potentially regrow; *VDR*-related hereditary vitamin-D-resistant rickets can **also produce cysts and histology resembling APL**, so normal calcium or 25-hydroxyvitamin-D levels **alone must not be presented as definitive molecular exclusion**. Review skeletal, growth and biochemical findings and consider *VDR* testing when indicated. Also consider other congenital alopecias and syndromic ectodermal dysplasias when teeth, nails, sweating, hearing or development are affected. Do not apply alopecia-areata drug guidance to genetically confirmed APL. [Miller et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01438.x; Rand et al., 2023, https://doi.org/10.4103/ijt.ijt_70_22; British Association of Dermatologists guideline, published October 2024, https://doi.org/10.1093/bjd/ljae385.] (miller2001atrichiacausedby pages 1-3, rand2023commonlyassociateddisorders pages 2-3, harries2024britishassociationof pages 2-3, harries2024britishassociationof pages 3-4)

**Tests not established for routine *HR*-APL:** diagnostic CT/MRI/PET, functional physiology/electrophysiology, karyotype, FISH, chromosomal microarray as a disease-specific first-line assay, mitochondrial sequencing, repeat-expansion tests, liquid biopsy and clinical transcriptomic/proteomic/metabolomic/epigenomic assays. No population newborn-screening or validated asymptomatic screening program was found; offer targeted family testing when familial pathogenic variants are known. (yip2008atrichiawithpapular pages 3-4, alibrahim2026atrichiawithpapular pages 6-7)

## 11. Outcome and prognosis

Hair regrowth prognosis is **poor: the follicle defect and alopecia are typically permanent**. Papule number and distribution can vary, and facial papules may diminish; inappropriate autoimmune-alopecia therapy can add avoidable burden. There is no substantiated APL-specific five- or ten-year survival rate, life-expectancy estimate, mortality rate, quality-of-life score or prognostic biomarker. The ordinarily normal development and lack of systemic disease in documented *HR*-APL should **not** be converted into a numerical claim that life expectancy is normal. Distinguish consequential psychosocial distress from unproven neurologic, immune or endocrine involvement. [Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Zlotogorski et al., 2001, https://doi.org/10.1046/j.0022-202x.2001.01618.x; Curry and Cullingham, 2020, https://doi.org/10.1177/2050313X19900752.] (yip2008atrichiawithpapular pages 3-4, panteleyev2001clinicalandmolecular pages 2-4, curry2020atrichiawithpapular pages 2-3)

## 12. Treatment and implementation

**No established treatment reverses *HR*-APL or reliably restores hair.** The practical approach is (1) confirm the cause and exclude treatable mimics; (2) explain irreversibility and offer family counseling; (3) offer individualized cosmetic hair prostheses or coverings and psychological support; and (4) monitor papules or other skin complaints and treat them symptomatically as clinically appropriate. These supportive measures are reasonable practice, **not interventions with an established APL hair-regrowth response rate**. In published patients, topical corticosteroids, minoxidil and other treatments prescribed for presumed alopecia universalis failed; adverse effects of unnecessary immunosuppression are a reason to diagnose correctly. The 2026 Syrian report documents both prior steroid nonresponse and counseling/psychological support; its diagnosis was **not genetically confirmed**. [Paller et al., 2003, https://doi.org/10.1046/j.1523-1747.2003.12370.x; Alibrahim et al., 2026, https://doi.org/10.1177/03000605261446471; Curry and Cullingham, 2020, https://doi.org/10.1177/2050313X19900752.] (paller2003compoundheterozygousmutations pages 1-2, alibrahim2026atrichiawithpapular pages 1-3, curry2020atrichiawithpapular pages 2-3, alibrahim2026atrichiawithpapular pages 6-7)

Searches of the available clinical-trial registry returned **no identifiable APL-specific treatment trial or NCT identifier**. No clinically validated APL pharmacotherapy, pharmacogenomic dosing rule, gene/editing therapy, stem-cell therapy, RNA medicine, immunotherapy, surgical cure or genotype-specific treatment algorithm was identified. Follicle-regeneration, Wnt-modulation and HR-restoration concepts are **research hypotheses**, not proven patient treatments. No NCIT intervention CURIE was verified, so none is assigned to supportive care or hypothetical gene therapy. (curry2020atrichiawithpapular pages 2-3, hsieh2010analysisofhairless pages 1-2, zhu2017hairlesscontrolshair pages 1-2)

## 13. Prevention and counseling

**Primary:** no diet, vaccine, exposure avoidance or prophylactic medicine prevents disease in a child who inherits two disease-causing *HR* alleles. Offer reproductive counseling to families with molecular confirmation; when desired and locally available, variant-informed carrier testing, prenatal diagnosis or preimplantation genetic testing may be discussed as **reproductive options**, not cures. **Secondary:** early recognition and cascade testing can prevent diagnostic delay and unnecessary alopecia-areata treatment; this is targeted family assessment, not a population screening program. **Tertiary:** address cosmetic and psychosocial effects and manage troublesome papules. No APL-specific immunization, environmental intervention or public-health prophylaxis was identified. [Yip et al., 2008, https://doi.org/10.2340/00015555-0466; Alibrahim et al., 2026, https://doi.org/10.1177/03000605261446471.] (yip2008atrichiawithpapular pages 3-4, alibrahim2026atrichiawithpapular pages 6-7, alibrahim2026atrichiawithpapular pages 1-3)

## 14. Other species and natural disease

**Natural comparative phenotypes:** spontaneous *Hr* mutations produce postnatal hair loss and keratinized follicular remnants in mice; a published rhesus-macaque report describes an *HR*-associated papular-atrichia-like phenotype, but its full primary text and allele details could not be verified here. The **Lykoi cat** provides directly accessible genetic evidence for a related yet **not identical** disorder: one sequenced cat had compound-heterozygous *HR* frameshifts **c.1255_1256dupGT, p.Gln420Serfs*100** and **c.3389insGACA, p.Ser1130Argfs*29**, and additional lineages carried other putative loss-of-function alleles. Its phenotype is *hypotrichia/abnormal coat*, with lymphocytic follicular infiltration in **77% of sampled follicle groups**, rather than proof that cats develop the complete human APL syndrome. Animal taxonomy and Lykoi breed-ontology codes were not verified and are intentionally omitted. [Liu et al., 2010, https://doi.org/10.1177/0300985809352970; Buckley et al., published 22 June 2020, https://doi.org/10.3390/genes11060682.] (liu2010molecularbasisfor pages 1-2, buckley2020werewolftherewolf pages 1-3)

These findings support evolutionary conservation of HR-dependent follicle maintenance, not cross-species transmission: *HR*-APL has **no zoonotic mechanism**. Murine wrinkled “rhino” skin is notably more pronounced than in human APL, illustrating a model limitation. (liu2010molecularbasisfor pages 1-2, buckley2020werewolftherewolf pages 1-3)

## 15. Model organisms and research applications

**Spontaneous mouse *Hr* alleles** provide loss-of-function models of first-cycle hair loss, dilated infundibula and keratin-filled cysts. In the Oak Ridge rhino mouse, an exon-12 nonsense allele markedly reduced *Hr* RNA; dilation was visible by **postnatal day 14**, then accumulated cornified material. These mice enable histology and pre-phenotype expression profiling, but their striking skin wrinkling is not representative of typical human presentation. A separate *Hr*-mutant mouse showed regional preservation of vibrissae/chin hair with scalp loss and altered β-catenin signaling, suitable for studying site-specific epithelial fate. [Liu et al., 2010, https://doi.org/10.1177/0300985809352970; Zhu et al., 2017, https://doi.org/10.1016/j.bbrc.2017.07.164.] (liu2010molecularbasisfor pages 1-2, zhu2017hairlesscontrolshair pages 1-2, zhu2017hairlesscontrolshair pages 2-3)

**Recent model resource:** Tan and colleagues reported in **August 2023** that ten generations of backcross/intercross established a BALB/c-background line carrying a spontaneous *Hr*-associated hairless phenotype; exome analysis also identified other sequence differences, so its entire phenotype should not automatically be ascribed to one purified *Hr* allele. [Tan et al., 2023, https://doi.org/10.12300/j.issn.1674-5817.2023.055.] (顾坚忠2023balbca.cg.shjh pages 1-3)

**Cell and biochemical models:** recombinant HR, transfected human cells, primary keratinocytes and human hair-follicle specimens test receptor corepression, histone demethylation and candidate target-gene regulation. A directly validated APL patient-derived iPSC, skin organoid, single-cell atlas, spatial transcriptomic dataset or therapeutic CRISPR screen was **not** established by the retrieved sources. Critically, the dominant *Hr* **hairpoor/MUH​H overexpression mouse** models a *different allelic disorder* and should not be used without qualification as a recessive APL model. [Hsieh et al., 2010, https://doi.org/10.1002/jcb.22578; Liu et al., 2014, https://doi.org/10.1096/fj.13-237677; Kim et al., 2010, https://doi.org/10.1093/hmg/ddp509.] (hsieh2010analysisofhairless pages 1-2, liu2014hairlessisa pages 2-3, liu2014hairlessisa pages 4-6, kim2010overexpressionofhr pages 2-3)

## Recent developments, source quotations and evidence limits

**2023–2024 context.** A March **2023** genetics review catalogued **28 nonsyndromic hair disorders involving 25 identified genes and four unidentified genes**; these are *across hair disorders*, **not APL incidence or gene count**. A September **2024** clinical case contributed dermoscopic and biopsy evidence, but did **not** sequence its patient's *HR* gene. Search results also identified a **2023** one-year-old APL case and a **2024** study titled *Novel pathogenic variants in HR underlie atrichia with papular lesions in a cohort of 10 families*; their primary texts could not be obtained, so **their precise variants, case counts beyond the title, functional conclusions and classifications are not asserted here**. The 2024 case, established functional studies and primary genetic pedigrees therefore carry the detailed conclusions above. [Doolan et al., 2023, https://doi.org/10.1093/bjd/ljad102; Antakanavar et al., 2024, https://doi.org/10.25259/CSDM_143_2024.] (doolan2023areviewof pages 1-2, doolan2023areviewof pages 2-3, antakanavar2024diffuselossof pages 1-2)

**Verbatim abstract excerpts, with evidence type:**

- **Human genetics/clinical, Yip et al., 2008:** “complete irreversible hair loss during the first months of life and papules that appear during early childhood.” https://doi.org/10.2340/00015555-0466. (yip2008atrichiawithpapular pages 1-3)
- **Human family segregation, Ajmal et al., 2020/2021:** “all the patients are homozygous for the mutation while parents were heterozygous”. https://doi.org/10.17582/journal.pjz/20190712080701. (ajmal2021relationshipofa pages 1-2)
- **Functional in vitro, Liu et al., 2014:** “two missense mutations in HR, which we and others described in patients with atrichia with papular lesions, abolished the demethylase activity of HR”. https://doi.org/10.1096/fj.13-237677. (liu2014hairlessisa pages 1-2)
- **Animal model, Liu et al., 2010:** “dilated hair follicle infundibula at 14 days of age that rapidly became filled with cornified material.” https://doi.org/10.1177/0300985809352970. (liu2010molecularbasisfor pages 1-2)
- **2026 clinically supported but unsequenced case, Alibrahim et al.:** “A 4-mm punch biopsy demonstrated an absence of mature hair follicles, replaced by keratin-filled cysts without significant inflammation.” https://doi.org/10.1177/03000605261446471. (alibrahim2026atrichiawithpapular pages 1-3)

**Knowledge-base qualification:** Attach a specific evidence type to each statement—*human molecularly confirmed*, *human clinically/biopsy suspected*, *functional in vitro*, *mouse model*, *other-species natural phenotype* or *review*. Unavailable population rates, precise phenotype frequencies, unsupported ontology mappings and unverified individual-variant classifications should remain **unknown**, rather than be filled using data from autoimmune alopecia or another *HR* allelic condition. (paller2003compoundheterozygousmutations pages 1-2, yip2008atrichiawithpapular pages 3-4, curry2020atrichiawithpapular pages 2-3, ortizramirez2023hrgenevariants pages 1-2, miller2001atrichiacausedby pages 1-3)

References

1. (OpenTargets Search: atrichia with papular lesions-HR): Open Targets Query (atrichia with papular lesions-HR, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (yip2008atrichiawithpapular pages 1-3): Leona Yip, Liran Horev, Rodney Sinclair, and Abraham Zlotogorski. Atrichia with papular lesions: a report of three novel human hairless gene mutations and a revision of diagnostic criteria. Acta dermato-venereologica, 88 4:346-9, Apr 2008. URL: https://doi.org/10.2340/00015555-0466, doi:10.2340/00015555-0466. This article has 48 citations and is from a domain leading peer-reviewed journal.

3. (miller2001atrichiacausedby pages 1-3): Jeffrey Miller, Michael Ioffreda, Karima Djabali, Tai Chen, Yaping Liu, Stephen Lyle, Angela M. Christiano, Michael Holick, and George Cotsarelis. Atrichia caused by mutations in the vitamin d receptor gene is a phenocopy of generalized atrichia caused by mutations in the hairless gene. The Journal of investigative dermatology, 117 3:612-7, Sep 2001. URL: https://doi.org/10.1046/j.0022-202x.2001.01438.x, doi:10.1046/j.0022-202x.2001.01438.x. This article has 181 citations.

4. (yip2008atrichiawithpapular pages 3-4): Leona Yip, Liran Horev, Rodney Sinclair, and Abraham Zlotogorski. Atrichia with papular lesions: a report of three novel human hairless gene mutations and a revision of diagnostic criteria. Acta dermato-venereologica, 88 4:346-9, Apr 2008. URL: https://doi.org/10.2340/00015555-0466, doi:10.2340/00015555-0466. This article has 48 citations and is from a domain leading peer-reviewed journal.

5. (paller2003compoundheterozygousmutations pages 1-2): Amy S. Paller, George Varigos, Arye Metzker, Robert C. Bauer, Jacinta Opie, Amalia Martinez-Mir, Angela M. Christiano, and Abraham Zlotogorski. Compound heterozygous mutations in the hairless gene in atrichia with papular lesions. Journal of Investigative Dermatology, 121:430-432, Aug 2003. URL: https://doi.org/10.1046/j.1523-1747.2003.12370.x, doi:10.1046/j.1523-1747.2003.12370.x. This article has 31 citations and is from a highest quality peer-reviewed journal.

6. (ajmal2021relationshipofa pages 1-2): Muhammad Ajmal, Saima Mustafa, Fizza Ibrahim Bajwa, Cheng Zhou, Guangdong Wen, Soe Lwin Myint, Syed Irfan Raza, Ihtasham Bukhari, Mubashir Hassan, Muhammad Faisal, and Furhan Iqbal. Relationship of a novel c.429delc deletion in hairless gene hr with alopecia in two families from southern punjab, pakistan. Pakistan Journal of Zoology, Jan 2021. URL: https://doi.org/10.17582/journal.pjz/20190712080701, doi:10.17582/journal.pjz/20190712080701. This article has 1 citations and is from a peer-reviewed journal.

7. (hsieh2010analysisofhairless pages 1-2): Jui‐Cheng Hsieh, Stephanie A. Slater, G. Kerr Whitfield, Jamie L. Dawson, Grace Hsieh, Craig Sheedy, Carol A. Haussler, and Mark R. Haussler. Analysis of hairless corepressor mutants to characterize molecular cooperation with the vitamin d receptor in promoting the mammalian hair cycle. Journal of Cellular Biochemistry, 110:671-686, Jun 2010. URL: https://doi.org/10.1002/jcb.22578, doi:10.1002/jcb.22578. This article has 31 citations and is from a peer-reviewed journal.

8. (ortizramirez2023hrgenevariants pages 1-2): Andrés Ortiz-Ramírez, María Cristina Hernández-Jiménez, Iliana Berenice Guardiola-Avila, Erick de Jesús De Luna-Santillana, Amanda Alejandra Oliva-Hernández, María Lourdes Altamirano-García, and Karina Janett Juárez-Rendón. Hr gene variants identified in mexican patients with alopecia areata. Current Issues in Molecular Biology, 45:2965-2971, Apr 2023. URL: https://doi.org/10.3390/cimb45040194, doi:10.3390/cimb45040194. This article has 6 citations.

9. (panteleyev2001clinicalandmolecular pages 2-4): Andrei A. Panteleyev, Vincent M. Aita, Angela M. Christiano, and Abraham Zlotogorski. Clinical and molecular diagnostic criteria of congenital atrichia with papular lesions. Journal of Investigative Dermatology, 117(6):1662-1665, Dec 2001. URL: https://doi.org/10.1046/j.0022-202x.2001.01618.x, doi:10.1046/j.0022-202x.2001.01618.x. This article has 32 citations and is from a highest quality peer-reviewed journal.

10. (panteleyev2001clinicalandmolecular pages 1-2): Andrei A. Panteleyev, Vincent M. Aita, Angela M. Christiano, and Abraham Zlotogorski. Clinical and molecular diagnostic criteria of congenital atrichia with papular lesions. Journal of Investigative Dermatology, 117(6):1662-1665, Dec 2001. URL: https://doi.org/10.1046/j.0022-202x.2001.01618.x, doi:10.1046/j.0022-202x.2001.01618.x. This article has 32 citations and is from a highest quality peer-reviewed journal.

11. (antakanavar2024diffuselossof pages 1-2): Gajanand M. Antakanavar, Vineet Relhan, and Neha Chauhan. Diffuse loss of hair with papules. Cosmoderma, 4:116, Sep 2024. URL: https://doi.org/10.25259/csdm\_143\_2024, doi:10.25259/csdm\_143\_2024. This article has 0 citations.

12. (zhu2017hairlesscontrolshair pages 1-2): Kuicheng Zhu, Cunshuan Xu, Mengduan Liu, and Jintao Zhang. Hairless controls hair fate decision via wnt/β-catenin signaling. Biochemical and biophysical research communications, 491 3:567-570, Sep 2017. URL: https://doi.org/10.1016/j.bbrc.2017.07.164, doi:10.1016/j.bbrc.2017.07.164. This article has 13 citations and is from a peer-reviewed journal.

13. (zhu2017hairlesscontrolshair pages 2-3): Kuicheng Zhu, Cunshuan Xu, Mengduan Liu, and Jintao Zhang. Hairless controls hair fate decision via wnt/β-catenin signaling. Biochemical and biophysical research communications, 491 3:567-570, Sep 2017. URL: https://doi.org/10.1016/j.bbrc.2017.07.164, doi:10.1016/j.bbrc.2017.07.164. This article has 13 citations and is from a peer-reviewed journal.

14. (liu2014hairlessisa pages 3-4): Liang Liu, Hyunmi Kim, Alex Casta, Yuki Kobayashi, Lawrence S. Shapiro, and Angela M. Christiano. Hairless is a histone h3k9 demethylase. The FASEB Journal, 28:1534-1542, Apr 2014. URL: https://doi.org/10.1096/fj.13-237677, doi:10.1096/fj.13-237677. This article has 55 citations.

15. (liu2014hairlessisa pages 4-6): Liang Liu, Hyunmi Kim, Alex Casta, Yuki Kobayashi, Lawrence S. Shapiro, and Angela M. Christiano. Hairless is a histone h3k9 demethylase. The FASEB Journal, 28:1534-1542, Apr 2014. URL: https://doi.org/10.1096/fj.13-237677, doi:10.1096/fj.13-237677. This article has 55 citations.

16. (liu2014hairlessisa media 479b00a3): Liang Liu, Hyunmi Kim, Alex Casta, Yuki Kobayashi, Lawrence S. Shapiro, and Angela M. Christiano. Hairless is a histone h3k9 demethylase. The FASEB Journal, 28:1534-1542, Apr 2014. URL: https://doi.org/10.1096/fj.13-237677, doi:10.1096/fj.13-237677. This article has 55 citations.

17. (shetty2021hairlossin pages 4-6): Varsha M. Shetty, Asha Gowrappala Shanmukhappa, H. V. Nataraj, and Sacchidanand Sarvajnamurthy Aradhya. Hair loss in children: a clinicoetiological study from south india. International Journal of Trichology, 13:17-25, Nov 2021. URL: https://doi.org/10.4103/ijt.ijt\_56\_19, doi:10.4103/ijt.ijt\_56\_19. This article has 4 citations.

18. (alibrahim2026atrichiawithpapular pages 1-3): Nabeha Haytham Alibrahim, Ayham Qatza, Abdullah Dukhan, Mohammad Almoustafa, and Thaer Douri. Atrichia with papular lesions in syrian siblings exposing global diagnostic challenges in genetic alopecia: a rare case report. Journal of International Medical Research, May 2026. URL: https://doi.org/10.1177/03000605261446471, doi:10.1177/03000605261446471. This article has 0 citations and is from a peer-reviewed journal.

19. (doolan2023areviewof pages 1-2): Brent J Doolan, Tuntas Rayinda, Frank P Chiu, John A McGrath, and Alexandros Onoufriadis. A review of genotrichoses and hair pathology associated with inherited skin diseases. The British journal of dermatology, 189:154-160, Mar 2023. URL: https://doi.org/10.1093/bjd/ljad102, doi:10.1093/bjd/ljad102. This article has 14 citations.

20. (liu2014hairlessisa pages 2-3): Liang Liu, Hyunmi Kim, Alex Casta, Yuki Kobayashi, Lawrence S. Shapiro, and Angela M. Christiano. Hairless is a histone h3k9 demethylase. The FASEB Journal, 28:1534-1542, Apr 2014. URL: https://doi.org/10.1096/fj.13-237677, doi:10.1096/fj.13-237677. This article has 55 citations.

21. (kim2010overexpressionofhr pages 2-3): Jeong-Ki Kim, Eunmin Kim, In-Cheol Baek, Bong-Kyu Kim, A-Ri Cho, Tae-Yoon Kim, Chang-Woo Song, Je Kyung Seong, Jong-Bok Yoon, Kurt S. Stenn, Satish Parimoo, and Sungjoo Kim Yoon. Overexpression of hr links excessive induction of wnt signaling to marie unna hereditary hypotrichosis. Human molecular genetics, 19 3:445-53, Feb 2010. URL: https://doi.org/10.1093/hmg/ddp509, doi:10.1093/hmg/ddp509. This article has 33 citations and is from a domain leading peer-reviewed journal.

22. (kim2010overexpressionofhr pages 1-2): Jeong-Ki Kim, Eunmin Kim, In-Cheol Baek, Bong-Kyu Kim, A-Ri Cho, Tae-Yoon Kim, Chang-Woo Song, Je Kyung Seong, Jong-Bok Yoon, Kurt S. Stenn, Satish Parimoo, and Sungjoo Kim Yoon. Overexpression of hr links excessive induction of wnt signaling to marie unna hereditary hypotrichosis. Human molecular genetics, 19 3:445-53, Feb 2010. URL: https://doi.org/10.1093/hmg/ddp509, doi:10.1093/hmg/ddp509. This article has 33 citations and is from a domain leading peer-reviewed journal.

23. (liu2010molecularbasisfor pages 1-2): Y. Liu, J. P. Sundberg, S. Das, D. Carpenter, K. T. Cain, E. J. Michaud, and B. H. Voy. Molecular basis for hair loss in mice carrying a novel nonsense mutation (hrrh-r ) in the hairless gene (hr). Veterinary Pathology, 47:167-176, Jan 2010. URL: https://doi.org/10.1177/0300985809352970, doi:10.1177/0300985809352970. This article has 17 citations and is from a domain leading peer-reviewed journal.

24. (curry2020atrichiawithpapular pages 2-3): Lauren Curry and Kyle Cullingham. Atrichia with papular lesions: a case report. SAGE Open Medical Case Reports, Jan 2020. URL: https://doi.org/10.1177/2050313x19900752, doi:10.1177/2050313x19900752. This article has 3 citations and is from a peer-reviewed journal.

25. (liu2014hairlessisa pages 1-2): Liang Liu, Hyunmi Kim, Alex Casta, Yuki Kobayashi, Lawrence S. Shapiro, and Angela M. Christiano. Hairless is a histone h3k9 demethylase. The FASEB Journal, 28:1534-1542, Apr 2014. URL: https://doi.org/10.1096/fj.13-237677, doi:10.1096/fj.13-237677. This article has 55 citations.

26. (liu2010molecularbasisfor pages 5-6): Y. Liu, J. P. Sundberg, S. Das, D. Carpenter, K. T. Cain, E. J. Michaud, and B. H. Voy. Molecular basis for hair loss in mice carrying a novel nonsense mutation (hrrh-r ) in the hairless gene (hr). Veterinary Pathology, 47:167-176, Jan 2010. URL: https://doi.org/10.1177/0300985809352970, doi:10.1177/0300985809352970. This article has 17 citations and is from a domain leading peer-reviewed journal.

27. (rand2023commonlyassociateddisorders pages 2-3): Michaela Rose Rand, Katerina Yale, Brian Satoshi Kato, Dong Joo Kim, Suzanne Birmingham, and Natasha Atanaskova Mesinkovska. Commonly associated disorders with complete scalp alopecia in early childhood: a review. International Journal of Trichology, 15:43-49, Mar 2023. URL: https://doi.org/10.4103/ijt.ijt\_70\_22, doi:10.4103/ijt.ijt\_70\_22. This article has 4 citations.

28. (yadav2025atrichiawithpapular pages 1-2): Neha Yadav, Molisha Bhandari, and Vivek Sharma. Atrichia with papular lesions: dermoscopy to the rescue. Feb 2025. URL: https://doi.org/10.4103/ijd.ijd\_508\_23, doi:10.4103/ijd.ijd\_508\_23. This article has 1 citations.

29. (alibrahim2026atrichiawithpapular pages 6-7): Nabeha Haytham Alibrahim, Ayham Qatza, Abdullah Dukhan, Mohammad Almoustafa, and Thaer Douri. Atrichia with papular lesions in syrian siblings exposing global diagnostic challenges in genetic alopecia: a rare case report. Journal of International Medical Research, May 2026. URL: https://doi.org/10.1177/03000605261446471, doi:10.1177/03000605261446471. This article has 0 citations and is from a peer-reviewed journal.

30. (harries2024britishassociationof pages 2-3): Matthew J Harries, Anna Ascott, Leila Asfour, Paul Farrant, Gordon Hale, Susan Holmes, Amy Johnson, Victoria M L Jolliffe, Ahmed Kazmi, Abby E Macbeth, Andrew G Messenger, Ali Noor, Anita Takwale, Andrew R Thompson, Maria Hashme, Lina Manounah, M Firouz Mohd Mustapa, and Alina M Constantin. British association of dermatologists living guideline for managing people with alopecia areata 2024. The British journal of dermatology, 192:190-205, Oct 2024. URL: https://doi.org/10.1093/bjd/ljae385, doi:10.1093/bjd/ljae385. This article has 60 citations.

31. (harries2024britishassociationof pages 3-4): Matthew J Harries, Anna Ascott, Leila Asfour, Paul Farrant, Gordon Hale, Susan Holmes, Amy Johnson, Victoria M L Jolliffe, Ahmed Kazmi, Abby E Macbeth, Andrew G Messenger, Ali Noor, Anita Takwale, Andrew R Thompson, Maria Hashme, Lina Manounah, M Firouz Mohd Mustapa, and Alina M Constantin. British association of dermatologists living guideline for managing people with alopecia areata 2024. The British journal of dermatology, 192:190-205, Oct 2024. URL: https://doi.org/10.1093/bjd/ljae385, doi:10.1093/bjd/ljae385. This article has 60 citations.

32. (buckley2020werewolftherewolf pages 1-3): Reuben M. Buckley, Barbara Gandolfi, Erica K. Creighton, Connor A. Pyne, Delia M. Bouhan, Michelle L. LeRoy, David A. Senter, Johnny R. Gobble, Marie Abitbol, and Leslie A. Lyons. Werewolf, there wolf: variants in hairless associated with hypotrichia and roaning in the lykoi cat breed. Genes, 11:682, Jun 2020. URL: https://doi.org/10.3390/genes11060682, doi:10.3390/genes11060682. This article has 33 citations.

33. (顾坚忠2023balbca.cg.shjh pages 1-3): 谈小倩， 杨颢， 唐慧青， 瞿伟， 李亮， 钱珍， 顾坚忠. Balb/ca. cg. shjh hr 小鼠的培育及其相关遗传学特性分析. Unknown journal, 2023.

34. (doolan2023areviewof pages 2-3): Brent J Doolan, Tuntas Rayinda, Frank P Chiu, John A McGrath, and Alexandros Onoufriadis. A review of genotrichoses and hair pathology associated with inherited skin diseases. The British journal of dermatology, 189:154-160, Mar 2023. URL: https://doi.org/10.1093/bjd/ljad102, doi:10.1093/bjd/ljad102. This article has 14 citations.

## Artifacts

- [Edison artifact artifact-00](Atrichia_With_Papular_Lesions-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000045 Figure 2C shows the H3K9me1 demethylation activity of wild-type HR compared to patient-specific mutant HR found in APL patients (D1](Atrichia_With_Papular_Lesions-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 23 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.12300/j.issn.1674-5817.2023.055` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.2340/00015555-0466` *(abstract only)*: "papular atrichia, OMIM 209500."
  - Text part not found as substring: 'papular atrichia, OMIM 209500.' (note: only abstract available for DOI:10.2340/00015555-0466, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1046/j.0022-202x.2001.01438.x`: "papular atrichia, OMIM 209500."
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.