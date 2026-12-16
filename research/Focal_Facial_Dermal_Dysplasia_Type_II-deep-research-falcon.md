---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-07T16:57:42.194540'
end_time: '2026-12-07T17:10:55.564113'
duration_seconds: 793.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Focal Facial Dermal Dysplasia Type II
  mondo_id: MONDO:0013996
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:614973
  synonyms: FFDD type II; FFDD2; focal facial dermal dysplasia 2, Brauer-Setleis type
provider_config:
  trajectory_id: 5b589ea7-d897-4978-aaf9-b98b3fec612d
  timeout: 7200
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 5b589ea7-d897-4978-aaf9-b98b3fec612d
trajectory_id: 5b589ea7-d897-4978-aaf9-b98b3fec612d
answer_status: successful
citation_count: 28
reference_validation:
  total_references: 8
  verified: 7
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.125
  relevance_assessed: 7
  on_topic: 0
  unresolved_references:
  - DOI:10.1002/9781119142812.ch134
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Focal_Facial_Dermal_Dysplasia_Type_II-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Focal_Facial_Dermal_Dysplasia_Type_II-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000025 I have located and cropped both Figure
    1, which provides the family pedigree for the multigenerational Brauer-Setleis
    focal facial '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Focal Facial Dermal Dysplasia Type II
- **MONDO ID:** MONDO:0013996 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:614973
- **Synonyms:** FFDD type II; FFDD2; focal facial dermal dysplasia 2, Brauer-Setleis type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Focal Facial Dermal Dysplasia Type II** covering all of the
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

# Focal facial dermal dysplasia type II: disease-characteristics report

**Focal facial dermal dysplasia type II (FFDD2; OMIM 614973) has no established causal gene.** It is a rare, congenital disorder primarily recognized by scar-like depressions at the temples, sometimes accompanied by eyelash, eyebrow, eyelid, and other facial abnormalities. It is also called *Brauer–Setleis syndrome* or *bitemporal forceps marks syndrome*. The molecular distinction is essential: **TWIST2** findings established for Setleis syndrome/FFDD3 and **CYP26C1** findings established for preauricular FFDD4 must not be entered as causal genes for FFDD2. The supplied identifier MONDO:0013996 was not independently confirmed against a MONDO record in the retrieved sources; OMIM 614973 *was* explicitly matched to FFDD2. (oconnor2019ectodermaldysplasias pages 17-18, gnesotto2025focalfacialdermal pages 2-4, tukel2010homozygousnonsensemutations pages 1-3, slavotinek2013focalfacialdermal pages 1-2)

## 1. Disease information and evidence provenance

FFDD2 belongs to a group of developmental disorders with congenital, localized facial skin defects. The 2019 disease table identifies FFDD2 as OMIM **614973**, lists autosomal-dominant inheritance and an unknown genetic basis, and explicitly asks whether types I and II are the same entity. Historical literature sometimes applies *Setleis syndrome* and the older MIM **227260** to overlapping phenotypes, making retrospective assignment of individual cases to today’s FFDD2 category uncertain. No FFDD2-specific Orphanet number, ICD-10/ICD-11 code, or MeSH identifier was verified; a broader code should not be presented as subtype-specific. (oconnor2019ectodermaldysplasias pages 17-18, graul‐neumann2009autosomaldominantinheritance pages 1-3, tukel2010homozygousnonsensemutations pages 1-3)

**Evidence level:** The clinical observations below come chiefly from published patients and pedigrees, not individual electronic health records or a population registry. The 2019 table is an aggregated, secondary resource; the 2009 four-person family is primary human clinical evidence. Classification statements in recent FFDD4 papers are useful context, but their FFDD4 participants are not FFDD2 patients. (graul‐neumann2009autosomaldominantinheritance pages 1-3, oconnor2019ectodermaldysplasias pages 17-18, gu2024sonographyoffocal pages 1-2, gnesotto2025focalfacialdermal pages 1-2)

## 2. Etiology, risk, protection, and environment

Familial transmission supports a heritable developmental cause, but **no FFDD2-specific pathogenic gene, variant, susceptibility locus, or molecular mechanism has been established**. A multigenerational family supports dominant transmission with variable manifestations; historical reports proposed other inheritance patterns, and the subsequent molecular separation of FFDD3 complicates interpretation of those older pedigrees. Family history is therefore the principal demonstrated risk indicator. No validated environmental, infectious, dietary, occupational, lifestyle, sex-specific, or age-dependent risk factor; protective allele or exposure; or gene–environment interaction was identified for FFDD2. A temporal lesion resembling a forceps mark is *not* evidence of delivery trauma: congenital lesions have been described after deliveries without forceps. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, masuno1995autosomaldominantinheritance pages 1-2, tay1996focalfacialdermal pages 1-2, gnesotto2025focalfacialdermal pages 2-4)

## 3. Phenotypes and effects on functioning

The following observations describe **one published family**, not population-level penetrance or phenotype frequencies. All reported cutaneous findings were apparent from birth; affected adults demonstrate persistence. Severity and extent vary between and within families, and temporal lesions may be bilateral or, in other reported families, unilateral. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5)

| Phenotype and type | HPO code | Onset/course | Observed in four family members | Qualification |
|---|---|---|---:|---|
| Bilateral bitemporal discolored, scar-like dermal depressions — physical manifestation |  | Congenital; persisted into adulthood | 4/4 (100%) | Large and confluent in this family; percentage is within one family, not a population-frequency estimate. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Sparse lateral eyebrows — clinical sign |  | Congenital/early-life facial feature; persistent | 4/4 (100%) | Explicitly described in all four affected relatives; not a population-frequency estimate. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Congenital horizontal nystagmus — clinical sign |  | Congenital; persisted in examined affected individuals | 3/4 (75%) | No visual disturbance or fundus abnormality was found in those evaluated; frequency is family-specific. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Lower-eyelid ectropion — clinical sign |  | Congenital or early-life; persistence documented in adults | 2/4 documented (50%) | Mild bilateral ectropion was reported in two relatives; absence was not established systematically in every other relative. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Distichiasis — clinical sign |  | Congenital/early-life eyelash anomaly; persistent | 2/4 documented (50%) | Explicitly reported in two relatives; additional inward-growing eyelashes occurred in another relative, but were not explicitly labeled distichiasis. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Dysplastic, low-set ears with absent or small earlobes — physical manifestation |  | Congenital; persistent | 4/4 (100%) | Ear morphology varied among relatives; the authors considered it a peculiarity of this family. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5) |
| Ontology annotation status | No verified CURIE available | Not applicable | Not applicable | HPO identifiers are intentionally blank because none were verified in the retrieved sources; no identifier is inferred or invented. |


*Table: Phenotypes documented in the four detailed members of the Graul-Neumann 2009 Brauer–Setleis family. Fractions and percentages describe only this pedigree and must not be interpreted as population frequencies.*

Additional reported signs include puckered periorbital skin, a flattened nasal bridge and broad nasal tip in subtype descriptions; upper-lid lash abnormalities, few or absent lower lashes, occasional lower-forehead vertical depressions, and localized reduction of sweating or sebaceous glands in the FFDD2 disease table. The table reports generally normal teeth and nails and blepharitis in a few cases. These findings should be annotated as **variable or reported**, not assigned invented prevalence percentages. (gnesotto2025focalfacialdermal pages 2-4, oconnor2019ectodermaldysplasias pages 17-18)

**Functional impact:** One affected father had inward-growing eyelashes removed because they scratched his cornea; an affected child had nystagmus but no detected visual or fundus abnormality. Thus ocular examination is clinically relevant, while a general rate of visual disability cannot be calculated. The characteristic lesions are visible facial differences, but FFDD2-specific EQ-5D, SF-36, psychosocial, or other quality-of-life measurements were not found. The proband’s psychomotor development and an affected adult’s intelligence were reported as normal; this does not establish a universal developmental prognosis. Suggested HPO *concepts* for later database matching are congenital temporal skin atrophy/depressions, sparse eyebrows, distichiasis, absent lower eyelashes, ectropion, nystagmus, and low-set dysplastic ears. No numerical HP identifier was independently verified, so none is assigned. (graul‐neumann2009autosomaldominantinheritance pages 1-3, oconnor2019ectodermaldysplasias pages 17-18)

## 4. Genetic and molecular information

The **FFDD2 causal-gene field should remain unassigned**. Consequently there is no FFDD2 variant for ACMG/AMP classification, population allele-frequency calculation, HGNC gene mapping, germline-versus-somatic variant determination, or genotype–phenotype analysis. Likewise, no FFDD2 modifier gene, epigenetic signature, or recurrent chromosomal alteration is established. A normal **46,XX** routine karyotype in one affected child is an individual negative observation, not proof that all structural changes are excluded. (graul‐neumann2009autosomaldominantinheritance pages 1-3, gnesotto2025focalfacialdermal pages 2-4, oconnor2019ectodermaldysplasias pages 17-18)

**Subtype controls:** In a 2010 *FFDD3* study, homozygous TWIST2 nonsense variants **c.324C>T** and **c.486C>T** were identified in two families, with unstable truncated proteins; these are **not FFDD2 variants**. A 2013 *FFDD4* study identified CYP26C1 variants and reported that none of eight examined, **TWIST2-negative type-II-or-III patients** carried CYP26C1 mutations. That group was combined across types II and III; it cannot provide an FFDD2-specific negative-testing rate. FFDD3-related chromosome **1p36.22–p36.21** copy-number findings must likewise not be assigned to FFDD2. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 3-6, slavotinek2013focalfacialdermal pages 1-2, gu2024sonographyoffocal pages 2-2)

## 5. Environmental information

The literature examined does not establish toxins, radiation, pollution, infection, smoking, alcohol, diet, or physical activity as causes, triggers, or protective interventions for FFDD2. No pathogen or zoonotic transmission is implicated. Pregnancy and delivery history can aid the differential diagnosis, but the available case observations do not justify a causal environmental annotation. (graul‐neumann2009autosomaldominantinheritance pages 1-3, tay1996focalfacialdermal pages 1-2, gnesotto2025focalfacialdermal pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain; evidence status is specified at each step:**

1. **An unidentified familial developmental factor** → *is inferred to lead to* altered facial morphogenesis; its identity and whether it is the same in all FFDD2 families remain unknown. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, gnesotto2025focalfacialdermal pages 2-4)
2. **Altered development near the frontonasal–maxillary prominence junction** → *is hypothesized to result in* localized abnormal formation of temporal skin. The anatomical correspondence is reported; a gene-to-fusion-defect causal pathway has **not** been demonstrated for FFDD2. (slavotinek2013focalfacialdermal pages 1-2, gu2024sonographyoffocal pages 2-2, gnesotto2025focalfacialdermal pages 1-2)
3. **Localized abnormal skin formation** → *results in* congenital, atrophic, scar-like bitemporal depressions. In FFDD lesions more broadly, described histology includes thin/flattened epidermis, altered loose dermis and reduced adnexal and subcutaneous structures; those features must not be treated as a quantified, FFDD2-only biopsy signature. (graul‐neumann2009autosomaldominantinheritance pages 1-3, slavotinek2013focalfacialdermal pages 1-2, gnesotto2025focalfacialdermal pages 1-2)
4. **Branch A—facial ectodermal abnormalities** → *are associated with*, rather than proven to cause, sparse eyebrows, abnormal lashes and eyelid findings. **Branch B—other developmental findings** → *may be associated with* dysplastic ears and, in one family, nystagmus; the cause of that family’s nystagmus was explicitly unresolved. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5)
5. **The persistent structural and eyelid findings** → *can result in* visible facial differences and, when lashes turn inward, mechanical corneal irritation; removal of irritating lashes was reported in one affected adult. (graul‐neumann2009autosomaldominantinheritance pages 1-3)

**Upstream versus downstream:** The upstream lesion and protein dysfunction are unknown; the observed downstream phenotype is a localized congenital tissue defect. It would be incorrect to annotate FFDD2 with a demonstrated TWIST2 transcription-factor defect, CYP26C1/retinoic-acid-metabolism defect, Wnt, MAPK, mTOR, or PI3K–AKT pathway lesion. Neither FFDD2-specific cell-lineage tracing nor validated GO biological-process, GO cellular-component, CL cell-type, or UBERON anatomical CURIEs were retrieved. Descriptive candidates for later ontology lookup include facial skin/dermis, epidermis, eyelid, hair follicle, sebaceous gland, and facial-morphogenesis processes; proposed fibroblast, keratinocyte, or neural-crest-cell involvement remains **inference**, not established FFDD2 cellular pathology. No FFDD2-specific metabolic, immune, inflammatory, proteomic, transcriptomic, metabolomic, lipidomic, single-cell, spatial, multi-omics, or functional-screen result was identified. (slavotinek2013focalfacialdermal pages 1-2, graul‐neumann2009autosomaldominantinheritance pages 1-3, gnesotto2025focalfacialdermal pages 2-4, tukel2010homozygousnonsensemutations pages 1-3)

## 7. Anatomy

The primary clinically affected structures are **skin over one or both temples** and, variably, facial hair, eyelid margins and external ears. In the most thoroughly described family, the lesions were large, bilateral, confluent and extended below the eye; other families included unilateral or smaller multiple indentations. The distribution is distinct from the predominantly **preauricular** lesions of FFDD4. Ocular findings warrant examination, but there is no evidence of obligatory internal-organ involvement. A published FFDD case with tetralogy of Fallot was considered a possibly coincidental association by its authors, not an established FFDD2 cardiac phenotype. Subcellular localization cannot be assigned without a demonstrated FFDD2 causal protein. No UBERON, CL or GO cellular-component CURIE is supplied because its identifier and label were not verified. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2, slavotinek2013focalfacialdermal pages 1-2)

## 8. Temporal development

Onset is **congenital**, not an acquired adult-onset disease. Cutaneous marks remained identifiable in affected adults in the family report; individual features and severity varied, but the evidence does not establish a stereotyped progression rate, stages, spontaneous remission, or relapse pattern. Facial development in utero is the plausible period of vulnerability, rather than a proven treatment window. No longitudinal natural-history cohort quantifies change over time. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, gnesotto2025focalfacialdermal pages 1-2)

## 9. Inheritance and population

**Autosomal dominant with variable expressivity and possible incomplete penetrance** is supported by multigenerational families and is the inheritance listed for OMIM 614973 in the retrieved disease table. Older labels describing a recessive “type II” exist, whereas subsequent subtype definitions and possible clinical overlap with type I differ; the precise genetic heterogeneity is unresolved. In a family in which a parent truly has a heterozygous dominant causal allele, the *theoretical allele-transmission probability* per pregnancy is 50%, **not** a measured 50% FFDD2 phenotype risk; the unidentified gene and incomplete penetrance prevent a validated individual recurrence prediction. There is no established founder FFDD2 allele, carrier frequency, sex ratio, ethnic predisposition, population prevalence, annual incidence, anticipation, or germline-mosaicism estimate. Puerto Rican founder-family findings in **TWIST2-related FFDD3** cannot be transferred to FFDD2. (graul‐neumann2009autosomaldominantinheritance pages 3-5, oconnor2019ectodermaldysplasias pages 17-18, masuno1995autosomaldominantinheritance pages 1-2, tukel2010homozygousnonsensemutations pages 1-3)

## 10. Diagnostics

**Clinical assessment is the principal approach:** document congenital temporal depressions, their distribution and asymmetry, eyebrows and upper/lower lashes, eyelid position, ears and other anomalies; examine parents and relatives for subtle signs. Where lash inversion, ectropion or nystagmus is present, an ophthalmologic assessment addresses potential functional complications. The four-person family report documents clinical examination and family photographs; one affected child’s routine karyotype was normal. No validated FFDD2-specific blood, urine, enzyme, circulating, or molecular biomarker was identified. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, gnesotto2025focalfacialdermal pages 2-4)

A biopsy is **not established as mandatory**; when diagnostic uncertainty warrants histopathology, reported FFDD lesions may show epidermal/dermal thinning and loss of adnexal structures, findings that overlap with aplasia cutis congenita. Consider congenital aplasia cutis, other FFDD subtypes, congenital morphea, sebaceous naevus, preauricular pits/tags and scarring. Temporal versus preauricular location and the presence of additional facial features are useful, but phenotype overlap can remain. The **2024 first sonographic FFDD report examined two siblings with FFDD4, not FFDD2**: its differing hyperechoic and hypoechoic dermal appearances are not a validated FFDD2 imaging test. Routine brain MRI, EEG, EMG and other investigations are not established as universal FFDD2 diagnostics. (tay1996focalfacialdermal pages 1-2, slavotinek2013focalfacialdermal pages 1-2, gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-2)

Because the causal gene is unknown, there is **no confirmatory FFDD2 single-gene test or validated disease-specific panel**. A genetics service may consider broad sequencing or chromosomal testing if the presentation is atypical or a different syndromic diagnosis is suspected; that is a differential-diagnosis strategy, **not** proven WES, WGS, CMA, karyotype or FISH yield for FFDD2. TWIST2 or CYP26C1 testing may help assess *other* FFDD subtypes when clinically indicated. No FFDD2-specific RNA-seq, proteomic, metabolomic, epigenomic, liquid-biopsy, repeat-expansion or mitochondrial diagnostic is established; neither population newborn screening nor formal subtype-specific diagnostic criteria were verified. (slavotinek2013focalfacialdermal pages 1-2, graul‐neumann2009autosomaldominantinheritance pages 1-3, gnesotto2025focalfacialdermal pages 2-4, tukel2010homozygousnonsensemutations pages 1-3)

## 11. Outcomes and prognosis

Affected children and adults appear in multigenerational reports, demonstrating survival into adulthood and persistent facial lesions, but **life expectancy, mortality, survival percentages, long-term disability and prognostic biomarkers have not been quantified**. At least some reported affected people had normal intelligence or psychomotor development. Morbidity may include visible cutaneous differences and ocular surface injury from aberrant lashes; whether other abnormalities are syndrome-related must be evaluated individually. No validated FFDD2-specific quality-of-life scores, recovery rate, or treatment-response prediction was identified. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, tay1996focalfacialdermal pages 1-2)

## 12. Treatment and real-world practice

No pharmacological, molecularly targeted, gene, RNA, cell, immune, or corrective treatment is established for **FFDD2 itself**. Care is individualized: assess vision and eyelid position, address symptomatic ocular findings, document any associated anomalies, and offer dermatologic and clinical-genetics evaluation. The most concrete published intervention in the directly relevant family is **removal of inward-growing lashes that scratched the cornea**; its efficacy, adverse-event rate and optimal technique were not formally studied. Cosmetic or reconstructive care might be considered for individual concerns, but no FFDD2-specific procedural algorithm or outcome series was verified. The registry searches produced **no relevant FFDD2 interventional trial or NCT identifier**; no treatment-response percentage or subtype-specific pharmacogenomic guidance is available. NCIT intervention identifiers and CHEBI drug identifiers are intentionally not invented. (graul‐neumann2009autosomaldominantinheritance pages 1-3, gnesotto2025focalfacialdermal pages 2-4, gu2024sonographyoffocal pages 2-2)

## 13. Prevention and counseling

There is no established lifestyle, dietary, vaccination, environmental or medicinal intervention that prevents the congenital disorder. The actionable **secondary/tertiary** measures are early clinical recognition, examination of relatives, prompt assessment of potentially cornea-irritating eyelashes or other ocular symptoms, and individualized care of associated findings. Genetics counseling should explain the evidence for dominant familial transmission, variable expression and possible incomplete penetrance, while explicitly noting that no FFDD2 molecular test currently confirms carrier status or enables variant-directed prenatal/preimplantation testing. No FFDD2-specific screening program, prophylactic medication or public-health prevention measure was identified. (graul‐neumann2009autosomaldominantinheritance pages 1-3, graul‐neumann2009autosomaldominantinheritance pages 3-5, oconnor2019ectodermaldysplasias pages 17-18)

## 14. Other species and natural disease

This entry describes a **human** disorder. No naturally occurring veterinary equivalent of *gene-unresolved FFDD2*, animal breed association, veterinary prevalence, zoonotic transmission, or defined FFDD2 orthologous causal gene was identified. A mouse phenotype resembling **TWIST2-associated FFDD3** is comparative evidence for *that subtype*, not evidence of natural FFDD2 in mice. Species-level NCBITaxon and VBO identifiers are omitted rather than guessed. (tukel2010homozygousnonsensemutations pages 1-3, gnesotto2025focalfacialdermal pages 2-4)

## 15. Experimental models and research gaps

There is **no genotype-validated FFDD2 knockout, knock-in, organoid, iPSC, or cell model**, because no FFDD2 gene is known. Twist2-knockout mice can display thin facial skin, sparse hair and eyelash abnormalities resembling **TWIST2-related Setleis syndrome/FFDD3**; the model cannot establish FFDD2 causality or recapitulation. Priorities for FFDD2-specific research are clinically well-classified multigenerational families, segregation and genomic studies, consistent anatomical and histological documentation, and longitudinal functional and quality-of-life data. No FFDD2-specific CRISPR/RNAi screen or single-cell/spatial study was verified. (tukel2010homozygousnonsensemutations pages 1-3, tukel2010homozygousnonsensemutations pages 3-6, graul‐neumann2009autosomaldominantinheritance pages 3-5)

### Direct primary-source quotations and key recent context

- **Graul-Neumann et al., 2009, human family:** “They had large bitemporal discolored dermal depressions, sparse lateral eyebrows, abnormal eyelashes, and dysplastic and low-set ears.” The abstract reports congenital horizontal nystagmus in **three of four** affected people. [DOI: 10.1002/ajmg.a.32728](https://doi.org/10.1002/ajmg.a.32728). (graul‐neumann2009autosomaldominantinheritance pages 1-3)
- **Tukel et al., 2010, human molecular/in-vitro/mouse evidence for *FFDD3*:** “To identify the gene defect causing autosomal-recessive Setleis syndrome (type III FFDD)…”; its TWIST2 result therefore cannot be assigned to FFDD2. [DOI: 10.1016/j.ajhg.2010.07.009](https://doi.org/10.1016/j.ajhg.2010.07.009). (tukel2010homozygousnonsensemutations pages 1-3)
- **Slavotinek et al., 2013, human sequencing/in-vitro/mouse-expression evidence for *FFDD4*:** “none of the Type II or III patients had CYP26C1 mutations”; the patients were examined together, not as an FFDD2-specific series. [DOI: 10.1093/hmg/dds477](https://doi.org/10.1093/hmg/dds477). (slavotinek2013focalfacialdermal pages 1-2)
- **Gu and Sebaratnam, 2024, clinical imaging of *FFDD4*:** “We report siblings with FFDD type IV and the first sonographic features of any FFDD.” This is a recent application of non-invasive imaging, **not** validation in FFDD2. [DOI: 10.1002/sono.12410](https://doi.org/10.1002/sono.12410). (gu2024sonographyoffocal pages 1-2, gu2024sonographyoffocal pages 2-2)
- **Gnesotto et al., 2025, *FFDD4* cases and subtype review:** “Although the genetic bases of FFDD type I and II remain unknown…” This supports retaining an empty FFDD2 causal-gene field. [DOI: 10.4081/dr.2025.10199](https://doi.org/10.4081/dr.2025.10199). (gnesotto2025focalfacialdermal pages 2-4)

**Ontology and PMID quality control:** The supplied MONDO:0013996 is retained as a *user-provided, unverified mapping*. The retrieved documents verified OMIM 614973 but did not provide verified identifier–label pairs for HP, GO, CL, UBERON, HGNC, CHEBI, NCIT or NCBITaxon for this entry. Accordingly, numerical CURIEs and literature PMIDs not established for the cited papers are not supplied; stable DOI URLs and publication dates identify the underlying sources without fabricating cross-references. (oconnor2019ectodermaldysplasias pages 17-18, OpenTargets Search: focal facial dermal dysplasia type 2, graul‐neumann2009autosomaldominantinheritance pages 1-3)

References

1. (oconnor2019ectodermaldysplasias pages 17-18): Cathal O'Connor, Yuka Asai, and Alan D. Irvine. Ectodermal dysplasias. Harper's Textbook of Pediatric Dermatology, pages 1629-1705, Nov 2019. URL: https://doi.org/10.1002/9781119142812.ch134, doi:10.1002/9781119142812.ch134. This article has 0 citations.

2. (gnesotto2025focalfacialdermal pages 2-4): Laura Gnesotto, Mario Cutrone, Giuseppe Ruggiero, Carla Morando, Anna Belloni Fortina, Annalisa Patrizi, Luigi Naldi, and Andrea Sechi. Focal facial dermal dysplasia type iv: a case series. Dermatology reports, Apr 2025. URL: https://doi.org/10.4081/dr.2025.10199, doi:10.4081/dr.2025.10199. This article has 0 citations.

3. (tukel2010homozygousnonsensemutations pages 1-3): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

4. (slavotinek2013focalfacialdermal pages 1-2): A. Slavotinek, P. Mehrotra, I. Nazarenko, P. Tang, Richard Lao, D. Cameron, Ben C Li, Catherine J. Chu, Christopher M. Chou, A. Marqueling, Mani Yahyavi, K. Cordoro, I. Frieden, T. Glaser, T. Prescott, M. Morren, K. Devriendt, P. Kwok, M. Petkovich, and R. Desnick. Focal facial dermal dysplasia, type iv, is caused by mutations in cyp26c1. Human molecular genetics, 22 4:696-703, Feb 2013. URL: https://doi.org/10.1093/hmg/dds477, doi:10.1093/hmg/dds477. This article has 48 citations and is from a domain leading peer-reviewed journal.

5. (graul‐neumann2009autosomaldominantinheritance pages 1-3): Luitgard M. Graul‐Neumann, Karola M. Stieler, Ulrike Blume‐Peytavi, and Andreas Tzschach. Autosomal dominant inheritance in a large family with focal facial dermal dysplasia (brauer–setleis syndrome). American Journal of Medical Genetics Part A, 149A:746-750, Apr 2009. URL: https://doi.org/10.1002/ajmg.a.32728, doi:10.1002/ajmg.a.32728. This article has 18 citations.

6. (gu2024sonographyoffocal pages 1-2): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

7. (gnesotto2025focalfacialdermal pages 1-2): Laura Gnesotto, Mario Cutrone, Giuseppe Ruggiero, Carla Morando, Anna Belloni Fortina, Annalisa Patrizi, Luigi Naldi, and Andrea Sechi. Focal facial dermal dysplasia type iv: a case series. Dermatology reports, Apr 2025. URL: https://doi.org/10.4081/dr.2025.10199, doi:10.4081/dr.2025.10199. This article has 0 citations.

8. (graul‐neumann2009autosomaldominantinheritance pages 3-5): Luitgard M. Graul‐Neumann, Karola M. Stieler, Ulrike Blume‐Peytavi, and Andreas Tzschach. Autosomal dominant inheritance in a large family with focal facial dermal dysplasia (brauer–setleis syndrome). American Journal of Medical Genetics Part A, 149A:746-750, Apr 2009. URL: https://doi.org/10.1002/ajmg.a.32728, doi:10.1002/ajmg.a.32728. This article has 18 citations.

9. (masuno1995autosomaldominantinheritance pages 1-2): Mitsuo Masuno, Kiyoshi Imaizumi, Yoshio Makita, Mihoko Nakamura, and Yoshikazu Kuroki. Autosomal dominant inheritance in setleis syndrome. American journal of medical genetics, 57 1:57-60, May 1995. URL: https://doi.org/10.1002/ajmg.1320570113, doi:10.1002/ajmg.1320570113. This article has 24 citations.

10. (tay1996focalfacialdermal pages 1-2): Y.-K. TAY, J.G. MORELLI, and W.L. WESTON. Focal facial dermal dysplasia: report of a case with associated cardiac defects. British Journal of Dermatology, 135:607-608, Oct 1996. URL: https://doi.org/10.1046/j.1365-2133.1996.d01-1050.x, doi:10.1046/j.1365-2133.1996.d01-1050.x. This article has 9 citations and is from a highest quality peer-reviewed journal.

11. (tukel2010homozygousnonsensemutations pages 3-6): Turgut Tukel, Dražen Šošić, Lihadh I. Al-Gazali, Mónica Erazo, Jose Casasnovas, Hector L. Franco, James A. Richardson, Eric N. Olson, Carmen L. Cadilla, and Robert J. Desnick. Homozygous nonsense mutations in twist2 cause setleis syndrome. American journal of human genetics, 87 2:289-96, Aug 2010. URL: https://doi.org/10.1016/j.ajhg.2010.07.009, doi:10.1016/j.ajhg.2010.07.009. This article has 83 citations and is from a highest quality peer-reviewed journal.

12. (gu2024sonographyoffocal pages 2-2): Yaron Gu and Deshan Frank Sebaratnam. Sonography of focal facial dermal dysplasia. Sonography, 11:375-377, Feb 2024. URL: https://doi.org/10.1002/sono.12410, doi:10.1002/sono.12410. This article has 1 citations.

13. (OpenTargets Search: focal facial dermal dysplasia type 2): Open Targets Query (focal facial dermal dysplasia type 2, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

## Artifacts

- [Edison artifact artifact-00](Focal_Facial_Dermal_Dysplasia_Type_II-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000025 I have located and cropped both Figure 1, which provides the family pedigree for the multigenerational Brauer-Setleis focal facial ](Focal_Facial_Dermal_Dysplasia_Type_II-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 0 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/9781119142812.ch134` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.