---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:38:56.849219'
end_time: '2026-12-14T17:47:41.912071'
duration_seconds: 525.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RyR2 Calcium Release Deficiency Syndrome
  mondo_id: MONDO:0020745
  category: Genetic
  causal_genes: RYR2
  omim_id: OMIM:115000
  synonyms: VACRDS; autosomal dominant cardiac arrhythmia (Kuhn)
provider_config:
  trajectory_id: 7dfd76ff-c703-4505-975a-2f96f6d369c7
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 7dfd76ff-c703-4505-975a-2f96f6d369c7
trajectory_id: 7dfd76ff-c703-4505-975a-2f96f6d369c7
answer_status: successful
citation_count: 35
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 8
  off_topic: 1
  off_topic_references:
  - DOI:10.1177/1177625017696075
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 9
  verified: 8
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 7
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: RyR2_Calcium_Release_Deficiency_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: RyR2_Calcium_Release_Deficiency_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000062 I have extracted Figure 2 panel D, which
    shows the postpause change in T-wave amplitude for CRDS, SVT, UCA, and CPVT groups.'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RyR2 Calcium Release Deficiency Syndrome
- **MONDO ID:** MONDO:0020745 (if available)
- **Causal gene(s):** RYR2
- **OMIM:** OMIM:115000
- **Synonyms:** VACRDS; autosomal dominant cardiac arrhythmia (Kuhn)
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RyR2 Calcium Release Deficiency Syndrome** covering all of the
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

# RyR2 calcium-release deficiency syndrome: disease-characteristics report

**Scope and evidence status, 14 December 2026.** RyR2 calcium-release deficiency syndrome (CRDS) is a rare inherited cardiac arrhythmia caused by functionally **loss-of-function variants in the causal gene *RYR2***, which encodes the cardiac sarcoplasmic-reticulum calcium-release channel. A person may have a normal resting ECG, structurally normal heart and nondiagnostic exercise test yet remain at risk of ventricular fibrillation and sudden death. CRDS must not be conflated with the usually gain-of-function *RYR2* disorder catecholaminergic polymorphic ventricular tachycardia (CPVT). This report describes aggregated published cases and families, experimental models and trial registrations—not a patient-specific electronic health record. (steinberg2023ryr2ryanodinopathiesfromcalcium pages 1-3, ormerod2022provocationtestingand pages 1-2, porretta2024calciumreleasedeficiency pages 1-2)

The following table separates confirmed disease evidence from suggestive genetic findings.

| Study / year / DOI | Design and denominator | Key quantitative CRDS-specific observation | Important limitation |
|---|---|---|---|
| Tester et al., 2020 — [10.1001/jamacardio.2019.5400](https://doi.org/10.1001/jamacardio.2019.5400) | Molecular-autopsy and pedigree study of two multigenerational Amish families with a homozygous 344,085-bp *RYR2* duplication involving the 5′ UTR/promoter and exons 1–4 | Among 23 duplication-homozygous affected individuals, 22/23 (96%) were symptomatic and 18/23 (78%) died suddenly; heterozygous relatives were clinically unaffected, supporting recessive inheritance. (tester2020identificationofa pages 3-5, tester2020identificationofa pages 5-6) | The original study did not functionally establish loss of RyR2 activity; reduced transcription/translation and haploinsufficiency were explicitly proposed mechanisms, not demonstrated findings. (tester2020identificationofa pages 5-6) |
| Ormerod et al., 2022 — [10.1161/CIRCGEN.121.003589](https://doi.org/10.1161/CIRCGEN.121.003589) | Single extended family carrying heterozygous *RYR2* p.Ala4142Thr; 9 carriers underwent long-burst, long-pause, short-coupled-stimulus electrophysiological testing | Baseline ventricular arrhythmia was inducible in 7/9 carriers. After flecainide, 8/9 had no inducible arrhythmia and the cardiac-arrest survivor had reduced but persistent NSVT. Adding metoprolol increased inducibility in 4/9. (ormerod2022provocationtestingand pages 1-2, ormerod2022provocationtestingand pages 7-9) | Variant- and family-specific, uncontrolled study; EPS-induced arrhythmia may not predict spontaneous events, and long-term clinical benefit or harm from flecainide, β-blockers, or their combination was not established. (ormerod2022provocationtestingand pages 7-9) |
| Ni et al., 2024 — [10.1001/jama.2024.8599](https://doi.org/10.1001/jama.2024.8599) | International multicenter preliminary case-control study: 10 functionally confirmed CRDS cases and 58 controls (45 suspected SVT, 10 unexplained cardiac arrest, 3 genotype-positive CPVT) | After brief tachycardia and a pause, the smallest postpause ΔT-wave amplitude among CRDS cases was 0.250 mV versus a maximum of 0.160 mV among controls—100% separation in this sample. Blinded visual adjudication of 20 tracings yielded 90% sensitivity and 95% specificity. (ni2024aclinicaldiagnostic pages 1-3, ni2024aclinicaldiagnostic pages 8-9) | Only 10 CRDS cases; partly retrospective tracing collection, related participants, and no independent validation. The 90%/95% estimates concern subjective visual review of just 20 selected tracings, not a validated population-screening threshold. (ni2024aclinicaldiagnostic pages 10-11) |
| Giammarino et al., 2026 — [10.1093/europace/euaf303](https://doi.org/10.1093/europace/euaf303) | Retrospective genetic analysis of 169 idiopathic ventricular-fibrillation survivors and molecular autopsy of 279 sudden-unexplained-death-in-the-young cases | Six of 169 IVF patients carried ultra-rare nonsynonymous *RYR2* variants and were labeled potential CRCDS cases, but only 2/6 variants had demonstrated loss of function. In SUDY, 31/279 carried ultra-rare *RYR2* variants, while only 5/279 (2%) had functionally characterized LOF variants consistent with CRCDS. (giammarino2026calciumreleasechannel pages 3-4, giammarino2026calciumreleasechannel pages 6-7, giammarino2026calciumreleasechannel pages 1-2) | Ultra-rarity was a screening criterion, not proof of pathogenicity or loss of function. Most identified variants lacked functional characterization; therefore, the 6/169 and 31/279 figures must not be interpreted as confirmed CRDS prevalence. (giammarino2026calciumreleasechannel pages 3-4, giammarino2026calciumreleasechannel pages 6-7) |


*Table: Primary human evidence supporting the genetic, diagnostic, and therapeutic understanding of CRDS. The table separates functionally confirmed loss-of-function disease from merely ultra-rare RYR2 findings and highlights major limitations.*

## 1. Disease information and identifiers

**Names:** calcium release deficiency syndrome; cardiac ryanodine receptor calcium release deficiency syndrome; RyR2 calcium-release deficiency syndrome; and ventricular arrhythmia due to cardiac ryanodine receptor calcium-release deficiency syndrome (**VACRDS**). A 2026 study also uses **calcium release channel deficiency syndrome (CRCDS)**. The supplied knowledge-base identifier is **MONDO:0020745 (RyR2 calcium release deficiency syndrome)**; its precise current ontology label was not independently verified, so this is a *provisional display label*. Published sources explicitly associate VACRDS with **OMIM 115000**, distinguishing it from CPVT1, **OMIM 604772**. *RYR2* is **HGNC:10484 (ryanodine receptor 2)**. Specific Orphanet, ICD-10/ICD-11 and MeSH entries exclusive to CRDS were not verified; do not automatically reuse CPVT codes. (giammarino2026calciumreleasechannel pages 1-2, boehm2023theroleof pages 3-5, chang2026increasedyieldof pages 3-5)

The name “autosomal dominant cardiac arrhythmia (Kuhn)” was supplied but was not independently corroborated in the retrieved CRDS literature. Likewise, **OMIM 115000 is an identifier for the disorder, not the gene**. (boehm2023theroleof pages 3-5)

## 2. Etiology, risk, protection and gene–environment interaction

**Established cause:** constitutional *RYR2* variants that demonstrably depress RyR2 channel-mediated calcium release. Most characterized examples are heterozygous missense variants segregating in families; a distinct, homozygous 344,085-base-pair tandem duplication involving the *RYR2* promoter/5′ UTR and exons 1–4 segregates with severe disease in Amish families. These are germline inherited-arrhythmia observations, not a somatic-cancer mechanism. Other rare *RYR2* variants, even when computationally predicted damaging, can be benign or cause gain-of-function CPVT. (porretta2024calciumreleasedeficiency pages 4-6, ormerod2022provocationtestingand pages 2-3, tester2020identificationofa pages 3-5, tester2020identificationofa pages 5-6)

**Risk modifiers/triggers:** family history and carrying a functionally confirmed variant are actionable risk indicators. Events may follow exertion or emotion, **but neither is necessary**: sudden events also occur at rest; a negative exercise test does not confer protection. Long-burst/long-pause/short-coupled stimulation reveals a specific electrophysiological vulnerability in experimental models and some families. Sex- or age-specific relative risks, validated common susceptibility loci, proven modifier alleles and quantified effects of diet, smoking, alcohol, occupational toxins or infection have **not** been established for CRDS. Avoid asserting that every affected patient should avoid all exercise; individual exercise advice requires inherited-arrhythmia expertise. (porretta2024calciumreleasedeficiency pages 6-7, ormerod2022provocationtestingand pages 1-2, ormerod2022provocationtestingand pages 6-7, tester2020identificationofa pages 5-6)

**Protective factors:** no protective *RYR2* allele or validated nutritional/environmental intervention was identified. Detecting affected relatives, maintaining prescribed therapy and arranging timely specialist assessment are measures intended to reduce *events*, not prevent inheritance. In a reported cohort, medication nonadherence was associated with 55% of recorded life-threatening events, although this observational association does not establish a treatment effect. (porretta2024calciumreleasedeficiency pages 7-8)

## 3. Phenotypes

Reported manifestations are predominantly **episodic electrical events**, often without a persistent abnormal physical examination. Suggested phenotype annotations below use a verified HPO identifier only when its exact label was checked; other phenotypes are deliberately left as text rather than assigned guessed codes. Percentages refer to the stated, selected samples—not all carriers. (porretta2024calciumreleasedeficiency pages 6-7, ormerod2022provocationtestingand pages 1-2, ni2024aclinicaldiagnostic pages 7-8)

| Manifestation and type | Age, severity, course and observed frequency | Functional/quality-of-life relevance |
|---|---|---|
| Syncope, a symptom: **HP:0001279 (Syncope)** | Can occur in childhood or adulthood, sporadically and abruptly. In the 2024 diagnostic series, **1/10** had unexplained syncope and **5/10** were asymptomatic relatives; the percentage is strongly affected by sampling. | Falls/injury, disrupted activities and need for urgent cardiac assessment; no CRDS-specific validated quality-of-life score. (ni2024aclinicaldiagnostic pages 7-8, ormerod2022provocationtestingand pages 7-9) |
| Sudden cardiac arrest, ventricular tachycardia or ventricular fibrillation, clinical events/signs | Severe and potentially fatal, sometimes the *first* manifestation. **4/10** cases in the diagnostic series had survived arrest. In one extended family, arrest or sudden death occurred without preceding syncope. | Resuscitation, possible device implantation and risk of recurrence; population-wide frequencies remain unknown. (ni2024aclinicaldiagnostic pages 7-8, ormerod2022provocationtestingand pages 6-7) |
| Sudden unexplained cardiac death, outcome | Reported in children and adults. Among **23 ascertainment-selected homozygous Amish individuals**, **18/23 (78%)** died suddenly; this is emphatically **not** the mortality risk for heterozygous CRDS. | Catastrophic loss and implications for family screening. (tester2020identificationofa pages 5-6) |
| Ventricular ectopy/brief nonsustained tachycardia, electrophysiological sign | Often absent or subtle on ordinary ECG or exercise; sometimes detected with **≥5 days** ambulatory recording, at rest, early exercise or recovery. A 2024 review reports **67%** of an earlier selected cohort had negative exercise tests. | May complicate exercise counseling; normal recordings can falsely reassure. (porretta2024calciumreleasedeficiency pages 6-7, ormerod2022provocationtestingand pages 6-7, ormerod2022provocationtestingand pages 2-3) |
| Transient prolonged QT/tall broad T wave after pacing and pause; sometimes baseline bradycardia or QT prolongation, electrophysiological findings | Provoked rather than generally persistent: in ten cases the median first-postpause **QT change was 134.5 ms** and median **T-wave-amplitude change 0.388 mV**. Marked baseline bradycardia/QT prolongation has been described for some severely dysfunctional alleles, not the typical universal presentation. **HP:0001649 (Tachycardia)** can annotate a tachycardia finding but is nonspecific and should not substitute for the documented ventricular rhythm. (ni2024aclinicaldiagnostic pages 8-9, porretta2024calciumreleasedeficiency pages 6-7) | Diagnostic relevance is stronger than evidence of independently measured functional impairment. |
| Atrial arrhythmia; occasional left-ventricular noncompaction or dilated cardiomyopathy, electrophysiological/structural signs | A 2024 review cites atrial arrhythmias in **12%** of a reported cohort; cardiomyopathy has been reported with particular variants including p.I4855M and p.V4606E. Do not generalize these minority findings to all CRDS. | Potential additional monitoring and treatment burden; disease-specific quality-of-life data unavailable. (porretta2024calciumreleasedeficiency pages 6-7, giammarino2026calciumreleasechannel pages 4-6) |

No established CRDS-specific behavioral syndrome, blood chemistry abnormality, universally characteristic biopsy lesion, or standardized EQ-5D/SF-36 distribution was identified. Apparent seizure-like episodes after syncope warrant evaluation for cardiac arrest rather than automatic classification as primary epilepsy; an individual *RYR2* case without functional testing cannot establish a CRDS-specific neurological phenotype. (kao2024p700heterozygousdeletion pages 1-1, porretta2024calciumreleasedeficiency pages 1-2)

## 4. Genetic and molecular characteristics

*RYR2* lies at **1q43** and encodes a very large tetrameric sarcoplasmic-reticulum channel. Published functionally investigated CRDS variants include **NM_001035.2:c.12424G>A, p.(Ala4142Thr)**—absent from population databases examined in the original family report—and p.Asp4646Ala, p.Ser4938Phe and p.Ile4855Met. Functional studies, rather than variant position alone, distinguish reduced channel activity from CPVT-associated increased activity. A 2024 literature review counted **33** variants reported with in-vitro loss-of-function evidence, including **31 heterozygous missense variants** and one single-amino-acid deletion; counts and classifications should be revisited as evidence develops. (porretta2024calciumreleasedeficiency pages 2-4, porretta2024calciumreleasedeficiency pages 4-6, ormerod2022provocationtestingand pages 2-3)

In p.Ala4142Thr-transfected HEK293 cells, caffeine responsiveness and spontaneous store-overload-induced calcium release were reduced. Such assays provide **functional evidence**, but a loss-of-function result does not itself supply an ACMG/AMP pathogenic/likely pathogenic classification, variant-specific penetrance or a universally applicable allele frequency. In a 2026 case series, all six rare variants initially identified in idiopathic-VF survivors were variants of uncertain significance and only **two** had already been functionally demonstrated to be loss-of-function; the six must not all be entered as established pathogenic CRDS alleles. (giammarino2026calciumreleasechannel pages 3-4, ormerod2022provocationtestingand pages 6-7, ormerod2022provocationtestingand pages 2-3)

**Structural variant and expression:** the Amish tandem duplication is homozygous in reported severely affected families and heterozygous in tested unaffected relatives. The **original 2020 discovery paper explicitly said its functional consequence was unknown** and proposed attenuated expression. Later patient-derived cardiomyocyte work, described in subsequent reviews, reported **>50% less *RYR2* transcript and protein** and abnormal stimulated calcium handling. A disease-related expression change must not be mistaken for a demonstrated DNA-methylation or histone-modification mechanism. Established CRDS modifier genes, chromosomal aneuploidies, disease-specific epigenomic changes and clinically validated CRDS multi-omics signatures have not been identified in this evidence set. (keefe2023roleofca^2+ pages 14-16, tester2020identificationofa pages 3-5, tester2020identificationofa pages 5-6)

## 5. Environmental and lifestyle information

CRDS is **not infectious or transmissible**. Exertion, emotional arousal and cardiac pacing can modify *when* a genetically susceptible heart becomes arrhythmic; sudden events also occur at rest, and the Amish series illustrates exertion-related events despite nondiagnostic routine exercise evaluations. A specific causal role for pollution, radiation, pesticides, diet, nicotine or alcohol has not been established; ordinary cardiovascular advice should not be presented as proven CRDS prevention. No pathogen, vector, zoonotic source or disease-specific vaccination is applicable. (porretta2024calciumreleasedeficiency pages 6-7, ormerod2022provocationtestingand pages 1-2, tester2020identificationofa pages 3-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain; experimental observations and inferences are distinguished:**

1. A constitutional loss-of-function *RYR2* allele **leads to** reduced RyR2 channel responsiveness to calcium and/or caffeine; this is experimentally demonstrated for selected alleles, **not every rare *RYR2* variant**. (porretta2024calciumreleasedeficiency pages 4-6, ormerod2022provocationtestingand pages 2-3)
2. Impaired sarcoplasmic-reticulum calcium release/autoregulation **leads to** reduced spontaneous store-overload-induced release and, in experimental models, increased retained luminal calcium and altered calcium-transient timing. The relative contribution varies by allele and preparation. (porretta2024calciumreleasedeficiency pages 2-4, ormerod2022provocationtestingand pages 6-7)
3. Rapid pacing followed by a pause **leads to**, *inferred from mouse preparations and supported by measured postpause transients*, further store loading and an unusually large calcium release on the next stimulated beat despite the channel’s baseline deficiency. This explains why “calcium deficiency” does not mean calcium release is always small. (ni2024aclinicaldiagnostic pages 9-10, ni2024aclinicaldiagnostic pages 10-11)
4. That postpause calcium transient **leads to** prolonged action-potential repolarization and an amplified surface T wave/QT interval; a contribution from electrogenic sodium–calcium exchange is **proposed, not completely established in patients**. (ni2024aclinicaldiagnostic pages 10-11, ni2024aclinicaldiagnostic pages 8-9)
5. **Branch A:** disturbed calcium timing and repolarization **lead to** calcium/electrical alternans and early-afterdepolarization-prone ventricular myocardium; a suitably timed premature beat can **lead to** polymorphic ventricular arrhythmia/VF and then syncope, arrest or death. The detailed transition to clinical VF remains partly model-derived. **Branch B:** with certain more severely suppressing variants, reduced calcium-dependent inactivation or altered pacemaker calcium cycling **may lead to** QT prolongation or bradycardia without the same documented malignant-arrhythmia phenotype; this proposed genotype–function gradient is not a validated clinical prediction rule. (porretta2024calciumreleasedeficiency pages 2-4, porretta2024calciumreleasedeficiency pages 4-6, porretta2024calciumreleasedeficiency pages 6-7, steinberg2023ryr2ryanodinopathiesfromcalcium pages 6-7)

**Contrast:** CPVT is generally associated with excessive *spontaneous diastolic* RyR2 release and delayed afterdepolarizations during catecholamine stimulation; experimental CRDS generally shows reduced spontaneous release and a *postpause/systolic*, early-afterdepolarization-prone phenotype. This distinction matters because a drug or test useful for CPVT cannot be assumed to work identically in CRDS. Relevant processes are calcium-induced calcium release, excitation–contraction coupling, store-overload-induced calcium release, electrogenic sodium–calcium exchange and myocardial repolarization—not an established CRDS-specific Wnt/MAPK/mTOR, immune, inflammatory or metabolic pathway. A verified suggested process annotation is **GO:0010880 (regulation of release of sequestered calcium ion into cytosol by sarcoplasmic reticulum)**; it describes relevant biology, not a CRDS-exclusive molecular signature. (porretta2024calciumreleasedeficiency pages 2-4, porretta2024calciumreleasedeficiency pages 4-6, steinberg2023ryr2ryanodinopathiesfromcalcium pages 6-7)

**Profiling/advanced methods:** patient-derived iPSC cardiomyocytes have demonstrated altered *RYR2* RNA/protein in the duplication context. A later **2026 bioRxiv preprint, not peer-reviewed clinical validation**, modeled p.Glu4146Asp in metabolically matured engineered cardiomyocyte sheets and reported pacing-related electrical/calcium alternans, early-afterdepolarization-associated ectopy and re-entry suppressed by flecainide; those tissue-level observations are variant-specific. No established CRDS-specific clinical single-cell atlas, spatial transcriptomic map, metabolomic/lipidomic diagnostic profile or validated genome-wide CRISPR screen was identified. (keefe2023roleofca^2+ pages 14-16, dababneh2026programmedelectricalstimulation pages 1-3, dababneh2026programmedelectricalstimulation pages 20-22)

## 7. Anatomical structures

The primary affected organ is **UBERON:0000948 (heart)**, particularly ventricular myocardium; atrial rhythm and perhaps sinus-node activity may also be affected. The principal cellular model and proposed pathogenic population is **CL:0000746 (cardiac muscle cell)**, particularly ventricular cardiomyocytes. These are anatomical/cellular annotations, not proof that every cardiac cell population has been profiled in human CRDS. The pertinent subcellular sites are the junctional sarcoplasmic-reticulum calcium store/membrane and coupled sarcolemmal L-type calcium channels and sodium–calcium exchanger. No disease-defining left–right lateralization exists; left-ventricular noncompaction is a reported associated structural finding, not a universal localization. Verified specific GO cellular-component IDs for these compartments were not available in the checked sources, so none are assigned. (porretta2024calciumreleasedeficiency pages 2-4, porretta2024calciumreleasedeficiency pages 6-7, ni2024aclinicaldiagnostic pages 9-10, zaman2017useofbiomedical pages 3-5)

## 8. Temporal development

The genetic substrate is present from conception, but the first recognizable event can occur in childhood, adolescence or adulthood. One family included deaths at ages **12 and 24** and arrests at **19 and 22**, whereas six later putative idiopathic-VF cases had sentinel events at ages **8, 8, 14, 31, 38 and 40 years**—the latter are not all functionally confirmed CRDS. Disease is lifelong; manifestations are often **intermittent**, with long asymptomatic intervals and sometimes abrupt arrest without a prodrome, rather than a documented fixed sequence of early/intermediate/end-stage disease. Spontaneous remission and an age-specific rate of progression have not been demonstrated. Important intervention windows include family identification *before* a first arrest and evaluation immediately after unexplained syncope/arrest. (giammarino2026calciumreleasechannel pages 4-6, ormerod2022provocationtestingand pages 1-2, ormerod2022provocationtestingand pages 2-3, ni2024aclinicaldiagnostic pages 7-8)

## 9. Inheritance, penetrance and population

**Usually autosomal dominant:** many functionally characterized heterozygous missense variants show familial segregation with variable expressivity; apparently unaffected carriers occur. **Recessive exception:** the homozygous Amish promoter/exons 1–4 duplication produced severe disease in two families, while tested heterozygous relatives were clinically unaffected. The investigators reported **22/23 symptomatic** and **18/23 sudden deaths** among selected affected homozygotes, not a general penetrance or population-mortality estimate; the founder interpretation remains an inference from familial/community observations. No validated general CRDS carrier frequency, sex ratio, anticipation phenomenon, germline-mosaicism frequency, ethnic risk ratio or population incidence/prevalence per 100,000 was found. Consanguinity can increase the chance of the particular recessive genotype; it is not required for the dominant forms. (porretta2024calciumreleasedeficiency pages 6-7, ormerod2022provocationtestingand pages 2-3, tester2020identificationofa pages 3-5, tester2020identificationofa pages 5-6)

A **2026** molecular-autopsy analysis, later than the prioritized 2023–2024 work, detected ultra-rare *RYR2* variants in **6/169** idiopathic-VF survivors and **31/279** sudden-unexplained-death-in-the-young cases; **only 2/6** IVF variants and variants in **5/279** death cases had established loss-of-function evidence. These are selected-cohort detection fractions, **not CRDS population prevalence**. All six putative IVF cases had exertion-associated arrests, despite normal or largely nondiagnostic exercise ECGs. (giammarino2026calciumreleasechannel pages 3-4, giammarino2026calciumreleasechannel pages 1-2, giammarino2026calciumreleasechannel pages 4-6)

## 10. Diagnosis and screening

**Clinical approach:** in unexplained cardiac arrest or suspicious familial sudden death, assess event circumstances and pedigree; perform resting 12-lead ECG, ambulatory monitoring, exercise ECG, echocardiography, and, as indicated, cardiac MRI/coronary evaluation and testing for alternative channelopathies. Neither normal resting/exercise results nor occasional exercise PVCs confirm or exclude CRDS. Ambulatory recording for **≥5 days** disclosed infrequent ectopy in some carriers. Routine blood/urine chemistry, biopsy, circulating protein assay, omics test or liquid biopsy is not a validated CRDS diagnostic biomarker. (NCT06188689 chunk 1, ormerod2022provocationtestingand pages 6-7, ormerod2022provocationtestingand pages 2-3)

**Genetic diagnosis:** choose an inherited-arrhythmia/cardiac-arrest panel containing *RYR2* and differential-diagnosis genes; use targeted familial-variant testing for relatives. Exome sequencing and genome sequencing can identify coding variants; specifically assess copy-number and promoter/exon duplications when clinically indicated, since the Amish lesion required dedicated CNV investigation. Family segregation, phenotype and population rarity aid classification, but **functional demonstration of RyR2 loss of function remains particularly important** for separating CRDS from gain-of-function CPVT and neutral *RYR2* findings. Single-gene *RYR2* testing is reasonable when a familial variant is known. CMA can assist with large CNVs; routine karyotype, FISH, mitochondrial testing and repeat-expansion assays do not have an established routine role. No unique blood-based RNA-sequencing or protein test has been validated. (NCT06188689 chunk 1, porretta2024calciumreleasedeficiency pages 1-2, ormerod2022provocationtestingand pages 2-3, tester2020identificationofa pages 3-5)

**Provocation:** in a preliminary 2024 multicenter case–control study of **10 functionally confirmed cases from six families versus 58 controls**, a brief paced or spontaneous tachycardia followed by a pause produced a markedly increased first-postpause T-wave amplitude. The smallest measured case increase (**0.250 mV**) exceeded the largest control increase (**0.160 mV**) in this sample; change in QT overlapped. **Blinded visual assessment of 20 selected tracings**, a separate analysis, achieved **90% sensitivity and 95% specificity**. This is **not yet a validated population-screening test**: the sample was small and partly retrospective, and larger studies are underway. Earlier invasive long-burst/long-pause/short-coupled stimulation induced ventricular arrhythmia in **7/9** carriers tested in one family but may induce dangerous rhythms and has uncertain generalizability. (ni2024aclinicaldiagnostic pages 1-3, ni2024aclinicaldiagnostic pages 10-11, ormerod2022provocationtestingand pages 1-2, ormerod2022provocationtestingand pages 7-9, ni2024aclinicaldiagnostic pages 8-9, ni2024aclinicaldiagnostic media 05685dc9)

**Differential:** CPVT typically shows adrenergic/exercise-associated escalating ventricular ectopy and generally *RYR2* gain of function; *RYR2* exon-3 deletion syndrome, congenital long-QT disorders, Brugada syndrome, cardiomyopathy, ischemic disease and idiopathic VF require separate evaluation. A 2024 JAMA study directly contrasted CRDS with functionally established *RYR2*-gain-of-function CPVT and unexplained-arrest controls, including two rare but experimentally function-neutral *RYR2* variants. No CRDS-specific universal society diagnostic scoring system or population/newborn screening program was verified. (steinberg2023ryr2ryanodinopathiesfromcalcium pages 6-7, ni2024aclinicaldiagnostic pages 4-6, ni2024aclinicaldiagnostic pages 7-8)

## 11. Outcomes and prognosis

The principal serious outcomes are recurrent ventricular arrhythmia, cardiac arrest and sudden death; atrial arrhythmia and occasional structural abnormalities can add morbidity. The apparent **78% mortality** in selected Amish homozygotes must not be extrapolated to the usual heterozygous patient. One 2024 review cites **19% breakthrough events during approximately eight years of follow-up** in a reported treated cohort, but heterogeneous ascertainment and therapies preclude a reliable untreated-versus-treated survival comparison. No robust 5-year/10-year survival rate, general life expectancy, disability score, validated prognostic risk calculator or CRDS-specific prognostic blood biomarker was identified. Prior arrest, clinically suspicious family history and inducibility are potentially useful risk signals; whether an electrophysiology response predicts future spontaneous events remains unproven. No CRDS-specific EQ-5D, SF-36 or PROMIS estimate was located. (porretta2024calciumreleasedeficiency pages 6-7, porretta2024calciumreleasedeficiency pages 7-8, ormerod2022provocationtestingand pages 7-9, tester2020identificationofa pages 5-6)

## 12. Treatment and real-world implementation

**Specialist-led strategy:** recognize the loss-of-function subtype, evaluate relatives and baseline cardiac structure, treat documented malignant ventricular arrhythmia/arrest according to emergency and inherited-arrhythmia practice, then individualize antiarrhythmic medication and consideration of an implantable cardioverter-defibrillator (ICD). A single-family human electrophysiology experiment found that **flecainide abolished inducible arrhythmia in eight of nine**, while reducing—but not abolishing—it in the cardiac-arrest survivor. This supports a candidate drug response, **not a measured reduction in sudden-death rate**. Flecainide is a sodium-channel-blocking antiarrhythmic with effects on cardiac calcium-related electrophysiology; its specific protective mechanism in CRDS patients has not been definitively partitioned into sodium-channel versus RyR2 effects. Cardiac monitoring and individual assessment of contraindications/adverse effects are necessary. (porretta2024calciumreleasedeficiency pages 7-8, ormerod2022provocationtestingand pages 1-2, ormerod2022provocationtestingand pages 7-9)

**β-Blockers** were used frequently in one reported cohort, but comparative effectiveness is uncertain; metoprolol *added after flecainide* increased stimulation-induced arrhythmia in **4/9** family members. This does **not** establish that all β-blockers are harmful alone or that combination treatment always causes clinical events. **Quinidine** suppressed arrhythmia in CRDS model hearts, without persuasive CRDS-specific controlled human outcome data. Affected survivors or selected higher-risk patients may receive an **ICD**; two additional relatives in the Ormerod family received ICDs after sustained arrhythmia was induced. There is no validated CRDS-wide primary-prevention implantation threshold, and device harms matter particularly in young carriers. Left cardiac sympathetic denervation appeared among treatments received by an individual in a later *putative* case series, not as proven CRDS therapy. No disease-approved gene editing, RNA therapy, cell therapy, immunotherapy or genotype-guided pharmacogenomic dosing protocol was identified. **NCIT intervention identifiers were not verified** and therefore are not assigned to medications, defibrillators or procedures. (porretta2024calciumreleasedeficiency pages 7-8, giammarino2026calciumreleasechannel pages 4-6, ormerod2022provocationtestingand pages 7-9)

**Ongoing real-world research:** the [International CRDS Registry, NCT06508164](https://clinicaltrials.gov/study/NCT06508164), first posted **18 July 2024**, is an observational project targeting **500** people across functionally confirmed, truncating/CNV and function-neutral comparison arms to study phenotype, risk and treatment; its enrollment target is **not** the number of known cases. The [DIAGNOSE CRDS study, NCT06188689](https://clinicaltrials.gov/study/NCT06188689), first posted **3 January 2024**, is an interventional **diagnostic**, not drug-efficacy, study targeting **400** participants to assess postpacing ΔT-wave/ΔQT. Both were listed as recruiting in the retrieved records; the protocols do not establish treatment benefit. (NCT06508164 chunk 1, NCT06188689 chunk 1)

## 13. Prevention

**Primary genetic prevention:** an inherited variant cannot be prevented by vaccination or lifestyle changes. Genetic counseling can discuss inheritance and reproductive options; for the Amish duplication, identifying unaffected heterozygotes permits informed premarital/reproductive counseling and identifying homozygotes may avert unrecognized risk. **Secondary prevention:** cascade test relatives for a *confirmed familial variant*, evaluate suspicious syncope and unexplained arrests, and consider specialist-directed prophylaxis even when ordinary exercise tests are normal. **Tertiary prevention:** individualized drug adherence, appropriate device therapy where indicated, follow-up of rhythm and cardiac structure, and emergency response planning seek to prevent further arrest. Avoid treating an unclassified *RYR2* VUS as a confirmed CRDS diagnosis or imposing blanket activity restrictions without individualized assessment. Neither universal population screening nor a vaccine is established. (NCT06508164 chunk 1, NCT06188689 chunk 1, ormerod2022provocationtestingand pages 2-3, tester2020identificationofa pages 3-5, tester2020identificationofa pages 5-6)

## 14. Other species and naturally occurring disease

Human disease occurs in **NCBITaxon:9606 (Homo sapiens)**; experimental models use **NCBITaxon:10090 (Mus musculus)** with engineered *Ryr2* variants. The orthologous mouse gene is *Ryr2*; an independently checked mouse NCBI Gene ID was not available and is not supplied. No convincingly documented **naturally occurring**, functionally confirmed *RYR2*-loss-of-function CRDS syndrome or disease-specific breed/VBO designation in dogs, horses or wildlife was identified. Other animal arrhythmias and Boxer-dog calstabin-related disease **should not** be labeled natural CRDS. No zoonotic transmission or cross-species infection applies. Conservation of cardiac RyR2 calcium-release physiology supports modeling but does not guarantee species-identical arrhythmia thresholds. (ni2024aclinicaldiagnostic pages 9-10, ni2024aclinicaldiagnostic pages 6-7)

## 15. Disease models, uses and limits

**Knock-in mice:** heterozygous *Ryr2*-Asp4646Ala and *Ryr2*-Ile4855Met models were used in the **2024 JAMA** study. Burst pacing plus a pause reproduced human postpause repolarization abnormalities; isolated Asp4646Ala hearts showed a larger postpause calcium transient than wild-type hearts. Gain-of-function *Ryr2*-Arg4496Cys CPVT mice served as mechanistically informative **controls, not CRDS models**. These approaches investigate calcium cycling, arrhythmia triggers and candidate medicines; mouse heart rate and pacing parameters differ markedly from humans. (ni2024aclinicaldiagnostic pages 9-10, ni2024aclinicaldiagnostic pages 6-7, ni2024aclinicaldiagnostic pages 8-9)

**Cellular models:** p.Ala4142Thr-expressing HEK293 cells established reduced caffeine response and store-overload-induced release but are **not cardiomyocytes**; patient-derived Amish iPSC-cardiomyocytes were used to examine channel expression/calcium handling. Genome-edited p.Glu4146Asp iPSC-cardiomyocyte sheets in a **2026 preprint** modeled tissue-level alternans and triggered/re-entrant activity but tested one allele and await broader independent validation. Appropriate resources for future work include genetically defined mouse repositories and cardiac iPSC collections; a verified strain-specific MGI accession was not available. No established CRDS-specific zebrafish, fruit-fly, worm or organoid model was verified. (dababneh2026programmedelectricalstimulation pages 1-3, dababneh2026programmedelectricalstimulation pages 20-22, keefe2023roleofca^2+ pages 14-16, ormerod2022provocationtestingand pages 6-7, ormerod2022provocationtestingand pages 2-3)

### Evidence provenance and quotations

Primary studies with directly checked article URLs and dates include [Tester *et al.*, *JAMA Cardiology*, online 8 January 2020](https://doi.org/10.1001/jamacardio.2019.5400), [Ormerod *et al.*, *Circulation: Genomic and Precision Medicine*, February 2022](https://doi.org/10.1161/CIRCGEN.121.003589), [Ni *et al.*, *JAMA*, online 20 June 2024; issue 16 July 2024](https://doi.org/10.1001/jama.2024.8599), and [Giammarino *et al.*, *Europace*, online 5 March 2026](https://doi.org/10.1093/europace/euaf303). Recent expert syntheses are [Steinberg *et al.*, *Europace*, June 2023](https://doi.org/10.1093/europace/euad156) and [Porretta *et al.*, *Cardiogenetics*, published 11 November 2024](https://doi.org/10.3390/cardiogenetics14040017). Foundational experimental work, cited in the checked review but not independently accessible as full text here, is [Sun *et al.*, *Science Translational Medicine*, 2021](https://doi.org/10.1126/scitranslmed.aba7287); avoid attributing unverified exact measurements to that paper. **PMIDs were not independently verified in the retrieved material and are therefore deliberately not invented.** (ni2024aclinicaldiagnostic pages 1-3, porretta2024calciumreleasedeficiency pages 8-10, giammarino2026calciumreleasechannel pages 1-2, ormerod2022provocationtestingand pages 1-2, porretta2024calciumreleasedeficiency pages 1-2, tester2020identificationofa pages 5-6)

Two exact **primary abstract** statements illustrate the clinical problem: Ormerod *et al.* report that “**Administration of flecainide substantially reduced arrhythmia inducibility in this subject and abolished arrhythmia in all others**,” describing an electrophysiological—not survival—endpoint; Ni *et al.* conclude, “**If these findings are confirmed in larger studies, this easy to perform maneuver may serve as an effective clinical diagnostic test for CRDS**.” The latter conditional wording is essential: diagnostic validation and optimal treatment remain open questions. (ni2024aclinicaldiagnostic pages 1-3, ormerod2022provocationtestingand pages 1-2)

References

1. (steinberg2023ryr2ryanodinopathiesfromcalcium pages 1-3): Christian Steinberg, Thomas M Roston, Christian van der Werf, Shubhayan Sanatani, S R Wayne Chen, Arthur A M Wilde, and Andrew D Krahn. Ryr2-ryanodinopathies: from calcium overload to calcium deficiency. Europace, Jun 2023. URL: https://doi.org/10.1093/europace/euad156, doi:10.1093/europace/euad156. This article has 83 citations and is from a domain leading peer-reviewed journal.

2. (ormerod2022provocationtestingand pages 1-2): Julian O.M. Ormerod, Elizabeth Ormondroyd, Yanhui Li, John Taylor, Jinhong Wei, Wenting Guo, Ruiwu Wang, Caroline N.S. Sarton, Karen McGuire, Helene M.P. Dreau, Jenny C. Taylor, Matthew R. Ginks, Kim Rajappan, S.R. Wayne Chen, and Hugh Watkins. Provocation testing and therapeutic response in a newly described channelopathy: ryr2 calcium release deficiency syndrome. Circulation: Genomic and Precision Medicine, Feb 2022. URL: https://doi.org/10.1161/circgen.121.003589, doi:10.1161/circgen.121.003589. This article has 41 citations.

3. (porretta2024calciumreleasedeficiency pages 1-2): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

4. (tester2020identificationofa pages 3-5): David J. Tester, Hannah M. Bombei, Kristi K. Fitzgerald, John R. Giudicessi, Beth A. Pitel, Erik C. Thorland, Barbara G. Russell, Samantha K. Hamrick, C. S. John Kim, Carla M. Haglund-Turnquist, Christopher L. Johnsrude, Dianne L. Atkins, Luis A. Ochoa Nunez, Ian Law, Joel Temple, and Michael J. Ackerman. Identification of a novel homozygous multi-exon duplication in <i>ryr2</i> among children with exertion-related unexplained sudden deaths in the amish community. JAMA Cardiology, 5:340, Mar 2020. URL: https://doi.org/10.1001/jamacardio.2019.5400, doi:10.1001/jamacardio.2019.5400. This article has 30 citations and is from a highest quality peer-reviewed journal.

5. (tester2020identificationofa pages 5-6): David J. Tester, Hannah M. Bombei, Kristi K. Fitzgerald, John R. Giudicessi, Beth A. Pitel, Erik C. Thorland, Barbara G. Russell, Samantha K. Hamrick, C. S. John Kim, Carla M. Haglund-Turnquist, Christopher L. Johnsrude, Dianne L. Atkins, Luis A. Ochoa Nunez, Ian Law, Joel Temple, and Michael J. Ackerman. Identification of a novel homozygous multi-exon duplication in <i>ryr2</i> among children with exertion-related unexplained sudden deaths in the amish community. JAMA Cardiology, 5:340, Mar 2020. URL: https://doi.org/10.1001/jamacardio.2019.5400, doi:10.1001/jamacardio.2019.5400. This article has 30 citations and is from a highest quality peer-reviewed journal.

6. (ormerod2022provocationtestingand pages 7-9): Julian O.M. Ormerod, Elizabeth Ormondroyd, Yanhui Li, John Taylor, Jinhong Wei, Wenting Guo, Ruiwu Wang, Caroline N.S. Sarton, Karen McGuire, Helene M.P. Dreau, Jenny C. Taylor, Matthew R. Ginks, Kim Rajappan, S.R. Wayne Chen, and Hugh Watkins. Provocation testing and therapeutic response in a newly described channelopathy: ryr2 calcium release deficiency syndrome. Circulation: Genomic and Precision Medicine, Feb 2022. URL: https://doi.org/10.1161/circgen.121.003589, doi:10.1161/circgen.121.003589. This article has 41 citations.

7. (ni2024aclinicaldiagnostic pages 1-3): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

8. (ni2024aclinicaldiagnostic pages 8-9): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

9. (ni2024aclinicaldiagnostic pages 10-11): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

10. (giammarino2026calciumreleasechannel pages 3-4): Lucilla Giammarino, Raquel Neves, David J Tester, Sahej Bains, Vanessa Karlinski Vizentin, J Martijn Bos, John R Giudicessi, and Michael J Ackerman. Calcium release channel deficiency syndrome in patients diagnosed with idiopathic ventricular fibrillation and decedents classified as sudden unexplained death in the young. Europace, Feb 2026. URL: https://doi.org/10.1093/europace/euaf303, doi:10.1093/europace/euaf303. This article has 2 citations and is from a domain leading peer-reviewed journal.

11. (giammarino2026calciumreleasechannel pages 6-7): Lucilla Giammarino, Raquel Neves, David J Tester, Sahej Bains, Vanessa Karlinski Vizentin, J Martijn Bos, John R Giudicessi, and Michael J Ackerman. Calcium release channel deficiency syndrome in patients diagnosed with idiopathic ventricular fibrillation and decedents classified as sudden unexplained death in the young. Europace, Feb 2026. URL: https://doi.org/10.1093/europace/euaf303, doi:10.1093/europace/euaf303. This article has 2 citations and is from a domain leading peer-reviewed journal.

12. (giammarino2026calciumreleasechannel pages 1-2): Lucilla Giammarino, Raquel Neves, David J Tester, Sahej Bains, Vanessa Karlinski Vizentin, J Martijn Bos, John R Giudicessi, and Michael J Ackerman. Calcium release channel deficiency syndrome in patients diagnosed with idiopathic ventricular fibrillation and decedents classified as sudden unexplained death in the young. Europace, Feb 2026. URL: https://doi.org/10.1093/europace/euaf303, doi:10.1093/europace/euaf303. This article has 2 citations and is from a domain leading peer-reviewed journal.

13. (boehm2023theroleof pages 3-5): Bernhard M. Boehm, Jochen Gaa, Petra Hoppmann, Eimo Martens, and Dominik S. Westphal. The role of ryr2 in atrial fibrillation. Case Reports in Cardiology, 2023:1-5, Mar 2023. URL: https://doi.org/10.1155/2023/6555998, doi:10.1155/2023/6555998. This article has 4 citations.

14. (chang2026increasedyieldof pages 3-5): Yuchen Chang, Emma M. Rath, Magdalena Soka, Emma S. Singer, Gunjan Trivedi, Charlotte Burns, Rachel Austin, Tiffany Boughtwood, Jaye S. Brown, Sarah Casauria, Belinda Chong, Jasmina Cvetkovska, Sally L. Dunwoodie, Sebastian Lunke, Tessa Mattiske, Julie McGaughran, Sarah-Jane Pantaleo, Michael C.J. Quinn, Chris Semsarian, Ivan Macciocca, Jodie Ingles, Diane Fatkin, Eleni Giannoulatou, Richard D. Bagnall, Adam Hill, Alejandro Metke, Alessandra Bray, Alison McLean, Alison Trainer, Amali Mallawaarachchi, Andreas Pflaumer, Andrew Davis, Andrew Kelly, Angela Overkov, Annabel Enriquez, Ansley Morrish, Ari E. Horton, Belinda Chong, Belinda Gray, Bernadette Hanna, Carla Smerdon, Carmen Herrera, Caroline Medi, Cassie Greer, Chai-Ann Ng, Charlotte Burns, Chirag Patel, Chris Barnett, Chris Semsarian, David Elliott, David Mowat, David Winlaw, Debjani Das, Denise Howting, Denisse Garza, Di Milnes, Diane Fatkin, Dimithu Alankarage, Dominica Zentner, Dotti Tang, Edwin Kirk, Eleni Giannoulatou, Ellenore Martin, Emma M. Rath, Emma S. Singer, Eric Haan, Evanthia O. Madelli, Felicity Collins, Fiona Cunningham, Gavin Chapman, Gemma Correnti, Georgie Hollingsworth, Georgina Hollway, Gillian M. Blue, Giulia Valente, Gunjan Trivedi, Hariharan Raju, Heather Chalinor, Helen Mountain, Isabella Sherburn, Ivan Macciocca, Jacob Mathew, James McNamara, Jamie Vandenberg, Janette Hayward, Janine Smith, Jason Davis, Jaye Brown, Jessica Taylor, Jim Morwood, Jitendra Vohra, Joanne Isbister, Jodie Ingles, John J. Atherton, Jonathan Rogers, Jonathon Lipton, Jordan Thorpe, Julia Dobbins, Julia Mansour, Julie McGaughran, Karin van Spaendonck-Zwarts, Kathryn Waddel-Smith, Kathy Cox, Kathy Wu, Keri Finlay, Kirsten Boggs, Kunal Verma, Laura Gongolidis, Laura Yeates, Lesley Ades, Leslie Burnett, Linda Wornham, Lisa Worgan, Magdalena Soka, Marie-Jo Brion, Mark Perrin, Mark Ryan, Mary-Clare Sherlock, Mathew Wallis, Mathilda Haas, Matilda Jackson, Matthew Perry, Matthew Regan, Meredith Wilson, Michael Bogwitz, Michael C.J. Quinn, Michael Milward, Michel Tchan, Michelle Cao, Michelle de Silva, Miranda Vidgen, Miriam Fine, Mohammad Al-Shinnag, Monique Ohanian, Morgan Almog, Natalie Nowak, Nathan Dwyer, Nicholas Pachter, Nicola Den Elzen, Nicola K. Poplawski, Nicole Schonrock, Noelia Nunez Martinez, Paul De Fazio, Paul James, Paul MacIntyre, Paul Scuffham, Peta Phillips, Preeti Punni, Rachel Austin, Rachel Pope-Couston, Raymond Sy, Renee Johnson, Renee Smyth, Richard D. Bagnall, Richard Harvey, Rob Bryson Richardson, Robert G. Weintraub, Sally L. Dunwoodie, Sarah Casauria, Sarah King-Smith, Sarah Kummerfeld, Sarah Sandaradura, Sarah-Jane Pantaleo, Sebastian Lunke, Shelby Taylor, Simon Bodek, Sinead O’Sullivan, Sophie Devery, Stefanie Elbracht-Leong, Sulekha Rajagopalan, Tessa Mattiske, Theosodia Charitou, Thuan Phuong, Tiffany Boughtwood, Timo Lassman, Tina Thompson, Vanessa Fear, Will Carr, Yuchen Chang, and Zornitza Stark. Increased yield of genetic diagnoses in inherited heart diseases using expanded genome and rna-splicing analyses. Genetics in Medicine, 28:101626, Jan 2026. URL: https://doi.org/10.1016/j.gim.2025.101626, doi:10.1016/j.gim.2025.101626. This article has 2 citations and is from a highest quality peer-reviewed journal.

15. (porretta2024calciumreleasedeficiency pages 4-6): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

16. (ormerod2022provocationtestingand pages 2-3): Julian O.M. Ormerod, Elizabeth Ormondroyd, Yanhui Li, John Taylor, Jinhong Wei, Wenting Guo, Ruiwu Wang, Caroline N.S. Sarton, Karen McGuire, Helene M.P. Dreau, Jenny C. Taylor, Matthew R. Ginks, Kim Rajappan, S.R. Wayne Chen, and Hugh Watkins. Provocation testing and therapeutic response in a newly described channelopathy: ryr2 calcium release deficiency syndrome. Circulation: Genomic and Precision Medicine, Feb 2022. URL: https://doi.org/10.1161/circgen.121.003589, doi:10.1161/circgen.121.003589. This article has 41 citations.

17. (porretta2024calciumreleasedeficiency pages 6-7): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

18. (ormerod2022provocationtestingand pages 6-7): Julian O.M. Ormerod, Elizabeth Ormondroyd, Yanhui Li, John Taylor, Jinhong Wei, Wenting Guo, Ruiwu Wang, Caroline N.S. Sarton, Karen McGuire, Helene M.P. Dreau, Jenny C. Taylor, Matthew R. Ginks, Kim Rajappan, S.R. Wayne Chen, and Hugh Watkins. Provocation testing and therapeutic response in a newly described channelopathy: ryr2 calcium release deficiency syndrome. Circulation: Genomic and Precision Medicine, Feb 2022. URL: https://doi.org/10.1161/circgen.121.003589, doi:10.1161/circgen.121.003589. This article has 41 citations.

19. (porretta2024calciumreleasedeficiency pages 7-8): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

20. (ni2024aclinicaldiagnostic pages 7-8): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

21. (giammarino2026calciumreleasechannel pages 4-6): Lucilla Giammarino, Raquel Neves, David J Tester, Sahej Bains, Vanessa Karlinski Vizentin, J Martijn Bos, John R Giudicessi, and Michael J Ackerman. Calcium release channel deficiency syndrome in patients diagnosed with idiopathic ventricular fibrillation and decedents classified as sudden unexplained death in the young. Europace, Feb 2026. URL: https://doi.org/10.1093/europace/euaf303, doi:10.1093/europace/euaf303. This article has 2 citations and is from a domain leading peer-reviewed journal.

22. (kao2024p700heterozygousdeletion pages 1-1): Eric Kao, Elizabeth Mizerik, Yishay Ben Moshe, Nichole Owen, and Liesbeth Vossaert. P700: heterozygous deletion of valine at position 2321 of ryr2 in two siblings with sudden cardiac death. Genetics in Medicine Open, 2:101604, Jan 2024. URL: https://doi.org/10.1016/j.gimo.2024.101604, doi:10.1016/j.gimo.2024.101604. This article has 0 citations and is from a peer-reviewed journal.

23. (porretta2024calciumreleasedeficiency pages 2-4): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

24. (keefe2023roleofca^2+ pages 14-16): Joshua A. Keefe, Oliver M. Moore, Kevin S. Ho, and Xander H. T. Wehrens. Role of ca^2+ in healthy and pathologic cardiac function: from normal excitation–contraction coupling to mutations that cause inherited arrhythmia. Archives of Toxicology, 97:73-92, Oct 2022. URL: https://doi.org/10.1007/s00204-022-03385-0, doi:10.1007/s00204-022-03385-0. This article has 56 citations and is from a highest quality peer-reviewed journal.

25. (ni2024aclinicaldiagnostic pages 9-10): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

26. (steinberg2023ryr2ryanodinopathiesfromcalcium pages 6-7): Christian Steinberg, Thomas M Roston, Christian van der Werf, Shubhayan Sanatani, S R Wayne Chen, Arthur A M Wilde, and Andrew D Krahn. Ryr2-ryanodinopathies: from calcium overload to calcium deficiency. Europace, Jun 2023. URL: https://doi.org/10.1093/europace/euad156, doi:10.1093/europace/euad156. This article has 83 citations and is from a domain leading peer-reviewed journal.

27. (dababneh2026programmedelectricalstimulation pages 1-3): Saif F. Dababneh, Alia Arslanova, Mariam Butt, Torin Halvorson, Thomas M. Roston, Jason D. Roberts, Seiko Ohno, Farah Jayousi, Philipp F. Lange, Leif Hove-Madsen, Robert A. Rose, Edwin D.W. Moore, Filip Van Petegem, Shubhayan Sanatani, S.R. Wayne Chen, Glen F. Tibbits, and Maksymilian Prondzynski. Programmed electrical stimulation in human ipsc-derived cardiomyocytes reveals mechanisms of lethal arrhythmias in calcium release deficiency syndrome. bioRxiv, Apr 2026. URL: https://doi.org/10.64898/2026.04.09.717574, doi:10.64898/2026.04.09.717574. This article has 0 citations.

28. (dababneh2026programmedelectricalstimulation pages 20-22): Saif F. Dababneh, Alia Arslanova, Mariam Butt, Torin Halvorson, Thomas M. Roston, Jason D. Roberts, Seiko Ohno, Farah Jayousi, Philipp F. Lange, Leif Hove-Madsen, Robert A. Rose, Edwin D.W. Moore, Filip Van Petegem, Shubhayan Sanatani, S.R. Wayne Chen, Glen F. Tibbits, and Maksymilian Prondzynski. Programmed electrical stimulation in human ipsc-derived cardiomyocytes reveals mechanisms of lethal arrhythmias in calcium release deficiency syndrome. bioRxiv, Apr 2026. URL: https://doi.org/10.64898/2026.04.09.717574, doi:10.64898/2026.04.09.717574. This article has 0 citations.

29. (zaman2017useofbiomedical pages 3-5): Shadia Zaman, Sirarat Sarntivijai, and Darrell R Abernethy. Use of biomedical ontologies for integration of biological knowledge for learning and prediction of adverse drug reactions. Gene Regulation and Systems Biology, Mar 2017. URL: https://doi.org/10.1177/1177625017696075, doi:10.1177/1177625017696075. This article has 18 citations and is from a peer-reviewed journal.

30. (NCT06188689 chunk 1):  Evaluation of A Clinical Diagnostic Test for CRDS. Population Health Research Institute. 2023. ClinicalTrials.gov Identifier: NCT06188689

31. (ni2024aclinicaldiagnostic media 05685dc9): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

32. (ni2024aclinicaldiagnostic pages 4-6): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

33. (NCT06508164 chunk 1):  International CRDS Registry. Population Health Research Institute. 2024. ClinicalTrials.gov Identifier: NCT06508164

34. (ni2024aclinicaldiagnostic pages 6-7): Mingke Ni, Ziv Dadon, Julian O. M. Ormerod, Johan Saenen, Wiert F. Hoeksema, Pavel Antiperovitch, Rafik Tadros, Morten K. Christiansen, Christian Steinberg, Marine Arnaud, Shanshan Tian, Bo Sun, John Paul Estillore, Ruiwu Wang, Habib R. Khan, Thomas M. Roston, Andrea Mazzanti, John R. Giudicessi, Konstantinos C. Siontis, Aiman Alak, J. Gabriel Acosta, Syamkumar M. Divakara Menon, Nigel S. Tan, Christian van der Werf, Babak Nazer, Hari Vivekanantham, Tanvi Pandya, Jennifer Cunningham, Lorne J. Gula, Jorge A. Wong, Guy Amit, Melvin M. Scheinman, Andrew D. Krahn, Michael J. Ackerman, Silvia G. Priori, Michael H. Gollob, Jeff S. Healey, Frederic Sacher, Eyal Nof, Michael Glikson, Arthur A. M. Wilde, Hugh Watkins, Henrik K. Jensen, Pieter G. Postema, Bernard Belhassen, S. R. Wayne Chen, and Jason D. Roberts. A clinical diagnostic test for calcium release deficiency syndrome. JAMA, 332:204, Jul 2024. URL: https://doi.org/10.1001/jama.2024.8599, doi:10.1001/jama.2024.8599. This article has 27 citations.

35. (porretta2024calciumreleasedeficiency pages 8-10): Alessandra P. Porretta, Etienne Pruvot, and Zahurul A. Bhuiyan. Calcium release deficiency syndrome (crds): rethinking “atypical” catecholaminergic polymorphic ventricular tachycardia. Cardiogenetics, 14:211-220, Nov 2024. URL: https://doi.org/10.3390/cardiogenetics14040017, doi:10.3390/cardiogenetics14040017. This article has 5 citations.

## Artifacts

- [Edison artifact artifact-00](RyR2_Calcium_Release_Deficiency_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000062 I have extracted Figure 2 panel D, which shows the postpause change in T-wave amplitude for CRDS, SVT, UCA, and CPVT groups.](RyR2_Calcium_Release_Deficiency_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 8 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1177/1177625017696075` (4 mentions) - Use of Biomedical Ontologies for Integration of Biological Knowledge for Learning and Prediction of Adverse Drug Reactions
  - shared terms: none

Weighed against this report's own most characteristic terms: `crds`, `ryr2`, `cardiac`, `arrhythmia`, `amish`, `variant`, `established`, `ventricular`, `arrest`, `calcium`, `disease`, `validated`, `relative`, `death`, `sudden`, `event`, `functionally`, `confirmed`, `family`, `heterozygous`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 8 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0020745` (1 mention) - the report calls it "RyR2 calcium release deficiency syndrome"; MONDO calls it **ventricular arrhythmias due to cardiac ryanodine receptor calcium release deficiency syndrome**

8 of 9 terms resolved to a current term; the rest could not be looked up either way.