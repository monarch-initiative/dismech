---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:27:13.087341'
end_time: '2026-12-14T13:36:24.213982'
duration_seconds: 551.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Chronic Atrial and Intestinal Dysrhythmia
  mondo_id: MONDO:0014528
  category: Mendelian
  causal_genes: SGO1
  omim_id: OMIM:616201
  synonyms: caid syndrome; chronic atrial dysrhythmia-intestinal motility disorder
provider_config:
  trajectory_id: 2d5950ff-3cdc-4b2c-a7b7-b3b004f4fe6a
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 2d5950ff-3cdc-4b2c-a7b7-b3b004f4fe6a
trajectory_id: 2d5950ff-3cdc-4b2c-a7b7-b3b004f4fe6a
answer_status: successful
citation_count: 42
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  - Taxon
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Chronic_Atrial_and_Intestinal_Dysrhythmia-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Chronic_Atrial_and_Intestinal_Dysrhythmia-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000042 Table 1, which details the clinical characteristics
    and phenotype frequencies for the eight patients in this SGO1 CAID series, is
    l'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Chronic Atrial and Intestinal Dysrhythmia
- **MONDO ID:** MONDO:0014528 (if available)
- **Causal gene(s):** SGO1
- **OMIM:** OMIM:616201
- **Synonyms:** caid syndrome; chronic atrial dysrhythmia-intestinal motility disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Chronic Atrial and Intestinal Dysrhythmia** covering all of the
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

# Chronic atrial and intestinal dysrhythmia: disease-characteristics report

**Chronic atrial and intestinal dysrhythmia (CAID) is an autosomal-recessive disorder caused by biallelic pathogenic variation in *SGO1* (shugoshin 1; historically *SGOL1*).** Its defining combination is intestinal pseudo-obstruction and sinoatrial-node dysfunction, although the two manifestations need not appear simultaneously. The established disease-associated allele is *SGO1* c.67A>G, p.(Lys23Glu), also called K23E. The original report identified 17 affected people, predominantly French Canadians; subsequent clinical studies show that bowel symptoms can precede recognizable heart disease by years. This is a Mendelian disease, **MONDO:0014528; OMIM:616201**, not an ordinary form of atrial fibrillation or isolated intestinal pseudo-obstruction. (chetaille2014mutationsinsgol1 pages 1-3, adouane2025chronicatrialand pages 1-2, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1)

**Evidence convention.** “Observed” below refers to genetically characterized patients, their tissues, or experimental systems. “Proposed” denotes a mechanistic interpretation not established as the sole cause of a human manifestation. The eight-person pediatric series is selected and may include people described previously: its fractions are **within-series observations, not population frequencies or independent confirmation in eight new families**. Its methods state that clinical information was collected retrospectively from patient files; the original disease description and later studies likewise synthesize patient-level observations, rather than reporting a population-wide electronic-health-record estimate. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-4, piche2019molecularsignatureof pages 11-14)

## 1. Disease information and identifiers

CAID is a rare **cohesinopathy with prominent pacemaker and gut-neuromuscular dysfunction**. Chronic intestinal pseudo-obstruction (CIPO) means recurrent or persistent obstructive symptoms and intestinal dilation **without an occluding mechanical lesion**. Cardiac disease includes sick-sinus syndrome, severe bradycardia and, in some patients, atrial dysrhythmias. Synonyms used in the literature include *CAID syndrome*, *chronic atrial intestinal dysrhythmia syndrome*, *chronic atrial dysrhythmia–intestinal motility disorder*, and descriptions such as *SGOL1-related heart-and-gut rhythm disorder*. *SGO1* is the current approved symbol; *SGOL1* is common in the original papers. Open Targets links MONDO_0014528 to *SGO1* (Ensembl **ENSG00000129810**) and cites the discovery study, **PMID:25282101**. A disease-specific Orphanet number, MeSH heading, or unique ICD-10/ICD-11 code was **not verified**; generic arrhythmia and pseudo-obstruction codes must not be mistaken for CAID-specific identifiers. (chetaille2014mutationsinsgol1 pages 1-3, piche2019molecularsignatureof pages 1-2, piche2019molecularsignatureof pages 2-3, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1)

## 2. Etiology, risks, protective factors and environment

The demonstrated cause is inherited **homozygosity for the *SGO1* p.Lys23Glu missense allele** in reported, molecularly characterized CAID families. The original investigators identified c.67A>G, also reported with an alternative transcript notation **n.367−2014T>C**, and **rs199815268**; the variant was absent from 360 French-Canadian control exomes examined in that study. *SGO1* influences centromeric cohesion and, independently, cardiac pacemaker-channel behavior. A quantitative contemporary gnomAD frequency and a current, versioned ClinVar ACMG/AMP assertion were not independently verified here: record the strong clinical/functional evidence, but do not invent an allele frequency or database classification. This is a **germline**, recessively inherited syndrome; the observed centromeric abnormality does **not** establish a causal chromosomal deletion, translocation, or constitutional aneuploidy. (chetaille2014mutationsinsgol1 pages 3-5, chetaille2014mutationsinsgol1 pages 1-3, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1, liu2021cohesinproteinshugoshin1controls pages 7-8)

Family history and shared ancestry alter the probability of inheriting two copies. A genealogical study supports a Quebec founder effect; one reported Iranian child had consanguineous parents. Consanguinity raises recessive-genotype probability but is not required: a Swedish patient appeared in the original series. No validated modifier gene, protective allele, exposure that causes this *SGO1* genotype, disease-specific protective diet, or quantified gene–environment interaction was identified. Infections, medication effects, malnutrition and vascular risk factors may **complicate care**; they should not be entered as causes of CAID. In particular, the hemorrhage reported during warfarin treatment does not establish warfarin as a cause of the inherited disorder. (chetaille2014mutationsinsgol1 pages 1-3, hosseini2024a10yearoldboy pages 1-3, nelson2018inferringtransmissionhistories pages 7-8, nehme2020chronicatrialintestinal pages 1-2)

## 3. Phenotypes and functional impact

The best quantified contemporary phenotype data come from a retrospective pediatric series of **eight** homozygous p.Lys23Glu patients. Its source table and clinical text support the following summary. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand media 24a85aca, adouane2025chronicatrialand pages 3-3)

| Feature | Observed number or age | Interpretation |
|---|---:|---|
| Cohort | 8 genetically confirmed patients | Selected pediatric cohort homozygous for **SGO1 p.Lys23Glu**; patients may overlap earlier reports, so findings are **not disease-wide prevalence estimates**. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-4) |
| Sex | 5/8 female (63%) | No reliable sex predisposition can be inferred from this small sample. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-3) |
| Symptom onset | Median 6.3 years (range 2–15.6) | Supports delayed pediatric onset rather than congenital or neonatal presentation. (adouane2025chronicatrialand pages 2-3) |
| Gastrointestinal symptoms | 8/8 (100%) | Intestinal disease was universal and usually preceded cardiac disease. (adouane2025chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3) |
| Intestinal dilation on imaging | 8/8 (100%) | Contrast studies showed massive small-bowel and colonic dilation without mechanical obstruction. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3) |
| Abnormal manometry | 6/6 tested | Antroduodenal and/or colonic manometry showed a neuropathic pattern; two patients were not tested. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3) |
| Sinus dysfunction/bradycardia | 3/8 (37.5%) | Cardiac penetrance was age dependent in this cohort: one case was present at PIPO diagnosis and two appeared during follow-up; all three required pacemakers. (adouane2025chronicatrialand pages 2-3) |
| Parenteral nutrition (PN) | 8/8 ever required PN; median initiation age 11.8 years (range 6.5–15.9) | Indicates a high burden of intestinal failure in this clinically selected cohort. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-3) |
| Ileostomy | 5/8 | Surgical diversion was common, but the series did not establish comparative efficacy. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3) |
| Gastrostomy | 3/8 | Used as part of individualized nutritional or decompressive management. (adouane2025chronicatrialand pages 3-3) |
| Enteral autonomy | 1/8 off PN at age 18 | Most patients remained PN dependent; this single outcome does not define a population-level recovery rate. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3) |
| Death | 1/8 at age 24 | Death followed recurrent pericarditis, atrial flutter/fibrillation, pacemaker procedures and tamponade; the immediate cause was nosocomial pneumonia, not PIPO itself. (adouane2025chronicatrialand pages 3-3, adouane2025chronicatrialand pages 6-6) |


*Table: Clinical findings and outcomes in eight pediatric patients homozygous for SGO1 p.Lys23Glu. Because this was a small, selected cohort that may overlap earlier reports, its proportions should not be treated as disease-wide prevalence estimates.*

**Digestive symptoms/signs.** Recurrent distension, abdominal pain, constipation or subocclusion, vomiting and radiographic small-bowel/colonic dilation constitute a severe, often fluctuating clinical syndrome that can progress to intestinal failure. In the eight-person series, gastrointestinal symptoms and objective dilation occurred in **8/8**; intestinal symptoms began at median **6.3 years** (range **2–15.6**). The need for parenteral nutrition (PN) in **8/8** and ileostomy in **5/8** documents substantial interference with feeding, growth, daily activities and independence, rather than a measured EQ-5D or SF-36 score. Suggested **HPO concepts**, with exact database identifiers requiring validation before import: intestinal pseudo-obstruction; abnormal gastrointestinal motility; abdominal distension; abdominal pain; vomiting; constipation; intestinal failure; failure to thrive. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3)

**Cardiac symptoms/signs.** Sinus dysfunction/bradycardia occurred in **3/8 children (37.5%)** during the observed period, including two whose cardiac findings developed *after* the bowel diagnosis; all three required a pacemaker. Atrial flutter/fibrillation, sinus pauses, palpitations and syncope belong to the broader reported clinical spectrum, but their separate disease-wide frequencies cannot be determined from this series. Suggested HPO concepts: sinus bradycardia; sick sinus syndrome; cardiac arrhythmia; atrial fibrillation; atrial flutter; syncope. Cardiac symptoms can disrupt exertion and safety and may add device-related burdens; no CAID-specific patient-reported outcome instrument was identified. (chetaille2014mutationsinsgol1 pages 1-3, adouane2025chronicatrialand pages 2-3, abiyev2024chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3)

**Tissue, imaging and other findings.** Six of six children tested by antroduodenal and/or colonic manometry had a neuropathic pattern. Three full-thickness intestinal specimens showed variable internal smooth-muscle-layer fibrosis/destruction and abnormal interstitial-cell-of-Cajal (ICC) distribution; this is a *tested-subset* finding, not 3/8 penetrance. Earlier tissue work also described abnormal ganglia, displaced ICCs, vacuolization and muscle architectural disruption. Two genetically confirmed adults reported in 2020 had cerebral small-vessel abnormalities with **>50 microbleeds each, >40 cerebellar**, together with white-matter changes; one had a pontine hemorrhage. These observations warrant a **provisional cerebrovascular phenotype association**, not a conclusion that every CAID patient develops stroke. Suggested HPO concepts: abnormal intestinal ganglion morphology; intestinal fibrosis; cerebral microbleeds; white-matter hyperintensities; cerebral small-vessel disease; intracerebral hemorrhage. HPO term *labels and identifiers must be checked against the live ontology* before database ingestion. (chetaille2014mutationsinsgol1 pages 3-5, adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3, nehme2020chronicatrialintestinal pages 1-2)

**Development/behavior.** Patients generally appear well at birth; intellectual disability, characteristic developmental delay and primary behavioral abnormalities are **not established core findings**, in contrast to some other cohesinopathies. Do not code “behavioral change” on the basis of transcriptomic enrichment of a gene-set called *behavior*. (piche2019molecularsignatureof pages 1-2, piche2019molecularsignatureof pages 2-3, adouane2025chronicatrialand pages 5-6)

## 4. Genetic, protein and molecular annotation

The causal protein, shugoshin-1, normally helps protect centromeric cohesion and localizes to centromeric/nuclear structures; the disease-associated substitution lies in its conserved **N-terminal coiled-coil region**. Patient cells show the characteristic “railroad” appearance of centromeric separation, without evidence that generalized chromosome mis-segregation alone explains the highly selective heart–gut syndrome. Independently, K23E weakens an observed *SGO1–HCN4* physical interaction and limits the channel’s cell-surface localization. Thus “**impaired specific protein interactions/functions**” is more defensible than labeling every effect complete protein loss, gain of function, or dominant negative. Patient-gut experiments found some SGO1 staining displaced from nucleus toward cytoplasm. No second unequivocally established CAID-causing allele, modifier gene, constitutional structural variant, or validated pharmacogenomic association was established from the retrieved primary evidence. (chetaille2014mutationsinsgol1 pages 3-5, piche2019molecularsignatureof pages 9-11, piche2019molecularsignatureof pages 11-14, liu2021cohesinproteinshugoshin1controls pages 7-8, liu2021cohesinproteinshugoshin1controls pages 2-4)

**Ontology suggestions:** *SGO1* → Ensembl **ENSG00000129810**; verify its HGNC accession in HGNC before automated import. Biological-process GO candidates include **sister chromatid cohesion**, **chromosome segregation**, **regulation of heart rate**, **potassium-ion transport**, **smooth-muscle contraction**, **response to transforming growth factor beta**, and **chromatin organization**. These are *annotation suggestions*, not proof that every process is disrupted in every patient tissue. (piche2019molecularsignatureof pages 3-5, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1, liu2021cohesinproteinshugoshin1controls pages 7-8)

## 5. Environmental, lifestyle and infectious information

No toxin, radiation, diet, occupational exposure, smoking pattern, alcohol use or pathogen has been shown to initiate this Mendelian syndrome. Infection **can be an important secondary hazard** of long-term intravenous access: one woman in the 2024 case report died after a catheter-related infection. Small-intestinal bacterial overgrowth can arise during dysmotility and prompt antibiotic treatment; it is neither an infectious cause of the *SGO1* variant nor evidence that antibiotics prevent CAID. Consider ordinary nutrition, catheter-safety and cardiovascular risk management as prevention of *complications*, not primary prevention of the inherited condition. No CAID-specific protective environmental intervention or proven gene–environment mechanism was found. (abiyev2024chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3, nehme2020chronicatrialintestinal pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain; branches distinguish demonstrated observations from inference:**

1. **Inherited homozygous *SGO1* c.67A>G leads to p.Lys23Glu shugoshin-1** in the affected individual. This initiating genotype–phenotype association is supported by human segregation/clinical evidence. (chetaille2014mutationsinsgol1 pages 1-3)
2. **K23E leads to weaker SGO1–HCN4 association** in experimental cardiomyocytes and **results in less HCN4 at the cell surface and reduced pacemaker “funny” current (*I*f)**; this branch is experimentally supported in rat cardiomyocytes and patient-derived induced-pluripotent-stem-cell cardiomyocytes. (liu2021cohesinproteinshugoshin1controls pages 7-8, liu2021cohesinproteinshugoshin1controls pages 8-11)
3. **Reduced *I*f leads to unstable spontaneous cardiac firing in the cellular models; its contribution to human sinoatrial dysfunction is strongly supported but remains an extrapolation from models**, resulting clinically in bradycardia, sinus pauses and sometimes atrial dysrhythmia. The human clinical phenotype and the cell mechanism were demonstrated separately. (liu2021cohesinproteinshugoshin1controls pages 7-8, liu2021cohesinproteinshugoshin1controls pages 1-2, adouane2025chronicatrialand pages 2-3)
4. **In a parallel cellular branch, K23E leads to abnormal centromeric-cohesion appearance, accelerated cell cycling/senescence, altered transcription, increased canonical TGF-β/SMAD3 signaling and chromatin-state changes** in studied patient cells. These experimentally observed alterations do **not** establish one obligatory upstream-to-downstream order among themselves. (chetaille2014mutationsinsgol1 pages 3-5, piche2019molecularsignatureof pages 5-8, piche2019molecularsignatureof pages 9-11)
5. **Altered signaling/transcription plausibly leads to intestinal neuromuscular injury and remodeling**—including ICC/nerve-fiber mislocalization, smooth-muscle disruption and fibrosis—and **results in impaired propulsion and CIPO**. The histology and clinical endpoint are directly observed; the intervening causal links remain **inferred**, and fibrosis may partly represent a response to damage. An intestinal *SGO1–HCN4* causal link has **not** been demonstrated. (chetaille2014mutationsinsgol1 pages 3-5, piche2019molecularsignatureof pages 9-11, adouane2025chronicatrialand pages 3-3)
6. **Possible additional branch [inferred]:** vascular effects of SGO1 dysfunction may lead to small-vessel fragility and MRI microbleeds, potentially contributing to hemorrhage risk. The vascular imaging association is observed; the proposed cell-level mechanism and the relative contribution of anticoagulation and conventional vascular risks are unresolved. (dallairetheroux2026chronicatrialand pages 1-5, nehme2020chronicatrialintestinal pages 1-2)

**Experimental scale and molecular profiling.** In neonatal rat cardiomyocytes, wild-type SGO1 increased spontaneous firing to **52.8 ± 6.8/min**, compared with **23.9 ± 6.4/min** in controls and **26.4 ± 5.0/min** with K23E expression. Patient-derived cardiomyocytes showed reduced *I*f and more irregular spontaneous activity. Wild-type SGO1 enhanced **surface**, not total, HCN4 abundance: this is channel trafficking/function rather than a demonstrated *HCN4* transcription defect. No demonstrated rescue drug follows from this experiment. (liu2021cohesinproteinshugoshin1controls pages 1-2, liu2021cohesinproteinshugoshin1controls pages 7-8, liu2021cohesinproteinshugoshin1controls pages 8-11)

In a study of **three patients and three controls**, dermal-fibroblast RNA-seq identified **173 down-/188 up-regulated genes at passage 8** and **346 down-/531 up-regulated genes at passage 14**; reported changes included *KCNJ2*, *KCNJ8* and *KCND2* down-regulation and *BUB1*, *PLK1* and *SGO1* up-regulation. Patch clamp found reduced inward-rectifier potassium current **IK1** in patient fibroblasts, but this is **not** proof that IK1 causes human sinoatrial or intestinal disease. Proteomic findings involving TPM1/TAGLN and immunohistochemical BUB1 elevation could reflect injury or compensation. (piche2019molecularsignatureof pages 2-3, piche2019molecularsignatureof pages 3-5, piche2019molecularsignatureof pages 5-8, piche2019molecularsignatureof pages 9-11)

Reduced-representation bisulfite sequencing found **4,702 differentially methylated regions at passage 8**, of which **4,498 (95.7%) were hypermethylated**, and **2,746 at passage 14**, of which **2,568 (93.5%) were hypermethylated**. ATAC-seq suggested increased chromatin closing with passage. TGF-β experiments demonstrated enhanced late-passage SMAD3 phosphorylation while the tested noncanonical p38/ERK response was uncoupled; neither methylation nor TGF-β is a validated diagnostic biomarker or proven treatment target. Dataset accession: **GEO GSE110612** and component series **GSE110309, GSE110576, GSE110601**. No validated CAID metabolomic/lipidomic signature, disease-tissue single-cell/spatial atlas or disease-specific CRISPR screen was established. (piche2019molecularsignatureof pages 1-2, piche2019molecularsignatureof pages 5-8, piche2019molecularsignatureof pages 8-9, piche2019molecularsignatureof pages 9-11, piche2019molecularsignatureof pages 11-14)

**Cellular/subcellular annotation suggestions:** sinoatrial-node pacemaker cardiomyocyte; intestinal ICC; enteric neuron; intestinal smooth-muscle cell; intestinal fibroblast; cerebral vascular cell **[provisional]**. Map these labels to **CL** only after verifying the exact chosen term IDs. Candidate **GO cellular components** are centromere/chromosome, nucleus, cytoplasm and plasma membrane; the latter is particularly pertinent to HCN4 trafficking. There is no established CAID-specific primary defect of mitochondria, metabolic enzymes, immune cells, Wnt, mTOR or PI3K–AKT. Intestinal T-cell infiltration was described, but an autoimmune etiology was not established. (chetaille2014mutationsinsgol1 pages 5-5, chetaille2014mutationsinsgol1 pages 3-5, piche2019molecularsignatureof pages 11-14, liu2021cohesinproteinshugoshin1controls pages 7-8)

## 7. Anatomical structures affected

**Primary:** heart, especially the sinoatrial-node region and atrial rhythm system; and small/large intestine, especially the enteric nervous system, ICC network, circular/longitudinal smooth-muscle layers and fibrotic muscularis. **Possible additional site:** cerebral small vessels, with cerebellar-predominant microbleeds in reported adults. The GI epithelium/villi have been examined by immunostaining, but are not established as the sole initiating lesion. Suggested **UBERON** labels for ontology mapping are *heart*, *sinoatrial node*, *atrium*, *small intestine*, *colon*, *intestinal muscularis*, *enteric nervous system*, *brainstem*, *cerebellum* and *cerebral blood vessel*; validate exact UBERON identifiers individually. There is no known left–right lateralization of the inherited bowel or cardiac syndrome. (chetaille2014mutationsinsgol1 pages 3-5, piche2019molecularsignatureof pages 8-9, adouane2025chronicatrialand pages 3-3, nehme2020chronicatrialintestinal pages 1-2)

## 8. Temporal development

Birth is generally clinically unremarkable; the typical observed course is **delayed, chronic and progressive**, often beginning with episodic abdominal obstructive symptoms in childhood and followed by recognition of sinus dysfunction. In the eight-child series, GI onset was median **6.3 years**, diagnosis median **7.8 years**, and only **1/8** had cardiac manifestations at bowel diagnosis; two more developed them later. Obstructive episodes may fluctuate even when the underlying disorder persists. There is no validated staging system, reliable annual progression rate, documented anticipation pattern or predictable spontaneous remission. One series participant was off PN by age 18; that is not evidence of molecular cure. A 2020 report of adult small-vessel findings suggests that neurological surveillance becomes relevant over longer follow-up, but its optimal schedule is unestablished. (piche2019molecularsignatureof pages 2-3, adouane2025chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3, nehme2020chronicatrialintestinal pages 1-2)

## 9. Inheritance, epidemiology and demographics

Inheritance is **autosomal recessive**. With two confirmed heterozygous carrier parents, the Mendelian risk for each pregnancy is **25% affected, 50% carrier and 25% noncarrier**, assuming the usual segregation model. The original 17 cases comprised **16 French Canadians and one Swede**. In eight selected later pediatric patients, **five were female** and **two were first-degree relatives**; neither result establishes a sex ratio, complete penetrance or a worldwide distribution. Age-dependent *clinical recognition* is clear, but lifetime penetrance of biallelic K23E, phenotype among heterozygotes, germline mosaicism and anticipation have not been quantified. (chetaille2014mutationsinsgol1 pages 1-3, adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-2)

The Quebec genealogical analysis observed **3 carriers among 900 genotyped people**, then modeled an approximately **1/600 allele frequency Quebec-wide** and **1/155 in Charlevoix**. Under its explicit random-mating assumptions these correspond to approximately **1 affected birth per 360,000** and **1 per 24,025**, respectively. These are **modeled birth-risk estimates for a particular founder allele**, not measured worldwide CAID incidence or point prevalence; regional estimates are subject to ascertainment and genealogical assumptions. Two inferred founder families accounted for **98.8%** of the modeled posterior founder-origin probability. Population-wide prevalence, annual incidence, global carrier frequency and a reliable sex ratio remain unavailable. (nelson2018inferringtransmissionhistories pages 1-2, nelson2018inferringtransmissionhistories pages 7-8)

## 10. Diagnostics and differential diagnosis

**Clinical workflow.** Recognize recurrent obstructive symptoms; obtain abdominal radiography/contrast studies or CT as appropriate to document dilation and **exclude mechanical obstruction**, then assess nutrition, hydration and electrolytes. Investigate motility with antroduodenal/colonic manometry where available. In specialist circumstances, full-thickness biopsy with smooth-muscle, neuronal and **CD117/KIT-positive ICC** staining may document neuromuscular injury, although neither fibrosis nor ICC mislocalization is specific enough to replace molecular confirmation. Obtain ECG and ambulatory rhythm recording even when an initially bowel-predominant patient denies cardiac symptoms; echocardiography assesses associated structural/valve findings. The published pediatric series used contrast imaging in all eight, manometry in six and full-thickness biopsy in three. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3)

**Molecular confirmation.** Identify **biallelic *SGO1* p.Lys23Glu** or other compelling biallelic variants with careful clinical and segregation interpretation. Targeted blood-DNA *SGO1* Sanger sequencing is practical when this founder allele is suspected; one 2024 report describes sequencing exon 2 and flanking junctions. A broad inherited-intestinal-dysmotility or cardiac-conduction panel **must actually include *SGO1***; WES, and possibly WGS when initial testing is unrevealing, can address alternative genetic diagnoses. The original discovery used exome analysis. CMA, routine karyotype, FISH, mitochondrial-DNA analysis and repeat-expansion testing are **not confirmatory tests for the established SNV** and should be reserved for an independently indicated differential. Research RNA-seq, methylome, proteome and patch-clamp studies are not clinically validated CAID diagnostics; no specific blood metabolite or liquid-biopsy marker has been established. (chetaille2014mutationsinsgol1 pages 1-3, piche2019molecularsignatureof pages 1-2, abiyev2024chronicatrialand pages 2-3, hosseini2024a10yearoldboy pages 1-3)

**Differential:** mechanical bowel obstruction; other inherited pseudo-obstruction/visceral myopathy or neuropathy, including *ACTG2*, *FLNA*, *RAD21* and mitochondrial-disorder-associated disease; and acquired metabolic, inflammatory, autoimmune, infectious or medication-related dysmotility. Isolated or acquired sick-sinus syndrome and other inherited conduction disorders lack the specific combination of molecularly confirmed *SGO1* disease and characteristic bowel findings. A man initially labeled with Crohn disease had inconclusive retrospective Crohn investigations and was subsequently found homozygous for K23E. For adult cerebrovascular findings, conventional vascular risks and other hereditary small-vessel disorders require independent assessment. No CAID-exclusive formal ICD-based clinical diagnostic criterion or validated newborn-screening assay was identified. (piche2019molecularsignatureof pages 2-3, abiyev2024chronicatrialand pages 2-3, adouane2025chronicatrialand pages 2-2, nehme2020chronicatrialintestinal pages 1-2)

## 11. Outcome and prognosis

The dominant documented morbidity is recurrent intestinal failure, PN dependence, abdominal procedures and associated quality-of-life burden; bradycardia can require lifelong pacing. In eight selected patients, **8/8 ever required PN**, **7/8 remained PN-dependent** at the report’s follow-up, and **one died at 24** after substantial cardiac complications, with **nosocomial pneumonia as the immediate cause**. Separate 2024 adult reports describe death following a PN-catheter infection and death with severe cachexia/malnutrition. These are individual outcomes, **not a valid survival curve, disease-specific mortality rate or life-expectancy estimate**. Catheter infection/thrombosis, volvulus/stoma complications and potentially cerebral bleeding complicate care; treatment itself can contribute risk. No validated genotype-stratified prognostic score, serum prognostic biomarker or CAID-specific EQ-5D/SF-36 estimate exists in the retrieved literature. Mortality statistics from heterogeneous non-*SGO1* PIPO cohorts must not be substituted for CAID prognosis. (abiyev2024chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3, nehme2020chronicatrialintestinal pages 1-2, ko2021clinicaloutcomesof pages 2-5)

## 12. Treatment and real-world implementation

**No disease-modifying *SGO1* treatment or proven CAID-specific drug regimen has been identified.** Care is individualized across pediatric/adult intestinal-failure, cardiac-electrophysiology and genetics services. The following are intervention **concepts** for subsequent NCIT mapping; specific NCIT IDs were not verified and should not be fabricated. (adouane2025chronicatrialand pages 5-6, adouane2025chronicatrialand pages 3-3)

* **Symptomatic sinus dysfunction → permanent cardiac pacemaker** (*NCIT concept suggestion: cardiac pacemaker implantation*). All **3/3** children who developed sinus dysfunction in the pediatric series received one; reported bradycardia-related consequences were prevented during pediatric follow-up. This treats the rhythm consequence, not intestinal disease or the genotype. Atrial tachyarrhythmia management requires standard electrophysiology assessment. (adouane2025chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3)
* **Nutrition/intestine → individualized oral or enteral feeding where possible, PN when required, fluids/electrolytes and specialist surveillance** (*NCIT suggestions: enteral nutritional support; parenteral nutrition*). In a 2024 patient, PN plus enteral intake and symptom management increased weight **33→41 kg in 25 days**, but she later died of catheter-associated infection. PN improves support while carrying substantial line-related risk; it is not a cure. (abiyev2024chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3)
* **Symptom-directed medication → prokinetics and antibiotics when clinically indicated** (*NCIT suggestions: gastrointestinal prokinetic therapy; antibiotic therapy*; **ChEBI labels to resolve:** erythromycin, rifaximin, metronidazole, prucalopride). The pediatric series used domperidone, cisapride, prucalopride and metoclopramide; investigators reported **no durable benefit from prokinetics**, and antibiotics for bacterial overgrowth were generally not durable either. In contrast, a 2024 individual improved initially on erythromycin and nutritional treatment. These observations are heterogeneous uncontrolled evidence, not a response rate for a preferred drug; assess cardiac adverse effects/interactions especially carefully in a patient with dysrhythmia. (abiyev2024chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3)
* **Procedures → decompression, gastrostomy, carefully selected diversion/resection, and possible intestinal-transplant evaluation for refractory intestinal failure** (*NCIT suggestions: gastrointestinal decompression; ileostomy; gastrostomy; intestinal transplantation*). Five of eight children had ileostomy, three gastrostomy; one developed small-bowel volvulus requiring surgery. Prior operations in the 2024 adult cases did not prevent severe recurrent disease. Transplantation is discussed for severe PIPO generally, but a CAID-specific success rate was not identified. (adouane2025chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 2-3, adouane2025chronicatrialand pages 3-3)
* **Atrial fibrillation plus suspected cerebral microbleeds → individualized ischemic-versus-hemorrhagic assessment.** In one reported adult, clinicians considered left-atrial-appendage closure because long-term anticoagulation was thought too hazardous; this **single-case decision is not a CAID guideline**. Brain MRI may inform such decisions. Standard 2023 atrial-fibrillation guidance is relevant background, but cannot establish a genotype-specific anticoagulation threshold. (nehme2020chronicatrialintestinal pages 1-2)

Gene therapy, RNA therapeutics, cell replacement, immune therapy, TGF-β inhibition and HCN4-directed rescue are **not established CAID interventions**. No CAID-specific interventional NCT study or treatment-response trial was identified by the clinical-trial search; absence of a retrieved trial is not proof none will ever exist. (piche2019molecularsignatureof pages 11-14, liu2021cohesinproteinshugoshin1controls pages 7-8)

## 13. Prevention and genetic counseling

**Primary:** No vaccine, public-health sanitation measure, diet or lifestyle change prevents occurrence of a biallelic inherited *SGO1* genotype. Offer informed reproductive counseling and, when family variants are confirmed, partner/carrier testing and discussion of prenatal or preimplantation genetic testing according to local practice; these are reproductive options rather than therapies. **Secondary:** targeted family/cascade testing and clinical evaluation may identify at-risk homozygotes before overt bradycardia; surveillance of intestinal symptoms, nutrition and rhythm is reasonable even when one organ system is initially unaffected. Routine population newborn screening for CAID was not identified. **Tertiary:** prevent avoidable PN-line infection/thrombosis and malnutrition, recognize worsening obstruction and symptomatic bradycardia promptly, and consider cerebrovascular imaging/risk assessment when atrial antithrombotic therapy is contemplated. These proposals principally extrapolate from observed complications and small clinical series; no controlled CAID prevention trial establishes their quantitative benefit. (adouane2025chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 1-2, adouane2025chronicatrialand pages 3-3, adouane2025chronicatrialand pages 6-6, nehme2020chronicatrialintestinal pages 1-2)

## 14. Other species and naturally occurring disease

The genetically established natural syndrome is **human (*Homo sapiens*, NCBI Taxon:9606)**. Orthologous shugoshin biology is studied in mouse (*Mus musculus*, **10090**), rat (*Rattus norvegicus*, **10116**) and zebrafish (*Danio rerio*, **7955**), but those experiments do **not** establish spontaneous CAID in wild or domestic animals. No verified affected breed/VBO record, naturally occurring veterinary *SGO1*-CAID syndrome, animal carrier frequency or zoonotic transmission was identified; zoonosis is not applicable to inherited CAID. Ortholog NCBI Gene accessions require direct database verification before assigning them. (chetaille2014mutationsinsgol1 pages 5-5, liu2021cohesinproteinshugoshin1controls pages 7-8)

## 15. Disease models and limitations

The 2014 study observed *sgol1* expression in developing zebrafish heart/gut and reported that **morpholino knockdown reduced heart rate and produced relevant gut abnormalities**. This is an induced developmental model, not a naturally segregating fish disease, and morpholino perturbation is not an exact K23E knock-in. Patient dermal fibroblasts and gut biopsy tissue reproduce cohesion, signaling, epigenetic and tissue-remodeling observations. Neonatal rat ventricular myocytes support a direct SGO1–HCN4 channel mechanism; patient-specific iPSC-derived cardiomyocytes support reduced *I*f and arrhythmic firing, but neither cellular preparation recreates a complete adult human sinoatrial node plus enteric tract. The 2019 investigators reported **embryonic lethality of homozygous *Sgo1* knockout and homozygous K23E knock-in mice** (*data not shown* in that article), limiting claims that a viable mouse reproduces the full CAID phenotype. Separately studied *Sgo1* haploinsufficient mice with Alzheimer-like brain pathology are **not validated models of recessive K23E CAID**. Resources appropriate for subsequent model-record verification include ZFIN and MGI; model-stock identifiers were not verified. (chetaille2014mutationsinsgol1 pages 5-5, piche2019molecularsignatureof pages 1-2, piche2019molecularsignatureof pages 8-9, liu2021cohesinproteinshugoshin1controls pages 7-8, liu2021cohesinproteinshugoshin1controls pages 8-11)

### Recent evidence and interpretation

The **2024** two-patient report supplies real-world genetic confirmation, nutritional treatment and serious complication data, but not controlled efficacy evidence. A **2025** eight-child cohort materially improves age-at-onset and phenotype-frequency annotation, although its small, retrospective nature and possible overlap with earlier cases constrain inference. A **September 2026 medRxiv preprint, not peer reviewed**, describes 16 genetically confirmed French-Canadian adults, 14 imaged: **13/14 white-matter hyperintensities (92.9%), 7/14 lacunes (50%) and 12/14 cerebral microbleeds (85.7%)**. It supports further investigation of the vascular association but must **not** be treated as established population penetrance or used alone to direct antithrombotic care. Earlier two-person peer-reviewed imaging evidence remains the firmer published observation. (abiyev2024chronicatrialand pages 1-2, dallairetheroux2026chronicatrialand pages 1-5, nehme2020chronicatrialintestinal pages 1-2, adouane2025chronicatrialand pages 1-2)

**Exact source wording useful for evidence-item curation:** The 2019 primary-study abstract states, “**Canonical TGF-β signaling was up-regulated and uncoupled from noncanonical signaling in CAID patients**”; its conclusion calls IK1, TGF-β and epigenetic alterations “**potential drivers**,” not proven sole causes. The 2025 cohort abstract states, “**All patients required parenteral nutrition (PN) at a median age of 11.8 years**,” and, “**Three patients developed sinus dysfunction: one at the time of PIPO diagnosis and two later. All required pacemakers.**” The 2021 primary-study abstract states that K23E “**leads to an impairment in the interaction between Shugoshin-1 and HCN4**.” These quotations identify respectively **human-cell/biopsy**, **human clinical**, and **human-iPSC/rat-cell experimental** evidence. (piche2019molecularsignatureof pages 1-2, adouane2025chronicatrialand pages 1-2, liu2021cohesinproteinshugoshin1controls pages 1-2)

### Principal sources, dates and resolvable URLs

1. Chetaille P, et al. **“Mutations in SGOL1 cause a novel cohesinopathy affecting heart and gut rhythm.”** *Nature Genetics* **2014**;46:1245–1249. **PMID:25282101**. https://doi.org/10.1038/ng.3113. Original human genetic/clinical and zebrafish report. (chetaille2014mutationsinsgol1 pages 1-3, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1)
2. Nelson D, et al. **“Inferring Transmission Histories of Rare Alleles in Population-Scale Genealogies.”** *American Journal of Human Genetics*, **6 December 2018**;103:893–906. https://doi.org/10.1016/j.ajhg.2018.10.017. Genealogy-based *modeled*, not directly observed, regional risks. (nelson2018inferringtransmissionhistories pages 1-2, nelson2018inferringtransmissionhistories pages 7-8)
3. Piché J, et al. **“Molecular Signature of CAID Syndrome: Noncanonical Roles of SGO1 in Regulation of TGF-β Signaling and Epigenomics.”** *Cellular and Molecular Gastroenterology and Hepatology* **2019**;7:411–431; DOI first published **2018**. https://doi.org/10.1016/j.jcmgh.2018.10.011. Patient-cell, biopsy and multi-omics primary research. (piche2019molecularsignatureof pages 1-2, piche2019molecularsignatureof pages 11-14)
4. Nehme A, et al. **“Chronic Atrial Intestinal Dysrhythmia Syndrome Is Associated with Cerebral Small Vessel Disease and Predominantly Cerebellar Microbleeds.”** *Canadian Journal of Neurological Sciences* **2020**;47:566–568. https://doi.org/10.1017/cjn.2020.57. Two-patient clinical report. (nehme2020chronicatrialintestinal pages 1-2)
5. Liu D, et al. **“Cohesin-protein Shugoshin-1 controls cardiac automaticity via HCN4 pacemaker channel.”** *Nature Communications*, **May 2021**;12. https://doi.org/10.1038/s41467-021-22737-5. Patient-iPSC and rat-cell mechanistic research. (liu2021cohesinproteinshugoshin1controls pages 1-2, liu2021cohesinproteinshugoshin1controls pages 7-8)
6. Abiyev A, et al. **“Chronic atrial and intestinal dysrhythmia: A rare syndrome presenting as intestinal pseudo-obstruction.”** *Annals of Medical Research* **26 September 2024**;31:753–756. https://doi.org/10.5455/annalsmedres.2024.02.048. Two clinical cases; its generalizations should not override subsequent cohort data. (abiyev2024chronicatrialand pages 1-2, abiyev2024chronicatrialand pages 3-4)
7. Adouane L, et al. **“Chronic atrial and intestinal dysrythmia syndrome: A late-onset intestinal pseudo-obstruction and cardiac dysfunction due to an SGO1 mutation.”** *JPGN Reports*, **2025**; accepted **12 June 2025**. https://doi.org/10.1002/jpr3.70060. Retrospective eight-person pediatric cohort. (adouane2025chronicatrialand pages 1-2, adouane2025chronicatrialand pages 2-3)
8. Dallaire-Théroux C, et al. **“Chronic Atrial and Intestinal Dysrhythmia Syndrome: A Distinct Monogenic Cause of Cerebral Small Vessel Disease.”** **4 September 2026** medRxiv **preprint, not peer reviewed**. https://doi.org/10.64898/2026.08.31.26360967. (dallairetheroux2026chronicatrialand pages 1-5)

**Knowledge-base curation priority:** record the *SGO1*–p.Lys23Glu–CAID association and heart/gut findings as established; retain denominator and ascertainment for each phenotype; label cerebrovascular findings and inferred gut/vascular molecular chains with their evidence level; and leave unverified HPO/GO/CL/UBERON/ChEBI/NCIT accession numbers, unspecified ICD/Orphanet cross-references, variant database frequencies and life-expectancy fields **unset**, rather than supplying plausible-looking identifiers or statistics. (chetaille2014mutationsinsgol1 pages 1-3, adouane2025chronicatrialand pages 1-2, OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1, piche2019molecularsignatureof pages 11-14, nehme2020chronicatrialintestinal pages 1-2)

References

1. (chetaille2014mutationsinsgol1 pages 1-3): Philippe Chetaille, Christoph Preuss, Silja Burkhard, Jean-Marc Côté, Christine Houde, Julie Castilloux, Jessica Piché, Natacha Gosset, Séverine Leclerc, Florian Wünnemann, Maryse Thibeault, Carmen Gagnon, Antonella Galli, Elizabeth Tuck, Gilles R Hickson, Nour El Amine, Ines Boufaied, Emmanuelle Lemyre, Pascal de Santa Barbara, Sandrine Faure, Anders Jonzon, Michel Cameron, Harry C Dietz, Elena Gallo-McFarlane, D Woodrow Benson, Claudia Moreau, Damian Labuda, Shing H Zhan, Yaoqing Shen, Michèle Jomphe, Steven J M Jones, Jeroen Bakkers, and Gregor Andelfinger. Mutations in sgol1 cause a novel cohesinopathy affecting heart and gut rhythm. Nature Genetics, 46:1245-1249, Oct 2014. URL: https://doi.org/10.1038/ng.3113, doi:10.1038/ng.3113. This article has 158 citations and is from a highest quality peer-reviewed journal.

2. (adouane2025chronicatrialand pages 1-2): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

3. (OpenTargets Search: chronic atrial and intestinal dysrhythmia-SGO1): Open Targets Query (chronic atrial and intestinal dysrhythmia-SGO1, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

4. (adouane2025chronicatrialand pages 3-4): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

5. (piche2019molecularsignatureof pages 11-14): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

6. (piche2019molecularsignatureof pages 1-2): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

7. (piche2019molecularsignatureof pages 2-3): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

8. (chetaille2014mutationsinsgol1 pages 3-5): Philippe Chetaille, Christoph Preuss, Silja Burkhard, Jean-Marc Côté, Christine Houde, Julie Castilloux, Jessica Piché, Natacha Gosset, Séverine Leclerc, Florian Wünnemann, Maryse Thibeault, Carmen Gagnon, Antonella Galli, Elizabeth Tuck, Gilles R Hickson, Nour El Amine, Ines Boufaied, Emmanuelle Lemyre, Pascal de Santa Barbara, Sandrine Faure, Anders Jonzon, Michel Cameron, Harry C Dietz, Elena Gallo-McFarlane, D Woodrow Benson, Claudia Moreau, Damian Labuda, Shing H Zhan, Yaoqing Shen, Michèle Jomphe, Steven J M Jones, Jeroen Bakkers, and Gregor Andelfinger. Mutations in sgol1 cause a novel cohesinopathy affecting heart and gut rhythm. Nature Genetics, 46:1245-1249, Oct 2014. URL: https://doi.org/10.1038/ng.3113, doi:10.1038/ng.3113. This article has 158 citations and is from a highest quality peer-reviewed journal.

9. (liu2021cohesinproteinshugoshin1controls pages 7-8): Donghai Liu, Andrew Taehun Song, Xiaoyan Qi, Patrick Piet van Vliet, Jiening Xiao, Feng Xiong, Gregor Andelfinger, and Stanley Nattel. Cohesin-protein shugoshin-1 controls cardiac automaticity via hcn4 pacemaker channel. Nature Communications, May 2021. URL: https://doi.org/10.1038/s41467-021-22737-5, doi:10.1038/s41467-021-22737-5. This article has 20 citations and is from a highest quality peer-reviewed journal.

10. (hosseini2024a10yearoldboy pages 1-3): Amirhossein Hosseini, Mina Alibeik, Soheil Omid, Kourosh Vahidshahi, Soheila Vaghefi, Aliakbar Sayyari, and Farid Imanzadeh. A 10-year-old boy with chronic atrial intestinal dysrhythmia and chronic intestinal pseudo-obstruction; a case report and review literature. May 2024. URL: https://doi.org/10.22541/au.171566271.15664713/v1, doi:10.22541/au.171566271.15664713/v1.

11. (nelson2018inferringtransmissionhistories pages 7-8): Dominic Nelson, Claudia Moreau, Marianne de Vriendt, Yixiao Zeng, Christoph Preuss, Hélène Vézina, Emmanuel Milot, Gregor Andelfinger, Damian Labuda, and Simon Gravel. Inferring transmission histories of rare alleles in population-scale genealogies. The American Journal of Human Genetics, 103:893-906, Dec 2018. URL: https://doi.org/10.1016/j.ajhg.2018.10.017, doi:10.1016/j.ajhg.2018.10.017. This article has 26 citations.

12. (nehme2020chronicatrialintestinal pages 1-2): Ahmad Nehme, Laura C. Gioia, Grégory Jacquin, Alexandre Y. Poppe, Laurent Létourneau-Guillon, and Céline Odier. Chronic atrial intestinal dysrhythmia syndrome is associated with cerebral small vessel disease and predominantly cerebellar microbleeds. Canadian Journal of Neurological Sciences / Journal Canadien des Sciences Neurologiques, 47:566-568, Mar 2020. URL: https://doi.org/10.1017/cjn.2020.57, doi:10.1017/cjn.2020.57. This article has 6 citations.

13. (adouane2025chronicatrialand media 24a85aca): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

14. (adouane2025chronicatrialand pages 3-3): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

15. (adouane2025chronicatrialand pages 2-3): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

16. (adouane2025chronicatrialand pages 6-6): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

17. (abiyev2024chronicatrialand pages 1-2): Azar Abiyev, Se l, Beyza Balbay, zge tl, G Kayhan, and brahim an. Chronic atrial and intestinal dysrhythmia: a rare syndrome presenting as intestinal pseudoobstruction. Annals of Medical Research, pages 1, Jan 2024. URL: https://doi.org/10.5455/annalsmedres.2024.02.048, doi:10.5455/annalsmedres.2024.02.048. This article has 0 citations.

18. (adouane2025chronicatrialand pages 5-6): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

19. (piche2019molecularsignatureof pages 9-11): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

20. (liu2021cohesinproteinshugoshin1controls pages 2-4): Donghai Liu, Andrew Taehun Song, Xiaoyan Qi, Patrick Piet van Vliet, Jiening Xiao, Feng Xiong, Gregor Andelfinger, and Stanley Nattel. Cohesin-protein shugoshin-1 controls cardiac automaticity via hcn4 pacemaker channel. Nature Communications, May 2021. URL: https://doi.org/10.1038/s41467-021-22737-5, doi:10.1038/s41467-021-22737-5. This article has 20 citations and is from a highest quality peer-reviewed journal.

21. (piche2019molecularsignatureof pages 3-5): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

22. (abiyev2024chronicatrialand pages 2-3): Azar Abiyev, Se l, Beyza Balbay, zge tl, G Kayhan, and brahim an. Chronic atrial and intestinal dysrhythmia: a rare syndrome presenting as intestinal pseudoobstruction. Annals of Medical Research, pages 1, Jan 2024. URL: https://doi.org/10.5455/annalsmedres.2024.02.048, doi:10.5455/annalsmedres.2024.02.048. This article has 0 citations.

23. (liu2021cohesinproteinshugoshin1controls pages 8-11): Donghai Liu, Andrew Taehun Song, Xiaoyan Qi, Patrick Piet van Vliet, Jiening Xiao, Feng Xiong, Gregor Andelfinger, and Stanley Nattel. Cohesin-protein shugoshin-1 controls cardiac automaticity via hcn4 pacemaker channel. Nature Communications, May 2021. URL: https://doi.org/10.1038/s41467-021-22737-5, doi:10.1038/s41467-021-22737-5. This article has 20 citations and is from a highest quality peer-reviewed journal.

24. (liu2021cohesinproteinshugoshin1controls pages 1-2): Donghai Liu, Andrew Taehun Song, Xiaoyan Qi, Patrick Piet van Vliet, Jiening Xiao, Feng Xiong, Gregor Andelfinger, and Stanley Nattel. Cohesin-protein shugoshin-1 controls cardiac automaticity via hcn4 pacemaker channel. Nature Communications, May 2021. URL: https://doi.org/10.1038/s41467-021-22737-5, doi:10.1038/s41467-021-22737-5. This article has 20 citations and is from a highest quality peer-reviewed journal.

25. (piche2019molecularsignatureof pages 5-8): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

26. (dallairetheroux2026chronicatrialand pages 1-5): Caroline Dallaire-Théroux, Ahmad Nehme, Francis Brunet, Christian Berthelot, Marie-Christine Camden, Emilie Bergeron, Mathilde Bizou, Alexandre Dubrac, Philippe Chetaille, Gregor Andelfinger, and Steve Verreault. Chronic atrial and intestinal dysrhythmia syndrome: a distinct monogenic cause of cerebral small vessel disease. Unknown journal, Sep 2026. URL: https://doi.org/10.64898/2026.08.31.26360967, doi:10.64898/2026.08.31.26360967.

27. (piche2019molecularsignatureof pages 8-9): Jessica Piché, Natacha Gosset, Lisa-Marie Legault, Alain Pacis, Andrea Oneglia, Maxime Caron, Philippe Chetaille, Luis Barreiro, Donghai Liu, Xioyan Qi, Stanley Nattel, Séverine Leclerc, Mélanie Breton-Larrivée, Serge McGraw, Gregor Andelfinger, Gregor Andelfinger, Jeroen Bakkers, Bart Loeys, and Michel Pucéat. Molecular signature of caid syndrome: noncanonical roles of sgo1 in regulation of tgf-β signaling and epigenomics. Cellular and Molecular Gastroenterology and Hepatology, 7:411-431, Jan 2019. URL: https://doi.org/10.1016/j.jcmgh.2018.10.011, doi:10.1016/j.jcmgh.2018.10.011. This article has 20 citations and is from a domain leading peer-reviewed journal.

28. (chetaille2014mutationsinsgol1 pages 5-5): Philippe Chetaille, Christoph Preuss, Silja Burkhard, Jean-Marc Côté, Christine Houde, Julie Castilloux, Jessica Piché, Natacha Gosset, Séverine Leclerc, Florian Wünnemann, Maryse Thibeault, Carmen Gagnon, Antonella Galli, Elizabeth Tuck, Gilles R Hickson, Nour El Amine, Ines Boufaied, Emmanuelle Lemyre, Pascal de Santa Barbara, Sandrine Faure, Anders Jonzon, Michel Cameron, Harry C Dietz, Elena Gallo-McFarlane, D Woodrow Benson, Claudia Moreau, Damian Labuda, Shing H Zhan, Yaoqing Shen, Michèle Jomphe, Steven J M Jones, Jeroen Bakkers, and Gregor Andelfinger. Mutations in sgol1 cause a novel cohesinopathy affecting heart and gut rhythm. Nature Genetics, 46:1245-1249, Oct 2014. URL: https://doi.org/10.1038/ng.3113, doi:10.1038/ng.3113. This article has 158 citations and is from a highest quality peer-reviewed journal.

29. (adouane2025chronicatrialand pages 2-2): Linda Adouane, Pierre Poinsot, Julie Castilloux, Dorothée Dal Soglio, and Christophe Faure. Chronic atrial and intestinal dysrythmia syndrome: a late‐onset intestinal pseudo‐obstruction and cardiac dysfunction due to an sgo1 mutation. JPGN Reports, Jul 2025. URL: https://doi.org/10.1002/jpr3.70060, doi:10.1002/jpr3.70060. This article has 0 citations.

30. (nelson2018inferringtransmissionhistories pages 1-2): Dominic Nelson, Claudia Moreau, Marianne de Vriendt, Yixiao Zeng, Christoph Preuss, Hélène Vézina, Emmanuel Milot, Gregor Andelfinger, Damian Labuda, and Simon Gravel. Inferring transmission histories of rare alleles in population-scale genealogies. The American Journal of Human Genetics, 103:893-906, Dec 2018. URL: https://doi.org/10.1016/j.ajhg.2018.10.017, doi:10.1016/j.ajhg.2018.10.017. This article has 26 citations.

31. (ko2021clinicaloutcomesof pages 2-5): Dayoung Ko, Hee-Beom Yang, Joong Youn, and Hyun-Young Kim. Clinical outcomes of pediatric chronic intestinal pseudo-obstruction. Journal of Clinical Medicine, 10:2376, May 2021. URL: https://doi.org/10.3390/jcm10112376, doi:10.3390/jcm10112376. This article has 20 citations.

32. (abiyev2024chronicatrialand pages 3-4): Azar Abiyev, Se l, Beyza Balbay, zge tl, G Kayhan, and brahim an. Chronic atrial and intestinal dysrhythmia: a rare syndrome presenting as intestinal pseudoobstruction. Annals of Medical Research, pages 1, Jan 2024. URL: https://doi.org/10.5455/annalsmedres.2024.02.048, doi:10.5455/annalsmedres.2024.02.048. This article has 0 citations.

## Artifacts

- [Edison artifact artifact-00](Chronic_Atrial_and_Intestinal_Dysrhythmia-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000042 Table 1, which details the clinical characteristics and phenotype frequencies for the eight patients in this SGO1 CAID series, is l](Chronic_Atrial_and_Intestinal_Dysrhythmia-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Taxon`.

1 of 3 terms resolved to a current term; the rest could not be looked up either way.